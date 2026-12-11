"""Coder coding of second-half census batch census28 (Angola: Africell, Unitel; Namibia: MTC; Eswatini: Eswatini Mobile; Lesotho: Econet Telecom Lesotho; 5 operators),
coded on 2026-12-11 under Prof. Shen's schema (schema.py) and the Stage 3 brief. Values come only from pages read at coding time.
Per-fact log: 5g_expansion/verify_2026-12-11_census28.csv.

Batch notes:
- Africell Angola: share 25.5% (INACOM 2025, via Telecompaper). Launch ND: Africell's own page records only a 16 Jul 2022 activation at FILDA and an 'upcoming public launch' (census row's Jul 2022 is that activation). Nokia AirScale coded ran5 (company page) and ran4 (5G-ready S-RAN, 2021); the 2021 deal is not a first 5G contract (census20 precedent); Nokia core not shown to carry 5G, so core ND. No state holder found (private, Dalloul family per cached IFC answer).
- Unitel Angola: share 73.3% (INACOM 2025). Launch Dec 2022 (NetCasa 5G home FWA, 9-10 Dec 2022 press); FWA-only note kept. Ericsson 5G RAN frame agreement 8 Apr 2021 = first contract; Ericsson dual-mode EPC+5G Core (Mar 2025) = core. IGAPE 35% is our arithmetic (50% before IPO less 15% sold, Jul 2026); Sonangol 50% ('split evenly', Ecofin); Africa-press decree page (Oct 2022) not fetched.
- MTC Namibia: share 87% company_reported (AR 2025); a CRAN 2021 report exists but could not be fetched and is stale. Government 60.13% direct (formerly via NPTH, dismantled FY2025). GIPF 28.78% coded partial (not on schema list, no own-law evidence, government appoints 6 of 9 trustees): researcher question. Huawei 'sole network supplier' coded ran4 'all'; 5G RAN vendor not named (2024 trial only).
- Eswatini Mobile: launch 2025 (24 Mar, Ecofin; ESCCOM AR 2025 p.52). Share ND (ESCCOM totals only). Eight local shareholders, no percentages: gov empty = gap. parent_group not_yet_collected.
- Econet Telecom Lesotho: launch 22 Feb 2024. Government of Lesotho 30% direct from LCA AR 2014/15 (latest figure found; CIJ 2019 agrees). Share ND.
"""
from schema import G, ND, R, V, register

CODED_AT = '2026-12-11'

AFR = 'Africa'
ND_OP = ND('no source read states that an equipment vendor operates or manages the mobile network')

TC_AO25 = 'https://www.telecompaper.com/news/angolas-mobile-market-adds-2-mln-subscribers-in-2025--1574756'
AF_5G = 'https://www.africell.com/story/5g-in-angola/'
AF_NOKIA = 'https://satelliteprome.com/news/africell-selects-nokia-to-deploy-5g-ready-network-in-angola/'
UN_LAUNCH = 'https://expansao.co.ao/empresas/interior/tecnologia-5g-chega-a-casa-dos-angolanos-pela-operadora-unitel-mas-so-em-luanda-111198.html'
UN_LAUNCH2 = 'https://targeting.ao/negocios/unitel-lanca-internet-5g-para-residencias/'
UN_ERI21 = 'https://www.ericsson.com/en/press-releases/1/2021/ericsson-and-unitel-sign-frame-agreement-for-network-expansion--evolution-to-benefit-angola'
UN_ERI25 = 'https://www.ericsson.com/en/press-releases/1/2025/unitel-and-ericsson-strengthen-angolas-connectivity-with-network-modernization'
UN_HW = 'https://www.connectingafrica.com/connectivity/unitel-angola-signs-three-year-huawei-ran-deal'
UN_ECOFIN = 'https://www.ecofinagency.com/news-digital/0607-57113-angola-sells-a-stake-in-unitel-but-keeps-control-of-its-telecom-giant'
UN_IPO = 'https://360mozambique.com/world/angola/angola-state-raises-e288m-as-unitel-ipo-oversubscribed-120-times/'

MTC_AR = 'https://www.mtc.com.na/uploads/downloads/annual_reports/MTCIntegratedAnnualReport2025.pdf'
MTC_TP = 'https://techpoint.africa/news/mtc-huawei-test-5g-namibia/'
GIPF_PROFILE = 'https://www.gipf.com.na/wp-content/uploads/2024/07/10460_GIPF_2024-Corporate-Profile_Amendments_24.07.pdf'

