"""Coder coding of second-half census batch census26 (Algeria: Djezzy; Egypt: Telecom Egypt; Morocco: Inwi; Mauritania: Mattel, Chinguitel; 5 operators),
coded on 2026-12-11 under Prof. Shen's schema (schema.py) and the Stage 3 brief. Values come only from pages read at coding time.
Per-fact log: 5g_expansion/verify_2026-12-11_census26.csv.

Batch notes:
- Djezzy: share computed within one ARPCE table (same table as Ooredoo Algeria, census05). Launch 2026 from TechAfrica News (4 Mar 2026), no exact day read; census row's preset gsa_launch_year (2026) is central. FNI 96.57% of Djezzy (developingtelecoms, 2022; later 100% claim only on Wikipedia, not cited). No 5G RAN/core vendor named; Nokia 'selected for 5G-ready technology' (2022) coded to ran4 (census20 precedent).
- Telecom Egypt (WE): government rows reuse census07's Vodafone Egypt wording and TE interim FS (30 Sep 2025): Government of Egypt 70% direct (Ministry of Finance). Share ND (no NTRA split); core Ericsson from the Feb 2024 NSA trial (EPC/UDM), first_contract = Nokia 15 Jul 2024 (2019 Nokia MoU and the Ericsson 5G-ready cloud core of Feb 2019 are not 5G supply contracts, brief). Launch 2025 from the 4 Jun 2025 national launch with TE among four operators (no TE-specific release read).
- Inwi: share 34.12% (end-Dec 2025) read on Finances News (fnh.ma), which credits ANRT but never names Inwi (it says 'Wana Corporate', Inwi's legal entity), the same article census03 uses for Orange Maroc. Al Mada (69%, private investment fund per World Bank) is not a government holder. Zain's 15.5% of Inwi (Zain AR 2025 timeline, only seen in a search snippet; page not fetchable) was NOT coded, so Zain's state holders (Omantel 21.9%, KIA 15.9%, PIFSS 6.0%, census05 zain_gov) are missing as via_parent rows: follow-up.
- Mattel: owned 100% by Telecel Group since 2022 (Developing Telecoms: Telecel 'completed its acquisition' from Tunisie Telecom and Comatel), so Tunisie Telecom's former 51% is not coded; Telecel's own owners not read (gov empty = gap). Share ND: the only figures (33%, World Bank / trade press) are third-party. Huawei appears only as the 2023 pilot partner (trial, not coded).
- Chinguitel: Sudatel group (Sudatel's own page: 'Government of Sudan: 22.6%' of Sudatel; Sudatel's percentage of Chinguitel not stated on any page read, a cached answer says 68% from a single unnamed article). Government row coded via_parent with parent_pct left blank.
"""
from schema import G, ND, R, V, register

CODED_AT = '2026-12-11'

AFR = 'Africa'
ND_OP = ND('no source read states that an equipment vendor operates or manages the mobile network')
ARPCE_Q4_2025 = 'https://www.arpce.dz/en/file/z7m9w7'
DJ_TAFN = 'https://techafricanews.com/2026/03/04/djezzy-launches-nationwide-5g-network-offering-high-speed-connectivity-across-18-algerian-states/'
DJ_DT22 = 'https://developingtelecoms.com/telecom-technology/wireless-networks/13178-algeria-eyeing-5g-launches-this-year.html'
DJ_FNI = 'https://developingtelecoms.com/telecom-business/operator-news/13704-fni-takes-control-of-veon-s-djezzy-stake.html'

TE_INTERIM = 'https://www.rns-pdf.londonstockexchange.com/rns/3305H_2-2025-11-12.pdf'
TE_NOKIA = 'https://ir.te.eg/en/CorporateNews/PressRelease/203/Telecom-Egypt-enhancing-mobile-data-service-in-strategic-hot-spots-using-Nokia-5G-technology'
TE_ERI24 = 'https://www.ericsson.com/en/press-releases/5/2024/telecom-egypt-and-ericsson-successfully-test-5g-in-egypts-new-administrative-capital'
TE_ERI19 = 'https://www.ericsson.com/en/press-releases/5/2019/telecom-egypt-and-ericsson-go-live-with-5g-cloud-core-network'
TE_LAUNCH = 'https://techafricanews.com/2025/06/06/egypt-unlocks-5g-potential-with-official-nationwide-launch/'

IN_FNH = 'https://fnh.ma/article/actualite-economique/telephone-mobile-maroc-2025-decembre'
IN_TP = 'https://www.telecompaper.com/news/maroc-telecom-inwi-and-orange-launch-5g-commercial-offers-in-morocco--1553492'
IN_FM = 'https://www.thefastmode.com/technology-solutions/49901-moroccos-inwi-huawei-deploy-8t8r-solution-to-boost-mobile-connectivity-across-morocco'

