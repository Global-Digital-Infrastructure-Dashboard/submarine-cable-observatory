"""Coder coding of second-half census batch census27 (Mauritania: Rimatel; Mauritius: Emtel, Mauritius Telecom; Seychelles: C&W; Malawi: TNM; 5 operators),
coded on 2026-12-11 under Prof. Shen's schema (schema.py) and the Stage 3 brief. Values come only from pages read at coding time.
Per-fact log: 5g_expansion/verify_2026-12-11_census27.csv.

Batch notes:
- Rimatel: share ND, launch 2026 (27 Oct 2026, Madar); no owners, vendors or core read anywhere (follow-ups).
- Emtel: share 35% = ICTA figure as republished by CARE Africa (Jun 2026) for Dec 2025, regulator tier (rounded); Emtel's own 47.1% not used. Huawei 5G equipment from the same CARE report. Currimjee 60% / Bharti (ICIL) 15% not state holders.
- Mauritius Telecom: launch 2021 (my.t 5G Experience Zones, Aug 2021), earlier than the 2024 island-wide date in a cached answer. Only the Government's 33.49% is coded (TechCentral on 2022 AR); the SBM Holdings 19% / NPF 6.55% / Rimcom (Orange) 40% split could not be read on a page (AR holding structure is an image; telecom.mu pages empty): SBM and NPF rows pending. Share ND (ICTA gives only totals; 61% is Omdia via Connecting Africa).
- C&W Seychelles: Liberty Latin America sold CWS in 2019, so no LLA chain. Seychelles Pension Fund (~22%) not coded pending the pension-rule decision. Share ND (51% in 2018 is Airtel Africa's document).
- TNM: shareholding from AR 2025 (no state holder); core Huawei packet core from Maravi Post 2023. Share ND (42% is trade press).
"""
from schema import G, ND, R, V, register

CODED_AT = '2026-12-11'
RETROFIT_AT = '2026-12-11'   # parent_group resolution (parentA)
AFR = 'Africa'
ND_OP = ND('no source read states that an equipment vendor operates or manages the mobile network')
RI_MADAR = 'https://eng.madar.mr/maghreb/mauritania/mauritania-rimatel-launches-5g-nouakchott-nouadhibou-rosso-prefix-7-orange-deal-20261027'
RI_ABOUT = 'https://www.rimatel.mr/en/a-propos'

EM_CARE = 'https://www.careratingsafrica.com/upload/CompanyFiles/RR/202606100633_Emtel_Limited_-_Rating_Rationale.pdf'
EM_CA = 'https://www.connectingafrica.com/5g-networks/emtel-launches-5g-in-mauritius'
EM_NEC = 'https://itweb.co.za/office/necxon/content/raYAyqorpG8MJ38N'
MT_DT = 'https://developingtelecoms.com/telecom-technology/wireless-networks/11615-mauritius-rolls-out-5g-network.html'
MT_TC = 'https://techcentral.co.za/mauritius-telecom-eyes-africa-expansion/233006/'

CW_NATION = 'https://nation.sc/articles/5188/cws-brings-seychelles-in-the-age-of-5g'
CW_ITW = 'https://itweb.africa/article/seychelles-operator-cws-launches-5g-network/KWEBbvyZQBK7mRjO'
CW_LLA = 'http://lla.com/blog/liberty-latin-america-announces-sale-cable-wireless-seychelles'
TN_TECH = 'https://techpression.com/malawi-enters-high-speed-era-with-tnms-5g-rollout-in-lilongwe/'
TN_MARAVI = 'https://www.maravipost.com/tnm-brings-5g-to-malawi'
TN_AR = 'https://mse.co.mw/announcements/accounts/1317'

register(domains={
    'news': ['nation.sc', 'itweb.africa', 'techpression.com', 'maravipost.com', 'eng.madar.mr', 'connectingafrica.com', 'itweb.co.za', 'developingtelecoms.com', 'techcentral.co.za'],
    'company': ['rimatel.mr', 'lla.com', 'mse.co.mw'],
    'other': ['careratingsafrica.com'],
})

