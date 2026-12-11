"""Coding of second-half census batch census13 (Hong Kong: 3, China Mobile, HKT, SmarTone; Macau: CTM; 5 operators), coded on 2026-12-10
under Prof. Shen's schema (schema.py) and the Stage 3 brief (stage3_coding_brief.md). Values come only from pages read at coding time
(copies, with extracted text, in data/5g_direct/census13/); anything a page didn't state is not_disclosed. Verification log:
5g_expansion/verify_2026-12-10_census13.csv. Not cited: Wikipedia, LinkedIn, Scribd, PowerTec, factrail, marketscreener, Simply Wall St,
longbridge, futunn, operatorwatch, eSIM sites.

Batch notes:
- Hong Kong share: the regulator (OFCA, Key Statistics for Telecommunications in Hong Kong, Wireless Services, 4 Nov 2026) publishes only
  market totals (33,978,787 public mobile subscriptions at Jul 2026), with no operator column; OFCA's 'Telecommunications' page names the
  four major MNOs without shares. So the four HK shares are ND. Brief: never combine separate reports, so no share is computed.
  Own counts in subs where a report gives one: 3 Hong Kong 8,132,000 customers (HTHKH AR 2025; the 2025 figure includes 6,843k prepaid,
  up from 3,162k in 2024; the report restates 2024 for the sale of 3 Macau, but does not explain the prepaid jump), HKT 4,817,000
  (HKT AR 2025, H2 2025 column; the cached search answer's 4.875 million is the H1 2025 column). SmarTone and CMHK publish no subscriber
  count in the pages read.
- Macau share: the regulator's statistics are not by operator (per the cached answer; the CTT page was not re-read, brief: do not search
  for it). CTM's own stated share 53.3% at 31 Dec 2024 (CITIC Telecom International AR 2024) is coded as company_reported. CITIC
  Telecom's AR 2025 (31 Dec 2025) gives only the count (over 817,000 subscribers) and no mobile share %, so the older share stays with its
  own date; the 2024 count (over 771,000) is in subs to match it. Note: CITIC Telecom reports 'the Group's market share in the
  mobile market of Macau'; CTM is its only Macau mobile business.
- China Telecom Macau is not in this batch. The 'overall' CTM share (53.3%) includes all CTM mobile (postpaid and prepaid).
- Launch years: 3 HK, CMHK, HKT 2020 (all 1 April 2020: 3 HK's own release 'today launched'; CMHK's release 'available to the market
  starting midnight on 1 April 2020'; HKT per OFCA 'the four major mobile network operators launched their 5G services from April 2020'
  and RCR 2021), SmarTone 2020 (May 2020; RCR 28 May 2020, its ESG report 'In May 2020, SmarTone launched 5G'; the cached answer says
  26 May, not read in a primary page), CTM 2022 (14 Nov 2022, CITIC Telecom release). No B2B/FWA-first launch earlier than these found.
- RAN/core: only SmarTone (Ericsson sole 5G vendor, RAN and core, 19 Mar 2020) and CTM's LTE (Huawei sole supplier, 2015) are
  documented. For 3 HK, CMHK and HKT no page read names a 5G RAN or core vendor: 3 HK's Huawei items are MoUs (2024 5.5G energy saving,
  2025 cloud-native infrastructure) and a 2017 'will deploy CloudEdge/CloudRAN' announcement, none a supply statement; CMHK's 2018
  Huawei item is a transport network; HKT reports 'dual-supply designs' and 'multiple vendors' without names. All coded ND. CMHK's LTE
  FDD RAN: Ericsson (Ericsson release, 19 Jul 2012: 'already the sole supplier for China Mobile Hong Kong's LTE FDD network'); the same
  release adds TD-LTE, which ZTE also supplied per other reports (not verified on a primary page), so Ericsson is coded
  not_disclosed rather than all (scope: FDD network, 2012).
- Government. HKT: China United Network Communications Group Co. (Unicom Group) 18.39% of PCCW (PCCW AR 2025 substantial-shareholder table at
  31 Dec 2025, held through China Unicom Group Corporation (BVI) Limited), PCCW 52.22% of HKT Trust/HKT Ltd via CAS Holding No. 1 (HKT AR
  2025, same date); Tang Yongbo (director of Unicom Group) is a non-executive director of HKT (HKT AR 2025 directors' report), so
  board_seat 'yes'. State link: China Unicom (Hong Kong) AR 2025, note 43 'Unicom Group is a state-owned enterprise directly controlled by
  the PRC government' (same source as core9's China Unicom row). Not multiplied down the chain. The sources do not say whether the PCCW
  holding is a 'controlling' stake: PCCW's own 'independent' status under the rule is in parent_group. CMHK: CMCC 68.75% of China Mobile
  Limited (same figure, date and source as coded_batch_core9 China Mobile), and China Mobile Limited holds all of CMHK ('CMHK is a wholly-owned
  subsidiary of China Mobile Limited', Huawei release 4 Oct 2018, the only page found; not re-confirmed on a China Mobile filing).
  CTM: CITIC Group Corporation (state-owned, 'under the Ministry of Finance of the PRC', CITIC Telecom circular Nov 2025) 53.12% of CITIC
  Limited (AR 2025, 31 Dec 2025), CITIC Limited and associates 57.54% of CITIC Telecom International (same circular, 24 Nov 2025), CITIC Telecom
  99% of CTM (AR 2024 and AR 2025). The 1% balance of CTM is not named in a page read; the cached answer says the Macau government's concession
  agreement provides a director appointed to represent the territory's shareholding, from a Printing Bureau extract that refused our
  fetch (403), so no Macau SAR (territory-level) row is coded: if a source shows the Macau SAR government holds the 1% or has a board seat,
  add it with government_level 'territory' and 'FLAG: SAR government'. No SAR government stake in 3 HK, HKT, SmarTone or CMHK is
  shown in any source read. 3 HK (CK Hutchison, 66.09% of HTHKH, Li Ka-shing trusts) and SmarTone (SHKP) have no state holder.
- parent_group: 3 HK 'CK Hutchison' (Shen 2026-12-10 rule (a)); CMHK 'China Mobile'; HKT, SmarTone, CTM 'independent' by precedent
  (Israel Pelephone/Bezeq, Pakistan Ufone/PTCL: a single-country group or conglomerate is not a telecom group).
- Source registrations below: Hong Kong regulator and exchange hosts, company hosts.
"""
from schema import G, ND, R, S, V, register

