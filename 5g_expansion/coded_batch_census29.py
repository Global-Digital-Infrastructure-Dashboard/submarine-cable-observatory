"""Coder coding of second-half census batch census29 (South Africa: Rain, Telkom; Bermuda: Paradise Mobile; Tajikistan: Babilon Mobile; 4 operators),
coded on 2026-12-11 under Prof. Shen's schema (schema.py) and the Stage 3 brief. Values come only from pages read at coding time.
Per-fact log: 5g_expansion/verify_2026-12-11_census29.csv.

Batch notes:
- Rain: share ND (ICASA gives no operator split including rain); launch 2019 (select existing customers on a 5G home offering, Huawei 18 Sep 2019); Huawei core (SA, Jul 2020), Huawei + Nokia ran5; no state holder (ITWeb Sep 2024 shareholder list).
- Telkom: 25.67m active subscribers at Mar 2026 (90-day), no share. Government 40.51% and GEPF 11.08% from the Integrated Report 2026 (31 Mar 2026). PIC is not named in the FY2026 table, so it is not coded. Launch 2022 (FWA, 27 Oct 2022); Huawei ran5; core ND.
- Paradise Mobile: Mavenir end-to-end (RAN all, converged packet core); launch Dec 2023 (Light Reading); share ND (RA names only One 52% / Digicel 44%); no owners found.
- Babilon Mobile: launch 2026 (operator news 17 Aug 2026); Baicells 2021 deal for '4G and 5G base stations' coded ran5 + ran4 and first contract (coordinator); core ND (Summa HSS/HLR only); share and owners ND.
"""
from schema import G, ND, R, V, register

CODED_AT = '2026-12-11'

RAIN_HW19 = 'https://www.huawei.com/en/news/2019/9/rain-Huawei-Provisioning-Selected-Users-South-Africa'
RAIN_HW19F = 'https://www.huawei.com/en/news/2019/2/rain-huawei-first-5g-commercial-network-south-africa'
RAIN_HW20 = 'https://www.huawei.com/en/news/2020/7/rain-huawei-africa-first-standalone-5g-network'
RAIN_CA = 'https://www.connectingafrica.com/5g-networks/rain-boasts-5g-network-launch-in-south-africa'
RAIN_NET = 'https://www.rain.co.za/meetrain/network'
RAIN_ITW = 'https://www.itweb.co.za/article/motsepes-arc-pumps-r295m-into-rain-tymebank/KBpdgvpmpdY7LEew'

TK_RES = 'https://group.telkom.co.za/documents/ir/financial-information/annual-results-2026/Annual%20Results%20Booklet%20-%20Long%20Form%20FY2026.pdf'
TK_SH = 'https://telkom-reports.co.za/reports/ar-2026/shareholder-analysis.php'
TK_TC = 'https://techcentral.co.za/telkom-launches-5g-but-not-on-mobiles-yet/216712/'
TK_DT = 'https://developingtelecoms.com/telecom-technology/wireless-networks/14145-telkom-taps-huawei-for-5g-in-south-africa.html'
TK_ME = 'https://www.mobileeurope.co.uk/telkom-south-africa-serves-5g-on-a-bed-of-huawei-blended-with-fixed-wireless-access/'

PM_MAV = 'https://www.mavenir.com/press-releases/paradise-mobile-bringing-new-communication-experiences-to-bermuda-powered-by-mavenirs-end-to-end-cloud-native-4g-and-5g-network/'
PM_LR = 'https://www.lightreading.com/open-ran/paradise-boasts-of-1gbit-s-open-ran-5g-network'
PM_RA = 'https://www.ra.bm/reports/2023-2024-electronic-communications-sector-market-analysis'
PM_BLOG = 'https://www.paradisemobile.bm/blog-posts/paradise-mobile-launches-bermudas-first-5g-network'

BB_NEWS = 'http://www.babilon-m.tj/ru/news.php?id=629'
BB_LIST = 'http://www.babilon-m.tj/news.php'
BB_5G = 'https://babilon-m.tj/5g.php?id=2'
BB_PR = 'https://www.prnewswire.com/news-releases/babilon-mobile-selects-baicells-to-be-the-primary-4g-and-5g-base-station-provider-to-build-a-full-mobile-network-in-tajikistan-301433168.html'
BB_DT = 'https://developingtelecoms.com/telecom-technology/wireless-networks/12424-babilon-m-rolling-out-4g-and-5g-in-tajikistan-with-baicells-infrastructure.html'
BB_SUMMA = 'https://www.summanetworks.com/blog/babilon-mobile-chooses-summa-networks-to-expand-its-core-network-capabilities'
BB_NOKIA = 'https://www.telecompaper.com/news/babilon-mobile-starts-cooperation-with-nokia--1537627'

