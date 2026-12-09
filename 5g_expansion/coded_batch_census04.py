"""Researcher coding of second-half census batch census04 (América Móvil: Claro in Argentina, Chile, Colombia, Guatemala, Peru,
Puerto Rico, Costa Rica, Paraguay, Ecuador, and Telcel in Mexico; A1 Telekom Austria: A1 Serbia and A1 Slovenia; 12 operators),
coded in-session on 2026-12-08 from the cached Stage 3 searches (cen|share, cen|ran, cen|core, cen|gov keys in
data/5g_expansion_searches.jsonl) under Prof. Shen's schema (schema.py) and the Stage 3 brief (stage3_coding_brief.md). Values
come only from the cited page, read at coding time; anything a page didn't state is not_disclosed. The per-fact log is
5g_expansion/verify_2026-12-08_census04.csv (copies of fetched PDFs and spreadsheets in data/5g_direct/census04/).
Not cited at all: Wikipedia, personal LinkedIn profiles, Scribd, aggregators (Statista, Powertec, wirescreen, knowledge-sourcing,
cellmapper/reddit). Hosts that refused our fetches (bnamericas, ericsson.com, nokia.com newsroom, telecoms.com, tiinside,
analysysmason, library.oapen.org bot wall) are logged unverifiable and nothing is coded from them.

Batch notes:
- Shares are regulator figures except Argentina (the competition authority's June 2026 decision; ENACOM publishes no operator
  split that we found): Subtel (Chile, subscribers Mar 2026), CRC (Colombia, accesses Dec 2024), IFT (Mexico, Q2 2024 share in
  its 2025 plans-and-tariffs report; the Mar 2025 line count is in subs), OSIPTEL (Peru, same release as census02 Entel), SUTEL
  (Costa Rica, 2025), CONATEL (Paraguay, 2024), ARCOTEL (Ecuador, computed within one table: 9,651,370 / 18,327,940), RATEL
  (Serbia, Q2 2026, read from the rendered chart) and AKOS (Slovenia, end 2025). Guatemala (SIT figures only via bnamericas)
  and Puerto Rico (NET publishes no operator split; América Móvil reports Puerto Rico only inside 'Caribbean') are not_disclosed.
- Launch years. Peru 2021: Claro's first commercial 5G was a priced 5G fixed-wireless plan in Lima (Mar 2021) on its own 3.5 GHz
  spectrum, as for census02 Entel; the 'activation of its 5G network' on 18 Dec 2025 after the new spectrum assignment is in the
  note only. Argentina 2025 (FLAGGED): no 5G before the Aug 2024 Nokia deal (TeleSemana); the first dated commercial 5G service
  read is the Nov 2025 FWA launch 'in areas where the company has already deployed 5G' (SAMENA); the mobile start date is not
  dated by any readable source (Analysys Mason, unverifiable, gives 2025). Chile ND: Subtel's provisional authorisation (Apr 2023)
  was not a launch; La Tercera (2023) says ClaroVTR had no 5G yet, and in Jan 2025 Claro was still 'laying the bases' for 5G; the
  census row's 'Apr 2023' (Wikipedia list) is the authorisation date. Puerto Rico ND: 5G covered 77 municipalities by Nov 2023
  (DPL News), but no source dates the first commercial service. Mexico 2022: Telcel's own release (22 Feb 2022) announces 'la
  puesta en operación' of 'la primera [red 5G] comercialmente disponible en México'. Ecuador 2025: El Universo dates the start of
  service to 3 Dec 2025 (the census row's date confirmed).
- América Móvil rows reuse the batch 4 (Claro Dominicana) and batch 7 (Claro Brasil) parent finding: no state holder of 5% or
  more in América Móvil; Norges Bank 0.07% in gov_dropped. América Móvil's equity in each subsidiary is from its Feb 2026 6-K
  subsidiary table (Dec 2025): 100.0% except Colombia 99.4% and Guatemala 99.3%. Chile: the table shows 100.0% (the cached search
  says América Móvil bought Liberty Latin America's remaining ClaroVTR interest on 28 Jul 2025).
- A1 Serbia and A1 Slovenia reuse the core-panel ÖBAG row (28.42% of Telekom Austria AG, 31 Dec 2025, A1 annual financial report
  2025; coded_batch_core4/core7/core8), with the chain from the A1 group structure chart (June 2026).
- Vendors: Nokia is coded where a readable source names it (Argentina sole 5G supplier; Colombia RAN and 5G Core; Paraguay RAN;
  Serbia and Slovenia RAN and packet core). Telcel: Ericsson in the north and Huawei in the south (Light Reading), coded 'some'
  each (a regional split). Alcatel-Lucent (Puerto Rico LTE, 2012) and Nokia Siemens Networks (Chile LTE, 2013) are coded as
  Nokia. Claro Peru's Huawei link is a 5G-Advanced trial only (not coded); the Huawei FWA and Costa Rica Ericsson/Huawei claims
  are bnamericas-only (unverifiable).

Follow-up retrofit, 2026-12-09 (coordinator's Stage 3 follow-up searches, cen|fu-* keys; rows appended to
verify_2026-12-08_census04.csv; CODED_AT unchanged). No coded value changed:
- Puerto Rico launch stays ND. The follow-up answer's 'December 2019' (BNamericas only, refuses our fetches) is contradicted by
  DPL News: on 31 Dec 2019 it reports T-Mobile as the first to switch on 5G in Puerto Rico and Claro only with 5G demonstrations
  (Nov 2018); on 29 Jul 2020 Claro's president expected its 5G 'para el cuarto trimestre del 2020 o en el primero del 2021'. By
  25 Jun 2021 (TeleSemana) Claro had doubled its 5G capacity and coverage with 860 antennas. So the launch was between Aug 2020
  and Jun 2021, year not established.
- Argentina (launch 2025, flagged) and Chile (launch ND): the answers give no new readable source (Analysys Mason refuses our
  fetches); unchanged.
- Guatemala share stays ND: sit.gob.gt returned 403 to our fetches again; the answer itself found no operator figures.
"""
from schema import G, ND, R, V, register

