"""Coder coding of second-half census batch census30 (Argentina: Personal; Bolivia: Entel; Chile: Entel, WOM; 4 operators),
coded on 2026-12-11 under Prof. Shen's schema (schema.py) and the Stage 3 brief. Values come only from pages read at coding time.
Per-fact log: 5g_expansion/verify_2026-12-11_census30.csv.

Batch notes:
- Personal (Argentina): same Telecom Argentina as census08's Movistar AR row. Share 33.8% from the competition authority's
  decision (same page as Movistar's 24.4%; measure and period not stated, pre-Feb 2025). Launch 2023 (RCR Wireless 4 Dec 2023: 'recently
  activated its first 5G antennas using the 3.5 GHz band'; census row's Jan 2021 DSS has no customer-launch source read). Core Nokia
  (Telecompaper, multi-vendor, other vendors not named). No RAN vendor is named for 5G or 4G in anything read (the 20-F lists
  Huawei/ZTE/Nokia only as 'major PP&E suppliers'), so RAN is empty. ANSES-FGS 11.42% of Telecom Argentina coded exactly as the Movistar AR
  row (same figure, source, wording; now in schema.PENSION_FUNDS), basis direct because Personal is a brand operated by Telecom Argentina S.A.
  itself (no chain). parent_group 'Telecom Argentina' like Movistar AR (1 Dec 2025 integration note carried over).
- Entel (Bolivia): state-owned. Share 54% (ATT data for end 2023, via DPL News; no newer operator split found: the ATT 1S-2025 bulletin
  and 2024 report carry totals only; Mobile Time's 74% for Q1 2025 is unexplained and not coded). Launch 2025 (paid 'Paquetes PRO' give
  access to 5G Experience Zones, DPL News 16 Jul 2025; 5G Entel packages Nov 2025). No RAN or core vendor found in any readable source
  (Huawei trial 2019 is only in Wikipedia-based cached answers, not coded). Government row: the Bolivian state as 'accionista
  mayoritario' (DPL News, 26 Nov 2025); the ~97% via the Ministry of Public Works is only in Wikipedia/PowerTec cached answers, so
  pct is left None.
- Entel (Chile): Entel group (Almendral 54.86%, private); no state holder, figures reused from census02's Entel Peru note (same
  parent, not re-read here; Entel's governance page read today carries no ownership text). Share 34.2% (Subtel Mar 2026 p.28,
  same table as census04 Claro). Launch Dec 2021 (Entel release 16 Dec 2021). Ericsson RAN contract 30 Jun 2021 = first contract.
  Ericsson 5G Non Stand Alone core (Ericsson blog 4 Nov 2021).
- WOM (Chile): share 20.5% (Subtel Mar 2026 p.28). Launch 2022 (Developing Telecoms, 25 Mar 2022: debut 'in January this year').
  No RAN/core vendor found. Owner: WOM Chile Holdco, controlled by an ad hoc creditor group since the restructuring (cached answer from
  WOM's Mar 2026 SGX statements, which refused our fetch): financial owners, not Novator; independent; gov empty.
"""
from schema import G, ND, R, V, register

CODED_AT = '2026-12-11'
RETROFIT_AT = '2026-12-11'   # vendV1: Personal 5G RAN vendors (Huawei, Nokia first DSS sites); Bolivia Entel and WOM searched again, still ND

LA = 'Latin America & Caribbean'
ND_OP = ND('no source read states that an equipment vendor operates or manages the mobile network')

ANC_AR = 'https://www.argentina.gob.ar/autoridaddecompetencia/anc-has-imposed-conditions-telecoms-acquisition-telefonica-safeguard'
TECO_IAR25 = ('https://institucional.personal.com.ar/assets/files/sustainability/reports/file_download_grid/'
              'Integrated%20Annual%20Report%202025%20-%20Telecom%20Argentina.pdf')
DEC_897 = 'https://www.argentina.gob.ar/normativa/nacional/norma-130056/texto'
RCR_PERS = 'https://www.rcrwireless.com/20231204/5g/telecom-claims-first-5g-sa-deployment-argentina'
TP_NOKIA = 'https://www.telecompaper.com/news/telecom-argentina-integrates-nokia-core-in-5g-upgrade--1560800'

