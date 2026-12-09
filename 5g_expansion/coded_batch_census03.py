"""Researcher coding of second-half census batch census03 (12 Orange-group operators: Egypt, Morocco, Reunion, Saint-Martin,
Senegal, Tunisia, Guadeloupe, Martinique, French Guiana, Mayotte, Liberia, Moldova), coded in-session on 2026-12-08 from the
cached Stage 3 searches (cen|share, cen|ran, cen|core, cen|gov keys in data/5g_expansion_searches.jsonl) under Prof. Shen's
schema (schema.py) and the Stage 3 brief (stage3_coding_brief.md). Values come only from the cited page, read at coding time;
anything a page didn't state is not_disclosed. The per-fact log is 5g_expansion/verify_2026-12-08_census03.csv (copies of the
fetched pages and PDFs in data/5g_direct/census03/).
Not cited at all: Wikipedia, personal LinkedIn profiles (the only RAN-vendor evidence for the French overseas territories and
Orange Tunisie), Scribd, eSIM/travel-SIM sites (the cached Morocco share came from one), MarketScreener, Powertec.

Batch notes:
- Orange S.A.'s government holders: the French State 13.39% and Bpifrance Participations 9.56% of Orange S.A. are coded with
  the same figures, date (2025-12-31) and source (ORANGE_XLSX) as batch 5's Orange Botswana rows and batches 1-2. Each link
  below Orange S.A. is taken from Orange's 2025 Universal Registration Document (URD), Note 20 'Main consolidated entities'
  (Orange Moldova 100.00%, Médi Telecom 49.00%, Orange Côte d'Ivoire 72.50%, Orange Egypt 99.96%, Sonatel 42.33% through
  Orange MEA) and note 11.1 (Orange Tunisie 49%, equity-accounted, co-shareholder Investec 51%). NOT changed, reported instead:
  the 2025 URD's board table lists directors representing the French State (Céline Fornaro) and Bpifrance Participations
  (Thierry Sommelet), so board_seat could be 'yes' on every Orange row; it is left not_checked here as in the earlier batches.
- Réunion and Mayotte: run by Orange S.A. itself (Developing Telecoms calls André Martin 'Orange Reunion Mayotte regional
  director'; Note 20 lists no separate Réunion/Mayotte entity), so the Orange S.A. rows are basis = direct, as for Orange France
  (coded_batch_core1.py). Orange Caraïbe (Guadeloupe, Martinique, French Guiana, Saint-Martin) is coded via_parent with the
  percentage not stated (Note 20 lists only the main entities), as for Orange Luxembourg in batch 1.
- French overseas shares: Arcep's overseas observatory (year 2025, July 2026) and its quarterly mobile observatories publish
  territory totals only, with no operator split, and no Orange count by territory was found, so share and subs are ND for all six.
  Arcep's overseas observatory gives the first commercial 5G offers by territory: Réunion summer 2022, French Guiana summer 2023,
  Martinique, Guadeloupe and Mayotte first half 2025 (Saint-Martin not listed); each Orange launch year matches it.
- Shares from the regulator: Tunisia (INT TR1-2026, computed, same table as census01), Liberia (LTA mid-year 2025), Moldova
  (ANRCETI, now ARCOM, Q1 2025). ANRT (Morocco) and ARTP (Senegal) publish operator shares, but anrt.ma did not respond and
  artp.sn fails TLS certificate verification, so Orange Maroc uses Orange's 2025 URD (which cites ANRT Q3 2025) and Sonatel its
  own 2025 annual report. Egypt's NTRA publishes no operator split: share ND, Orange's count from an NTRA presentation in subs.
- Morocco: Caisse de Dépôt et de Gestion (CDG) 25.5% of Orange Maroc is coded as a state_holding_company (Friedrich Naumann
  Foundation, Feb 2025, for the stake; Cour des comptes for CDG being a public institution created by dahir). O Capital Group
  (the other 25.5%) is private and not coded.
- Tunisia: DISPUTED, flagged. Freedom House (Freedom on the Net 2024) says 'The state has also controlled a 51 percent stake in
  Orange Tunisie since 2011'; Orange's 2025 URD names the 51% co-shareholder as Investec and does not call it state-owned
  (Investec was the vehicle of Marouane Mabrouk, whose assets were confiscated in 2011; the later court rulings and settlements
  were seen only in searches). Coded as the Tunisian State at 51% from Freedom House.
- Liberia launched after GSA's 18 Aug 2026 cutoff (3 Nov 2026) and is coded normally with launch year 2026. The Ivorian State's
  reported 5% of Orange Côte d'Ivoire (kept after its Dec 2022 BRVM sale, with a board seat, per news searches) is NOT coded:
  no shareholder table was read.
- Senegal: GSMA's 'Mobile Economy: 5G in Africa 2025' says Orange Senegal launched commercial 5G FWA in March 2024 and mobile 5G
  in June 2024 (coded 2024); Orange's 2025 URD still calls Sonatel's 5G 'a 5G pilot project' (flagged).

Follow-up retrofit, 2026-12-09 (coordinator's Stage 3 follow-up searches, cen|fu-* keys; each value re-read on the primary page,
rows appended to verify_2026-12-08_census03.csv; CODED_AT unchanged):
- Liberia: the Ivorian State's 5.00% of Orange Côte d'Ivoire is now coded (Orange CI integrated annual report 2023, filed on the
  BRVM 22 Apr 2024: shareholder table and 'deux représentants permanents de l'Etat de Côte d'Ivoire' on the board), via_parent with
  Orange CI 100% of Orange Liberia from the same report's participations chart. Dated 2023-12-31 (no later register read).
- Tunisia: Orange's H1 2025 financial report (30 Jun 2025) again names 'Investec (51%)' without calling it state-owned; the
  DISPUTED state row and the researcher question are unchanged (no source read says who owns Investec now).
- Morocco (CDG/O Capital percentages), Senegal (launch), Moldova (launch date, RAN vendor): the follow-up answers add nothing a
  primary page supports; unchanged.
"""
from schema import G, ND, R, V, register

