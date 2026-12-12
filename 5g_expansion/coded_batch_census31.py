"""Coder coding of second-half census batch census31 (Colombia: DirecTV; Ecuador: CNT; Venezuela: Digitel; 3 operators),
coded on 2026-12-11 under Prof. Shen's schema (schema.py) and the Stage 3 brief. Values come only from pages read at coding time.
Per-fact log: 5g_expansion/verify_2026-12-11_census31.csv.

Batch notes:
- DirecTV (Colombia): fixed-wireless only. Launch 2020 (tavilatam.com, 7 Sep 2020: 'has begun to provide fixed wireless 5G Internet in
  some neighborhoods of Bogota'; 'made available in Kennedy last week'). Ericsson, Gemtek and Qualcomm 'have cooperated with the DTH
  provider in this project' but the page does not say they supplied RAN or core, so ran5 and core are empty/ND. Share ND: no regulator
  mobile or FWA share found (CRC's only DirecTV figure is a 2012 fixed-connections share); the Aug 2025 MVNO on Tigo's 4G/5G network
  (Telecompaper, 28 Aug 2025) is a separate mobile service and not the 5G FWA row. Owner Grupo Werthein (Telecompaper), private family
  conglomerate: independent, no state holder (no Colombian state holder in any page read).
- CNT (Ecuador): state enterprise, 100% held by MINTEL for the State (EUI Digital Trade database, Decree 218). Share 17.68% computed
  within one ARCOTEL table (Dec 2025 'Participacion' sheet, same table as census04 Claro Ecuador 52.66%; counts in note, subs filled).
  Launch 2025 (8 Oct 2025, Mobile World Live). RAN: Nokia (Telecompaper 30 Oct 2025, AirScale), Huawei (named as a 5G rollout vendor by
  CNT's CEO, Convergencia Latina 19 May 2026; Huawei 4G 2013), all not_disclosed shares. Core Huawei NSA nationwide + small Nokia core in
  Guayaquil per an academic paper (Incodtrin2022); undated for 5G, flagged in the note. First contract: Nokia, 1 Mar 2021.
- Digitel (Venezuela): fixed-wireless only; own network. Share 37.76% is Digitel's own statement citing CONATEL (company_reported; CONATEL's
  IV-2025 report shows only a chart, not read). Launch 2025 (Digitel release 20 Jun 2025: 5G FWA in Barinas and Nueva Esparta; Telecompaper
  16 Jun 2025). No RAN vendor named. Core Ericsson ('entire central core' per Ultimas Noticias, 4 Dec 2026), architecture not stated.
  Owner not read from a citable page (Telvenco/Cisneros only in cached answers): independent, gov empty, flagged. Movistar VE and Movilnet
  (state-owned CANTV group) are not coded in any earlier batch, so there is no Venezuelan precedent to reuse.
"""
from schema import G, ND, R, V, register

CODED_AT = '2026-12-11'
RETROFIT_AT = '2026-12-11'   # parent_group resolution (parentA); vendV1: core searched again, still ND (note only)

LA = 'Latin America & Caribbean'
ND_OP = ND('no source read states that an equipment vendor operates or manages the mobile network')

ARCOTEL_DIC25 = 'https://www.arcotel.gob.ec/wp-content/uploads/2026/02/1.1.1-Lineas-activas-por-servicio_y_Densidad_diciembre_2025.xlsx'
TAVILA = 'https://tavilatam.com/en/colombia-directv-launches-5g-internet-in-bogota-to-supplement-its-satellite-tv-service/'
TP_DTV = 'https://www.telecompaper.com/news/directv-colombia-officially-launches-mvno--1546399'
MWL_CNT = 'https://www.mobileworldlive.com/spanish/cnt-enciende-la-primera-red-5g-de-ecuador-antes-que-las-operadoras-privadas/'
MWL_NOKIA = 'https://www.mobileworldlive.com/nokia/nokia-pushes-5g-into-ecuador/'
TP_CNT_NOKIA = 'https://www.telecompaper.com/news/ecuadors-cnt-selects-nokia-for-5g-launch--1552621'
CL_CNT = 'https://www.convergencialatina.com/News-Detail/374030-13-26-CNT_Ecuador_turns_profitable_accelerates_growth_in_5G_and_fiber'
TP_CNT_HW = 'https://www.telecompaper.com/news/cnt-picks-huawei-for-4g-network-deployment-in-ecuador--914103'
DTI_CNT = 'https://dti.eui.eu/database/page/2/?country=EC&country2&chapter&enablingOrRestrictions=ER&v=2'
EASY = 'https://easychair.org/publications/download/WJ2k'
DIG_PR = 'https://www.digitel.com.ve/la-corporacion/sala-de-prensa/digitel-lanza-el-primer-servicio-5g-en-venezuela-con-su-nueva-solucion-de-internet-fijo-inalambrico'
DIG_MKT = 'https://www.digitel.com.ve/la-corporacion/sala-de-prensa/digitel-responde-a-las-necesidades-del-mercado-venezolano'
TP_DIG = 'https://www.telecompaper.com/news/digitel-venezuela-activates-first-5g-service-with-fwa-offer-on-35-ghz-band--1539516'
UN_DIG = 'https://en.ultimasnoticias.com.ve/technology/Digitel-projects-an-investment-of-$200-million-by-2027-to-accelerate-its-5G-rollout-in-Venezuela/'

