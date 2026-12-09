# Stage 3 handoff (census coding): read this first in a fresh session

Updated 2026-12-09 (Part A session: Prof. Shen's answers applied; no round 4 started).

## State
- Committed through Part A: census01-12 coded (292 panel operators), Shen's 2026-12-09 rules applied to every coded row.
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
- Coder model from round 4: Sonnet (decided). The 5-fact spot-check of Sonnet batches in rounds 4-5 is still a proposal.

## Next
1. Round 4: census13 (HK) + census14 (Taiwan) on Sonnet (or census13 + the FU[2] retrofit). Then spot-check, `--check`,
   commit, and refresh this note. Coders now set `network_model`, `wholesale_network`, `share_source`, `parent_group` per
   operator (brief, "New keys"). HK/Macau SAR stakes: level territory + 'FLAG: SAR government'.
2. Rounds 5-14: census15-34. census30 (Argentina|Personal) must code ANSES-FGS as census08's Movistar AR row.
3. Still pending from before: FU[2] retrofit for census07-10 (31 cached answers, not applied); round-3 follow-ups not yet
   written to FU[3].

## Prof. Shen's plan before Dec 23 ([now] parts done this session)
1. Finish the remaining operators incl. Canada. [now: done, Canada batched] -> 103 main rows in census13-34.
2. Keep every country (China, US). [now: confirmed]. [later, follow-up pass] China Broadnet radio vendor; Swedish
   operators' shares, with PTS's own statistics counted as one regulator table.
3. parent_group column. [now: done, `parent_groups.py`, 292 rows; brief updated] 49 values: independent 90,
   not_yet_collected 5 (Indosat Ooredoo Hutchison, XLSmart, Zain KSA, NOS, Neotel: no consolidation stated).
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

## Genuinely new questions for Prof. Shen
1. third_party shares (20 first-half rows: Uzbekistan x3, Israel Partner/Pelephone/HOT from Cellcom's estimate,
   Vietnam x3, Tajikistan x2, Turkey Vodafone, Indonesia x3, Elisa Eesti, China x4): keep until the share-gap sweep, or
   set ND now (her rule allows only regulator or the operator's own figure)?
2. parent_group conventions used: the group's home operator gets the group name; a controller that is not a telecom
   group gives 'independent' (CK Hutchison's Three units, Bouygues, PPF's O2 CZ, Rakuten, SoftBank Group, SK Inc., LG,
   Keppel/M1, NJJ's Salt/eir/lifecell/Movistar Chile); 50:50 or equity-accounted ventures are 'independent' (VMO2, Telco
   OI, Mascom, LMT, Orange Tunisie, Irancell, Mobily). OK?
3. GSA's Africa summary says 'three operators in Tunisia' launched in 2025 without naming them; coded 2025 on all three
   Tunisian rows (Tunisia has exactly those three). Accept, or not_disclosed?
4. NBN Co: added as a wholesale row (fixed-wireless only). It is a fixed-broadband wholesaler; keep it in the census?
5. Ghana: Next-Gen Infraco has no retailer on record and its exclusivity was scrapped; MTN Ghana and Telecel got their
   own 5G licences in 2026. Add Ghana's own-network launches (if any by 31 Dec 2026) in the list-gap follow-up?
6. Movistar AR: Telecom and Telefónica Argentina have worked 'como una única organización' since 1 Dec 2025 (press,
   search only), legal merger pending. Does operational integration count as a merger for the separate-row rule?

Still open from earlier rounds (not answered on 2026-12-09): Orange Tunisie / Investec, Qatar Foundation; round-1
coder questions for census03-06 are to be re-listed by the FU[2]-style retrofit.

## Follow-up pass (after all coding)
Temasek chain on Airtel Africa opcos (needs Airtel Africa's major-shareholder note); LIC in Bharti Airtel; Samoa NPF;
FGS against Telecom Argentina's 2025 20-F; SK Inc. NPS on DART; Movistar AR/CO merger or rebrand status; ACCC shares;
China Broadnet RAN; Swedish shares (PTS); share-gap sweep incl. the third_party rows; the citations listed above;
Shen's deferred backfills (memory note 5g-after-second-half-followups).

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