CODED_AT = '2026-12-10'

register(
    domains={
        'government': ['ofca.gov.hk', 'hkexnews.hk', 'govinfo.gov'],
        'company': ['three.com.hk', 'pccw.com', 'hkt.com', 'smartoneholdings.com', 'citictel.com', 'huawei.com', 'media-outreach.com',
                    'chinaunicom.com.hk', 'ericsson.com', '4g5gworld.com'],
        'news': ['rcrwireless.com'],
    },
)

# ------------------------------------------------------------------ shared
OFCA_WIRELESS = 'https://www.ofca.gov.hk/filemanager/ofca/en/content_108/wireless_en.pdf'
OFCA_TEL = 'https://www.ofca.gov.hk/filemanager/ofca/en/content_113/telecommunications.pdf'
HK_SHARE_ND = ("OFCA's 'Key Statistics for Telecommunications in Hong Kong - Wireless Services' (4 Nov 2026) gives market totals only (33,978,787 "
               "public mobile subscriptions at Jul 2026) with no operator column; OFCA's 'Telecommunications' page names the four major mobile "
               "network operators without shares. No single source gives this operator's share; the operator's count is in subs where reported")
# 3 Hong Kong
THREE_PR = 'https://web.three.com.hk/pressrelease/20200401e.pdf'
HTHKH_AR = 'https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0401/2026040102176.pdf'
# China Mobile Hong Kong
CMHK_PR = ('https://www.media-outreach.com/news/hong-kong/2020/04/03/31962/china-mobile-hong-kong-to-launch-its-state-of-the-art-5g-network-'
           'services-with-leading-technology-starting-midnight-on-the-first-of-april/')