CODED_AT = '2026-12-08'

register(
    domains={
        'government': ['argentina.gob.ar', 'subtel.gob.cl', 'crcom.gov.co', 'ift.org.mx', 'osiptel.gob.pe', 'sutel.go.cr',
                       'conatel.gov.py', 'arcotel.gob.ec', 'ratel.rs', 'digital-strategy.ec.europa.eu', 'akos-rs.si'],
        'company': ['telcel.com', 'claro.cr', 'claro.com.pe', 'a1.com', 'newsroom.a1.com'],
        'news': ['telesemana.com', 'telecomtv.com', 'lightreading.com', 'thefastmode.com', 'telecompaper.com', 'dplnews.com',
                 'developingtelecoms.com', 'eluniverso.com', 'pipelinepub.com'],
        'research_industry_group': ['samenacouncil.org'],
    },
)

# América Móvil parent (batch 4 Claro Dominicana, batch 7 Claro Brasil)
AMX_6K = 'https://www.sec.gov/Archives/edgar/data/1129137/000114036126005056/ef20065498_6k.htm'
AMX_DROPPED = ['Norges Bank Investment Management 0.07% of America Movil (2025-12-31; board seat not checked)']


def amx_note(pct, extra=''):
    return (f"América Móvil holds {pct}% (6-K subsidiaries table, Dec 2025: {AMX_6K}); its >5% holders are the Slim family "
            "vehicles (private), as for the batch 4 Claro Dominicana and batch 7 Claro Brasil rows; no state holder found" + extra)


# A1 Telekom Austria parent (core4/core7/core8)
A1_AR = 'https://a1.com/wp-content/uploads/sites/6/2026/03/A1-Telekom-Austria-Group-Annual-financial-report-2025.pdf'
A1_STRUCT = 'https://a1.com/wp-content/uploads/sites/6/2026/07/Group_Structure_062026_without_CC__.pdf'
A1_NEWS_2021 = ('https://newsroom.a1.com/news-a1-telekom-austria-group-chooses-nokia-and-ericsson-as-network-suppliers-for-5g-'
                'rollout-in-selected-markets?id=138619&menueid=14594&l=english')
A1_NOKIA_QUOTE = "A1 Group (20 Aug 2021): 'in Serbia and Slovenia Nokia is responsible for both radio and packt core network' (verified)"
NOKIA_PIPELINE = 'https://www.pipelinepub.com/news/13388'


def obag_gov(chain, parent_pct=None):
    return [G('Austria', 'Österreichische Beteiligungs AG (ÖBAG)', 'state_holding_company', 28.42, 'Telekom Austria AG', 'via_parent',
              '2025-12-31', A1_AR, 'held for the Republic of Austria; América Móvil B.V. holds 60.94% (same row as the core-panel A1 '
              'operators, coded_batch_core4/core7/core8)', parent_pct=parent_pct, chain=chain)]


# Sources
ANC_AR = 'https://www.argentina.gob.ar/autoridaddecompetencia/anc-has-imposed-conditions-telecoms-acquisition-telefonica-safeguard'
TTV_AR = 'https://www.telecomtv.com/content/5g/nokia-selected-by-claro-argentina-for-5g-network-deployment-51121/'
SUBTEL_MAR26 = 'https://www.subtel.gob.cl/wp-content/uploads/2026/05/Informe-del-Sector-Telecomunicaciones-Mar26-1-1.pdf'
CRC_COMP = ('https://www.crcom.gov.co/system/files/Proyectos%20Comentarios/2000-41-7-16/Propuestas/'
            'documento-soporte-analisis-condiciones-competencia-mercado-relevante-servicios-moviles-ok.pdf')