CODED_AT = '2026-12-08'

# Orange S.A. (shared parent; same rows as coded_batch5.py, Orange Botswana)
ORANGE_XLSX = 'https://assets.orange.com/pm_12751_545_545865-jr7yvi3osw.xlsx'
ORANGE_URD25 = 'https://assets.orange.com/medias/domain12751/media101822/546882-ad6bahi4h9.pdf'
NBIM_DROPPED = 'Norges Bank Investment Management 1.76% of Orange S.A. (2025-12-31; voting 0.00%; board seat not checked)'
# Egypt
NTRA_ITU = 'https://www.itu.int/en/ITU-T/Workshops-and-Seminars/2024/1216/Documents/Yasmina%20Mohamed.pdf'
OEG_LAUNCH = 'https://www.orange.eg/en/about/media-center/press-kit/orange-launch-5g-in-egypt-870-event'
OEG_HUAWEI = 'https://developingtelecoms.com/telecom-technology/wireless-networks/18635-orange-partners-with-huawei-to-deploy-5g-in-egypt.html'
NOKIA_MEA_2018 = 'https://www.nokia.com/newsroom/nokia-and-orange-roll-out-4g-lte-in-africa/'
# Morocco
OMA_LAUNCH = 'https://www.telecompaper.com/news/maroc-telecom-inwi-and-orange-launch-5g-commercial-offers-in-morocco--1553492'
OMA_ERICSSON = 'https://developingtelecoms.com/telecom-technology/wireless-networks/18595-orange-maroc-taps-ericsson-to-prep-core-for-standalone-5g.html'
FREIHEIT_MA = 'https://www.freiheit.org/morocco/matrix-reloaded'
CDG_COUR = 'https://www.courdescomptes.ma/wp-content/uploads/2023/01/La-Caisse-de-depot-et-de-gestion.pdf'
# Senegal
SONATEL_AR25 = 'https://sonatel.sn/wp-content/uploads/2026/11/Sonatel-annual-report-2025_ANG.pdf'
GSMA_5G_AFRICA = 'https://www.gsma.com/about-us/regions/africa/wp-content/uploads/2025/10/5G-in-Africa-v4-FINAL.pdf'
# Tunisia (INT table and launch article as in coded_batch_census01.py)
INT_TR1_2026 = 'https://intt.tn/upload/files/TB%20Trimestriel-TR1-2026.pdf'
TN_TCP = 'https://www.telecompaper.com/news/tunisian-operators-launch-5g-services--1527944'
TN_SAMENA = 'https://www.samenacouncil.org/samena_daily_news?news=104454'
FOTN_TN24 = 'https://freedomhouse.org/country/tunisia/freedom-net/2024'
# French overseas territories
ARCEP_OM25 = ('https://www.arcep.fr/fileadmin/cru-1794928860/reprise/observatoire/march-an2025/'
              'obs-marches-2025-OUTRE-MER_juil2026.pdf')
ARCEP_OM_NOTE = ("Arcep, 'Les services de communications électroniques dans les départements et collectivités d'outre-mer, "
                 "année 2025' (July 2026), p.25: 'Le lancement des premières offres commerciales sur les réseaux 5G est intervenu "
                 "à l'été 2022 à La Réunion, à l'été 2023 en Guyane, puis au premier semestre 2025 en Martinique, en Guadeloupe et "
                 "à Mayotte' (verified)")
OM_SHARE_ND = ("no published share: Arcep's overseas observatory (year 2025, July 2026) and its quarterly mobile observatories give "
               "territory totals only, with no operator split; no Orange customer count for the territory found")
