"""Researcher coding of second-half census batch census09 (Yas/Axian-group operators: Tigo (Yas) Tanzania, Yas Comores, Free (Yas)
Senegal, Togocom (Yas Togo); Réunion: Telco OI, SRR, Zeop Mobile; SFR Caraïbe in Guadeloupe, Martinique and French Guiana; French
Polynesia: Vini and Vodafone; 11 operators), coded in-session on 2026-12-09 from the cached Stage 3 searches (cen|share, cen|ran,
cen|core, cen|gov keys in data/5g_expansion_searches.jsonl) under Prof. Shen's schema (schema.py) and the Stage 3 brief
(stage3_coding_brief.md). Values come only from the cited page, read at coding time; anything a page didn't state is
not_disclosed. The per-fact log is 5g_expansion/verify_2026-12-09_census09.csv (copies of the fetched PDFs and their text in
data/5g_direct/census09/).
Not cited at all: Wikipedia, personal LinkedIn profiles (the only RAN/core/managed-services evidence for SRR, Zeop, SFR Caraïbe,
Vodafone Polynésie and Tigo's Huawei managed services), Powertec, data-landscapers.io (the only source for Yas Comores' 'Huawei
equipment'), eSIM/travel-SIM sites, mvno-index, sogudo, alion.io, and reunionenclair.re (publisher not identified; it was the
census list's sole source for the three Réunion launch dates).

Batch notes:
- Shared parent Axian Telecom (now 'Yas'): no state holder. Axian Telecom Holding and Management PLC's FY2025 audited statements
  (note 10, subsidiaries; note 11, joint ventures; note 19, non-controlling interests; note 27, 'The directors consider Mr
  Hassanein Shahreza Hiridjee as the shareholder') give each link: Honora Tanzania PLC 78.4%, Saga Africa Holdings Limited SA
  (Free/Yas Senegal) 80% (Yas investor presentation, Mar 2026: 100% after a further 20% bought), Telecom Comores SA 100%, Togocom
  51%, Telco OI 50% (joint venture, through Telecom Réunion Mayotte). Not coded elsewhere before this batch.
- Togocom: the Togolese State 49% is coded from two sources: the IFC project disclosure (Jun 2021) 'the Togolese state owns the
  remaining 49%', and Axian's FY2025 note 19, which lists a 49.0% non-controlling interest in Togocom at 31 Dec 2025 without naming
  the holder (same approach as census06's Gabon Telecom remainder). Holding ministry not named, so government_ministry.
- Vini (ONATi SAS): 100% owned by OPT, a French Polynesian 'public establishment of an industrial and commercial nature (EPIC)'
  whose board has seven representatives of French Polynesia out of nine voting members (Polynesian Competition Authority, Avis
  2024-AO-03). Coded as one state_owned_company row (OPT), owner body = the Government of French Polynesia, government_level =
  national (French Polynesia is the panel's country unit; NEW QUESTION, see report: it is a French overseas collectivity, so
  'local' is arguable).
- Altice France (SRR, SFR Caraïbe): no state holder, as for SFR France (coded_batch_core1.py). Altice France FY2024 statements: SRR
  SCS 100%, Outremer Telecom SAS 100%; ultimate controlling shareholder Next Alt S.à r.l., controlled by Patrick Drahi. Ownership
  as at 31 Dec 2024; changes after Altice France's 2025 restructuring were not checked.
- Shares: Tanzania (TCRA, Sep 2026) and Togo (ARCEP Togo, T1 2026) from the regulator. Senegal: ARTP publishes shares but artp.sn
  fails TLS certificate verification and timed out to curl (as in census03), so Yas's own investor presentation (Mar 2026) is used,
  as census03 used Sonatel's own report. Comoros: ANRTIC publishes no operator split that we found, so Yas's presentation is used.
  French overseas departments: Arcep publishes territory totals only (census03 precedent), share ND. French Polynesia: the
  Competition Authority gives only ranges (Onati 55-60%, PMT 40-45%, end-2022), coded ND as for ranges in coded_batch2.py (Orange
  Jordan) and coded_batch_core4.py (DIGI).
- Launches: SRR 2022 from Arcep's own Réunion 5G observatory (24 SRR sites 'ouverts commercialement', serving consumers with a
  commercial SIM, at 30 Sep 2022; read from the rendered page image); Telco OI 2023 (Free Réunion press release, 22 Aug 2023; Telco
  OI runs the Free brand); Zeop Mobile ND (no readable source; Arcep's Oct 2025 QoS release lists only Orange, Telco OI and SRR as
  operators with 5G); Vodafone Polynésie 2024 (ANFR Polynesia 2024 activity report: 'mise en commercialisation'). Tigo 2023 is
  FLAGGED: Ericsson (15 Feb 2023) says '5G is now launched' in three cities but neither it nor Tigo's own release mentions paid
  offers.
"""
from schema import G, ND, R, V, register

RETROFIT_AT = '2026-12-09'   # Prof. Shen's answers of 2026-12-09 (Togocom core, Zeop, Vini territory)
CODED_AT = '2026-12-09'

