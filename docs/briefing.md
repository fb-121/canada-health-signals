# HealthSignal, December 5, 2026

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

- SEC Form D daily index: newest source record 2026-12-04; pipeline last ran 2026-12-05T19:17Z; live request ok 303 filings read, 0 unreadable
- openFDA 510(k) clearances: newest source record 2026-11-20; pipeline last ran 2026-12-05T19:16Z; live request ok 23 clearances returned by the API
- FDA AI-enabled device list: newest source record 2026-06-29; pipeline last ran 2026-12-05T19:16Z; live request ok 1614 rows read from the FDA list
- FDA 510(k) summaries: newest source record n/a; pipeline last ran 2026-12-04T06:06Z; live request blocked FDA redirects scripts to an abuse-detection page; automated reading off, manual review in use
- Fixture unit tests (no network): 70 of 70 passed at 2026-12-05T19:16Z. This does not show any source is reachable.

## Today (11 records in 9 stories)

1. **Adara Therapeutics, LLC reports $3.5M sold in a equity round** (money)
   - Adara Therapeutics, LLC reports $3.5M sold in a equity round [new | official filing | equity round | no listing or SEC reporting found (not verified private)]
     First sale 2026-11-24, filed 2026-12-04. Sold $3.5M of $5.0M offering to 5 investors. Securities: equity. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2026-11-24, filed 2026-12-04, detected 2026-12-05. Record Form D 0002168139-26-000001: https://www.sec.gov/Archives/edgar/data/2168139/000216813926000001/0002168139-26-000001-index.htm
2. **Jana Care, Inc. reports $2.1M sold in a other securities** (money)
   - Jana Care, Inc. reports $2.1M sold in a other securities [new | official filing | other securities | no listing or SEC reporting found (not verified private)]
     First sale 2026-11-25, filed 2026-12-04. Sold $2.1M of $9.0M offering to 8 investors. Securities: debt, option to acquire. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2026-11-25, filed 2026-12-04, detected 2026-12-05. Record Form D 0001696563-26-000005: https://www.sec.gov/Archives/edgar/data/1696563/000169656326000005/0001696563-26-000005-index.htm
3. **PeopleOne Health, Inc.: 2 filings for the same company** (money)
   - PeopleOne Health, Inc. reports $35.1M sold in a other securities [recent | official filing | other securities | no listing or SEC reporting found (not verified private)]
     First sale 2026-11-20, filed 2026-12-04. Sold $35.1M of $62.7M offering to 4 investors. Securities: equity, option to acquire. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2026-11-20, filed 2026-12-04, detected 2026-12-05. Record Form D 0001681977-26-000006: https://www.sec.gov/Archives/edgar/data/1681977/000168197726000006/0001681977-26-000006-index.htm
   - PeopleOne Health, Inc. reports $8.8M sold in a option-based (SAFE or warrant, not stated) [historical | official filing | option-based (SAFE or warrant, not stated) | no listing or SEC reporting found (not verified private) | filed 155 days late]
     First sale 2026-06-17, filed 2026-12-04, 155 days after the 2026-07-02 deadline. Sold $8.8M of $8.8M offering to 2 investors. Securities: option to acquire. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2026-06-17, filed 2026-12-04, detected 2026-12-05. Record Form D 0001681977-26-000005: https://www.sec.gov/Archives/edgar/data/1681977/000168197726000005/0001681977-26-000005-index.htm
4. **MediBeacon Inc.: 2 filings for the same company** (money)
   - MediBeacon Inc. reports $8.5M sold in a other securities [recent | official filing | other securities | no listing or SEC reporting found (not verified private)]
     First sale 2026-11-19, filed 2026-12-04. Sold $8.5M of $21.8M offering to 14 investors. Securities: other (Convertible debt.). Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2026-11-19, filed 2026-12-04, detected 2026-12-05. Record Form D 0001601807-26-000004: https://www.sec.gov/Archives/edgar/data/1601807/000160180726000004/0001601807-26-000004-index.htm
   - MediBeacon Inc. reports $13.3M sold in a other securities [historical | official filing | other securities | no listing or SEC reporting found (not verified private) | filed 420 days late]
     First sale 2025-09-25, filed 2026-12-04, 420 days after the 2025-10-10 deadline. Sold $13.3M of $22.6M offering to 38 investors. Securities: other (Convertible debt.). Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2025-09-25, filed 2026-12-04, detected 2026-12-05. Record Form D 0001601807-26-000003: https://www.sec.gov/Archives/edgar/data/1601807/000160180726000003/0001601807-26-000003-index.htm
5. **PacePoint Medical Inc. reports $5.8M sold in a equity round** (money)
   - PacePoint Medical Inc. reports $5.8M sold in a equity round [recent | official filing | equity round | no listing or SEC reporting found (not verified private)]
     First sale 2026-11-20, filed 2026-12-04. Sold $5.8M of $8.1M offering to 28 investors. Securities: equity. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2026-11-20, filed 2026-12-04, detected 2026-12-05. Record Form D 0002168588-26-000001: https://www.sec.gov/Archives/edgar/data/2168588/000216858826000001/0002168588-26-000001-index.htm