EM_ECOFIN = 'https://www.ecofinagency.com/telecom/2603-46547-eswatini-mobile-launches-5g-network-in-matsapha-and-manzini'
EM_EFT = 'https://eswatinifinancialtimes.africa/eswatini-mobile-invests-e150m-in-network-upgrades/'
EM_ESCCOM = 'https://esccom.org.sz/wp-content/uploads/2026/08/ANNUAL-REPORT-2025.pdf'

EL_NEWSDAY = 'https://newsdayonline.co.ls/econet-goes-live-with-5g/'
EL_TP = 'https://www.telecompaper.com/news/econet-lesotho-rolls-out-5g-service--1492590'
EL_ECOFIN = 'https://www.ecofinagency.com/telecom/2702-45216-econet-lesotho-rolls-out-5g-technology-following-vodacoms-lead'
EL_LCA = 'https://lca.org.ls/wp-content/uploads/filr/2323/LCA-Annual-Report-2014_15.pdf'
EL_CIJ = 'https://lescij.org/2019/12/13/lesotho-groans-under-hefty-data-price-rises/'

register(domains={
    'company': ['newsdayonline.co.ls', 'esccom.org.sz', 'africell.com', 'ericsson.com', 'mtc.com.na', 'gipf.com.na'],
    'news': ['telecompaper.com', 'satelliteprome.com', 'expansao.co.ao', 'targeting.ao', 'connectingafrica.com',
             'ecofinagency.com', '360mozambique.com', 'techpoint.africa', 'eswatinifinancialtimes.africa', 'lescij.org'],
    'government': ['lca.org.ls'],
})

