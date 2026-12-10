# HealthSignal, December 10, 2026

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

- SEC Form D daily index: newest source record n/a; pipeline last ran 2026-12-10T01:30Z; live request unproven 0 filings read, 0 unreadable; daily index not retrieved for 2026-12-07 (HTTP 403), 2026-12-08 (HTTP 403), 2026-12-09 (HTTP 403)
- openFDA 510(k) clearances: newest source record 2026-11-29; pipeline last ran 2026-12-10T01:30Z; live request ok 25 clearances returned by the API
- FDA AI-enabled device list: newest source record 2026-09-30; pipeline last ran 2026-12-10T01:30Z; live request ok 1709 rows read from the FDA list
- FDA 510(k) summaries: newest source record n/a; pipeline last ran 2026-12-04T06:06Z; live request blocked FDA redirects scripts to an abuse-detection page; automated reading off, manual review in use
- Fixture unit tests (no network): 70 of 70 passed at 2026-12-10T01:30Z. This does not show any source is reachable.

## Today (95 records in 83 stories)

1. **FDA lists ECG Analysis Software (AiTiALVSD) (Medical AI Co., Ltd.) as AI-enabled** (rules)
   - FDA lists ECG Analysis Software (AiTiALVSD) (Medical AI Co., Ltd.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Cardiovascular. Product code QYE.
     Dates: event 2026-09-30, filed None, detected 2026-12-10. Record K254302: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K254302
2. **FDA lists Spine Planning (3.0) (Brainlab SE) as AI-enabled** (rules)
   - FDA lists Spine Planning (3.0) (Brainlab SE) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Neurology. Product code OLO.
     Dates: event 2026-09-30, filed None, detected 2026-12-10. Record K262257: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262257
3. **FDA lists Elucid FFR-IQ (B.1) (Elucid Bioimaging, Inc.) as AI-enabled** (rules)
   - FDA lists Elucid FFR-IQ (B.1) (Elucid Bioimaging, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Cardiovascular. Product code PJA.
     Dates: event 2026-09-29, filed None, detected 2026-12-10. Record K262015: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262015
4. **FDA lists CAS-One IR (Cascination AG) as AI-enabled** (rules)
   - FDA lists CAS-One IR (Cascination AG) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code JAK.
     Dates: event 2026-09-29, filed None, detected 2026-12-10. Record K261225: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261225
5. **FDA lists Invisalign System (Align Technology, Inc.) as AI-enabled** (rules)
   - FDA lists Invisalign System (Align Technology, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Dental. Product code PNN.
     Dates: event 2026-09-25, filed None, detected 2026-12-10. Record K262196: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262196
6. **FDA lists Aevice Wheeze Detection Module (Aevice Health Pte. , Ltd.) as AI-enabled** (rules)
   - FDA lists Aevice Wheeze Detection Module (Aevice Health Pte. , Ltd.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Anesthesiology. Product code PHZ.
     Dates: event 2026-09-25, filed None, detected 2026-12-10. Record K260140: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260140
7. **Tempus AI, Inc.: 2 FDA clearances** (rules)
   - FDA lists Tempus ECG-MR (Tempus AI, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Cardiovascular. Product code SBQ.
     Dates: event 2026-09-25, filed None, detected 2026-12-10. Record K254297: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K254297
   - FDA lists Tempus ECG-PH (Tempus AI, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Cardiovascular. Product code SAT.
     Dates: event 2026-08-21, filed None, detected 2026-12-10. Record K253699: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253699
8. **FDA lists S-Patch CardioAI (Wellysis Corp.) as AI-enabled** (rules)
   - FDA lists S-Patch CardioAI (Wellysis Corp.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Cardiovascular. Product code DPS.
     Dates: event 2026-09-25, filed None, detected 2026-12-10. Record K254255: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K254255
9. **FDA lists CapsoView (CVV) (CapsoVision, Inc.) as AI-enabled** (rules)
   - FDA lists CapsoView (CVV) (CapsoVision, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Gastroenterology-Urology. Product code QZF.
     Dates: event 2026-09-25, filed None, detected 2026-12-10. Record K254230: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K254230
10. **FDA lists TumorSight Risk (SimBioSys, Inc.) as AI-enabled** (rules)
   - FDA lists TumorSight Risk (SimBioSys, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Pathology. Product code SHW.
     Dates: event 2026-09-25, filed None, detected 2026-12-10. Record K260023: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260023
11. **Siemens Medical Solutions USA, Inc.: 2 FDA clearances** (rules)
   - FDA lists syngo.CT Brain Quantification (Siemens Medical Solutions USA, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-09-25, filed None, detected 2026-12-10. Record K260055: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260055
   - FDA lists MULTIX Impact (Siemens Medical Solutions USA, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code KPR.
     Dates: event 2026-08-31, filed None, detected 2026-12-10. Record K260488: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260488
12. **Philips Ultrasound, LLC: 3 FDA clearances** (rules)
   - FDA lists EPIQ Inspira Series Diagnostic Ultrasound System (Philips Ultrasound, LLC) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code IYN.
     Dates: event 2026-09-25, filed None, detected 2026-12-10. Record K262548: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262548
   - FDA lists Alturion Series Diagnostic Ultrasound System (Philips Ultrasound, LLC) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code IYN.
     Dates: event 2026-08-04, filed None, detected 2026-12-10. Record K262311: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262311
   - FDA lists Philips EPIQ Series Diagnostic Ultrasound System (Philips Ultrasound, LLC) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code IYN.
     Dates: event 2026-07-27, filed None, detected 2026-12-10. Record K261211: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261211
13. **FDA lists VIRTUE QA (ProNova Solutions) as AI-enabled** (rules)
   - FDA lists VIRTUE QA (ProNova Solutions) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code LHN.
     Dates: event 2026-09-23, filed None, detected 2026-12-10. Record K260597: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260597
14. **FDA lists BoneXpert (Visiana) as AI-enabled** (rules)
   - FDA lists BoneXpert (Visiana) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-09-22, filed None, detected 2026-12-10. Record K262390: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262390
15. **FDA lists OtoCompanion (Version 1.0) (Ironsides Medical, Inc.) as AI-enabled** (rules)
   - FDA lists OtoCompanion (Version 1.0) (Ironsides Medical, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Ear Nose & Throat. Product code SHL.
     Dates: event 2026-09-21, filed None, detected 2026-12-10. Record K261725: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261725
16. **Ischemaview, Inc.: 2 FDA clearances** (rules)
   - FDA lists Rapid Platform (R6.7) (Ischemaview, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-09-21, filed None, detected 2026-12-10. Record K261368: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261368
   - FDA lists Rapid Vessel Occlusion (Rapid VO) (iSchemaview) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QAS.
     Dates: event 2026-07-13, filed None, detected 2026-12-10. Record K261085: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261085
17. **FDA lists Deterioration Index Version 2 (Epic Systems Corporation) as AI-enabled** (rules)
   - FDA lists Deterioration Index Version 2 (Epic Systems Corporation) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Cardiovascular. Product code QNL.
     Dates: event 2026-09-18, filed None, detected 2026-12-10. Record K260008: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260008
18. **Fujifilm Corporation: 4 FDA clearances** (rules)
   - FDA lists SCENARIA View Phase 6.0 (Fujifilm Corporation) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code JAK.
     Dates: event 2026-09-18, filed None, detected 2026-12-10. Record K261229: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261229
   - FDA lists APERTO Lucent MRI System (Fujifilm Corporation) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code LNH.
     Dates: event 2026-09-16, filed None, detected 2026-12-10. Record K261283: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261283
   - FDA lists FCT iStream Phase 2 (Fujifilm Corporation) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code JAK.
     Dates: event 2026-09-04, filed None, detected 2026-12-10. Record K253836: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253836
   - FDA lists EW10-EC02 Endoscopy Support Program (Fujifilm Corporation) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Gastroenterology-Urology. Product code QNP.
     Dates: event 2026-08-07, filed None, detected 2026-12-10. Record K260567: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260567
19. **FDA lists EnSite X EP System (Abbott Medical) as AI-enabled** (rules)
   - FDA lists EnSite X EP System (Abbott Medical) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Cardiovascular. Product code DQK.
     Dates: event 2026-09-17, filed None, detected 2026-12-10. Record K261729: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261729
20. **FDA lists a2z-Abdo-Triage (A2z Radiology Ai, Inc.) as AI-enabled** (rules)
   - FDA lists a2z-Abdo-Triage (A2z Radiology Ai, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QAS.
     Dates: event 2026-09-16, filed None, detected 2026-12-10. Record K260906: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260906
21. **GE Medical Systems Ultrasound and Primary Care Diagnostics: 4 FDA clearances** (rules)
   - FDA lists EchoPAC Software Only / EchoPAC Plug-in (v211) (GE Medical Systems Ultrasound and Primary Care Diagnostics) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-09-16, filed None, detected 2026-12-10. Record K261623: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261623
   - FDA lists Vivid Explorer/Vivid Advanced/Vivid Focus (GE Medical Systems Ultrasound and Primary Care Diagnostics) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code IYN.
     Dates: event 2026-09-02, filed None, detected 2026-12-10. Record K261313: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261313
   - FDA lists Venue Go (GE Medical Systems Ultrasound and Primary care Diagnostics, LLC) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code IYN.
     Dates: event 2026-08-07, filed None, detected 2026-12-10. Record K261668: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261668
   - FDA lists LOGIQ Focus (GE Medical Systems Ultrasound and Primary Care Diagnostics) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code IYN.
     Dates: event 2026-07-30, filed None, detected 2026-12-10. Record K261835: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261835
22. **FDA lists Artificial Intelligence Renal Assessment (AIRA) Version 1 (Aramis Global AI Consultancies, LLC) as AI-enabled** (rules)
   - FDA lists Artificial Intelligence Renal Assessment (AIRA) Version 1 (Aramis Global AI Consultancies, LLC) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-09-15, filed None, detected 2026-12-10. Record K261677: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261677
23. **FDA lists SPINEsim v1.0 (Mdsim S.A.) as AI-enabled** (rules)
   - FDA lists SPINEsim v1.0 (Mdsim S.A.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code LLZ.
     Dates: event 2026-09-15, filed None, detected 2026-12-10. Record K261861: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261861
24. **FDA lists qCT Lung (v1.0) (Qure.Ai Technologies Pvt. , Ltd.) as AI-enabled** (rules)
   - FDA lists qCT Lung (v1.0) (Qure.Ai Technologies Pvt. , Ltd.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QDQ.
     Dates: event 2026-09-14, filed None, detected 2026-12-10. Record K261517: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261517
25. **FDA lists CADDIE (Odin Medical Limited) as AI-enabled** (rules)
   - FDA lists CADDIE (Odin Medical Limited) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Gastroenterology-Urology. Product code QNP.
     Dates: event 2026-09-12, filed None, detected 2026-12-10. Record K260133: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260133
26. **FDA lists 4DM (INVIA, LLC) as AI-enabled** (rules)
   - FDA lists 4DM (INVIA, LLC) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-09-10, filed None, detected 2026-12-10. Record K260879: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260879
27. **FDA lists Quicktome Software Suite (Omniscient Neurotechnology Pty, Ltd.) as AI-enabled** (rules)
   - FDA lists Quicktome Software Suite (Omniscient Neurotechnology Pty, Ltd.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-09-10, filed None, detected 2026-12-10. Record K261795: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261795
28. **FDA lists ChestView US (1.1) (Gleamer) as AI-enabled** (rules)
   - FDA lists ChestView US (1.1) (Gleamer) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code MYN.
     Dates: event 2026-09-09, filed None, detected 2026-12-10. Record K252486: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K252486
29. **FDA lists ReVISION 2 (Argus Cognitive, Inc.) as AI-enabled** (rules)
   - FDA lists ReVISION 2 (Argus Cognitive, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-09-09, filed None, detected 2026-12-10. Record K251417: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K251417
30. **FDA lists NextMR Spine (MRI2CT, Inc.) as AI-enabled** (rules)
   - FDA lists NextMR Spine (MRI2CT, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-09-04, filed None, detected 2026-12-10. Record K260525: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260525
31. **FDA lists MAGNETOM Free.Max (Siemens Shenzhen Magnetic Resonance , Ltd.) as AI-enabled** (rules)
   - FDA lists MAGNETOM Free.Max (Siemens Shenzhen Magnetic Resonance , Ltd.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code LNH.
     Dates: event 2026-09-01, filed None, detected 2026-12-10. Record K260758: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260758
32. **FDA lists Rayvolve AZchest (AZmed) as AI-enabled** (rules)
   - FDA lists Rayvolve AZchest (AZmed) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QBS.
     Dates: event 2026-08-28, filed None, detected 2026-12-10. Record K261378: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261378
33. **FDA lists Heartvue.Proton (Heartvue.ai, Inc.) as AI-enabled** (rules)
   - FDA lists Heartvue.Proton (Heartvue.ai, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-08-26, filed None, detected 2026-12-10. Record K260811: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260811
34. **FDA lists Ceevra Reveal 4 (Ceevra, Inc.) as AI-enabled** (rules)
   - FDA lists Ceevra Reveal 4 (Ceevra, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-08-25, filed None, detected 2026-12-10. Record K261595: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261595
35. **Shanghai United Imaging Healthcare Co., Ltd.: 2 FDA clearances** (rules)
   - FDA lists uAngio AVIVA CX (Shanghai United Imaging Healthcare Co., Ltd.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code OWB.
     Dates: event 2026-08-21, filed None, detected 2026-12-10. Record K253726: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253726
   - FDA lists uMI Panvivo (uMI Panvivo M) (Shanghai United Imaging Healthcare Co., Ltd.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code KPS.
     Dates: event 2026-07-28, filed None, detected 2026-12-10. Record K261427: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261427
36. **FDA lists DS Core CBCT Anatomy (Dentsply Sirona) as AI-enabled** (rules)
   - FDA lists DS Core CBCT Anatomy (Dentsply Sirona) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-08-21, filed None, detected 2026-12-10. Record K262127: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262127
37. **FDA lists BoneMRI (Mriguidance B.V.) as AI-enabled** (rules)
   - FDA lists BoneMRI (Mriguidance B.V.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-08-21, filed None, detected 2026-12-10. Record K260584: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260584
38. **FDA lists Swoop® Portable MR Imaging® System (Hyperfine, Inc.) as AI-enabled** (rules)
   - FDA lists Swoop® Portable MR Imaging® System (Hyperfine, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code LNH.
     Dates: event 2026-08-19, filed None, detected 2026-12-10. Record K262622: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262622
39. **FDA lists Lower Limb AI (LLAI) (AI Planning Logic, Inc.) as AI-enabled** (rules)
   - FDA lists Lower Limb AI (LLAI) (AI Planning Logic, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-08-18, filed None, detected 2026-12-10. Record K261641: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261641
40. **FDA lists CN-Suite (FIND Surgical Sciences Inc. D/B/A FIND Neuro) as AI-enabled** (rules)
   - FDA lists CN-Suite (FIND Surgical Sciences Inc. D/B/A FIND Neuro) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Neurology. Product code OLX.
     Dates: event 2026-08-16, filed None, detected 2026-12-10. Record K260563: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260563
41. **FDA lists Transpara (2.1.0) (Screenpoint Medical B.V.) as AI-enabled** (rules)
   - FDA lists Transpara (2.1.0) (Screenpoint Medical B.V.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QDQ.
     Dates: event 2026-08-14, filed None, detected 2026-12-10. Record K260898: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260898
42. **FDA lists AutoContour (RADAC V6) (Radformation, Inc.) as AI-enabled** (rules)
   - FDA lists AutoContour (RADAC V6) (Radformation, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QKB.
     Dates: event 2026-08-14, filed None, detected 2026-12-10. Record K262452: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262452
43. **FDA lists AIR Recon DL (GE Medical Systems) as AI-enabled** (rules)
   - FDA lists AIR Recon DL (GE Medical Systems) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code LNH.
     Dates: event 2026-08-13, filed None, detected 2026-12-10. Record K253808: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253808
44. **FDA lists CadAI-B Dx (BeamWorks, Inc.) as AI-enabled** (rules)
   - FDA lists CadAI-B Dx (BeamWorks, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QDQ.
     Dates: event 2026-08-12, filed None, detected 2026-12-10. Record K260086: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260086
45. **FDA lists Prostate Core (Lucida Medical, Ltd.) as AI-enabled** (rules)
   - FDA lists Prostate Core (Lucida Medical, Ltd.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-08-10, filed None, detected 2026-12-10. Record K253794: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253794
46. **FDA lists Aperio iQC DX Software (Leica Biosystems Imaging, Inc.) as AI-enabled** (rules)
   - FDA lists Aperio iQC DX Software (Leica Biosystems Imaging, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Pathology. Product code SIX.
     Dates: event 2026-08-07, filed None, detected 2026-12-10. Record K253561: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253561
47. **FDA lists mdprostate (Mediaire GmbH) as AI-enabled** (rules)
   - FDA lists mdprostate (Mediaire GmbH) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-08-07, filed None, detected 2026-12-10. Record K252571: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K252571
48. **FDA lists Overjet Multi-Image Caries and Charting Assist (Overjet, Inc.) as AI-enabled** (rules)
   - FDA lists Overjet Multi-Image Caries and Charting Assist (Overjet, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code MYN.
     Dates: event 2026-08-06, filed None, detected 2026-12-10. Record K261059: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261059
49. **FDA lists CAD - Lower GI (EC07-01) (Xiamen Inno Medical Technology Co., Ltd.) as AI-enabled** (rules)
   - FDA lists CAD - Lower GI (EC07-01) (Xiamen Inno Medical Technology Co., Ltd.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Gastroenterology-Urology. Product code QNP.
     Dates: event 2026-08-05, filed None, detected 2026-12-10. Record K252853: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K252853
50. **FDA lists RealGUIDE (3DIEMME SRL) as AI-enabled** (rules)
   - FDA lists RealGUIDE (3DIEMME SRL) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-08-04, filed None, detected 2026-12-10. Record K253902: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253902
51. **FDA lists WatchPAT SW (Itamar Medical , Ltd.) as AI-enabled** (rules)
   - FDA lists WatchPAT SW (Itamar Medical , Ltd.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Anesthesiology. Product code MNR.
     Dates: event 2026-07-31, filed None, detected 2026-12-10. Record K254042: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K254042
52. **FDA lists Affinity (Hermes Medical Solutions AB) as AI-enabled** (rules)
   - FDA lists Affinity (Hermes Medical Solutions AB) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-07-31, filed None, detected 2026-12-10. Record K253835: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253835
53. **FDA lists MAGNETOM Flow.Elite (Siemens Healthineers AG) as AI-enabled** (rules)
   - FDA lists MAGNETOM Flow.Elite (Siemens Healthineers AG) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code LNH.
     Dates: event 2026-07-31, filed None, detected 2026-12-10. Record K260852: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260852
54. **FDA lists cmAngio® V2.0 (Curemetrix, Inc.) as AI-enabled** (rules)
   - FDA lists cmAngio® V2.0 (Curemetrix, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-07-30, filed None, detected 2026-12-10. Record K260980: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260980
55. **FDA lists Cleerly Plaque (Cleerly, Inc.) as AI-enabled** (rules)
   - FDA lists Cleerly Plaque (Cleerly, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-07-29, filed None, detected 2026-12-10. Record K261210: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261210
56. **FDA lists See-Mode Augmented Reporting Tool, Breast (SMART-B) (See-Mode Technologies Pty, Ltd.) as AI-enabled** (rules)
   - FDA lists See-Mode Augmented Reporting Tool, Breast (SMART-B) (See-Mode Technologies Pty, Ltd.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QDQ.
     Dates: event 2026-07-28, filed None, detected 2026-12-10. Record K260303: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260303
57. **FDA lists V8/XV8/XH8/H8/cV8/V8 ONE/XV8 ONE/XH8 ONE/H8 ONE/cV8 ONE Diagnostic Ultrasound System (Samsung Medison Co., Ltd.) as AI-enabled** (rules)
   - FDA lists V8/XV8/XH8/H8/cV8/V8 ONE/XV8 ONE/XH8 ONE/H8 ONE/cV8 ONE Diagnostic Ultrasound System (Samsung Medison Co., Ltd.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code IYN.
     Dates: event 2026-07-28, filed None, detected 2026-12-10. Record K261412: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261412
58. **FDA lists CorVista System® with PCWP Add-On (Analytics For Life, Inc.) as AI-enabled** (rules)
   - FDA lists CorVista System® with PCWP Add-On (Analytics For Life, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Cardiovascular. Product code DQK.
     Dates: event 2026-07-26, filed None, detected 2026-12-10. Record K253576: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253576
59. **FDA lists MONARCH Platform (MON-000008) (Auris Health, Inc.) as AI-enabled** (rules)
   - FDA lists MONARCH Platform (MON-000008) (Auris Health, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Ear Nose & Throat. Product code EOQ.
     Dates: event 2026-07-25, filed None, detected 2026-12-10. Record K260382: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260382
60. **FDA lists SimpleScreen CRC (Freenome, LLC) as AI-enabled** (rules)
   - FDA lists SimpleScreen CRC (Freenome, LLC) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Molecular Genetics. Product code PHP.
     Dates: event 2026-07-24, filed None, detected 2026-12-10. Record P250029: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=P250029
61. **FDA lists DIANA (ROPCA ApS) as AI-enabled** (rules)
   - FDA lists DIANA (ROPCA ApS) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-07-24, filed None, detected 2026-12-10. Record K260192: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260192
62. **FDA lists Accuro 3S (Rivanna Medical, Inc.) as AI-enabled** (rules)
   - FDA lists Accuro 3S (Rivanna Medical, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code IYO.
     Dates: event 2026-07-24, filed None, detected 2026-12-10. Record K253452: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253452
63. **FDA lists SwiftMR (Airs Medical, Inc.) as AI-enabled** (rules)
   - FDA lists SwiftMR (Airs Medical, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-07-24, filed None, detected 2026-12-10. Record K261349: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261349
64. **FDA lists VELMENI for DENTISTS (V4D) 3D (Velmeni, Inc.) as AI-enabled** (rules)
   - FDA lists VELMENI for DENTISTS (V4D) 3D (Velmeni, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-07-23, filed None, detected 2026-12-10. Record K254096: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K254096
65. **FDA lists CardIQ Suite (GE Medical Systems SCS) as AI-enabled** (rules)
   - FDA lists CardIQ Suite (GE Medical Systems SCS) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code JAK.
     Dates: event 2026-07-21, filed None, detected 2026-12-10. Record K253770: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253770
66. **FDA lists Sleep Apnea Feature (v2.0) (Samsung Electronics Co., Ltd.) as AI-enabled** (rules)
   - FDA lists Sleep Apnea Feature (v2.0) (Samsung Electronics Co., Ltd.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Anesthesiology. Product code QZW.
     Dates: event 2026-07-20, filed None, detected 2026-12-10. Record K261011: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261011
67. **FDA lists Hi-D Imaging 4TAVR (Hi-D Imaging AG) as AI-enabled** (rules)
   - FDA lists Hi-D Imaging 4TAVR (Hi-D Imaging AG) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-07-20, filed None, detected 2026-12-10. Record K261535: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261535
68. **FDA lists Natural Cycles (Natural Cycles Nordic AB) as AI-enabled** (rules)
   - FDA lists Natural Cycles (Natural Cycles Nordic AB) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Obstetrics and Gynecology. Product code PYT.
     Dates: event 2026-07-17, filed None, detected 2026-12-10. Record K253694: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253694
69. **FDA lists WRAP System (Huneo, LLC) as AI-enabled** (rules)
   - FDA lists WRAP System (Huneo, LLC) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Anesthesiology. Product code MNR.
     Dates: event 2026-07-15, filed None, detected 2026-12-10. Record K260050: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260050
70. **FDA lists Better Diagnostics Dental Assist (BDDA) Version 1.0 (Better Diagnostics AI Corp.) as AI-enabled** (rules)
   - FDA lists Better Diagnostics Dental Assist (BDDA) Version 1.0 (Better Diagnostics AI Corp.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code MYN.
     Dates: event 2026-07-15, filed None, detected 2026-12-10. Record K260851: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260851
71. **FDA lists SkeletonPlanner (UPlanner B.V. - Presurgeo) as AI-enabled** (rules)
   - FDA lists SkeletonPlanner (UPlanner B.V. - Presurgeo) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-07-15, filed None, detected 2026-12-10. Record K260206: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260206
72. **FDA lists ThinkSono Guidance (ThinkSono GmbH) as AI-enabled** (rules)
   - FDA lists ThinkSono Guidance (ThinkSono GmbH) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QJU.
     Dates: event 2026-07-15, filed None, detected 2026-12-10. Record K260338: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260338
73. **FDA lists AI Contouring (VA10A) (Varian Medical Systems) as AI-enabled** (rules)
   - FDA lists AI Contouring (VA10A) (Varian Medical Systems) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QKB.
     Dates: event 2026-07-10, filed None, detected 2026-12-10. Record K261306: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261306
74. **FDA lists ScioCardio ECG Analysis Platform (Synergen Technology Labs, LLC) as AI-enabled** (rules)
   - FDA lists ScioCardio ECG Analysis Platform (Synergen Technology Labs, LLC) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Cardiovascular. Product code DQK.
     Dates: event 2026-07-09, filed None, detected 2026-12-10. Record K252978: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K252978
75. **FDA lists HYDROS Robotic System (HY1000) (Procept Biorobotics) as AI-enabled** (rules)
   - FDA lists HYDROS Robotic System (HY1000) (Procept Biorobotics) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: General and Plastic Surgery. Product code PZP.
     Dates: event 2026-07-09, filed None, detected 2026-12-10. Record K260723: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260723
76. **FDA lists 3D-Anywhere (Provect.AI) as AI-enabled** (rules)
   - FDA lists 3D-Anywhere (Provect.AI) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code LLZ.
     Dates: event 2026-07-09, filed None, detected 2026-12-10. Record K253899: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253899
77. **FDA lists CXRDetectAI (Neurocareai, Inc. (Dba Savelife.Ai)) as AI-enabled** (rules)
   - FDA lists CXRDetectAI (Neurocareai, Inc. (Dba Savelife.Ai)) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QFM.
     Dates: event 2026-07-08, filed None, detected 2026-12-10. Record K253751: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253751
78. **FDA lists InferOperate Suite (Beijing Infervision Healthcare Medical Technology Co., Ltd.) as AI-enabled** (rules)
   - FDA lists InferOperate Suite (Beijing Infervision Healthcare Medical Technology Co., Ltd.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QIH.
     Dates: event 2026-07-07, filed None, detected 2026-12-10. Record K260973: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260973
79. **FDA lists iPredict-DR (iHealthscreen, Inc.) as AI-enabled** (rules)
   - FDA lists iPredict-DR (iHealthscreen, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Ophthalmic. Product code PIB.
     Dates: event 2026-07-02, filed None, detected 2026-12-10. Record K253704: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253704
80. **FDA lists ILR ECG Analyzer (IM007) (Implicity, Inc.) as AI-enabled** (rules)
   - FDA lists ILR ECG Analyzer (IM007) (Implicity, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Cardiovascular. Product code DQK.
     Dates: event 2026-07-02, filed None, detected 2026-12-10. Record K253463: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253463
81. **FDA lists Koios DS (3.8) (Koios Medical, Inc.) as AI-enabled** (rules)
   - FDA lists Koios DS (3.8) (Koios Medical, Inc.) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code POK.
     Dates: event 2026-07-02, filed None, detected 2026-12-10. Record K253884: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253884
82. **FDA lists OncoStudio (Oncosoft. Inc.,) as AI-enabled** (rules)
   - FDA lists OncoStudio (Oncosoft. Inc.,) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Radiology. Product code QKB.
     Dates: event 2026-07-02, filed None, detected 2026-12-10. Record K260528: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260528
83. **FDA lists OTS Hip (Ortoma AB) as AI-enabled** (rules)
   - FDA lists OTS Hip (Ortoma AB) as AI-enabled [historical | fda_listed]
     On FDA's AI-enabled device list. Specialty: Neurology. Product code OLO.
     Dates: event 2026-07-01, filed None, detected 2026-12-10. Record K261852: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261852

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

### 2026-12-08
- FDA clears Visage AI Mammography (Visage Imaging GmbH) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K252918
- FDA clears B-Right Views (v2) (Brightheart) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262499
- FDA clears uOmnispace.MI (Shanghai United Imaging Healthcare Co., Ltd.) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261750
- FDA clears Sonic DL (GE Medical Systems, LLC) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261527
- FDA clears Rapid Aortic Dissection A, Rapid Aortic Dissection B (iSchemaview) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262882
- FDA clears AISAP Abdomen (Aisap) (rules): https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262719

### 2026-12-05
- Adara Therapeutics, LLC reports $3.5M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/2168139/000216813926000001/0002168139-26-000001-index.htm
- Jana Care, Inc. reports $2.1M sold in a other securities (money): https://www.sec.gov/Archives/edgar/data/1696563/000169656326000005/0001696563-26-000005-index.htm
- PeopleOne Health, Inc. reports $35.1M sold in a other securities (money): https://www.sec.gov/Archives/edgar/data/1681977/000168197726000006/0001681977-26-000006-index.htm
- MediBeacon Inc. reports $8.5M sold in a other securities (money): https://www.sec.gov/Archives/edgar/data/1601807/000160180726000004/0001601807-26-000004-index.htm
- PacePoint Medical Inc. reports $5.8M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/2168588/000216858826000001/0002168588-26-000001-index.htm
- Concerto Biosciences, Inc. reports $5.2M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/1918491/000191849126000002/0001918491-26-000002-index.htm
- BigRiver Systems, Inc. reports $2.0M sold in a other securities (money): https://www.sec.gov/Archives/edgar/data/2168683/000216868326000001/0002168683-26-000001-index.htm
- MediBeacon Inc. reports $13.3M sold in a other securities (money): https://www.sec.gov/Archives/edgar/data/1601807/000160180726000003/0001601807-26-000003-index.htm
- PeopleOne Health, Inc. reports $8.8M sold in a option-based (SAFE or warrant, not stated) (money): https://www.sec.gov/Archives/edgar/data/1681977/000168197726000005/0001681977-26-000005-index.htm
- Sivotec, Inc. reports $7.2M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/2167670/000137647426000744/0001376474-26-000744-index.htm
- Dualitas Therapeutics, Inc. amended its offering: $56.6M sold (equity round) (money): https://www.sec.gov/Archives/edgar/data/2091994/000123191926001674/0001231919-26-001674-index.htm

### 2026-12-04
- ExtRNA, Inc. reports $19.0M sold in a other securities (money): https://www.sec.gov/Archives/edgar/data/2168463/000216846326000001/0002168463-26-000001-index.htm
- Ventaris Surgical, Inc. reports $18.0M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/2109704/000123191926001667/0001231919-26-001667-index.htm
- Ceresti Health, Inc. amended its offering: $16.0M sold (equity round) (money): https://www.sec.gov/Archives/edgar/data/1748143/000174814326000002/0001748143-26-000002-index.htm

### 2026-12-03
- Traversal Health, Inc. reports $37.0M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/2167471/000216747126000001/0002167471-26-000001-index.htm
- Flintspark Therapeutics, Inc. reports $15.0M sold in a equity round (money): https://www.sec.gov/Archives/edgar/data/2168047/000123191926001665/0001231919-26-001665-index.htm
- Medaica Inc. reports $3.1M sold in a other securities (money): https://www.sec.gov/Archives/edgar/data/1856541/000110465926133490/0001104659-26-133490-index.htm


## Data quality

381 of 381 checks passed.

Build: content id 8c80a3e4ae, schema 2, generated 2026-12-10T01:30Z, workflow commit ee5b6df. Copies fetched through a cache can be minutes behind; compare the content id. Machine-readable version: briefing.json.
