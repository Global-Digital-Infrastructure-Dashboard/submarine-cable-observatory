"""Coding of second-half census batch census15 (Macau: China Telecom; Philippines: DITO; Cambodia: Metfone; Laos: Unitel; Peru: Bitel;
5 operators), coded on 2026-12-10 under Prof. Shen's schema (schema.py) and the Stage 3 brief (stage3_coding_brief.md). Values come only
from pages read at coding time (copies, with extracted text for the PDFs, in data/5g_direct/census15/); anything a page didn't state is
not_disclosed. Verification log: 5g_expansion/verify_2026-12-10_census15.csv. Not cited: Wikipedia, LinkedIn, Scribd, PowerTec, factrail,
AidData, eSIM/SIM guides, market-research aggregators. bnamericas, ookla and Khmer Times / Phnom Penh Post (Cloudflare) refused our fetches.

Batch notes:
- Viettel group (Metfone, Unitel, Bitel). Government: the State of Vietnam (owner rights exercised by the Ministry of National Defence)
  100% of Viettel Group, the same holder, figure and date as coded_batch1 (Vietnam|Viettel, Decree 05/2018, 11 Jan 2018). batch1's cited
  page (vpcp.chinhphu.vn) no longer shows the Viettel text when fetched today (2026-12-10), so the state link here is the Vietnam Ministry of
  Science and Technology page of 15 Jan 2018 (english.mst.gov.vn: 'recognised as the national defence and security enterprise with 100
  percent State-owned capital'; the page was read). Chain figures from Viettel Global Investment's AR 2025 (VGI, p.13 shareholder list of
  9 Sep 2025: Viettel Group 99.028%; p.57 consolidation table): Viettel (Cambodia) Pte. Ltd. (Metfone) 90% subsidiary; Star Telecom (Unitel,
  Laos) 49% ASSOCIATE; Viettel Peru S.A.C. is not a VGI subsidiary (VGI p.95 lists it as an affiliate of Viettel Group; VietnamPlus, 12 Nov
  2024: Viettel Peru 'with 100% of capital sourced from Viettel'). Percentages are never multiplied. Not found in any page read: who holds
  the 10% of Viettel (Cambodia) Pte. Ltd. (so no Cambodian state holder is coded; to check). parent_group 'Viettel' for Metfone and Bitel.
- Unitel (Star Telecom): the company calls it 'a joint venture between Viettel and Lao Asia Telecom' (VGI AR 2025 history p.13); Lao Asia Telecom
  51% (APT 2021 report p.27: 'GOL (51%)'; LAT 'owned and operated by the army of Laos'), VGI 49% as an associate (not consolidated). Coded
  'Viettel / Lao Asia Telecom (joint venture)' by the Mascom precedent (a source calls it a joint venture); NEW QUESTION: VGI equity-accounts
  it, so Viettel may not 'control' it (the census calls it 'Viettel subsidiary'); 'independent' is the alternative.
- Unitel share: the only regulator figure is the Lao Ministry of Technology and Communications' 36% for 2020 (APT Expert Mission 2021
  report, Table 8, 'Source: MTC'; republished by APT). It is DISPUTED inside the same report (text p.27 says Unitel has '57% market share
  with 3.5 million subscribers'; Table 9's Unitel counts, 304,032 3G + 1,512,493 4G, are about 31% of its 5.86 million total) and old. The
  brief says a regulator figure always wins, so 36% is coded with year 2020 and the conflict in the note. VGI AR 2025 (p.18) states
  'Mobile Market Share: 51.7%' for Laos (company_reported, 2025), not coded. NEW QUESTION: keep the 2020 regulator figure or use the 2025 company one.
- Metfone share: no Telecommunications Regulator of Cambodia (TRC) operator table was found (the cached answer found none; a web search
  found only aggregator figures). VGI AR 2025 (p.18) says Cambodia '#1 Mobile Market Share: 45%' (company_reported, 2025; the page's columns
  are interleaved, the position was read from the PDF text coordinates: 45% sits on the Cambodia line, 51.7% on the Laos line).
- Bitel share: OSIPTEL press note 78-2026 (8 Jun 2026): Bitel 24.01% of the 39.4 million lines that carried traffic in the last three months,
  end of Q1 2026 (regulator; counts come from operators' NRIP reports on OSIPTEL's Punku portal, not read).
- DITO share: no regulator operator table found. The company reports counts only (16.17 million mobile and 0.40 million FWA subscribers at
  31 Dec 2025, DITO CME 17-A). No share is computed (never combine separate reports); the count is in subs.
- Macau China Telecom share: CTT's 'Major Telecommunication Service Statistics (2025)' gives market totals only (no operator column; mobile
  services total 1,495,213 at 12/2025). China Telecom publishes no Macau count in the filings read.
- Launch years: Macau CT 2022 (Macao News: 'China Telecom, meanwhile, rolled out its 5G service on 23 December 2022'; the census row's
  Wikipedia date is Jan 2023, not used; CTT's licence was issued 7 Nov 2022). DITO 2021 (commercial operations 8 Mar 2021, 5G audited
  before launch; Nokia's 26 May 2021 release: the 5G network 'formally launched in May 2021'; both 2021, exact date kept in the note).
  Metfone 2026 (Ministry of Posts and Telecommunications: customers of the three operators 'will be able to access 5G services from 12:01
  a.m. on January 1, 2026'; Telecom Review Asia, 2 Jan 2026; the 5G FWA service was announced separately in Dec 2026 per Developing Telecoms,
  and an April 2026 retail-plans story in the cached answer was not read). Unitel 2024 (VietnamPlus, 20 Nov 2024: 'Unitel launched its 5G
  services'). Bitel 2024 (gala and 'lanzó su red 5G', Zoom Empresarial, 16 Nov 2024; ZTE's release is dated 20 Jan 2025; the 11 Nov 2024
  date in the cached answer was not found in a page read). Bitel's is a 'launch' report, not an explicit 'commercial' wording (census row flags it weak).
- RAN/core: Nokia 5G RAN for DITO, Mindanao only, coded 'some' (regional split, census04 precedent); Huawei and ZTE are named only as
  'prime network vendors' (Light Reading, 7 Oct 2020) or 'one of our key suppliers' (Huawei, DITO CME 17-A), not by generation, so they are
  coded in 4G not_disclosed; DITO's 5G core vendor is unnamed ('Best Network 5G SA Core Network Construction Award' is not a vendor). Metfone:
  Huawei 5G RAN not_disclosed (RCR, 10 Jun 2020: 'opted to work with Huawei in August 2019 for its 5G network build-out'; a build-out choice, no
  contract date or share). Bitel: ZTE 4G RAN not_disclosed (BBUs and AWS/B40 products, 20 Jan 2025) and a US$150 million 1,000-antenna 5G
  deployment with ZTE (Eyeshenzhen, 11 Mar 2025: 'ZTE provide advanced baseband units and AWS/B40 band equipment'), coded ZTE 5G RAN
  not_disclosed. Unitel and Macau China Telecom: no vendor named in any page read. Unitel and Metfone's 5G core: not named.
- Government, DITO: China Telecommunications Corporation 40.00% of DITO Telecommunity (DITO CME 17-A, 31 Dec 2025, 'a People's Republic of
  China state-owned corporation'); the owner body (SASAC) is filled from schema.OWNER_BODIES. The other 60.00% is DITO Holdings
  (Udenna Group; DITO CME effective 46.70%). No Philippine state holder in the pages read. Board seat for China Telecom not checked.
- Government, Macau China Telecom: same figures, date and source as coded_batch_core9 (China Telecom): China Telecommunications Corporation
  63.90% and Guangdong Rising Holdings Group 5.24% of China Telecom Corporation Limited (AR 2025, 31 Dec 2025). China Telecom Corporation Limited's
  AR 2025 note 7 says the group acquired in 2008 'the entire equity interests of China Unicom (Macau) Company Limited (currently known as China
  Telecom (Macau) Company Limited)'; the current holding is not restated, so 100% is the acquisition figure. No Macau SAR government stake in
  China Telecom (Macau) is shown in any page read, so no 'territory' row (FLAG: SAR government) is coded. China Telecom (Macau) is not in the
  Macau SAR stake chain of CTM (census13).
- parent_group: Macau CT 'China Telecom' (consolidated: AR 2025 note 7; China Telecom Corporation Limited runs operators in China and Macau;
  NOTE for the coordinator: parent_groups.py has China|China Telecom as 'independent', while the home operation should carry the group name
  'China Telecom'), DITO 'independent' (Udenna Group, a single-country conglomerate, controls 60% via DITO Holdings; China Telecom holds 40%,
  a minority; DITO CME consolidates DITO Telecommunity).
"""
from schema import G, ND, R, S, V, register

