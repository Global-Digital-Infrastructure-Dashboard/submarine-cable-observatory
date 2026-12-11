"""Researcher coding of second-half census batch census08 (the former Telefónica Movistar units in Argentina, Chile, Colombia,
Mexico and Peru; Millicom's Tigo in Colombia, Guatemala and El Salvador; Liberty Latin America in Puerto Rico, Costa Rica and the
Cayman Islands; 11 operators), coded in-session on 2026-12-09 from the cached Stage 3 searches (cen|share, cen|ran, cen|core,
cen|gov keys in data/5g_expansion_searches.jsonl) under Prof. Shen's schema (schema.py) and the Stage 3 brief
(stage3_coding_brief.md). Values come only from the cited page, read at coding time; anything a page didn't state is
not_disclosed. The per-fact log is 5g_expansion/verify_2026-12-09_census08.csv (copies of fetched PDFs and their text in
data/5g_direct/census08/). Not cited at all: Wikipedia, personal LinkedIn profiles, Scribd, PowerTec, eSIM/travel-SIM sites
(roamiapp, roamidata), aggregators (MarketScreener, companiesmarketcap, stocklight, stocktitan, finviz), market-research sellers
(Mordor, IndexBox, GM Insights). Hosts that refused our fetches (bnamericas, datacenterdynamics, ookla, mobileworldlive,
nokia.com newsroom, fierce-network, globenewswire 2020 release, library.oapen.org) are logged unverifiable; nothing is coded from
them. sec.gov refuses direct downloads; the Liberty Latin America 10-K and Millicom 20-F were read through WebFetch only as far as
its text limit allowed (about 225k characters), so facts later in those filings are unverified.

Batch notes:
- Ownership changes since the core panel (all verified): Telefónica no longer owns four of the five Movistar units.
  Argentina: Telecom Argentina bought 99.999625% of Telefónica Móviles Argentina (TMA) on 24 Feb 2025 (Telecom Argentina
  integrated report 2025). Peru: Telefónica Hispam sold its 99.3% of Telefónica del Perú to Integra Tec International on 13 Apr
  2025 (Andina). Colombia: Millicom bought Telefónica's 67.5% of Colombia Telecomunicaciones (Coltel) on 6 Feb 2026 (Millicom Q4
  2025 release) and La Nación's remaining 32.5% on 27 Apr 2026 (El Colombiano), so the Colombian government stake is gone.
  Chile: Celtel Chile S.L. (NJJ Cactus 51%, Millicom Spain 49%) bought 100% of Telefónica Móviles Chile on 10 Feb 2026 (Millicom
  Q4 2025 release; InvestChile). Only Movistar Mexico is still Telefónica's: the sale to OXIO and Newfoundland Capital
  Management (US$450m, Apr 2026) was pending regulatory approval (RCR Wireless, 10 Apr 2026).
- Shared parent Telefónica (Mexico only): the core1/core2 rows are reused as they are (SEPI 10.00%, PIF 9.97% of Telefónica,
  S.A., 31 Dec 2025, Annual Corporate Governance Report 2025, link = reference_list). Our download of that PDF arrived truncated
  (it could not be parsed), so the figures were not re-read here. The cached gov search says the report names SEPI's director and
  says PIF holds through Green Bridge, controlled by stc and in turn by PIF, with a proprietary director (Olayan Alwetaid,
  26 Feb 2025). If confirmed, both rows could move to stated_in_source with board_seat = yes. That is for the coordinator to
  decide across all Telefónica rows (reported, not changed here).
- Shared parent Millicom (Tigo Colombia, Guatemala, El Salvador; Movistar Colombia; 49% of Movistar Chile): no government holder.
  EPM (wholly owned by the Municipality of Medellín) held its UNE EPM Telecomunicaciones stake until Millicom bought 100% of
  EPM's remaining shares (awarded 27 Jan 2026, closed 29 Jan 2026, Millicom Q4 2025 release), so no local-government row is
  coded. The cached search says the 20-F has Atlas Investissement at 42.2% of votes (Niel family, private) and says Millicom is
  not owned or controlled by any government. That passage lies beyond what WebFetch could read, so the claim is unverified.
- Shared parent Liberty Latin America (Puerto Rico, Costa Rica, Cayman): no government holder of 5% or more in LLA. The
  governments of the Bahamas and Panama co-own C&W Bahamas and CWP, which are outside these three operators' chains (10-K 2025,
  per the cached search). Precedent: batch2 FLOW Jamaica, gov = [].
- NEW (pension rule, for the researcher): ANSES – Fondo de Garantía de Sustentabilidad (FGS) holds 11.42% of Telecom Argentina
  and nominates a director. It is not in schema.PENSION_FUNDS. Its founding instrument is Decreto 897/2007 (a decree, not a law).
  The decree has ANSES, a state agency, administer the fund, and its investment committee is the ANSES Executive Director plus
  the Secretaries of Hacienda and of Finance. Coded pension_rule = gov_appoints_board, with the decree as state_link_url. The
  Argentina|Personal coder (a later batch) needs the same row, and the coordinator may want to add the fund to schema.PENSION_FUNDS.
- Shares: regulator figures from the same documents as census04's Claro rows, for consistency: Subtel Mar 2026 (Chile), CRC Dec
  2024 (Colombia), IFT Q2 2024 (Mexico, with the Mar 2025 line count in subs), OSIPTEL Q1 2026 (Peru), SUTEL 2025 (Costa Rica). Argentina uses
  the competition authority's 24.4% (as census04 Claro). Guatemala (SIT not readable, as census04), El Salvador (SIGET publishes
  no operator split that we found; the World Bank's 28% has no stated period), Puerto Rico (NET publishes no split) and the
  Cayman Islands (OfReg publishes totals only): not_disclosed.
- Launch years: Argentina 2024 (FLAGGED: RCR Wireless, 23 Oct 2024, says Movistar was 'currently offering 5G'; earliest date not
  found; 3.5 GHz spectrum was bought in Oct 2023). Chile 2021 (DPL News, Jun 2022, 'a seis meses del lanzamiento'; the census
  row's Dec 2021). Colombia 2024 for both Movistar and Tigo (Telecompaper, 26 Feb 2024: the operators 'announcing the activation
  of their 5G networks'). Mexico 2022 (19 Dec 2022, over AT&T's network). Peru not_disclosed: the MTC's April 2021 5G NSA
  authorisation was 'una fase previa al lanzamiento' (La República). The census row's Jul 2021 is not confirmed, and the 3.5 GHz
  rollout began in Dec 2025 (per search). Guatemala 2022 (Tigo
  'el primer operador de telefonía en ofrecer 5G', 7 Jul 2022). El Salvador 2025 (3 Nov 2025). Puerto Rico 2020, from AT&T's
  launch on the network that Liberty acquired in late 2020 (News is my Business, 29 Jun 2020). Costa Rica 2026 (Ericsson, 3 Mar
  2026, 'commercial launch of the first sites'; the 2025 SA switch-on is not shown to be commercial). Cayman Islands 2024 (C&W, 13
  Jun 2024).
- Vendor switch recorded (stated in source): Movistar Argentina RAN, Huawei -> Ericsson (Light Reading's swap table, Jun 2018;
  completion not confirmed; generation not stated, coded 4G by the whole-network rule).
- FLOW Cayman vendor_operates = True from Ericsson's 2016 three-year managed-services contract for the North Caribbean, which
  includes the Cayman Islands (C&W release, 12 Jul 2016). A renewal was not verified. FLOW Jamaica (batch2), under the same
  contract, is coded ND: a cross-batch inconsistency for the coordinator.
"""
from schema import G, ND, R, S, V, register