ERIC_CMHK = 'https://www.ericsson.com/en/press-releases/2012/7/china-mobile-hong-kong-selects-ericsson-to-build-td-lte-network'
HUAWEI_CMHK = 'https://www.huawei.com/en/news/2018/10/huawei-cmhk-5g-ready-network'
CM_CIRC = 'https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0423/2026042301557.pdf'
FR_CMCC = 'https://www.govinfo.gov/content/pkg/FR-2026-06-10/html/2026-11571.htm'
# HKT
HKT_AR = 'https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0401/2026040101820.pdf'
PCCW_AR = ('https://www.pccw.com/staticfiles/PCCWCorpsite/About%20PCCW/Investor%20Relations/Announcements%20&%20Notices/2026/Apr/'
           'e01_PCCW_2025%20Annual%20Report.pdf')
UNICOM_AR = 'https://www.chinaunicom.com.hk/en/ir/reports/ar2025/ar2025_20.pdf'
RCR_HKT = 'https://www.rcrwireless.com/20210409/business/hkt-deploys-5g-sa-network-for-industrial-applications'
# SmarTone
SMT_PR = 'https://www.smartoneholdings.com/about/media_centre/press_release/press/2020/03/2020_03_19_428.pdf'
SMT_ESG = 'https://www1.hkexnews.hk/listedco/listconews/sehk/2021/1130/2021113001976.pdf'
SMT_2012 = 'https://4g5gworld.com/press-release/smartone-makes-ericsson-its-sole-4g-lte-vendor-hong-kong'
RCR_SMT = 'https://www.rcrwireless.com/20200528/business/smartone-launches-5g-hong-kong-via-ericsson-dss-technology'
SMT_AR = 'https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0930/2026093001446.pdf'
# CTM
CT_AR24 = 'https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0409/2025040900390.pdf'
CT_AR25 = 'https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0410/2026041000412.pdf'
CT_CTM5G = 'https://www.citictel.com/news_releases/ctm-officially-launches-5g-services/'
HUAWEI_CTM = 'https://www.huawei.com/en/news/2015/10/huawei%20enables'
CITIC_CCT = 'https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1126/2025112600645.pdf'
CITIC_AR25 = 'https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0421/2026042100562.pdf'

PG = lambda g, n: (g, n)