CRC_5G = ('https://www.crcom.gov.co/system/files/Biblioteca%20Virtual/Estudio%20de%20tendencias%20en%20el%20desarrollo%20de%20'
          'redes%20m%C3%B3viles%205G/Estudio-tendencias-desarrollo-redes-moviles-5G.pdf')
FASTMODE_CO = 'https://www.thefastmode.com/technology-solutions/36222-claro-collaborates-with-nokia-to-establish-the-biggest-5g-network-in-colombia'
IFT_COMP25 = 'https://www.ift.org.mx/sites/default/files/contenidogeneral/usuarios-y-audiencias/reportedeinformacioncomparablemoviles2025.pdf'
IFT_PRELIM_1T25 = 'https://www.ift.org.mx/sites/default/files/contenidogeneral/estadisticas/actualizaciondelreporteinformacionpreliminar1t2025.pdf'
LR_TELCEL = 'https://www.lightreading.com/5g/america-movil-launches-5g-in-mexico/d/d-id/775515'
OSIPTEL_Q1 = ('https://www.osiptel.gob.pe/portal-del-usuario/noticias/mercado-peruano-alcanzo-los-39-4-millones-de-lineas-moviles-'
              'al-cierre-del-primer-trimestre-de-2026')
CLARO_PE_0426 = 'https://www.claro.com.pe/portal/pe/recursos_contenido/pdf/NP-Claro-acelera-crecimiento-5G-070426.pdf'
SUTEL_25 = 'https://www.sutel.go.cr/sites/default/files/informeestadisticas2026julio2026.pdf'
CONATEL_PY = 'https://www.conatel.gov.py/wp-content/uploads/2025/12/InformedeTelefoniaeInternetMovil2019-2024.pdf'
DEVTEL_PY = 'https://developingtelecoms.com/telecom-technology/wireless-networks/19525-5g-now-its-the-turn-of-claro-paraguay.html'
ARCOTEL_DIC25 = 'https://www.arcotel.gob.ec/wp-content/uploads/2026/02/1.1.1-Lineas-activas-por-servicio_y_Densidad_diciembre_2025.xlsx'
RATEL_Q2_26 = 'https://www.ratel.rs/storage/upload/2026/09/Q2-2026-(1).pdf'
AKOS_OI26 = ('https://www.akos-rs.si/fileadmin/user_upload/dokumenti/Raziskave__analize__porocila_in_statistika/Elektronske_komunikacije/'
             'Nacionalno_porocilo_o_odprtem_internetu_2026_-_dokument_za_objavo_eng_korigiran.pdf')

LA = 'Latin America & Caribbean'
CEE = 'Central Asia & Eastern Europe'