RETROFIT_AT = '2026-12-11'   # fuA: Movistar AR launch evidence (summer 2024); earlier: Prof. Shen's answers of 2026-12-09 (FLOW Cayman, SEPI/PIF, Movistar AR/CO, FGS)
CODED_AT = '2026-12-09'

LA = 'Latin America & Caribbean'

# ------------------------------------------------------------------ sources
ANC_AR = 'https://www.argentina.gob.ar/autoridaddecompetencia/anc-has-imposed-conditions-telecoms-acquisition-telefonica-safeguard'
TECO_IAR25 = ('https://institucional.personal.com.ar/assets/files/sustainability/reports/file_download_grid/'
              'Integrated%20Annual%20Report%202025%20-%20Telecom%20Argentina.pdf')
DEC_897 = 'https://www.argentina.gob.ar/normativa/nacional/norma-130056/texto'
RCR_AR_2024 = 'https://www.rcrwireless.com/20241023/featured/argentina-make-available-additional-spectrum-5g-services'
ERIC_AR_2018 = 'https://www.ericsson.com/en/press-releases/2018/6/movistar-argentina-selects-ericsson-radio-system-to-transform-mobile-network'
LR_SWAP = 'https://www.lightreading.com/5g/goodbye-huawei-hello-ericsson-swap-out-gathers-pace'
SUBTEL_MAR26 = 'https://www.subtel.gob.cl/wp-content/uploads/2026/05/Informe-del-Sector-Telecomunicaciones-Mar26-1-1.pdf'
DPL_CL_6M = 'https://dplnews.com/5g-en-chile-la-realidad-del-mercado-a-seis-meses-del-lanzamiento/'
LR_NOKIA_CL = 'https://www.lightreading.com/5g/nokia-wins-5g-contract-from-movistar-chile'
INVESTCHILE = 'https://blog.investchile.gob.cl/en/2026/millicom-and-njj-telefonica-chile'
MIC_Q4_25 = 'https://ml-eu.globenewswire.com/Resource/Download/ae4ac6e9-823b-4dcf-bd00-ecf6d085fde7'
CRC_COMP = ('https://www.crcom.gov.co/system/files/Proyectos%20Comentarios/2000-41-7-16/Propuestas/'
            'documento-soporte-analisis-condiciones-competencia-mercado-relevante-servicios-moviles-ok.pdf')
TP_CO_5G = 'https://www.telecompaper.com/news/claro-tigo-wom-activate-colombian-5g-service--1492485'
DEVTEL_CO = 'https://developingtelecoms.com/telecom-technology/wireless-networks/16260-movistar-colombia-begins-deploying-5g.html'
ELCOLOMBIANO = 'https://www.elcolombiano.com/negocios/tigo-millicom-compra-acciones-movistar-gobierno-colombia-MN35923690'
NOKIA_TIGO_CO = 'https://newswire.telecomramblings.com/2021/02/nokia-and-tigo-enable-industry-4-0-with-5g-standalone-trial-in-colombia/'
IFT_COMP25 = 'https://www.ift.org.mx/sites/default/files/contenidogeneral/usuarios-y-audiencias/reportedeinformacioncomparablemoviles2025.pdf'
IFT_PRELIM_1T25 = 'https://www.ift.org.mx/sites/default/files/contenidogeneral/estadisticas/actualizaciondelreporteinformacionpreliminar1t2025.pdf'
RCR_MX_LAUNCH = 'https://www.rcrwireless.com/20221219/5g/movistar-activates-5g-services-mexico'
RCR_MX_OXIO = 'https://www.rcrwireless.com/20260410/5g/oxio-movistar-mexico'
TEF_CGR = 'https://www.telefonica.com/en/wp-content/uploads/sites/5/2026/02/Annual-Report-Corporate-Gobernance-2025.pdf'
OSIPTEL_Q1 = ('https://www.osiptel.gob.pe/portal-del-usuario/noticias/mercado-peruano-alcanzo-los-39-4-millones-de-lineas-moviles-'
              'al-cierre-del-primer-trimestre-de-2026')
