"""Trial Graveyard spike.

Question: of completed physical-AI trials on ClinicalTrials.gov, how many
never posted results there AND have no linked results publication?

Uses the official ClinicalTrials.gov API v2. Standard library only.
Writes output/results.json, output/summary.md, output/dark_trials.csv.
"""
import csv
import json
import os
import time
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from datetime import date

API = "https://clinicaltrials.gov/api/v2/studies"
TODAY = date.today()

CATEGORIES = {
    "surgical_robotics": '"robotic surgery" OR "robot-assisted surgery" OR "robotic-assisted surgery" OR "surgical robot"',
    "exoskeletons": 'exoskeleton OR exosuit',
    "rehab_robotics": '"rehabilitation robot" OR "robotic rehabilitation" OR "robot-assisted gait" OR "robot-assisted therapy" OR "robotic gait training"',
    "ai_devices": '"artificial intelligence" OR "machine learning" OR "deep learning"',
}
# AI category is restricted to device interventions so drug/behavioural studies don't swamp it.
EXTRA = {"ai_devices": "AREA[InterventionType]DEVICE"}

FIELDS = ",".join([
    "protocolSection.identificationModule.nctId",
    "protocolSection.identificationModule.briefTitle",
    "protocolSection.statusModule.overallStatus",
    "protocolSection.statusModule.completionDateStruct",
    "protocolSection.statusModule.primaryCompletionDateStruct",
    "protocolSection.sponsorCollaboratorsModule.leadSponsor",
    "protocolSection.designModule.studyType",
    "protocolSection.referencesModule.references",
    "hasResults",
])


def get(params):
    url = API + "?" + urllib.parse.urlencode(params)
    for attempt in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "trial-graveyard-spike/0.1"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001
            if attempt == 4:
                raise
            time.sleep(2 ** attempt)


def fetch_all(term, advanced=None):
    params = {
        "query.term": term,
        "filter.overallStatus": "COMPLETED",
        "pageSize": 1000,
        "fields": FIELDS,
        "countTotal": "true",
    }
    if advanced:
        params["filter.advanced"] = advanced
    studies, token, total = [], None, None
    while True:
        if token:
            params["pageToken"] = token
        data = get(params)
        if total is None:
            total = data.get("totalCount")
        studies.extend(data.get("studies", []))
        token = data.get("nextPageToken")
        if not token:
            break
        time.sleep(0.3)
    return studies, total


def count(advanced, results=None):
    params = {"filter.overallStatus": "COMPLETED", "filter.advanced": advanced,
              "countTotal": "true", "pageSize": 1, "fields": "protocolSection.identificationModule.nctId"}
    if results:
        params["aggFilters"] = f"results:{results}"
    return get(params).get("totalCount")


def parse_date(s):
    if not s:
        return None
    parts = s.split("-")
    try:
        y, m = int(parts[0]), int(parts[1]) if len(parts) > 1 else 6
        d = int(parts[2]) if len(parts) > 2 else 15
        return date(y, m, d)
    except ValueError:
        return None


def flatten(s, category):
    p = s.get("protocolSection", {})
    ident = p.get("identificationModule", {})
    status = p.get("statusModule", {})
    sponsor = p.get("sponsorCollaboratorsModule", {}).get("leadSponsor", {})
    refs = p.get("referencesModule", {}).get("references", []) or []
    comp = (status.get("completionDateStruct") or status.get("primaryCompletionDateStruct") or {}).get("date")
    cdate = parse_date(comp)
    has_results = bool(s.get("hasResults"))
    has_result_pub = any(r.get("type") == "RESULT" for r in refs)
    return {
        "nct_id": ident.get("nctId"),
        "title": ident.get("briefTitle"),
        "category": category,
        "study_type": p.get("designModule", {}).get("studyType"),
        "sponsor": sponsor.get("name"),
        "sponsor_class": sponsor.get("class"),
        "completion_date": comp,
        "years_since_completion": round((TODAY - cdate).days / 365.25, 1) if cdate else None,
        "posted_results": has_results,
        "linked_result_publication": has_result_pub,
        "dark": not has_results and not has_result_pub,
    }


def pct(a, b):
    return round(100 * a / b, 1) if b else None