DPL_ATT = 'https://dplnews.com/?p=218903'
DPL_PRO = 'https://dplnews.com/bolivia-entel-lanza-paquetes-pro-que-brindan-acceso-a-zonas-de-experiencia-5g/'
DPL_101 = 'https://dplnews.com/?p=294627'
DPL_DIR = 'https://dplnews.com/?p=297036'

SUBTEL_MAR26 = 'https://www.subtel.gob.cl/wp-content/uploads/2026/05/Informe-del-Sector-Telecomunicaciones-Mar26-1-1.pdf'
ENT_PR = 'https://informacioncorporativa.entel.cl/press-releases/entel-activates-first-stage-of-its-5g-network-and-kicks-off-the-commercial-offer-of-services-with-this-technology-in-the-country'
ERI_ENT21 = 'https://www.ericsson.com/en/press-releases/latin-america/2021/entel-chile-selects-ericsson-as--supplier-for-5g-ran-nationwide'
ERI_BLOG = 'https://ericsson.com/en/blog/4/2021/5g-journey-in-chile'
WOM_DT = 'https://developingtelecoms.com/telecom-technology/wireless-networks/13221-wom-launches-commercial-5g-in-chile.html'

register(domains={
    'government': ['argentina.gob.ar', 'subtel.gob.cl'],
    'company': ['institucional.personal.com.ar', 'informacioncorporativa.entel.cl', 'ericsson.com'],
    'news': ['rcrwireless.com', 'telecompaper.com', 'dplnews.com', 'developingtelecoms.com', 'ellitoral.com', 'eleconomista.com.ar', 'telesemana.com', 'lostiempos.com'],
})

EL_LITORAL_PERS = 'https://ellitoral.com/informacion-general/telecom-habilito-primeros-sitios-5g-red-movil-personal_0_4xTeCpHD9p.amp.html'
ECONOMISTA_PERS = 'https://eleconomista.com.ar/economia/telecom-habilito-primera-red-5g-argentina-personal-n41147/amp'
DPL_PERS = 'https://dplnews.com/telecom-enciende-la-primera-red-5g-de-argentina/'

FGS_NOTE = ("Telecom Argentina integrated report 2025, capital stock table: 'ANSES – FGS 246,018,839 [Class B shares] 39.17% [of "
            "Class B] 11.42% [of capital stock]' (verified); governance: director Diego Miguel Bianchi and alternate Alberto Viglino "
            "'appointed at the proposal of ANSES-Fondo de Garantía de Sustentabilidad' (the earlier ANSES director Julián Akerman "
            "resigned 30 Sep 2025). Controlling holders Fintech Telecom LLC and the Voting Trust are private. Same figure, source and "
            "wording as census08's Movistar AR row (Telecom Argentina is the parent of both). PENSION RULE: Decreto 897/2007 created "
            "the FGS of the public pay-as-you-go pension system; art. 5 gives its 'administración operativa' to ANSES, and art. 7 makes "
            "its Comité de Administración de Inversiones the ANSES Executive Director plus the Secretaries of Hacienda and of Finance; "
            "Prof. Shen (2026-12-09): FGS meets the rule (gov_appoints_board), now in schema.PENSION_FUNDS. Personal is a brand of "
            "Telecom Argentina S.A. itself (mobile operated directly by Telecom since the Dec 2017 reorganisation), so the stake is direct")