LAREP_PE = 'https://larepublica.pe/economia/2021/04/14/movistar-con-luz-verde-para-desplegar-tecnologia-5g-en-peru'
ANDINA_PE = 'https://andina.pe/ingles/noticia-telefonica-vende-100-sus-acciones-telefonica-peru-900000-euros-1025905.aspx'
EMISORAS_GT = 'https://emisorasunidas.com/2022/07/07/tigo-trae-tecnologia-5g-guatemala/'
TP_SV = 'https://www.telecompaper.com/news/tigo-el-salvador-activates-5g-service--1552854'
LILA_10K25 = 'https://www.sec.gov/Archives/edgar/data/1712184/000171218426000023/lila-20251231.htm'
LCPR_AR24 = ('https://s29.q4cdn.com/560491837/files/doc_downloads/communications_reports/2025/04/'
             'Liberty-Communications-PR-Holding-LP-Annual-Report-for-the-Year-Ended-December-31-2024.pdf')
NIMB_PR = 'https://newsismybusiness.com/at-launches-5g-on-its-wireless-network-across-58-puerto-rico-towns'
SAMSUNG_PR = ('https://www.samsung.com/global/business/networks/insights/press-release/'
              '1203-liberty-and-samsung-introduce-virtualized-ran-and-open-ran-in-libertys-mobile-network-in-puerto-rico')
SUTEL_25 = 'https://www.sutel.go.cr/sites/default/files/informeestadisticas2026julio2026.pdf'
ERIC_CR_2025 = 'https://www.ericsson.com/en/press-releases/latin-america/2025/liberty-and-ericsson'
ERIC_CR_2026 = ('https://www.ericsson.com/en/press-releases/latin-america/2026/'
                'liberty-and-ericsson-enhance-5g-coverage-to-key-regions-and-tourist-communities-in-costa-rica')
CWC_KY_5G = 'https://www.cwc.com/news-and-media/press-releases/flow-applauded-for-the-historic-introduction-of-5g.html'
CWC_ERIC_MS = 'https://www.cwc.com/news-and-media/press-releases/ericsson-to-provide-world-class-managed-services-for-flow-mobile-networks-in-caribbean.html'

register(
    domains={
        'government': ['argentina.gob.ar', 'subtel.gob.cl', 'investchile.gob.cl', 'crcom.gov.co', 'ift.org.mx', 'osiptel.gob.pe',
                       'sutel.go.cr'],
        'company': ['institucional.personal.com.ar', 'ericsson.com', 'telefonica.com', 'sec.gov', 'samsung.com', 'cwc.com'],
        'news': ['innovaciondigital360.com', 'telesemana.com', 'rcrwireless.com', 'lightreading.com', 'dplnews.com', 'telecompaper.com', 'developingtelecoms.com',
                 'elcolombiano.com', 'andina.pe', 'larepublica.pe', 'emisorasunidas.com', 'newsismybusiness.com'],
    },
    overrides={
        # Millicom's own Q4 2025 earnings release (PDF), served from GlobeNewswire's download host
        MIC_Q4_25: 'company',
        # Nokia's own press release (2 Dec 2020), reposted on Telecom Ramblings' newswire
        NOKIA_TIGO_CO: 'company',
        # Liberty Communications PR Holding LP's own annual report, on Liberty Latin America's IR CDN
        LCPR_AR24: 'company',
    },
)

# ------------------------------------------------------------------ shared-parent rows
TEF_NOTE = ('state link from data/state_holders.csv; same row as the core1/core2 Telefónica operators (Annual Corporate '
            'Governance Report 2025, 31 Dec 2025; not re-read here, our download was truncated)')


def tef_gov(chain):
    return [G('Spain', 'Sociedad Estatal de Participaciones Industriales (SEPI)', 'state_holding_company', 10.0, 'Telefónica, S.A.',
              'via_parent', '2025-12-31', TEF_CGR, "Telefónica IAGC 2025 (read 2026-12-09): 'Sociedad Estatal de Participaciones Industriales (10,00%), representado en el Consejo de Administración por el Consejero Dominical D. Carlos Ocaña Orbis'; state link from the holder's own name in the report (state holding company); previously reference_list", link='stated_in_source', link_url='https://www.telefonica.com/es/wp-content/uploads/sites/4/2026/02/Informe-Anual-Gobierno-Corporativo-2025.pdf', board_seat='yes', chain=chain),
            G('Saudi Arabia', 'Public Investment Fund', 'sovereign_wealth_fund', 9.97, 'Telefónica, S.A.', 'via_parent', '2025-12-31',
              TEF_CGR, "Telefónica IAGC 2025 (read 2026-12-09): PIF 9.97% indirect 'a través de Green Bridge Investment Company SCS (sociedad controlada por Saudi Telecom Company (STC) y esta, a su vez, controlada por Public Investment Fund)'; proprietary director D. Olayan M. Alwetaid appointed 'a propuesta de Green Bridge Investment Company SCS/ Stc'; state link from data/state_holders.csv", link='reference_list', board_seat='yes', chain=chain)]


MILLICOM_NOTE = ("Millicom International Cellular S.A.: no government holder found. The cached 20-F search gives Atlas Investissement "
                 "(Niel family, private) 42.2% of votes and says Millicom is not owned or controlled by any government. That "
                 "passage was not reachable in our read of the 20-F, so it is unverified")
LLA_NOTE = ("Liberty Latin America Ltd.: no government or state entity among its 5%+ holders (proxy, 31 Mar 2026, per the cached "
            "search: Malone, Fries, Nair, Berkshire Hathaway, BlackRock, Dimensional, GAMCO). The governments of the Bahamas and Panama "
            "co-own C&W Bahamas and CWP, outside this operator's chain (precedent: batch2 FLOW Jamaica)")

