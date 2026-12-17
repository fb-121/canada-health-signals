"""Trial Graveyard spike, v2.

Question: of completed physical-AI trials on ClinicalTrials.gov, how many
leave no findable trace of their results?

Pipeline:
1. Pull completed trials per category from the ClinicalTrials.gov API v2.
2. Relevance filter: keep a trial only if its *interventions* (not just its
   title or description) mention the robot / AI technology. Drops trials that
   merely happen to take place during robotic surgery, etc.
3. For trials finished 2+ years ago with no posted results and no linked
   paper, search PubMed (E-utilities) and Europe PMC (incl. full text and
   preprints) for the NCT number. Protocol papers are not counted as results.
4. Assign each trial one final status.

Standard library only. Outputs in output/.
"""
import csv
import json
import os
import re
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from datetime import date

CTGOV = "https://clinicaltrials.gov/api/v2/studies"
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
CONTACT = "202370637+fb-121@users.noreply.github.com"
TODAY = date.today()

CATEGORIES = {
    "surgical_robotics": '"robotic surgery" OR "robot-assisted surgery" OR "robotic-assisted surgery" OR "surgical robot"',
    "exoskeletons": 'exoskeleton OR exosuit',
    "rehab_robotics": '"rehabilitation robot" OR "robotic rehabilitation" OR "robot-assisted gait" OR "robot-assisted therapy" OR "robotic gait training"',
    "ai_devices": '"artificial intelligence" OR "machine learning" OR "deep learning"',
}
EXTRA = {"ai_devices": "AREA[InterventionType]DEVICE"}

# What the intervention itself must mention to count as this technology.
RELEVANCE = {
    "surgical_robotics": r"robot|da ?vinci|\bmako\b|\brosa\b|\bhugo\b|versius|senhance|\btors\b",
    "exoskeletons": r"exoskeleton|exosuit|\bekso|rewalk|indego|\bhal\b|lokomat|armeo|myopro",
    "rehab_robotics": r"robot|lokomat|armeo|inmotion|end[- ]effector|exoskeleton|g-?eo|amadeo",
    "ai_devices": r"artificial intelligence|\bai\b|machine learning|deep learning|neural network|computer[- ]aided|\bcade\b|\bcadx\b|algorithm",
}
PROTOCOL_RE = re.compile(r"protocol|study design|rationale and design|design and rationale", re.I)

FIELDS = ",".join([
    "protocolSection.identificationModule.nctId",
    "protocolSection.identificationModule.briefTitle",
    "protocolSection.statusModule.completionDateStruct",
    "protocolSection.statusModule.primaryCompletionDateStruct",
    "protocolSection.sponsorCollaboratorsModule.leadSponsor",
    "protocolSection.designModule.studyType",
    "protocolSection.referencesModule.references",
    "protocolSection.armsInterventionsModule.interventions",
    "protocolSection.contactsLocationsModule.locations",
    "hasResults",
])


