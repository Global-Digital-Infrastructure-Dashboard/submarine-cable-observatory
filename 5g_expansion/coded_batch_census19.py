"""Coder coding of second-half census batch census19 (Canada: Freedom Mobile / Vidéotron, Xplornet; Puerto Rico US Virgin Islands:
T-Mobile, Aeronet; Mexico: AT&T; 5 operators), coded on 2026-12-11 under Prof. Shen's schema (schema.py) and the Stage 3 brief.
Values come only from pages read at coding time; anything a page did not state is not_disclosed.
Per-fact log: 5g_expansion/verify_2026-12-11_census19.csv; copies of pages in data/5g_direct/census19/.

Batch notes:
- Shares: Mexico AT&T 14.9% from IFT's Reporte de Informacion Comparable 2025, Cuadro 1 (Q2 2024), the same table as census04 Telcel and census08
  Movistar; subs 23,011,171 (IFT, Mar 2025, preliminary). Canada: CRTC publishes only the top-three combined share (crtc.gc.ca refuses fetches), so
  Freedom/Videotron and Xplornet are ND. Puerto Rico: no operator split (census08 precedent), T-Mobile and Aeronet ND.
- Freedom Mobile / Videotron: one census row. Launch 2020 = Videotron (Samsung/Videotron release 15 Dec 2020); Freedom's own 5G launch (27 Jul 2023, cached
  answer, not read) is later. Core Samsung (5G NSA and 4G LTE core gateway, 19 Feb 2026); Ericsson's Jun 2024 EPC/IMS deal is not called 5G-specific (note).
  Quebecor Inc.'s own 5% holders were not readable, so 'no state holder' is not confirmed for it.
- Mexico AT&T launch: the 8-9 Dec 2021 'soft launch' is a deployment start with 50 devices; customer access is 2022 (El Financiero: 'since March';
  Xataka: 24 May, rental plans). Coded 2022; GSA/Wikipedia may say 2021. Nokia AirScale RAN (The Fast Mode, 12 Jul 2022). parent_group 'AT&T' (operators in two
  countries); core9 coded US|AT&T 'independent', which the coordinator may align.
- Puerto Rico T-Mobile: launch 2019 (3 Dec 2019, pre-orders, stores 6 Dec); census row's Apr 2020 is not the earliest date. DT chain reused from core9.
- Aeronet: no source shows 5G sold; launch ND (Wikipedia-only Sep 2021 date). Xplornet: FWA, Ericsson radio, 5G SA, core vendor not named; Stonepeak owns it,
  the Canada Infrastructure Bank is a creditor (not an equity holder per pages read).
"""
from schema import G, ND, R, V, register

CODED_AT = '2026-12-11'
RETROFIT_AT = '2026-12-11'   # parent_group resolution (parentA); vendV1: core searched again, still ND (note only)

register(domains={
    'government': ['ift.org.mx'],
    'company': ['videotron.com', 'samsung.com', 'ericsson.com'],
    'news': ['lightreading.com', 'newswire.com', 'newsismybusiness.com', 'telecompetitor.com', 'thelogic.co', 'theglobeandmail.com', 'prnewswire.com', 'mobilesyrup.com', 'thefastmode.com', 'rcrwireless.com', 'xataka.com.mx', 'elfinanciero.com.mx', 'samenacouncil.org'],
})

