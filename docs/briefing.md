# HealthSignal, December 16, 2026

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

- SEC Form D daily index: newest source record n/a; pipeline last ran 2026-12-16T20:17Z; live request unproven 0 filings read, 0 unreadable; no new index to read this run, so no filing was retrieved
- openFDA 510(k) clearances: newest source record 2026-12-04; pipeline last ran 2026-12-16T20:17Z; live request ok 29 clearances returned by the API
- FDA AI-enabled device list: newest source record 2026-09-30; pipeline last ran 2026-12-16T20:17Z; live request ok 1709 rows read from the FDA list
- FDA 510(k) summaries: newest source record n/a; pipeline last ran 2026-12-04T06:06Z; live request blocked FDA redirects scripts to an abuse-detection page; automated reading off, manual review in use
- Fixture unit tests (no network): 70 of 70 passed at 2026-12-16T20:17Z. This does not show any source is reachable.

## Today (7 records in 7 stories)

1. **Federated Biologics Inc. reports $26.8M sold in a equity round** (money)
   - Federated Biologics Inc. reports $26.8M sold in a equity round [recent | official filing | equity round | no listing or SEC reporting found (not verified private)]
     First sale 2026-11-30, filed 2026-12-15. Sold $26.8M of $26.8M offering to 18 investors. Securities: equity. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2026-11-30, filed 2026-12-15, detected 2026-12-16. Record Form D 0002130284-26-000003: https://www.sec.gov/Archives/edgar/data/2130284/000213028426000003/0002130284-26-000003-index.htm
2. **Soar Health Inc. reports $5.0M sold in a equity round** (money)
   - Soar Health Inc. reports $5.0M sold in a equity round [recent | official filing | equity round | no listing or SEC reporting found (not verified private)]
     First sale 2026-12-01, filed 2026-12-15. Sold $5.0M of $5.0M offering to 23 investors. Securities: equity. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2026-12-01, filed 2026-12-15, detected 2026-12-16. Record Form D 0001839365-26-000001: https://www.sec.gov/Archives/edgar/data/1839365/000183936526000001/0001839365-26-000001-index.htm
3. **Dosentrx Ltd. reports $3.2M sold in a other securities** (money)
   - Dosentrx Ltd. reports $3.2M sold in a other securities [recent | official filing | other securities | no listing or SEC reporting found (not verified private)]
     First sale 2026-11-30, filed 2026-12-15. Sold $3.2M of $5.0M offering to 21 investors. Securities: option to acquire, other (Simple Agreement for Future Equity (SAFE)). Sales commissions $149,500 to Cedar Point Capital LLC. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2026-11-30, filed 2026-12-15, detected 2026-12-16. Record Form D 0002121365-26-000002: https://www.sec.gov/Archives/edgar/data/2121365/000212136526000002/0002121365-26-000002-index.htm
4. **Better Life Health, Inc. reports $50.0M sold in a other securities** (money)
   - Better Life Health, Inc. reports $50.0M sold in a other securities [historical | official filing | other securities | no listing or SEC reporting found (not verified private) | filed 398 days late]
     First sale 2025-10-28, filed 2026-12-15, 398 days after the 2025-11-12 deadline. Sold $50.0M of $125.0M offering to 1 investors. Securities: equity, other (Series B Preferred Stock). Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2025-10-28, filed 2026-12-15, detected 2026-12-16. Record Form D 0002060240-26-000003: https://www.sec.gov/Archives/edgar/data/2060240/000206024026000003/0002060240-26-000003-index.htm
5. **Circadian Health, Inc. amended its offering: $10.9M sold (equity round)** (money)
   - Circadian Health, Inc. amended its offering: $10.9M sold (equity round) [historical | official filing | equity round | no listing or SEC reporting found (not verified private) | filed 258 days late]
     First sale 2026-03-17, filed 2026-12-15, 258 days after the 2026-04-01 deadline. Sold $10.9M of $12.0M offering to 16 investors. Securities: equity. Amendment to an earlier offering; the earlier amount is not in this pipeline's records. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2026-03-17, filed 2026-12-15, detected 2026-12-16. Record Form D 0002123603-26-000004: https://www.sec.gov/Archives/edgar/data/2123603/000212360326000004/0002123603-26-000004-index.htm