OPERATORS = [
    # ------------------------------------------------------------------ Argentina
    dict(region=LA, country='Argentina', operator_name='Claro', name_note='AMX Argentina S.A. (Claro Argentina), América Móvil',
         share=V(41.8, ANC_AR,
                 "Autoridad Nacional de la Competencia, decision on Telecom's acquisition of Telefónica (June 2026): 'Prior to the "
                 "transaction, the domestic market had three players: AMX (Claro, 41.8%), Telecom (Personal, 33.8%) and Telefónica "
                 "(Movistar, 24.4%)' (verified). Measure (lines or revenue) and period not stated on the page (pre-transaction, i.e. "
                 "before Feb 2025); year left blank. No ENACOM operator split found"),
         launch=V(2025, 'https://www.samenacouncil.org/samena_daily_news?news=108292',
                  "FLAGGED. SAMENA (13 Nov 2025): 'Claro Argentina launched 5G fixed wireless broadband (FWA) services'; 'Initially, the "
                  "service is available in areas where the company has already deployed 5G'; 668 operational 5G sites (verified). "
                  "TeleSemana (27 Aug 2024): Claro 'era la única operadora del país que tenía pendiente el inicio de su despliegue de "
                  "5G' (verified), so no launch before late 2024. The mobile start date is not dated by a readable source (Analysys "
                  "Mason says 2025, unverifiable; Claro SMS notices in early 2025 appear only in user comments). 2024 is possible "
                  "only if mobile 5G started between Sep and Dec 2024"),
         ran5=[R('Nokia', 'all', TTV_AR,
                 "TelecomTV (Nokia release, 27 Aug 2024): 'Nokia is the sole supplier and will see its market share increase in the "
                 "deal'; AirScale portfolio for the first phase in the largest cities (verified)")],
         ran4=[R('Nokia', 'not_disclosed', TTV_AR,
                 "same release: Nokia 'has supported the operator with the deployment of its 2G, 3G, 4G, and now 5G networks' (verified); no share wording")],
         gov=[], gov_note=amx_note('100.0'), gov_dropped=AMX_DROPPED,
         core=ND('the Nokia deal covers AirScale radio and planning/deployment/optimisation services; no source names the 5G core or NSA EPC vendor'),
         first_contract=V('2024-08-27', TTV_AR, "Nokia's 5G deployment agreement with Claro Argentina, announcement date (verified)"),
         vendor_operates=ND("Nokia's services are planning, deployment, integration and optimisation, not network operation")),
    # ------------------------------------------------------------------ Chile
    dict(region=LA, country='Chile', operator_name='Claro', name_note='Claro Chile SpA (ClaroVTR), América Móvil',
         share=V(21.3, SUBTEL_MAR26,
                 "Subtel, Informe del Sector Telecomunicaciones marzo 2026, p.28 'Telefonía Móvil - Abonados por Empresa y "
                 "Participación de Mercado': Claro-VTR 21.3% at Mar 2026 (22.3% at Mar 2025); Entel 34.2, Movistar 23.1, WOM 20.5, "
                 "Virgin 0.2, others 0.7 (verified). Claro-VTR covers the merged Claro and VTR mobile. By 3G+4G+5G internet "
                 "connections the same report gives 20.7%", 2026),
         launch=ND("no source dates Claro Chile's first commercial 5G. Subtel's provisional authorisation to use its 3.5 GHz spectrum "
                   "for 5G (6 Apr 2023; Developing Telecoms, verified) is the census row's 'Apr 2023', but La Tercera (2023) reports "
                   "ClaroVTR still without 5G, its entry blocked pending a Supreme Court ruling (verified); Claro won 50 MHz of 3.5 GHz "
                   "in the June 2024 tender, and on 9 Jan 2025 was still 'sentando las bases para avanzar en tecnología 5G' (BioBio, "
                   "verified). By May 2025 '5G tradicional' was sold in Chile (BioBio). Launch is likely 2025; not coded"),
         ran5=[], ran5_note=("no commercial 5G RAN vendor in a readable source: Huawei supported a 5.5G test (BioBio, May 2025, verified); "
                             "'Claro and Nokia to implement the first 5G SA network in Chile' (Convergencia, Jul 2022) is a headline "
                             "behind a paywall (unverifiable)"),
         ran4=[R('Nokia', 'all', 'https://www.lightreading.com/network-technology/nsn-powers-chile-s-first-lte-network',
                 "Light Reading (27 Jun 2013): Nokia Siemens Networks (coded as Nokia) was the sole supplier of Claro Chile's first "
                 "commercial LTE network, radio and core, Flexi Multiradio 10 base stations (verified). Share as of the 2013 launch")],
         gov=[], gov_note=amx_note('100.0', '. The cached search reports América Móvil bought Liberty Latin America\'s remaining ClaroVTR interest on 28 Jul 2025'),
         gov_dropped=AMX_DROPPED,
         core=ND('no readable source names the 5G core (the Jul 2022 Nokia SA headline is paywalled)'),
         first_contract=ND("a Dec 2017 Nokia 27 GHz demonstration is reported only on Scribd (not cited); no 5G contract date found"),
         vendor_operates=ND('no managed-services arrangement found')),
    # ------------------------------------------------------------------ Colombia
    dict(region=LA, country='Colombia', operator_name='Claro', name_note='Comunicación Celular S.A. (COMCEL, Claro Colombia), América Móvil',
         share=V(51.65, CRC_COMP,
                 "CRC, documento soporte 'análisis de las condiciones de competencia en el mercado relevante de servicios móviles' "
                 "(2000-41-7-16), p.14: 'Con corte a diciembre de 2024, COMCEL registraba una participación de 51,65% en número de "
                 "accesos, mientras que TIGO y MOVISTAR participaban con 21,59% y 16,84%' (verified)", 2024),
         launch=V(2024, CRC_5G,
                  "CRC 5G trends study: 'el 1 de febrero de 2024 inició el despliegue de la tecnología 5G por parte de CLARO y la UT "
                  "MOVISTAR-TIGO'; 'Colombia inició el proceso de implementación y lanzamiento comercial de la tecnología 5G en febrero "
                  "de 2024'; 'en junio de 2024 CLARO lanzó el servicio 5G FWA' (verified). Either way 2024"),
         ran5=[R('Nokia', 'not_disclosed', FASTMODE_CO,
                 "The Fast Mode (28 Jun 2024): Nokia AirScale 'base stations, high-capacity Massive MIMO antennas and remote radio head "
                 "(RRH) solutions' for 'Colombia's largest 5G deployment covering over 1,000 sites nationwide', plus 'additional 400 5G "
                 "sites' (verified); no sole-supplier wording")],
         ran4=[R('Nokia', 'not_disclosed', FASTMODE_CO,
                 "same article: Nokia has been 'Claro's trusted partner for over 20 years covering 2G, 3G, 4G and now 5G' (verified)")],
         gov=[], gov_note=amx_note('99.4'), gov_dropped=AMX_DROPPED,
         core=V('Nokia', FASTMODE_CO, "The Fast Mode (28 Jun 2024): Nokia supplies a 'fully automated 5G Core' with radio and IP Anyhaul transport (verified)"),
         first_contract=ND('the Nokia deployment was announced on completion of its first phase (Jun 2024); no contract date stated'),
         vendor_operates=ND("Ceragon's managed-services case study does not name the operator (not coded)")),
    # ------------------------------------------------------------------ Guatemala
    dict(region=LA, country='Guatemala', operator_name='Claro',
         name_note='Telecomunicaciones de Guatemala S.A. (Telgua) / Claro Guatemala S.A., América Móvil',
         share=ND("no readable regulator figure: SIT's Boletín Estadístico de Telefonía 2025 is reported (AGN/DPL News, Sep 2025) but "
                  "not found online, and sit.gob.gt served no statistics; 44.03% of 20.7m lines at Dec 2024 (SIT, via BNamericas) "
                  "is unverifiable. América Móvil reports Guatemala only inside 'Central America', so no count either. Follow-up "
                  "2026-12-09: sit.gob.gt (Estadísticas de Telefonía, 'Líneas Móviles por Operador') returned 403 again"),
         launch=V(2022, 'https://www.telecompaper.com/news/claro-guatemala-launches-5g-services--1431794',
                  "Telecompaper (21 Jul 2022): 'America Movil's Claro brand has announced the launch of 5G in Guatemala'; 'The new "
                  "service is available to both prepaid and postpaid clients and is available in all 22 departments' (verified)"),
         ran5=[], ran5_note="the only vendor link is an academic table ('Claro - Nokia', 2023) on library.oapen.org, which blocked our fetch (unverifiable)",
         ran4=[], ran4_note='no 4G vendor named',
         gov=[], gov_note=amx_note('99.3'), gov_dropped=AMX_DROPPED,
         core=ND('Huawei NSA packet core appears only in a personal LinkedIn profile (not cited)'),
         first_contract=ND('no 5G vendor contract found'), vendor_operates=ND('no managed-services arrangement found')),
    # ------------------------------------------------------------------ Mexico
    dict(region=LA, country='Mexico', operator_name='Telcel', name_note='Radiomóvil Dipsa S.A. de C.V. (Telcel), América Móvil',
         share=V(56.1, IFT_COMP25,
                 "IFT, Reporte de Información Comparable de Planes y Tarifas de Servicios de Telecomunicaciones Móviles 2025, Cuadro 1 "
                 "'Porcentaje de participación en el mercado del servicio móvil de telefonía' at Q2 2024: Telcel 56.1%, Movistar 15.5%, "
                 "AT&T 14.9%, OMV 13.5% (source BIT 2025; verified). Newest IFT published share found; the Mar 2025 line count is in subs", 2024),
         subs=V(83254767, IFT_PRELIM_1T25,
                "IFT, Actualización del Reporte de Datos Oportunos del Sector de Telecomunicaciones a marzo de 2025, Tabla 5: Radiomovil "
                "Dipsa 83,254,767 active mobile telephony lines (a line is active if it carried voice traffic in the last 90 days) of "
                "142.3 million reported (verified); 81,305,928 mobile internet accesses (Tabla 6). Preliminary data", '2025-03-31'),
         launch=V(2022, 'https://www.telcel.com/personas/quien-es-telcel/noticias/2022/febrero/22/red-5g',
                  "Telcel (22 Feb 2022): 'Telcel anunció hoy la puesta en operación de su Red 5G', 'la primera comercialmente disponible "
                  "en México', in 18 cities (verified); IFT approved mobile use of Telcel's 3.4 GHz concessions on 9 Feb 2022 (comunicado "
                  "008/2022, verified: it had been authorised for fixed wireless only)"),
         ran5=[R('Ericsson', 'some', LR_TELCEL,
                 "Light Reading (23 Feb 2022): 'Telcel also said it is using Ericsson equipment in the north of the country and Huawei "
                 "kit in the south to build the network' (verified); regional split coded 'some'"),
               R('Huawei', 'some', LR_TELCEL, "same sentence: Huawei 'in the south' (verified); regional split coded 'some'")],
         ran4=[], ran4_note='no 4G vendor named in a readable source (Ericsson/Huawei/Nokia appear only in personal LinkedIn profiles)',
         gov=[], gov_note=amx_note('100.0'), gov_dropped=AMX_DROPPED,
         core=ND("Ericsson's Feb 2022 blog (not fetchable) describes an NSA launch on Ericsson technology but, per the search, names no EPC/5GC vendor"),
         first_contract=ND('no 5G contract date found; the Ericsson launch announcement (Feb 2022) is not a contract'),
         vendor_operates=ND("Ericsson announced nationwide managed services for Telcel's multi-vendor network on 5 May 2008 (per the "
                            "search), but ericsson.com refuses our fetches (unverifiable)")),
    # ------------------------------------------------------------------ Peru
    dict(region=LA, country='Peru', operator_name='Claro', name_note='América Móvil Perú S.A.C. (Claro Perú)',
         share=V(33.35, OSIPTEL_Q1,
                 "OSIPTEL (8 Jun 2026): 'Claro tiene el 33.35 % de participación de mercado', lines 'que cursaron tráfico en los "
                 "últimos tres meses', end Q1 2026, total 39.4m (verified; same release as the census02 Entel row). OSIPTEL at Jun "
                 "2025: 34.1%", 2026),
         launch=V(2021, 'https://www.telesemana.com/blog/2021/03/08/claro-lanzo-internet-fijo-sobre-5g-en-lima/',
                  "TeleSemana (8 Mar 2021): Claro launched a 5G fixed-internet plan (50 Mbps, 109 soles a month) in 16 Lima districts "
                  "on its 3.5 GHz spectrum, MTC having authorised its use 'para brindar Internet inalámbrico 5G' (verified); mobile 5G "
                  "coverage followed in Apr 2021 (La República, per the search). As for census02 Entel (FWA first). Claro Perú's Apr 2026 "
                  "release dates the 'activación de su red 5G' to 18 Dec 2025, after the new spectrum assignment (verified; not the "
                  "launch year)"),
         ran5=[], ran5_note=("Huawei supported Claro Perú's 5G-Advanced tests 'in a controlled environment' (RCR Wireless, Jul 2025, "
                             "verified): a trial, not coded; 'Huawei is the vendor for Claro 5G FWA' is bnamericas-only (unverifiable)"),
         ran4=[], ran4_note='Huawei LTE appears only in a SlideShare deck (not cited)',
         gov=[], gov_note=amx_note('100.0'), gov_dropped=AMX_DROPPED,
         core=ND('no source names the 5G core or NSA EPC vendor'),
         first_contract=ND('no 5G vendor contract date found'),
         vendor_operates=ND('Claro operates private 5G networks for customers; no vendor-managed operation of its own network found')),
    # ------------------------------------------------------------------ Puerto Rico
    dict(region=LA, country='Puerto Rico US Virgin Islands', operator_name='Claro',
         name_note='Puerto Rico Telephone Company, Inc. (Claro Puerto Rico), América Móvil',
         share=ND("the Negociado de Telecomunicaciones publishes no operator split that we found (about 4m mobile subscribers, Oct 2025, "
                  "per the search); América Móvil reports Puerto Rico only inside 'Caribbean' (8.08m wireless, Dec 2025, with the "
                  "Dominican Republic), so no operator count"),
         launch=ND("no source dates Claro's first commercial 5G. DPL News (3 Nov 2023): Claro 'expandió su red 5G' to 77 municipalities, "
                   "94% of the population (verified), so 5G was commercial by 2023 at the latest; the census row's 'Nov 2023' is that "
                   "expansion report. 5G demonstrations with Ericsson date from Nov 2018. Follow-up 2026-12-09: not launched by mid-2020 "
                   "(DPL News, 29 Jul 2020, verified: Claro's president expected 5G 'para el cuarto trimestre del 2020 o en el primero "
                   "del 2021'; DPL News, 31 Dec 2019, verified: T-Mobile the first to switch on 5G, in Dec 2019); by 25 Jun 2021 Claro "
                   "had doubled 'la capacidad y de la cobertura 5G con 860 antenas' (TeleSemana, verified). Launch 2020 or 2021, not "
                   "dated; BNamericas' 'December 2019' is unverifiable and contradicted"),
         ran5=[], ran5_note='Ericsson radios at one site appear only in a Reddit/CellMapper post (not cited)',
         ran4=[R('Nokia', 'not_disclosed',
                 'https://developingtelecoms.com/telecom-business/vendor-news/3750-america-movil-selects-alcatel-lucent-as-a-provider-of-lte-infrastructure-for-4g-networks-in-latin-america.html',
                 "Developing Telecoms (7 Feb 2012): America Movil 'has selected Alcatel-Lucent [coded as Nokia] to provide infrastructure "
                 "for its LTE/4G network rollout across the continent', starting with Claro 'launching commercial high-speed mobile "
                 "broadband services to subscribers in Puerto Rico in the coming weeks' (verified); no share wording")],
         ran4_note="an Ericsson LTE-Advanced trial on Claro's commercial network (Oct 2016) is bnamericas-only (unverifiable)",
         gov=[], gov_note=amx_note('100.0'), gov_dropped=AMX_DROPPED,
         core=ND('no source names the 5G core or NSA EPC vendor'),
         first_contract=ND("the Jun 2020 FCC 5G Fund grant (Nearshore Americas, per the search) is not a vendor contract"),
         vendor_operates=ND("Claro's 'management services' are IT services it sells to business customers")),
    # ------------------------------------------------------------------ Costa Rica
    dict(region=LA, country='Costa Rica', operator_name='Claro', name_note='Claro CR Telecomunicaciones S.A., América Móvil',
         share=V(21.8, SUTEL_25,
                 "SUTEL, Estadísticas del sector de telecomunicaciones 2025 (published Jul 2026), Gráfico 14 'Distribución de "
                 "suscripciones al servicio de telefonía móvil por operador, 2021-2025': 2025 Claro 21.8%, Kölbi 38.1%, Liberty 40.2% "
                 "(verified; total 7,121,629 mobile subscriptions in 2025). SUTEL's RCS-258-2024 gives 20% for 2024 (preliminary)", 2025),
         launch=V(2025, 'https://www.claro.cr/institucional/Claro-lanza-la-red-5G/',
                  "Claro Costa Rica (18 Sep 2025): 'todos los clientes Claro, tanto postpago como prepago tendrán acceso a la red 5G sin "
                  "necesidad de cambiar de plan'; the network reaches more than 1.3 million people (verified)"),
         ran5=[], ran5_note="BNamericas (Jan 2026): Ericsson access network, Huawei/Cisco/Oracle core (bnamericas refuses our fetches; unverifiable)",
         ran4=[], ran4_note='no 4G vendor named in a readable source',
         gov=[], gov_note=amx_note('100.0'), gov_dropped=AMX_DROPPED,
         core=ND("BNamericas names Huawei, Cisco and Oracle for the core without saying which supplies the 5G core (unverifiable)"),
         first_contract=ND('no 5G vendor contract date found'), vendor_operates=ND('no managed-services arrangement found')),
    # ------------------------------------------------------------------ Paraguay
    dict(region=LA, country='Paraguay', operator_name='Claro', name_note='AMX Paraguay S.A. (Claro Paraguay)',
         share=V(22.35, CONATEL_PY,
                 "CONATEL, 'Estudio del mercado de Telefonía e Internet Móvil' (Dec 2025), 1.2: Telecel 45,89%, Núcleo 27,69%, 'AMX "
                 "Paraguay S.A que registra una cuota del 22,35% al cierre del período analizado' (2019-2024), Hola Paraguay 4,06% of "
                 "active lines (verified)", 2024),
         launch=V(2025, 'https://www.telecompaper.com/news/claro-paraguay-activates-countrys-first-5g-network-with-usd-35-mln-investment--1557636',
                  "Telecompaper (19 Dec 2025): network 'activated across 12 major cities', 200 MHz of 3.5 GHz (verified); Developing "
                  "Telecoms (22 Dec 2025): 'Claro became the first operator in Paraguay to officially launch its 5G services' (verified)"),
         ran5=[R('Nokia', 'not_disclosed', DEVTEL_PY,
                 "Developing Telecoms (22 Dec 2025): equipment supplier Nokia 'will be offering its AirScale 5G portfolio' for the first "
                 "phase in 12 major cities (verified); no sole-supplier wording")],
         ran4=[], ran4_note='no 4G vendor named',
         gov=[], gov_note=amx_note('100.0'), gov_dropped=AMX_DROPPED,
         core=ND('no source names the 5G core vendor'),
         first_contract=ND("Nokia's selection was announced at the launch (TI Inside, 18 Dec 2025, 403); no contract date"),
         vendor_operates=ND('no managed-services arrangement found')),
    # ------------------------------------------------------------------ Ecuador
    dict(region=LA, country='Ecuador', operator_name='Claro Ecuador', name_note='Consorcio Ecuatoriano de Telecomunicaciones S.A. (CONECEL), América Móvil',
         share=V(52.66, ARCOTEL_DIC25,
                 "computed from ARCOTEL 'Líneas activas por servicio y Densidad', corte diciembre 2025 (published Jan 2026), sheet "
                 "'Participación': CONECEL 9,651,370; OTECEL 5,436,399; CNT EP 3,240,171; total 18,327,940 active lines (verified)", 2025),
         subs=V(9651370, ARCOTEL_DIC25,
                "ARCOTEL, Dec 2025: CONECEL active lines (telephony 2,462,393; telephony and internet 5,890,056; internet 1,153,430; data "
                "145,491); América Móvil's Dec 2025 report gives the same 9.651m wireless subscribers", '2025-12'),
         launch=V(2025, 'https://www.eluniverso.com/noticias/economia/claro-red-5g-disponible-ecuador-primeras-ciudades-2025-nota/',
                  "El Universo (3 Dec 2025): 'Claro anunció este 3 de diciembre que inició el servicio 5G en Ecuador'; available in "
                  "Guayaquil, Quito, Puerto Ayora and Coca at no extra charge with a compatible device (verified); spectrum contract "
                  "signed 30 Oct 2025"),
         ran5=[], ran5_note="a 2019 Huawei trial (EasyChair paper) is a trial; ZTE as a Claro Ecuador supplier is bnamericas-only (unverifiable)",
         ran4=[], ran4_note='no 4G vendor named in a readable source',
         gov=[], gov_note=amx_note('100.0'), gov_dropped=AMX_DROPPED,
         core=ND('no source names the 5G core vendor (BNamericas names ZTE as a supplier without saying for what; unverifiable)'),
         first_contract=ND('no 5G vendor contract date found'), vendor_operates=ND('no managed-services arrangement found')),
    # ------------------------------------------------------------------ Serbia
    dict(region=CEE, country='Serbia', operator_name='A1', name_note='A1 Srbija d.o.o. (A1 Telekom Austria Group)',
         share=V(26.36, RATEL_Q2_26,
                 "RATEL, Overview of the Electronic Communications Market, Q2 2026, p.7 'Business entities' market shares by number of "
                 "active subscribers': Telekom Srbija 41.48%, Yettel 32.16%, A1 Srbija 26.36% (Q4 2025: 26.21%); 7.913 million active "
                 "mobile telephony subscribers (verified from the rendered chart)", 2026),
         launch=V(2025, 'https://digital-strategy.ec.europa.eu/en/miscellaneous/serbia-all-three-mobile-operators-launch-5g-services',
                  "EC 5G Observatory ('Serbia, 3 December 2025'): 'Telekom Srbija, Yettel and A1 Srbija simultaneously activated their "
                  "next-generation networks'; 'Customers with 5G-compatible devices will immediately see the new signal in covered "
                  "zones' (verified; tagged '5G commercial launch')"),
         ran5=[R('Nokia', 'not_disclosed', A1_NEWS_2021,
                 A1_NOKIA_QUOTE + "; Nokia AirScale 5G RAN for Serbia (Pipeline, verified). 'Nokia got all of Serbia and Slovenia' "
                 "(telecoms.com, 403) is unverifiable, so the share is not_disclosed")],
         ran4=[], ran4_note='no 4G vendor named (Nokia\'s 3G/4G work with A1 is not tied to Serbia)',
         gov=obag_gov('Telekom Austria AG (listed) -> A1 Srbija d.o.o., 100% (A1 group structure, June 2026: ' + A1_STRUCT + ')',
                      parent_pct=100.0),
         gov_dropped=[],
         core=V('Nokia', NOKIA_PIPELINE, "Pipeline (Nokia release): Nokia to provide '5G Standalone core network to Serbia and Slovenia' "
                "(verified); A1 (20 Aug 2021): Nokia 'responsible for both radio and packt core network' in Serbia"),
         first_contract=V('2021-08-20', A1_NEWS_2021, "A1 Group's selection of Nokia for Serbia (announcement date; verified)"),
         vendor_operates=ND('no managed-services arrangement found')),
    # ------------------------------------------------------------------ Slovenia
    dict(region=CEE, country='Slovenia', operator_name='A1', name_note='A1 Slovenija d.d. (A1 Telekom Austria Group)',
         share=V(27.86, AKOS_OI26,
                 "AKOS, National Report on Open Internet 2026 (May 2026), 3.3.2: 'A1 Slovenija ended the year [2025] with a market share "
                 "of 27.86%'; Telekom Slovenije 33.46%, Telemach 25.55%, Hot Mobil 6.26%, T-2 6.08% (verified). The section is on "
                 "broadband access over mobile networks but the figure (Figure 4) is captioned 'Market shares in mobile telephone "
                 "services by operator'", 2025),
         launch=V(2021, 'https://developingtelecoms.com/telecom-business/operator-news/11885-a1-rolls-out-5g-in-slovenia.html',
                  "Developing Telecoms (14 Sep 2021): A1 Slovenija 'has launched commercial 5G services', 'available free to any A1 "
                  "subscriber with a compatible handset', in Ljubljana, Maribor and Celje (verified)"),
         ran5=[R('Nokia', 'not_disclosed', A1_NEWS_2021, A1_NOKIA_QUOTE)],
         ran4=[], ran4_note='no 4G vendor named',
         gov=obag_gov('Telekom Austria AG (listed) -> mobilkom Beteiligungsgesellschaft mbH 100% -> A1 Slovenija d.d. 100% (A1 group '
                      'structure, June 2026: ' + A1_STRUCT + ')'),
         gov_dropped=[],
         core=V('Nokia', NOKIA_PIPELINE, "Pipeline (Nokia release): '5G Standalone core network to Serbia and Slovenia' (verified); "
                "A1 (20 Aug 2021): Nokia 'responsible for both radio and packt core network' in Slovenia"),
         first_contract=V('2021-08-20', A1_NEWS_2021, "A1 Group's selection of Nokia for Slovenia (announcement date; verified); a "
                          "May 2017 A1 Slovenija-Nokia 5G trial (5G-PPP, per the search) is a trial"),
         vendor_operates=ND('no managed-services arrangement found')),
]