IFT_COMP25 = 'https://www.ift.org.mx/sites/default/files/contenidogeneral/usuarios-y-audiencias/reportedeinformacioncomparablemoviles2025.pdf'
IFT_PRELIM_1T25 = 'https://www.ift.org.mx/sites/default/files/contenidogeneral/estadisticas/actualizaciondelreporteinformacionpreliminar1t2025.pdf'
ATT_RCR = 'https://www.rcrwireless.com/20211209/5g/att-kicks-off-5g-rollout-mexico'
ATT_SAM = 'https://www.samenacouncil.org/samena_daily_news?news=93082'
ATT_XAT = 'https://www.xataka.com.mx/telecomunicaciones/at-t-5g-planes-precios-ciudades-cobertura-smartphones-compatibles-requisitos-para-conectarse-a-red-nueva-generacion'
ATT_FIN = 'https://www.elfinanciero.com.mx/empresas/2022/07/25/att-anda-de-manteles-5g-estrena-esta-red-en-5-ciudades-a-partir-de-hoy/'
ATT_NOK = 'https://www.thefastmode.com/technology-solutions/26157-nokia-at-t-mexico-partner-to-deliver-5g-strategic-evolution'

VT_SAM = 'https://www.samsung.com/global/business/networks/insights/press-release/1215-samsung-powers-videotron-5g-in-canada/'
VT_GLOBE = 'https://www.theglobeandmail.com/business/article-samsung-enters-canadian-5g-wireless-equipment-market-with-videotron/'
VT_CORE = 'https://corpo.videotron.com/en/pressroom/videotron-and-samsung-expand-partnership-through-5g-nsa-and-4g-lte-core-gateway'
VT_ERI = 'https://www.ericsson.com/en/press-releases/6/2024/ericsson-and-videotron-extend-long-standing-collaboration-enhancing-core-network-capabilities'
QBR_Q4 = 'https://www.prnewswire.com/news-releases/quebecor-inc-reports-consolidated-results-for-fourth-quarter-and-full-year-2025-302697645.html'
FREEDOM_MS = 'https://mobilesyrup.com/2019/01/14/freedom-mobile-huawei-network-equipment/'
CRTC_ND = ("the CRTC publishes only the three largest groups' combined share (cached answers: 86.9% in 2023); crtc.gc.ca and publications.gc.ca "
           "refuse our fetches, so no per-operator regulator figure could be read (as census18)")

XP_ERI = 'https://www.ericsson.com/en/press-releases/6/2021/9/ericsson-helps-xplornet-enable-5g-innovation-in-rural-new-brunswick'
XP_RCR = 'https://www.rcrwireless.com/20210924/5g/xplornet-launches-5g-sa-network-for-rural-canada'
XP_TC = 'https://www.telecompetitor.com/ericsson-helps-xplornet-enable-5g-in-rural-new-brunswick/'
XP_MS = 'https://mobilesyrup.com/2021/09/22/xplornet-launches-canadas-first-ever-rural-5g-standalone-network/'
XP_LOGIC = 'https://thelogic.co/briefing/rural-internet-provider-xplore-gets-creditor-protection-owing-over-113m-to-the-canada-infrastructure-bank/'

DT_AR = 'https://report.telekom.com/annual-report-2025/_assets/downloads/sha-to-our-shareholders-dtag-ar25.pdf'
TM_NIMB = 'https://newsismybusiness.com/t-mobile-launches-5g-network-across-p-r-vieques-and-culebra/'
TM_RCR = 'https://www.rcrwireless.com/20210816/5g/t-mobile-puerto-rico-5g-used-by-75-of-subscribers'

AE_NIMB = 'https://newsismybusiness.com/aeronet-invests-1-4m-for-new-broadband-licenses/'
AE_NW = 'https://www.newswire.com/news/aeronet-wins-new-licenses-to-unlock-5g-developments-21840254'
AE_LR = 'https://www.lightreading.com/fixed-wireless-access/aeronet-wireless-upgrades-network-with-tarana'

ND_OP = ND('no source read states that an equipment vendor operates or manages the mobile network')