OM_RAN_NOTE = ("the only vendor evidence (Nokia AirScale swaps, a 'Huawei swap' in Réunion/Mayotte) is in personal LinkedIn "
               "profiles and is not cited")
REUNION_DEVTEL = 'https://developingtelecoms.com/telecom-business/operator-news/13631-orange-holds-5g-reunion.html'
YT_LAUNCH = 'https://mayotte.orange.fr/portail/orange-actus/orange-lance-son-reseau-5g-a-mayotte.html'
SXM_LAUNCH = 'https://caraibe.orange.fr/sites/default/files/documents/Communique_de_presse_Orange_lance_la_5G_a_Saint-Martin_RS.pdf'
GF_TCP = 'https://www.telecompaper.com/news/orange-and-sfr-start-offering-5g-in-french-guiana--1471543'
ANTILLES_ALLO = 'https://alloforfait.fr/mobile/news/139844-orange-lance-5g-martinique-guadeloupe.html'
# Liberia
LTA_MID25 = 'https://lta.gov.lr/wp-content/uploads/2026/04/2025-midyear-DATA-REPORT.pdf'
OLR_LAUNCH = ('https://www.orange.com.lr/en/newevents/orange-liberia-launches-commercial-5g-service-bringing-a-new-era-of-'
              'connectivity-to-liberia.html')
OLR_ZTE5G = 'https://oraclenewsdaily.com/2024/10/28/liberia-lta-works-plans-to-roll-out-5g-services-beating-african-competitors/'
OLR_ZTE4G = 'https://www.telecomreview.com/articles/telecom-vendors/8648-zte-deploys-off-grid-rural-ecosite-in-liberia/'
# Moldova
ARCOM_Q1_25 = 'https://www.arcom.md/files/filefield/Raport%20CE%20tr.I%202025_29.07.2025.pdf'
MD_BUSINESSDAILY = 'https://businessdaily.md/en/infomarket/401211'
ERICSSON_ORANGE_MS19 = 'https://news.cision.com/ericsson/r/orange-opts-for-ericsson-operations-engine-in-managed-services-extension,c2974155'
# Follow-up retrofit 2026-12-09
ORANGE_CI_RAI23 = 'https://www.brvm.org/sites/default/files/20240422_-_rapport_annuel_integre_-_exercice_2023_-_orange_ci.pdf'
ORANGE_H1_25 = 'https://assets.orange.com/pm_12751_463_463635-sk8q2b87w0.pdf'

register(
    domains={
        'government': ['intt.tn', 'arcep.fr', 'lta.gov.lr', 'arcom.md', 'courdescomptes.ma'],
        'company': ['orange.eg', 'orange.fr', 'orange.com.lr', 'sonatel.sn', 'nokia.com'],
        'news': ['telecompaper.com', 'developingtelecoms.com', 'fnh.ma', 'oraclenewsdaily.com', 'telecomreview.com',
                 'alloforfait.fr', 'businessdaily.md'],
        'research_industry_group': ['freiheit.org'],
    },
    overrides={
        # Ericsson's own press release, distributed on Cision
        ERICSSON_ORANGE_MS19: 'company',
        # Orange Côte d'Ivoire's own integrated annual report, filed on the BRVM (follow-up retrofit 2026-12-09)
        ORANGE_CI_RAI23: 'company',
    },
)


def orange_gov(chain='', parent_pct=None, basis='via_parent'):
    """Orange S.A.'s two French public-sector holders, as coded in coded_batch5.py (Orange Botswana)."""
    kw = dict(chain=chain, parent_pct=parent_pct) if basis == 'via_parent' else {}
    return [G('France', 'French State', 'government_ministry', 13.39, 'Orange S.A.', basis, '2025-12-31', ORANGE_XLSX,
              '21.04% of voting rights', **kw),
            G('France', 'Bpifrance Participations', 'state_holding_company', 9.56, 'Orange S.A.', basis, '2025-12-31', ORANGE_XLSX,
              "8.00% of voting rights; Orange's file groups it with the French State as the public sector", **kw)]


CARAIBE_CHAIN = ("Orange S.A. -> Orange Caraïbe (percentage not stated: Orange's 2025 URD Note 20 lists only the main consolidated "
                 "entities)")
OM_DIRECT_NOTE = ("the Réunion/Mayotte operation is run by Orange S.A. itself (a regional directorate; no separate entity in the "
                  "2025 URD Note 20), so the Orange S.A. rows are direct, as for Orange France")
CARAIBE_GOV_NOTE = "no local state holder found; Orange Caraïbe's own shareholder register was not found"


