# HealthSignal, January 1, 2027

North American Healthcare Technology Intelligence. US-first, Canada-aware.

HealthSignal is a source-linked healthcare technology intelligence briefing for founders, operators and people interested in the future of medicine. It is designed from a Canadian perspective and is US-first: current coverage is FDA clearances of AI-enabled medical devices and private financings by healthcare companies from SEC Form D filings, both US sources. It does not yet cover Canadian regulatory or financing data. Every record links to an official source. Facts come from those records. Analysis is written by a reviewer and labelled as interpretation. Nothing here is investment or legal advice.

## How to read the labels

- **fda_listed**: On FDA's AI-enabled device list.
- **document_verified**: FDA's 510(k) summary itself describes AI or machine learning. The summary may name the method (for example computer vision), which is recorded. When this rests on a manual review, verification_status says whether a person has checked the quotes against the PDF (human verified) or not yet (human check pending).
- **manufacturer_reported**: The manufacturer's own device or company name claims AI. Not checked against FDA documents.
- **inferred**: No document evidence. The FDA product code is AI-heavy, which is a guess.
- **unknown**: No evidence of AI either way.
- **financing categories**: Derived from the Form D's own security-type flags, plus an EDGAR lookup. public-company private placement: the issuer has an exchange ticker in EDGAR. equity round, debt financing, mixed equity and debt, option-based or SAFE (SAFE only when the filer's note says so), other. An amendment (D/A) is an update to an offering, not a new raise.
- **dates**: event_date: The underlying event: FDA decision date, or Form D first-sale date. filing_date: When the Form D was lodged with SEC (null for FDA records). signed_date: Date on the filer's signature (Form D). published_date: When the official source made it public, where the source says. Null when unknown. first_detected: The day this pipeline first saw the record. recency: new: event within 14 days of first detection. recent: 15 to 45 days. historical: older.

## Known gaps

- Many digital health startups file Form D under Other Technology, so they are missed.
- Form D asks for the amount sold to date. It does not say who invested or how the amount splits across securities.
- Form D deadline checks adjust for weekends but not federal holidays, so a filing one business day over may be on time.
- FDA's AI device list updates only every few months, so recent AI devices usually appear without that label.
- A 510(k) summary with no AI language does not prove the device has no AI. It is ranked last, not deleted.
- Only openFDA and SEC records are covered. There is no news, stock price or hiring data.
- Analysis is written for a few records so far and is not independently reviewed.

## Source freshness

Source data freshness (newest record) and pipeline freshness (last run) are separate. Live is whether the request worked.

- SEC Form D daily index: newest source record 2026-12-31; pipeline last ran 2027-01-01T18:53Z; live request ok 239 filings read, 0 unreadable
- openFDA 510(k) clearances: newest source record 2026-12-11; pipeline last ran 2027-01-01T18:52Z; live request ok 22 clearances returned by the API
- FDA AI-enabled device list: newest source record 2026-09-30; pipeline last ran 2027-01-01T18:52Z; live request ok 1709 rows read from the FDA list
- FDA 510(k) summaries: newest source record n/a; pipeline last ran 2026-12-04T06:06Z; live request blocked FDA redirects scripts to an abuse-detection page; automated reading off, manual review in use
- Fixture unit tests (no network): 70 of 70 passed at 2027-01-01T18:52Z. This does not show any source is reachable.

## Today (5 records in 5 stories)

1. **Mindset Medical, Inc. reports $2.9M sold in a equity round** (money)
   - Mindset Medical, Inc. reports $2.9M sold in a equity round [recent | official filing | equity round | no listing or SEC reporting found (not verified private) | filed 22 days late]
     First sale 2026-11-24, filed 2026-12-31, 22 days after the 2026-12-09 deadline. Sold $2.9M of $3.5M offering to 9 investors. Securities: equity. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2026-11-24, filed 2026-12-31, detected 2027-01-01. Record Form D 0002016773-26-000002: https://www.sec.gov/Archives/edgar/data/2016773/000201677326000002/0002016773-26-000002-index.htm
2. **BC3 Technologies, Inc. reports $2.4M sold in a equity round** (money)
   - BC3 Technologies, Inc. reports $2.4M sold in a equity round [historical | official filing | equity round | no listing or SEC reporting found (not verified private) | filed 394 days late]
     First sale 2025-11-17, filed 2026-12-31, 394 days after the 2025-12-02 deadline. Sold $2.4M of $3.5M offering to 34 investors. Securities: equity. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2025-11-17, filed 2026-12-31, detected 2027-01-01. Record Form D 0002026343-26-000005: https://www.sec.gov/Archives/edgar/data/2026343/000202634326000005/0002026343-26-000005-index.htm