# ------------------------------------------------------------------ sources
AXIAN_FS25 = 'https://www.axian-telecom.com/ac-content/uploads/2026/04/AXIAN-Telecom-FY-2025-Audited-Financial-Statements.pdf'
YAS_IP26 = 'https://www.axian-telecom.com/ac-content/uploads/2026/08/Yas-Investor-Presentation-Jun2026-vf.pdf'
# Tanzania
TCRA_SEP26 = ('https://www.tcra.go.tz/tovuti/2026/mamlaka-website/documents/quarterly-statistics/'
              'Communications_Sector_performance_report_September_17112026_c2a82b1dd3.pdf')
TZ_ERIC = 'https://www.ericsson.com/en/press-releases/1/2023/tigo-tanzania-and-ericsson-launch-5g-and-enhance-existing-network'
TZ_TIGO_PR = 'https://www.axian-telecom.com/cirdowee/2023/02/Tigo-5G-Tigo-The-First-To-Achieve-1Gbps-Story-_-Final-08022022.pdf'
TZ_CITIZEN = 'https://www.thecitizen.co.tz/tanzania/news/national/regulatory-dilemma-where-are-telecom-listings-on-dse--4887934'
# Comoros
KM_GAZETTE = ('https://lagazettedescomores.com/soci%C3%A9t%C3%A9/t%C3%A9l%C3%A9communications-yas-comores-a-lanc%C3%A9-officiellement-'
              'la-5g-.html')
KM_IFC = 'https://disclosures.ifc.org/project-detail/ESRS/37209/telco-sa'
# Senegal
GSMA_5G_AFRICA = 'https://www.gsma.com/about-us/regions/africa/wp-content/uploads/2025/10/5G-in-Africa-v4-FINAL.pdf'
SN_ERIC24 = ('https://www.ericsson.com/en/press-releases/1/2024/ericsson-free-and-the-ministry-of-national-education-collaborate-to-'
             'improve-the-digital-education-ecosystem-in-senegal')
SN_ERIC20 = 'https://www.ericsson.com/en/press-releases/5/2020/free-senegal-and-ericsson-collaborate-to-transform-mobile-experiences-in-senegal'
SN_ECOFIN = 'https://www.ecofinagency.com/telecom/2012-45134-senegal-free-joins-the-5g-market-for-22-4mln'
# Togo
TG_ARCEP_T1_26 = 'https://arcep.tg/wp-content/uploads/2026/06/Obs-marches_T1-2026.pdf'
TG_AXIAN_LAUNCH = 'https://www.axian-telecom.com/2020/11/27/axian-launches-in-togo-the-1st-5g-network-in-west-africa/'
TG_NOKIA = 'https://www.nokia.com/newsroom/nokia-and-togocom-deploy-first-5g-network-in-west-africa/'
TG_IFC = 'https://disclosures.ifc.org/project-detail/SII/44666/axian-togo'
TG_GOV_PR = ('https://finances.gouv.tg/wp-content/uploads/2019/11/20191106_Press-Release-Leading-international-investors-in-'
             'Togocoms-capital.pdf')
# Réunion
RE_ARCEP_OBS22 = ('https://www.arcep.fr/fileadmin/cru-1794928860/user_upload/observatoire/5G-deploiements/decembre-2022/'
                  'Observatoire5G_La_Reunion_15122022.pdf')
RE_ARCEP_QOS25 = 'https://www.arcep.fr/actualites/actualites-et-communiques/detail/n/qualite-de-service-mobile-la-reunion-2025-161025.html'
RE_UFB_HUAWEI = ('https://www.universfreebox.com/article/527886/apres-une-ferme-opposition-dorange-sfr-remporte-une-bataille-pour-son-'
                 'reseau-5g/amp')
FREE_RE_CP = 'https://paiement-mobile.free.re/docs/CP/CP.pdf'
RE_ALLO = 'https://alloforfait.fr/mobile/news/120154-forfait-5g-free-debarque-reunion.html'
CAA_OC = 'https://www.ca-assurances.com/wp-content/uploads/CAA_PR_OC_010824.pdf'
ALTICE_FS24 = ('https://static.s-sfr.fr/AlticeFrance/publications/Investors/FinancialDocumentation/2025/'
               'altice_france_sa_fy_2024_consolidated_financial_statements.pdf')
ARCEP_OM25 = ('https://www.arcep.fr/fileadmin/cru-1794928860/reprise/observatoire/march-an2025/'
              'obs-marches-2025-OUTRE-MER_juil2026.pdf')
# French Antilles-Guiana
GP_MQ_TCP = 'https://www.telecompaper.com/news/sfr-caraibe-launches-5g-offers-in-guadeloupe-and-martinique--1528325'
GP_MQ_ANTILLA = 'https://antilla-martinique.com/sfr-caraibe-lance-la-5g-en-martinique-et-en-guadeloupe/'
GF_TCP = 'https://www.telecompaper.com/news/orange-and-sfr-start-offering-5g-in-french-guiana--1471543'
# French Polynesia
PF_APC23 = 'https://autorite-concurrence.pf/wp-content/uploads/2024/08/2023-A-02-Telecom-V4-vc_vf-en-US-1.pdf'
PF_APC24 = ('https://autorite-concurrence.pf/wp-content/uploads/2024/08/24.0012A-Avis-2024-AO-03-Telecommunications-du-29.04.2024-'
            'en-US.pdf')