OPERATORS = [
    # ------------------------------------------------------------------ Argentina: Personal
    dict(region=LA, country='Argentina', operator_name='Personal', sample_status='main',
         name_note=('Telecom Argentina S.A. (brand Personal). Same company as the parent of the Movistar AR row (TMA, 99.999625% since 24 '
                    "Feb 2025); Telecom and Telefónica have worked 'como una única organización' since 1 Dec 2025, legal merger pending, "
                    'separate rows kept (Prof. Shen, 2026-12-09; census08)'),
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('Telecom Argentina', 'Telecom Argentina S.A. is the operator itself (Personal brand; also owns Movistar AR and Personal Paraguay); controlled by private holders; the 1 Dec 2025 integration with Movistar AR is an operational one [coded_batch_census08]'),
         share=V(33.8, ANC_AR,
                 "Autoridad Nacional de la Competencia (Argentina), decision on Telecom's acquisition of Telefónica: 'AMX (Claro, 41.8%), "
                 "Telecom (Personal, 33.8%) and Telefónica (Movistar, 24.4%)' (verified via WebFetch, same page as census08 Movistar AR). "
                 "Measure and period not stated (before Feb 2025); year left blank. No ENACOM operator split found", None),
         share_source='regulator',
         launch=V(2023, RCR_PERS,
                  "RCR Wireless (4 Dec 2023): Telecom Argentina 'recently activated its first 5G antennas using the 3.5 GHz band' and "
                  "'more than one million of its customers have phones suitable to take advantage of 5G SA technology' (verified via "
                  "WebFetch). The exact day is not on the page (cached BNamericas answer, not readable, says 1 Dec 2023). Census row's "
                  "Jan 2021 (DSS) has no customer-launch source read"),
         ran5=[R('Huawei', 'not_disclosed', EL_LITORAL_PERS,
                 "El Litoral (7 Feb 2021, from Telecom's release): 'los primeros cinco sitios móviles en la ciudad de Buenos Aires con tecnología Huawei' "
                 "(verified; DSS on the 4G network). Only the first five sites: no share wording, no later split read [vendV1]"),
               R('Nokia', 'not_disclosed', EL_LITORAL_PERS,
                 "El Litoral (7 Feb 2021): 'cinco sitios con tecnología Nokia en la ciudad de Rosario' (verified); same page; DPL News (8 Feb 2021): 'el operador usó "
                 "infraestructura de Huawei y de Nokia, e implementó Dynamic Spectrum Sharing (DSS)' (verified). No share wording [vendV1]")],
         ran5_note=("vendV1 2026-12-11: Huawei and Nokia are the vendors of the first ten 5G (DSS) sites, Feb 2021; no source read gives the vendor of the later "
                    "240+ DSS or the SA antennas (RCR 5 Jan 2024 names none). Telecom's 20-F lists Huawei, ZTE and Nokia only as 'major suppliers of "
                    "PP&E' (cached answer, sec.gov refuses our fetches), without equipment type or share"),
         ran4=[], ran4_note='no 4G RAN vendor named with a generation or share in any page read',
         gov=[G('Argentina', 'ANSES – Fondo de Garantía de Sustentabilidad (FGS)', 'pension_fund', 11.42, 'Telecom Argentina S.A.',
                'direct', '2025-12-31', TECO_IAR25, FGS_NOTE, link_url=DEC_897, board_seat='yes', pension_rule='gov_appoints_board')],
         gov_note=("Telecom Argentina's controlling holders (Fintech Telecom LLC, Voting Trust) are private; ANSES-FGS is the only state holder "
                   "found. Telefónica (SEPI, PIF) is not in the chain"),
         gov_dropped=[],
         core=V('Nokia', TP_NOKIA,
                "Telecompaper (30 Jan; year not on the page, 2026 per the cached BNamericas 29 Jan 2026 item): Telecom Argentina is "
                "'adopting Nokia equipment for its 5G mobile core network' as part of a multi-vendor strategy; the first nodes are integrated "
                "and traffic migration has started in Buenos Aires, Mar del Plata, Tucuman, Rosario and Cordoba (verified via WebFetch). "
                "No core functions listed and the other core vendor(s) are not named, so Nokia is one of several"),
         first_contract=ND("Nokia's 2018 5G trial with Telecom Personal appears only in a cached Budde/EIN Presswire answer (not read); a trial is not a supply contract"),
         vendor_operates=ND_OP),
    # ------------------------------------------------------------------ Bolivia: Entel
    dict(region=LA, country='Bolivia', operator_name='Entel', sample_status='main',
         name_note='Empresa Nacional de Telecomunicaciones S.A. (ENTEL S.A.), state-owned since the 1 May 2008 nationalisation',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', "controlled by the Bolivian state (majority shareholder per DPL News, 26 Nov 2025), not a telecom group; unrelated to Entel Chile"),
         share=V(54.0, DPL_ATT,
                 "DPL News (3 Jan 2024): 'Entel lidera el mercado de telefonía móvil en Bolivia con una participación de 54%', ATT report, "
                 "end of 2023 (verified via WebFetch; originally Santa Cruz Económico). Regulator figure republished by trade press; the ATT "
                 "bulletins read (1S 2025, annual 2024) carry no operator split. Newer ATT split not found", 2023),
         share_source='regulator',
         launch=V(2025, DPL_PRO,
                  "DPL News (16 Jul 2025): Entel 'Paquetes PRO' 'permite a los usuarios acceder por 30 días las Zonas de Experiencia 5G', "
                  "5G only in those zones on band n78 for Android devices (verified via WebFetch). Paying customers could first use 5G "
                  "from this date, in limited zones; 5G Entel data packages followed in Nov 2025 (DPL News 3 Nov 2025: '101 radiobases 5G'). "
                  "Matches the census row's Jul 2025"),
         ran5=[], ran5_note=("vendV1 2026-12-11: DPL 17 Oct 2025 and Telesemana 11 Jul 2025 (read) also name no vendor; Los Tiempos 26 Sep 2019 says only first tests had 'soporte técnico de Huawei'. no 5G RAN vendor named in any page read (DPL 3 Nov 2025 names none; Huawei's Sep 2019 trial appears only in "
                             "Wikipedia-based cached answers, which are not cited)"),
         ran4=[], ran4_note='no 4G RAN vendor named in a citable source',
         gov=[G('Bolivia', 'Bolivian state (Ministerio de Obras Públicas, Servicios y Vivienda)', 'government_ministry', None, 'Empresa Nacional de Telecomunicaciones S.A. (ENTEL S.A.)',
                'direct', '2025-11-26', DPL_DIR,
                "DPL News (26 Nov 2025): the Minister of Public Works, Services and Housing took part in the board appointment "
                "'en representación del Estado Plurinacional de Bolivia' as 'accionista mayoritario de Entel S.A.' (verified via WebFetch); the "
                "page gives no percentage. Cached searches say 'about 97%' held by the Ministry since the 2008 nationalisation (Wikipedia/PowerTec, "
                "not cited), so the percentage is left None. DPL News 2 May 2024: 'El 1 de mayo de 2008, se concretó la nacionalización de Entel' (verified)",
                link_url=DPL_DIR)],
         gov_dropped=[],
         gov_note='Percentage not stated on any citable page read; follow-up: Entel memoria anual or Decreto Supremo 29544 text',
         core=ND('no 5G core or NSA EPC vendor named in any page read'),
         first_contract=ND('no dated 5G vendor contract found'),
         vendor_operates=ND_OP),
    # ------------------------------------------------------------------ Chile: Entel
    dict(region=LA, country='Chile', operator_name='Entel', sample_status='main',
         name_note='Entel Chile (Empresa Nacional de Telecomunicaciones S.A., Almendral group)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('Entel', "Entel group's home operator (Entel Chile, Entel Perú); Almendral S.A. 54.86% of Entel S.A., private family groups [coded_batch_census02]"),
         share=V(34.2, SUBTEL_MAR26,
                 "Subtel, Informe del Sector Telecomunicaciones marzo 2026, p.28 'Telefonía Móvil - Abonados por Empresa y Participación "
                 "de Mercado': Entel 34.2% at Mar 2026 (32.9% Mar 2025); Movistar 23.1, Claro-VTR 21.3, WOM 20.5, Virgin 0.2, others 0.7 "
                 "(verified in saved PDF text; row order as read by census04/08 from the rendered page). Same table as census04 Claro", 2026),
         share_source='regulator',
         launch=V(2021, ENT_PR,
                  "Entel press release (16 Dec 2021): 'Entel activates first stage of its 5G network and kicks off the commercial offer of "
                  "services with this technology in the country', 33 communes in the Metropolitan Region, about 47,500 5G-enabled terminals "
                  "(verified via WebFetch). Matches the census row's Dec 2021"),
         ran5=[R('Ericsson', 'not_disclosed', ERI_ENT21,
                 "Ericsson (30 Jun 2021): 'Entel Chile selects Ericsson as supplier for 5G RAN nationwide', Ericsson 'will provide the 5G RAN "
                 "(Radio Access Networks) across all the country until 2023' (verified via WebFetch); the page does not say 'sole' or 'all' "
                 "of the vendors, so the share is not_disclosed (a cached BNamericas 'sole 5G supplier' was not read)")],
         ran5_note='no other 5G RAN supplier named in any page read',
         ran4=[R('Ericsson', 'not_disclosed', ERI_ENT21,
                 "Same Ericsson release: 'The agreement includes the continuous development of the 4G network, improving coverage and capacity "
                 "over the next three years' (verified); no share wording")],
         gov=[], gov_note=("Almendral S.A. holds 54.86% of Entel S.A. (31 Dec 2025) and is controlled by private family groups; AFPs hold 17.56% "
                           "in aggregate; no state holder named: figures reused from census02's Entel Perú row (same parent), not re-read. "
                           "Entel's governance page read on 2026-12-11 carries no ownership text"),
         gov_dropped=['Norges Bank Investment Management 2.45% of Empresa Nacional de Telecomunicaciones S.A. and 1.39% of Almendral S.A. '
                      '(2025-12-31; board seat not checked) [census02]'],
         core=V('Ericsson', ERI_BLOG,
                "Ericsson blog (4 Nov 2021, '5G journey in Chile'): the 5G zone uses 'Ericsson 5G Radio ... processing in Ericsson 5G Non "
                "Stand Alone Core in ENTEL Data Centers of Chile' (verified via WebFetch): an NSA core, no functions listed"),
         first_contract=V('2021-06-30', ERI_ENT21,
                          "Ericsson release dated 30 Jun 2021 (page metadata says published 9 Jul 2021): three-year 5G RAN supply agreement "
                          "(verified). The 2017 Ericsson vEPC deal is a 4G core evolution, not coded as the first 5G contract"),
         vendor_operates=ND_OP),
    # ------------------------------------------------------------------ Chile: WOM
    dict(region=LA, country='Chile', operator_name='WOM', sample_status='main',
         name_note='WOM S.A. / WOM Mobile SpA (WOM Chile Holdco SpA group, post-Chapter 11 restructuring)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', "controlled since the restructuring by an ad hoc creditor group (funds managed by Amundi, BlackRock, Man GLG, Moneda) per WOM's Mar 2026 SGX statements (cached answer; the page refused our fetch); financial owners, not a telecom group; WOM operates only in Chile"),
         share=V(20.5, SUBTEL_MAR26,
                 "Subtel, Informe del Sector Telecomunicaciones marzo 2026, p.28: WOM 20.5% at Mar 2026 (20.0% Mar 2025); Entel 34.2, Movistar "
                 "23.1, Claro-VTR 21.3, Virgin 0.2, others 0.7 (verified in saved PDF text; same table as census04 Claro)", 2026),
         share_source='regulator',
         launch=V(2022, WOM_DT,
                  "Developing Telecoms (25 Mar 2022): WOM launches commercial 5G, 'debuting the service across a limited area in January this "
                  "year' (verified via WebFetch). Census row's Mar 2022 is the broader launch; cached sources say Dec 2021 activation. Year 2022 either way for paying use"),
         ran5=[], ran5_note=("vendV1 2026-12-11: two more searches (DPL, DF, DCD, Subtel results): WOM said no supplier decision; Huawei/Nokia/Ericsson appear only as trials or speculation. no 5G RAN vendor named in a readable source (Developing Telecoms names device makers only; Mar 2021 reports of "
                             "Huawei as likely are speculation)"),
         ran4=[], ran4_note='no 4G RAN vendor named with a share in a citable source',
         gov=[], gov_note=("WOM Chile Holdco SpA holds 99.99999976% of WOM Mobile SpA and is controlled via WOM Cayman Ltd. by an ad hoc creditor "
                           "group (Amundi, BlackRock, Man GLG, Moneda) per WOM's Mar 2026 SGX statements (cached answer; fetch refused 403); "
                           "no state holder named"),
         gov_dropped=[],
         core=ND('no 5G core or NSA EPC vendor named in any page read'),
         first_contract=ND('no dated 5G vendor contract found (WOM said in Apr 2021 it was still negotiating suppliers: cached InvestChile item)'),
         vendor_operates=ND_OP),
]