OPERATORS = [
    dict(region=AFR, country='Angola', operator_name='Africell', sample_status='main',
         name_note='Africell Angola (Africell Holding Limited, privately held)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('Africell', 'Africell Holding Limited group (operators in several countries); privately held, per IFC disclosure (cached answer, not read)'),
         share=V(25.5, TC_AO25, "Telecompaper (22 Jun 2026), INACOM data for 2025: 'Africell has captured a 25.5 percent share' (verified via WebFetch); regulator figure republished by trade press; page gives shares only, no counts", 2025),
         share_source='regulator',
         launch=ND("Africell's own page (activated 16 Jul 2022 at the FILDA trade fair, Luanda) speaks of 'the upcoming public launch of 5G services' and no source read dates that public launch; census row's Jul 2022 is the activation. Follow-up search"),
         ran5=[R('Nokia', 'not_disclosed', AF_5G, "Africell (Jul 2022): 'Africell Angola's 5G-enabled network is built with technology from Nokia's AirScale portfolio' (verified via WebFetch); no share wording")],
         ran4=[R('Nokia', 'not_disclosed', AF_NOKIA, "SatellitePro ME (15 Jul 2021): Nokia AirScale Single RAN at 'up to 700 sites' for 2G, 3G and 4G, 'upgraded to support 5G networks through a software update' (verified via WebFetch); no share wording")],
         gov=[], gov_dropped=[],
         gov_note="No state holder found: Africell Holding is described as privately held (IFC disclosure and cached answer, not read); gap, not a verified negative",
         core=ND("Nokia is to supply a 'cloud-native packet, 3G, and voice core' (SatellitePro, Jul 2021, verified) but no page read says that core carries 5G"),
         first_contract=ND("the Nokia deal (Jul 2021) is a '5G-ready' upgrade of the new network, which is 4G equipment and not a first 5G contract (census20 MTS/T2 precedent)"),
         vendor_operates=ND("Digis Squared end-to-end managed services (Dec 2021, cached answer, page not read) is not a network equipment vendor row; not coded")),
    dict(region=AFR, country='Angola', operator_name='Unitel', sample_status='main', sample_status_note='fixed-wireless only',
         name_note='Unitel S.A. (Angola)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', "controlled by the Angolan state: IGAPE (state asset agency) and Sonangol (state oil company), 50/50 before the July 2026 IPO (Ecofin, 6 Jul 2026); not a telecom group"),
         share=V(73.3, TC_AO25, "Telecompaper (22 Jun 2026), INACOM data for 2025: 'Unitel remains the dominant market leader with a 73.3 percent share' (verified via WebFetch); shares only, no counts on the page", 2025),
         share_source='regulator',
         launch=V(2022, UN_LAUNCH, "Expansao (10 Dec 2022): 'A Unitel procedeu ao lancamento da primeira rede comercial da tecnologia 5G em Angola, denominada NetCasa 5G' (home fixed-wireless internet), initially downtown Luanda (verified via WebFetch); Targeting (9 Dec 2022): 'oficialmente apresentado esta semana' (verified). Exact day not stated; week of 5-9 Dec 2022"),
         ran5=[R('Ericsson', 'not_disclosed', UN_ERI21, "Ericsson release (8 Apr 2021): the frame agreement 'includes Ericsson 5G RAN products and solutions', to be 'introduced and deployed in Unitel as soon as service is licensed in Angola' (verified via WebFetch); no share wording")],
         ran5_note="Huawei's 3-year framework (2 Jun 2022: RAN, transmission, 'increased network capacity and coverage and 5G innovation', Connecting Africa, verified) does not say 5G RAN is supplied, so Huawei is coded to ran4 only",
         ran4=[R('Ericsson', 'not_disclosed', UN_ERI21, "Ericsson (8 Apr 2021): upgrade of Unitel's 'existing 2G/3G/4G Radio Access Network (RAN) and core infrastructure' (verified); no share wording"),
               R('Huawei', 'not_disclosed', UN_HW, "Connecting Africa (2 Jun 2022): 'The partnership consists of a radio access network (RAN), transmission network and other aspects' under a three-year framework agreement (verified via WebFetch); generation not stated, so 4G only (whole-network rule); no share wording")],
         gov=[G('Angola', 'Instituto de Gestao de Activos e Participacoes do Estado (IGAPE)', 'state_holding_company', None, 'Unitel S.A.', 'direct', '2026-07-28', UN_IPO,
                "Ecofin (6 Jul 2026): 'Ownership today is split evenly between IGAPE, the state agency that manages public assets, and the Sonangol group' (verified); 360Mozambique (28 Jul 2026): 'IGAPE sold 15% of Unitel's capital, or 7.5 million shares' in the IPO (verified). 35% = 50% less the 15% sold: our arithmetic, no page states 35%; Ecofin: 'The state will keep 85%'. Coordinator 2026-12-11: pct ND, since a figure computed across two sources is not coded (about 35% by subtraction, note only)",
                link_url=UN_ECOFIN),
             G('Angola', 'Sonangol (Sociedade Nacional de Combustiveis de Angola, E.P.)', 'state_owned_company', 50.0, 'Unitel S.A.', 'direct', '2026-07-06', UN_ECOFIN,
                "Ecofin (6 Jul 2026): ownership 'split evenly between IGAPE ... and the Sonangol group' (verified); 360Mozambique (28 Jul 2026) calls it 'state oil company Sonangol' (verified). Only IGAPE sold in the IPO, so 50% is unchanged; the percentage is 'split evenly' not a stated figure",
                link_url=UN_IPO)],
         gov_dropped=[],
         gov_note='Pre-IPO 50/50 (Ecofin) and post-IPO IGAPE 35 / Sonangol 50 / public 15 are consistent with the Ecofin line that the state keeps 85%. Not summed',
         core=V('Ericsson', UN_ERI25, "Ericsson (6 Mar 2025): Unitel core modernization 'combines Evolved Packet Core (EPC) and 5G Core'; 'Ericsson's dual-mode 5G Core' (verified via WebFetch); the same page describes a trial 5G Standalone data call, and the commercial NSA service launched Dec 2022 is assumed to run on this core: the page does not date the 5G core's service start"),
         first_contract=V('2021-04-08', UN_ERI21, "Ericsson (8 Apr 2021): frame agreement 'includes Ericsson 5G RAN products and solutions' (verified)"),
         vendor_operates=ND_OP),
    dict(region=AFR, country='Namibia', operator_name='MTC', sample_status='main',
         name_note='Mobile Telecommunications Limited (MTC), listed on the Namibian Stock Exchange',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', "controlled by the Government of the Republic of Namibia (60.13%; AR 2025 'Controlling & Ultimate controlling party'), not a telecom group"),
         share=V(87.0, MTC_AR, "MTC Integrated Annual Report 2025 (FY to 30 Sep 2025, p.33): 'an estimated market share of 87% (2024: 82%)' (verified in saved PDF). Company-reported: the CRAN Telecommunication Sector Market Report 2021 (2.504m of 2.915m combined active SIMs, about 86%) could not be fetched (HTML error page) and is four years old", 2025),
         share_source='company_reported',
         subs=V(2300000, MTC_AR, "MTC AR 2025 p.13: 'Our 2.3 million customer base' (rounded; a cached answer says active subscribers; definition not read)", '2025-09-30'),
         launch=V(2025, MTC_AR, "MTC AR 2025 p.33: 'MTC launched commercial 5G services at the Ongwediva Annual Trade Fair in August 2025 and commenced the rollout of its planned 40 5G sites in Ongwediva, Swakopmund, Walvis Bay and Windhoek' (verified in saved PDF). Exact day not stated; GSA year is central"),
         ran5=[], ran5_note="no page read names the 5G RAN vendor for the commercial network. Huawei co-launched the Mar 2024 5G trial demonstration and said it 'will collaborate closely with MTC to deploy cutting-edge technologies' (Techpoint, 20 Mar 2024, verified): a trial, not coded. The AR's 'sole network supplier (Huawei)' has no generation, so it is coded to ran4 (whole-network rule)",
         ran4=[R('Huawei', 'all', MTC_AR, "MTC AR 2025 p.14: 'Our dependency on a sole network supplier (Huawei) may influence our business continuity'; p.46: 'MTC depends on Huawei for critical infrastructure, technology and services. This over-reliance on a sole supplie[r]' (verified in saved PDF). Whole-network wording with no generation, coded to 4G only")],
         gov=[G('Namibia', 'Government of the Republic of Namibia', 'government_ministry', 60.13, 'Mobile Telecommunications Limited (MTC)', 'direct', '2025-09-30', MTC_AR,
                "MTC AR 2025 p.4 ownership chart: 'Namibian Government 60.13%', other retail and institutional 39.87%; p.87 shareholder table 'The Government of the Republic of Namibia 60.13' (2024: held through 'Namibia Post and Telecommunications Holding Limited' 60.13); 'During the 2025 financial year, the shares previously held by Namibia, Post and Telecom Holdings limited were transferred to the Government'; p.81 'Controlling & Ultimate controlling party The Government of the Republic of Namibia' (verified in saved PDF). No ministry named for the holding in 2025 (the 2024 AR named the Ministry of Finance and Public Enterprises, cached answer, not read)",
                link_url=MTC_AR),
             G('Namibia', 'Government Institutions Pension Fund (GIPF)', 'pension_fund', 28.78, 'Mobile Telecommunications Limited (MTC)', 'direct', '2025-09-30', MTC_AR,
                "MTC AR 2025 p.87: 'Government Institutions Pension Fund 28.78' (2024: 28.67) (verified). GIPF's own 2024 Corporate Profile p.4: 'established in 1989 and offers benefits to employees in the service of the Namibian Government', 'subject to the provisions of the Pension Funds Act ... in exactly the manner as all other private sector pension funds'; p.6: board of nine, 'Six trustees are appointed by the Government and the remaining three are nominated by organised labour' (verified in saved PDF). No founding law of its own found. Coordinator 2026-12-11: the government appoints a majority (6 of 9), so gov_appoints_board (NSSF Uganda precedent; BPOPF is partial because its government nominates a minority); added to schema.PENSION_FUNDS")],
         gov_dropped=[],
         gov_note='Pre-2025 the Government held its 60.13% through Namibia Post and Telecom Holdings (NPTH, dismantled in FY2025); now direct. Not summed with GIPF',
         core=ND('no page read names the vendor of the 5G core or NSA EPC (Techpoint says Huawei unveiled a 5.5G core solution weeks before the 2024 trial and does not link it to MTC)'),
         first_contract=ND('no dated 5G supply contract read; Huawei appears only as the Mar 2024 trial partner'),
         vendor_operates=ND_OP),
    dict(region=AFR, country='Eswatini', operator_name='Eswatini Mobile', sample_status='main',
         name_note='Eswatini Mobile Limited (formerly Swazi Mobile Limited; GSA names it Swazi Mobile)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group='not_yet_collected',
         share=ND("ESCCOM Annual Report 2025 gives only total mobile SIMs (1,742,213 active, FY2024/25, p.21) and no operator split (verified in saved PDF); no company-stated share read. Follow-up: ESCCOM operator-level market statistics"),
         launch=V(2025, EM_ECOFIN, "Ecofin Agency (26 Mar 2025): the operator announced the 5G launch on 24 March 2025; 'While 5G coverage is currently available only in Matsapha and Manzini' (verified via WebFetch). ESCCOM AR 2025 p.52 confirms 36 5G base stations covering 70% of the Matsapha-Manzini corridor (verified in saved PDF). Exact date 24 Mar 2025 per Ecofin's paraphrase, not an operator page"),
         ran5=[], ran5_note='no page read names a RAN vendor (Ecofin and Eswatini Financial Times name none; ESCCOM AR 2025 p.52 names none)',
         ran4=[], ran4_note='no page read names a RAN vendor; Alepo is the BSS vendor only',
         gov=[], gov_dropped=[],
         gov_note="Eswatini Financial Times (26 Jan 2023): 'Eswatini Mobile has eight all local shareholders, Stage 1 Communication PTY Ltd, Cherrybite (Pty) Ltd,' and others including a national provident fund, a development company, a software firm, a trust and two pension funds (verified via WebFetch). No percentages are given, so no stake can be tested against the 5% rule: gap, not a negative finding (follow-up: shareholder register)",
         core=ND('no page read names the vendor of the 5G core or NSA EPC (Alepo is BSS only)'),
         first_contract=ND('no 5G supply contract read'),
         vendor_operates=ND_OP),
    dict(region=AFR, country='Lesotho', operator_name='Econet Telecom Lesotho', sample_status='main',
         name_note='Econet Telecom Lesotho (Pty) Ltd (ETL); Econet Wireless 70%, Government of Lesotho 30%',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('Econet Global', "Econet Wireless Holdings/Global holds 70% (LCA AR 2014/15 'Econet Wireless Holdings'; Lesotho CIJ 2019 'Econet Wireless Global'); Econet Global is the Masiyiwa group's holding (CIJ), operating in several countries; no existing parent_groups.py spelling (Zimbabwe's Econet is coded independent, as Econet Global holds under half of EWZ)"),
         share=ND("no operator-level split in any regulator or company page read (LCA AR 2014/15 and later give totals only per a cached answer; the LCA 2020/21 AR could not be fetched); World Bank/TeleGeography figures are third-party. Follow-up: LCA market statistics and Econet Lesotho's own subscriber count"),
         launch=V(2024, EL_NEWSDAY, "Newsday Lesotho (22 Feb 2024, carrying Econet's announcement): 'marked a significant milestone today with the launch of its next generation 5G network'; 'The rollout has begun with sites in the Maseru CBD' (verified via WebFetch). Telecompaper (27 Feb 2024): 'Econet Lesotho has announced the launch of 5G service' (verified). 22 Feb 2024"),
         ran5=[], ran5_note="no page read names a 5G RAN vendor ('our partners' only, Newsday 22 Feb 2024; Telecompaper and Ecofin name none)",
         ran4=[], ran4_note='no page read names a 4G RAN vendor (a 2019 backbone swap to NEC in a LinkedIn profile is transport and not cited)',
         gov=[G('Lesotho', 'Government of Lesotho', 'government_ministry', 30.0, 'Econet Telecom Lesotho (ETL)', 'direct', '2015-03-31', EL_LCA,
                "LCA Annual Report 2014/15 p.21 (saved PDF): 'ETL shareholders are Econet Wireless Holdings at 70% and the Government of Lesotho at 30%' (verified). Lesotho CIJ (13 Dec 2019): 'The government owns 30 percent of Econet Telecom Lesotho while the residual 70 percent' is Econet Wireless Global's (verified via WebFetch). No newer filing found; no ministry named. A cached answer says the shareholders' agreement gives three board positions: not read",
                link_url=EL_LCA)],
         gov_dropped=[],
         gov_note="Lesotho's Vodacom Lesotho (census07) has no state holder; the Government's historical Lesotho Telecommunications Corporation stake is not current. Econet Wireless Global's own shareholders (Masiyiwa) were not read: no state holder found, gap not a verified negative",
         core=ND('no page read names the vendor of the 5G core or NSA EPC (Analysis Mason says NSA, a cached answer, not fetchable)'),
         first_contract=ND('no 5G supply contract read'),
         vendor_operates=ND_OP),
    # --- end operators
]