CODED_AT = '2026-12-10'
RETROFIT_AT = '2026-12-11'   # fuA: Bitel launch-day search; vendV1: Unitel notes (vendors re-searched, still ND)
VGI_AR25 = 'https://static2.vietstock.vn/vietstock/2026/4/29/1_vgi_2026_4_29_0699106_en_bctn_vtg_2025.pdf'

register(
    domains={
        'government': ['osiptel.gob.pe', 'ctt.gov.mo', 'edge.pse.com.ph'],
        'company': ['chinatelecom-h.com', 'dito.ph', 'nokia.com'],
        'research_industry_group': ['apt.int'],
        'news': ['revistaeconomia.com', 'macaonews.org', 'vietnamplus.vn', 'telecomreviewasia.com', 'zoomempresarial.pe', 'eyeshenzhen.com', 'rcrwireless.com',
                 'scandasia.com', 'philstar.com', 'lightreading.com', 'developingtelecoms.com'],
    },
    overrides={VGI_AR25: 'company'},
)

# ------------------------------------------------------------------ shared
MST_VIETTEL = 'https://english.mst.gov.vn/viettel-renamed-military-industry-and-telecoms-group-197136458.htm'
VIETTEL_GOV_QUOTE = ("Vietnam MST page (15 Jan 2018): 'Viettel was officially renamed Viettel Military Industry and Telecoms Group and recognised as the "
                     "national defence and security enterprise with 100 percent State-owned capital'; Decree 05/2018: 'the group will operate under "
                     "the management of the National Defence Ministry' (verified; same holder and figure as coded_batch1, Vietnam|Viettel)")