FGS_NOTE = ("Telecom Argentina integrated report 2025, capital stock table: 'ANSES – FGS 246,018,839 [Class B shares] 39.17% [of "
            "Class B] 11.42% [of capital stock]' (verified); governance: director Diego Miguel Bianchi and alternate Alberto Viglino "
            "'appointed at the proposal of ANSES-Fondo de Garantía de Sustentabilidad' (the earlier ANSES director Julián Akerman "
            "resigned 30 Sep 2025). Controlling holders Fintech Telecom LLC and the Voting Trust are private. PENSION RULE (new fund, "
            "for the researcher): Decreto 897/2007 created the FGS of the public pay-as-you-go pension system; art. 5 gives its "
            "'administración operativa' to ANSES, and art. 7 makes its Comité de Administración de Inversiones the ANSES Executive "
            "Director plus the Secretaries of Hacienda and of Finance. Coded gov_appoints_board; it was created by decree, not a law. "
            "Prof. Shen (2026-12-09): FGS meets the rule (gov_appoints_board) and is now in schema.PENSION_FUNDS. The 11.42% is from "
            "Telecom Argentina's integrated report 2025 (31 Dec 2025); its 2025 Form 20-F could not be read (sec.gov refuses our "
            "fetches), so the figure is not re-checked against the 20-F")