3. **Artificial Intelligence Medical Services, Inc. amended its offering: $6.4M sold (mixed equity and debt)** (money)
   - Artificial Intelligence Medical Services, Inc. amended its offering: $6.4M sold (mixed equity and debt) [historical | official filing | mixed equity and debt | no listing or SEC reporting found (not verified private) | filed 1220 days late]
     First sale 2023-08-14, filed 2026-12-31, 1220 days after the 2023-08-29 deadline. Sold $6.4M of $10.0M offering to 91 investors. Securities: equity, debt, option to acquire. Amendment to an earlier offering; the earlier amount is not in this pipeline's records. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2023-08-14, filed 2026-12-31, detected 2027-01-01. Record Form D 0001846100-26-000003: https://www.sec.gov/Archives/edgar/data/1846100/000184610026000003/0001846100-26-000003-index.htm
4. **Retropsoas Technologies, LLC amended its offering: $3.3M sold (equity round)** (money)
   - Retropsoas Technologies, LLC amended its offering: $3.3M sold (equity round) [historical | official filing | equity round | no listing or SEC reporting found (not verified private) | filed 700 days late]
     First sale 2025-01-15, filed 2026-12-31, 700 days after the 2025-01-30 deadline. Sold $3.3M of $3.8M offering to 50 investors. Securities: equity. Sales commissions $1,750 to Wilmington Capital Securities, LLC. Amendment to an earlier offering; the earlier amount is not in this pipeline's records. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2025-01-15, filed 2026-12-31, detected 2027-01-01. Record Form D 0001798662-26-000002: https://www.sec.gov/Archives/edgar/data/1798662/000179866226000002/0001798662-26-000002-index.htm
5. **SLAM BioTherapeutics, Inc. amended its offering: $2.0M sold (other securities)** (money)
   - SLAM BioTherapeutics, Inc. amended its offering: $2.0M sold (other securities) [historical | official filing | other securities | no listing or SEC reporting found (not verified private) | filed 360 days late]
     First sale 2025-12-19, filed 2026-12-31, 360 days after the 2026-01-05 deadline. Sold $2.0M of $4.0M offering to 2 investors. Securities: debt, option to acquire. Amendment to an earlier offering; the earlier amount is not in this pipeline's records. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2025-12-19, filed 2026-12-31, detected 2027-01-01. Record Form D 0001983523-26-000001: https://www.sec.gov/Archives/edgar/data/1983523/000198352326000001/0001983523-26-000001-index.htm

## Open data-quality issues