PF_VINI_KIT = 'https://www.vini.pf/sites/default/files/2025-08/Dossier%20de%20presse%20-%20Lancement%20de%20la%205G%20Vini.pdf'
PF_ANFR24 = 'https://anfr.fr/fileadmin/medias/polynesie/Rapport_d_activites_2024_de_l_Antenne_de_l_ANFR.pdf'
PF_RNZ = 'https://www.rnz.co.nz/international/pacific-news/519561/french-pacific-news-in-brief'

register(
    domains={
        'government': ['tcra.go.tz', 'arcep.tg', 'ifc.org', 'finances.gouv.tg', 'arcep.fr', 'autorite-concurrence.pf', 'anfr.fr'],
        'company': ['axian-telecom.com', 'ericsson.com', 'nokia.com', 'vini.pf', 'free.re', 'ca-assurances.com'],
        'news': ['thecitizen.co.tz', 'lagazettedescomores.com', 'ecofinagency.com', 'telecompaper.com', 'alloforfait.fr',
                 'universfreebox.com', 'antilla-martinique.com', 'rnz.co.nz'],
        'research_industry_group': ['gsma.com'],
    },
)

# ------------------------------------------------------------------ shared notes
AXIAN_NOTE = ("Axian Telecom Holding and Management PLC FY2025 audited statements: note 27 'ULTIMATE PARENT ... The directors consider Mr "
              "Hassanein Shahreza Hiridjee as the shareholder' (PDF p.133; verified); no government or state entity in the chain")
OM_SHARE_ND = ("no published share: Arcep's overseas observatory (year 2025, July 2026) gives territory totals only, with no operator "
               "split (census03 precedent); no operator customer count for the territory found")
ALTICE_GOV_NOTE = ("no state holder found (Altice France, private), as for SFR France in coded_batch_core1.py. Altice France FY2024 "
                   "consolidated statements: Altice France Holding holds 100% of Altice France minus one share held by Altice "
                   "Luxembourg, whose 'ultimate controlling shareholder ... is Next Alt S.à r.l. (\"Next Alt\"), which is itself "
                   "controlled by Mr Patrick Drahi' (PDF p.14; verified). Ownership at 31 Dec 2024; later changes not checked")
SFR_CARAIBE_NOTE = ("Altice France FY2024 statements, consolidation scope (PDF p.63): 'Outremer Telecom SAS France 100% 100% FC FC' "
                    "(verified); Telecompaper calls the operator 'SFR (Outremer Telecom)' and 'Altice France subsidiary SFR Caraibe'")
NO_RAN_CARAIBE = ("no RAN vendor in a citable source: Huawei equipment is reported only for SFR's 2018 5G tests in Guadeloupe and "
                  "Martinique (Telecompaper, Sep 2018; a test, not the commercial network); a Nokia AirScale swap appears only in a "
                  "personal LinkedIn profile (not cited)")


def sfr_caraibe(country, launch):
    return dict(region='Latin America & Caribbean', country=country, operator_name='SFR Caraïbe',
                name_note='Outremer Telecom SAS (brand SFR Caraïbe), 100% owned by Altice France',
                share=ND(OM_SHARE_ND), subs=ND('no SFR Caraïbe count for the territory published by Arcep or the operator'),
                launch=launch, ran5=[], ran5_note=NO_RAN_CARAIBE, ran4=[], ran4_note=NO_RAN_CARAIBE,
                gov=[], gov_note=ALTICE_GOV_NOTE + '. ' + SFR_CARAIBE_NOTE, gov_dropped=[],
                core=ND("no source names the 5G core or NSA EPC vendor; Cisco core hardware is reported only for the 2018 Guadeloupe "
                        "5G test (cached search; not read)"),
                first_contract=ND('no 5G vendor contract or agreement found; the 2018 Huawei-equipped tests are not contracts'),
                vendor_operates=ND('no managed-services arrangement with an equipment vendor found'))