6. **Mountain View Hospital, LLC amended its offering: $7.3M sold (equity round)** (money)
   - Mountain View Hospital, LLC amended its offering: $7.3M sold (equity round) [historical | official filing | equity round | no listing or SEC reporting found (not verified private) | filed 608 days late]
     First sale 2025-04-01, filed 2026-12-15, 608 days after the 2025-04-16 deadline. Sold $7.3M of an open-ended offering to 43 investors. Securities: equity. Amendment to an earlier offering; the earlier amount is not in this pipeline's records. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2025-04-01, filed 2026-12-15, detected 2026-12-16. Record Form D 0000912282-26-001662: https://www.sec.gov/Archives/edgar/data/2099108/000091228226001662/0000912282-26-001662-index.htm
7. **Pantera, Inc. amended its offering: $4.5M sold (option-based (SAFE or warrant, not stated))** (money)
   - Pantera, Inc. amended its offering: $4.5M sold (option-based (SAFE or warrant, not stated)) [historical | official filing | option-based (SAFE or warrant, not stated) | no listing or SEC reporting found (not verified private) | filed 244 days late]
     First sale 2026-03-31, filed 2026-12-15, 244 days after the 2026-04-15 deadline. Sold $4.5M of $5.5M offering to 27 investors. Securities: option to acquire. Amendment to an earlier offering; the earlier amount is not in this pipeline's records. Ownership: no listing or SEC reporting found (not verified private).
     Dates: event 2026-03-31, filed 2026-12-15, detected 2026-12-16. Record Form D 0002126768-26-000003: https://www.sec.gov/Archives/edgar/data/2126768/000212676826000003/0002126768-26-000003-index.htm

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

### 2026-12-15
- Vivace Therapeutics, Inc. reports $151.2M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/1630575/000163057526000005/0001630575-26-000005-index.htm
- Phoenix Kinetics Holdings, Inc. reports $6.2M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/2166970/000216697026000001/0002166970-26-000001-index.htm
- Cymbiotika Inc. reports $69.8M sold in a other securities (money): https://www.sec.gov/Archives/edgar/data/2168456/000216845626000001/0002168456-26-000001-index.htm
- Magnus Medical, Inc. reports $19.0M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/2057312/000205731226000003/0002057312-26-000003-index.htm
- Goldfinch Health Inc. reports $10.6M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/1849219/000184921926000004/0001849219-26-000004-index.htm
- Archimedes Vascular, Inc. reports $9.4M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/2169698/000216969826000001/0002169698-26-000001-index.htm
- KeyCare, Inc. reports $6.6M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/1898572/000189857226000003/0001898572-26-000003-index.htm
- ADENOCYTE INC. reports $5.7M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/2167600/000121465926015209/0001214659-26-015209-index.htm
- Linus Biotechnology Inc. reports $4.0M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/1918153/000191815326000001/0001918153-26-000001-index.htm
- Balosmark, Inc. reports $2.9M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/2168397/000208061226000072/0002080612-26-000072-index.htm
- Inbox Health Corp. reports $2.0M sold in a other securities (money): https://www.sec.gov/Archives/edgar/data/1693862/000169386226000002/0001693862-26-000002-index.htm
- AJNA BioSciences PBC reports $2.5M sold in a mixed equity and debt (money): https://www.sec.gov/Archives/edgar/data/1900590/000190059026000004/0001900590-26-000004-index.htm
- Bionano Genomics, Inc. reports $25.0M sold in a public-company private placement (money): https://www.sec.gov/Archives/edgar/data/1411690/000141169026000064/0001411690-26-000064-index.htm
- Pneuma Respiratory, Inc. amended its offering: $18.9M sold (other securities) (money): https://www.sec.gov/Archives/edgar/data/1701794/000093583626000669/0000935836-26-000669-index.htm
- Biomimetics Innovations Ltd amended its offering: $4.3M sold (equity round) (money): https://www.sec.gov/Archives/edgar/data/2080802/000208080226000001/0002080802-26-000001-index.htm
- Luminary Therapeutics, Inc. amended its offering: $3.0M sold (other securities) (money): https://www.sec.gov/Archives/edgar/data/1793860/000143774926039376/0001437749-26-039376-index.htm
- FDA clears a2z-Head-Triage (A2z Radiology Ai, Inc.) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262771
- FDA clears HipCheck 3D (Stryker Endoscopy) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K263215
- FDA clears Neurophet AQUA AD Plus (Neurophet., Inc.) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262831
- FDA clears NeuroBell Luna (NeuroBell, Ltd.) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262480

