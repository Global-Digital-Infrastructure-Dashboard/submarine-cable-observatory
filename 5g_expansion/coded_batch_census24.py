"""Coder coding of second-half census batch census24 (Monaco: Monaco Telecom; San Marino: TIM; Iceland: Nova, Sýn; Faroe Islands: Faroese Telecom; 5 operators),
coded on 2026-12-11 under Prof. Shen's schema (schema.py) and the Stage 3 brief. Values come only from pages read at coding time.
Per-fact log: 5g_expansion/verify_2026-12-11_census24.csv.

Batch notes:
- San Marino TIM: launch ND (Dec 2018 switch-on is described as an 'open laboratory' / 'commercial tests'); ownership not read, so parent not_yet_collected and gov empty (49% state stake in TMS only on aggregators).
- Iceland Nova/Sýn: shares from the Fjarskiptastofa Table 9 (end-2025) used for Síminn in census02. Nova gov: LSR 9.5% from Nova's own shareholder page (law_coverage per census02). Sýn gov and launch unresolved (GlobeNewswire 403/attachment-only).
- Faroese Telecom: Government of the Faroe Islands 100% (AR 2025 note 19), government_level territory per the brief; Huawei->Ericsson switch not coded (no primary source read).
- Monaco Telecom: share ND (only third-party 'only MNO' statement); government co-owner's percentage not in any citable source, so gov empty (as Epic, batch2).
"""
from schema import G, ND, R, V, register

CODED_AT = '2026-12-11'

WE = 'Western Europe'
ND_OP = ND('no source read states that an equipment vendor operates or manages the mobile network')
MT_OWN = 'https://monaco-telecom.mc/en/monaco-entreprise/'
MT_SDX = 'https://www.sdxcentral.com/news/monaco-telecom-5g-fully-based-on-huawei-equipment/'
MT_ITU = 'https://www.itu.int/en/ITU-D/Regional-Presence/Europe/Documents/Events/2020/5G_EUR_CIS/5G_Monaco-final.pdf'
MT_ME = 'https://www.mobileeurope.co.uk/monaco-telecom-rolls-out-gigabit-lte/'
NJJC_AR = 'https://www.salt.ch/sites/default/files/2026-03/31.12.2025%20-%20NJJ%20Continental%20Holding%20SA%20-%20Annual%20Report.pdf'

TIM_PR = 'https://www.gruppotim.it/en/press-archive/market/2018/Nota-Stampa-TIM-Nokia-SanMarino-17122018.html'
TIM_SEP = 'https://www.gruppotim.it/en/press-archive/market/2018/NS-TIM-Nokia-SanMarino-40918.html'
ITU_SM = 'https://www.itu.int/en/ITU-D/Regional-Presence/Europe/Documents/Events/2020/5G_EUR_CIS/5G_SanMarino-final.pdf'

IS_STATS = ('https://assets.ctfassets.net/8k0h54kbe6bj/file-81cdc969-e8d5-46fa-bcaf-bb1a4fc1273e/d0c6fd9d8b5fc4f3302a2f5dc758f040/'
            'T%C3%B6lfr%C3%A6%C3%B0isk%C3%BDrsla__Fjarskiptastofu_2023_2025.pdf')
ITU_IS = 'https://www.itu.int/en/ITU-D/Regional-Presence/Europe/Documents/Events/2020/5G_EUR_CIS/5G_Iceland-final.pdf'
NOVA_SH = 'https://www.nova.is/baksvids/hluthafar'
LSR_HISTORY = 'https://www.lsr.is/en/about-lsr/history-of-lsr/'

FO_STAT = 'https://vs.cdn.fo/savn/eknne1y1/fjarskiftishagtoel-2024-2026-05-06.pdf?s=-zdveuTwLIpEnosZCJni7qUeLQk'
FO_AR25 = 'https://www.ft.fo/wp-content/uploads/2026/04/Foroya-Tele-arsfrasogn-2025-booklet.pdf'
ERI_FO24 = 'https://www.ericsson.com/en/press-releases/3/2024/faroese-telecom-launches-5g-reaching-everyone-across-all-18-islands'
ERI_FO21 = 'https://www.ericsson.com/en/news/3/2021/faroese-telecom-selects-ericsson-for-5g'

register(domains={
    'company': ['monaco-telecom.mc', 'salt.ch', 'gruppotim.it', 'nova.is', 'ft.fo', 'ericsson.com'],
    'news': ['sdxcentral.com', 'mobileeurope.co.uk'],
    'government': ['itu.int', 'vs.cdn.fo'],
})