OPERATORS = [
    dict(region='Latin America & Caribbean', country='Mexico', operator_name='AT&T',
         name_note='AT&T Conecta de México / AT&T Comercialización Móvil / AT&T Comunicaciones Digitales / Grupo AT&T Cellular (IFT groups them as AT&T, including its Unefon brand); AT&T Inc.',
         network_model='own_network', wholesale_network='not_applicable',
         network_model_note="census row: own_network; wiki note: RAN-sharing with Movistar. RCR Wireless (19 Dec 2022): 'Movistar is using AT&T's network infrastructure for the provision of 5G in Mexico' (read in census08); each keeps its own core",
         parent_group=('AT&T', "AT&T Inc. wholly owns the Mexican operating companies (IFT names them 'del grupo AT&T'); AT&T runs operators in the US and Mexico, so a telecom group by the Shen 2026-12-10 rule. NOTE: coded_batch_core9 gave US|AT&T 'independent'; the coordinator may align it to 'AT&T'"),
         share=V(14.9, IFT_COMP25, "IFT, Reporte de Informacion Comparable de Planes y Tarifas de Servicios Moviles 2025, Cuadro 1 'Porcentaje de participacion en el mercado del servicio movil de telefonia' al segundo trimestre de 2024: AT&T 14.9%, Movistar 15.5%, Telcel 56.1%, OMV 13.5% (verified in the saved text, data/5g_direct/census04/ift_comp.txt; same table as census04 Telcel and census08 Movistar). AT&T includes Unefon", 2024),
         share_source='regulator',
         subs=V(23011171, IFT_PRELIM_1T25, "IFT, Actualizacion del Reporte de Datos Oportunos a marzo de 2025, Tabla 5 'Lineas activas del servicio movil de telefonia a marzo 2025': AT&T (AT&T Conecta de Mexico, AT&T Comercializacion Movil, AT&T Comunicaciones Digitales, Grupo AT&T Celullar) 23,011,171 (verified in saved text). Preliminary data; active = traffic in the last 90 days", '2025-03'),
         launch=V(2022, ATT_FIN, "Customer access in 2022, not Dec 2021: RCR Wireless (9 Dec 2021): AT&T Mexico 'has started the deployment of its 5G network', 'already connected the first 50 mobile devices', coverage limited to two Mexico City districts, no word on customers (verified); SAMENA/TeleGeography: soft launch 8 Dec 2021, 'full launch' May 2022 (verified). El Financiero (25 Jul 2022): Mexico City, Guadalajara and Monterrey 'desde marzo pasado cuentan con acceso a la red de quinta generacion' (verified); Xataka (24 May 2022): 'La red 5G AT&T estara disponible en Mexico a partir del 24 de mayo', 'exclusiva para usuarios de planes de renta' (verified). Sources differ (March vs 24 May 2022); both are 2022. The census row/Wikipedia date of Dec 2021 is a deployment start, not shown to be paying-customer service (GSA may differ)"),
         ran5=[R('Nokia', 'not_disclosed', ATT_NOK, "The Fast Mode (12 Jul 2022): 'Nokia will provide equipment from its energy-efficient 5G AirScale RAN portfolio' to AT&T Mexico (verified); no share wording and no other RAN vendor named")],
         ran5_note="Ericsson appears only for AT&T Mexico's private 5G network (El Financiero / BNamericas search answers, not read), not the public RAN; not coded",
         ran4=[], ran4_note="The Fast Mode says the Nokia hardware 'would also support 3G and 4G LTE'; a capability, not a statement that Nokia is the 4G supplier, so not coded",
         gov=[], gov_note="No state holder: reused from coded_batch_core9 (AT&T Inc.; Vanguard 7.5% is the only holder above 5% found there); not re-read here",
         gov_dropped=[],
         core=ND("vendV1 2026-12-11: two further searches found no AT&T Mexico 5G core vendor; no 5G core or NSA EPC vendor named in any page read (Nokia's 2022 page mentions RAN only; the Nokia 5G IMS voice core in core9 concerns the US)"),
         first_contract=ND("The Fast Mode (12 Jul 2022) announces the Nokia partnership but does not say it is the first 5G supply contract, and the page date is a publication timestamp"),
         vendor_operates=ND_OP),
    dict(region='North America', country='Canada', operator_name='Freedom Mobile / Vidéotron',
         name_note='Vidéotron Ltd. (brands Vidéotron, Fizz, Freedom Mobile), 100% Quebecor Media Inc., itself 100% Quebecor Inc.; Freedom Mobile Inc. (bought from Shaw 3 Apr 2023) was liquidated into Vidéotron on 31 Dec 2025 (cached answer citing Vidéotron 20-F, not read)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('Quebecor', "Quebecor Inc. (home operator): Quebecor Media 100% of Vidéotron and Quebecor Inc. sole shareholder of Quebecor Media (Vidéotron 20-F 2024 explanatory notes, read via WebFetch); Quebecor is controlled by Pierre Karl Péladeau (2025 circular, per a search answer, not read)"),
         share=ND('no per-operator share: ' + CRTC_ND + "; Quebecor's Q4 2025 release states no share of the wireless market (it says only 'significant market share' and +311,000 mobile lines in 2025)"),
         launch=V(2020, VT_SAM, "Samsung/Vidéotron release (15 Dec 2020): 'Samsung Electronics Co., Ltd. and Videotron today announced the launch of 5G service to Videotron's users'; 'Montreal ... as the starting point of the 5G commercial rollout' (verified). Freedom Mobile's own 5G launch was 27 Jul 2023 (cached answer; not read), later than Vidéotron, so the row's first year is 2020"),
         ran5=[R('Samsung', 'not_disclosed', VT_SAM, "Samsung release (15 Dec 2020): 'Samsung has provided 5G RAN' on '600MHz, 700MHz, 2.6GHz and AWS' for Videotron's launch (verified); the 2019 contract covers Quebec and Ottawa (Globe and Mail, 13 Dec 2019, verified); no share wording")],
         ran5_note="Freedom Mobile's 5G RAN vendor is not stated on any page read: Shaw's CEO said (MobileSyrup, 14 Jan 2019) Freedom would 'continue to build and expand' its network with Nokia, 'a network compatible with future technologies, including 5G' (verified), a 2019 partnership statement, not a 5G supply statement, so Nokia is not coded",
         ran4=[], ran4_note='no 4G RAN vendor stated for Vidéotron (Samsung 2019 contract names LTE Advanced but no share; not coded as a whole-network vendor); Freedom 4G: see ran5 note',
         gov=[], gov_note="No state holder found: the 2024 Vidéotron 20-F pages read give the chain Quebecor Inc. -> Quebecor Media -> Vidéotron (100% each); Quebecor Inc.'s own 5%+ holders were not read (the 2025 circular and Item 7 were not fetchable), so the absence of a 5% public-pension or state holder in Quebecor Inc. is not confirmed",
         gov_dropped=[],
         core=V('Samsung', VT_CORE, "Vidéotron/Samsung release (19 Feb 2026): Samsung 'has been selected by Videotron ... to modernize its network infrastructure with Samsung's 5G Non-Standalone (NSA) and 4G LTE Core Gateway solution' (verified; coded as the NSA core named for 5G). Multi-vendor: Ericsson's 10 Jun 2024 five-year agreement covers Videotron's EPC and IMS (verified), but the page does not call that EPC 5G-specific"),
         first_contract=V('2019-12-13', VT_GLOBE, "Globe and Mail (13 Dec 2019): Samsung to supply 'equipment to Quebecor Media Inc.'s Videotron Ltd.' for 'LTE Advanced and fifth-generation cellular networks' in Quebec and Ottawa (verified); contract value undisclosed"),
         vendor_operates=ND_OP),
    dict(region='North America', country='Canada', operator_name='Xplornet', sample_status='main', sample_status_note='fixed-wireless only',
         name_note='Xplore Inc. (formerly Xplornet Communications Inc.); creditor protection (CCAA) from 10 Nov 2026 (The Logic / search answers)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network; fixed wireless broadband only',
         parent_group=('independent', "Controlled by Stonepeak, a US infrastructure investor ('main shareholder', The Logic, Nov 2026, verified): a financial owner, not a telecom group"),
         share=ND("fixed-wireless broadband provider with no mobile service: no regulator or company mobile share exists; " + CRTC_ND),
         launch=V(2021, XP_TC, "Telecompetitor (Sep 2021): 'Xplornet launched the network today' (22 Sep 2021), phased: it 'will start in New Brunswick and expand across that province during the next six months', up to 100 Mbps (verified); RCR Wireless: 'goes online first in Xplornet's home province of New Brunswick' (verified); Ericsson release 22 Sep 2021 (verified). The sources do not say in so many words that paying customers were connected that day; coded 2021 as an FWA launch (fixed-wireless-only row)"),
         ran5=[R('Ericsson', 'not_disclosed', XP_ERI, "Ericsson (22 Sep 2021): the network is 'powered by the industry-leading Ericsson Radio System'; 'Last year, Xplornet announced the selection of Ericsson as its 5G technology supplier' (verified); RCR Wireless: 'picked Ericsson as its radio partner' (verified); no share wording")],
         ran4=[], ran4_note='no 4G RAN vendor named in any page read',
         gov=[], gov_note="No state holder found: Stonepeak is the main shareholder (The Logic). The Canada Infrastructure Bank is a creditor (over $113M owed, notices of default on loans; The Logic, verified), not a shareholder, and no page read states an equity stake; federal/provincial programmes (Universal Broadband Fund) are funding. Full shareholder list not read",
         gov_dropped=[],
         core=ND("no source read names the 5G core vendor: Ericsson's release and RCR/Telecompetitor/MobileSyrup describe the radio side only (RCR: 'does not mention Ericsson's role in the core'); the network is called 5G standalone"),
         first_contract=V('2020-12', XP_RCR, "RCR Wireless (24 Sep 2021): Xplornet 'picked Ericsson as its radio partner' 'Last December' (i.e. Dec 2020); Ericsson: 'Last year, Xplornet announced the selection of Ericsson as its 5G technology supplier' (verified); month only, the selection announcement is not a read contract page"),
         vendor_operates=ND_OP),
    dict(region='Latin America & Caribbean', country='Puerto Rico US Virgin Islands', operator_name='T-Mobile',
         name_note='T-Mobile Puerto Rico LLC, a guarantor subsidiary in the T-Mobile US, Inc. group (search answer on SEC filings, not read; direct parent not stated); T-Mobile US is 52.6% owned by Deutsche Telekom',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('Deutsche Telekom', "T-Mobile US, Inc. (52.6% Deutsche Telekom, as coded_batch_core9 and parent_groups 'United States|T-Mobile US'); T-Mobile Puerto Rico is a T-Mobile US group company"),
         share=ND("the Negociado de Telecomunicaciones publishes no operator split that we found (as census08 Liberty, census04 Claro); T-Mobile US reports no Puerto Rico count. RCR Wireless (16 Aug 2021) gives only 'about 75%' of subscribers using 5G, no total or share"),
         launch=V(2019, TM_NIMB, "News is my Business (3 Dec 2019): T-Mobile 'announced 5G service across the island, including Vieques and Culebra'; customers 'could pre-order' the OnePlus 7T Pro 5G McLaren and Galaxy Note10+ 5G, in stores 6 Dec; 'Customers will not pay a penny more for access to the 5G network' (verified); RCR Wireless (16 Aug 2021): 'T-Mobile first turned on 5G in Puerto Rico at the end of 2019 on the 600 MHz band' (verified). The census row lists Apr 2020 first among several dates; 2019 is the earliest customer-usable date found"),
         ran5=[], ran5_note="no page read names T-Mobile Puerto Rico's RAN vendors: the News is my Business and RCR pages name only device makers. The national Ericsson/Nokia rows of coded_batch_core9 are not shown to cover Puerto Rico, so not copied",
         ran4=[], ran4_note='no 4G RAN vendor named in any page read',
         gov=[G('Germany', 'Federal Republic of Germany', 'government_ministry', 14.1, 'Deutsche Telekom AG', 'via_parent', '2025-12-31', DT_AR,
                '', parent_pct=52.6, chain='Deutsche Telekom AG 52.6% of T-Mobile US (itself listed; treasury shares taken into account) -> T-Mobile Puerto Rico (percentage of the Puerto Rico company not stated)'),
              G('Germany', 'KfW', 'state_holding_company', 14.2, 'Deutsche Telekom AG', 'via_parent', '2025-12-31', DT_AR,
                'the annual report describes the Federal Republic as an indirect shareholder via KfW', parent_pct=52.6,
                chain='Deutsche Telekom AG 52.6% of T-Mobile US (itself listed; treasury shares taken into account) -> T-Mobile Puerto Rico (percentage of the Puerto Rico company not stated)')],
         gov_note="Reused from coded_batch_core9 (T-Mobile US): same figures, date and source (DT annual report 2025); not re-read here",
         gov_dropped=[],
         core=ND("no 5G core or NSA EPC vendor for Puerto Rico named in any page read (core9's T-Mobile US row is also ND)"),
         first_contract=ND("no Puerto Rico-specific 5G supply contract; core9 has no coded first-contract date for T-Mobile US"),
         vendor_operates=ND_OP),
    dict(region='Latin America & Caribbean', country='Puerto Rico US Virgin Islands', operator_name='Aeronet', sample_status='check',
         sample_status_note=('fixed-wireless only; check list (user, 2026-12-11): no dated paid 5G offer found, only the 2022 2.5 GHz '
                             'licences and a 2025 Tarana FWA upgrade; row kept, outside the main sample'),
         name_note='AeroNet Wireless Broadband LLC (AeroNet PR), Puerto Rican fixed wireless / fibre ISP',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network; FWA',
         parent_group=('not_yet_collected', "parentA 2026-12-11 recheck (aeronetpr.com/about, press releases): Villarini is founder/CEO but no page states ownership; no page read states AeroNet's owner (News is my Business and Light Reading name only 'AeroNet President Gino Villarini' and 'the local Puerto Rican company')"),
         share=ND("fixed-wireless/fibre ISP with no mobile service; no regulator or company mobile share exists (the Negociado de Telecomunicaciones publishes no operator split, as census08 Liberty)"),
         launch=ND("no page read shows 5G service sold to customers: AeroNet's 4 Oct 2022 release says the 2.5 GHz licences from FCC Auction 108 are 'allowing AeroNet to expand into 5G' as 'part of a multi-year, multi-million-dollar project to deploy 5G technologies' (future work); Light Reading (22 Aug 2025) describes the Tarana upgrade as 'next-generation Fixed Wireless Access (ngFWA)' and never uses '5G'. The census row's Sep 2021 date comes from Wikipedia only (not citable). Launch year left ND (search for the Sep 2021 source suggested)"),
         ran5=[], ran5_note="no 5G RAN vendor named: Tarana Wireless ngFWA (G1 platform, Light Reading 22 Aug 2025, verified) is not called 5G by the source, so not coded; Siklu 60 GHz 'gigabit 5G fixed wireless' (2018 vendor label, search answer, not read) is a vendor's marketing term",
         ran4=[], ran4_note='no 4G RAN vendor; AeroNet has no mobile network on any page read',
         gov=[], gov_note="No state holder named on any page read; ownership not stated by the pages (the 2022 and 2025 pages name no owner)",
         gov_dropped=[],
         core=ND('no 5G core vendor named on any page read'),
         first_contract=ND('no 5G supply contract on any page read; the Tarana upgrade (Aug 2025) is not described as 5G'),
         vendor_operates=ND_OP),
    # NEXT
]
