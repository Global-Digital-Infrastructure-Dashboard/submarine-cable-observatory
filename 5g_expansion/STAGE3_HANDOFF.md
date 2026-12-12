# Stage 3 handoff (census coding): read this first in a fresh session

Updated 2026-12-11 (follow-up pass in progress; see the next section first).

## Follow-up pass 2 (started 2026-12-11; user's order, commit after each step; search limit 200 per session)
Steps: 1 settle five questions with existing rules; 2 GSA-comparable count breakdown and filters; 3 Broadnet RAN tender and
NPS/SKT checks; 4 Excel workbook (the user's message was cut off at 'a tab for': layout to confirm); 5-6 not received.
- **Step 1 done** (user rulings 2026-12-11, not for Shen):
  - Afrihost kept (fixed-wireless only). 'No retail ISPs on a fixed-wireless network' was the user's instruction to keep NBN's
    ISPs out, not Shen's rule; Comsol is a network she named, so its retailers get rows (census_list.py comment + NOT_ADDED).
  - Aeronet -> check list (census_list.FOLLOWUP_CHECK; coded row kept with new sample_status 'check', schema.SAMPLE_STATUS).
  - NPPF Bhutan: no stake. NPPF AR 2025 p.30 (data/5g_direct/fu2/nppf_ar2025.pdf, 1 search + direct download) lists only its
    Company Secretary's directorship in Tashi InfoCom; no shareholding named -> note on the Tashicell row.
  - Veloso NET stays main, sample_status_note 'regional licence' (sells a R$50 postpaid 5G plan to the public locally).
  - OpNet: note 'fixed-wireless only; network transferred to WindTre, Aug 2024'; out of the GSA-comparable count.
  - Still for Shen: the King's U Mobile stake; legal monopolies coded at 100%; the CMS law-firm guide for restriction values.
  Check: 408 operators (403 main, 4 pilot_only, 1 check), 366 stakes, 667 RAN rows; GSA-comparable (old filter) 388 in 154.
  Searches this session: 1.
- **Step 2 done.** The 2026-12-08 filters (mobile only, launched by 18 Aug 2026, separate operator, full launch; one-off hand
  lists in that session's script) were never put in build_panel.py: from 2026-12-09 it filtered only main / network model /
  merged, hence 390 in 154. Restored as `gsa_comparable.py` (rules over coded data; LAUNCH_2026 must date every 2026 row or
  --check fails). Now: start 393 in 155; -12 FWA-only; -9 launched after 18 Aug (Orange Liberia, Gabon x2, Russia x4,
  Mattel, Rimatel); -5 merged/transferred/no retailer (TRM, APT, Taiwan Star, NGIC, UScellular); -6 soft/limited (the
  2026-12-08 five + iez!, one town via one ISP) -> **361 in 147** (31 with launch ND among them). With the five counted
  (Stage 3 read official launches for Bitel, Yas, Bluesky, Vodafone AL; CCT 'parts of the territory'): 366 in 150.
  Versus the 357 set: +6 backfill (Brisanet, Unifique, Veloso NET, C Spire, Cellcom, GCI), +1 wholesale rule (beCloud;
  Belarus new), -3 Russia MTS/MegaFon/T2 (coded launch 11 Sep 2026; Russia gone). The old 390: 361 + 13 FWA (incl. Aeronet,
  OpNet) + 9 late + UScellular + 6 soft. Question for the user: keep iez! and the original five out as soft/limited?
- **Step 3 done.** Broadnet RAN: TelecomTV (19 Jul 2021) ties Ericsson's 2% to the joint 700 MHz tender ('China Mobile is
  building a nationwide 700 MHz 5G network in partnership with ... CBN'; 'Ericsson has been awarded 2% market share' of
  the 700 MHz RAN contracts); Yicai (19 Jul 2021): Huawei 60%, ZTE 30%, 'the trio of Nokia Shanghai Bell, Datang Mobile
  Communications Equipment, and Ericsson China have about 10 percent'; RCR (20 Jul 2021): network 'shared between China
  Mobile and China Broadcasting Network', Nokia 10.1% of one of three contracts, Ericsson 9.6% of another. So Ericsson
  and Nokia are from the same tender and stay; Datang added (small; new canonical vendor 'Datang'). 2 searches.
  NPS/SKT: 20-F 2025 note 1 columns are 31 Dec 2025 6.67% and 31 Dec 2024 8.79%; the row keeps the 6-K's 8.70% at
  30 Sep 2026 (same issued-share base), note updated. Verify log: verify_2026-12-11_fu2.csv.
  Check: 408 operators, 366 stakes, 668 RAN rows, 54 switches; GSA-comparable 361 in 147. Searches this session: 2.
- **Step 4 done.** `5g_expansion/build_workbook.py` -> data/5g_expansion_workbook.xlsx (gitignored, data/5g_*.xlsx): README
  (build date, row counts, DATA_DICTIONARY.md with tables split into cells) + panel 408, ran_vendors 668, gov_stakes 368,
  vendor_switches 54, spectrum_restr 408, census_list 271. Frozen header (and first column), autofilter, plain numbers as
  numbers. Rebuilds from the CSVs: build_panel.py && build_spectrum.py && build_workbook.py.
- Steps 5-6 (user, 2026-12-11): 5 spectrum/restrictions (EU 5G Toolbox progress report for EU members; US/CA/AU from other
  government pages, 10-K/AIF/annual reports or trade press; 'no' only where a source says so; ACCC CMR file if present);
  6 vendor gaps (~25 operators, list in step 6 of the first pass below), then DITO, Telus/Bell, Cablenet launch dates.
- **Step 5 done** (spectrum file; field-level override modules coded_spectrum_fuN.py, OVERRIDES = True, build_spectrum.py):
  - fu0 (coordinator): audit of the 13 'no' countries (all CMS guide): Mozambique -> ND (quote doesn't say no restriction).
  - fu1 (Sonnet, 9 searches): the Commission's Second Toolbox progress report (Jun 2023), the 15 Jun 2023 Communication
    and the Jan 2026 CSA revision Q&A name NO country (counts only: 10 Member States restricted), so they confirm or
    correct nothing. Belgium/Italy/Romania stay yes, Luxembourg no (CMS); Cyprus, Malta, Latvia, Slovenia, Åland ND.
    Réunion, Guadeloupe, Martinique, French Guiana, Mayotte -> yes (Loi 2019-810 / CPCE L.34-11, statute, binding, RAN;
    applies via Constitution art. 73 and CPCE L.141); Saint-Martin ND (art. 74). CPCE read at codes.droit.org
    (Légifrance 403): coordinator registered it 'other' (tier 3).
  - fu2 (Sonnet, 24 searches): partial spectrum labels and licences for Bell, Rogers, Telus, SaskTel, Eastlink,
    Freedom/Vidéotron, Xplornet, C Spire, Cellcom (AIF/annual reports/6-K/ISED decisions/trade press; no complete holding
    anywhere, so mhz ND); Telstra/Optus/Vodafone 26 GHz (RCR), mid ND; GCI and NBN Co unchanged. Canada: Bill C-8 (45-1)
    assented 2026-06-15 -> instrument statute; coordinator kept bindingness 'proposed' (no Governor in Council order
    naming Huawei/ZTE read). Australia: coder coded yes/binding from TSSR; coordinator reverted to ND (vendor-agnostic duty;
    the minister's 23 Aug 2018 guidance not read). ACCC CMR file absent: Australian shares unchanged.
  - Regulator/government URLs for the user to download: https://www.acma.gov.au/allocation-summary-3437-ghz-bands-2023 ;
    https://www.acma.gov.au/26-ghz-band-auction-results ;
    https://minister.infrastructure.gov.au/rowland/media-release/successful-mid-band-spectrum-auction-promotes-connectivity ;
    https://www.infrastructure.gov.au/department/media/news/australias-first-millimetre-wave-auction-concludes ;
    https://www.accc.gov.au/system/files/Mobile%20Infrastructure%20Report%202025.pdf ; the Minister for Communications'
    Aug 2018 release 'Government provides 5G security guidance to Australian carriers'; ACCC Communications Market Report
    2024-25 (save as data/5g_direct/accc_cmr_2024-25.pdf); Légifrance CPCE L.34-11; ISED per-licensee spectrum (SMS
    licence search) for Bell/Rogers/Telus totals.
  - Result: restriction yes 83, no 74, ND 251 (rows); mid-band tier-1 values 16. Searches so far this session: ~68.
- **Step 6 done** (two Sonnet coders, vendV1 33 searches, vendV2 23; verify_2026-12-11_vendV1/vendV2.csv). Few vendors are
  named anywhere readable: 5 changes over ~33 targets.
  - Added: Argentina Personal ran5 Huawei + Nokia (not_disclosed; first ten DSS sites, Feb 2021, El Litoral / DPL);
    Russia MTS ran5 IRTEYA small (one 4.9 GHz station on the commercial network, NSA, 14 Sep 2026; new canonical vendor);
    Georgia MagtiCom ran5 + ran4 Mavenir not_disclosed (small cells only, Developing Telecoms 12 May 2026). Vi Ericsson
    re-sourced to Ericsson's 14 May 2025 release; Bell 2020 launch re-sourced to Bell's own release (11 Jun 2020).
  - Still ND: cores of Smart KH, Cellcard, U Mobile (ZTE AIR Core only a pilot MoU), Bell, AT&T MX, CNT, mts RS, MKT,
    Telkom SA, Vodafone AL, Cyta; ran5 of SLT-Mobitel, Tashicell, Unitel, Entel BO, WOM, MegaFon/Beeline/T2 (Yadro/Irteya/
    Bulat deals not shown to be 5G), Emtel, Mauritius Telecom, MTC, Africell, Eswatini Mobile, Econet LS, TRM, DIGI BE.
    Launches: DITO paid-5G date not found (2021 stays); Telus release 403 (stays 2020, MobileSyrup; snippets say Samsung
    was a third RAN vendor: not coded); Cablenet only 'from the middle of 2025' (stays 2025).
  - Questions for the user: one IRTEYA station enough for an MTS ran5 row? Mavenir small cells as a MagtiCom RAN row?
  Check: 408 operators, 366 stakes, 673 RAN rows, 54 switches; GSA-comparable 361 in 147; spectrum 408 rows (--strict);
  workbook rebuilt. Searches this session: about 91 of 200.

## Follow-up pass 1 (started 2026-12-11; user's order, commit after each step)
Steps: 1 census changes; 2 Shen's named items (Broadnet RAN, Swedish shares, spectrum_restrictions file, four-operator
backfill); 3 shares; 4 banned-source citations; 5 parent_group nyc + gov-stake follow-ups; 6 remaining per-round
follow-ups. Then stop and report; Excel workbook after.
- **Step 1 done** (census35, Sonnet): Belarus|MTS moved to main (census_list.FOLLOWUP_MAIN), retail_on_wholesale on
  beCloud, launch 2026 (3 Apr), Beltelecom 51% state_owned_company (ComNews 2012, the only figure found), parent_group
  not_yet_collected. South Africa|Afrihost added (WHOLESALE_ADD), retail_on_wholesale on Comsol, FWA only, launch 2026,
  ZTE via Comsol; parent_group not_yet_collected (coordinator fix: MTN's 50.02% was only 'planned' for sale in 2016).
  Next-Gen Infraco: sample_status_note 'no retailer connected yet', left out of the GSA-comparable count, which
  build_panel --check now prints (380 operators in 154 countries; retail_on_wholesale 10 beside it).
  Check: 397 operators, 358 stakes, 654 RAN rows.
  Questions (Shen): (a) Afrihost conflicts with her earlier 'no retail ISPs reselling a fixed-wireless network' (added on
  the Part A rule that a named retailer gets a row; NBN Co retailers still not added): keep Afrihost? (b) MTS Belarus
  parent_group (MTS PJSC 49% / Beltelecom 51%): no consolidation source; and the 2012-vintage 51%.

- **Step 2 done.**
  - Done: China Broadnet ran5 (joint 700 MHz tender with China Mobile, TelecomTV/Rethink: Huawei most ~60%, ZTE some 30%,
    Ericsson small 2%, Nokia small; categories mapped from percentages as on the China Mobile row, coordinator fix).
    Sweden shares from PTS Svensk telekommarknad 2025 table 12 (end-2025, M2M excluded): Telia 30.3, Tele2 25.8, Telenor
    20.5, Tre 19.1, regulator; no per-operator counts, so subs not coded.
  - Done: four-operator-limit backfill (census_sweep.BACKFILL / BACKFILL_MAIN; coded_batch_backfill1-2). Added main: Brisanet,
    Unifique, Veloso NET, iez! (wholesale, coordinator fix: partner ISPs retail on it), Eolo, OpNet (FWA; business sold to
    WindTre 2024), Telekom Romania Mobile ('merged into Vodafone Romania, Jun 2026', planned-date source; e& via Vodafone
    since the 1 Oct 2025 acquisition), DIGI Belgium (FWA-only offer on its own network, 21 Jan 2026), C Spire, Cellcom
    (US), GCI. Not added (CHECKED_NOT_ADDED): Nordic Telecom (5G-branded LTE), Nex-Tech (no dated paid launch), Teletalk
    and Hutch (pilots only). Check: 408 operators, 359 stakes, 668 RAN rows.
  - Questions (Shen): Veloso NET has an SCM licence and local-only SIMs: an operator? OpNet: keep main after its network
    went to WindTre? DIGI BE launch year from an FWA-only offer? 5G-branded LTE FWA (Nordic Telecom) excluded: agree?
    Teletalk's 2021 'first commercial 5G' (TheFastMode, no price) treated as a trial.
  - Spectrum file: `build_spectrum.py` (copies the 93 core rows; codes the rest from coded_spectrum_NN.py),
    `spectrum_brief.md`, `spectrum_batches.py` (13 batches, frozen). Columns: the core panel's spectrum, licence, award
    mechanism and vendor-restriction columns (data_localization and telecom_fdi_screening left out: not spectrum or
    restriction; question for Shen). Batches done: 01-04 (coordinator fixes in 01: Eolo 26 GHz from selectra.net -> ND; Åland 'yes' assumed Finnish
    law applies -> ND; Malta computed expiries -> stated 15-year term). All 13 batches done 2026-12-11; `build_spectrum.py --strict` passes: 408 rows (93 core), 156/156 countries.
    Non-core 315 rows: mid-band label 138, low 54, high 38, licences 83, award mechanism 159; vendor restriction yes 24,
    no 41, ND 250 (only 21 of 133 non-core countries have a regime value: the biggest gap; most countries have no source
    on the regime either way). Coordinator fixes: 06 Kenya Airtel award date (article date) -> 'not stated'; 10 U Mobile
    'to be assigned' blocks -> ND. Thin: Australia, Canada and US-carrier spectrum (ACMA/ISED/FCC refuse fetches).
    Questions (Shen): Costa Rica Decree 44196 coded 'statute' (an executive decree; no better enum value); Taiwan NCC
    rule coded licence_condition; Japan 'no' (procurement guidance binds ministries only); Hong Kong mechanism auction
    though 26/28 GHz was administrative; Chile 'concurso' coded auction.
    Thin results: spectrum02 all 10 operators ND (ISED per-licensee data / FCC pages unreadable); most restriction values ND
    where no regime source was found. spectrum03 verify quotes are paraphrases (brief now requires verbatim).
    Question (Shen): many restriction values cite the CMS law-firm Expert Guide on 5G (cms.law, research_industry_group):
    accept law-firm guides, or regulator/government/trade press only?
  - Follow-ups from backfill: ANCOM shares; Brisanet/Unifique registers; Veloso, iez!/Greatek, OpNet, C Spire owners;
    TRM vendors; 4G RAN for the new rows; Nex-Tech dated launch; Hutch recheck before 31 Dec; DIGI mobile launch/vendors.
  - Follow-ups from step 1: Belarus EGR extract (MTS ownership); Afrihost owners and first Comsol sale.

- **Step 3 done.** third_party shares: 0 left (was 20). Turkey: BTK 2026 Q1 regulator shares on all three (Turkcell 39.3,
  Türk Telekom 31.8 by coordinator from the same table, Vodafone 28.8). ND + subs: Ucell 10.7m, Mobiuz 8m, Partner 2.678m,
  Pelephone 2.68m, HOT ~2m (trade press), Telkomsel 156.1m, XLSmart 73m, China Mobile 1,005m, Unicom >357m, Telecom 439m.
  ND without subs: Uzbektelecom, Viettel, VinaPhone, MobiFone, Tcell, MegaFon TJ, IOH, Elisa Eesti, Broadnet.
  TAdviser subs for Tcell/MegaFon removed from subscriber_counts.py. Share-gap sweep (sharesB): only MegaFon RU subs
  79.37m and Telekom Romania Mobile subs 3.517m (DT AR 2025) found; Cambodia, Laos, Armenia, Kazakhstan, Egypt, Mauritania,
  Malawi, Eswatini, Lesotho, Rain, Venezuela, Malaysia retailers, Åland: no readable regulator/operator figure.
  Shares now: regulator 199, company_reported 24, not_applicable (ND) 185. ACCC still needs the user's download.
  Follow-ups: Telkomsel AR 2024 (stated ~50.3%), Bezeq/Partner reports (403), Komdigi/VNTA/TTJA tables, PSRC PDFs,
  CONATEL charts, TNM AR, ARE observatory.

- **Step 4 done.** No banned-kind URL is cited any more (grep over coded_*.py and subscriber_counts.py: 0).
  Replacements: Uruguay shares/subs -> URSEC Informe de Mercado Dec 2025 (chart 5.24, computed within one table, values
  unchanged); Movistar UY launch -> Búsqueda (Aug 2023); Bite LV launch -> Bite's 2023 results release (kursors.lv);
  Algar launch -> Olhar Digital (15 Dec 2021); Elisa Solidium 10.04% -> Elisa AR 2025; eir RAN -> Silicon Republic
  (Huawei 4G/5G all -> not_disclosed; Ericsson->Huawei switch removed, blog-only); Three IE 4G -> Telecompaper 2013
  (Samsung 'sole', coded not_disclosed by coordinator: pre-merger contract); DIGI PT -> ECO (Ericsson, Nokia ND);
  Yettel BG launch -> RCR Wireless (2021). ND/dropped: Iran MCI launch (no allowed source), Somtel 4G RAN row.
  Selectra (Eolo spectrum) removed in step 2. Still open: cms.law law-firm guide question (step 2).

- **Step 5 done.** parent_group nyc 11 -> 5. Brisanet, Unifique, C Spire, Afrihost (MTN sold its 50.02% to management,
  TechCentral 2016), MTS Belarus (MTS AR2019: 49% 'not consolidated'; Beltelecom 51% state) -> independent; OpNet -> CK
  Hutchison (WindTre completed the acquisition, 1 Aug 2024); Zain KSA -> Zain (Zain KSA AR25: 'a subsidiary of ... Zain
  Group'). Still nyc: Veloso NET, iez!, Aeronet, Rimatel, Digitel (no owner source; Digitel's only sources are 2006/09).
  Temasek chain now on all 7 Airtel Africa opcos (Singtel 49.4% of BTL -> BTL 39.51% + Singtel/Pastel 7.31% of Bharti
  Airtel -> Bharti 79.22% of Airtel Africa plc (TR-1, 22 Jun 2026) -> opco % from AA FY2026 note 36; caveat: note 36 gives
  effective interests, e.g. Nigeria 99.96 vs the BV's 91.74). LIC 4.14% of Bharti Airtel -> gov_dropped (below 5%).
  SaskTel CIC 100% (CIC AR 2025-26). FGS 11.42% confirmed by Telecom Argentina's 2025 20-F (no change). NPS: SKT 8.70%
  (6-K, 30 Sep 2026), SK Inc. 7.75% (Energy Economics, 27 Feb 2026; filing unseen); KT 7.09%, LG U+ 7.38% unchanged.
  Korean launches stay 2018, now on each operator's own source (SKT 29 Nov 2018 release; LG U+ 3 Dec 2018; KT IR 2019).
  Not coded: NPPF Bhutan (board seat on Tashicell, no stake; NPPF has no own Act, board rule unread: question for Shen);
  SLT's 44.98% holder GTH (Maxis holding co., no government link). Stakes now 366.

- **Step 6 partly done (stopped: the session's shared WebSearch limit of 200 calls ran out).** Changed: Vodafone AU 2020
  launch now on its 5 Mar 2020 release (5G on current plans at no extra charge; flag resolved); Tele2 KZ launch ND ->
  2023 with flag (Digital Business, 19 Jun 2023: all subscribers may use 5G free and unlimited; life:)/MTS Belarus
  precedent; Sep 2021 stays a pilot); Beeline RU 'fixed-wireless only' note removed (ComNews 11 Sep 2026: mobile);
  Maxis launch re-sourced to its own release (live 15 Aug 2023); notes added on Movistar AR (summer 2024 free for
  tourists, flag stays), Silknet (2023 on existing spectrum), Bitel (on or before 15 Nov 2024). Confirmed unchanged:
  NGIC (no retailer connected: stays out of the GSA count), NBN Co, Iran MCI, Africell AO launches ND; Paradise 2023;
  Sýn, TIM San Marino ND; Tigo TZ, Digicel Bermuda flags stay; DIGI BE has no mobile 5G (FWA note stays); DNB contract
  date not stated; TE core not found; Djezzy vendor not named.
  **Inclusion concern**: Aeronet (Puerto Rico) has no dated paid 5G offer (only licences and a 2025 Tarana FWA upgrade):
  candidate to move to the check list (Shen/user decision; row not removed).
  **Not searched (next session, search budget resets)**: DITO paid date; Telus/Bell own launch releases; Cablenet 2025
  start; all vendor gaps: Bell core/first contract, AT&T MX core, Smart/Cellcard/U Mobile cores, SLT/Vi/Tashicell/Unitel/
  Metfone/Bitel/DITO 5G RAN, mts and MKT cores, Vodafone AL RAN/core, Cyta RAN/core, MagtiCom, Russian 2026 vendors,
  Telkom SA core, Monaco core, CNT core, Emtel/MT, MTC/Africell/Eswatini/Econet LS, Entel BO, WOM, Personal RAN, TRM and
  DIGI BE RAN/core. Then the Excel workbook (Shen item 5).
  Final check after step 6: 408 operators, 366 stakes, 667 RAN rows, 54 switches; GSA-comparable 390 in 154 countries;
  spectrum file 408 rows (`build_spectrum.py --strict`).

## State (before the follow-up pass)
- Coded census01-18 (321 panel operators after round 6). Committed through Part A: census01-12 coded (292 panel operators), Shen's 2026-12-09 rules applied to every coded row.
  `build_panel.py --check` passes: 292 operators, 290 stakes (4 local, 1 territory), 524 RAN rows, 55 switches.
- Census list: 255 rows, **216 main** (204 + 12 wholesale-rule rows). Coded 113, **103 main operators left to code**
  (91 before, + 12 new). The brief said 87; by `stage3_batches.py` the pre-Part-A figure was 91 (204 - 113).
- Batches: census13-34, 2 per round, rounds 4-14 (`stage3_batches.py ROUNDS`). census17 lost DNB; new census32 (DNB +
  4 Malaysian retailers), census33 (beCloud, life:), DST, imagine, Progresif), census34 (Next-Gen Infraco, Comsol, NBN Co).
- Canada: all 7 census rows are batched (census18: Bell, Rogers, Telus, SaskTel, Eastlink; census19: Freedom/Vidéotron,
  Xplornet).
- Every country stays in the dataset, China and the US included: nothing in build_panel.py or census_list.py drops a
  country or row; the GSA-comparable rule only counts (DATA_DICTIONARY.md).
- Stage 3 Perplexity spend unchanged at $5.46 of $8 (Part A used Haiku/Sonnet helpers with WebSearch only).
- Coder model from round 4: Sonnet (decided). 5-fact spot-check on each Sonnet batch in rounds 4-5 (decided 2026-12-10): any wrong value means back to Opus.

## Next
0. Rounds 7-14 done 2026-12-11: all census main rows coded (395 operators). Spot-check over rounds 6-14 done: 10 of 10
   confirmed (below). Next: the follow-up pass (list below and each round's follow-ups), then the Excel workbook (Shen item 5).
1. Next round per `stage3_batches.py ROUNDS` (Sonnet coders, 2 at a time; 5-fact spot-check in rounds 4-5, any wrong value
   -> back to Opus). Then `--check`, commit, and add the round's report below.
2. census30 (Argentina|Personal) must code ANSES-FGS as census08's Movistar AR row.
3. Still pending from before: FU[2] retrofit for census07-10 (31 cached answers, not applied); round-3 follow-ups not yet
   written to FU[3].

## Prof. Shen's plan before Dec 23 ([now] parts done this session)
1. Finish the remaining operators incl. Canada. [now: done, Canada batched] -> 103 main rows in census13-34.
2. Keep every country (China, US). [now: confirmed]. [later, follow-up pass] China Broadnet radio vendor; Swedish
   operators' shares, with PTS's own statistics counted as one regulator table.
3. parent_group column. [now: done, `parent_groups.py`, 292 rows; brief updated] Revised 2026-12-10 (below):
   57 values, independent 79, not_yet_collected 0.
4. Replace eSIM-site / brand-directory / blog sources. [now: kinds added to the brief's banned list; list below]
   [later: replacements in the follow-up pass]
5. One Excel workbook, one tab per file + README. [later, after all coding; Shen to confirm the layout]

### Current citations of the banned kinds (to replace in the follow-up pass)
- tadviser.com (aggregator): Tajikistan Tcell and MegaFon share and subs (4)
- telcobrief.com (aggregator): Uruguay ANTEL, Movistar, Claro share; Movistar, Claro subs (5)
- portal.powertec.com.au (directory): Iran MCI launch; Uruguay Movistar launch
- app.stocksummer.com (stock aggregator): Finland Elisa gov
- brand.com (brand directory): Bulgaria Yettel launch
- lukekehoe.com (blog): Ireland Three 4G RAN; eir 4G and 5G RAN
- techblog.comsoc.org (blog): Brazil Algar launch
- somalilandbiz.com (directory): Somalia Somtel 4G RAN
- cenerva.com (unknown, typed other): Portugal DIGI 5G RAN; sorainen.com (law-firm news, typed other): Latvia Bite launch
No eSIM-site or Wikipedia citation is in the data (they were already banned).

## What Part A changed (rows changed per rule)
- **Wholesale (rule 1)**: new columns network_model / wholesale_network. Panel: Brunei|UNN -> wholesale; 291 own_network.
  Census: 12 new main rows, DNB set wholesale, Belarus A1/MTS set retail_on_wholesale (stay pilot_only). Held cases:
  YTL Yes, CelcomDigi, Maxis, unifi Mobile -> rows on DNB; DST, imagine, Progresif -> rows on UNN; life:) -> row on
  beCloud (CHECK paid offer); beCloud, Next-Gen Infraco, Comsol -> wholesale rows; NBN Co -> wholesale row,
  fixed-wireless only (no retail ISPs added); Cell C -> not added (MVNO rule: it 'runs on roaming agreements' with MTN
  and Vodacom, TechCentral); DIGI Belgium -> not added (buys wholesale access from Proximus, an MNO, while building its
  own network; for the four-operator backfill); Next-Gen Infraco and Comsol retailers -> none named by a source (NGIC:
  operators 'have yet to lease capacity'; Comsol sells to unnamed ISPs/MVNOs/WISPs). A1/MTS Belarus stay pilot_only (MTS
  paid options '199-299 rubles', vbr.ru 20 Oct 2026, search snippet only: verify in census33's round). GSA reconciliation
  note updated (wholesale counts once; retail rows beside the count).
- **Launch (rule 2)**: changed: South Korea LG U+, KT, SK Telecom 2019 -> 2018 (MSIT: B2B router service 1 Dec 2018).
  Rechecked, unchanged: Docomo Pacific 2019 (enterprise), Vodacom Lesotho 2018 (commercial FWA to two unnamed enterprise
  customers), Al-Madar 2019 (operator launch; GSA 2026), Digicel Samoa 2024 (Digicel release; GSA 2026), and the other
  FWA-first/business notes (e&-precedent rows, Telenet, A1 Bulgaria, Liberty PR). Follow-ups, unchanged with flags:
  Movistar AR (no paid offer found), Tigo TZ (Ericsson 'launched' Feb 2023, no paid offer), Digicel Bermuda (no operator
  source), Vodafone AU (5 Mar 2020 release has no plan/price wording). gsa_launch_year filled on 5 panel rows (Al-Madar,
  Digicel Samoa 2026; Tunisie Telecom, Orange Tunisie, Ooredoo Tunisie 2025) and preset for 6 census rows (Djezzy, Smart,
  Babilon, Next-Gen Infraco 2026; MTC, Eswatini Mobile 2025).
- **Territory (rule 3)**: government_level territory added. One row: French Polynesia|Vini (OPT, Government of French
  Polynesia). No other coded stake is held by a territory government.
- **Share source (rule 4)**: new column mobile_customer_share_source: regulator 147, company_reported 20, third_party 20,
  not_applicable 105. Optus share ND -> 31.1% company_reported (Singtel FY2026 MD&A, period end-2025). No other coded ND
  row had a verified operator-stated subscription share (Zain KW, stc KW, Vodafone EG unverifiable; AIS and stc basis
  revenue/unstated; ranges stay ND). Seychelles Airtel 49% stays (operator's own document, company_reported).
  **ACCC for Shen to download**: report page
  https://www.accc.gov.au/about-us/publications/serial-publications/accc-communications-market-reports/accc-communications-market-report-2024-25
  and PDF https://www.accc.gov.au/system/files/communications-market-report-2024-25.pdf (both refuse our fetches; a
  search excerpt says the 2024-25 report gives Telstra 41%, Optus 29%, TPG 17%, MVNOs 13% at 30 Jun 2025, unverified).
  If it has the share table it replaces Optus's 31.1% and fills Telstra and Vodafone AU.
- **Pension funds**: PENSION_FUNDS + NPS (both), ANSES-FGS (gov_appoints_board, Decreto 897/2007), Bahrain SIO (both:
  Law No. 3 of 2008 art. 2 and the decree appointment); PIFSS and FNPF were already in. SIO 20.31% of Beyon now coded on
  Batelco, Dhiraagu and Umniah (+3 stakes). FGS 11.42% is from Telecom Argentina's integrated report 2025; the 2025 20-F
  could not be read (sec.gov blocks us). Not coded: Samoa NPF (Act and site unreadable), Oman Social Protection Fund
  (merger confirmed by Royal Decree 50/2023, but no filing read names it), Vodafone Oman funds (unnamed).
- **Round-2 decisions**: FLOW Cayman vendor_operates True -> ND. Togocom core ND -> Nokia (PCF, SMF, SDM, signalling
  named). Zeop stays main (Arcep, 3 Dec 2026: 'Although commercially available, the 5G networks belonging to Zeop
  Mobile'); launch stays ND. TCC: the Act's wording is already in the note; there is no ownership_type field, so no
  change. Vodafone Fiji: no change. Telefónica SEPI/PIF upgraded on all Telefónica rows (core1, core2, batch7, census08):
  board_seat yes for both (IAGC 2025: SEPI's proprietary director Carlos Ocaña; Olayan Alwetaid at the proposal of Green
  Bridge/stc); SEPI state link stated_in_source; PIF stays reference_list. Movistar AR (Telecom Argentina) and Movistar CO
  (Millicom) kept as separate rows: no source read says the networks were merged; Colombia's 32.5% in Coltel is sourced as
  sold (El Colombiano and dplnews, 27 Apr 2026).
- **census07 questions under existing rules**: Temasek -> Singtel -> BTL -> Bharti Airtel -> Airtel Africa chain is
  covered by the chain rule, but the Bharti/AAML % of Airtel Africa plc isn't in any page we hold: follow-up pass (Airtel
  Kenya, Uganda, Nigeria, Zambia, Tanzania, Gabon, Seychelles). Seychelles 49% share kept (rule 4). Vodacom Lesotho 2018
  kept (rule 2). Seychelles first_contract kept (a supply contract, not an MoU; ITWeb calls it a 'turnkey 5G project').
  LIC in Airtel: follow-up pass (5% rule, latest filing).
- **Round-3 decisions**: multi-vendor core notes on SKT/LG U+ (Ericsson's release outranks RCR for LG U+; no switch
  logged, no source says one replaced the other). au first_contract 2015-11-25 -> 2019-09-30 (MoU noted). NPS 7.45% of
  SK Inc. kept (DART unreachable; SK Inc.'s sustainability report doesn't list NPS). Korea share basis kept.

## Part A questions settled by the existing rules (user, 2026-12-10; none go to Shen)
1. third_party shares: rules allow only regulator, then the operator's own figure. The 20 rows keep the label until the
   share-gap sweep replaces each with regulator / company_reported, or ND + subs.
2. parent_group: (a) a conglomerate running operators in more than one country is a telecom group: CK Hutchison (Wind Tre,
   Tre SE, 3 Denmark, Drei, Three Ireland), NJJ (Salt, eir, lifecell, Movistar Chile). Single-operator conglomerates stay
   independent (Rakuten, SoftBank Group, SK Inc., LG, Bouygues, PPF's O2 CZ, Keppel). (b) joint ventures with two
   controlling owners: VMO2 'Telefónica / Liberty Global', IOH 'Ooredoo / CK Hutchison', XLSmart 'Axiata / Sinar Mas',
   Telco OI 'Axian / Iliad', TT-Network 'Telenor / Norlys', True 'CP Group / Telenor' (28.60% each, concert party),
   Mascom 'MTN / BPOPF' (MTN's statements call it a joint venture; Deci, BPOPF-controlled, holds 60%), each
   '(joint venture)'. Not JVs (one controller or minority influence only): Orange Tunisie, Irancell, Mobily, LMT, Ucell,
   StarHub. The 5 not_yet_collected: IOH and XLSmart -> JV; Zain KSA, NOS, Neotel -> independent (no majority or
   consolidation in the cited ownership; Zain KSA to the follow-up pass). Now 57 values, independent 79, nyc 0.
3. Tunisia: gsa_launch_year 2025 kept on all three; note says GSA's count of three equals the census's three operators.
4. NBN Co: kept as wholesale, sample_status_note 'fixed-wireless only' (FWA and wholesale rules both apply).
5. Ghana: MTN Ghana and Telecel follow the inclusion rule: added in the list-gap follow-up if a source shows 5G sold on
   their own network by 31 Dec 2026, else on the check list.
6. Movistar AR: separate row kept until a source says networks or brands merged; parent_group Telecom Argentina, note
   records the 1 Dec 2025 integration.
7. ACCC: data/5g_direct/accc_cmr_2024-25.pdf is NOT on disk (rechecked 2026-12-11, still absent) (only failed-fetch stubs in census10/ and partA/); a direct
   curl gets 403. Australian shares unchanged (Optus 31.1% company_reported; Telstra, Vodafone ND + subs). Please save
   the PDF at that path; the Australian rows then switch to the regulator figure.

Still open from earlier rounds (not answered on 2026-12-09): Orange Tunisie / Investec, Qatar Foundation; round-1
coder questions for census03-06 are to be re-listed by the FU[2]-style retrofit.

## Questions for Prof. Shen (open, collected from round 6 on)
1. U Mobile (Malaysia): Sultan Ibrahim Iskandar (King of Malaysia) holds 22.30% personally. Not coded: a personal stake is not
   one of the holder types. Should a reigning monarch's personal holding count as a government stake?
   (U Mobile's 5G RAN rows were checked 2026-12-11: Huawei and ZTE for U Mobile's own network, not DNB's Ericsson network.)
2. Andorra Telecom is the sole licensed mobile operator by law (Law 33/2014 art. 1.3.a), but no source states a share. Coded
   ND with subs (134,878). Should a legal monopoly be coded 100% (regulator/statute basis)? Same for Monaco Telecom ('only
   MNO', ITU, a third-party statement).

## Follow-up pass (after all coding)
Temasek chain on Airtel Africa opcos (needs Airtel Africa's major-shareholder note); LIC in Bharti Airtel; Samoa NPF;
FGS against Telecom Argentina's 2025 20-F; SK Inc. NPS on DART; Movistar AR/CO merger or rebrand status; ACCC shares;
China Broadnet RAN; Swedish shares (PTS); share-gap sweep incl. the third_party rows; the citations listed above;
Shen's deferred backfills (memory note 5g-after-second-half-followups).
- Korea: find each operator's own Dec 2018 launch announcement (SKT, KT, LG U+); Shen's rule prefers it over MSIT; keep
  2018 unless it contradicts.
- sec.gov works with curl and a User-Agent header (census12 fetched SKT's and KT's 20-Fs that way): use it for Telecom
  Argentina's 2025 20-F (FGS 11.42%).
- Zain KSA: does Zain Group consolidate it (Zain Group accounts)? If yes, parent_group -> Zain.
- ACCC 2024-25 share table for Telstra, Optus, Vodafone AU once the PDF is saved.

## Coder launch prompt (per batch)
General-purpose agent (model as decided above). Give it the batch name and today's date for CODED_AT and the verify-file
name. It must follow `5g_expansion/stage3_coding_brief.md` exactly, look at census01–06 for precedents, grep the coded
batches for shared parents, and touch only its own files. No paid API calls, `--check` only, and no commits. On a usage
or rate-limit error it stops immediately. Its report keeps "precedent applied" separate from "new questions" and lists
follow-up searches.

## Round 2 reports (committed 3f89703; questions sent to user 2026-12-09)
- **census08 done** (11 ops; verify: 43 confirmed / 6 unverifiable / 1 wrong; check passed at 248 ops). Telefónica sold
  the Argentina, Peru, Colombia and Chile units; Mexico's sale to OXIO was pending as of Apr 2026. Millicom bought out
  EPM's stake in UNE (Jan 2026).
  New questions:
  (1) Does ANSES-FGS (Argentina, created by Decreto 897/2007, run by ANSES) count as a government-linked fund? It is
      coded gov_appoints_board, 11.42% of Telecom Argentina. If yes, add it to PENSION_FUNDS; Argentina|Personal needs
      the same row.
  (2) Telefónica SEPI/PIF rows could become stated_in_source with board_seat yes; the governance report is unconfirmed.
  (3) FLOW Cayman vendor_operates is True (Ericsson 2016 North Caribbean managed services), but FLOW Jamaica in batch2
      is ND, so the two disagree.
  (4) The Argentina Movistar 2024 launch is flagged.
  It proposes 8 follow-up searches: Movistar AR/PE launch, Tigo GT/SV share and subs, Tigo CO RAN, FLOW managed
  services, and whether Movistar MX's sale has closed.
- **census09 done** (12 ops; verify: 64 confirmed / 12 unverifiable / 0 wrong). New questions:
  (1) Vini/OPT: government_level is national (French Polynesia is the country unit); local is arguable.
  (2) Togocom core: Nokia's PCF/SMF/SDM is in the 5G deal but never called a "5G core", so it's ND for now. Code Nokia?
  (3) The Tigo TZ 2023 launch is flagged ("launched", but no paid offer found).
  (4) Zeop launch is ND: only an unidentified local site has a date, and Arcep's Oct 2025 list omits Zeop.
  (5) SRR 5G RAN is Huawei not_disclosed, from the Conseil d'État authorisation only.
  (6) The SRR 2022 launch was read from a rendered PDF image.
  It proposes 8 follow-ups (Zeop launch, Free SN share, CE 460203, Togo state %, Telco OI and PMT shareholders,
  Yas Comores RAN, Tigo TZ launch).
- **census10 done** (12 ops; verify: 65 confirmed / 15 unverifiable / 2 wrong; check passed at 272 ops, 264 stakes).
  FNPF is coded law_coverage, so add it to PENSION_FUNDS. New questions:
  (1) Australia shares: ACMA/ACCC can't be fetched. Use the operator's own share (Optus 31.1%)? Currently ND plus subs.
  (2) Digicel Samoa launch: 2024 (Digicel release) or 2026 (GSA)? Al-Madar-type conflict.
  (3) The Digicel Bermuda 2025 launch is inferred.
  (4) The Vodafone AU 2020 launch: sites "available for customers", but no paid service stated.
  (5) TCC Tonga: the gov row has pct n/d (the Act requires a government majority). Acceptable?
  (6) Vodafone Fiji: FNPF has two rows (49% direct + 72.71% of ATH), not summed. Is that intended?
  Samoa NPF 20% is uncoded (pension rule unchecked). It proposes 10 follow-ups (Samoa NPF, Neotel owner and RAN,
  TCC %, Digicel Tonga RAN, Bermuda launch, ACMA shares, Vodafone AU core, Fiji RANs).
- **census07 done** (10 ops; verify: 77 confirmed / 5 unverifiable / 1 wrong). New questions:
  (1) Add the Temasek→Singtel→Bharti chain (Singtel 49.4% of Bharti Telecom, which holds 40.5% of Airtel) to the
      Airtel Africa opcos too? Those notes say OPEN, so a retrofit would be needed.
  (2) Seychelles Airtel 49% is a 2018 Delta Partners estimate. Keep it or ND?
  (3) The Vodacom Lesotho 2018 launch was fixed wireless for 2 enterprise customers. Accept, or find a mobile date?
  (4) The Seychelles first_contract is a 2021 Ericsson modernisation "to prepare for VoLTE and 5G". Accept?
  (5) LIC's total holding in Airtel may reach 5% (one fund shows 4.14%). Check it?

## Round 3 reports (committed 7746b6c)
- **census11 (Sonnet) done**: 5 ops; verify 39 confirmed / 7 unverifiable / 0 wrong; check passed at 287 ops.
  Spot-check: 10 of 10 confirmed (spotcheck_2026-12-09_round3.csv). Caveat: the facts weren't independent (the 3 shares
  come from one MIC table, the 3 gov rows from one NTT figure), and every RAN row is coded not_disclosed, which is
  conservative. Nit: the au note leaves UQ out of "KDDI group".
  New questions:
  (1) Docomo Pacific launch: 2019 (Nokia: enterprise commercial 5G) or Aug 2020 (consumer)?
  (2) au first_contract: count the 2015 Ericsson MoU, or the 2019 supply contract?
  (3) Docomo core is NEC (SA 2020); the NSA vEPC vendor isn't named.
  (4) The NTT MoF stake is 35.83% (yuho) vs 36.05% or 33.33% on NTT's page, which uses different denominators.
  (5) Docomo Pacific 4G "all" rests on 2013 wording.
  It proposes 11 follow-ups (Smart share/RAN/core/contract, Docomo Pacific launch/share/core, Docomo RAN/contract,
  KDDI RAN, SoftBank RAN).
- **census12 (Opus) done**: 5 ops; verify 54 confirmed / 10 unverifiable / 0 wrong. Spot-check 10/10.
  New questions:
  (1) Korean launch: 2018 (B2B router, 1 Dec 2018) or 2019 (smartphones, 3 Apr 2019)? Coded 2019. Same question as
      Vodacom Lesotho.
  (2) Multi-vendor 5G cores (SKT Samsung then Ericsson; LG U+ Ericsson or Samsung): record both vendors?
  (3) NPS 7.45% of SK Inc. is from 2023, NPS's last report. Accept it?
  (4) Korean shares: customer-use handset lines or all handset lines? The difference is under 0.5 points.
  NPS is coded pension_rule both, so add it to PENSION_FUNDS. It proposes 9 follow-ups (LG U+ contract/gov, SK Inc. NPS,
  SKT SA core, Globe contract/core/Asiacom, GTA RAN/share).

## Round 4 reports (census13-14, Sonnet; 2026-12-10)
Check after round 4: 302 operators, 294 stakes, 540 RAN rows, 55 switches. Spot-check (spotcheck_2026-12-10_round4.csv):
10 of 10 confirmed against fresh downloads, so Sonnet continues.
- **census13** (HK x4, Macau CTM): verify 44 confirmed / 4 unverifiable / 0 wrong. HK shares all ND (OFCA gives market
  totals only) with subs for 3HK 8,132k and HKT 4,817k; CTM 53.3% company_reported (CITIC Telecom AR 2024; Macau CTT has no
  per-operator split). Launches 2020 (HK x4), 2022 (CTM). Gov: CMHK CMCC 68.75% (core9 figures), HKT Unicom Group 18.39% of
  PCCW (board seat yes), CTM CITIC Group 53.12% of CITIC Ltd; no SAR government row found. parent_group: 3 -> CK
  Hutchison, CMHK -> China Mobile, HKT/SmarTone/CTM independent.
  Precedent applied: CMHK 2012 Ericsson 'sole supplier' scoped to LTE FDD only -> not_disclosed; single-country groups
  (PCCW, SHKP, CITIC Telecom) independent as Bezeq/PTCL.
  Questions (no rule covers; coded conservatively): CTM's last 1% (Macau Post?) and the government director named in the
  concession: no readable source, so no territory row; CMHK's 100% rests on a 2018 Huawei release (follow-up: China Mobile
  filing). 3HK's prepaid count doubled in HTHKH AR 2025 without explanation (coded as reported).
- **census14** (Taiwan x5): verify 52 confirmed / 0 / 0. Shares from NCC 2025 Q4 Table 2 (computed within one table,
  subs given): Chunghwa 39.69%, Taiwan Mobile 31.55%, FET 28.76%; APT and Taiwan Star ND (merged into FET / Taiwan
  Mobile Dec 2023). All launches 2020. Cores: Chunghwa Ericsson, TWM Nokia, FET Ericsson, APT Nokia, Taiwan Star ND. Gov:
  Chunghwa MOTC 35.29% direct, board seat yes (20-F FY2025); FET's Chunghwa Post 2.37% and Labor Pension Fund 1.56% dropped.
  parent_group all independent (FET: Far Eastern New Century, a single-country conglomerate).
  Precedent applied: APT 5G RAN Nokia 2020 'single vendor' vs Ericsson 2021 'replaced' -> both not_disclosed, no switch
  (switch only where a source names the replaced vendor); Taiwan Star Nokia SDM is not a 5G core -> ND.
  **FYI for Shen (settled 2026-12-11)**: APT and Taiwan Star merged in Dec 2023. Both rows are kept (Shen wants nothing
  excluded and filters herself), with sample_status_note 'merged into FET, Dec 2023' / 'merged into Taiwan Mobile, Dec 2023',
  and are left out of the GSA-comparable count (DATA_DICTIONARY.md).
  Follow-ups: NCC 2023 Q3 table for APT/Taiwan Star counts; Chunghwa 'other government-controlled' 5.47% itemised;
  Chunghwa macro 4G RAN; TWM later Nokia releases; Taiwan Star core; CTT Macau per-operator data; bo.io.gov.mo CTM 1%;
  HKT 5G RAN/core; 3HK vendors in CKH/HTHKH AR 2020-21.

## Round 5 reports (census15-16, Sonnet; 2026-12-10)
Check: 312 operators, 306 stakes, 556 RAN rows, 55 switches. Spot-check (spotcheck_2026-12-10_round5.csv): 10 of 10
confirmed against fresh downloads, so Sonnet continues without spot-checks from round 6 (as decided).
- **census15** (Macau CT, DITO, Metfone, Unitel, Bitel): verify 39 / 1 unverifiable / 0 wrong. Shares: Macau CT ND (CTT
  totals only); DITO ND, subs 16.17M; Metfone 45% company_reported (Viettel Global AR 2025); Unitel 36% regulator (MTC 2020
  via APT report) DISPUTED (same report's text says 57%, counts imply ~31%; VGI's own 2025 figure 51.7%; regulator kept,
  share-gap sweep to find a newer MTC figure); Bitel 24.01% (OSIPTEL Q1 2026). Launches: Macau CT 2022, DITO 2021, Metfone
  2026 (1 Jan), Unitel 2024, Bitel 2024 (wording 'launch/presented'; exact day not found). Cores all ND.
  Coordinator fixes: Unitel parent_group 'Viettel / Lao Asia Telecom (joint venture)' -> independent (VGI accounts it as an
  associate, so no joint control; Mascom differs because MTN accounts Mascom as a JV); China|China Telecom parent_group
  independent -> 'China Telecom' (it consolidates China Telecom (Macau), so the home operator carries the group name).
  Note: batch1's Viettel state-link page (vpcp.chinhphu.vn) no longer shows Viettel text; census15 cites the MST page of 15
  Jan 2018 instead: retrofit batch1 in the follow-up pass.
- **census16** (Jio, Vi, Bhutan Telecom, Tashicell, SLT-Mobitel): verify 34 / 1 / 0. Shares: Jio 39.34%, Vi 15.35% (TRAI
  PR 166/2026, Oct 2026, computed within one table, M2M included as in census07 Airtel); Bhutan Telecom 60.22%, Tashicell
  39.78% (National Statistics Bureau table sourced 'MoIT and BICMA', counted as regulator: republished regulator figure);
  SLT-Mobitel 24.6% (TRCSL, Sep 2025). Launches: Jio 2022, Vi 2025 (Mar), Bhutan Telecom 2021, Tashicell 2021, SLT 2025
  (Dec). Gov: Jio LIC 6.68% of RIL (state_owned_company); Vi Government of India 49.00% (30 Sep 2026 pattern); Bhutan Telecom
  DHI 100% + MoF; SLT Treasury 50.23% (board seat yes). All parent_group independent.
  Coordinator fix: Jio core ND -> 'Jio Platforms' (in-house, registered in census16; Viettel High Tech precedent).
  Not coded: Tashicell's board has NPPF Bhutan's director, but no NPPF shareholding is stated (follow-up: Tashicell
  shareholders; NPPF pension rule).
  Follow-ups (both batches): Cambodia TRC operator table; the other 10% of Viettel (Cambodia); Lao MTC 2023-25; 5G
  RAN/core for Unitel, Metfone, Bitel, DITO, Macau CT, SLT, Tashicell, Vi; DITO paid-offer date (8 Mar vs May 2021);
  Bitel exact launch day; BICMA operator split; Bhutan Telecom 5G RAN; SLT's 44.98% holder Global Telecommunications
  Holdings' owner; Jio Platforms state holders.

## Round 6 reports (2026-12-11)
- **census18** (Canada: Bell, Rogers, Telus, SaskTel, Eastlink; Sonnet): verify 32 confirmed / 10 unverifiable / 0 wrong.
  crtc.gc.ca and publications.gc.ca refuse our fetches, so no per-operator regulator share: all ND with subs (Bell
  10,451,584; Rogers ~12.2M; Telus ~10.3M). Coordinator fix: Rogers 33.3% company_reported -> ND ('approximately
  one-third' is not a stated figure; range rule). Launches: Bell, Rogers, Telus 2020; SaskTel 2021; Eastlink 2022. Cores:
  Rogers Ericsson, Telus Ericsson (SA), SaskTel Samsung, Eastlink Nokia (SA, Oct 2026), Bell ND. Gov: SaskTel CIC +
  Province of Saskatchewan, level local; no 5%+ public pension fund in BCE, Rogers or Telus (PSP and La Caisse hold
  subsidiary/tower stakes only). parent_group: BCE, Rogers, TELUS, Eastlink (home operators), SaskTel independent.
  Bell/Telus MOCN RAN sharing noted (Inside Towers). SaskTel 4G Samsung kept not_disclosed ('sole vendor ... 4G/5G RAN',
  but legacy LTE replacement not stated).
  Follow-ups: CRTC CMR / Open Data shares by provider (a host that works, or Shen downloads); Telus and Bell own launch
  releases; Eastlink releases; Bell core and first contract; Rogers-Ericsson 2018 contract; SaskTel AR 2025-26 count and
  legacy LTE vendor; CIC's percentage.
- **census17** (U Mobile, Cambodia Smart, Cellcard, BVI CCT; Sonnet): verify 24 confirmed / 6 unverifiable / 0 wrong.
  Shares: U Mobile 17.0% regulator (MCMC Industry Performance Report 2025, p.64); Smart, Cellcard, CCT ND (TRC Cambodia
  403; CamGSM host unreachable; BVI TRC split only as a chart image), subs Smart 8M, Cellcard 4M (company 'over' figures).
  Launches: U Mobile 2022 (3 Nov 2022, on DNB), Smart 2026 (1 Jan; GSA also 2026), Cellcard 2026, CCT 2025. Cores all ND.
  Gov: U Mobile ST Telemedia 20% (state_owned_company, owner body Temasek; agreed post-sale figure, completion 17 Mar 2026
  doesn't restate it); Smart Khazanah 36.69% and EPF 19.36% via Axiata (coded_batch3 figures; Axiata 72.48% of Smart
  re-verified). parent_group: Smart Axiata; U Mobile, Cellcard, CCT independent.
  Coordinator decision (census row's default): U Mobile own_network, as it sells 5G on its own network at the sample
  date (own network since Jul/Aug 2025, 90% populated-area coverage Oct 2026); its 2022-25 sales on DNB are in the note,
  launch stays 2022. Not coded: Sultan Ibrahim Iskandar's 22.30% of U Mobile (held as an individual, not a government
  body). Cellcard ZTE 2020 framework agreement is not a supply contract (MoU rule): first_contract ND.
  Follow-ups: TRC/MPTC operator table (Smart, Cellcard); CamGSM ARs 2024-25; 5G cores (Smart, Cellcard, U Mobile); U
  Mobile Huawei/ZTE regional split (only a blog so far, not coded); BVI TRC Figure 17 data; STT's remaining U Mobile stake
  and Temasek's % of STT; CCT RAN/core.

## Round 7 reports (census19-20, Sonnet; 2026-12-11)
Check: 331 operators, 315 stakes, 578 RAN rows, 55 switches.
- **census19** (Freedom/Vidéotron, Xplornet, T-Mobile PR, Aeronet, AT&T MX): verify 25 / 10 unverifiable / 0 wrong. Shares ND
  except AT&T MX 14.9% (IFT Q2 2024, subs 23,011,171). Launches: Vidéotron 2020 (Freedom's own 2023), Xplornet 2021 (FWA),
  T-Mobile PR 2019 (3 Dec 2019), Aeronet ND (FWA; only a 2022 plan read), AT&T MX 2022 (Dec 2021 soft launch was 50 test
  devices: not a paid offer, so 2022). Core: Vidéotron Samsung NSA gateway; others ND. Gov: T-Mobile PR Germany + KfW via DT
  (core9 figures); none elsewhere. Coordinator fix: US|AT&T parent_group independent -> 'AT&T' (AT&T Inc. also runs AT&T
  Mexico: Part A rule (a), China Telecom precedent). Aeronet parent_group not_yet_collected (no owner stated).
  Follow-ups: Quebecor 5% holders; Freedom 2023 RAN; Xplore core and owners; Aeronet owner and paid-5G date (if none by
  31 Dec 2026, it may belong on the check list); T-Mobile PR vendors; AT&T MX core, Nokia contract date; CRTC shares.
- **census20** (Russia MTS, MegaFon, Beeline, T2; Armenia MTS/Viva): verify 19 / 13 unverifiable / 0 wrong (many hosts
  refuse fetches). Shares all ND (subs MTS 83.4M, T2 48.9M, Viva 2,344,193). Launch 2026 for the four Russian operators
  (Interfax 11 Sep 2026; earlier zones/pilots not counted), Viva 2023. Cores all ND. Gov: T2 Rosimushchestvo 35.91% via
  Rostelecom (AR 2025 p.187 'Shareholder 1', named by Interfax 2022 with identical percentages: accepted); Viva Republic of
  Armenia 20% direct (Interfax, Aug 2025); MTS Sistema 42.09% private, none.
  Coordinator fix: MTS 2017 and T2 2019 Ericsson '5G-ready' deals coded ran5 'some' + first_contract -> moved to ran4 'some'
  (RAN rule: network-wide wording goes to 4G only; Ericsson stopped deliveries in 2022, before the 2026 5G network);
  ran5 and first_contract ND.
  Follow-ups: Russian operator shares (Roskomnadzor / company-stated); Rostelecom 20.98% and 8.44% holders (Telecom
  Investitsii, VTB) and state control; MegaFon / VimpelCom owners from primary pages; vendors of the 2026 Russian networks;
  Beeline: census row says fixed-wireless only, Interfax calls the 2026 launch mobile (note kept: check); Armenia PSRC share;
  Viva's 20% board seat; Viva RAN/core.

## Round 8 reports (census21-22, Sonnet; 2026-12-11)
Check: 341 operators, 320 stakes, 591 RAN rows, 55 switches.
- **census21** (Tele2 KZ, UCOM, Cellfie, MagtiCom, Silknet): verify 25 / 6 unverifiable / 0 wrong. Shares: Cellfie 23%,
  MagtiCom 41%, Silknet 36% (ComCom AR 2025, Q4 2025); Tele2 KZ ND (Kcell's AR gives 25.3%: another operator's table);
  UCOM ND, subs 752,890. Launches: Cellfie 2023, MagtiCom 2024, Silknet 2023, UCOM 2024 (1 Nov 2024; SA upgrade in note).
  Core: UCOM Nokia; others ND. Gov: none (Tele2 KZ sold 100% to Power International Holding, Qatar, Jan 2025, so no
  Kazakhtelecom chain; PIH holders unread). RAN: UCOM 4G Nokia most ('around 70 percent' of the network), 5G Nokia ND;
  Cellfie 5G Nokia all (Nokia 'sole RAN supplier in the deal', which includes the new 5G sites), 4G ND (legacy replacement
  unstated, SaskTel precedent); Silknet 4G Ericsson most, Huawei some.
  Coordinator fix: Tele2 KZ launch 2021 -> ND (Sep 2021 network ran on a frequency permit 'in test mode', single pilot area,
  no paid offer stated: Kcell precedent). parent_group not_yet_collected (PIH group unknown).
  Flag: Silknet launch 2023 (company announcement, 15 Dec 2023) vs ComCom saying Silknet lacked suitable 5G spectrum then;
  5G spectrum bought Jun 2025. Kept 2023 (operator's statement; a DSS launch counts), follow-up.
  Follow-ups: Tele2 KZ dated paid launch, PIH owners, vendors; MagtiCom RAN/core/contract, owners behind its US holding
  companies; Silknet vendors and launch spectrum; Cellfie core; UCOM PSRC share, Fora Bank owner.
- **census22** (Makedonski Telekom, Telekom Srbija mts, Telekom Slovenije, T-2, Telemach SI): verify 27 / 2 / 0. Shares
  (regulator): MKT 46.37% (AEK Q4 2025 via Telecompaper; republished regulator figure), mts 41.48% (RATEL Q2 2026),
  Telekom Slovenije 33.46%, T-2 6.08%, Telemach 25.55% (AKOS end 2025). Launches: MKT 2022, mts 2025, TS 2020, T-2 2022
  (Oct/Dec 2020 was a pilot), Telemach 2021. Cores: TS Ericsson, Telemach Nokia (United Group), others ND. Gov: MKT Germany
  + KfW via DT (core7); Serbia 58.11% direct (investors page, undated); Slovenia 62.54% direct + Kapitalska družba 5.59%
  state_owned_company (KAD AR 2024: sole shareholder the Republic; accepted, it holds the stake as a company, not as a
  pension fund); SDH 4.25% dropped. MKT 'swapped 100% of the radio network to Ericsson' -> 4G all (RAN rule).
  T-2 keeps own_network (national roaming on A1 since Jun 2024 noted; Telemach takeover not completed).
  Follow-ups: AEK primary report; MKT core/contract; mts core, contract dates, dated shareholding; T-2 owners and core;
  Telemach SI RAN; TS 5G RAN share wording.

## Round 9 reports (census23-24, Sonnet; 2026-12-11)
Check: 351 operators, 328 stakes, 603 RAN rows, 55 switches.
- **census23** (One Albania, Vodafone AL, Cytamobile-Vodafone, Cablenet, Andorra Telecom): verify 29 / 2 / 1 wrong (a search
  answer's Ericsson-core claim for Cyta not supported by its page: not coded). Shares (regulator): One 50.2%, Vodafone AL 49.8%
  (AKEP 2025), Cyta 52.1%, Cablenet 10.6% (OCECPR Q4 2025); Andorra ND + subs. Launches: One 2024, Vodafone AL 2024, Cyta 2021,
  Cablenet 2025 (5G on Cyta's shared RAN in its own spectrum from mid-2025; FAS 'inaugural rollout of 5G services'; census
  said Jan 2026 plan launch), Andorra 2021. Core: One Ericsson; others ND. Gov: One Corvinus 37.9% via 4iG; Vodafone AL e&
  17.005026% via Vodafone; Cablenet Tunisie Telecom chain via GO plc (batch2); Andorra Govern 100% (Law 33/2014); Cyta
  Republic of Cyprus pct ND. Cablenet own_network kept (own spectrum on a shared RAN, APT precedent).
  Coordinator fixes: Cyta gov via_parent -> direct (Cytamobile-Vodafone is Cyta's own business; TCC Tonga precedent for a
  statutory body without shares); Cyta 4G Huawei 'all' -> not_disclosed (the only source is an unnamed manager in BIRN).
  Follow-ups: Cablenet exact 2025 start; Cyta RAN/core primary source and subs; Vodafone AL 5G RAN/core; One 5G contract
  before Nov 2024 and 4iG chain percentages; Andorra core, BOPA law text.
- **census24** (Monaco Telecom, TIM San Marino, Nova, Sýn, Faroese Telecom): verify 28 / 9 / 0. Shares: Nova 31.4%, Sýn
  25.1% (Fjarskiptastofa end-2025, as census02 Síminn), Faroese Telecom 76.83% (Fjarskiftishagtøl 2024); Monaco, San
  Marino ND. Launches: Monaco 2019, Nova 2020, Faroese 2024; San Marino ND (2018 'open laboratory' / 'commercial tests'),
  Sýn ND (Sep 2020 first transmitter only). Cores: Monaco Huawei ('all elements of the 5G network'), Faroese Ericsson (NSA
  Cloud Core). Gov: Nova LSR 9.5% (law_coverage, census02); Faroese Government of the Faroe Islands 100%, level territory;
  Monaco's state co-owner uncoded (45% only on Wikipedia; batch2 Epic precedent).
  Follow-ups: Nova's other >=5% funds (Birta 13%, Stapi 8.6%, Lífsverk 6%, Festa 5.8%, Verzlunarmanna 5.1%) against the
  pension rule's board test (census02 Brú precedent; Landsbréf-Úrvalsbréf 5% is a bank-subsidiary investment fund, not a
  state holding, left uncoded); Monaco government % from a primary source; San Marino paid launch, owner (49% state stake
  only on an aggregator), share; Sýn paid launch, RAN, LSR stake; Nova core and 4G RAN; Faroese Ericsson-replaced-Huawei
  source; Monaco 5G core named separately.

## Round 10 reports (census25-26, Sonnet; 2026-12-11)
Check: 361 operators, 332 stakes, 619 RAN rows, 55 switches.
- **census25** (2degrees, One NZ, Spark, Ålcom, JT Guernsey): verify 42 / 10 / 0. Shares (regulator): 2degrees 22%, One 37%,
  Spark 38% (Commerce Commission 2025 Monitoring Report Fig 5.14, Jun 2025); JT Guernsey 21.5% (16,186 of 75,126, 2023,
  Statistics Jersey for GCRA/JCRA, computed within one table); Ålcom ND. Launches: 2degrees 2022, One 2019, Spark 2019 (FWA
  first), Ålcom 2022, JT Guernsey 2026 (17 Jun). Cores: 2degrees Ericsson (packet core, not labelled 5GC), One Ericsson
  5G Core (2025), Spark Ericsson SA (2023), JT Ericsson (end-to-end, census24 Monaco reading); Ålcom ND. Gov: JT Government
  of Jersey 100% via JT Group, level territory (new parent; only a Jersey Evening Post CEO quote was readable); NZ ACC
  3.62% and NZ Super 2.88% of Spark dropped (<5%). RAN: 2degrees 5G Ericsson all ('sole 5G RAN partner'); Spark 5G Nokia
  most ('majority supplier') + Samsung.
  Follow-ups: Åland operator shares; Mariehamns Telefon's other 42.4% (Town of Mariehamn?), which would make a local gov
  row on Ålcom; Ålcom 5G vendors; JT AR 2024 (Ericsson Jun 2023 contract, JT Group % of JT Guernsey); States of Jersey
  Group AR 2025 for the 100%; GCRA 2024 table; One NZ first contract; Spark Samsung Mar 2020 contract; 2degrees owners' %.
- **census26** (Djezzy, Telecom Egypt, Inwi, Mattel, Chinguitel): verify 22 / 3 / 0. Shares: Djezzy 31.55% (ARPCE Q4 2025,
  within one table), Inwi 34.12% (ANRT end-2025 via Finances News, census03 precedent); TE, Mattel, Chinguitel ND.
  Launches: Djezzy 2026 (GSA 2026 too), TE 2025, Inwi 2025, Mattel 2026, Chinguitel 2026. Cores all ND. Gov: Djezzy FNI
  96.57% (Developing Telecoms 2022); TE Government of Egypt 70% (census07 source); Chinguitel Government of Sudan 22.6% of
  Sudatel via_parent; Inwi none coded; Mattel none (Telecel Group bought it from Tunisie Telecom 2022).
  Coordinator fix: TE core Ericsson -> ND (evidence is a Feb 2024 NSA trial; the commercial core is not named).
  Follow-ups: Inwi: Zain 15.5% (Zain AR 2025; if confirmed add zain_gov() via_parent) and Al Mada's 69%; TE subs, NTRA
  split, commercial core, own launch release; Djezzy vendors, FNI 96.57 vs 100, launch day; ARTE shares, Mauritanian
  vendors, Telecel Group owners, Sudatel % of Chinguitel.

## Round 11 reports (census27-28, Sonnet; 2026-12-11)
Check: 371 operators, 338 stakes, 628 RAN rows, 55 switches.
- **census27** (Rimatel, Emtel, Mauritius Telecom, C&W Seychelles, TNM): verify 16 / 3 / 0. Shares: Emtel 35% (ICTA Dec 2025
  as republished in a CARE Africa rating report, rounded; Emtel's own 47.1% not used); others ND (MT 61% is Omdia; C&W 51%
  is Airtel's 2018 document; TNM 42% trade press). Launches: Rimatel 2026, Emtel 2023, MT 2021 ('launched the 5G
  services' in four Experience Zones for registered users), C&W 2020, TNM 2025. Core: TNM Huawei (packet core upgraded as
  'the platform for the 5G launch'); others ND (Emtel's Juniper 'core of the network' is promotional). Gov: MT Government
  of Mauritius 33.49%; none elsewhere (C&W sold by LLA 2019; Emtel Currimjee 60% / Bharti 15%; TNM Press Corp 45.21%).
  Follow-ups under existing rules (not Shen questions): Seychelles Pension Fund ~22% of C&W (2005 Act; board chosen by the
  President would meet the board test: read the Act and a filing for the %); Mauritius NPF 6.55% and SBM 19% of MT (AR
  holding chart is an image; MT board seats); Rimatel owners/vendors/share; Emtel and MT vendors; C&W listing documents
  (cwseychelles.com TLS fails); Press Corporation owners; MACRA share.
- **census28** (Africell AO, Unitel AO, MTC Namibia, Eswatini Mobile, Econet Lesotho): verify 31 / 1 / 0. Shares: Africell
  25.5%, Unitel 73.3% (INACOM 2025 via Telecompaper); MTC 87% company_reported (CRAN unreachable); Eswatini, Econet ND.
  Launches: Africell ND (2022 FILDA activation demo only), Unitel 2022 (NetCasa FWA), MTC 2025, Eswatini Mobile 2025,
  Econet LS 2024. Core: Unitel Ericsson (EPC + 5GC, Mar 2025); others ND. Gov: Unitel IGAPE (pct ND) + Sonangol 50%; MTC
  Government of Namibia 60.13% direct + GIPF 28.78%; Econet LS Government of Lesotho 30% (LCA AR 2014/15, old).
  Coordinator fixes: GIPF partial -> gov_appoints_board (Government appoints 6 of 9 trustees, GIPF profile p.6: a majority,
  NSSF Uganda precedent; BPOPF stays partial, minority) and added to schema.PENSION_FUNDS; IGAPE 35.0 -> pct ND (the coder
  subtracted the 15% IPO sale from the 50/50 split; a figure computed across sources is not coded).
  Follow-ups: Africell public launch; ESCCOM shares and Eswatini Mobile holders' %; LCA statistics and a newer Lesotho 30%
  filing; Econet Global owners; CRAN report; Unitel post-IPO register (IGAPE %); 5G vendors for MTC, Africell, Eswatini
  Mobile, Econet LS.

## Round 12 reports (census29-30, Sonnet; 2026-12-11)
Check: 379 operators, 342 stakes, 637 RAN rows, 55 switches.
- **census29** (Rain, Telkom SA, Paradise Mobile, Babilon Mobile): verify 30 / 3 / 0. Shares all ND (ICASA no split incl.
  rain; RA Bermuda gives One 52%, Digicel 44% only); Telkom subs 25,671,212 (31 Mar 2026). Launches: Rain 2019 (5G home
  for select customers, Huawei 18 Sep 2019), Telkom 2022 (FWA), Paradise 2023 (Dec), Babilon 2026 (17 Aug; GSA 2026).
  Cores: Rain Huawei (SA, Jul 2020), Paradise Mavenir (converged packet core, 'vEPC, 5G'); others ND. Gov: Telkom
  Government of RSA 40.51% + GEPF 11.08% direct (IR 2026); PIC not named in the FY2026 table, so not coded. RAN:
  Paradise Mavenir all ('complete end-to-end network'), Rain Huawei + Nokia ND. Rain and Telkom keep 'fixed-wireless only'.
  Coordinator fix: Babilon Baicells moved from 4G-only to ran5 + ran4 not_disclosed, first_contract 2021-11-29 (the
  vendor's release names '4G and 5G base stations', so it is 5G equipment; the news article's 'transition to 5G'
  framing is a lower tier).
  Follow-ups: Rain share/subs, 4G RAN, holders after Sep 2024; Telkom core, PIC; Paradise owners, RA Bermuda Fig 33 data,
  May vs Dec 2023 launch; Babilon owners, statistics, exact 5G start.
- **census30** (Personal AR, Entel BO, Entel CL, WOM): verify 16 / 11 / 0. Shares: Personal 33.8% (competition authority
  decision, the page census08 used for Movistar AR 24.4%), Entel BO 54% (ATT end-2023 via DPL News), Entel CL 34.2%, WOM
  20.5% (Subtel Mar 2026). Launches: Personal 2023, Entel BO 2025 (paid packs in Experience Zones), Entel CL 2021, WOM
  2022. Core: Personal Nokia (one of several), Entel CL Ericsson NSA; others ND. Gov: Personal ANSES-FGS 11.42% direct
  (census08 figure/source/board seat; direct because Personal is Telecom Argentina's own brand); Entel BO Bolivian state
  majority, pct ND; Entel CL, WOM none. WOM independent (creditor-owned; ownership from a cached answer, SGX 403).
  Follow-ups: Entel BO DS 29544 or memoria for the %, ATT 2024-25 split, vendors; WOM vendors and Mar 2026 owners; Personal
  RAN, other cores, first contract, launch day; Entel CL AR ownership chart.

## Round 13 reports (census31-32, Sonnet; 2026-12-11)
Check: 387 operators, 352 stakes, 645 RAN rows, 55 switches.
- **census31** (DirecTV CO, CNT EC, Digitel VE): verify 20 / 2 / 0. Shares: CNT 17.68% (ARCOTEL Dec 2025 xlsx, 3,240,171 of
  18,327,940, census04 method), Digitel 37.76% company_reported (Digitel citing CONATEL; 9M users), DirecTV ND. Launches:
  DirecTV 2020 (FWA only), CNT 2025, Digitel 2025 (FWA only). Core: Digitel Ericsson ('entire central core'); others ND.
  Gov: CNT MINTEL 100% direct. RAN: CNT 5G Nokia + Huawei ND, 4G Huawei ND; first contract Nokia 2021-03-01.
  Coordinator fixes: CNT core Huawei -> ND (2022 academic paper on the 2019-21 trial network; Telecom Egypt precedent);
  Digitel parent_group independent -> not_yet_collected (no ownership page read).
  Follow-ups: CONATEL operator split; Digitel owners (Telvenco/Cisneros) and RAN; CNT core primary source and Nokia
  releases (403); DirecTV FWA vendor roles.
- **census32** (DNB wholesale; CelcomDigi, Maxis, unifi Mobile, YTL Yes retail_on_wholesale): verify 30 / 4 / 0. DNB:
  launch 2021, RAN Ericsson all ('exclusive partnership'), core Ericsson, vendor_operates True, first contract 2021-07-01
  (selection announcement); no gov row (MOF Inc divested its 31.18%, Light Reading 23 Oct 2026; a government special
  share remains, terms unread). Retail rows reuse Ericsson 'via DNB'. Shares (MCMC 2025): CelcomDigi 40.3% (Digi 22.3 +
  Celcom 18.0, one table), Maxis 31.4%; unifi, Yes ND (inside 'others' 11.3%). Launches: CelcomDigi 2022, Maxis 2023,
  unifi 2022, Yes 2021 (YTL Power AR 2025 'first telco in Malaysia to offer 5G services'; paid 5G plans 26 May 2022:
  flagged, kept on the Mauritius Telecom precedent). Gov: CelcomDigi Khazanah 36.69% + EPF 19.36% via Axiata, Norway
  53.97% via Telenor, EPF 10.744% direct; Maxis stc 25% of BGSM (state_owned_company) + EPF 13.15%; unifi Khazanah
  20.10% + EPF 23.98%; Yes EPF 10.00% of YTL Power. PNB/ASB unit trusts not coded (batch3).
  Follow-ups under existing rules: KWAP 9.00% + 1.23% of TM (Retirement Fund Act 2007, Act 662: law_coverage once the Act is
  read); DNB co-owners' state holders via the chain rule once per-owner % is sourced, and the special share's terms /
  board seat; unifi and Yes subs; YTL Corp holders and the other 40% of YTL Communications; DNB contract signing date;
  Maxis launch release; retailers' 4G RAN; Digi's own 5G start.

## Round 14 reports (census33-34, Sonnet; 2026-12-11): CODING COMPLETE
Check: 395 operators, 357 stakes, 653 RAN rows, 55 switches. All census main rows in census13-34 are coded.
- **census33** (beCloud wholesale; life:) on beCloud; DST, imagine, Progresif on UNN): verify 25 / 15 / 0. Shares all ND.
  Launches: beCloud 2026 (live 1 Jan 2026), life:) 2026 (5G open to its subscribers 1 Apr 2026; no separate fee stated:
  coded main, so the 'CHECK paid offer' flag is resolved on the subscriber-access reading), Brunei retailers 2023 (AITI
  joint release, 22 Jun 2023). Cores ND. Gov: life:) Turkish state via Turkcell (coded_batch2 figures; Belarus's state sold
  its last 20% of BeST Dec 2022); Progresif Darussalam Assets (state_holding_company, pct ND, 'government-linked company
  under Darussalam Assets'); beCloud none coded (50%/51% state claims unreadable or 2021 opposition source); DST, imagine
  none (owners not stated). Brunei retailers reuse UNN's Huawei 'via UNN'.
  Coordinator fix: Irteya RAN rows removed from beCloud and life:) (named only as a partner for 'further deployment and
  operation', not shown supplying equipment; DirecTV census31 precedent).
  **Belarus MTS / A1 (census list, pilot_only)**: the vbr.ru 20 Oct 2026 '199-299 rubles' report is about MTS *Russia*, not
  Belarus. MTS Belarus launched 5G to subscribers on 3 Apr 2026, ~1,100 base stations in five cities
  (tech.onliner.by/2026/04/03/mts-zapuskaet-5g-set-dlya-svoix-abonentov); on the life:) reading it should move to main as
  retail_on_wholesale on beCloud. List change + new row: follow-up pass (census_sweep.py, then code). A1 Belarus had not
  launched as of 26 May 2026 (tech.onliner.by/2026/05/26/skorost-5g-interneta): stays pilot_only.
  Follow-ups: beCloud holders (EGR extract) and vendors; DST, imagine owners; AITI shares; Belarus shares; MTS Belarus
  'Интернет 5G' price; UNN Huawei from a non-advertorial source.
- **census34** (Next-Gen Infraco, Comsol, NBN Co; all wholesale): verify 34 / 9 / 0. Launches: NGIC ND, Comsol 2026 (first
  consumer services Sept 2026, ITWeb; FWA only), NBN Co ND (no dated first 5G customer). RAN: NGIC Nokia all (5G and 4G),
  Comsol ZTE all (turnkey), NBN Ericsson all ('sole supplier of 4G and 5G radio access', iTnews 1 Dec 2022). Cores: NGIC Nokia
  NSA, Comsol ZTE; NBN ND. Gov: NBN Commonwealth of Australia 100% direct, board seat yes (AR FY26); NGIC Government of
  Ghana pct ND; Comsol none (private).
  Coordinator fixes: NGIC launch 2026 -> ND (NCA cleared commercial wholesale on 3 Mar 2026, but 'No Ghanaian telecom
  operator has confirmed connecting' (Ecofin), so no 5G sold yet; GSA 2026 stays in gsa_launch_year); NGIC government 10
  -> pct ND ('per media reports' 10% vs 'just under 10%'; Rogers precedent, approximate).
  **List change for the follow-up pass**: Afrihost is now named as a Comsol retailer (billionaires.africa, Aug 2026). Part A
  said add a retail row once a source names one: add Afrihost as retail_on_wholesale on Comsol in census_sweep.py, then code.
  Follow-ups: NBN first paying 5G mmWave customer; NGIC connections since March, shareholder % from a filing, Nokia contract
  date (27 May 2024?); Comsol go-live and shareholding; NBN core.

## Spot-check, rounds 6-14 (Sonnet batches census17-34; 2026-12-11)
10 facts, seeded (spotcheck_sample_rounds6_14.py, seed 20261211): 4 market shares, 4 government stakes, 2 RAN share
categories, coded values only, at most one per batch (10 different batches). Each was checked against a fresh download
(9 by curl, SaskTel's Samsung release via WebFetch after a curl 403). Result: **10 of 10 confirmed**
(spotcheck_2026-12-11_rounds6-14.csv): Telekom Slovenije 33.46%, MagtiCom 41%, Vodafone Albania 49.8%, U Mobile 17.0%;
Faroese Government 100% of Faroese Telecom, ANSES-FGS 11.42% of Telecom Argentina, EPF 23.98% of TM, Federal Republic 14.1%
of DT; SaskTel Samsung 5G 'all' ('sole vendor'), NBN Co Ericsson 5G 'all' ('sole supplier').
Caveat: the sample covers coded values only. The errors found in rounds 7-14 were judgment calls the coordinator fixed
before commit, not misread figures: 5G-ready deals coded as 5G (census20), test-mode and trial evidence used as a launch
or core (census21, 26, 31), an anonymous 'all' (census23), computed or approximate percentages (census28, 34), and a partner
named as a vendor (census33). A fresh-download check can't catch these, so this result doesn't certify them.