VIETTEL_HOLDER = 'State of Vietnam (owner rights exercised by the Ministry of National Defence)'

# Macau
CTT_LIC = 'https://telecommunications.ctt.gov.mo/en/News/Details/4032'
CTT_STATS = 'https://telecommunications.ctt.gov.mo/en/PublicInfo/MainStatistics/2025b'
MACAONEWS = 'https://macaonews.org/features/5g-has-finally-launched-in-macao-what-will-it-mean-for-the-city/'
CT_AR25_12 = 'https://www.chinatelecom-h.com/en/ir/report/annual2025/annual2025_12.pdf'
CT_AR25 = 'https://ar2025.chinatelecom-h.com/English/annual2025.pdf'
# Philippines
PSE_17A = 'https://edge.pse.com.ph/downloadFile.do?file_id=1913102'
NOKIA_DITO = 'https://www.nokia.com/newsroom/nokia-wins-5g-deal-with-dito-in-the-philippines/'
LR_DITO = 'https://www.lightreading.com/business-management/dito-says-it-s-on-track-to-break-philippines-duopoly-in-march'
SCAND_DITO = 'https://scandasia.com/philippines-dito-picks-nokia-as-5g-partner/'
PHILSTAR_DITO = 'https://www.philstar.com/business/telecoms/2021/03/12/2083556/dito-telecommunity-launches-commercially-visayas-and-mindanao'
# Cambodia
TR_KH = 'https://www.telecomreviewasia.com/news/service-news/27965-cambodia-launches-nationwide-5g-services-starting-january-2026'
RCR_KH = 'https://www.rcrwireless.com/20200610/5g/cambodia-inches-towards-5g-deployment'
# Laos
VNPLUS_UNITEL = 'https://en.vietnamplus.vn/viettels-subsidiary-a-success-model-in-vietnam-laos-economic-cooperation-post304325.vnp'
APT_LAOS = 'https://apt.int/sites/default/files/2022/05/APT_EM_2021_Laos_Report_Final.pdf'
# Peru
OSIPTEL = 'https://www.osiptel.gob.pe/media/ekvp4ujq/np-8-6-2026-mercado-peruano-servicio-m%C3%B3vil.pdf'
ZTE_BITEL = 'https://www.zte.com.cn/global/about/news/zte-and-bitel-revolutionize-perus-telecom-landscape-with-groundbreaking-collaboration'
ZOOM_BITEL = 'https://zoomempresarial.pe/2024/11/16/bitel-celebra-10-anos-en-peru-con-el-lanzamiento-de-su-red-5g/'
EYE_BITEL = 'https://www.eyeshenzhen.com/content/2025-03/11/content_31485270.htm'
VNPLUS_PERU = 'https://en.vietnamplus.vn/state-president-visits-and-works-with-viettel-peru-sac-post303905.vnp'