MT_LAUNCH = 'https://www.mattel.mr/fr/actualit%C3%A9/mattel-acc%C3%A9l%C3%A8re-la-transformation-num%C3%A9rique-en-mauritanie-avec-le-lancement-commercial-de'
MT_PILOT = 'https://www.telecompaper.com/news/mauritanian-operator-mattel-announces-5g-pilot--1483743'
MT_TELECEL = 'https://www.developingtelecoms.com/telecom-business/operator-news/13361-telecel-acquires-mattel-mauritania.html'
CH_SUD = 'https://www.sudatel.sd/en/news-and-announcement/chinguitel-leads-digital-transformation-with-the-launch-of-mauritanias-first-5g-services/'
CH_AFR = 'https://africa.com/chinguitel-launches-mauritanias-first-commercial-5g-network/'
CH_HW = 'https://techafricanews.com/2025/11/13/chinguitel-and-huawei-complete-major-network-modernization-across-mauritania/'
SUD_ABOUT = 'https://sudatel.sd/about-us/'

register(domains={
    'company': ['mattel.mr', 'sudatel.sd', 'te.eg', 'ericsson.com', 'londonstockexchange.com'],
    'news': ['africa.com', 'thefastmode.com', 'fnh.ma', 'developingtelecoms.com', 'techafricanews.com', 'telecompaper.com'],
    'government': ['arpce.dz'],
})