OPERATORS = [
    dict(region=WE, country='Monaco', operator_name='Monaco Telecom',
         name_note='Monaco Telecom SAM; co-owned by the Monegasque Government and NJJ Holding (own page)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('NJJ', "Monaco Telecom's own page: 'co-owned by the Monegasque Government and NJJ Holding'; NJJ Continental Holding's 2025 auditor's report refers to GP Holding SAS 'which indirectly holds a majority interest in Monaco Telecom group' (p.87). NJJ controls operators in several countries (Shen 2026-12-10 rule a)"),
         share=ND("no regulator or company share found; ITU (Oct 2020) calls Monaco Telecom 'the country's only MNO' but that is a third-party statement (brief: third-party share is ND)"),
         launch=V(2019, MT_SDX, "SDxCentral (10 Jul 2019): 'The network has now launched commercially meaning that businesses and consumers will be able to buy and use 5G smartphones'; ITU (Oct 2020) p.7: 'Relying on Huawei's networks, Monaco Telecom switched 5G in July 2019' (verified); own page: 'first operator to launch 5G with nationwide coverage in 2019'. 5G free of charge to customers until 31 Jul 2019"),
         ran5=[R('Huawei', 'all', MT_SDX, "SDxCentral (10 Jul 2019): Monaco Telecom 'is using Huawei equipment for all elements of the 5G network' (verified)")],
         ran4=[R('Huawei', 'not_disclosed', MT_ME, "Mobile Europe (2017): 'Monaco Telecom worked with Huawei to develop a cloud RAN solution that was used alongside its virtualised mobile core network' for its gigabit 4G (verified); no share wording")],
         gov=[], gov_dropped=[],
         gov_note="Own page says Monaco Telecom is 'owned by NJJ Holding and the Government of Monaco' but gives no percentages (verified, read 2026-12-11). The 45% (via Societe Nationale de Financement) appears only on Wikipedia, not cited; TeleGeography says NJJ bought 52% in 2014. No stake coded, as for Epic in coded_batch2: gap, not a negative finding (follow-up search)",
         core=V('Huawei', MT_SDX, "SDxCentral: Huawei equipment 'for all elements of the 5G network' (verified); the source does not name the 5GC or NSA EPC separately, so this is the all-elements reading"),
         first_contract=V('2018-09', MT_SDX, "SDxCentral: 'The two companies signed an agreement in September 2018 to make Monaco the first country fully covered by 5G' (verified); ITU: Sept 2018 test 'as part of an equipment supply deal'. Exact day not read (Monaco government page timed out)"),
         vendor_operates=ND_OP),
    dict(region=WE, country='San Marino', operator_name='TIM',
         name_note='TIM San Marino (ex Telecom Italia San Marino S.p.A.; legal ownership and relation to Telefonia Mobile Sammarinese not read)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group='not_yet_collected',
         share=ND("no regulator or company share found; ITU (Oct 2020) lists three MNOs (SMT, TMS, TIM San Marino) with no shares (third-party, and no count found for subs)"),
         launch=ND("TIM's 17 Dec 2018 release says the 5G switch-on makes San Marino 'the first open laboratory for TIM and Nokia to try out new 5G-enabled services'; ITU (Oct 2020) p.6 calls it 'the first country in the world to activate a 5G for commercial tests'. No page read says paying customers could use 5G (census Dec 2018 = network switch-on); follow-up search"),
         ran5=[R('Nokia', 'not_disclosed', TIM_PR, "TIM release (17 Dec 2018): 'TIM, together with Nokia, has completed full coverage of the Republic of San Marino with the 3GPP Rel15 standard network'; 'Nokia's end-to-end solution provides for the virtualisation of all the mobile network components, including radio access' (verified); no share wording")],
         ran4=[], ran4_note='no 4G RAN vendor read (the 2017 MoU speaks of 4.5G updates without a vendor)',
         gov=[], gov_dropped=[],
         gov_note="A 49% San Marino state stake in Telefonia Mobile Sammarinese appears only on PowerTec (aggregator, not cited) and Wikipedia (not cited); whether TMS is TIM's San Marino mobile operator or a separate one was not read. No stake coded: gap, not a negative finding. TIM S.p.A.'s Italian state holders (core2) not applied, since TIM San Marino's ownership was not read",
         core=ND("TIM release: Nokia virtualises 'all the mobile network components', but no page names the 5G core or EPC vendor"),
         first_contract=ND("ITU p.6: 'In December 2018, TIM signed an agreement with Nokia to foster 5G development in San Marino' (undated day) but the Sept 2018 site was already built 'in collaboration with Nokia'; no supply-contract date read"),
         vendor_operates=ND_OP),
    dict(region=WE, country='Iceland', operator_name='Nova',
         name_note='Nova Klúbburinn hf. (listed on Nasdaq Iceland)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', 'Nova Klúbburinn hf. is the listed group head; holders are Icelandic pension funds and funds (Nova shareholder page), no telecom parent'),
         share=V(31.4, IS_STATS, "Fjarskiptastofa, Statistics on the Icelandic telecommunications market, whole year 2025, Table 9 total mobile subscriptions at end-2025, total 554,350: Síminn 204,248 (36.8%), Nova 174,028 (31.4%), Sýn 139,257 (25.1%) (verified in data/5g_direct/census02/fjarsk_stats.txt, same table as coded_batch_census02 Síminn)", 2025),
         share_source='regulator',
         subs=V(174028, IS_STATS, "Fjarskiptastofa statistics 2025, Table 9 total mobile subscriptions (voice and data-only), Nova at end-2025 (same table as the share)", '2025-12-31'),
         launch=V(2020, ITU_IS, "ITU, 5G country profile Iceland (Oct 2020) p.9: 'On May 5, Nova commercially launched the first 5G network in Iceland and are to date providing 5G service in Reykjavik, Hella, Sandgerdi and Vestmannaeyjar' (verified); Huawei Sweden release: 5G 'aktiverades den 5 maj' 2020 (verified). Earlier 5G tests from Feb 2019 are not a launch. 5 May 2020"),
         ran5=[R('Huawei', 'not_disclosed', ITU_IS, "ITU p.9: 'Huawei installed 5G base stations and routers at Nova's facilities and will be supplying 200 sites of 5G Massive MIMO technology ... Huawei will be responsible for planning, design, rollout, and optimization' (verified); Huawei (26 Feb 2019): 'Huawei has been chosen to be the partner and supplier of equipment needed'; no share wording")],
         ran4=[], ran4_note='no 4G RAN vendor named in any page read',
         gov=[G('Iceland', 'Lífeyrissjóður starfsmanna ríkisins (LSR, Pension Fund for State Employees), A-division', 'pension_fund', 9.5, 'Nova Klúbburinn hf.', 'direct', '2026-12-11', NOVA_SH,
                "Nova's own shareholder page (nova.is/baksvids/hluthafar, undated, read 2026-12-11): 'Lífeyrissj. starfsm. rík. A-deild 341.297.113  9.5%'. Pension rule law_coverage as for LSR in coded_batch_census02 (Act no. 1/1997; fund history page)",
                link_url=LSR_HISTORY, pension_rule='law_coverage')],
         gov_dropped=['Landsbankinn hf. 2.0% of Nova (Nova shareholder page; below 5%; board seat not checked)'],
         gov_note="Other holders on the same page, not coded: Birta lífeyrissjóður 13%, Stapi 8.6%, Lífsverk 6%, Festa 5.8%, Lífeyrissjóður verzlunarmanna 5.1%, Gildi 4.4% (occupational funds not on the approved pension list and not checked against the pension rule: decision for the researcher), Landsbréf - Úrvalsbréf 5% (a fund of Landsbréf, a Landsbankinn subsidiary; a fund, not coded)",
         core=ND('no page read names the vendor of the 5G core or NSA EPC (Huawei supplied the 2019 test equipment; the core is not stated)'),
         first_contract=ND("Huawei release (26 Feb 2019): 'signed an agreement on the first project on 5G testing' covering 200 Massive MIMO sites; ITU p.9 calls it a Memorandum of Understanding signed in February 2019. An MoU is not a supply contract (brief), so ND"),
         vendor_operates=ND_OP),
    dict(region=WE, country='Iceland', operator_name='Sýn',
         name_note='Sýn hf. (brand Vodafone Iceland; listed on Nasdaq Iceland)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', 'Sýn hf. is the listed group head; no telecom parent (shareholders are Icelandic funds and investment companies per cached search answers, not read)'),
         share=V(25.1, IS_STATS, "Fjarskiptastofa, Statistics on the Icelandic telecommunications market, whole year 2025, Table 9 total mobile subscriptions at end-2025, total 554,350: Síminn 204,248 (36.8%), Nova 174,028 (31.4%), Sýn 139,257 (25.1%) (verified in data/5g_direct/census02/fjarsk_stats.txt, same table as coded_batch_census02 Síminn)", 2025),
         share_source='regulator',
         subs=V(139257, IS_STATS, "Fjarskiptastofa statistics 2025, Table 9 total mobile subscriptions (voice and data-only), Sýn at end-2025 (same table as the share)", '2025-12-31'),
         launch=ND("ITU (Oct 2020) p.10: 'In September 2020, Vodafone Iceland activated its first 5G transmitter with the intention of building a 5G network in the capital area over the next 2 years' (a transmitter, not a customer service; verified). A search answer quoting Sýn's 2020 results release says services could not be rolled out as planned because spectrum terms were not final (page returned 403, not read). No page read shows when paying customers could first use 5G; census Sep 2020 is the first transmitter. Follow-up search"),
         ran5=[], ran5_note='no page read names a 5G RAN vendor for Sýn (the Ericsson announcements read concern Síminn)',
         ran4=[], ran4_note='no 4G RAN vendor named in any page read',
         gov=[], gov_dropped=[],
         gov_note="LSR's holding in Sýn (6.7% per a cached search answer citing FT/MarketScreener, Mar 2025) was not read in a primary source: Sýn's investor page returned no list and the GlobeNewswire notices (LSR 2 Aug 2022) are attachment-only or blocked. Not coded: gap, not a negative finding (follow-up search for Sýn's latest top-20 or LSR major-holding notice)",
         core=ND('no page read names the vendor of the 5G core or NSA EPC'),
         first_contract=ND('no page read gives a 5G supply contract for Sýn'),
         vendor_operates=ND_OP),
    dict(region=WE, country='Faroe Islands', operator_name='Faroese Telecom',
         name_note='P/F Telefonverkið (trading as Føroya Tele / Faroese Telecom), 100% owned by the Faroese Government',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', 'owned 100% by the Faroese Government (a territory government, not a telecom group); FT AR 2025 note 19'),
         share=V(76.83, FO_STAT, "Faroe Islands Telecommunications Authority (Fjarskiftisverkið), Fjarskiftishagtøl 2024 (1st edition, updated 6 May 2026), Table 10 mobile-cellular telephone subscriptions at end-2024: total 63,027; Føroya Tele 48,421 (76.83%), Nema 14,606 (23.17%); end-2023: 77.86% (verified in the saved PDF p.17)", 2024),
         share_source='regulator',
         subs=V(48421, FO_STAT, "same Table 10, Føroya Tele mobile-cellular telephone subscriptions at end-2024 (total 63,027)", '2024-12-31'),
         launch=V(2024, ERI_FO24, "Ericsson release (15 Apr 2024): Faroese Telecom 'launched 5G in its modernized network today'; '5G is now rolled out to all subscribers' (verified via WebFetch). 15 Apr 2024; NSA"),
         ran5=[R('Ericsson', 'all', ERI_FO21, "Ericsson (19 Aug 2021): 'exclusive 5G Core and Radio Access Network (RAN) deal' (verified via WebFetch); 2024 release: Ericsson 'trusted as an exclusive technology and strategic partner'")],
         ran4=[R('Ericsson', 'not_disclosed', ERI_FO21, "Ericsson (19 Aug 2021): the deal includes 'the full modernization of Faroese Telecom's current 4G network' (verified); no 4G share wording")],
         gov=[G('Faroe Islands', 'Government of the Faroe Islands (Føroya Landsstýri)', 'government_ministry', 100.0, 'P/F Telefonverkið (Faroese Telecom)', 'direct', '2025-12-31', FO_AR25,
                "Føroya Tele annual report 2025 (April 2026) note 19, related parties: 'Avgerandi ávirkan: Føroya Landsstýri eigur allan partapeningin í felagnum' = the Faroese Government owns all the share capital (verified, saved PDF p.23); FT CSR 2019 p.5: 'The Faroese Government, who is the sole shareholder'",
                level='territory')],
         gov_dropped=[],
         core=V('Ericsson', ERI_FO24, "Ericsson release (15 Apr 2024): NSA network that 'utilizes Ericsson's Cloud Core solutions, supported by Ericsson NFVI' (verified via WebFetch); 2021 deal covers the 5G Core"),
         first_contract=V('2021-08-19', ERI_FO21, "Ericsson release 19 Aug 2021: exclusive 5G Core and RAN deal (verified; announcement date; no earlier 5G supply contract read)"),
         vendor_operates=ND_OP),
    # --- end operators
]
