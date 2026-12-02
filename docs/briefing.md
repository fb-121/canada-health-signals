# HealthSignal, December 2, 2026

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

- SEC Form D daily index: newest source record 2026-12-01; pipeline last ran 2026-12-02T09:03Z; live request ok 461 filings read, 0 unreadable
- openFDA 510(k) clearances: newest source record 2026-11-20; pipeline last ran 2026-12-02T09:01Z; live request ok 26 clearances returned by the API
- FDA AI-enabled device list: newest source record 2026-06-29; pipeline last ran 2026-12-02T09:01Z; live request ok 1614 rows read from the FDA list
- FDA 510(k) summaries: newest source record n/a; pipeline last ran 2026-11-16T04:11Z; live request blocked FDA redirects scripts to an abuse-detection page; automated reading off, manual review in use
- Fixture unit tests (no network): 70 of 70 passed at 2026-12-02T09:01Z. This does not show any source is reachable.

## Today (8 records in 8 stories)

1. **BellatrixBio, Inc. reports $12.4M sold in a equity round** (money)
   - BellatrixBio, Inc. reports $12.4M sold in a equity round [new | official filing | equity round | no listing or SEC reporting found (not verified private)]
     First sale 2026-11-24, filed 2026-12-01. Sold $12.4M of $12.4M offering to 7 investors. Securities: equity. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2026-11-24, filed 2026-12-01, detected 2026-12-02. Record Form D 0002167426-26-000001: https://www.sec.gov/Archives/edgar/data/2167426/000216742626000001/0002167426-26-000001-index.htm
2. **Nexo Therapeutics, Inc. reports $7.8M sold in a equity round** (money)
   - Nexo Therapeutics, Inc. reports $7.8M sold in a equity round [new | official filing | equity round | no listing or SEC reporting found (not verified private)]
     First sale 2026-11-24, filed 2026-12-01. Sold $7.8M of $7.8M offering to 7 investors. Securities: equity. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2026-11-24, filed 2026-12-01, detected 2026-12-02. Record Form D 0001955319-26-000003: https://www.sec.gov/Archives/edgar/data/1955319/000195531926000003/0001955319-26-000003-index.htm
3. **Reprise Biomedical, Inc. reports $3.2M sold in a debt financing** (money)
   - Reprise Biomedical, Inc. reports $3.2M sold in a debt financing [new | official filing | debt financing | no listing or SEC reporting found (not verified private)]
     First sale 2026-11-23, filed 2026-11-30. Sold $3.2M of $5.0M offering to 15 investors. Securities: debt. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2026-11-23, filed 2026-11-30, detected 2026-12-02. Record Form D 0001782236-26-000006: https://www.sec.gov/Archives/edgar/data/1782236/000178223626000006/0001782236-26-000006-index.htm
4. **MiramBio, Inc. reports $2.8M sold in a equity round** (money)
   - MiramBio, Inc. reports $2.8M sold in a equity round [new | official filing | equity round | no listing or SEC reporting found (not verified private)]
     First sale 2026-11-24, filed 2026-12-01. Sold $2.8M of $2.8M offering to 5 investors. Securities: equity. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2026-11-24, filed 2026-12-01, detected 2026-12-02. Record Form D 0002167433-26-000001: https://www.sec.gov/Archives/edgar/data/2167433/000216743326000001/0002167433-26-000001-index.htm
5. **Great Many, Inc. reports $7.8M sold in a equity round** (money)
   - Great Many, Inc. reports $7.8M sold in a equity round [historical | official filing | equity round | no listing or SEC reporting found (not verified private) | filed 62 days late]
     First sale 2026-09-14, filed 2026-11-30, 62 days after the 2026-09-29 deadline. Sold $7.8M of $7.8M offering to 8 investors. Securities: equity. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2026-09-14, filed 2026-11-30, detected 2026-12-02. Record Form D 0002161214-26-000001: https://www.sec.gov/Archives/edgar/data/2161214/000216121426000001/0002161214-26-000001-index.htm