OPERATORS = [
    dict(region=AFR, country='Algeria', operator_name='Djezzy',
         name_note='Optimum Telecom Algérie SpA (Djezzy; ex Omnium Telecom Algérie)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', 'controlled by Algeria\'s Fonds National d\'Investissement (a state fund), not a telecom group; VEON sold its stake in 2022'),
         share=V(31.55, ARPCE_Q4_2025,
                 "computed from ARPCE, Observatory of the Mobile Telephony Market in Algeria - Q4 2025, table 1 'Total base of mobile network subscribers by operator': Mobilis 23,610,905; Djezzy 17,809,645; Wataniya Télécom Algérie (Ooredoo) 15,032,964; total 56,453,514 (GSM, 3G and 4G) (Djezzy line verified in data/5g_direct/census05/oal_arpce.txt, same table as Ooredoo Algeria census05); 17,809,645 / 56,453,514 = 31.55", 2025),
         share_source='regulator',
         subs=V(17809645, ARPCE_Q4_2025, 'ARPCE Q4 2025, table 1 (GSM, 3G and 4G subscribers)', '2025-Q4'),
         launch=V(2026, DJ_TAFN, "TechAfrica News (4 Mar 2026): Djezzy 'has officially launched its 5G network, now available across 18 states' (verified via WebFetch); no exact day in the page read (another result dates the announcement to 1 Mar 2026, not read)"),
         ran5=[], ran5_note='no page read names a 5G RAN vendor for the commercial network; 2022 tests with Huawei and Nokia (Algiers, Oran, Annaba) and ZTE (Tlemcen pilot) are tests (Telecompaper, 14 Nov 2022, verified)',
         ran4=[R('Nokia', 'not_disclosed', DJ_DT22, "Developing Telecoms (21 Mar 2022): 'for the deployment of 5G-ready technology, with state operator Mobilis choosing Huawei, Djezzy selecting Nokia' (verified). 5G-ready upgrade = 4G equipment (census20 MTS/T2 precedent); no share wording")],
         gov=[G('Algeria', "Fonds National d'Investissement (FNI), National Investment Fund", 'state_holding_company', 96.57, 'Optimum Telecom Algérie (Djezzy)', 'direct', '2022-08-05', DJ_FNI,
                "Developing Telecoms (Aug 2022): 'The Algerian government has closed its purchase of VEON's 45.57% stake'; 'FNI already holds 51% of Djezzy, so the acquisition takes its total share to 96.57%' (verified). The page does not name holders of the remaining 3.43%; a later 100% figure appears only on Wikipedia (not cited)")],
         gov_dropped=[],
         core=ND('no page read names the vendor of the 5G core or NSA EPC (Qvantel is BSS only)'),
         first_contract=ND('no dated 5G supply contract read; the 2022 Nokia selection is for 5G-ready (4G) technology'),
         vendor_operates=ND_OP),
    dict(region=AFR, country='Egypt', operator_name='Telecom Egypt',
         name_note='Telecom Egypt (T.E. Data / WE brand), listed on EGX; 70% owned by the Egyptian government',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', "state-controlled (Government of Egypt 70%, TE interim FS 30 Sep 2025); TE also holds 44.95% of Vodafone Egypt but does not control it (Vodacom 55%)"),
         share=ND("no NTRA operator-level split found, and no company-stated share read; follow-up search for TE's own subscriber count and NTRA statistics"),
         launch=V(2025, TE_LAUNCH, "TechAfrica News (6 Jun 2025): NTRA 'officially launched 5G mobile services in the country on Wednesday, 4 June 2025'; 'Four mobile network operators - Vodafone Egypt, Orange Egypt, e& Egypt, and Telecom Egypt' offer it (verified). No TE-specific release read; a search answer dates WE's own announcement 5 Jun 2025 (not verified)"),
         ran5=[R('Nokia', 'not_disclosed', TE_NOKIA, "Telecom Egypt release (15 Jul 2024): 'announced a new partnership with Nokia to bring 5G technology to Egypt for the first time'; 'Nokia will provide its comprehensive AirScale portfolio' (verified); no share wording")],
         ran5_note="Ericsson Radio System radios were used in TE's 27 Feb 2024 5G NSA trial (Ericsson release, verified); a trial, not coded as supply",
         ran4=[], ran4_note='no 4G RAN vendor share page read (a Huawei financing and 2021 VoLTE page naming Nokia/Ericsson appear only in search answers)',
         gov=[G('Egypt', 'Government of Egypt (Ministry of Finance)', 'government_ministry', 70.0, 'Telecom Egypt', 'direct', '2025-09-30', TE_INTERIM,
                "TE interim FS 30 Sep 2025, note 26 'The Egyptian Government owns 70% after offering 20% of company's shares in public offering during December 2005 and 10% during the year 2023' and note 32-2 (represented by the Ministry of Finance); same wording and source as coded_batch_census07 (Vodafone Egypt). EGX filings list State-representing directors (search answer, not read)",
                link_url=TE_INTERIM, board_seat='not_checked')],
         gov_dropped=[],
         gov_note='Same Government of Egypt 70% appears via_parent on the Vodafone Egypt row (census07); not summed',
         core=ND("coordinator 2026-12-11: trial evidence only, so not coded (the commercial core is not named; Mattel's pilot vendor treated the same way). Evidence: Ericsson (27 Feb 2024): 5G NSA trial with Ericsson Radio System connected to Ericsson 'Evolved Packet Core' (EPC) and 'Unified Data Management' (UDM) (verified via WebFetch); Ericsson (25 Feb 2019): 'upgrade of Telecom Egypt's Cloud Core Network to be 5G ready', 'complete virtual Evolved Packet Core (vEPC)' (verified). NSA EPC; whether the commercial core is the same is inferred"),
         first_contract=V('2024-07-15', TE_NOKIA, "Telecom Egypt/Nokia release 15 Jul 2024: partnership; 'Deployment will take place later this year' (verified). The 2019 Nokia MoU and the Feb 2019 Ericsson 5G-ready cloud-core upgrade are not 5G supply contracts (brief: MoU; 5G-ready = 4G equipment)"),
         vendor_operates=ND_OP),
    dict(region=AFR, country='Morocco', operator_name='Inwi',
         name_note='Wana Corporate S.A. (inwi); controlled by Al Mada, a Moroccan private investment fund (World Bank), with Zain as minority holder (not coded)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', "Al Mada (Moroccan private investment fund, not a telecom group) is the reported controlling holder (69%, World Bank Morocco Infrastructure Review, cached search answer, page not read); Zain holds a minority"),
         share=V(34.12, IN_FNH, "Finances News (16 Mar 2026), citing ANRT for end Dec 2025: 'Wana Corporate avec une part de marché de 34,12%' (verified via WebFetch; page credits ANRT, does not name Inwi, and gives no counts). Wana Corporate = Inwi's legal entity; same article used for census03 Orange Maroc", 2025),
         share_source='regulator',
         launch=V(2025, IN_TP, "Telecompaper (7 Nov 2025): Orange, Maroc Telecom and Inwi 'have all introduced their first 5G commercial offers on 07 November' (verified via WebFetch)"),
         ran5=[], ran5_note="no 5G RAN vendor named for the public network. FastMode (29 Jul 2026): Inwi and Huawei deployed a 1.8+2.1 GHz 8T8R RRU 'across the country's major transportation corridors'; the RRU supports 'GSM, UMTS, LTE, NB-IoT, and NR' (verified), but the page does not say 5G NR is in service on it, so coded to ran4 only",
         ran4=[R('Huawei', 'not_disclosed', IN_FM, "FastMode (29 Jul 2026): Huawei 1.8 GHz + 2.1 GHz dual-band 8T8R solution deployed by Inwi 'across the country's major transportation corridors, including high-speed railway and highway routes' (verified); no share wording")],
         gov=[], gov_dropped=[],
         gov_note="Al Mada is a private investment fund (World Bank, cached answer), not a government holder. Zain Group 15.5% of Inwi (Zain AR 2025 timeline: 'Invested in 15.5% of Moroccan operator Inwi through a JV investment', seen only in a search snippet; zain.com page returned a redirect) is not coded, so Zain's state holders (Omantel, KIA, PIFSS per census05 zain_gov) are missing: gap, not a negative finding (follow-up: fetch Zain AR 2025 / Inwi's own shareholder statement)",
         core=ND('no page read names the vendor of the 5G core or NSA EPC (Huawei runs only Inwi\'s online charging system per a Huawei case study in a cached answer)'),
         first_contract=ND('no 5G supply contract read; the 27 Mar 2025 Inwi/Maroc Telecom TowerCo agreement is not a vendor contract'),
         vendor_operates=ND_OP),
    dict(region=AFR, country='Mauritania', operator_name='Mattel',
         name_note='Mauritano-Tunisienne des Télécommunications (Mattel); owned by Telecel Group since 2022',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('Telecel Group', "Developing Telecoms: 'Telecel Group has finally completed its acquisition of Mattel Mauritania' from Tunisie Telecom and Comatel (2022); Telecel Group is an operator group across several African countries; Telecel's own ownership not read"),
         share=ND("no regulator or company-stated share read; the 33% figure (World Bank Digital Economy Country Assessment; Developing Telecoms) is third-party (brief: ND); no subscriber count found"),
         launch=V(2026, MT_LAUNCH, "Mattel press release (dateline Nouakchott, 9 Nov 2026): announced 'le lancement commercial de son réseau 5G' at an official ceremony, initially in Nouakchott and Nouadhibou (verified via WebFetch). 9 Nov 2026"),
         ran5=[], ran5_note="no 5G RAN vendor named for the commercial network (Mattel's release names none); Huawei is only 'technical partner' of the Nov 2023 pilot (Telecompaper, 27 Nov 2023, verified), a pilot and not coded",
         ran4=[], ran4_note='no 4G RAN vendor read in a primary page (a 2019 Huawei cooperation agreement appears only in a search answer)',
         gov=[], gov_dropped=[],
         gov_note="Tunisie Telecom (51% before 2022) sold its stake to Telecel Group (Developing Telecoms, 'Telecel Group has finally completed its acquisition ... from Tunisie Telecom and Comatel'), so no longer a holder. Telecel Group's own shareholders not read: gap, not a negative finding (follow-up)",
         core=ND('no page read names the vendor of the 5G core'),
         first_contract=ND('no 5G supply contract read; the 2023 Huawei pilot is not a supply contract'),
         vendor_operates=ND_OP),
    dict(region=AFR, country='Mauritania', operator_name='Chinguitel',
         name_note='Chinguitel S.A., subsidiary of Sudatel Telecom Group (Sudan)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('Sudatel', "Sudatel's release calls Chinguitel 'a subsidiary of Sudatel Telecom Group' (cached search snippet; Sudatel's about page lists Chinguitel as a subsidiary logo); Sudatel stake percentage not read"),
         share=ND("no regulator or company-stated share read; 'about 15%' (World Bank Digital Economy Country Assessment, 2024) is third-party (brief: ND); no subscriber count found"),
         launch=V(2026, CH_SUD, "Sudatel release (1 Jun 2026): Chinguitel 'today announced the official commercial launch of 5G services in Mauritania', initially in Nouakchott and Nouadhibou (verified via WebFetch); Africa.com (19 May 2026): 'Mauritania has officially launched commercial 5G services', 'Chinguitel introduced the service recently' (verified). Exact first day not stated; 2026 either way"),
         ran5=[], ran5_note='no 5G RAN vendor named in any page read (Sudatel release names none)',
         ran4=[R('Huawei', 'not_disclosed', CH_HW, "TechAfrica News (13 Nov 2025): Chinguitel 'has completed the modernization of its entire network in Nouakchott', 'carried out in collaboration with Huawei' (verified via WebFetch); generation not stated, so coded to 4G only (whole-network rule); no share wording")],
         gov=[G('Sudan', 'Government of Sudan', 'government_ministry', 22.6, 'Sudatel Telecom Group', 'via_parent', '2026-12-11', SUD_ABOUT,
                "Sudatel's own About page (undated, read 2026-12-11): Government of Sudan holds 22.6% of Sudatel's shares (verified via WebFetch); the page does not name a ministry or fund",
                link_url=SUD_ABOUT, chain="Government of Sudan 22.6% of Sudatel Telecom Group -> Sudatel's percentage of Chinguitel not stated in any page read (a search answer says 68%, single unnamed source, not cited)")],
         gov_dropped=[],
         gov_note='Sudatel is a listed company (43% of shares traded on ADX, per its page); no state control is stated, so the 22.6% is a minority stake',
         core=ND('no page read names the vendor of the 5G core'),
         first_contract=ND('no 5G supply contract read'),
         vendor_operates=ND_OP),
    # --- end operators
]