OPERATORS = [
    # ------------------------------------------------------------------ Argentina: Movistar
    dict(region=LA, country='Argentina', operator_name='Movistar',
         name_note=('Telefónica Móviles Argentina S.A. (TMA, brand Movistar), 99.999625% owned by Telecom Argentina S.A. since 24 Feb '
                    '2025 (formerly Telefónica)). Kept as a separate row (Prof. Shen, 2026-12-09): Telecom and Telefónica began working '
                    "'como una única organización' on 1 Dec 2025 (Perfil, search only) and the legal merger is pending; Forbes Argentina "
                    "(read 2026-12-09) says the filing 'no anuncia cambios de tarifas, planes ni marcas comerciales'. No source read says "
                    'the two radio networks were merged; recheck in the follow-up pass'),
         share=V(24.4, ANC_AR,
                 "Autoridad Nacional de la Competencia, decision on Telecom's acquisition of Telefónica (June 2026): 'Prior to the "
                 "transaction, the domestic market had three players: AMX (Claro, 41.8%), Telecom (Personal, 33.8%) and Telefónica "
                 "(Movistar, 24.4%)' (verified). Measure and period not stated (before Feb 2025); year left blank. Same source as "
                 "census04 Claro; no ENACOM operator split found"),
         subs=V(19100000, TECO_IAR25,
                "Telecom Argentina integrated report 2025, 'Customers (2025) (in millions)': Mobile Services, TMA 19.1 (Personal 19.9, "
                "other segments 2.6) (verified); TMA's customers are all in Argentina (the 2.6m Paraguay customers are 'other "
                "segments'); definition not stated", '2025'),
         launch=V(2024, RCR_AR_2024,
                  "FLAGGED. RCR Wireless (23 Oct 2024): 'Personal and Movistar are currently offering 5G technology in certain parts "
                  "of the country's main cities as well as in certain coastal areas' (verified). The first commercial date is not "
                  "found. Movistar bought its 3.5 GHz block in the Oct 2023 auction, so a Dec 2023 start cannot be ruled out. "
                  "Census row: Oct 2024. fuA 2026-12-11: Innovación Digital 360 (updated 9 Jun 2025) says that in summer 2024 Movistar and Personal 'llevaron antenas 5G a la Costa Atlántica (Mar del Plata, Pinamar, Cariló)' and customers could use it at no extra charge; Telesemana (16 Jan 2024): 'Movistar ya desplegó 5G en Retiro, Recoleta, La Plata, Mar del Plata y Pinamar'. Customer use in early 2024 (free trial season) is shown, but no paid-plan 5G offer date; 2024 kept, flag kept"),
         ran5=[], ran5_note=("no 5G RAN vendor named in a readable source. Ericsson's 2018 RAN products are 'able to run 5G New Radio' "
                             "by software (Ericsson, 7 Jun 2018), but no source names the vendor of the deployed 5G"),
         ran4=[R('Ericsson', 'not_disclosed', ERIC_AR_2018,
                 "Ericsson (7 Jun 2018): Movistar Argentina 'has selected Ericsson' to transform its RAN 'over a three-year period', "
                 "'full turnkey delivery of products and services for Movistar's Radio Access Network', 'a partial network upgrade "
                 "to be completed in 2021' (verified); generation not stated, coded 4G by the whole-network rule; no share wording")],
         ran4_note="Huawei, the earlier RAN supplier, is in the switch row; no current Huawei share is stated",
         switches=[S('RAN', '4G', 'Huawei', 'Ericsson', '2018-06', 'not_confirmed', LR_SWAP,
                     "Light Reading (3 Jun 2020) vendor-swap table: Telefónica (Argentina), RAN, Huawei -> Ericsson, Jun-18, 'Ericsson "
                     "grows market share at Huawei's expense' (verified); generation not stated")],
         gov=[G('Argentina', 'ANSES – Fondo de Garantía de Sustentabilidad (FGS)', 'pension_fund', 11.42, 'Telecom Argentina S.A.',
                'via_parent', '2025-12-31', TECO_IAR25, FGS_NOTE, link_url=DEC_897, parent_pct=99.999625,
                chain=('Telecom Argentina S.A. 99.999625% of Telefónica Móviles Argentina S.A. (acquired 24 Feb 2025; Telecom '
                       'Argentina integrated report 2025)'),
                board_seat='yes', pension_rule='gov_appoints_board')],
         gov_note=("Telefónica (SEPI, PIF) is no longer in the chain since the Feb 2025 sale. ANSES-FGS is a new fund for the pension "
                   "rule, coded gov_appoints_board pending the researcher's decision (see docstring)"),
         gov_dropped=[],
         core=ND("no 5G core or NSA EPC vendor named; Ericsson's 2018 deal covers the RAN and OSS (Ericsson Network Manager)"),
         first_contract=ND("Ericsson's 7 Jun 2018 RAN deal (5G NR software-ready equipment) is a 4G modernisation, not a 5G "
                           "contract; no dated 5G agreement found"),
         vendor_operates=ND("Ericsson's 2018 scope is turnkey delivery, not managed services (verified)")),
    # ------------------------------------------------------------------ Chile: Movistar
    dict(region=LA, country='Chile', operator_name='Movistar',
         name_note=('Telefónica Móviles Chile S.A. (brand Movistar), 100% owned since 10 Feb 2026 by Celtel Chile, S.L. (NJJ Cactus '
                    '51%, Millicom 49%); formerly Telefónica'),
         share=V(23.1, SUBTEL_MAR26,
                 "Subtel Informe del Sector Telecomunicaciones Mar 2026, p.28 'Telefonía Móvil - Abonados por Empresa y Participación "
                 "de Mercado': Movistar 23.9% (Mar 25) / 23.1% (Mar 26); Entel 34.2, Claro-VTR 21.3, WOM 20.5, Virgin 0.2, Otros 0.7 "
                 "(verified, rendered page). Same table as census04 Claro", 2026),
         launch=V(2021, DPL_CL_6M,
                  "DPL News (16 Jun 2022), '5G en Chile: la realidad del mercado a seis meses del lanzamiento': 'Movistar inició la "
                  "batalla comercial' minutes after the 5G switch-on, and 'más de 300 mil clientes ya cuentan con esta tecnología' "
                  "(verified). Six months before Jun 2022 is Dec 2021, matching the census row"),
         ran5=[R('Nokia', 'not_disclosed', LR_NOKIA_CL,
                 "Light Reading (11 May 2021): Movistar 'has selected Nokia's AirScale technology to support the launch of a 5G "
                 "network' in newly acquired 3.5 GHz spectrum (verified); no share wording. Nokia's own release headline calls it 'one "
                 "of the providers' (nokia.com refused our fetch)")],
         ran5_note="Huawei as a 5G supplier ('Nokia and Huawei') appears only in bnamericas (refuses fetches): not coded",
         ran4=[R('Huawei', 'not_disclosed', LR_NOKIA_CL,
                 "same article: in 2015 Movistar 'chose' Huawei 'to build its 4G network on 700MHz spectrum' (verified)"),
               R('Nokia', 'not_disclosed', LR_NOKIA_CL,
                 "same article: in 2013 'the former Nokia Siemens Networks (NSN) was selected to build LTE in the 2.3GHz band', and "
                 "the 2021 deal includes upgrading Movistar's '4G and 4G+ networks' (verified); NSN coded as Nokia")],
         gov=[],
         gov_note=("no government holder: since 10 Feb 2026 owned by Celtel Chile, S.L. (Millicom Spain 49%, NJJ Cactus SAS 51%; "
                   "Millicom Q4 2025 release; InvestChile, 12 Feb 2026). NJJ is Xavier Niel's private holding. " + MILLICOM_NOTE +
                   ". Telefónica's SEPI and PIF stakes left the chain at the sale"),
         gov_dropped=[],
         core=ND("no 5G core vendor named; Nokia's 2021 contract is for AirScale radio access"),
         first_contract=V('2021-05', LR_NOKIA_CL,
                          "Nokia selected for Movistar Chile's commercial 5G network (Light Reading, 11 May 2021; Nokia's release URL is "
                          "dated 10 May 2021) (verified); no earlier 5G vendor agreement found"),
         vendor_operates=ND("Amdocs' managed-services deal (Dec 2020) covers the BSS/digital platform, not the network")),
    # ------------------------------------------------------------------ Colombia: Movistar
    dict(region=LA, country='Colombia', operator_name='Movistar',
         name_note=('Colombia Telecomunicaciones S.A. E.S.P. BIC (Coltel, brand Movistar), 100% Millicom since 27 Apr 2026 '
                    '(Telefónica 67.5% bought 6 Feb 2026; La Nación 32.5% bought 27 Apr 2026, also dplnews 27 Apr 2026). Kept as a '
                    'separate row (Prof. Shen, 2026-12-09): no source read says the network or brand was merged into Tigo, though press '
                    'reports (Oct 2026, search only) say Movistar will be renamed Tigo; recheck in the follow-up pass'),
         share=V(16.84, CRC_COMP,
                 "CRC documento soporte (2000-41-7-16), p.14: 'Con corte a diciembre de 2024, COMCEL registraba una participación de "
                 "51,65% en número de accesos, mientras que TIGO y MOVISTAR participaban con 21,59% y 16,84%, respectivamente' "
                 "(verified). The same page says the SIC approved the full Tigo-Movistar integration (Resolución 94169, 13 Nov 2025), "
                 "putting the merged entity 'cercana a 39%'", 2024),
         launch=V(2024, TP_CO_5G,
                  "Telecompaper (26 Feb 2024): Claro, Tigo and Wom 'have followed Movistar (Telefonica) in announcing the activation "
                  "of their 5G networks in Colombia' (verified). Developing Telecoms (22 Feb 2024) had Movistar 'has begun the "
                  "deployment of 5G', with operation expected 'in the coming weeks'. Same year as census04 Claro (CRC: launch began Feb "
                  "2024)"),
         ran5=[], ran5_note=("no 5G RAN vendor named in a readable source. Nokia is named only by library.oapen.org (bot wall). "
                             "The joint Tigo-Movistar access network is held in the UNIRED vehicle (per the cached search)"),
         ran4=[], ran4_note=("Huawei and Nokia for 2014 4G are named only by library.oapen.org (bot wall), and a CMS legal guide's 50% "
                             "Huawei figure covers 'principal operators' collectively: not coded"),
         gov=[],
         gov_note=("no government holder since 27 Apr 2026, when Millicom bought La Nación's 32.5% (El Colombiano, 27 Apr 2026: the "
                   "government 'deja de tener participación en la compañía', Millicom 'se queda con el 100%'; verified). Before that "
                   "La Nación – Ministerio de Hacienda held 32.5% (32.49984282%, Coltel interim statements Jun 2022, per the "
                   "cached search). " + MILLICOM_NOTE),
         gov_dropped=[],
         core=ND('no 5G core or NSA EPC vendor named; Huawei appears only in a May 2020 trial'),
         first_contract=ND("the earliest dated 5G item is a May 2020 Huawei trial with the Ministry of Health (SAMENA, per the search; "
                           "not read). The June 2023 Tigo-Movistar alliance is between operators"),
         vendor_operates=ND("no managed services found; Nokia's Nov 2020 software covers OSS provisioning")),
    # ------------------------------------------------------------------ Mexico: Movistar
    dict(region=LA, country='Mexico', operator_name='Movistar',
         name_note=('Pegaso PCS, S.A. de C.V. (Movistar México), Telefónica; sale to OXIO/Newfoundland Capital Management agreed '
                    'Apr 2026, pending'),
         share=V(15.5, IFT_COMP25,
                 "IFT Reporte de Información Comparable de Planes y Tarifas de Servicios Móviles 2025, Cuadro 1 'Porcentaje de "
                 "participación en el mercado del servicio móvil de telefonía' al segundo trimestre de 2024: AT&T 14.9%, Movistar "
                 "15.5%, Telcel 56.1%, OMV 13.5% (verified). Same table as census04 Telcel", 2024),
         subs=V(21106510, IFT_PRELIM_1T25,
                "IFT Actualización del Reporte de Datos Oportunos a marzo 2025, Tabla 5 'Líneas activas del servicio móvil de telefonía "
                "a marzo 2025': TELEFÓNICA / MOVISTAR / PEGASO PCS, S.A. DE C.V. 21,106,510 (verified)", '2025-03'),
         launch=V(2022, RCR_MX_LAUNCH,
                  "RCR Wireless (19 Dec 2022): Movistar's 5G 'was activated in Ciudad de Mexico, Culiacan and Hermosillo'; 'the first "
                  "operator in the country to launch 5G for both postpaid and prepaid customers'; 'Movistar is using AT&T's network "
                  "infrastructure for the provision of 5G in Mexico' (verified)"),
         ran5=[], ran5_note=("Movistar has no RAN of its own for 5G: it uses AT&T México's network infrastructure (RCR Wireless, 19 Dec "
                             "2022, verified). AT&T's RAN vendors belong to Mexico|AT&T. 'Nokia (and Huawei)' is named only by "
                             "library.oapen.org (bot wall)"),
         ran4=[], ran4_note="no 4G RAN vendor in a readable source (only personal LinkedIn profiles and PowerTec, not cited)",
         gov=tef_gov('Telefónica, S.A. -> Pegaso PCS, S.A. de C.V. (Movistar México); percentage of the operating subsidiary not stated'),
         gov_note=("Telefónica parent rows reused from core1/core2. Pending sale: OXIO and Newfoundland Capital Management agreed to buy "
                   "Movistar Mexico for $450 million, 'subject to regulatory approval' (RCR Wireless, 10 Apr 2026, verified). On "
                   "closing, the Telefónica rows leave the chain"),
         gov_dropped=[],
         core=ND("no vendor named; under the AT&T agreement each company keeps its own core network (RCR Wireless, May 2024, per the search)"),
         first_contract=ND('no 5G vendor contract; the 2019 AT&T capacity agreement is between operators'),
         vendor_operates=ND('AT&T México provides capacity as an operator, not as an equipment vendor')),
    # ------------------------------------------------------------------ Peru: Movistar
    dict(region=LA, country='Peru', operator_name='Movistar',
         name_note=('Telefónica del Perú S.A.A. (brand Movistar; now Integratel Perú), 99.3% sold by Telefónica Hispam to Integra '
                    'Tec International Inc. on 13 Apr 2025'),
         share=V(19.81, OSIPTEL_Q1,
                 "OSIPTEL (Q1 2026): 'Movistar con 19.81 %' of 39.4 million lines, counting lines that 'enviaron, recibieron o "
                 "consumieron activamente datos, llamadas o mensajes' in the previous three months (verified). Same release as "
                 "census02 Entel and census04 Claro. OSIPTEL's Oct 2025 release (Q2 2025, a different line basis) gave 24.58%", 2026),
         launch=ND("not found. La República (13 Apr 2021): the MTC authorised Movistar's 5G NSA 'sobre redes existentes', and it 'es una "
                   "fase previa al lanzamiento del 5G en su real magnitud' (verified). Customer availability is not stated. The census "
                   "row's Jul 2021 is not confirmed. 3.5 GHz rollout from Dec 2025 (per search)"),
         ran5=[], ran5_note="no 5G RAN vendor named; Ericsson appears only in a Sep 2019 trial (per search)",
         ran4=[], ran4_note='no 4G RAN vendor named in a readable source',
         gov=[],
         gov_note=("no government holder. Andina (13 Apr 2025): Telefónica Hispam sold 'la totalidad de las acciones' (99.3%) of "
                   "Telefónica Perú to Integra Tec International Inc. (verified). Integra Tec is not identified as state-owned. "
                   "Telefónica's SEPI and PIF stakes left the chain at the sale"),
         gov_dropped=[],
         core=ND('no 5G core vendor named'),
         first_contract=ND("the only 5G vendor item is an Ericsson trial in Trujillo, Sep 2019 (cached search; source not read)"),
         vendor_operates=ND("Amdocs (OSS/BSS since 2014) does not operate the network")),
    # ------------------------------------------------------------------ Colombia: Tigo
    dict(region=LA, country='Colombia', operator_name='Tigo',
         name_note=('Colombia Móvil S.A. E.S.P. (Tigo), wholly owned by UNE EPM Telecomunicaciones S.A., 100% Millicom since 29 Jan 2026'),
         share=V(21.59, CRC_COMP,
                 "CRC documento soporte (2000-41-7-16), p.14: 'TIGO y MOVISTAR participaban con 21,59% y 16,84%, respectivamente' "
                 "of accesses, Dec 2024 (verified); full integration with Movistar approved 13 Nov 2025", 2024),
         launch=V(2024, TP_CO_5G,
                  "Telecompaper (26 Feb 2024): Tigo (Millicom) among the operators 'announcing the activation of their 5G networks in "
                  "Colombia', after winning 3.5 GHz spectrum at end-2023 (verified)"),
         ran5=[], ran5_note=("no commercial 5G RAN vendor named. Nokia was 'the sole vendor' in the Dec 2020 Medellín 5G SA trial (not "
                             "the commercial network). The joint network with Movistar is in the UNIRED vehicle"),
         ran4=[], ran4_note=("Parallel Wireless open RAN for rural 4G (Jan 2024) appears only in Capacity and Fierce, which refused or "
                             "404'd our fetches: not coded"),
         gov=[],
         gov_note=("no government holder since 29 Jan 2026: Millicom 'was awarded 100% of the EPM's remaining shares in UNE EPM "
                   "Telecommunicaciones' on 27 Jan 2026; 'The transaction closed on January 29, 2026' (Millicom Q4 2025 release, "
                   "verified). Before that EPM, which is wholly owned by the Municipality of Medellín (local government), held about "
                   "50% less one share of UNE. " + MILLICOM_NOTE),
         gov_dropped=[],
         core=ND("Nokia's 5G core (Cloud Mobile Gateway, Cloud Mobility Manager) is documented only for the Dec 2020 trial"),
         first_contract=V('2020-12-02', NOKIA_TIGO_CO,
                          "Nokia release (Espoo, 2 Dec 2020; reposted 24 Feb 2021): 'Nokia selected by Tigo to perform the first 5G "
                          "indoor and outdoor trial in Latin America' in Medellín; 'Nokia is the sole vendor in this trial' (verified). "
                          "Trial agreement (precedent: census06 Mobily/Batelco trial and MoU dates)"),
         vendor_operates=ND("Millicom mentions 'reliance on third parties to operate and maintain parts of the network' (20-F risk "
                            "factors) without naming a vendor or Colombia")),
    # ------------------------------------------------------------------ Guatemala: Tigo
    dict(region=LA, country='Guatemala', operator_name='Tigo',
         name_note='Comunicaciones Celulares S.A. (Tigo Guatemala), wholly owned by Millicom since Nov 2021 (per search)',
         share=ND("no readable regulator figure: SIT's end-2024 split (Tigo 55.97%) appears only via bnamericas (refuses fetches) and an "
                  "eSIM site (not cited), as for census04 Claro Guatemala. Tigo's own count (11.6m, Dec 2024) is in the 20-F part "
                  "we could not read"),
         launch=V(2022, EMISORAS_GT,
                  "Emisoras Unidas (7 Jul 2022): Tigo became 'el primer operador de telefonía en ofrecer 5G en Guatemala'; users "
                  "could use 5G at no extra cost, with new plans; first phase at the Cayalá (from 8 Jul), Miraflores and Oakland Mall "
                  "experience centres, compatible phones to connect automatically in a second phase in July (verified)"),
         ran5=[], ran5_note=("no Guatemala-specific vendor; Millicom's 20-F lists 'Huawei, Ericsson, Nokia' as group-wide 'key suppliers "
                             "of equipment and software for our existing networks' (verified), without country or generation"),
         ran4=[], ran4_note='no Guatemala-specific vendor',
         gov=[], gov_note=MILLICOM_NOTE, gov_dropped=[],
         core=ND('no 5G core vendor named'), first_contract=ND('no dated 5G vendor agreement found'),
         vendor_operates=ND('no managed-services operation of the network found')),
    # ------------------------------------------------------------------ El Salvador: Tigo
    dict(region=LA, country='El Salvador', operator_name='Tigo',
         name_note='Telemóvil El Salvador, S.A. de C.V. (Tigo El Salvador), wholly owned by Millicom (per search)',
         share=ND("SIGET publishes no operator split that we found. The World Bank country diagnostic (Apr 2025) gives Tigo 28% "
                  "with no stated period. Millicom's 3.1m (Dec 2024) is in a 20-F/annual-report part we could not read. Follow-up"),
         launch=V(2025, TP_SV,
                  "Telecompaper (3 Nov 2025): Tigo El Salvador 'has announced the launch of its commercial 5G service', initially for "
                  "about 600,000 users with 'compatible devices' (verified)"),
         ran5=[], ran5_note="no El Salvador-specific vendor named",
         ran4=[], ran4_note="no El Salvador-specific vendor named (Millicom's group-wide key suppliers: Huawei, Ericsson, Nokia)",
         gov=[], gov_note=MILLICOM_NOTE, gov_dropped=[],
         core=ND("Ericsson's dual-mode 5G core replacement (Fierce, refused) is described for other Millicom markets"),
         first_contract=ND('no dated 5G vendor agreement found'),
         vendor_operates=ND('no managed-services operation of the network found')),
    # ------------------------------------------------------------------ Puerto Rico: Liberty
    dict(region=LA, country='Puerto Rico US Virgin Islands', operator_name='Liberty',
         name_note=('Liberty Communications of Puerto Rico / Liberty Mobile (former AT&T Puerto Rico and USVI), indirect wholly '
                    'owned subsidiary of Liberty Latin America; USVI unit 96%'),
         share=ND("the Negociado de Telecomunicaciones publishes no operator split that we found (as census04 Claro). Count in subs"),
         subs=V(679300, LILA_10K25,
                "Liberty Latin America 10-K 2025, operating data at 31 Dec 2025: Liberty Puerto Rico 679,300 mobile subscribers "
                "(519,800 postpaid, 159,500 prepaid) (verified); Puerto Rico and USVI together. Definition (Liberty PR annual report "
                "2024): active SIM cards, with non-paying customers dropped after 90 days of inactivity", '2025-12-31'),
         launch=V(2020, NIMB_PR,
                  "News is my Business (29 Jun 2020): AT&T launched 5G with 58 towns covered and 'Customers will have access to the "
                  "faster service in San Juan, Aguadilla, Aibonito, Arecibo, Mayagüez, Ponce and Rincón'; 'seven phones and a "
                  "hotspot' available (verified). Liberty Latin America took over this AT&T network in late 2020 (per search), so "
                  "the launch is the predecessor's. Census row: Jun 2020"),
         ran5=[], ran5_note=("Samsung vRAN/Open RAN was only tested: the companies 'have successfully tested both vRAN and Open RAN' "
                             "(Samsung, 3 Dec 2024, verified), with no commercial deployment stated. No other vendor named"),
         ran4=[], ran4_note='no 4G RAN vendor named in a readable source',
         gov=[], gov_note=LLA_NOTE + ". Liberty PR is 'an indirect wholly-owned subsidiary of Liberty Latin America' (Liberty PR annual report 2024, verified)",
         gov_dropped=[],
         core=ND("no 5G core vendor named; Liberty PR was 'investing to build a new mobile core' (annual report 2024). Ericsson 5GC "
                 "work appears only in a personal LinkedIn profile"),
         first_contract=ND('no dated 5G vendor agreement found; the Samsung item (Dec 2024) is a test'),
         vendor_operates=ND('no managed-services operation of the network found')),
    # ------------------------------------------------------------------ Costa Rica: Liberty Latin America
    dict(region=LA, country='Costa Rica', operator_name='Liberty Latin America',
         name_note=('Liberty Telecomunicaciones de Costa Rica LY, S.A. (Liberty Costa Rica), majority owned by Liberty Latin America '
                    '(80% per the search; a further 8.5% from the minority owner closed 30 Jan 2026, 10-K 2025)'),
         share=V(40.2, SUTEL_25,
                 "SUTEL Estadísticas del sector de telecomunicaciones 2025, Gráfico 14 'Distribución de suscripciones al servicio de "
                 "telefonía móvil por operador': 2025 Liberty 40.2%, Kölbi 38.1%, Claro 21.8%; text 'al cierre de 2025 ... Liberty "
                 "encabeza la participación con un 40,2 %' (verified). Same table as census04 Claro", 2025),
         subs=V(2194300, LILA_10K25,
                "Liberty Latin America 10-K 2025, operating data at 31 Dec 2025: Liberty Costa Rica 2,194,300 mobile subscribers "
                "(1,180,100 postpaid, 1,014,200 prepaid) (verified)", '2025-12-31'),
         launch=V(2026, ERIC_CR_2026,
                  "Ericsson (3 Mar 2026): Liberty 'announces the commercial launch of the first sites of its 5G network in Costa Rica "
                  "across multiple regions', with 'thousands of provisioned subscribers' (verified). The Jul 2025 SA switch-on (GSA, "
                  "DCD) is not shown to be commercial. Census row: Mar 2026"),
         ran5=[R('Ericsson', 'not_disclosed', ERIC_CR_2025,
                 "Ericsson (15 Jul 2025): six-year contract with Massive MIMO AIR 3255, millimetre-wave AIR 5322, Radio 4432 and RAN "
                 "Processor 6655 for 'over 1,400 sites', 'covering the entire national territory', in 700 MHz, 3.5 GHz and 26 GHz "
                 "(verified). No 'sole' or exclusive wording, so share not_disclosed")],
         ran4=[], ran4_note='no 4G RAN vendor named in a readable source',
         gov=[], gov_note=LLA_NOTE + '. The Costa Rica minority owner is not identified as state-owned',
         gov_dropped=[],
         core=V('Ericsson', ERIC_CR_2025,
                "Ericsson (15 Jul 2025): 'The project involves the deployment of the dual-mode 5G Core solution' on Ericsson Cloud "
                "Native Infrastructure (verified)"),
         first_contract=V('2025-07-15', ERIC_CR_2025,
                          "announcement date of the six-year Ericsson 5G contract (Ericsson, 15 Jul 2025; the signing date is not stated, "
                          "June 2025 per the cached search) (verified)"),
         vendor_operates=ND("Ericsson's scope runs 'from the planning ... to deployment including testing and post-deployment "
                            "support' (verified); not managed services")),
    # ------------------------------------------------------------------ Cayman Islands: FLOW
    dict(region=LA, country='Cayman Islands', operator_name='FLOW',
         name_note='Cable & Wireless (Cayman Islands) Limited (brand Flow), C&W Communications, Liberty Latin America',
         share=ND("OfReg's Cayman Islands ICT Statistics publish total mobile handsets (130,710 in 2024) but no operator split; no FLOW "
                  "count found"),
         launch=V(2024, CWC_KY_5G,
                  "C&W release (13 Jun 2024): 'Flow recently switched on the first of its 5G cell towers'; customers 'need to have a 5G "
                  "device with SIM Card, a 5G plan' and to be 'in an area currently covered by 5G' (verified). Census row: Jun 2024"),
         ran5=[], ran5_note='no 5G RAN vendor named',
         ran4=[], ran4_note="no 4G RAN vendor named (Huawei appears only on an aggregator page)",
         gov=[], gov_note=LLA_NOTE, gov_dropped=[],
         core=ND('no 5G core or NSA EPC vendor named'), first_contract=ND('no dated 5G vendor agreement found'),
         vendor_operates=ND(
                           "Rule 2026-12-09 (Prof. Shen; same standard as batch2 FLOW Jamaica): coded only where a source shows the deal covers the current network. Was True. "
                           "FLAGGED (dated). C&W release (12 Jul 2016): Ericsson 'Three-year contract for managed services of the Flow "
                           "mobile network in the North Caribbean region', 'including operating and managing the Flow mobile network and "
                           "field services', with 'corrective and preventive maintenance of the mobile core and radio equipment' and a "
                           "NOC; markets include the Cayman Islands (verified). A renewal (May 2025 per the cached search) was not "
                           "verified. batch2 FLOW Jamaica (same contract) is coded ND")),
]