def overseas(region, country, operator_name, name_note, launch, gov, gov_note):
    return dict(region=region, country=country, operator_name=operator_name, name_note=name_note,
                share=ND(OM_SHARE_ND), subs=ND('no Orange count for the territory published by Arcep or Orange'),
                launch=launch, ran5=[], ran5_note=OM_RAN_NOTE, ran4=[], ran4_note=OM_RAN_NOTE,
                gov=gov, gov_note=gov_note, gov_dropped=[NBIM_DROPPED],
                core=ND('no source names the 5G core or NSA EPC vendor'),
                first_contract=ND('no 5G vendor contract or agreement date found'),
                vendor_operates=ND('no managed-services arrangement with an equipment vendor found'))


OPERATORS = [
    # ------------------------------------------------------------------ Egypt
    dict(region='Africa', country='Egypt', operator_name='Orange', name_note='Orange Egypt for Telecommunications S.A.E. (formerly Mobinil)',
         share=ND("NTRA publishes no operator split. Only figure: an NTRA presentation at the ITU numbering workshop (16 Dec 2024), "
                  "'Telecommunication Market Overview - Number of mobile subscribers': Vodafone 47.7 M, Orange 30 M, Etisalat 20 M, WE "
                  "10 M (rounded; measurement date not stated); not computed into a share. Orange's 2025 URD: 'the second-largest "
                  "mobile operator in the market, behind Vodafone and ahead of Etisalat and WE'"),
         subs=V(30000000, NTRA_ITU, "NTRA (Egypt's regulator) slide 'Number of mobile subscribers': Orange 30 M (rounded); the "
                "presentation was given at the ITU workshop of 16 Dec 2024 and does not state the measurement date", '2024'),
         launch=V(2025, OEG_LAUNCH, "Orange Egypt press release, Tuesday 3 June 2025: 'Orange Egypt has officially launched 5G services "
                  "in the Egyptian market'; 'The first phase of the launch will cover key high-traffic zones across all governorates' "
                  "(verified). Orange's 2025 URD: 'In 2025 Orange Egypt launched its 5G and associated commercial offers'"),
         ran5=[R('Huawei', 'not_disclosed', OEG_HUAWEI,
                 "Developing Telecoms (17 Jun 2025): 'Orange Egypt and Huawei have partnered to deploy 5G technology'; 'Huawei has already "
                 "provided the operator with its advanced Massive MIMO (Multiple Input Multiple Output) technology for Radio Access "
                 "Networks (RAN)'; E-band microwave backhaul also covered (verified). No share wording")],
         ran5_note="Ericsson 'modernize its network infrastructure' appears only in an Opensignal report (opensignal refuses our fetches)",
         ran4=[R('Nokia', 'not_disclosed', NOKIA_MEA_2018,
                 "Nokia (7 Mar 2018): 'Nokia will modernize around 11,000 radio sites in Egypt, Ivory Coast, Cameroon, Senegal, Mali, "
                 "Guinea-Bissau and Niger' with Single RAN supporting 2G/3G and the launch of 4G (verified; no per-country share)")],
         ran4_note='Huawei, Ericsson, ZTE and Alcatel-Lucent 4G work appears only in personal LinkedIn profiles (not cited)',
         gov=orange_gov('Orange S.A. 99.96% of Orange Egypt for Telecommunications and its subsidiaries (2025 URD Note 20, 31 Dec 2025)',
                        99.96),
         gov_note='no Egyptian state holder: Orange holds 99.96% and the 0.04% balance is minority shareholders',
         gov_dropped=[NBIM_DROPPED],
         core=ND('no source names the 5G core or NSA EPC vendor; the Huawei partnership covers RAN, backhaul and energy'),
         first_contract=ND('the Huawei partnership (17 Jun 2025) was announced after the 3 Jun 2025 launch; no earlier 5G contract date found'),
         vendor_operates=ND('no managed-services arrangement with an equipment vendor found')),
    # ------------------------------------------------------------------ Morocco
    dict(region='Africa', country='Morocco', operator_name='Orange', name_note='Médi Telecom S.A. (Orange Maroc)',
         share=V(33.7, ORANGE_URD25,
                 "Orange 2025 URD (Morocco): 'By 2025, the Group had a 33.7% mobile market share by volume (source: ANRT ... third "
                 "quarter 2025)', second behind Maroc Telecom (verified). ANRT's own site (anrt.ma) did not respond. Finances News "
                 "(16 Mar 2026), citing ANRT for end Dec 2025: 'Wana Corporate avec une part de marché de 34,12% devant Medi Telecom "
                 "(33,59%) et Itissalat Al-Maghrib (32,29%)' (verified; https://fnh.ma/article/actualite-economique/telephone-mobile-maroc-2025-decembre)",
                 2025),
         launch=V(2025, OMA_LAUNCH, "Telecompaper (7 Nov 2025): Orange, Maroc Telecom and Inwi 'have all introduced their first 5G "
                  "commercial offers on 07 November', after buying 5G licences at the end of July (verified)"),
         ran5=[], ran5_note=("no 5G RAN vendor named: Ericsson's June 2025 deal is for the core; Ericsson's April 2026 private-5G lab "
                             "platform (radio and core) is not the public network"),
         ran4=[], ran4_note='no 4G RAN vendor named in a source read',
         gov=[*orange_gov('Orange S.A. 49.00% of Médi Telecom and its subsidiaries, controlled and consolidated through a 49% equity '
                          'interest and a 1.1% usufruct (2025 URD Note 20)', 49.0),
              G('Morocco', 'Caisse de Dépôt et de Gestion (CDG)', 'state_holding_company', 25.5, 'Médi Telecom (Orange Maroc)', 'direct',
                '2025-02-03', FREIHEIT_MA,
                "Friedrich Naumann Foundation (3 Feb 2025): 'Orange Maroc, despite having 51% Moroccan ownership split between O Capital "
                "Group (25.5%) and CDG (25.5%)' (verified). The 2015 searches say CDG holds through Fipar-Holding, its holding company "
                "(not verified). State link: Cour des comptes, 'La Caisse de dépôt et de gestion': 'La Caisse de Dépôt et de Gestion "
                "(CDG) est un établissement public doté de la personnalité morale et de l'autonomie financière, créé en vertu du Dahir "
                "n°1-59-074 du 10 février 1959' (verified). holder_type is a researcher classification; Médi Telecom's own register "
                "was not found", link_url=CDG_COUR)],
         gov_note='O Capital Group (formerly FinanceCom, 25.5%) is a private group and is not coded',
         gov_dropped=[NBIM_DROPPED],
         core=V('Ericsson', OMA_ERICSSON, "Developing Telecoms (9 Jun 2025): 'Orange Maroc will deploy Ericsson's dual-mode 5G core and "
                "cloud native infrastructure solution', described by Ericsson as a 'strategic partnership deal' to prepare for "
                "standalone 5G (verified); whether it carried the Nov 2025 NSA launch is not stated"),
         first_contract=V('2025-06-09', OMA_ERICSSON, "the Ericsson dual-mode 5G core 'strategic partnership deal' (9 Jun 2025, verified); "
                          "the earliest 5G vendor agreement found, five months before launch"),
         vendor_operates=ND('the Ericsson deal does not mention managed services; none found')),
    # ------------------------------------------------------------------ Reunion
    overseas('Africa', 'Reunion', 'Orange', 'Orange S.A. (Orange Réunion-Mayotte regional directorate)',
             V(2022, REUNION_DEVTEL, "Developing Telecoms (17 Jun 2022): 'Orange has launched 5G services in the French overseas "
               "territory of Réunion, reported Les Echos'; staged deployment, 83% population target (verified). " + ARCEP_OM_NOTE),
             orange_gov(basis='direct'), OM_DIRECT_NOTE),
    # ------------------------------------------------------------------ Saint-Martin
    overseas('Latin America & Caribbean', 'Saint-Martin', 'Orange', 'Orange (Orange Caraïbe, French Antilles-Guiana)',
             V(2023, SXM_LAUNCH, "Orange press release (Marigot, 27 Jul 2023): 'Orange lance la 5G, dès le 11 août 2023, à Marigot', "
               "in 3.5 GHz, after Arcep decision 2023-1628 (verified). Arcep's overseas observatory does not list Saint-Martin"),
             orange_gov(CARAIBE_CHAIN), CARAIBE_GOV_NOTE),
    # ------------------------------------------------------------------ Senegal
    dict(region='Africa', country='Senegal', operator_name='Orange', name_note='Société Nationale des Télécommunications du Sénégal (Sonatel), brand Orange',
         share=V(55.9, SONATEL_AR25,
                 "Sonatel annual report 2025: 'In Senegal, Orange is asserting its status as the leading operator with 13.62 million "
                 "mobile subscribers and a market share of 55.9%' (verified; the source of the share is not stated). ARTP's quarterly "
                 "reports could not be fetched (artp.sn fails TLS certificate verification); the cached search gives ARTP's Q1 2024 "
                 "report at 56.02% (12,754,460 lines)", 2025),
         subs=V(13620000, SONATEL_AR25, "Sonatel annual report 2025: '13.62 million mobile subscribers' in Senegal (verified; definition "
                "not stated)", '2025'),
         launch=V(2024, GSMA_5G_AFRICA,
                  "GSMA Intelligence, '5G in Africa 2025' (Oct 2025), p.21: 'Orange Senegal also launched a commercial 5G FWA service in "
                  "March 2024, before going live with its 5G mobile service in June 2024', 176 5G sites by mid-2024 (verified). FLAG: "
                  "Orange's 2025 URD calls it 'a 5G pilot project' of the Sonatel sub-group; Sonatel's 2025 report only lists its 5G "
                  "licence commitments (500 sites by 2026)"),
         ran5=[], ran5_note=("no 5G RAN vendor named: Huawei (Nov 2020) and Nokia (Dec 2021) are named for tests, and as partners of "
                             "the Orange 5G Lab in Dakar (GSMA), not as network suppliers"),
         ran4=[R('Nokia', 'not_disclosed', NOKIA_MEA_2018,
                 "Nokia (7 Mar 2018): Single RAN modernization of 'around 11,000 radio sites in Egypt, Ivory Coast, Cameroon, Senegal, "
                 "Mali, Guinea-Bissau and Niger' for the 4G launch (verified; no per-country share)")],
         gov=[*orange_gov('Orange S.A. 100% of Orange MEA -> 42.33% of Sonatel (2025 URD Note 20; controlled under the shareholders\' '
                          'agreement)'),
              G('Senegal', 'Government of Senegal', 'government_ministry', 27.16, 'Sonatel SA', 'direct', '2025-12-31', SONATEL_AR25,
                "Sonatel annual report 2025, note 13 (capital): 'Government of Senegal SENEGALESE Ordinary 27 156 310' of 100,000,000 "
                "shares (Orange Middle East Africa 42 333 340; general public 21 651 169; employees 8 859 181) (verified); the ownership "
                "chart rounds it to 27%. The board of 10 also has 'a representative of the State Financial Controller who does not "
                "have the status of director'; government nominees among directors not identified")],
         gov_note='no other state holder of 5% or more found',
         gov_dropped=[NBIM_DROPPED],
         core=ND('no source names the 5G core or NSA EPC vendor'),
         first_contract=ND('the Huawei (Nov 2020) and Nokia (Dec 2021) 5G tests are reported without a contract or agreement date'),
         vendor_operates=ND('no managed-services arrangement with an equipment vendor found')),
    # ------------------------------------------------------------------ Tunisia
    dict(region='Africa', country='Tunisia', operator_name='Orange Tunisie', name_note='Orange Tunisie S.A.',
         share=V(25.52, INT_TR1_2026,
                 "computed from INT, Tableau de bord trimestriel TR1-2026, p.10 'Abonnements Téléphonie Mobile' (thousands) at TR1-2026: "
                 "Orange Tunisie 3,799; Tunisie Télécom 4,495; Ooredoo Tunisie 6,550; total 14,887 (same table as census01's Tunisie "
                 "Telecom row). Orange's 2025 URD: 26% at Q3 2025 (INT)", 2026),
         subs=V(3799000, INT_TR1_2026, 'INT TR1-2026 p.10, thousands in source (market total 14,887k)', '2026-Q1'),
         launch=V(2025, TN_SAMENA, "SAMENA Daily (17 Feb 2025, from MEA Tech Watch): 'Orange Tunisia, which unveiled its 5G service on "
                  "Friday' (14 Feb 2025), 'offering both mobile 5G and a fixed wireless access (FWA) router', 400 5G sites (verified); "
                  "Telecompaper (18 Feb 2025): Orange, Ooredoo and Tunisie Telecom 'all have officially launched' (verified in census01)"),
         ran5=[], ran5_note=("no 5G RAN vendor named for Orange Tunisie; a 2020 Orange CEO remark on 'traditional partners' Ericsson "
                             "and Nokia is group policy, not a Tunisian deployment"),
         ran4=[], ran4_note=("Huawei and Alcatel/Siemens-to-Nokia/Huawei swaps appear only in personal LinkedIn profiles; Nokia's 2018 "
                             "Orange MEA release does not list Tunisia"),
         gov=[*orange_gov("Orange S.A. 49% of Orange Tunisie (significant influence, equity method; 2025 URD note 11.1)", 49.0),
              G('Tunisia', 'Tunisian State (51% stake held through Investec)', 'government_ministry', 51.0, 'Orange Tunisie', 'direct',
                '2024-05-31', FOTN_TN24,
                "DISPUTED. Freedom House, Freedom on the Net 2024 (coverage to 31 May 2024): 'The state has also controlled a 51 percent "
                "stake in Orange Tunisie since 2011', 'the remaining 49 percent stake is owned by the multinational group Orange' "
                "(verified). Orange's 2025 URD note 11.1 names the 51% co-shareholder as 'Investec (51%)' and does not call it "
                "state-owned (verified); Investec was Marouane Mabrouk's vehicle, confiscated in 2011 (searches only). The holding "
                "body (Al Karama Holding or a ministry) is not identified; board seat not checked. Follow-up 2026-12-09: Orange's H1 2025 "
                "financial report (30 Jun 2025) lists Orange Tunisie under 'Entities under significant influence' with partner "
                "'Investec (51%)', Orange 49% (verified; " + ORANGE_H1_25 + "); it does not say who owns Investec")],
         gov_note=("researcher decision needed: whether the confiscated Investec stake still counts as a state holding at 2025-12-31 "
                   "(Orange's 2024 statements also mention a call option over 1% plus one share and a possible 15% sale)"),
         gov_dropped=[NBIM_DROPPED],
         core=ND('no source names the 5G core or NSA EPC vendor'),
         first_contract=ND("no 5G vendor contract found; the 30 Nov 2024 agreement is with the ministry (licence), not a vendor"),
         vendor_operates=ND('no managed-services arrangement with an equipment vendor found')),
    # ------------------------------------------------------------------ Guadeloupe
    overseas('Latin America & Caribbean', 'Guadeloupe', 'Orange Caraïbe', 'Orange Caraïbe (Orange, French Antilles-Guiana)',
             V(2025, ANTILLES_ALLO, "Alloforfait (19 Feb 2025): 'Orange vient d'annoncer le lancement de la 5G en Martinique et en "
               "Guadeloupe'; 5G open to all subscribers from 18 February to 9 April; Orange 'le premier opérateur à la proposer sur les "
               "cinq territoires des Antilles-Guyane françaises' (verified). " + ARCEP_OM_NOTE),
             orange_gov(CARAIBE_CHAIN), CARAIBE_GOV_NOTE),
    # ------------------------------------------------------------------ Martinique
    overseas('Latin America & Caribbean', 'Martinique', 'Orange Caraïbe', 'Orange Caraïbe (Orange, French Antilles-Guiana)',
             V(2025, ANTILLES_ALLO, "Alloforfait (19 Feb 2025): 'Orange vient d'annoncer le lancement de la 5G en Martinique et en "
               "Guadeloupe'; 5G open to all subscribers from 18 February (verified). " + ARCEP_OM_NOTE),
             orange_gov(CARAIBE_CHAIN), CARAIBE_GOV_NOTE),
    # ------------------------------------------------------------------ French Guiana
    overseas('Latin America & Caribbean', 'French Guiana', 'Orange Caraïbe', 'Orange Caraïbe (Orange, French Antilles-Guiana)',
             V(2023, GF_TCP, "Telecompaper (1 Aug 2023): 'Orange and SFR (Outremer Telecom) have both announced the launch of their 5G "
               "commercial offers in French Guiana'; 'Orange has switched on its 5G network from 01 August in Cayenne and "
               "Remire-Montjoly' (verified). " + ARCEP_OM_NOTE + ". Arcep's 2024 edition (July 2025) had said commercial 5G had begun "
               "only in Réunion by end-2024; the 2025 edition is coded"),
             orange_gov(CARAIBE_CHAIN), CARAIBE_GOV_NOTE),
    # ------------------------------------------------------------------ Mayotte
    overseas('Africa', 'Mayotte', 'Orange', 'Orange S.A. (Orange Réunion-Mayotte regional directorate)',
             V(2025, YT_LAUNCH, "Orange press release (Mamoudzou, 18 Apr 2025): 'Orange est le premier opérateur à proposer la 5G à "
               "Mayotte dès ce vendredi 18 avril'; 'activation de la 5G pour tous ses clients et sans surcoût dans les zones couvertes' "
               "(verified). " + ARCEP_OM_NOTE),
             orange_gov(basis='direct'), OM_DIRECT_NOTE),
    # ------------------------------------------------------------------ Liberia
    dict(region='Africa', country='Liberia', operator_name='Orange Liberia', name_note='Orange Liberia Inc. (Orange Côte d\'Ivoire sub-group)',
         share=V(60.2, LTA_MID25,
                 "LTA, 2025 Mid-year Data Report (January-June 2025), p.2: 'Orange-Liberia maintains market dominance with 60.2% market "
                 "share in mid-year 2025', MTN 'holds a substantial 40% position'; total cellular subscriptions 5.14M (verified; "
                 "Orange's own count not given)", 2025),
         launch=V(2026, OLR_LAUNCH, "Orange Liberia (3 Nov 2026): 'Orange Liberia has officially launched its commercial 5G service'; "
                  "'Customers with compatible devices in covered areas can now experience faster mobile internet'; 31 live sites "
                  "(verified). After GSA's 18 Aug 2026 cutoff; a launch event was reported on 22 Nov 2026 (search only)"),
         ran5=[R('ZTE', 'not_disclosed', OLR_ZTE5G,
                 "Oracle News Daily (28 Oct 2024): 'ZTE is providing the 5G equipment for Orange Liberia' (verified; element not "
                 "stated, no contract details)")],
         ran4=[R('ZTE', 'not_disclosed', OLR_ZTE4G,
                 "Telecom Review (6 Dec 2024): 'ZTE collaborated with Orange Liberia on the 'Enhancing Rural Area' project in 2024', "
                 "128 rural sites; 'The network offers 2G voice services for users in remote areas and supports 4G data services' "
                 "(verified); rural sites only, no network share")],
         gov=[*orange_gov("Orange S.A. -> Orange Côte d'Ivoire and its subsidiaries 72.50% (2025 URD Note 20; Liberia is in the Côte "
                          "d'Ivoire sub-group) -> Orange Liberia (100% per Orange CI's 2023 participations chart)"),
              G("Côte d'Ivoire", "State of Côte d'Ivoire (État de Côte d'Ivoire)", 'government_ministry', 5.0,
                "Orange Côte d'Ivoire S.A.", 'via_parent', '2023-12-31', ORANGE_CI_RAI23,
                "Orange Côte d'Ivoire, Rapport annuel intégré 2023 (BRVM, 22 Apr 2024), 'Structure de l'actionnariat' 2023: 'Orange "
                "111 600 850 74,08%; État de Côte d'Ivoire 7 539 763 5,00%; SIFCOM 15 514 650 10,30%; Autres actionnaires 15 999 598 "
                "10,62%' (verified; after the State's Dec 2022 BRVM sale of 14,990,207 shares). Board: directors' fees were split "
                "'entre la SIFCOM et les deux représentants permanents de l'Etat de Côte d'Ivoire' (verified). Holding ministry not "
                "named. Follow-up retrofit 2026-12-09",
                parent_pct=100.0, board_seat='yes',
                chain=("Orange Côte d'Ivoire 100% of Orange Liberia (participations chart, same report); Orange CI is 72.50% Orange "
                       "S.A. (2025 URD) / 74.08% Orange (2023 register)"))],
         gov_note=("Ivorian State coded at its 2023 figure (5.00%, exactly the threshold); no later Orange CI register read. No "
                   "Liberian state holder found"),
         gov_dropped=[NBIM_DROPPED],
         core=ND('ZTE is named for 5G equipment without the element; no source names the 5G core or NSA EPC vendor'),
         first_contract=ND('ZTE is reported as supplier in Oct 2024 without a contract or agreement date'),
         vendor_operates=ND("Sagemcom's O&M role (MIGA project) covers tower power and security, not the network; no equipment-vendor "
                            "managed services found")),
    # ------------------------------------------------------------------ Moldova
    dict(region='Central Asia & Eastern Europe', country='Moldova', operator_name='Orange Moldova', name_note='Î.M. Orange Moldova S.A.',
         share=V(53.8, ARCOM_Q1_25,
                 "ANRCETI (now ARCOM), Raport statistic comunicații electronice tr. I 2025 (29 Jul 2025), Diagrama nr. 1 'Evoluția "
                 "cotelor de piață ale furnizorilor de rețele mobile în funcție de numărul cartelelor SIM și echivalente active': Q1 "
                 "2025 Orange Moldova 53.8%, Moldcell 33.7%, Moldtelecom 12.5% (verified; active = used in the last three months; total "
                 "active SIMs 3,759.3k incl. M2M/IoT). InfoMarket (5 May 2026) cites ARCOM for 2025: '53.9% share in the mobile "
                 "telephony segment'. Newer ARCOM quarterly reports not found", 2025),
         subs=V(1920900, MD_BUSINESSDAILY, "InfoMarket (5 May 2026), citing ARCOM data for 2025: 'a total of 1,920.9 thousand active "
                "SIM cards' (verified; news report of the regulator's figure)", '2025'),
         launch=V(2025, MD_BUSINESSDAILY, "InfoMarket (5 May 2026): 'In 2025, the company launched its 5G network, with speeds of up to "
                  "2.1 Gbps' (verified; no exact date). ANRCETI's Q1 2025 report already lists Orange Moldova with 5G technology; a "
                  "limited 5G NSA public test from 20 Jun 2024 appears only on Wikipedia (not coded). Orange's 2025 URD: 40 MHz at "
                  "1,500 MHz and 100 MHz in band C won in Q1 2025"),
         ran5=[], ran5_note='no 5G RAN vendor named (a job advert mentioning Huawei U2000 is not a supply source)',
         ran4=[], ran4_note="Ericsson equipment appears only in Orange Moldova's 2012 LTE tests (Telecompaper, not a supply contract)",
         gov=orange_gov('Orange S.A. 100.00% of Orange Moldova (2025 URD Note 20, 31 Dec 2025)', 100.0),
         gov_note='no Moldovan state holder found',
         gov_dropped=[NBIM_DROPPED],
         core=ND('no source names the 5G core or NSA EPC vendor'),
         first_contract=ND('no 5G vendor contract date found'),
         vendor_operates=V(True, ERICSSON_ORANGE_MS19,
                           "Ericsson (28 Nov 2019): Orange re-selected Ericsson for 'Orange operations in Spain, Belgium, Romania, "
                           "Slovakia and Moldova', 'a fully managed end-to-end operations service to include network operations, field "
                           "support, and maintenance' for 'fixed-line access, 2G, 3G, 4G and future 5G access'; 'three-year contract, "
                           "that can be extended to five years' (verified). A further renewal (Nov 2024) appears only in a LinkedIn post")),
]