OPERATORS = [
    # ------------------------------------------------------------------ Macau
    dict(region='Asia-Pacific', country='Macau', operator_name='China Telecom',
         name_note='China Telecom (Macau) Company Limited (formerly China Unicom (Macau) Company Limited; China Telecom Corporation Limited group)',
         network_model='own_network', wholesale_network='not_applicable',
         network_model_note=("census row own_network; CTT release (7 Nov 2022): the 5G licensees 'must build on their own initiative, a network system capable "
                             "of achieving coverage' of 50% of the territory within 12 months (own licensed network; verified)"),
         parent_group=('China Telecom', "China Telecom Corporation Limited's AR 2025 note 7: the group acquired 'the entire equity interests of China Unicom "
                       "(Macau) Company Limited (currently known as China Telecom (Macau) Company Limited)' (2008); consolidated, and the group runs operators in "
                       "China and Macau. Same group as China|China Telecom [coded_batch_core9]; compare Hong Kong|China Mobile -> China Mobile [census13]"),
         share=ND("CTT's 'Major Telecommunication Service Statistics (2025)' (27 Jan 2026) gives market totals only (mobile services total 1,495,213 at 12/2025) "
                  "with no operator column; no company-reported Macau share or count found in the China Telecom filings read"),
         launch=V(2022, MACAONEWS, "Macao News: 'China Telecom, meanwhile, rolled out its 5G service on 23 December 2022' (verified; CTM launched 14 Nov 2022 "
                  "and CTT granted both 5G licences on 7 Nov 2022, eight years from 8 Nov 2022). The census row's 'Jan 2023' is not supported by this page"),
         ran5=[], ran5_note='no China Telecom (Macau) 5G RAN vendor named in any page read (CTT, Macao News); the mainland joint tenders are not Macau',
         ran4=[], ran4_note='no 4G RAN vendor named in any page read',
         gov=[G('China', 'China Telecommunications Corporation', 'state_owned_company', 63.9, 'China Telecom Corporation Limited', 'via_parent', '2025-12-31',
                CT_AR25_12,
                "same figure, date and source as coded_batch_core9 (China|China Telecom): AR 2025 shareholder table: 'China Telecommunications Corporation ... 58,476,519,174 "
                "63.90 ... State-owned legal person'; ownership chart: SASAC 90% of China Telecommunications Corporation, which holds 63.90% (verified)",
                link_url=CT_AR25_12, parent_pct=100.0,
                chain=("China Telecommunications Corporation 63.90% of China Telecom Corporation Limited; China Telecom Corporation Limited 100% of China Telecom "
                       "(Macau) Company Limited (AR 2025 note 7, p.184: 'the entire equity interests of China Unicom (Macau) Company Limited (currently known as "
                       "China Telecom (Macau) Company Limited)', acquired 1 Oct 2008; current holding not restated). Not multiplied")),
              G('China', 'Guangdong Rising Holdings Group Co., Ltd.', 'state_owned_company', 5.24, 'China Telecom Corporation Limited', 'via_parent', '2025-12-31',
                CT_AR25_12,
                "same figure, date and source as coded_batch_core9: AR 2025 shareholder table: 'Guangdong Rising Holdings Group Co., Ltd. ... 4,794,082,653 5.24 ... "
                "State-owned legal person' (verified). government_level left national as in core9 (holder's own owner not named in a source read)",
                link_url=CT_AR25_12, parent_pct=100.0,
                chain=("Guangdong Rising 5.24% of China Telecom Corporation Limited; China Telecom Corporation Limited 100% of China Telecom (Macau) Company Limited "
                       "(AR 2025 note 7). Not multiplied"))],
         gov_note=("No Macau SAR government (territory-level, 'FLAG: SAR government') stake or board seat in China Telecom (Macau) is shown in any page read; none coded. "
                   "China Telecom Corporation Limited's other state holders are below 5% (Zhejiang Provincial Financial Development 2.34%, per the cached answer) "
                   "or are nominee holdings (HKSCC Nominees 15.11%)"),
         gov_dropped=[],
         core=ND("no source read names China Telecom (Macau)'s 5G core or EPC vendor"),
         first_contract=ND('no dated 5G vendor contract found; the 7 Nov 2022 licence is a regulatory award'),
         vendor_operates=ND('no managed-services operation of the network by an equipment vendor found')),
    # ------------------------------------------------------------------ Philippines
    dict(region='Asia-Pacific', country='Philippines', operator_name='DITO',
         name_note='DITO Telecommunity Corporation (DITO CME Holdings 46.70% effective; DITO Holdings 60.00%, China Telecommunications Corporation 40.00%)',
         network_model='own_network', wholesale_network='not_applicable',
         network_model_note=("census row own_network; DITO CME 17-A (FY2025): 'DITO Telecommunity is the only telecommunications company with a 100.00% 4G and 5G network "
                             "in the Philippines' (own network; verified)"),
         parent_group=('independent', "DITO Holdings (Udenna Group, a single-country Philippine conglomerate; DITO CME Holdings 46.70% effective and consolidating) holds "
                       "60.00%; China Telecommunications Corporation holds a 40.00% minority (DITO CME 17-A, 31 Dec 2025). Not a telecom-group controller; compare "
                       "Taiwan|FET (non-telecom conglomerate), Israel|Pelephone"),
         share=ND("no regulator (NTC) operator table found; DITO reports counts only. Not computed from separate company reports"),
         subs=V(16170000, PSE_17A, "DITO CME 17-A (FY2025, p.19): 'As of December 31, 2025, DITO Telecommunity has 16.17 million mobile and 0.40 million FWA subscribers, "
                "respectively' (the 16.17 million is mobile only; verified)", '2025-12-31'),
         launch=V(2021, NOKIA_DITO, "Nokia release (26 May 2021): DITO's 'high-quality 5G network throughout the country, which formally launched in May 2021' (verified). "
                  "Commercial operations began 8 Mar 2021 (Philstar, 12 Mar 2021: the audit showed 'an average speed of 85.9 Mbps for 4G and 507.5 Mbps for 5G'; "
                  "whether 5G was sold from 8 Mar is not stated), so 2021 on either date"),
         ran5=[R('Nokia', 'some', NOKIA_DITO, "Nokia release (26 May 2021): 'Nokia is providing equipment from its comprehensive massive MIMO, multi-band, Single RAN AirScale "
                 "portfolio to build the Radio Access Network (RAN) for the 5G infrastructure across Mindanao, the Philippines' second largest island' (verified); "
                 "regional split coded 'some' (census04 precedent); 'across the island of Mindanao' only")],
         ran5_note='Huawei and ZTE are named as prime vendors without a generation (see ran4)',
         ran4=[R('Nokia', 'not_disclosed', SCAND_DITO, "ScandAsia (28 May 2021): 'Nokia has been DITO's 4G LTE radio partner since 2020' (verified); no scope or share"),
               R('Huawei', 'not_disclosed', LR_DITO, "Light Reading (7 Oct 2020): 'Its prime network vendors are Huawei and ZTE, who also supply PLDT and Globe' (verified; no "
                 "generation, so coded to 4G). DITO CME 17-A (PDF p.31): 'our relationship with Huawei, one of our key suppliers'"),
               R('ZTE', 'not_disclosed', LR_DITO, "same Light Reading sentence (7 Oct 2020; verified); no generation, so coded to 4G")],
         gov=[G('China', 'China Telecommunications Corporation', 'state_owned_company', 40.0, 'DITO Telecommunity Corporation', 'direct', '2025-12-31', PSE_17A,
                "DITO CME 17-A p.19: 'As of December 31, 2025, DITO Telecommunity is 40.00% owned by China Telecommunications Corporation, a People's Republic of China "
                "state-owned corporation and 60.00% owned by DITO Holdings' (verified)",
                chain='', board_seat='not_checked')],
         gov_note=("No Philippine government holder in the pages read: DITO CME's only 5%+ holder is Udenna Corporation (49.79%, private). China Telecom board nominees not checked. "
                   "SASAC as ultimate controller of China Telecommunications Corporation is from China Telecom's AR 2025 (owner_body)"),
         gov_dropped=[],
         core=ND("no source read names DITO's 5G core vendor (it is 5G standalone; 'Best Network 5G SA Core Network Construction Award' names no vendor)"),
         first_contract=ND("earliest dated 5G vendor deal found is Nokia's 26 May 2021 release, but Huawei and ZTE were prime vendors earlier with undisclosed contracts "
                           "(Light Reading, Oct 2020), so the first 5G contract date is not shown"),
         vendor_operates=ND("Nokia's NetAct is a network-management product ('DITO also utilized Nokia's NetAct solution for network management and seamless daily network "
                            "operations'); no vendor-operated network is stated")),
    # ------------------------------------------------------------------ Cambodia
    dict(region='Asia-Pacific', country='Cambodia', operator_name='Metfone',
         name_note='Viettel (Cambodia) Pte. Ltd. (Viettel Global 90%; Metfone brand)',
         network_model='own_network', wholesale_network='not_applicable',
         network_model_note=("census row own_network; Viettel Global AR 2025 p.57: Viettel (Cambodia) Pte. Ltd. 'Possessing and operating Metfone telecommunication network "
                             "in Cambodia' (verified)"),
         parent_group=('Viettel', "Viettel (Cambodia) Pte. Ltd. is a 90% subsidiary of Viettel Global Investment JSC (consolidated, AR 2025 p.57), 99.028% held by Viettel "
                       "Group (p.13); Viettel Group is the group's home operator in Vietnam [coded_batch1]"),
         share=V(45.0, VGI_AR25, "Viettel Global AR 2025 (p.18, market overview of its markets): Cambodia '#1 Mobile Market Share: 45%' (company_reported, the parent's own "
                 "stated share; the page's columns interleave, so the position was read from the PDF text coordinates). No TRC operator table found", 2025),
         share_source='company_reported',
         launch=V(2026, TR_KH, "Telecom Review Asia (2 Jan 2026): 'customers of these three mobile operators will be able to access 5G services from 12:01 a.m. on January 1, 2026' "
                  "(Cellcard, Metfone, Smart; per the Ministry of Post and Telecommunications; verified). Metfone's 5G FWA service followed in Dec 2026 (Developing Telecoms, 7 Dec 2026)"),
         ran5=[R('Huawei', 'not_disclosed', RCR_KH, "RCR Wireless (10 Jun 2020): 'Metfone opted to work with Huawei in August 2019 for its 5G network build-out' (verified); no share, "
                 "scope or contract date, and a 2020 report about the build-out, not a 2026 network statement")],
         ran4=[], ran4_note='no 4G RAN vendor named in any page read',
         gov=[G('Vietnam', VIETTEL_HOLDER, 'government_ministry', 100.0, 'Viettel Group', 'via_parent', '2018-01-11', MST_VIETTEL, VIETTEL_GOV_QUOTE,
                link_url=MST_VIETTEL, parent_pct=90.0,
                chain=("State 100% of Viettel Group; Viettel Group 99.028% of Viettel Global Investment JSC (AR 2025 p.13, shareholder list of 9 Sep 2025: 'Military Industry and "
                       "Telecommunications Group 3,014,205,300 99.028%'); Viettel Global 90% of Viettel (Cambodia) Pte. Ltd. (AR 2025 p.57: 'Cambodia 90 90 Possessing and "
                       "operating Metfone telecommunication network'). Not multiplied"))],
         gov_note=("The holder of the other 10% of Viettel (Cambodia) Pte. Ltd. is not named in any page read; no Cambodian government holder shown (to check). "
                   "Viettel Global's other shareholders (0.97%) are below 5%"),
         gov_dropped=[],
         core=ND("no source read names Metfone's 5G core vendor (RCR 2020 names Huawei for the 5G 'network build-out' only)"),
         first_contract=ND("RCR (2020) says Metfone 'opted to work with Huawei in August 2019' for its 5G build-out: a choice of vendor, not a supply contract date"),
         vendor_operates=ND('no managed-services operation of the network by an equipment vendor found')),
    # ------------------------------------------------------------------ Laos
    dict(region='Asia-Pacific', country='Laos', operator_name='Unitel',
         name_note='Star Telecom Co., Ltd. (Unitel brand; Lao Asia Telecom 51%, Viettel Global 49%)',
         network_model='own_network', wholesale_network='not_applicable',
         network_model_note=("census row own_network; Viettel Global AR 2025 p.57: Star Telecom 'Possesing and operating Unitel telecomunication network in Laos' (verified)"),
         parent_group=('independent', "COORDINATOR 2026-12-10: Viettel Global accounts Star Telecom as an ASSOCIATE (49%), i.e. no joint control, and Lao Asia Telecom (Government of Laos) holds 51%: not a two-controlling-owner JV (Orange Tunisie precedent). " "Viettel Global AR 2025 history (p.13): 'Star Telecom was established - a joint venture between Viettel "
                       "and Lao Asia Telecom'; Lao Asia Telecom 51% (APT 2021 p.27), Viettel Global 49% as an ASSOCIATE (p.57). Mascom differs: MTN accounts Mascom as a joint venture"),
         share=V(36.0, APT_LAOS, "APT Expert Mission 2021 report on Lao PDR, Table 8 'Mobile market share by operator' ('Source: MTC', the Lao Ministry of Technology and "
                "Communications): UNITEL 36% in 2020 and 2019 (LTC 50, ETL 11, Tplus 3 in 2020); text p.30: 'UNITEL is the second largest MNO in Laos with 36% of mobile "
                "subscribers'. DISPUTED: p.27 of the same report says Unitel has '57% market share with 3.5 million subscribers', Table 9's Unitel counts are about 31% of "
                "its total, and Viettel Global AR 2025 p.18 says '#1 Mobile Market Share: 51.7%' (company, 2025). Coded the regulator figure under the brief's rule", 2020),
         share_source='regulator',
         launch=V(2024, VNPLUS_UNITEL, "VietnamPlus (20 Nov 2024): 'Within the framework of the celebration, Unitel launched its 5G services' and 'Laos is the third market where "
                  "Viettel has commercialise 5G in 2024' (verified; the cached answer dates the event 19 Nov 2024 from a vietnam.vn page not read)"),
         ran5=[], ran5_note='no Unitel 5G RAN vendor named in any page read; vendV1 2026-12-11: two further searches (VietnamPlus, Hanoi Times, VNExpress results) found none; Hanoi Times says only that Viettel had not said whether it would avoid Huawei in Laos',
         ran4=[], ran4_note='no Unitel 4G RAN vendor named in any page read',
         gov=[G('Laos', 'Lao Asia Telecom (Lao government, army-operated)', 'state_owned_company', 51.0, 'Star Telecom Co., Ltd.', 'direct', '2021', APT_LAOS,
                "APT 2021 report p.27: 'Star Telecom rebranded as Unitel, established in 2008, is the joined venture company between GOL (51%) and a Vietnamese state owned "
                "enterprise (Viettel Global, 49%)'; 'the Lao government launched Lao Asia Telecom (LAT) owned and operated by the army of Laos' (verified; report year 2021, "
                "the 51% is the 2008 formation split, not restated in VGI AR 2025)",
                owner_body='Government of Laos (Lao Asia Telecom is owned and operated by the army of Laos, APT 2021)', owner_body_url=APT_LAOS),
              G('Vietnam', VIETTEL_HOLDER, 'government_ministry', 100.0, 'Viettel Group', 'via_parent', '2018-01-11', MST_VIETTEL, VIETTEL_GOV_QUOTE,
                link_url=MST_VIETTEL, parent_pct=49.0,
                chain=("State 100% of Viettel Group; Viettel Group 99.028% of Viettel Global Investment JSC (AR 2025 p.13); Viettel Global 49% of Star Telecom as an associate "
                       "(AR 2025 p.57: 'Star Telecom Co., Ltd (\"STL\") Laos 49 49 Possesing and operating Unitel telecomunication network in Laos'). Not multiplied"))],
         gov_note=("Viettel Global AR 2025 states no Lao government holder by name; the Lao row rests on the APT 2021 report (Lao Asia Telecom 51%). Board seats not checked"),
         gov_dropped=[],
         core=ND("no source read names Unitel's 5G core vendor"),
         first_contract=ND('no dated 5G vendor contract found (Oct 2019: Viettel planned 5G tests through Unitel, no vendor)'),
         vendor_operates=ND('no managed-services operation of the network by an equipment vendor found')),
    # ------------------------------------------------------------------ Peru
    dict(region='Latin America & Caribbean', country='Peru', operator_name='Bitel',
         name_note='Viettel Peru S.A.C. (Bitel brand; 100% of capital from Viettel)',
         network_model='own_network', wholesale_network='not_applicable',
         network_model_note=("census row own_network; ZTE release (20 Jan 2025): ZTE products integrated 'into Bitel's network'; Bitel's 5G network with 'the deployment of 1,000 "
                             "antennas nationwide' (own network; verified)"),
         parent_group=('Viettel', "VietnamPlus (12 Nov 2024): Viettel Peru with the Bitel brand 'officially began business in 2014 with 100% of capital sourced from Viettel'; "
                       "Viettel Global AR 2025 p.95 lists Viettel Peru S.A.C. as an affiliate of Viettel Group; Viettel Group is the home operator [coded_batch1]"),
         share=V(24.01, OSIPTEL, "OSIPTEL Nota de Prensa 78-2026 (8 Jun 2026): 'Claro tiene el 33.35 % de participación de mercado, seguido de Bitel con 24.01 %, Entel con "
                "22.54 %, y Movistar con 19.81 %' of the 39.4 million mobile lines that carried traffic in the last three months, end of Q1 2026 (regulator; verified)", 2026),
         share_source='regulator',
         launch=V(2024, ZOOM_BITEL, "Zoom Empresarial (16 Nov 2024, per the URL date): 'En una gala junto al presidente de Viettel Group Vietnam, la empresa tecnológica lanzó su "
                  "red 5G, con la instalación de 1,000 antenas a nivel nacional' (verified); ZTE's release (20 Jan 2025): 'Bitel officially presented its 5G network during a "
                  "special gala' for its tenth anniversary. The wording is 'launch/presented', not 'commercial'; the exact day is not in a page read. fuA 2026-12-11: Revista Economia (15 Nov 2024): 'En una gala junto al presidente de Viettel Group Vietnam, la empresa tecnológica lanzósu red 5G, con la instalación de 1,000 antenas a nivel nacional' (verified); the page gives only its 15 Nov 2024 publication date, so the gala was on or before 15 Nov 2024 (Zoom URL dated 16 Nov); exact day not found"),
         ran5=[R('ZTE', 'not_disclosed', EYE_BITEL, "Eyeshenzhen (11 Mar 2025): 'Bitel and ZTE have jointly invested US$150 million to deploy 1,000 5G antennas across the South "
                 "American country. The deal will see ZTE provide advanced baseband units and AWS/B40 band equipment' (verified); no share stated, and the page also says "
                 "Huawei participates in Peru's 5G rollout without tying it to Bitel")],
         ran4=[R('ZTE', 'not_disclosed', ZTE_BITEL, "ZTE release (20 Jan 2025): 'By integrating ZTE's next-generation Baseband Units (BBUs) and AWS/B40 band products into Bitel's "
                 "network' and deployment of ZTE's FDD Massive MIMO 'on Bitel's live network' (verified); no share stated")],
         gov=[G('Vietnam', VIETTEL_HOLDER, 'government_ministry', 100.0, 'Viettel Group', 'via_parent', '2018-01-11', MST_VIETTEL, VIETTEL_GOV_QUOTE,
                link_url=MST_VIETTEL, parent_pct=100.0,
                chain=("State 100% of Viettel Group; Viettel Group 100% of Viettel Peru S.A.C. (VietnamPlus, 12 Nov 2024: 'officially began business in 2014 with 100% of capital "
                       "sourced from Viettel'; the 100% is the General Director's statement, not a filing). Viettel Peru is not a Viettel Global subsidiary (VGI AR 2025 p.95 lists "
                       "it as an affiliate of Viettel Group). Not multiplied"))],
         gov_note='No Peruvian government holder in the pages read',
         gov_dropped=[],
         core=ND("no source read names Bitel's 5G core vendor (ZTE is described as the RAN/4G-upgrade partner only)"),
         first_contract=ND("no dated 5G vendor contract found; BNamericas (21 Jan 2025) reportedly reports a ZTE contract to modernise the 4G network ahead of 5G, but the "
                           "site refuses our fetches, so it is unverified"),
         vendor_operates=ND('no managed-services operation of the network by an equipment vendor found')),
]