register(vendors=['Baicells'], domains={
    'company': ['babilon-m.tj', 'summanetworks.com', 'mavenir.com', 'paradisemobile.bm', 'huawei.com', 'rain.co.za', 'group.telkom.co.za', 'telkom-reports.co.za'],
    'government': ['ra.bm'],
    'news': ['prnewswire.com', 'telecompaper.com', 'lightreading.com', 'connectingafrica.com', 'itweb.co.za', 'techcentral.co.za', 'developingtelecoms.com', 'mobileeurope.co.uk'],
})

OPERATORS = [
    dict(region='Africa', country='South Africa', operator_name='Rain', sample_status='main', sample_status_note='fixed-wireless only',
         name_note='Wireless Business Solutions (Pty) Ltd t/a rain; privately held',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network; rain page: a national 4G & 5G mobile network on rain\'s own sites',
         parent_group=('independent', "privately held: largest holder Quarme Private Equity (Paul Harris) 41.36%, ARC 20.25% (ITWeb 16 Sep 2024); not a telecom group"),
         share=ND("ICASA publishes no operator split including rain (its Competition Analysis Report, Mar 2025, excludes rain because it had not supplied subscriber numbers, cached answer; State of the ICT Sector report gives totals only); no company-stated share read; no share from combining reports (Shen 2026-12-08). Follow-up search"),
         launch=V(2019, RAIN_HW19, "Huawei (18 Sep 2019): rain and Huawei 'jointly announced the commissioning of Africa first commercial 5G network'; 'rain has invited a select number of existing clients to experience its 5G home offering' (verified via WebFetch). Customers could use it from Sep 2019 (home FWA offering; B2B/FWA counts); the Huawei/rain launch event was 26 Feb 2019 at MWC (Huawei), with sites in Johannesburg, but paying use is dated by the Sep 2019 page. Standalone 5G launched 19 Jul 2020 (note only)"),
         ran5=[R('Huawei', 'not_disclosed', RAIN_HW19, "Huawei (18 Sep 2019): rain 'adopts Huawei 5G end-to-end network products and terminals' (verified); Huawei (26 Feb 2019): 'from core network, the bearer network, and base station to terminals', 'a number of 5G sites in key areas in Johannesburg' (verified); no share wording"),
               R('Nokia', 'not_disclosed', RAIN_CA, "Connecting Africa (28 Feb 2019): rain's initial 5G site in Cape Town built with Nokia; Rain CEO 'Together with Nokia, we are busy building this country's first 5G network'; planned Nokia optical fronthaul transport and FastMile 5G Gateway (verified via WebFetch); no share wording, whether Nokia radio remains is not stated")],
         ran4=[],
         ran4_note='no page read names a 4G RAN vendor for rain',
         gov=[], gov_dropped=[],
         gov_note="ITWeb (16 Sep 2024): rain shareholders Quarme Private Equity (Paul Harris) 41.36%, ARC 20.25%, Pluvial 11.75%, Montegray Capital 11.53%, Ata Fund 1 6.42%; no government, PIC or pension fund listed (verified). ARC is Patrice Motsepe's private investment company, not a state holder. Latest shareholder list read is Sep 2024; Vodacom-rain agreements (2018, Competition Commission found no merger per cached answer) give Vodacom no equity",
         core=V('Huawei', RAIN_HW20, "Huawei (19 Jul 2020): rain's standalone 5G 'realized by Huawei's Converged Core Solution and Massive MIMO technologies' (verified via WebFetch); rain's page confirms 'a dedicated 5G core' without naming a vendor. Huawei 2019 end-to-end release lists core network"),
         first_contract=ND("no dated 5G supply contract read; the 26 Feb 2019 releases are launch announcements"),
         vendor_operates=ND('no source read states that an equipment vendor operates or manages the mobile network')),
    dict(region='Africa', country='South Africa', operator_name='Telkom', sample_status='main', sample_status_note='fixed-wireless only',
         name_note='Telkom SA SOC Ltd (Telkom Mobile); JSE-listed, state-controlled',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', "controlled by the Government of the Republic of South Africa (40.51%, Telkom Integrated Report 2026 shareholder analysis); a state, not a telecom group"),
         share=ND("ICASA publishes no current operator split (Competition Analysis Report, Mar 2025: prepaid only, Sep 2023, cached answer; State of the ICT Sector gives totals only); Telkom's results booklet gives its subscriber count but no stated market share (verified by searching the saved PDF). Count recorded in subs. Follow-up: Telkom integrated report market-share wording"),
         subs=V(25671212, TK_RES, "Telkom Annual Results Booklet FY2026 (p.14, 31 Mar 2026): 'Active mobile subscribers 25 671 212' (23 175 835 at Mar 2025); footnote: 'a subscriber who participated in a revenue-generating activity within the last 90 days' (verified in saved PDF)", '2026-03-31'),
         launch=V(2022, TK_TC, "TechCentral (27 Oct 2022): Telkom 'has become the fourth network operator in South Africa to launch 5G services', with 123 5G base stations in Gauteng, KwaZulu-Natal, Eastern Cape and Western Cape; initially fixed-wireless access, mobile 5G to follow (verified via WebFetch). Developing Telecoms (28 Oct 2022) agrees (FWA focus). Fixed-wireless only per census row; consumer products slated for 17 Nov 2022 per a cached answer (not read)"),
         ran5=[R('Huawei', 'not_disclosed', TK_DT, "Developing Telecoms (28 Oct 2022): 'Telkom SA has launched a high-speed 5G network using technology from Huawei' (verified); Mobile Europe (31 Oct 2022): Huawei 'is providing Telkom with both equipment and support to manage the 5G rollout' (verified); TechCentral: launched 'in partnership with Huawei'; no share wording, RAN not named specifically")],
         ran4=[],
         ran4_note="a MyBroadband article (cached answer: Huawei is Telkom's only RAN vendor under a national contract) could not be fetched (403); not coded",
         gov=[G('South Africa', 'Government of the Republic of South Africa', 'government_ministry', 40.51, 'Telkom SA SOC Ltd', 'direct', '2026-03-31', TK_SH,
                "Telkom Integrated Report 2026, shareholder analysis (as at 31 Mar 2026), beneficial shareholders above 2%: 'Government of the Republic of South Africa | 207 038 059 | 40.51' of 511,140,239 shares in issue (verified via WebFetch); holding ministry not named on the page. Not summed with GEPF",
                link_url=TK_SH),
              G('South Africa', 'Government Employees Pension Fund (GEPF)', 'pension_fund', 11.08, 'Telkom SA SOC Ltd', 'direct', '2026-03-31', TK_SH,
                "Telkom Integrated Report 2026, shareholder analysis (31 Mar 2026): 'Government Employees Pension Fund | 56 619 564 | 11.08' (verified). GEPF is on schema.PENSION_FUNDS (same as Vodacom/MTN rows)",
                link_url=TK_SH)],
         gov_dropped=[],
         gov_note="The Public Investment Corporation (PIC) is not named in the FY2026 beneficial table (a MarketScreener page shows PIC 10.25%, undated and not a permitted source), so PIC is not coded (brief: a fund the latest filing doesn't name can't be coded). GEPF's assets are managed by PIC; not summed",
         core=ND("no page read names the vendor of Telkom's 5G core or NSA EPC (a Dec 2020 Daily Maverick piece, cached, says only that the Huawei core's replacement cost was discussed)"),
         first_contract=ND("no dated 5G supply contract read; Huawei appears only as the 27 Oct 2022 launch partner"),
         vendor_operates=ND('no source read states that an equipment vendor operates or manages the mobile network')),
    dict(region='Latin America & Caribbean', country='Bermuda', operator_name='Paradise Mobile', sample_status='main',
         name_note='Paradise Mobile Ltd (Bermuda sectoral provider)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network; Mavenir: Paradise Mobile has a complete end-to-end network',
         parent_group='not_yet_collected',
         share=ND("RA Bermuda Electronic Communications Sector Market Analysis 2023-2024 (29 Aug 2025) p.32 gives only: 'In 2024, One Communications and Digicel held 52% and 44% of the market' (verified in saved PDF); Paradise Mobile and FKBNet are in the chart (Figure 33) but no text figure or count is published, and the remaining 4% is not split between them. No company-stated share read (Light Reading, Jan 2024: CEO 'would not say how many customers'). Follow-up: RA chart data / Paradise statement"),
         launch=V(2023, PM_LR, "Light Reading (25 Jan 2024): 'In early December Paradise Mobile launched a commercial 5G network in Bermuda' (verified via WebFetch), i.e. early Dec 2023; the census row's May 2023 date and a May 2024 broader commercial announcement (Royal Gazette, cached) were not read. 5G+ announced 2 Jul 2025 (Paradise blog, verified; note only)"),
         ran5=[R('Mavenir', 'all', PM_MAV, "Mavenir (7 Feb 2023): 'Mavenir is providing Paradise Mobile a complete end-to-end network, including system integration', 'powering Paradise Mobile's 4G and 5G network', Open vRAN and OpenBeam radio portfolio (verified via WebFetch); Light Reading (25 Jan 2024): 'built on open radio access network (RAN) components from Mavenir and Amazon Web Services', Mavenir massive MIMO radios in 64T64R on C-band (verified). 'all' from the 'complete end-to-end network' wording; AWS hosts the software, it is not a RAN vendor")],
         ran4=[R('Mavenir', 'all', PM_MAV, "Mavenir (7 Feb 2023): 'powering Paradise Mobile's 4G and 5G network' with 'a complete end-to-end network' (verified); same wording as ran5")],
         gov=[], gov_dropped=[],
         gov_note="RA Bermuda Annex 1 (31 Dec 2024) lists Paradise Mobile Ltd with an ICOL licence and no parent organization (verified in saved PDF); Paradise's own page does not state its owners. Cached answers say it is privately owned by Bermudian and overseas investors (not read). No state holder found; gap, not a verified negative",
         core=V('Mavenir', PM_MAV, "Mavenir (7 Feb 2023): MAVcore 'Converged Packet Core', IMS, voice and messaging; the page's tag reads 'Packet Core (vEPC, 5G)' (verified via WebFetch); the release names no 5G core function, so this rests on the converged packet core supplied for the '4G and 5G network'. Light Reading: 'a completely virtualized network' running in AWS containers"),
         first_contract=V('2023-02-07', PM_MAV, "Mavenir press release (7 Feb 2023) announcing it 'is providing' Paradise Mobile's 4G and 5G network; the release is the first dated supply announcement found, no signing date read (announcement date used)"),
         vendor_operates=ND('no source read states that an equipment vendor operates or manages the mobile network')),
    dict(region='Central Asia & Eastern Europe', country='Tajikistan', operator_name='Babilon Mobile', sample_status='main',
         name_note='Babilon-Mobile (Babilon-M), Tajikistan; privately held per cached answers (not read)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group='not_yet_collected',
         share=ND("no regulator figure read (Tajikistan's Communications Service report could not be reached); batch1's Tajik shares come from a TAdviser aggregator, which the brief now bars, and a messaging-carrier directory (800,000 users, 14.7%) is third party. No company-stated share read. Follow-up: Communications Service statistics / Babilon annual figures"),
         launch=V(2026, BB_NEWS, "Babilon-Mobile news item of 17 Aug 2026 (id 629, '5G ot Vavilon-Mobail - pochuvstvuyte raznitsu'): the operator is giving subscribers access to its 5G network, which needs a 5G device 'within the Babilon-Mobile 5G coverage zone'; its 5G page says users 'registered on 5G' can call 918 61 6161 and lists tested devices (verified via WebFetch; summary, not quoted). This is the earliest dated 5G item on the operator's news list (the next, 26 Aug 2026, adds Samsung models); no earlier 5G announcement was found, and Developing Telecoms (1 Dec 2021, citing TeleGeography) says it 'has not yet begun offering 5G services'. GSA also gives 2026 (gsa_launch_year centrally). Exact day not stated"),
         ran5=[R('Baicells', 'not_disclosed', BB_PR, "Baicells press release (29 Nov 2021): 'hundreds of 4G and 5G base stations' for Dushanbe, Khujand and others "
                 "(verified). Coordinator 2026-12-11: the vendor's own release names 5G base stations, so this is 5G equipment, not a 5G-ready upgrade "
                 "(Developing Telecoms' 'ability to transition to 5G' framing is news tier). Whether the 2026 5G radios are these is not stated")],
         ran4=[R('Baicells', 'not_disclosed', BB_PR, "Baicells press release (29 Nov 2021), headline 'Babilon-Mobile Selects Baicells to be the Primary 4G and 5G Base Station Provider'; 'hundreds of 4G and 5G base stations' for Dushanbe, Khujand and others, live 'within the next three months' (verified via WebFetch); the body does not use the word primary, so no share wording is coded. Developing Telecoms (1 Dec 2021): Babilon-M 'selected Baicells as its provider for hundreds of new 4G and 5G base stations' (verified)")],
         gov=[], gov_dropped=[],
         gov_note="No owner or state holder found: only cached directory/press answers say it is privately held and Tajik-owned (not read, not coded); gap, not a verified negative. Follow-up: Tajik registry or company disclosure",
         core=ND("Summa Networks (18 Nov 2025) supplies a NextGen HSS/HLR 'supports 2G, 3G, 4G and 5G NSA' in Dushanbe and Khujand (verified), with 5G SA on the operator's roadmap; an HSS/HLR is not a 5G-only core function, so no core vendor is coded (rule: census09 Togocom allows only 5G-only functions such as SMF/PCF)"),
         first_contract=V('2021-11-29', BB_PR, "Baicells release (29 Nov 2021): Babilon-Mobile 'selects' Baicells as provider of 'hundreds of 4G and 5G base stations' (verified; release date used, signing date not stated). Coordinator 2026-12-11: named 5G equipment, so a 5G supply deal"),
         vendor_operates=ND('no source read states that an equipment vendor operates or manages the mobile network (a Baicells OMC console in a cached answer is a management tool, not read)')),
    # --- end operators
]