- [high] FDA 510(k) summaries (confirmed restriction, automated reading off): Confirmed 2026-11-16: from GitHub Actions, requests for FDA summary PDFs and even the FDA record page are redirected by FDA's bot-defence service (AkamaiGHost) to an abuse-detection page, with the project's honest user agent and 30 second pacing. The address itself is correct. FDA offers no official bulk route to summary text: openFDA and the downloadable 510(k) files carry metadata only. Automated reading is switched off while the probe sees this, it is not worked around, and document-verified labels come only from manual reviews. The probe re-checks once a day and reading resumes by itself if access opens.
- [medium] BlineSlide K261679 (open, human check pending): BlineSlide's review is document-supported, not human verified. Quotes and pages came from a text extraction and no person has compared them with the PDF. The AI-assisted label is kept. FDA's comparison table lists computer vision and machine-learning-based algorithms, and the extracted text does not show which device each belongs to, so the method is not settled.
- [low] FDA robots.txt (resolved 2026-11-16): FDA's robots.txt for accessdata.fda.gov names visiting hours of 23:00 to 05:00 Eastern and 30 seconds between requests. Reading and the access probe now run in a separate workflow at 05:23 UTC, the scripts refuse to contact accessdata.fda.gov outside 04:00 to 09:00 UTC (inside the window under both EDT and EST), and every request there, probe included, is spaced 30 seconds apart. Before the fix, test runs on 2026-11-15 20:12 UTC and 2026-11-16 03:21 and 03:31 UTC sent a few requests outside the window.
- [medium] Public outputs (investigated 2026-11-16): An outside retrieval showed an older Markdown file and JSON without build metadata. At 03:39 UTC on 2026-11-16 both canonical URLs (GitHub Pages and the raw file host, no query string) served the current build with its stamp, and every Pages deployment had succeeded. So the older copy came from a cache between the reader and GitHub, most likely the retrieving tool's own cache (Pages allows 10 minutes, the raw host 5, and some fetch tools keep copies for 15 minutes). The verify-live job now checks canonical and cache-busted URLs separately, records cache headers, labels any gap as cache or deployment, and publishes the result in docs/status.json.
- [medium] Why it matters / watch next (open): Analysis exists for four stories, all written by Claude and none independently reviewed.
- [medium] Company identity (open): FDA applicant IDs are name slugs, so spelling variants can split one company. The same company is not linked across FDA and SEC.
- [low] Form D lateness (open): Deadlines adjust for weekends, not federal holidays, so a filing one business day over may be on time.
- [medium] 510(k) summaries (open): Significant-modification analysis is not built. Only same-company reference devices and change-control-plan mentions are flagged.
- [medium] Git history (support request drafted, waiting for approval): The private email and AI-session URLs were removed from main and briefing-v0 by rewriting history. GitHub keeps pull request #1's original commits (refs/pull/1/head), which cannot be changed by a push, and old commit pages can stay reachable by their hash until GitHub garbage-collects them. Removing those needs a request to GitHub Support.
- [low] SEC Form D (explained 2026-11-16; corrected): The 'unreadable' item was EDGAR's daily index for 2026-11-11, which returned HTTP 403. EDGAR's 2026 QTR4 directory listing, checked in a browser on 2026-11-16, has no index for 2026-11-11 (Veterans Day) or 2026-10-12 (Columbus Day): EDGAR posts none on federal holidays and answers 403, not 404, for the missing file. This was a source limitation, not a parsing or retrieval fault. The collector now skips listed federal holidays, and the status separates index failures from unreadable filings. SEC stays 'unproven' until a run reads at least one filing. The first chance is the 2026-11-17 run, reading the 2026-11-16 index.
- [low] Public positioning (deferred to after the pilot (decision 2026-11-16)): The site root (index.html) is the earlier Canadian wastewater page, rebuilt daily by build_site.py, and does not link to HealthSignal, which lives at /briefing.html. Left unchanged for the pilot. After 2026-11-23 the direction is HealthSignal as the main offering, with the wastewater project kept as a separate archive. The GitHub repository description was set to the HealthSignal wording on 2026-11-16.

## Past week

### 2026-12-31
- Tesa Medical, Inc. reports $4.2M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/2170564/000217056426000001/0002170564-26-000001-index.htm
- Jaguar Health, Inc. reports $2.0M sold in a public-company private placement (money): https://www.sec.gov/Archives/edgar/data/1585608/000119312526513504/0001193125-26-513504-index.htm
- Vergent Bioscience, Inc. amended its offering: $32.5M sold (other securities) (money): https://www.sec.gov/Archives/edgar/data/1741495/000174149526000003/0001741495-26-000003-index.htm
- SPINEOLOGY INC amended its offering: $16.6M sold (other securities) (money): https://www.sec.gov/Archives/edgar/data/1165842/000116584226000002/0001165842-26-000002-index.htm
- Adze Biotechnology Inc amended its offering: $9.3M sold (equity round) (money): https://www.sec.gov/Archives/edgar/data/1787508/000178750826000002/0001787508-26-000002-index.htm
- Corfigo, Inc. amended its offering: $2.6M sold (equity round) (money): https://www.sec.gov/Archives/edgar/data/1702709/000143774926040837/0001437749-26-040837-index.htm
- Nocturnal Inc. amended its offering: $2.2M sold (option-based (SAFE or warrant, not stated)) (money): https://www.sec.gov/Archives/edgar/data/2042126/000204212626000004/0002042126-26-000004-index.htm

### 2026-12-29
- i2O Therapeutics, Inc. reports $5.6M sold in a other securities (money): https://www.sec.gov/Archives/edgar/data/1782226/000178222626000005/0001782226-26-000005-index.htm
- Substrate Biotechnologies Inc. reports $38.4M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/2172205/000217220526000001/0002172205-26-000001-index.htm
- CURADEL SURGICAL INNOVATIONS, INC. amended its offering: $56.8M sold (other securities) (money): https://www.sec.gov/Archives/edgar/data/1976619/000197661926000002/0001976619-26-000002-index.htm


## Data quality

31 of 31 checks passed.

Build: content id ee4cbe9b3c, schema 2, generated 2027-01-01T18:53Z, workflow commit b878f58. Copies fetched through a cache can be minutes behind; compare the content id. Machine-readable version: briefing.json.