### 2026-12-10
- FDA lists ECG Analysis Software (AiTiALVSD) (Medical AI Co., Ltd.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K254302
- FDA lists Spine Planning (3.0) (Brainlab SE) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262257
- FDA lists Elucid FFR-IQ (B.1) (Elucid Bioimaging, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262015
- FDA lists CAS-One IR (Cascination AG) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261225
- FDA lists Invisalign System (Align Technology, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262196
- FDA lists Aevice Wheeze Detection Module (Aevice Health Pte. , Ltd.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260140
- FDA lists Tempus ECG-MR (Tempus AI, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K254297
- FDA lists S-Patch CardioAI (Wellysis Corp.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K254255
- FDA lists CapsoView (CVV) (CapsoVision, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K254230
- FDA lists TumorSight Risk (SimBioSys, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260023
- FDA lists syngo.CT Brain Quantification (Siemens Medical Solutions USA, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260055
- FDA lists EPIQ Inspira Series Diagnostic Ultrasound System (Philips Ultrasound, LLC) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262548
- FDA lists VIRTUE QA (ProNova Solutions) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260597
- FDA lists BoneXpert (Visiana) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262390
- FDA lists OtoCompanion (Version 1.0) (Ironsides Medical, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261725
- FDA lists Rapid Platform (R6.7) (Ischemaview, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261368
- FDA lists Deterioration Index Version 2 (Epic Systems Corporation) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260008
- FDA lists SCENARIA View Phase 6.0 (Fujifilm Corporation) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261229
- FDA lists EnSite X EP System (Abbott Medical) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261729
- FDA lists a2z-Abdo-Triage (A2z Radiology Ai, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260906
- FDA lists EchoPAC Software Only / EchoPAC Plug-in (v211) (GE Medical Systems Ultrasound and Primary Care Diagnostics) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261623
- FDA lists APERTO Lucent MRI System (Fujifilm Corporation) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261283
- FDA lists Artificial Intelligence Renal Assessment (AIRA) Version 1 (Aramis Global AI Consultancies, LLC) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261677
- FDA lists SPINEsim v1.0 (Mdsim S.A.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261861
- FDA lists qCT Lung (v1.0) (Qure.Ai Technologies Pvt. , Ltd.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261517
- FDA lists CADDIE (Odin Medical Limited) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260133
- FDA lists 4DM (INVIA, LLC) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260879
- FDA lists Quicktome Software Suite (Omniscient Neurotechnology Pty, Ltd.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261795
- FDA lists ChestView US (1.1) (Gleamer) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K252486
- FDA lists ReVISION 2 (Argus Cognitive, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K251417
- FDA lists FCT iStream Phase 2 (Fujifilm Corporation) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253836
- FDA lists NextMR Spine (MRI2CT, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260525
- FDA lists Vivid Explorer/Vivid Advanced/Vivid Focus (GE Medical Systems Ultrasound and Primary Care Diagnostics) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261313
- FDA lists MAGNETOM Free.Max (Siemens Shenzhen Magnetic Resonance , Ltd.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260758
- FDA lists MULTIX Impact (Siemens Medical Solutions USA, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260488
- FDA lists Rayvolve AZchest (AZmed) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261378
- FDA lists Heartvue.Proton (Heartvue.ai, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260811
- FDA lists Ceevra Reveal 4 (Ceevra, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261595
- FDA lists Tempus ECG-PH (Tempus AI, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253699
- FDA lists uAngio AVIVA CX (Shanghai United Imaging Healthcare Co., Ltd.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253726
- FDA lists DS Core CBCT Anatomy (Dentsply Sirona) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262127
- FDA lists BoneMRI (Mriguidance B.V.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260584
- FDA lists Swoop® Portable MR Imaging® System (Hyperfine, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262622
- FDA lists Lower Limb AI (LLAI) (AI Planning Logic, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261641
- FDA lists CN-Suite (FIND Surgical Sciences Inc. D/B/A FIND Neuro) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260563
- FDA lists Transpara (2.1.0) (Screenpoint Medical B.V.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260898
- FDA lists AutoContour (RADAC V6) (Radformation, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262452
- FDA lists AIR Recon DL (GE Medical Systems) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253808
- FDA lists CadAI-B Dx (BeamWorks, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260086
- FDA lists Prostate Core (Lucida Medical, Ltd.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253794
- FDA lists EW10-EC02 Endoscopy Support Program (Fujifilm Corporation) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260567
- FDA lists Aperio iQC DX Software (Leica Biosystems Imaging, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253561
- FDA lists Venue Go (GE Medical Systems Ultrasound and Primary care Diagnostics, LLC) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261668
- FDA lists mdprostate (Mediaire GmbH) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K252571
- FDA lists Overjet Multi-Image Caries and Charting Assist (Overjet, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261059
- FDA lists CAD - Lower GI (EC07-01) (Xiamen Inno Medical Technology Co., Ltd.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K252853
- FDA lists RealGUIDE (3DIEMME SRL) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253902
- FDA lists Alturion Series Diagnostic Ultrasound System (Philips Ultrasound, LLC) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262311
- FDA lists WatchPAT SW (Itamar Medical , Ltd.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K254042
- FDA lists Affinity (Hermes Medical Solutions AB) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253835
- FDA lists MAGNETOM Flow.Elite (Siemens Healthineers AG) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260852
- FDA lists cmAngio® V2.0 (Curemetrix, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260980
- FDA lists LOGIQ Focus (GE Medical Systems Ultrasound and Primary Care Diagnostics) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261835
- FDA lists Cleerly Plaque (Cleerly, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261210
- FDA lists See-Mode Augmented Reporting Tool, Breast (SMART-B) (See-Mode Technologies Pty, Ltd.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260303
- FDA lists V8/XV8/XH8/H8/cV8/V8 ONE/XV8 ONE/XH8 ONE/H8 ONE/cV8 ONE Diagnostic Ultrasound System (Samsung Medison Co., Ltd.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261412
- FDA lists uMI Panvivo (uMI Panvivo M) (Shanghai United Imaging Healthcare Co., Ltd.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261427
- FDA lists Philips EPIQ Series Diagnostic Ultrasound System (Philips Ultrasound, LLC) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261211
- FDA lists CorVista System® with PCWP Add-On (Analytics For Life, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253576
- FDA lists MONARCH Platform (MON-000008) (Auris Health, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260382
- FDA lists SimpleScreen CRC (Freenome, LLC) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=P250029
- FDA lists DIANA (ROPCA ApS) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260192
- FDA lists Accuro 3S (Rivanna Medical, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253452
- FDA lists SwiftMR (Airs Medical, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261349
- FDA lists VELMENI for DENTISTS (V4D) 3D (Velmeni, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K254096
- FDA lists CardIQ Suite (GE Medical Systems SCS) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253770
- FDA lists Sleep Apnea Feature (v2.0) (Samsung Electronics Co., Ltd.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261011
- FDA lists Hi-D Imaging 4TAVR (Hi-D Imaging AG) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261535
- FDA lists Natural Cycles (Natural Cycles Nordic AB) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253694
- FDA lists WRAP System (Huneo, LLC) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260050
- FDA lists Better Diagnostics Dental Assist (BDDA) Version 1.0 (Better Diagnostics AI Corp.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260851
- FDA lists SkeletonPlanner (UPlanner B.V. - Presurgeo) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260206
- FDA lists ThinkSono Guidance (ThinkSono GmbH) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260338
- FDA lists Rapid Vessel Occlusion (Rapid VO) (iSchemaview) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261085
- FDA lists AI Contouring (VA10A) (Varian Medical Systems) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261306
- FDA lists ScioCardio ECG Analysis Platform (Synergen Technology Labs, LLC) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K252978
- FDA lists HYDROS Robotic System (HY1000) (Procept Biorobotics) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260723
- FDA lists 3D-Anywhere (Provect.AI) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253899
- FDA lists CXRDetectAI (Neurocareai, Inc. (Dba Savelife.Ai)) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253751
- FDA lists InferOperate Suite (Beijing Infervision Healthcare Medical Technology Co., Ltd.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260973
- FDA lists iPredict-DR (iHealthscreen, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253704
- FDA lists ILR ECG Analyzer (IM007) (Implicity, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253463
- FDA lists Koios DS (3.8) (Koios Medical, Inc.) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253884
- FDA lists OncoStudio (Oncosoft. Inc.,) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260528
- FDA lists OTS Hip (Ortoma AB) as AI-enabled (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261852


## Data quality

43 of 43 checks passed.

Build: content id 037a78b819, schema 2, generated 2026-12-16T20:17Z, workflow commit 05e68b5. Copies fetched through a cache can be minutes behind; compare the content id. Machine-readable version: briefing.json.