register(domains={
    'government': ['arcotel.gob.ec'],
    'company': ['digitel.com.ve'],
    'news': ['tavilatam.com', 'telecompaper.com', 'mobileworldlive.com', 'convergencialatina.com', 'ultimasnoticias.com.ve'],
    'research_industry_group': ['dti.eui.eu', 'easychair.org'],
})

OPERATORS = [
    # ------------------------------------------------------------------ Colombia: DirecTV
    dict(region=LA, country='Colombia', operator_name='DirecTV', sample_status='main', sample_status_note='fixed-wireless only',
         name_note='DIRECTV Colombia Ltda. (Grupo Werthein; mobile MVNO on Tigo since Aug 2025 is a separate service)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network (5G FWA)',
         parent_group=('independent', "owned by Argentine holding company Grupo Werthein (Telecompaper, 28 Aug 2025), a family conglomerate, not a telecom group"),
         share=ND('no regulator or company-stated share of 5G FWA or mobile customers found; CRC publishes only a 2012 DirecTV fixed-connection share (1.02%), not a current one'),
         launch=V(2020, TAVILA,
                  "tavilatam.com (7 Sep 2020): DirecTV 'has begun to provide fixed wireless 5G Internet in some neighborhoods of Bogota'; "
                  "'The brand new 5G service was made available in Kennedy last week' (verified via WebFetch). Matches the census row's Sep 2020"),
         ran5=[], ran5_note=("Ericsson, Gemtek and Qualcomm Technologies 'have cooperated with the DTH provider in this project' "
                             "(tavilatam.com, verified), but the page does not say what each supplied, so no RAN row is coded"),
         ran4=[], ran4_note='no 4G RAN vendor named; DirecTV owns no mobile 4G network (the MVNO uses Tigo)',
         gov=[], gov_note=("Grupo Werthein is a private family group; no Colombian or other state holder named in any page read "
                           "(old SEC filings in cached answers list none)"),
         gov_dropped=[],
         core=ND("no 5G core vendor named; the source calls it 'the first standalone 5G network in the region' (DirecTV executive) without naming a vendor"),
         first_contract=ND('no dated 5G vendor contract found'),
         vendor_operates=ND_OP),
    # ------------------------------------------------------------------ Ecuador: CNT
    dict(region=LA, country='Ecuador', operator_name='CNT', sample_status='main',
         name_note='Corporacion Nacional de Telecomunicaciones CNT EP, state enterprise (empresa publica)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', "state enterprise held 100% by the Ecuadorian State via MINTEL (EUI Digital Trade database); not a telecom group"),
         share=V(17.68, ARCOTEL_DIC25,
                 "computed within one ARCOTEL table: 'Lineas activas por servicio y Densidad', corte diciembre 2025 (published Jan 2026), sheet "
                 "'Participacion': CNT 3,240,171 of 18,327,940 total active lines (CONECEL 9,651,370; OTECEL 5,436,399) = 17.68% (verified in the "
                 "downloaded xlsx; same table and method as census04 Claro Ecuador 52.66%). ARCOTEL's own monthly report gives 17.7% (cached, not read)", 2025),
         share_source='regulator',
         subs=V(3240171, ARCOTEL_DIC25, "ARCOTEL, Dec 2025: CNT active lines on the advanced mobile service (all lines in the 'Participacion' sheet)", '2025-12'),
         launch=V(2025, MWL_CNT,
                  "Mobile World Live (Spanish): CNT 'presento y encendio oficialmente este miercoles 8 de octubre la primera red 5G comercial del pais' "
                  "(8 Oct 2025; verified via WebFetch). Census row notes the same date; the pre-commercial Apr 2021 NSA sites are not a paid launch"),
         ran5=[R('Nokia', 'not_disclosed', TP_CNT_NOKIA,
                 "Telecompaper (30 Oct 2025): 'Nokia will deploy equipment from its AirScale Radio Access Network (RAN) portfolio' (verified); "
                 "Mobile World Live (1 Mar 2021): 'Nokia will deploy its AirScale products to provide 5G', first NSA sites in Guayaquil and Manta, 500 sites upgraded to 5G (verified). No sole-supplier wording"),
              R('Huawei', 'not_disclosed', CL_CNT,
                "Convergencia Latina (19 May 2026): CNT's CEO Spina 'credits Nokia and Huawei for the rollout' of 5G (verified via WebFetch; "
                "no share wording)")],
         ran5_note='both suppliers named without shares; no other 5G RAN vendor named',
         ran4=[R('Huawei', 'not_disclosed', TP_CNT_HW,
                 "Telecompaper (16 May 2013): 'Ecuadorian state-owned operator CNT has selected Huawei for the deployment of its 4G network' "
                 "(teaser read via WebFetch); no share wording. Nokia's Mar 2021 deal also modernises 3G and LTE infrastructure in six provinces (Mobile World Live)")],
         gov=[G('Ecuador', 'Ministry of Telecommunications and the Information Society (MINTEL), for the State', 'government_ministry', 100.0,
                'Corporacion Nacional de Telecomunicaciones CNT EP', 'direct', '2026-12-11', DTI_CNT,
                "EUI Digital Trade Integration database: CNT 'is fully owned by the Ecuadorian Government', 'was created by Executive Decree No. 218', "
                "and 'the Ministry of Telecommunications and the Information Society, representing the State, is the sole shareholder' (verified via WebFetch; "
                "page undated). Mobile World Live (Oct 2025) calls CNT 'la empresa publica de telecomunicaciones ecuatoriana'; Convergencia Latina (May 2026): state-owned operator",
                link_url=DTI_CNT)],
         gov_dropped=[],
         core=ND("vendV1 2026-12-11: Nokia/CNT release (30 Oct 2025, saved) names RAN only, no core; coordinator 2026-12-11: trial-network evidence only, so not coded (Telecom Egypt census26 precedent). Evidence: "
                "Incodtrin2022 conference paper (Kalpa Publications vol. 15, 2023, p.5, saved PDF): 'CNT has a NSA core with Huawei at national "
                "level and it also has a small core with Nokia in Guayaquil' (verified). Academic paper describing the 2019-2021 trial network, "
                "undated for the Oct 2025 commercial launch and no functions listed; Nokia's small core is the secondary vendor"),
         first_contract=V('2021-03-01', MWL_NOKIA,
                          "Mobile World Live, 1 Mar 2021: Nokia agreement with CNT to modernise 3G/LTE in six provinces, upgrade 500 sites to 5G and deploy Ecuador's "
                          "first NSA 5G sites (verified). Date is the report's; Nokia's own release (26 Feb 2021 per a cached answer) returned 403. Huawei's 2019 trial is not a contract"),
         vendor_operates=ND_OP),
    # ------------------------------------------------------------------ Venezuela: Digitel
    dict(region=LA, country='Venezuela', operator_name='Digitel', sample_status='main', sample_status_note='fixed-wireless only',
         name_note='Corporacion Digitel, C.A.',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network (5G FWA)',
         parent_group=('not_yet_collected', "parentA 2026-12-11: Convergencia Latina (19 May 2006) Telvenco 'property of Cisneros' bought Digitel; Telecompaper (31 Aug 2009) Ricardo Fernandez acquired it from Cisneros; no current page read, so unsettled; ownership (Telvenco, Cisneros) is only in cached answers, not read from a citable page (coordinator 2026-12-11: brief's not_yet_collected)"),
         share=V(37.76, DIG_MKT,
                 "Digitel press release (18 Dec 2025): 'segun cifras oficiales de Conatel, capturamos el 85% del crecimiento neto' and 'alcanzando "
                 "el 37,76% del mercado' (verified via WebFetch). Company-stated, citing CONATEL; CONATEL's IV-2025 report shows only a chart "
                 "(not read), so no regulator figure. Period: calendar year 2025", 2025),
         share_source='company_reported',
         subs=V(9000000, DIG_MKT, "Digitel press release (18 Dec 2025): 'alcanzo 9 millones de usuarios activos' (year-end 2025; activity definition not stated)", '2025-12'),
         launch=V(2025, DIG_PR,
                  "Digitel release (20 Jun 2025): 'el lanzamiento de su servicio de Internet Fijo Inalambrico 5G o FWA', first markets Barinas and "
                  "Nueva Esparta (verified via WebFetch); Telecompaper 16 Jun 2025: FWA on the 3.5 GHz band (verified). No mobile 5G announced on the page. Matches the census row's 20 Jun 2025"),
         ran5=[], ran5_note='no 5G RAN vendor named on the Digitel release or Telecompaper (both read)',
         ran4=[], ran4_note='no 4G RAN vendor named in a citable source (Ericsson 4G overhaul 2019 appears only in cached answers)',
         gov=[], gov_note="no state holder found; no citable ownership page read (Telvenco/Cisneros ownership only in cached answers; a 2005-07 BANDES stake belongs to CANTV, not Digitel)",
         gov_dropped=[],
         core=V('Ericsson', UN_DIG,
                "Ultimas Noticias (4 Dec 2026 per page): Digitel's 'entire central core' and billing systems run on Ericsson technology (verified via "
                "WebFetch). Architecture (5G SA core or NSA EPC) and functions not stated; coded as the core serving the 5G FWA"),
         first_contract=ND('no dated 5G vendor contract found (Optiva Sep 2025 is a BSS renewal, not network)'),
         vendor_operates=ND_OP),
]