OPERATORS = [
    dict(region=AFR, country='Mauritania', operator_name='Rimatel',
         name_note='Rimatel SA',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('not_yet_collected', 'parentA 2026-12-11: no page read names Rimatel\'s owners (own About page, Madar article, btw.media silent)'),
         share=ND('no regulator or company-stated share read; 8.4% on africa-internet.com is a directory (brief: never cited), no subscriber count found'),
         launch=V(2026, RI_MADAR, "Madar (27 Oct 2026): Rimatel 'launched its 5G network on Tuesday, October 27, 2026' in Nouakchott, Nouadhibou and Rosso (verified via WebFetch)"),
         ran5=[], ran5_note='no 5G RAN vendor named (Madar article names none; Rimatel did not announce prices or coverage)',
         ran4=[], ran4_note="Rimatel's About page lists 'wireless access (LTE / BLR)' but names no vendor (verified)",
         gov=[], gov_dropped=[],
         gov_note='no shareholder named on any page read (Rimatel About page, Madar article): gap, not a negative finding; follow-up search for owners',
         core=ND('no page read names the vendor of the 5G core'),
         first_contract=ND('no 5G supply contract read; the 27 Oct 2026 Orange agreement covers international services and staff training, not a vendor contract'),
         vendor_operates=ND_OP),
    dict(region=AFR, country='Mauritius', operator_name='Emtel',
         name_note='Emtel Limited (listed on the Stock Exchange of Mauritius since July 2024); a Currimjee company',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', "Currimjee Jeewanjee and Company (CJ & Co, Mauritian family holding, 60%) controls; Bharti Airtel's vehicle ICIL holds a 15% minority and a support agreement (CARE Africa, Jun 2026; 60/15/25 split from a cached answer on the 2024 FS, not read)"),
         share=V(35.0, EM_CARE, "CARE Ratings Africa rating rationale (Jun 2026): 'as per the mobile telephony services data published by Information & Communication Technologies Authority (ICTA), Emtel had 35% market share of mobile subscribers with an estimated total mobile subscription of 2,155,000 as at on December 31, 2025' (verified in saved PDF). Regulator figure republished by CARE, rounded to whole percent; ICTA's own page/PLMN.xlsx show only the national total (2,155,400), no operator split. Emtel's own calculation (traffic and numbering plan) is 47.1%, not used (regulator wins)", 2025),
         share_source='regulator',
         launch=V(2023, EM_CA, "Connecting Africa (3 Aug 2023): Emtel 'has become the second telco to launch 5G services in the island nation of Mauritius' (verified via WebFetch); exact date 31 Jul 2023 appears only in a search answer, not read on a page"),
         ran5=[R('Huawei', 'not_disclosed', EM_CARE, "CARE (Jun 2026): 'strategic partnership with Huawei, its key equipment supplier'; 'favourable credit terms negotiated with Huawei in 2024, which allowed deferral of payments for 5G equipment' (verified in saved PDF); no share wording")],
         ran5_note='NEC XON is described as strategic partner doing cell-site upgrades for the 5G rollout (ITWeb press release, 29 Feb 2024), not a RAN vendor',
         ran4=[], ran4_note='no 4G RAN vendor share page read',
         gov=[], gov_dropped=[],
         gov_note="no state holder read: CJ & Co (Currimjee family) 60% and ICIL (Bharti) 15% per cached answer on the 2024 FS (page 404 / not fetchable); Bharti Airtel's own holders not coded as it is a 15% minority parent (gap, follow-up if Shen wants chain rows)",
         core=ND("no page read names the 5G core vendor; ITWeb/NEC XON press release says 'Juniper Networks equipment, forming the core of the network' (promotional, generation not stated, vendor not a 5G core supplier shown), not coded"),
         first_contract=ND('no dated 5G supply contract read (Huawei 2024 payment terms are not a contract date)'),
         vendor_operates=ND_OP),
    dict(region=AFR, country='Mauritius', operator_name='Mauritius Telecom',
         name_note='Mauritius Telecom Ltd (my.t / Cellplus)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', "Government of Mauritius 33.49% plus SBM Holdings and NPF (59% state-linked, TechCentral on 2022 AR) with 5 of 9 directors (cached answer); Orange's Rimcom holds 40% as a minority; not coded as an Orange subsidiary"),
         share=ND("ICTA publishes only national totals (PLMN.xlsx: 2,155,400 subscriptions Dec 2025, no operator split, verified); the 61% figure on Connecting Africa is Omdia (third-party); no company-stated share read"),
         launch=V(2021, MT_DT, "Developing Telecoms (2 Aug 2021): MyT Mobile 'has launched the 5G services in the country one month after it obtained a 5G license', in four 'MyT 5G Experience Zones' (verified via WebFetch). Zone-based service open to registered users; counts as customers able to use 5G"),
         ran5=[], ran5_note='no page read names a 5G RAN vendor (Developing Telecoms names none)',
         ran4=[], ran4_note='no primary page read; Huawei in Rodrigues 4G (Capacity Media, in a cached answer) not read',
         gov=[G('Mauritius', 'Government of Mauritius', 'government_ministry', 33.49, 'Mauritius Telecom', 'direct', '2022-12-31', MT_TC,
                "TechCentral (citing MT's 2022 annual report): 'The Mauritian government is the biggest shareholder with a 33.49% direct stake' (verified via WebFetch). Shareholder agreement gives the government 5 of 9 board nominees and a special share per a cached answer on the 2024 AR (not read)",
                link_url=MT_TC, board_seat='not_checked')],
         gov_dropped=[],
         gov_note="TechCentral: 'another 25.55% through state-run SBM Holdings and the National Pension Fund' (verified). The 19% / 6.55% split and a 40% Rimcom (Orange) stake come from a cached answer on the 2024 AR and search snippets; the AR page itself was not readable (holding structure is an image), so SBM Holdings and NPF are NOT coded as rows: gap, follow-up. NPF Mauritius is not on PENSION_FUNDS (new question). Latest filing might change figures",
         core=ND('no page read names the vendor of the 5G core'),
         first_contract=ND('no 5G supply contract read'),
         vendor_operates=ND_OP),
    dict(region=AFR, country='Seychelles', operator_name='C&W',
         name_note='Cable & Wireless (Seychelles) Limited (CWS), sold by Liberty Latin America in Nov 2019 to local investors (CWS Investment Ltd / SWC Limited)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', "Liberty Latin America sold CWS on 5 Nov 2019 ('has sold its subsidiary Cable & Wireless Seychelles', LLA release, verified); Nation (7 Nov 2019): 'now 100% owned by a group of well-known Seychellois entrepreneurs'; so no longer an LLA member"),
         share=ND("no regulator or company-stated share read; the only figure (51%, 2018, 94,000 subs) is in Airtel Africa's registration document, a competitor's statement (third-party, brief: ND); no CWS-own count read"),
         launch=V(2020, CW_NATION, "Seychelles Nation (27 Jun 2020): CWS launched its 5G network 'yesterday' (26 Jun 2020); 'CWS customers will be able to experience CWS' 5G network as from July when packages will be released' (verified via WebFetch); coverage Roche Caiman, Victoria and airport. ITWeb dateline 6 Jul 2020. CWS's own history page says Oct 2019 (search answer, page not read): the dated contemporaneous reports win; 2020 either way"),
         ran5=[R('Huawei', 'not_disclosed', CW_ITW, "ITWeb (6 Jul 2020): CWS 'has officially launched 5G network in partnership with Huawei Technologies'; Nation (27 Jun 2020): CWS 'partnered with Huawei' to acquire the network (verified). Neither says whether Huawei supplied RAN, core or both; coded as the 5G network partner, no share wording")],
         ran5_note='Huawei role (RAN/core) not specified by either page; follow-up in CWS pre-listing statement (cwseychelles.com certificate error, not fetchable)',
         ran4=[], ran4_note='no 4G RAN vendor read (TEOCO planning software is not a RAN vendor)',
         gov=[], gov_dropped=[],
         gov_note="Seychelles Pension Fund (SPF) holds about 20-22% of CWS (20% for US$24m with a board seat, SBC/Nation Nov 2019, seen in search answers; 22% per a 2023 change-in-shareholding filing and audited FS, cwseychelles.com pages unreadable here: certificate error). SPF is a body corporate under the Seychelles Pension Fund Act 2005 with board of trustees chosen by the President (search answer, Act text not read). It is not on schema.PENSION_FUNDS, the Act's coverage (all workers vs state employees) was not read, so it is NOT coded: new question for the researcher (pension rule), then add a G row (direct, ~22%). Also Government of Seychelles (via SSIL) holds 40.6% of Seychelles Cable Systems, in which CWS holds 33.4%: an investee, not a parent, not coded",
         core=ND('no page read names the 5G core vendor: Huawei is named only as 5G partner'),
         first_contract=ND("no dated contract read; Nation (27 Jun 2020) says the project was contracted 'before COVID-19' per a search answer, not read verbatim"),
         vendor_operates=ND_OP),
    dict(region=AFR, country='Malawi', operator_name='TNM',
         name_note='Telekom Networks Malawi plc (TNM), listed on the Malawi Stock Exchange',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', 'Press Corporation plc holds 45.21% (TNM AR 2025), a Malawian holding company, not a telecom group; no majority holder'),
         share=ND("no regulator split (MACRA material gives only totals per a cached answer) and no TNM-stated share read; the 42% / 1.6 million figure is trade press (Techpression, Jul 2025: 'around 42 per cent market share'), third-party under the brief; TNM AR 2025 pages read give no subscriber count"),
         launch=V(2025, TN_TECH, "Techpression: TNM launched its 5G network in Lilongwe on 'Friday, July 25, 2025'; 'partnering with Huawei to deploy 5G base stations' (verified via WebFetch). TNM AR 2025 (p.9): 'In 2025, TNM launched 5G services in Lilongwe' (verified in saved PDF). The May 2023 pilot (two sites) is a pilot, not counted"),
         ran5=[R('Huawei', 'not_disclosed', TN_TECH, "Techpression (Jul 2025): 'partnering with Huawei to deploy 5G base stations' (verified); no share wording")],
         ran4=[], ran4_note='no 4G RAN vendor page read (Huawei 2014 financing, Ericsson/Huawei optimisation proposal appear only in cached answers or Scribd)',
         gov=[], gov_dropped=[],
         gov_note="TNM AR 2025 shareholding table (31 Dec 2025, saved PDF p.29): Press Corporation plc 45.21, Old Mutual Life Assurance Malawi 23.56, NICO Life 9.14, Others 22.09 (2024: Press 43.72). No state holder named. Press Corporation's own owners (Press Trust; any government link) not read: gap, not a negative finding (follow-up). Malawi Government 2% of Open Connect Ltd is not in TNM's chain",
         core=V('Huawei', TN_MARAVI, "Maravi Post (19 May 2023): TNM invested up to MWK5.2 billion to 'upgrade and modernize its packet core network platform' 'in partnership with Huawei'; 'the upgraded core also serves as the platform for the 5G launch' (verified via WebFetch). Packet core (NSA EPC) for 5G; 5G SA core not stated"),
         first_contract=ND('no dated 5G supply contract read; the 24 May 2023 pilot announcement is not a contract date'),
         vendor_operates=ND_OP),
    # --- end operators
]