def get_json(url, params):
    full = url + "?" + urllib.parse.urlencode(params)
    for attempt in range(6):
        try:
            req = urllib.request.Request(full, headers={"User-Agent": f"trial-graveyard-spike/0.2 ({CONTACT})"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except Exception:  # noqa: BLE001
            if attempt == 5:
                raise
            time.sleep(2 ** attempt)


def fetch_all(term, advanced=None):
    params = {"query.term": term, "filter.overallStatus": "COMPLETED", "pageSize": 1000,
              "fields": FIELDS, "countTotal": "true"}
    if advanced:
        params["filter.advanced"] = advanced
    studies, token = [], None
    while True:
        if token:
            params["pageToken"] = token
        data = get_json(CTGOV, params)
        studies.extend(data.get("studies", []))
        token = data.get("nextPageToken")
        if not token:
            return studies
        time.sleep(0.3)


def parse_date(s):
    if not s:
        return None
    p = s.split("-")
    try:
        return date(int(p[0]), int(p[1]) if len(p) > 1 else 6, int(p[2]) if len(p) > 2 else 15)
    except ValueError:
        return None


def flatten(s, category):
    p = s.get("protocolSection", {})
    ident = p.get("identificationModule", {})
    status = p.get("statusModule", {})
    sponsor = p.get("sponsorCollaboratorsModule", {}).get("leadSponsor", {})
    refs = p.get("referencesModule", {}).get("references", []) or []
    ivs = p.get("armsInterventionsModule", {}).get("interventions", []) or []
    locs = p.get("contactsLocationsModule", {}).get("locations", []) or []
    iv_text = " ".join(" ".join([i.get("name", ""), i.get("description", ""), " ".join(i.get("otherNames", []) or [])]) for i in ivs)
    match_text = iv_text if iv_text.strip() else ident.get("briefTitle", "")
    comp = (status.get("completionDateStruct") or status.get("primaryCompletionDateStruct") or {}).get("date")
    cdate = parse_date(comp)
    countries = sorted({l.get("country") for l in locs if l.get("country")})
    return {
        "nct_id": ident.get("nctId"),
        "title": ident.get("briefTitle"),
        "category": category,
        "relevant": bool(re.search(RELEVANCE[category], match_text, re.I)),
        "study_type": p.get("designModule", {}).get("studyType"),
        "sponsor": sponsor.get("name"),
        "sponsor_class": sponsor.get("class"),
        "countries": "; ".join(countries),
        "completion_date": comp,
        "years_since_completion": round((TODAY - cdate).days / 365.25, 1) if cdate else None,
        "posted_results": bool(s.get("hasResults")),
        "linked_result_publication": any(r.get("type") == "RESULT" for r in refs),
        "pubmed_hits": "",
        "epmc_peer_hits": "",
        "epmc_preprint_hits": "",
        "evidence_ids": "",
        "status": "",
    }


def pubmed_results(nct):
    """PMIDs whose record mentions the NCT number, excluding protocol papers."""
    s = get_json(f"{EUTILS}/esearch.fcgi", {"db": "pubmed", "term": nct, "retmode": "json", "retmax": 20,
                                           "tool": "trial-graveyard-spike", "email": CONTACT})
    ids = s.get("esearchresult", {}).get("idlist", [])
    # PubMed silently falls back to fuzzy matching when the exact term is absent.
    translation = s.get("esearchresult", {}).get("querytranslation", "")
    if nct.lower() not in translation.lower():
        return []
    if not ids:
        return []
    time.sleep(0.35)
    summ = get_json(f"{EUTILS}/esummary.fcgi", {"db": "pubmed", "id": ",".join(ids), "retmode": "json",
                                               "tool": "trial-graveyard-spike", "email": CONTACT})
    res = summ.get("result", {})
    return [i for i in ids if not PROTOCOL_RE.search(res.get(i, {}).get("title", ""))]


def epmc_results(nct):
    """(peer-reviewed ids, preprint ids) in Europe PMC mentioning the NCT number, incl. full text."""
    d = get_json(EPMC, {"query": f'"{nct}"', "format": "json", "pageSize": 25, "resultType": "lite"})
    peer, pre = [], []
    for r in d.get("resultList", {}).get("result", []):
        if PROTOCOL_RE.search(r.get("title", "")):
            continue
        rid = r.get("pmid") or r.get("id")
        (pre if r.get("source") == "PPR" else peer).append(f"{r.get('source')}:{rid}")
    return peer, pre


def pct(a, b):
    return round(100 * a / b, 1) if b else None


STATUSES = ["posted_results", "linked_paper", "paper_found_pubmed", "paper_found_fulltext",
            "preprint_only", "no_trace"]


def main():
    os.makedirs("output", exist_ok=True)
    rows = []
    for cat, term in CATEGORIES.items():
        studies = fetch_all(term, EXTRA.get(cat))
        rows.extend(flatten(s, cat) for s in studies)
        print(f"{cat}: {len(studies)} completed studies fetched")

    interventional = [r for r in rows if r["study_type"] == "INTERVENTIONAL"]
    excluded = [r for r in interventional if not r["relevant"]]
    kept = [r for r in interventional if r["relevant"]]
    mature = [r for r in kept if (r["years_since_completion"] or 0) >= 2]

    # Cross-check each unique dark trial once.
    cache = {}
    to_check = sorted({r["nct_id"] for r in mature if not r["posted_results"] and not r["linked_result_publication"]})
    print(f"Cross-checking {len(to_check)} dark trials against PubMed and Europe PMC...")
    for n, nct in enumerate(to_check, 1):
        pm = pubmed_results(nct)
        time.sleep(0.35)
        peer, pre = epmc_results(nct)
        time.sleep(0.2)
        cache[nct] = (pm, peer, pre)
        if n % 50 == 0:
            print(f"  {n}/{len(to_check)}")

    for r in mature:
        if r["posted_results"]:
            r["status"] = "posted_results"
        elif r["linked_result_publication"]:
            r["status"] = "linked_paper"
        else:
            pm, peer, pre = cache[r["nct_id"]]
            r["pubmed_hits"], r["epmc_peer_hits"], r["epmc_preprint_hits"] = len(pm), len(peer), len(pre)
            r["evidence_ids"] = " ".join([f"PMID:{i}" for i in pm] + peer + pre)
            if pm:
                r["status"] = "paper_found_pubmed"
            elif peer:
                r["status"] = "paper_found_fulltext"
            elif pre:
                r["status"] = "preprint_only"
            else:
                r["status"] = "no_trace"

    def breakdown(sub):
        n = len(sub)
        out = {"mature_trials": n}
        for s in STATUSES:
            c = sum(r["status"] == s for r in sub)
            out[s] = {"count": c, "pct": pct(c, n)}
        return out

    unique = list({r["nct_id"]: r for r in mature}.values())
    by_cat = {c: breakdown([r for r in mature if r["category"] == c]) for c in CATEGORIES}
    groups = defaultdict(list)
    for r in unique:
        groups[r["sponsor_class"] or "UNKNOWN"].append(r)
    by_sponsor = {k: breakdown(v) for k, v in sorted(groups.items(), key=lambda kv: -len(kv[1]))}
    geo = defaultdict(list)
    for r in unique:
        c = r["countries"]
        key = "United States" if "United States" in c else ("Canada" if "Canada" in c else ("none listed" if not c else "other countries"))
        geo[key].append(r)
    by_geo = {k: breakdown(v) for k, v in geo.items()}

    out = {
        "run_date": TODAY.isoformat(),
        "funnel": {
            "completed_interventional_matches": len({r["nct_id"] for r in interventional}),
            "excluded_as_not_relevant": len({r["nct_id"] for r in excluded} - {r["nct_id"] for r in kept}),
            "relevant": len({r["nct_id"] for r in kept}),
            "relevant_and_mature_2y": len(unique),
            "dark_on_registry_checked": len(to_check),
        },
        "overall": breakdown(unique),
        "by_category": by_cat,
        "by_sponsor_class": by_sponsor,
        "by_site_country": by_geo,
        "notes": [
            "Mature = completion date at least 2 years before run date.",
            "Relevance = the intervention text (or title if none listed) mentions the technology.",
            "Paper searches match the NCT number only; papers that never cite it are missed, so no_trace is still an upper bound.",
            "Protocol and design papers are excluded from evidence.",
            "Many device trials are not legally required to post results on ClinicalTrials.gov.",
        ],
    }
    with open("output/results.json", "w") as f:
        json.dump(out, f, indent=2)

    cols = list(rows[0].keys())
    with open("output/trials_mature.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(sorted(unique, key=lambda r: (r["status"], -(r["years_since_completion"] or 0))))
    with open("output/excluded_not_relevant.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows({r["nct_id"]: r for r in excluded}.values())

    head = "| Group | Mature | Posted | Linked paper | Found PubMed | Found full text | Preprint only | No trace |"
    lines = [f"# Trial Graveyard spike v2 ({TODAY})", "", "## Funnel", ""]
    lines += [f"- {k.replace('_', ' ')}: {v}" for k, v in out["funnel"].items()]
    lines += ["", "## Final status (% of mature trials)", "", head, "|" + "---|" * 8]

    def row(name, b):
        cells = " | ".join(f"{b[s]['pct']}" for s in STATUSES)
        lines.append(f"| {name} | {b['mature_trials']} | {cells} |")
    row("**All**", out["overall"])
    for k, v in by_cat.items():
        row(k, v)
    for k, v in by_sponsor.items():
        row(f"sponsor: {k}", v)
    for k, v in by_geo.items():
        row(f"sites: {k}", v)
    with open("output/summary.md", "w") as f:
        f.write("\n".join(lines) + "\n")
    # v1 artefact no longer produced
    if os.path.exists("output/dark_trials.csv"):
        os.remove("output/dark_trials.csv")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