OPERATORS = [
    # ------------------------------------------------------------------ Tanzania: Tigo (Yas)
    dict(region='Africa', country='Tanzania', operator_name='Tigo',
         name_note='Honora Tanzania PLC (formerly MIC Tanzania; brand Tigo, rebranded Yas in Nov 2024), 78.4% owned by Axian Telecom',
         share=V(28.76, TCRA_SEP26,
                 "TCRA, Communications Sector Performance Report, quarter ending September 2026, Table 1.1.2.1 'Subscriptions per "
                 "Operator' (PDF p.15), September 2026: Yas 35,439,270 of 123,204,333 (Airtel 24,248,458; Halotel 20,643,044; TTCL "
                 "1,806,492; Vodacom 41,067,069); Figure 1.1.2.1 'Market Share by subscription per Operator' gives 28.76% for Yas "
                 "(verified). P2P and M2M SIMs included; the total includes 106,109 fixed subscriptions", 2026),
         subs=V(35439270, TCRA_SEP26, "TCRA Sep 2026, Table 1.1.2.1 (P2P 35,334,796 + M2M 104,474; verified)", '2026-09'),
         launch=V(2023, TZ_ERIC,
                  "Ericsson (15 Feb 2023): '5G is now launched in Dar Es Salaam, Dodoma, and Zanzibar' (verified). FLAG: neither "
                  "Ericsson nor Tigo's own release (Axian site, Feb 2023: 'the first to launch 5G technology in Zanzibar', 1 Gbps in "
                  "Dar es Salaam; 'will continue to provide more information about 5G services and products in the near future', "
                  "verified) mentions paid offers" + ". One follow-up search (2026-12-09) found no paid offer or price; flag kept"),
         ran5=[R('Ericsson', 'not_disclosed', TZ_ERIC,
                 "Ericsson (15 Feb 2023): products from the '5G Ericsson Radio System portfolio' are used to expand and upgrade the "
                 "network; Ericsson supplies 'solutions and software capabilities to provide 2G, 3G, 4G and 5G connectivity' (verified); "
                 "no sole-supplier wording")],
         ran4=[R('Ericsson', 'not_disclosed', TZ_ERIC,
                 "same release: 'Ericsson is currently upgrading Tigo Tanzania's existing 4G network with Radio Access Network (RAN) "
                 "products' and MINI-LINK 6000 microwave (verified)")],
         ran4_note=("Huawei and Nokia appear only in Millicom's group-level supplier list (2023 20-F, not Tanzania-specific) and a "
                    "Huawei-to-Ericsson swap of 613 Lake Zone sites only in a personal LinkedIn profile (not cited)"),
         gov=[],
         gov_note=("no state holder of 5% or more found. Axian FY2025 statements, note 10 (PDF p.75): 'Honora Tanzania PLC Tanzania - - "
                   "78.4 78.4 Telecommunications' (verified); the 21.6% non-controlling interest (note 19) is not named. " + AXIAN_NOTE),
         gov_dropped=["Government of Zanzibar 2% (The Citizen: 'Tigo Tanzania, which has a new identity as Yas, is owned by Honora "
                      "Tanzania and the government of Zanzibar owns two percent'; verified; article dated 14 Jan 2025 per the cached "
                      "search; company and board seat not stated)"],
         core=ND('no source names the 5G core or NSA EPC vendor; the Ericsson release lists radio, microwave and software, not core'),
         first_contract=V('2023-02-15', TZ_ERIC,
                          "Ericsson (15 Feb 2023): Tigo Tanzania and Ericsson 'have entered a partnership' to launch 5G and modernise "
                          "the 4G network (verified); no signing date given. Tigo's own 1 Gbps release (Feb 2023) predates it without "
                          "naming a vendor"),
         vendor_operates=ND("Huawei managed services (Dec 2021 - Dec 2024) appear only in a personal LinkedIn profile (not cited)")),
    # ------------------------------------------------------------------ Comoros: Yas Comores
    dict(region='Africa', country='Comoros', operator_name='Yas Comores',
         name_note='Telecom Comores SA (Telco; formerly Telma Comores, brand Yas), 100% owned by Axian Telecom since 31 May 2024',
         share=V(56.0, YAS_IP26,
                 "Yas investor presentation (Jun 2026), p.6 'Leading market positions', 'Note: as of Mar'26': Comoros mobile subs "
                 "0.3m, market position #1, 'MOBILE MARKET SHARE (%)' 56% (verified); subscriber market share is defined (glossary) "
                 "on revenue-generating subscribers, usually over 90 days. Operator's own figure: ANRTIC publishes no operator split "
                 "that we found", 2026),
         subs=V(300000, YAS_IP26, "Yas investor presentation p.6: 'MOBILE SUBS (m) ... 0.3' for Comoros, as of Mar 2026 (rounded in "
                "source; verified)", '2026-03'),
         launch=V(2025, KM_GAZETTE,
                  "La Gazette des Comores (20 May 2025), 'Yas Comores a lancé officiellement la 5G': 'Lors de la cérémonie de lancement "
                  "officiel', Yas 'offre la 5G aux habitants de la capitale', available first in Moroni (verified)"),
         ran5=[], ran5_note=("La Gazette: the launch was made 'Avec l'appui technique des ingénieurs de Huawei' (technical support, "
                             "not stated as equipment; verified); 'Huawei equipment' appears only on data-landscapers.io (not cited)"),
         ran4=[R('Huawei', 'not_disclosed', KM_IFC,
                 "IFC Environmental and Social Review Summary, Telecom Comores SA (disclosed 23 Jan 2018): 'Telma's operating model is "
                 "one of contracting Camusat ... and Huawei for the implementation and maintenance of the telecommunications equipment' "
                 "of its 2G/3G/4G network (verified); no generation named, coded to 4G only")],
         gov=[],
         gov_note=("no state holder found. Axian FY2025 statements, note 10 (PDF p.76): 'Telecom Comores SA (Telco) Comoros - - 100 "
                   "93.28' (verified); note 11: the further 50% of Telecom Comores Holding Ltd was acquired on 31 May 2024. " + AXIAN_NOTE),
         gov_dropped=[],
         core=ND('no source names the 5G core or NSA EPC vendor'),
         first_contract=ND('no dated 5G vendor contract or agreement found'),
         vendor_operates=V(True, KM_IFC,
                           "IFC ESRS (disclosed 23 Jan 2018): Huawei contracted 'for the implementation and maintenance of the "
                           "telecommunications equipment'; 'Telma is currently dependent on outsourcing much of the active maintenance "
                           "work on its network' (verified). DATED 2018 (pre-5G); whether it continues is not stated")),
    # ------------------------------------------------------------------ Senegal: Free (Yas)
    dict(region='Africa', country='Senegal', operator_name='Free',
         name_note='Saga Africa Holdings Limited SA (brand Free, now Yas Senegal), Axian Telecom group',
         share=V(24.0, YAS_IP26,
                 "Yas investor presentation (Jun 2026), p.6, 'Note: as of Mar'26': Senegal mobile subs 5.8m, position #2, 'MOBILE "
                 "MARKET SHARE (%)' 24% (verified; revenue-generating subscribers per the glossary). ARTP publishes operator shares, but "
                 "artp.sn fails TLS certificate verification (WebFetch) and timed out to curl, so the operator's own figure is used, as "
                 "for Sonatel in census03; the cached search gives ARTP's Q4 2024 report at 20.93%", 2026),
         subs=V(5800000, YAS_IP26, "Yas investor presentation p.6: 'MOBILE SUBS (m) ... 5.8' for Senegal, as of Mar 2026 (verified)",
                '2026-03'),
         launch=V(2024, GSMA_5G_AFRICA,
                  "GSMA Intelligence, '5G in Africa 2025' (Oct 2025), PDF p.23: 'In March 2024, Free became the first operator to launch "
                  "commercial 5G fixed and mobile services in Senegal. The rollout began with five 5G sites in Dakar' (verified); "
                  "Ericsson (26 Apr 2024): 'Free was the first operator to launch 5G in Senegal in March 2024' (verified)"),
         ran5=[], ran5_note=("Ericsson (26 Apr 2024): the March 2024 launch was made 'with the support of Ericsson', and schools will use "
                             "'existing radio networks powered by Ericsson and operated by Free Senegal' (verified); neither names a "
                             "generation, so coded to 4G only (rule: whole-network vendor with no generation)"),
         ran4=[R('Ericsson', 'not_disclosed', SN_ERIC20,
                 "Ericsson (10 Jan 2020): 'Free Senegal has launched LTE services powered by Ericsson'; 'Ericsson is providing Free "
                 "Senegal with products and solutions from its 5G-ready Ericsson Radio System portfolio' (verified); no sole-supplier "
                 "wording. Ericsson (26 Apr 2024): 'existing radio networks powered by Ericsson' (verified)")],
         gov=[],
         gov_note=("no state holder found. Axian FY2025 statements, note 10 (PDF p.76): 'Saga Africa Holdings Limited SA Senegal - - 80 80 "
                   "Telecommunications' (verified); Yas investor presentation (Mar 2026): Senegal ownership 100%, after the 'Acquisition "
                   "of a further 20% equity interest in Yas & Mixx Senegal' (2026; verified). " + AXIAN_NOTE),
         gov_dropped=[],
         core=ND("Ericsson (10 Jan 2020) mentions '5G-ready Radio and Cloud Core solutions ... designed to support' Free's ambition "
                 "(verified), without saying 5G core or the EPC used for 5G"),
         first_contract=ND("Ecofin: Free 'initiated an ultra-high-speed experimental phase in June 2022 ... with the technical support of "
                           "the Swedish company Ericsson' (verified): a trial, no contract or agreement date"),
         vendor_operates=ND('no managed-services arrangement with an equipment vendor found')),
    # ------------------------------------------------------------------ Togo: Togocom (Yas Togo)
    dict(region='Africa', country='Togo', operator_name='Togocom',
         name_note=("Société Holding Togolaise des Communications Electroniques SA (Togocom; mobile arm Togo Cellulaire, brand Yas Togo), "
                    "51% owned by Axian Telecom through Agou Holding"),
         share=V(56.9, TG_ARCEP_T1_26,
                 "ARCEP Togo, Observatoire des marchés des communications électroniques T1-2026, p.5 'Evolution de la part de marché "
                 "mobile (Abonnés)': YAS Togo 56.9%, Moov Africa Togo 43.1% at 2026 T1 (58.3% at 2025 T1); 9,947,573 mobile "
                 "subscriptions in total (verified). Operator counts for voice are not given (data counts only)", 2026),
         launch=V(2020, TG_AXIAN_LAUNCH,
                  "Axian (27 Nov 2020): 'TOGOCOM, an Axian Group company, has activated its commercial 5G network and now offers clients "
                  "a very-high-speed mobile connection'; 'now fully operational in Lome' (verified)"),
         ran5=[R('Nokia', 'not_disclosed', TG_NOKIA,
                 "Nokia (30 Nov 2020): selected by Togocom 'in a three-year deal to deploy 5G across the country', with AirScale base "
                 "stations, massive MIMO antennas and micro RRHs (verified); 'across the country' is not sole-supplier wording")],
         ran4=[R('Nokia', 'not_disclosed', TG_NOKIA,
                 "same release: 'Nokia is a long-term partner of Togocom and has previously supplied equipment for their 3G and 4G "
                 "networks'; the deal 'also sees legacy 2G, 3G and 4G networks enhanced' (verified)")],
         gov=[G('Togo', 'Togolese State', 'government_ministry', 49.0,
                'Société Holding Togolaise des Communications Electroniques SA (Togocom)', 'direct', '2025-12-31', AXIAN_FS25,
                "Axian FY2025 statements, note 19 (PDF p.90): non-controlling interest in 'Societe Holding Togolaise des Communications "
                "Electroniques SA (Togocom) ... 49.0 49.0' (2025, 2024), holder not named; note 10: Agou Holding SASU 100% -> Togocom 51% (PDF p.73) "
                "(verified). The holder is identified by the IFC disclosure (Jun 2021): Axian and ECP 'acquired 51% stake in Togocom "
                "through privatization ... while the Togolese state owns the remaining 49%' (verified); the Togolese Government's "
                "release (6 Nov 2019) announces the 51% sale and calls the State a shareholder (verified). Holding ministry not named; "
                "board seat not checked", link_url=TG_IFC)],
         gov_note=("the 49% is taken as the State's on the IFC wording plus Axian's unchanged 49.0% minority at 31 Dec 2025 (as census06 "
                   "did for Gabon Telecom's remainder). Agou Holding is now 100% Axian (note 18: the NCI's 20% of Agou Holding bought "
                   "20 Jul 2023). " + AXIAN_NOTE),
         gov_dropped=[],
         core=V('Nokia', TG_NOKIA,
                "Nokia (30 Nov 2020) lists 'Policy Controller, Session Management, Subscriber Data Management, Signaling' software "
                "and edge/core routing within the 5G deal (verified); it never says 5G core, 5GC or EPC. Coded Nokia (Prof. Shen, "
                "2026-12-09: SMF and PCF exist only in a 5G core; no earlier partial-core case was coded differently): the source "
                "names policy control (PCF), session management (SMF), subscriber data management (UDM/SDM) and signalling only"),
         first_contract=V('2020-11-30', TG_NOKIA,
                          "Nokia (30 Nov 2020): 'selected by ... Togocom in a three-year deal to deploy 5G across the country' "
                          "(verified); announcement date (the network had launched three days earlier, so the deal predates it)"),
         vendor_operates=ND("Nokia provides 'digital deployment, network design, optimization and technical support services' (verified), "
                            "not network operation or managed services")),
    # ------------------------------------------------------------------ Réunion: Telco OI (Free Réunion)
    dict(region='Africa', country='Reunion', operator_name='Telco OI',
         name_note='Telco OI SAS (brand Free Réunion), 50:50 joint venture of Axian and iliad through Telecom Réunion Mayotte',
         share=ND(OM_SHARE_ND), subs=ND('no Telco OI count for Réunion published by Arcep or the operator'),
         launch=V(2023, FREE_RE_CP,
                  "Free press release (22 Aug 2023): 'A La Réunion, Free lance le forfait 5G ... 210 Go d'Internet pour 15,99€/mois'; "
                  "'Free couvre à date 75% de la population réunionnaise en 5G' (verified); Alloforfait (22 Aug 2023) names the operator "
                  "'Free (Telco OI)' (verified). Arcep's Réunion 5G observatory (data to 30 Sep 2022) lists only Orange and SRR"),
         ran5=[], ran5_note='no RAN vendor named in any source found',
         ran4=[], ran4_note='no RAN vendor named in any source found (EIB 3G/4G loan pages name none)',
         gov=[],
         gov_note=("no state holder found. Axian FY2025 statements, note 11 (PDF p.79): 'Telecom Reunion Mayotte France Ordinary 50.00% "
                   "... Joint venture Holding company'; 'Telco OI France Ordinary 50.00% ... Joint venture Telecommunications' (verified). "
                   "The co-venturer is iliad (named in the joint ventures' real-estate affiliate, 'Société d'Exploration et de Promotion "
                   "Iliad Axian'; the regulator decision naming it, legifrance, returned 403); iliad has no state holder (coded_batch_core1.py). "
                   + AXIAN_NOTE),
         gov_dropped=[],
         core=ND('no source names the 5G core or NSA EPC vendor'),
         first_contract=ND('no 5G vendor contract or agreement found'),
         vendor_operates=ND('no managed-services arrangement with an equipment vendor found')),
    # ------------------------------------------------------------------ Réunion: SRR (SFR Réunion)
    dict(region='Africa', country='Reunion', operator_name='SRR',
         name_note='Société Réunionnaise du Radiotéléphone SCS (SRR, brand SFR Réunion), 100% owned by Altice France',
         share=ND(OM_SHARE_ND), subs=ND('no SRR count for Réunion published by Arcep or the operator'),
         launch=V(2022, RE_ARCEP_OBS22,
                  "Arcep, Observatoire du déploiement 5G La Réunion (operator data to 30 Sep 2022, published 15 Dec 2022): 'Nombre de "
                  "sites 5G ouverts commercialement' Orange 73, SRR 24 (+24 since 30 Jun 2022), all in 3500 MHz; such sites 'fournissent "
                  "un service à un utilisateur grand public, muni d'une SIM commerciale de l'opérateur' (verified; table read from the "
                  "rendered page). Arcep QoS release (16 Oct 2025) lists SRR among the three operators with 5G (verified)"),
         ran5=[R('Huawei', 'not_disclosed', RE_UFB_HUAWEI,
                 "Univers Freebox (14 Jun 2022): 'SFR a finalement obtenu le feu vert pour utiliser des équipements Huawei dans la "
                 "région' after the Conseil d'État overturned the tribunal's suspension of the July 2021 authorisation for Huawei 5G "
                 "equipment in Réunion (verified). An authorisation to operate Huawei 5G equipment, not a statement of its share; the "
                 "Conseil d'État decision (9 Jun 2022, no. 460203) did not answer our fetches")],
         ran4=[], ran4_note=("an Alcatel-Lucent-to-Huawei 2G/3G/4G swap (2015-2018) appears only on Powertec and personal LinkedIn "
                             "profiles (not cited)"),
         gov=[], gov_note=(ALTICE_GOV_NOTE + ". Altice France FY2024 statements, consolidation scope (PDF p.62): 'SRR SCS France 100% "
                           "100% FC FC' (verified)"),
         gov_dropped=[],
         core=ND('no source names the 5G core or NSA EPC vendor'),
         first_contract=ND('no dated 5G vendor contract found; the July 2021 Huawei authorisation is a government decision, not a contract'),
         vendor_operates=ND('no managed-services arrangement with an equipment vendor found')),
    # ------------------------------------------------------------------ Réunion: Zeop Mobile
    dict(region='Africa', country='Reunion', operator_name='Zeop Mobile',
         name_note='Zeop Mobile SAS (brand Zeop), Océinde Communications group',
         share=ND(OM_SHARE_ND), subs=ND('no Zeop count for Réunion published by Arcep or the operator'),
         launch=ND("no readable source: the census row's 16 Sep 2025 comes only from reunionenclair.re (publisher not identified, not "
                   "cited); Arcep's QoS release (16 Oct 2025, tests May-July 2025) says 'les réseaux 5G des opérateurs ayant déployé la "
                   "technologie (Orange, Telco OI et SRR) ont été mesurés' (verified), consistent with a later Zeop launch. Stays main (Prof. Shen, 2026-12-09: move to check only if no source shows "
                   "commercial 5G): Arcep's release of 3 Dec 2026 (en.arcep.fr, mobile QoS Indian Ocean, read in the list-gap sweep) says "
                   "'Although commercially available, the 5G networks belonging to Zeop Mobile In Réunion and to Telco OI in Mayotte'; it "
                   "gives no launch date, so the year stays not_disclosed"),
         ran5=[], ran5_note='no RAN vendor named in any source found',
         ran4=[], ran4_note='no RAN vendor named in any source found (Huawei is reported for Zeop fibre boxes only)',
         gov=[],
         gov_note=("no state holder found. Crédit Agricole Assurances (1 Aug 2024): it acquires 'a minority stake in Océinde "
                   "Communications' from ICG Infra, 'alongside the majority owner, Océinde Group, which is led by the Goulamaly family'; "
                   "'Through its Zeop brand, OC' provides mobile service (verified). Neither is a state entity; percentages not given"),
         gov_dropped=[],
         core=ND('Nokia EPC integration appears only in a personal LinkedIn profile (not cited)'),
         first_contract=ND('no 5G vendor contract or agreement found'),
         vendor_operates=ND('no managed-services arrangement with an equipment vendor found')),
    # ------------------------------------------------------------------ SFR Caraïbe (Guadeloupe, Martinique, French Guiana)
    sfr_caraibe('Guadeloupe', V(2025, GP_MQ_ANTILLA,
                "Antilla (19 Feb 2025): SFR Caraïbe launched 5G in Martinique and Guadeloupe 'Ce mardi 18 février 2025', '58 sites "
                "installés sur 14 communes'; customers with a 5G plan and compatible phone get access, non-customers 'peuvent souscrire "
                "une offre' (verified); Telecompaper (20 Feb 2025): 'Altice France subsidiary SFR Caraibe has switched on its 5G network "
                "in Guadeloupe and Martinique', plans from EUR 14.99 (verified)")),
    sfr_caraibe('Martinique', V(2025, GP_MQ_ANTILLA,
                "Antilla (19 Feb 2025): launch in Martinique and Guadeloupe on 18 Feb 2025, 58 sites in 14 communes (verified); "
                "Telecompaper (20 Feb 2025) (verified)")),
    sfr_caraibe('French Guiana', V(2023, GF_TCP,
                "Telecompaper (1 Aug 2023): 'Orange and SFR (Outremer Telecom) have both announced the launch of their 5G commercial "
                "offers in French Guiana'; 'SFR customers can already access the service in the municipalities of Cayenne, Kourou, "
                "Saint-Laurent du Maroni, Matoury, Remire-Montjoly and Macouria' (verified). Matches Arcep's overseas observatory "
                "('à l'été 2023 en Guyane', census03)")),
    # ------------------------------------------------------------------ French Polynesia: Vini
    dict(region='Asia-Pacific', country='French Polynesia', operator_name='Vini',
         name_note="ONATi SAS (brand Vini), 100% subsidiary of the Office des Postes et Télécommunications de Polynésie française (OPT)",
         share=ND("Polynesian Competition Authority, Avis 2023-A-02 (24 Jul 2023), para 31: 'Onati had a market share of between 55% and "
                  "60% at the end of 2022, PMT a market share of between 40% and 45% and Viti a market share of less than 1%' "
                  "(verified); a range only, coded ND as for ranges in coded_batch2.py (Orange Jordan); no operator counts published"),
         launch=V(2025, PF_VINI_KIT,
                  "Vini press kit 'Lancement de la 5G Vini' (18 Aug 2025): 5G activated in the densest parts of Papeete and Faa'a; 'La 5G "
                  "a été intégrée à plusieurs offres, y compris prépayées, sans surcoût pour les clients'; NSA, 'Au même titre que les "
                  "autres opérateurs' (verified)"),
         ran5=[R('Nokia', 'not_disclosed', PF_VINI_KIT,
                 "press kit: 'Pour accompagner le déploiement de son réseau 5G, Vini a fait le choix d'un partenariat avec NOKIA'; 'Vini "
                 "s'appuie sur des équipements de dernière génération' (verified); equipment type and share not stated")],
         ran4=[], ran4_note='no 4G RAN vendor named (the press kit gives 339 active 4G sites since March 2017, no vendor)',
         gov=[G('French Polynesia', 'Office des Postes et Télécommunications de Polynésie française (OPT)', 'state_owned_company', 100.0,
                'ONATi SAS', 'direct', '2024-04-29', PF_APC24,
                "Polynesian Competition Authority, Avis 2024-AO-03 (29 Apr 2024), paras 19-21: 'OPT is a French Polynesian public "
                "establishment of an industrial and commercial nature (EPIC)'; 'Since 2019, OPT's 100% subsidiary SAS Onati has grouped "
                "together all wireline and mobile telephone telecommunications'; Avis 2023-A-02 para 23: Onati's 'sole shareholder is "
                "OPT' (verified). government_level territory (Prof. Shen, 2026-12-09: the government of a non-sovereign territory that is its own census place; was national)",
                level='territory', owner_body=("Government of French Polynesia (seven of OPT's nine voting directors are representatives of French "
                            "Polynesia, including five ministers; OPT's Managing Director is appointed by decree of the Council of "
                            "Ministers)"),
                owner_body_url=PF_APC24)],
         gov_note="OPT holds ONATi directly; no other holder. ONATi's own board not checked",
         gov_dropped=[],
         core=ND("press kit: the 5G is NSA, 'en s'appuyant sur les infrastructures du réseau 4G déjà en place' (verified); the 4G/EPC "
                 "vendor is not named"),
         first_contract=ND('the Nokia partnership is announced without a contract or agreement date'),
         vendor_operates=ND('no managed-services arrangement with an equipment vendor found')),
    # ------------------------------------------------------------------ French Polynesia: Vodafone
    dict(region='Asia-Pacific', country='French Polynesia', operator_name='Vodafone',
         name_note='Pacific Mobile Telecom (PMT), brand Vodafone Polynésie',
         share=ND("Polynesian Competition Authority, Avis 2023-A-02 (24 Jul 2023), para 31: 'PMT a market share of between 40% and 45%' "
                  "at the end of 2022 (verified); a range only, coded ND (coded_batch2.py precedent); no operator counts published"),
         launch=V(2024, PF_ANFR24,
                  "ANFR, Antenne de Polynésie française, rapport d'activités 2024: 'En 2024, les opérateurs Vodafone et Viti ont procédé "
                  "à la mise en commercialisation de leur réseau 5G dans la bande 3400-3800 MHz' (verified); RNZ (14 Jun 2024): 5G "
                  "'has started to be rolled out in French Polynesia, but only for Papeete', announced by Vodafone's local head, at an "
                  "initial monthly fee of about 8,900 CFP (verified)"),
         ran5=[], ran5_note='no RAN vendor in a citable source (Huawei appears only in a personal LinkedIn profile, not cited)',
         ran4=[], ran4_note='no RAN vendor in a citable source (Huawei appears only in a personal LinkedIn profile, not cited)',
         gov=[],
         gov_note=("no state holder found. The Competition Authority's Avis 2024-AO-03 lists PMT under '2. OTHER PRIVATE DOMESTIC "
                   "TELECOMMUNICATIONS OPERATORS' (verified); its shareholders are not named in any source read. OPT/Onati has no "
                   "stake in PMT in the sources"),
         gov_dropped=[],
         core=ND('no source names the 5G core or NSA EPC vendor (Summa Networks supplies HLR/HSS only, per the cached search)'),
         first_contract=ND('no 5G vendor contract or agreement found'),
         vendor_operates=ND('Huawei managed services appear only in a personal LinkedIn profile (not cited)')),
]