def main():
    os.makedirs("output", exist_ok=True)
    rows, raw_totals = [], {}
    for cat, term in CATEGORIES.items():
        studies, total = fetch_all(term, EXTRA.get(cat))
        raw_totals[cat] = total
        rows.extend(flatten(s, cat) for s in studies)
        print(f"{cat}: {len(studies)} completed studies fetched (API total {total})")

    # Mature = finished at least 2 years ago, so a reasonable window to report has passed.
    def stats(sub):
        mature = [r for r in sub if r["years_since_completion"] is not None and r["years_since_completion"] >= 2]
        return {
            "completed": len(sub),
            "mature_2y": len(mature),
            "posted_results_pct": pct(sum(r["posted_results"] for r in mature), len(mature)),
            "linked_pub_pct": pct(sum(r["linked_result_publication"] for r in mature), len(mature)),
            "dark_pct": pct(sum(r["dark"] for r in mature), len(mature)),
            "dark_count": sum(r["dark"] for r in mature),
        }

    interventional = [r for r in rows if r["study_type"] == "INTERVENTIONAL"]
    # De-duplicate across categories for the overall figure.
    unique = {r["nct_id"]: r for r in interventional}.values()

    by_cat = {c: stats([r for r in interventional if r["category"] == c]) for c in CATEGORIES}
    by_sponsor = defaultdict(list)
    for r in unique:
        by_sponsor[r["sponsor_class"] or "UNKNOWN"].append(r)
    by_sponsor = {k: stats(v) for k, v in by_sponsor.items()}
    by_decade = defaultdict(list)
    for r in unique:
        y = (r["completion_date"] or "")[:4]
        if y.isdigit():
            bucket = "2020+" if int(y) >= 2020 else ("2015-2019" if int(y) >= 2015 else ("2010-2014" if int(y) >= 2010 else "pre-2010"))
            by_decade[bucket].append(r)
    by_period = {k: stats(v) for k, v in sorted(by_decade.items())}

    # Baseline: every completed interventional device trial on the registry.
    base_adv = "AREA[StudyType]INTERVENTIONAL AND AREA[InterventionType]DEVICE"
    baseline = {
        "completed_device_trials": count(base_adv),
        "with_posted_results": count(base_adv, "with"),
    }
    baseline["posted_results_pct"] = pct(baseline["with_posted_results"], baseline["completed_device_trials"])

    overall = stats(list(unique))
    out = {
        "run_date": TODAY.isoformat(),
        "raw_api_totals": raw_totals,
        "overall_interventional_unique": overall,
        "by_category": by_cat,
        "by_sponsor_class": by_sponsor,
        "by_completion_period": by_period,
        "baseline_all_device_trials_any_age": baseline,
        "notes": [
            "'Dark' = no results posted on ClinicalTrials.gov AND no RESULT-type publication linked in the registry.",
            "Linked publications undercount real publications; dark is an upper bound until PubMed cross-check.",
            "Many device trials are not legally required to post results (non-US, non-applicable, pre-2017 rules).",
            "Percentages use trials completed at least 2 years before run date.",
            "Keyword search; some false positives expected (e.g., trials that only mention AI in passing).",
        ],
    }
    with open("output/results.json", "w") as f:
        json.dump(out, f, indent=2)

    dark = sorted((r for r in unique if r["dark"] and (r["years_since_completion"] or 0) >= 2),
                  key=lambda r: -(r["years_since_completion"] or 0))
    with open("output/dark_trials.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["nct_id"])
        w.writeheader()
        w.writerows(dark)

    lines = [f"# Trial Graveyard spike ({TODAY})", "",
             "| Group | Completed | Mature (2y+) | Posted results % | Linked pub % | Dark % |",
             "|---|---|---|---|---|---|"]
    def row(name, s):
        lines.append(f"| {name} | {s['completed']} | {s['mature_2y']} | {s['posted_results_pct']} | {s['linked_pub_pct']} | {s['dark_pct']} |")
    row("**All (unique, interventional)**", overall)
    for k, v in by_cat.items():
        row(k, v)
    for k, v in by_sponsor.items():
        row(f"sponsor: {k}", v)
    for k, v in by_period.items():
        row(f"completed {k}", v)
    lines += ["", f"Baseline, all completed device trials: {baseline['posted_results_pct']}% posted results "
              f"({baseline['with_posted_results']} of {baseline['completed_device_trials']})."]
    with open("output/summary.md", "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