6. **Concerto Biosciences, Inc. reports $5.2M sold in a equity round** (money)
   - Concerto Biosciences, Inc. reports $5.2M sold in a equity round [recent | official filing | equity round | no listing or SEC reporting found (not verified private)]
     First sale 2026-11-20, filed 2026-12-04. Sold $5.2M of $16.1M offering to 22 investors. Securities: equity. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2026-11-20, filed 2026-12-04, detected 2026-12-05. Record Form D 0001918491-26-000002: https://www.sec.gov/Archives/edgar/data/1918491/000191849126000002/0001918491-26-000002-index.htm
7. **BigRiver Systems, Inc. reports $2.0M sold in a other securities** (money)
   - BigRiver Systems, Inc. reports $2.0M sold in a other securities [recent | official filing | other securities | no listing or SEC reporting found (not verified private)]
     First sale 2026-11-19, filed 2026-12-04. Sold $2.0M of $10.0M offering to 1 investors. Securities: other (Simple Agreement for Future Equity (SAFE)). Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2026-11-19, filed 2026-12-04, detected 2026-12-05. Record Form D 0002168683-26-000001: https://www.sec.gov/Archives/edgar/data/2168683/000216868326000001/0002168683-26-000001-index.htm
8. **Sivotec, Inc. reports $7.2M sold in a equity round** (money)
   - Sivotec, Inc. reports $7.2M sold in a equity round [historical | official filing | equity round | no listing or SEC reporting found (not verified private) | filed 498 days late]
     First sale 2025-07-09, filed 2026-12-04, 498 days after the 2025-07-24 deadline. Sold $7.2M of $15.0M offering to 16 investors. Securities: equity. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2025-07-09, filed 2026-12-04, detected 2026-12-05. Record Form D 0001376474-26-000744: https://www.sec.gov/Archives/edgar/data/2167670/000137647426000744/0001376474-26-000744-index.htm
9. **Dualitas Therapeutics, Inc. amended its offering: $56.6M sold (equity round)** (money)
   - Dualitas Therapeutics, Inc. amended its offering: $56.6M sold (equity round) [historical | official filing | equity round | no listing or SEC reporting found (not verified private) | filed 512 days late]
     First sale 2025-06-25, filed 2026-12-04, 512 days after the 2025-07-10 deadline. Sold $56.6M of $66.6M offering to 7 investors. Securities: equity. Amendment to an earlier offering; the earlier amount is not in this pipeline's records. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2025-06-25, filed 2026-12-04, detected 2026-12-05. Record Form D 0001231919-26-001674: https://www.sec.gov/Archives/edgar/data/2091994/000123191926001674/0001231919-26-001674-index.htm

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

### 2026-12-04
- ExtRNA, Inc. reports $19.0M sold in a other securities (money): https://www.sec.gov/Archives/edgar/data/2168463/000216846326000001/0002168463-26-000001-index.htm
- Ventaris Surgical, Inc. reports $18.0M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/2109704/000123191926001667/0001231919-26-001667-index.htm
- Ceresti Health, Inc. amended its offering: $16.0M sold (equity round) (money): https://www.sec.gov/Archives/edgar/data/1748143/000174814326000002/0001748143-26-000002-index.htm

### 2026-12-03
- Traversal Health, Inc. reports $37.0M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/2167471/000216747126000001/0002167471-26-000001-index.htm
- Flintspark Therapeutics, Inc. reports $15.0M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/2168047/000123191926001665/0001231919-26-001665-index.htm
- Medaica Inc. reports $3.1M sold in a other securities (money): https://www.sec.gov/Archives/edgar/data/1856541/000110465926133490/0001104659-26-133490-index.htm

### 2026-12-02
- BellatrixBio, Inc. reports $12.4M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/2167426/000216742626000001/0002167426-26-000001-index.htm
- Nexo Therapeutics, Inc. reports $7.8M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/1955319/000195531926000003/0001955319-26-000003-index.htm
- Reprise Biomedical, Inc. reports $3.2M sold in a debt financing (money): https://www.sec.gov/Archives/edgar/data/1782236/000178223626000006/0001782236-26-000006-index.htm
- MiramBio, Inc. reports $2.8M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/2167433/000216743326000001/0002167433-26-000001-index.htm
- Great Many, Inc. reports $7.8M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/2161214/000216121426000001/0002161214-26-000001-index.htm
- BioDynamik, Inc. reports $3.5M sold in a option-based (SAFE or warrant, not stated) (money): https://www.sec.gov/Archives/edgar/data/2015593/000201559326000004/0002015593-26-000004-index.htm
- Simergent, LLC amended its offering: $9.4M sold (equity round) (money): https://www.sec.gov/Archives/edgar/data/2021363/000202136326000004/0002021363-26-000004-index.htm
- Resolute Science, Inc. amended its offering: $4.0M sold (debt financing) (money): https://www.sec.gov/Archives/edgar/data/2023638/000202363826000003/0002023638-26-000003-index.htm

### 2026-12-01
- FDA clears qCT-CAC (Qure.ai Technologies) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262558
- FDA clears Diagnocat 2D Imaging (DGNCT, LLC) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262189
- FDA clears DTX Studio Assist (Nobel Biocare AB) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262589

### 2026-11-28
- Lineage Cell Therapeutics, Inc. reports $2.1M sold in a public-company private placement (money): https://www.sec.gov/Archives/edgar/data/876343/000119312526480345/0001193125-26-480345-index.htm


## Data quality

67 of 67 checks passed.

Build: content id 457ac49f76, schema 2, generated 2026-12-05T19:17Z, workflow commit fae1dc6. Copies fetched through a cache can be minutes behind; compare the content id. Machine-readable version: briefing.json.
