# HealthSignal, December 23, 2026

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

- SEC Form D daily index: newest source record 2026-12-22; pipeline last ran 2026-12-23T17:56Z; live request ok 344 filings read, 0 unreadable
- openFDA 510(k) clearances: newest source record 2026-12-11; pipeline last ran 2026-12-23T17:54Z; live request ok 36 clearances returned by the API
- FDA AI-enabled device list: newest source record 2026-09-30; pipeline last ran 2026-12-23T17:54Z; live request ok 1709 rows read from the FDA list
- FDA 510(k) summaries: newest source record n/a; pipeline last ran 2026-12-04T06:06Z; live request blocked FDA redirects scripts to an abuse-detection page; automated reading off, manual review in use
- Fixture unit tests (no network): 70 of 70 passed at 2026-12-23T17:54Z. This does not show any source is reachable.

## Today (5 records in 5 stories)

1. **BioSkryb Genomics, Inc. reports $18.6M sold in a equity round** (money)
   - BioSkryb Genomics, Inc. reports $18.6M sold in a equity round [new | official filing | equity round | no listing or SEC reporting found (not verified private)]
     First sale 2026-12-15, filed 2026-12-22. Sold $18.6M of $30.0M offering to 33 investors. Securities: equity. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2026-12-15, filed 2026-12-22, detected 2026-12-23. Record Form D 0002170570-26-000001: https://www.sec.gov/Archives/edgar/data/2170570/000217057026000001/0002170570-26-000001-index.htm
2. **Abscopex Inc. reports $5.3M sold in a equity round** (money)
   - Abscopex Inc. reports $5.3M sold in a equity round [recent | official filing | equity round | no listing or SEC reporting found (not verified private)]
     First sale 2026-12-08, filed 2026-12-22. Sold $5.3M of $5.3M offering to 6 investors. Securities: equity. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2026-12-08, filed 2026-12-22, detected 2026-12-23. Record Form D 0002171246-26-000001: https://www.sec.gov/Archives/edgar/data/2171246/000217124626000001/0002171246-26-000001-index.htm
3. **Mediar Therapeutics, Inc. amended its offering: $37.8M sold (equity round)** (money)
   - Mediar Therapeutics, Inc. amended its offering: $37.8M sold (equity round) [historical | official filing | equity round | no listing or SEC reporting found (not verified private) | filed 362 days late]
     First sale 2025-12-10, filed 2026-12-22, 362 days after the 2025-12-25 deadline. Sold $37.8M of $75.7M offering to 18 investors. Securities: equity. Amendment to an earlier offering; the earlier amount is not in this pipeline's records. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2025-12-10, filed 2026-12-22, detected 2026-12-23. Record Form D 0001766784-26-000003: https://www.sec.gov/Archives/edgar/data/1766784/000176678426000003/0001766784-26-000003-index.htm
4. **Auron Therapeutics, Inc. amended its offering: $27.3M sold (equity round)** (money)
   - Auron Therapeutics, Inc. amended its offering: $27.3M sold (equity round) [historical | official filing | equity round | no listing or SEC reporting found (not verified private) | filed 719 days late]
     First sale 2024-12-18, filed 2026-12-22, 719 days after the 2025-01-02 deadline. Sold $27.3M of $42.3M offering to 16 investors. Securities: equity. Amendment to an earlier offering; the earlier amount is not in this pipeline's records. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2024-12-18, filed 2026-12-22, detected 2026-12-23. Record Form D 0001746139-26-000003: https://www.sec.gov/Archives/edgar/data/1746139/000174613926000003/0001746139-26-000003-index.htm
5. **Haku Bio, Inc. amended its offering: $2.0M sold (other securities)** (money)
   - Haku Bio, Inc. amended its offering: $2.0M sold (other securities) [historical | official filing | other securities | no listing or SEC reporting found (not verified private) | filed 197 days late]
     First sale 2026-05-22, filed 2026-12-22, 197 days after the 2026-06-08 deadline. Sold $2.0M of $5.0M offering to 7 investors. Securities: other (Simple Agreement for Future Equity (SAFE)). Amendment to an earlier offering; the earlier amount is not in this pipeline's records. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2026-05-22, filed 2026-12-22, detected 2026-12-23. Record Form D 0002114425-26-000004: https://www.sec.gov/Archives/edgar/data/2114425/000211442526000004/0002114425-26-000004-index.htm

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