6. **BioDynamik, Inc. reports $3.5M sold in a option-based (SAFE or warrant, not stated)** (money)
   - BioDynamik, Inc. reports $3.5M sold in a option-based (SAFE or warrant, not stated) [historical | official filing | option-based (SAFE or warrant, not stated) | no listing or SEC reporting found (not verified private) | filed 624 days late]
     First sale 2025-02-28, filed 2026-12-01, 624 days after the 2025-03-17 deadline. Sold $3.5M of $4.0M offering to 22 investors. Securities: option to acquire. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2025-02-28, filed 2026-12-01, detected 2026-12-02. Record Form D 0002015593-26-000004: https://www.sec.gov/Archives/edgar/data/2015593/000201559326000004/0002015593-26-000004-index.htm
7. **Simergent, LLC amended its offering: $9.4M sold (equity round)** (money)
   - Simergent, LLC amended its offering: $9.4M sold (equity round) [historical | official filing | equity round | no listing or SEC reporting found (not verified private) | filed 960 days late]
     First sale 2024-03-29, filed 2026-12-01, 960 days after the 2024-04-15 deadline. Sold $9.4M of $11.4M offering to 58 investors. Securities: equity. Amendment to an earlier offering; the earlier amount is not in this pipeline's records. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2024-03-29, filed 2026-12-01, detected 2026-12-02. Record Form D 0002021363-26-000004: https://www.sec.gov/Archives/edgar/data/2021363/000202136326000004/0002021363-26-000004-index.htm
8. **Resolute Science, Inc. amended its offering: $4.0M sold (debt financing)** (money)
   - Resolute Science, Inc. amended its offering: $4.0M sold (debt financing) [historical | official filing | debt financing | no listing or SEC reporting found (not verified private) | filed 651 days late]
     First sale 2025-02-03, filed 2026-12-01, 651 days after the 2025-02-18 deadline. Sold $4.0M of $5.0M offering to 33 investors. Securities: debt. Amendment to an earlier offering; the earlier amount is not in this pipeline's records. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2025-02-03, filed 2026-12-01, detected 2026-12-02. Record Form D 0002023638-26-000003: https://www.sec.gov/Archives/edgar/data/2023638/000202363826000003/0002023638-26-000003-index.htm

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

### 2026-12-01
- FDA clears qCT-CAC (Qure.ai Technologies) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262558
- FDA clears Diagnocat 2D Imaging (DGNCT, LLC) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262189
- FDA clears DTX Studio Assist (Nobel Biocare AB) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262589

### 2026-11-28
- Lineage Cell Therapeutics, Inc. reports $2.1M sold in a public-company private placement (money): https://www.sec.gov/Archives/edgar/data/876343/000119312526480345/0001193125-26-480345-index.htm

### 2026-11-26
- Bloom Surgical, Inc. reports $3.0M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/2166666/000216666626000001/0002166666-26-000001-index.htm
- Aptevo Therapeutics Inc. reports $3.0M sold in a public-company private placement (money): https://www.sec.gov/Archives/edgar/data/1671584/000119312526478470/0001193125-26-478470-index.htm

### 2026-11-25
- Brij Medical, Inc. amended its offering: $6.8M sold (other securities) (money): https://www.sec.gov/Archives/edgar/data/1872429/000114036126045404/0001140361-26-045404-index.htm
- CLEARFLOW, Inc amended its offering: $4.6M sold (other securities) (money): https://www.sec.gov/Archives/edgar/data/1441046/000144104626000003/0001441046-26-000003-index.htm
- AKADEUM LIFE SCIENCES, INC. amended its offering: $3.9M sold (equity round) (money): https://www.sec.gov/Archives/edgar/data/1622872/000162287226000002/0001622872-26-000002-index.htm
- FDA clears a2z-Omni-Triage (A2z Radiology Ai, Inc.) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262765
- FDA clears Bunkerhill NCCT Carotid (BunkerHill Health) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261206


## Data quality

49 of 49 checks passed.

Build: content id cb6647e16c, schema 2, generated 2026-12-02T09:03Z, workflow commit 4dbf3ef. Copies fetched through a cache can be minutes behind; compare the content id. Machine-readable version: briefing.json.