OPERATORS = [
    # ------------------------------------------------------------------ Hong Kong
    dict(region='Asia-Pacific', country='Hong Kong', operator_name='3', name_note='Hutchison Telephone Company Limited (3 Hong Kong), '
         'the mobile arm of Hutchison Telecommunications Hong Kong Holdings Limited (CK Hutchison 66.09%)',
         network_model='own_network', wholesale_network='not_applicable',
         network_model_note="census row own_network; HTHKH release (1 Apr 2020): '3 Hong Kong's 5G base stations are served by a 10Gbps "
                            "optical-fibre backhaul network' (own base stations; verified)",
         parent_group=('CK Hutchison', "Hutchison Telecommunications Hong Kong Holdings Limited: CK Hutchison Holdings (CKHH) 66.09% via Hutchison "
                       "Telecommunications Investment Holdings (HTHKH AR 2025 directors' report). Shen 2026-12-10 rule (a): CK Hutchison is a telecom group"),
         share=ND(HK_SHARE_ND),
         subs=V(8132000, HTHKH_AR, "HTHKH AR 2025, Hong Kong operations key performance indicators: 'Total customers ('000) 8,132' at 31 Dec 2025 "
                "(postpaid 1,289k, prepaid 6,843k; 2024 prepaid 3,162k, restated; verified)", '2025-12-31'),
         launch=V(2020, THREE_PR, "3 Hong Kong press release, 1 Apr 2020: '3 Hong Kong today launched an ultra-fast 5G network service from 5G base "
                  "stations' (verified); '5G mobile broadband plans for business now available'. 1 Apr 2020"),
         ran5=[], ran5_note=("no 3 HK 5G RAN vendor named in any page read: HTHKH AR 2025 mentions MoUs with Huawei International (2024 energy "
                             "saving, 2025 'cloud-native intelligent infrastructure') which are not supply statements"),
         ran4=[], ran4_note=("no 4G RAN vendor named; Huawei's 10 Apr 2017 release says 3 Hong Kong 'will deploy' Huawei's CloudEdge, CloudRAN and "
                             "CloudAIR technologies (a plan, not a supply statement)"),
         gov=[], gov_note=("HTHKH AR 2025 (31 Dec 2025): CKHH holds 66.09% through HTIHL, CKHGT, BL, APL and CKHGI; other 5%+ holders are the Li "
                           "Ka-shing family trusts (8.38%, 8.44%); no government or state entity named"),
         gov_dropped=[],
         core=ND("no page read names 3 HK's 5G core vendor (cached answer cites a Factrail overview, not used)"),
         first_contract=ND('no dated 5G supply contract found; the Huawei MoUs of Feb 2024 and Mar 2025 are not supply contracts'),
         vendor_operates=ND('no managed-services operation of the network by an equipment vendor found')),
    dict(region='Asia-Pacific', country='Hong Kong', operator_name='China Mobile', name_note='China Mobile Hong Kong Company Limited (CMHK)',
         network_model='own_network', wholesale_network='not_applicable',
         network_model_note="census row own_network; CMHK release (3 Apr 2020): 'CMHK has been committed to building the best 5G network' (verified)",
         parent_group=('China Mobile', "CMHK is 'a wholly-owned subsidiary of China Mobile Limited' (Huawei release, 4 Oct 2018); CMCC 68.75% of "
                       "China Mobile Limited (circular, Apr 2026) [precedent Pakistan|Zong -> China Mobile]"),
         share=ND(HK_SHARE_ND + ". CMHK's own site says 'over 5 million' in 2021 (cached answer; not a dated share)"),
         launch=V(2020, CMHK_PR, "CMHK release (3 Apr 2020): CMHK's 5G network 'will be available to the market starting midnight on 1 April 2020' "
                  "(verified)"),
         ran5=[], ran5_note=("no CMHK 5G RAN vendor found: the only CMHK-specific vendor item read is Huawei's 4 Oct 2018 5G-ready transport network "
                             "(not RAN); China Mobile's mainland tenders are not CMHK"),
         ran4=[R('Ericsson', 'not_disclosed', ERIC_CMHK,
                 "Ericsson release (19 Jul 2012): 'Ericsson is already the sole supplier for China Mobile Hong Kong's LTE FDD network'; under the "
                 "agreement 'Ericsson will deliver the TD-LTE radio access network' (verified). 'sole supplier' is scoped to the FDD network "
                 "in 2012 and the TD-LTE network was shared with ZTE per other reports (not verified), so no share category is taken")],
         gov=[G('China', 'China Mobile Communications Group Co., Ltd. (CMCC)', 'state_owned_company', 68.75, 'China Mobile Limited', 'via_parent',
                '2026-04', CM_CIRC,
                "same figure, date and source as coded_batch_core9 (China Mobile): circular: CMCC 'interest in 14,890,502,494 Shares (including 385,652 "
                "RMB Shares directly held by CMCC and 14,890,116,842 Hong Kong Shares held by CMCC through its subsidiary, China Mobile Hong Kong "
                "(BVI) Limited), representing approximately 68.75%' (verified)",
                link_url=FR_CMCC, parent_pct=100.0,
                chain=("CMCC 68.75% of China Mobile Limited; China Mobile Limited 100% of CMHK ('wholly-owned subsidiary', Huawei release 4 Oct 2018; "
                       "not re-confirmed on a China Mobile filing). Federal Register 10 Jun 2026: 'China Mobile Comm is directly owned and controlled "
                       "by SASAC'"))],
         gov_note=("No Hong Kong SAR government stake shown in any source read. Other state holders of China Mobile Limited are below 5% per the "
                   "cached answer (not read)"),
         gov_dropped=[],
         core=ND("no source names CMHK's 5G core or EPC vendor (the cached answer cites a Scribd IR.21 copy, not used)"),
         first_contract=ND('no dated CMHK 5G vendor contract found'),
         vendor_operates=ND('no managed-services operation of the network by an equipment vendor found')),
    dict(region='Asia-Pacific', country='Hong Kong', operator_name='HKT', name_note='HKT Limited / HKT Trust (csl, 1010, Club Sim; PCCW 52.22%)',
         network_model='own_network', wholesale_network='not_applicable',
         network_model_note="census row own_network; HKT AR 2025: 'dual-supply designs and solutions across network infrastructure' (own network)",
         parent_group=('independent', "PCCW Limited holds 52.22% of HKT (HKT AR 2025); PCCW is a single-country group (HKT its only operator in the panel): "
                       "precedent Israel|Pelephone (Bezeq), Pakistan|Ufone (PTCL); Unicom Group's 18.39% of PCCW is a minority, not control"),
         share=ND(HK_SHARE_ND),
         subs=V(4817000, HKT_AR, "HKT AR 2025, key operating drivers: 'Mobile subscribers ('000) 4,884 4,805 4,875 4,817' (columns 2024 H1, 2024 H2, "
                "2025 H1, 2025 H2), so 31 Dec 2025 is 4,817 (post-paid 3,494k, prepaid 1,323k; verified)", '2025-12-31'),
         launch=V(2020, OFCA_TEL, "OFCA 'Telecommunications' (updated Nov 2026): 'The four major mobile network operators launched their 5G services from "
                  "April 2020 utilising New Radio (NR) technology' (verified; HKT is one of the four). RCR (9 Apr 2021): 'HKT, China Mobile Hong "
                  "Kong and Hutchinson launched commercial 5G services in Hong Kong in April 2020' (verified). RCR 19 Mar 2020: HKT 'set the first "
                  "of April as its 5G launch date' (plan)"),
         ran5=[], ran5_note=("no HKT 5G RAN vendor named: HKT AR 2025 describes 'dual-supply designs' and multiple vendors without names; Light Reading "
                             "(20 Nov 2018) on a Huawei 5G all-fibre shared indoor network on a mass-transit line is a single indoor project, not read in full"),
         ran4=[], ran4_note='no HKT 4G RAN vendor named in any page read',
         gov=[G('China', 'China United Network Communications Group Company Limited (Unicom Group)', 'state_owned_company', 18.39, 'PCCW Limited',
                'via_parent', '2025-12-31', PCCW_AR,
                "PCCW AR 2025 (p.83, substantial shareholders at 31 Dec 2025): 'China United Network Communications Group Company Limited (\"Unicom\") "
                "1,424,935,885 ... 18.39%'; 'Unicom indirectly held these interests through China Unicom Group Corporation (BVI) Limited, a company "
                "wholly-owned by Unicom' (verified). Board: HKT AR 2025 directors' report: Tang Yongbo is a director of Unicom Group and a non-executive "
                "director of HKT",
                link_url=UNICOM_AR, parent_pct=52.22, board_seat='yes',
                chain=("Unicom Group 18.39% of PCCW; PCCW 52.22% of HKT Trust and HKT Limited via CAS Holding No. 1 Limited (3,959,683,681 share stapled "
                       "units, 31 Dec 2025; HKT AR 2025 p.81). Not multiplied. State link: China Unicom (Hong Kong) AR 2025 note 43, 'Unicom Group is a "
                       "state-owned enterprise directly controlled by the PRC government'"))],
         gov_note=("No Hong Kong SAR government holder shown. PCCW's other 5%+ holders are the Li family vehicles (24.90% each as recorded, not state). "
                   "Whether Unicom's board seat is on Unicom Group's behalf: the report lists him as Unicom Group's director"),
         gov_dropped=[],
         core=ND("no source read names HKT's 5G core or EPC vendor; the Light Reading Huawei project is an indoor network"),
         first_contract=ND('no dated HKT 5G supply contract found; the Nov 2018 Huawei indoor-network report is a build, not a contract date'),
         vendor_operates=ND('no managed-services operation of the network by an equipment vendor found (HKT sells managed services; not a vendor-operated network)')),
    dict(region='Asia-Pacific', country='Hong Kong', operator_name='SmarTone', name_note='SmarTone Mobile Communications Limited '
         '(SmarTone Telecommunications Holdings; Sun Hung Kai Properties 73.24%)',
         network_model='own_network', wholesale_network='not_applicable',
         network_model_note="census row own_network; Ericsson release (19 Mar 2020): 'Ericsson is the sole supplier of SmarTone's 4G network' (own network)",
         parent_group=('independent', "SHKP 73.24% (SmarTone AR 2025/26, 30 Jun 2026): a property conglomerate, not a telecom group; Cellular 8 Holdings 69.32%"),
         share=ND(HK_SHARE_ND + ". SmarTone's AR 2025/26 gives no subscriber count in the pages read"),
         launch=V(2020, SMT_ESG, "SmarTone ESG report 2020/21: 'In May 2020, SmarTone launched 5G service to spearhead smart city development in Hong "
                  "Kong' (verified); RCR (28 May 2020): 'SmarTone ... announced the launch of commercial 5G services' (verified); cached answers "
                  "give 26 May 2020 (not read on a primary page)"),
         ran5=[R('Ericsson', 'all', SMT_ESG, "SmarTone ESG 2020/21: 'SmarTone selected Ericsson as the sole 5G vendor for the deployment of 5G in "
                 "Hong Kong' (verified); Ericsson release 19 Mar 2020: Ericsson 'will continue as their sole 5G vendor'")],
         ran4=[R('Ericsson', 'all', SMT_PR, "Ericsson release (19 Mar 2020): 'Ericsson is the sole supplier of SmarTone's 4G network' (verified); 2012 "
                 "release: 'sole supplier for 2G, 3G and LTE networks' (4g5gworld.com copy of Ericsson's release, 11 Sep 2012; verified)")],
         gov=[], gov_note=("SmarTone AR 2025/26: Cellular 8 Holdings Limited 69.32% (30 Jun 2026), SHKP ultimate holding company, SHKP 73.24% in "
                           "the substantial-shareholder table; HSBC Trustee (C.I.) Limited 73.33% as trustee control of SHKP; no government or state entity "
                           "named (verified)"),
         gov_dropped=[],
         core=V('Ericsson', SMT_PR, "Ericsson release (19 Mar 2020): 'Ericsson chosen for radio access network (RAN) and Core'; deal includes "
                "'Ericsson's Dual-Mode 5G Core including a full NFV stack' (EPC and 5G core; verified)"),
         first_contract=V('2020-03-19', SMT_PR, "Ericsson release (19 Mar 2020): 'have agreed to a five-year contract for the deployment of 5G in Hong "
                          "Kong' (verified); announcement date, signing date not stated"),
         vendor_operates=ND("Ericsson Orchestrator and OSS are products named in the 2020 deal; no managed-services operation by Ericsson stated")),
    # ------------------------------------------------------------------ Macau
    dict(region='Asia-Pacific', country='Macau', operator_name='CTM', name_note='Companhia de Telecomunicações de Macau, S.A. (CITIC Telecom '
         'International 99%)',
         network_model='own_network', wholesale_network='not_applicable',
         network_model_note="census row own_network; Huawei release (22 Oct 2015): 'Huawei is the sole supplier of CTM's LTE network' (own network)",
         parent_group=('independent', "CITIC Telecom International Holdings 99% (AR 2024: 'The Group holds 99% equity interest in ... CTM'); CITIC Telecom is 57.54% "
                       "held by CITIC Limited/CITIC Group (state conglomerate) and runs no other mobile operator in the panel: precedent Pelephone/Bezeq, Ufone/PTCL"),
         share=V(53.3, CT_AR24, "CITIC Telecom International AR 2024 (p.16): 'As at 31 December 2024, the Group's market share in the mobile market of Macau "
                 "rose to 53.3%' (verified; the group's only Macau mobile business is CTM). Company-reported: the regulator (CTT) statistics are not by "
                 "operator. AR 2025 (31 Dec 2025) gives no share %", 2024),
         share_source='company_reported',
         subs=V(771000, CT_AR24, "AR 2024 (p.36): 'The Group's total number of mobile subscribers as at 31 December 2024 was over 771,000' (verified; "
                "postpaid over 570,000; AR 2025: over 817,000 at 31 Dec 2025, postpaid about 623,000)", '2024-12-31'),
         launch=V(2022, CT_CTM5G, "CITIC Telecom release: CTM 'officially launched its 5G service plans on 14 November 2022 after it secured the 5G licence "
                  "recently' (verified; licence 7 Nov 2022 per the AR 2022 in the cached answer)"),
         ran5=[], ran5_note=("no CTM 5G RAN vendor named in any page read (Huawei's 2026 'MetaAAU' case study page refused our fetch (403)); "
                             "CTM's AR 2022/2024 do not name a RAN supplier (per the cached answer, not re-read)"),
         ran4=[R('Huawei', 'all', HUAWEI_CTM, "Huawei release (22 Oct 2015): 'As the sole supplier of CTM's LTE network, Huawei delivers and deploys the "
                 "SingleRAN solution and related network rollout services for CTM' (verified); 4G+ LTE deployment 'successfully completed'")],
         gov=[G('China', 'CITIC Group Corporation', 'state_owned_company', 53.12, 'CITIC Limited', 'via_parent', '2025-12-31', CITIC_AR25,
                "CITIC Limited AR 2025 note: 'The parent and the ultimate holding company of the Company is CITIC Group Corporation ... As at 31 "
                "December 2025, the equity interests held by CITIC Group in the Company through its overseas wholly-owned subsidiaries was 53.12%' "
                "(p.151, verified). Related-party note: CITIC Group 'is a state-owned company established in Beijing in 1979' (p.285)",
                link_url=CITIC_CCT, owner_body='Ministry of Finance of the PRC', owner_body_url=CITIC_CCT,
                chain=("CITIC Group 53.12% of CITIC Limited; CITIC Limited (with its subsidiaries) approximately 57.54% of CITIC Telecom International "
                       "(circular, 24 Nov 2025); CITIC Telecom 99% of CTM (AR 2024 p.2, AR 2025). Circular: CITIC Group Corporation 'is a Chinese "
                       "state-owned enterprise under the Ministry of Finance of the PRC'. Percentages not multiplied"))],
         gov_note=("The 1% balance of CTM is not named in a page read. The cached answer says the concession agreement provides for a director "
                   "appointed by the Governor to represent the territory's shareholding, from a Macau Printing Bureau extract that refused our fetch (403): "
                   "no Macau SAR government row ('FLAG: SAR government', territory) coded; to check"),
         gov_dropped=[],
         core=ND("no source names CTM's 5G core or EPC vendor: Amdocs (Accesswire, 10 Jan 2023) is described as modifying online charging and "
                 "billing for 5G, not the core (cached answer, not used)"),
         first_contract=ND("no dated 5G vendor contract found; the 7 Nov 2022 5G licence is a regulatory award"),
         vendor_operates=ND('no managed-services operation of the network by an equipment vendor found')),
]