### 2026-12-22
- Nyra Medical, Inc. reports $47.4M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/1955347/000195534726000003/0001955347-26-000003-index.htm
- Huxley Medical, Inc. amended its offering: $11.7M sold (debt financing) (money): https://www.sec.gov/Archives/edgar/data/1869701/000186970126000005/0001869701-26-000005-index.htm
- FDA clears a2z-Chest-Triage (A2z Radiology Ai, Inc.) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262768
- FDA clears Orion CXR PleuraScan Triage (v1.0) (mlHealth 360, Inc.) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261577
- FDA clears Rebrain Software Suite (v1) (Rebrain, Sas) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262577
- FDA clears NavIQ Software (Akura Medical, Inc.) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261972
- FDA clears ellumenate lung check (1.0) (Ellumen, Inc.) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261460
- FDA clears OB Access (GE Medical Systems Ultrasound & Primary Care Diagnostics, LLC) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262914
- FDA clears Rapid ICHq (iSchemaview) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262930
- FDA clears The Heart Rate and Respiratory Measurement of FaceHeart Vitals Software Development Kit (… (FaceHeart Corporation) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260395
- FDA clears ClearRead CT Aorta (Riverain Technologies, Inc.) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262261

### 2026-12-19
- Rythm Health, Inc. reports $61.6M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/2069950/000112329226001703/0001123292-26-001703-index.htm
- QurAlis Corp reports $41.0M sold in a other securities (money): https://www.sec.gov/Archives/edgar/data/1811817/000092963826004746/0000929638-26-004746-index.htm
- EdenRoc Sciences LLC reports $9.0M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/1685567/000168556726000003/0001685567-26-000003-index.htm
- Brave Health, Inc. reports $6.1M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/1951717/000149315226057372/0001493152-26-057372-index.htm
- MetaVia Inc. reports $5.0M sold in a public-company private placement (money): https://www.sec.gov/Archives/edgar/data/1638287/000208061226000078/0002080612-26-000078-index.htm
- EdenRoc Sciences LLC amended its offering: $20.4M sold (equity round) (money): https://www.sec.gov/Archives/edgar/data/1685567/000168556726000002/0001685567-26-000002-index.htm

### 2026-12-18
- VDYNE, INC. reports $105.1M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/1758658/000175865826000003/0001758658-26-000003-index.htm
- SPECIFIC BIOLOGICS INC reports $3.7M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/2168693/000153949726003354/0001539497-26-003354-index.htm
- Avvio Medical, Inc. amended its offering: $28.0M sold (other securities) (money): https://www.sec.gov/Archives/edgar/data/1672651/000167265126000001/0001672651-26-000001-index.htm
- SYNDEVRX INC amended its offering: $13.0M sold (debt financing) (money): https://www.sec.gov/Archives/edgar/data/1455364/000145536426000001/0001455364-26-000001-index.htm

### 2026-12-17
- Klothea Bio, Inc. reports $9.9M sold in a other securities (money): https://www.sec.gov/Archives/edgar/data/2042705/000204270526000008/0002042705-26-000008-index.htm
- Beckley Clinical, P.B.C. reports $8.6M sold in a other securities (money): https://www.sec.gov/Archives/edgar/data/2134887/000213488726000002/0002134887-26-000002-index.htm
- Medley Therapeutics, Inc amended its offering: $33.2M sold (other securities) (money): https://www.sec.gov/Archives/edgar/data/1907867/000190786726000002/0001907867-26-000002-index.htm

### 2026-12-16
- Federated Biologics Inc. reports $26.8M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/2130284/000213028426000003/0002130284-26-000003-index.htm
- Soar Health Inc. reports $5.0M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/1839365/000183936526000001/0001839365-26-000001-index.htm
- Dosentrx Ltd. reports $3.2M sold in a other securities (money): https://www.sec.gov/Archives/edgar/data/2121365/000212136526000002/0002121365-26-000002-index.htm
- Better Life Health, Inc. reports $50.0M sold in a other securities (money): https://www.sec.gov/Archives/edgar/data/2060240/000206024026000003/0002060240-26-000003-index.htm
- Circadian Health, Inc. amended its offering: $10.9M sold (equity round) (money): https://www.sec.gov/Archives/edgar/data/2123603/000212360326000004/0002123603-26-000004-index.htm
- Mountain View Hospital, LLC amended its offering: $7.3M sold (equity round) (money): https://www.sec.gov/Archives/edgar/data/2099108/000091228226001662/0000912282-26-001662-index.htm
- Pantera, Inc. amended its offering: $4.5M sold (option-based (SAFE or warrant, not stated)) (money): https://www.sec.gov/Archives/edgar/data/2126768/000212676826000003/0002126768-26-000003-index.htm


## Data quality

31 of 31 checks passed.

Build: content id c0d10b4382, schema 2, generated 2026-12-23T17:56Z, workflow commit f8a1679. Copies fetched through a cache can be minutes behind; compare the content id. Machine-readable version: briefing.json.
