"""Coder coding of the four-operator-limit backfill (batch backfill1; Prof. Shen), coded 2026-12-11 under the Stage 3 brief. Operators left
out of first-half countries (census rows 'check'): Brazil (Brisanet, Unifique, Veloso NET, iez!), Czechia (Nordic Telecom), Italy (Eolo,
OpNet), Romania (Telekom Romania Mobile). Verify log: 5g_expansion/verify_2026-12-11_backfill1.csv; pages read in data/5g_direct/backfill1/
(the Anatel file is the one saved in data/5g_direct/batch7/).

Batch notes:
- Inclusion rule applied (own radio network, paid 5G sold by 31 Dec 2026, MVNOs and private networks out, FWA-only in with 'fixed-wireless only'):
  coded main: Brisanet (2023), Unifique (2023), Veloso NET (2023, see below), iez! (2026), Eolo (2025, FWA only), OpNet (2021, FWA only, business
  since sold to WindTre), Telekom Romania Mobile (2023, since absorbed by Vodafone Romania). CHECKED_NOT_ADDED: Czechia|Nordic Telecom.
- Brazil shares use the batch7 method: Anatel open data, mobile accesses by economic group, Sep 2026, all product types incl. M2M, total
  281,693,871 (read directly from the file saved in data/5g_direct/batch7/): BRISANET 1,179,131 (0.42%), UNIFIQUE 381,525 (0.14%). Veloso NET
  and iez! have no row in that file (Veloso has an SCM licence, not SMP; iez!'s first 5G sales were April 2026): share ND, no subs.
- Veloso NET: Mobile Time/Teletime (27 Nov 2023) call it 'not a mobile operator but an Internet provider' (SCM licence): the SIM plans work only
  in the locality. It runs its own 4G and 5G NSA network (two Huawei cores) on secondary 700 MHz / 2.6 GHz spectrum and sold a 5G postpaid plan
  at R$50 a month by 27 Nov 2023, so it meets 'own radio network + paid 5G'. Coded main, flagged as a question (SCM licence, secondary spectrum).
  Launch year 2023 is the year of the earliest page showing the paid plan; the first-sale date was not found (a Jan 2023 Teletime piece describes
  only a Huawei/Veloso '4G e 5G' connectivity project).
- iez! (ex-Cloud2U): 5G mobile operation began 18 Apr 2026 in Itau de Minas (MG), plans sold by the partner ISP NetSpeed on iez!'s network
  (Teletime 7 May 2026). Core ND: Ericsson was chosen for access and core in Oct 2022 for a lab/reference network, but a May 2024 'Core as a
  Service' deal with Algar covers charging, provisioning, NOC and data centre, so the commercial core vendor is not shown.
- Eolo: launch rule gives 2025 (official launch of the 5G 26 GHz FWA network, 27 Oct 2025, 300+ comuni). Punto Informatico quotes AGCOM for a 27.9%
  share of the FWA market: that is not a mobile share, so share is ND and the figure is only in the note.
- OpNet (ex-Linkem): 5G standalone FWA sold nationally from 2021 (Ericsson via Linea EDP, 28 Nov 2022). CorCom (5 Feb 2024): WindTre buys 100% of a NewCo
  with all OpNet's telecom activities (network, FWA spectrum); OpNet's 2026 L3 FWA sheet says the service runs on WindTre's 4G/5G network. Coded
  with the merger-style note (APT precedent, coded_batch_census14.py); its present network is WindTre's (question below).
- Telekom Romania Mobile: 5G on existing spectrum, official 14 Jun 2023 (notifications from April; prepaid and postpaid). Vodafone completed
  buying TKRM on 1 Oct 2025 (Digi took the prepaid business); wall-street.ro (27 May 2026): Vodafone Romania to merge with it at the end of 30 Jun
  2026. Government row: the Vodafone Group chain (e&), copied from coded_batch_core7.py's Vodafone Romania row. The OTE/Deutsche Telekom chain
  that owned TKRM until Oct 2025 was not coded (follow-up).
"""
from schema import G, ND, R, S, V, register

CODED_AT = '2026-12-11'
RETROFIT_AT = '2026-12-11'   # share-gap sweep B (Telekom Romania Mobile subs)

register(
    domains={
        'news': ['teletime.com.br', 'mobiletime.com.br', 'dplnews.com', 'minhaoperadora.com.br', 'gadget.ro', 'tuttotech.net',
                 'punto-informatico.it', 'lineaedp.it', 'corrierecomunicazioni.it', 'wall-street.ro', 'lupa.cz'],
        'government': ['anatel.gov.br'],
        'company': ['vodafone.com', 'opnet.it', 'report.telekom.com'],
    },
)

ANATEL_ZIP = 'https://www.anatel.gov.br/dadosabertos/paineis_de_dados/acessos/acessos_telefonia_movel.zip'
ANATEL_NOTE = ("computed from Anatel open data (Acessos_Telefonia_Movel_2026_2S_Colunas.csv, read directly 2026-12-11), mobile accesses at Sep 2026 "
               "by economic group, all product types incl. M2M, as for Vivo/Claro/TIM/Algar (coded_batch7.py): {who}; total 281,693,871")
BRI_16A = 'https://teletime.com.br/16/08/2023/brisanet-inicia-comercializacao-de-servicos-5g/'
BRI_NOV = 'https://teletime.com.br/03/11/2023/brisanet-ja-comercializa-servico-movel-em-24-cidades/'
BRI_HW = 'https://teletime.com.br/12/05/2022/brisanet-adquire-primeiras-erbs-da-huawei-para-implementacao-do-5g/'
BRI_CORE = 'https://teletime.com.br/04/07/2022/brisanet-vai-utilizar-4g-para-atrair-base-de-clientes-para-o-5g/'
UNI_MO = 'https://www.minhaoperadora.com.br/2023/11/unifique-anuncia-o-lancamento-da-sua-rede-5g-no-sul.html'
UNI_T24 = 'https://teletime.com.br/10/04/2024/5g-impulsiona-vendas-de-banda-larga-da-unifique/'
UNI_TG = 'https://blog.telegeography.com/5g-progress-report-brazil'
UNI_ZTE = 'https://dplnews.com/?p=189519'
UNI_CORE = 'https://teletime.com.br/10/08/2023/unifique-deixa-5g-para-fim-do-ano-e-vai-reduzir-expansao-de-rede-de-fibra/'
VEL = 'https://teletime.com.br/27/11/2023/para-viabilizar-projeto-movel-com-huawei-veloso-net-utiliza-espectro-secundario/'
IEZ_MAY = 'https://teletime.com.br/07/05/2026/iez-estreia-5g-interior-minas/'
IEZ_ERI = 'https://teletime.com.br/19/10/2022/entrante-no-5g-cloud2u-escolhe-ericsson-como-fornecedora-para-acesso-e-core/'
IEZ_ALGAR = 'https://convergenciadigital.com.br/internet/iez-ex-cloud2u-fecha-parceria-de-core-de-rede-5g-com-a-algar-telecom'
EOLO_PI = 'https://www.punto-informatico.it/eolo-annuncia-servizio-fwa-5g-1-gbps/'
EOLO_TT = 'https://www.tuttotech.net/news/2025/10/27/eolo-rete-fwa-5g-1-gbps.html/amp'
OPN_EDP = 'https://www.lineaedp.it/rubriche/case-history/opnet-sceglie-la-tecnologia-5g-core-di-ericsson'
OPN_CC = 'https://www.corrierecomunicazioni.it/telco/windtre-accordo-per-lacquisizione-di-opnet-sprint-al-5g-standalone/'
OPN_PDF = 'https://opnet.it/wp-content/uploads/2026/02/FWA-5G-L3-descrizione-servizio-base_2026.02.19_V2.pdf'
TK_GADGET = 'https://gadget.ro/telekom-mobile-anunta-disponibilitatea-oficiala-a-tehnologiei-5g-in-bucuresti-si-alte-10-orase-din-tara/'
TK_WS = 'https://www.wall-street.ro/articol/it-and-c/fuziunea-vodafone-telekom-se-finalizeaza-ce-trebuie-sa-stie-clientii.html'
TK_VF = 'https://www.vodafone.com/news/newsroom/corporate-and-financial/acquisition-of-telekom-romania-completes'
VODAFONE_AR = 'https://reports.investors.vodafone.com/view/500231330/239/'
E_AND_AR = 'https://www.eand.com/content/dam/eand/assets/docs/annual-report/2025/eand-integrated-annualreporten.pdf'

CHECKED_NOT_ADDED = {
    'Czechia|Nordic Telecom': ("Not added: no 5G NR service found. Lupa.cz (13 Sep 2018) reports it would launch on 1 Oct 2018 a fixed-wireless 'first 5G "
                               "internet at home' (Nordic 5G, CZK 395/month) on its 2017 3.7 GHz licence, a '5G ready' LTE network (4G launched Mar 2018 per "
                               "TeleGeography/Lupa), not 5G NR; no later 5G NR launch source found. Its 3.7 GHz allocation (2017 and 2020 auctions) was "
                               "transferred to O2 Czech Republic per a CTU notice (reported by Lupa.cz), so it no longer has its own 5G radio spectrum. "
                               "Question for Prof. Shen: does a '5G'-branded LTE fixed-wireless product count? (Lupa.cz, 13 Sep 2018, "
                               "https://www.lupa.cz/aktuality/nordic-telecom-v-cesku-v-rijnu-spusti-5g-internet-bez-datoveho-omezeni/)"),
}

OPERATORS = [
    # ------------------------------------------------------------------ Brazil
    dict(region='Latin America & Caribbean', country='Brazil', operator_name='Brisanet',
         name_note='Brisanet Servicos de Telecomunicacoes S.A. (listed B3; Ceara)',
         network_model='own_network', wholesale_network='not_applicable',
         network_model_note="census row: own_network. Teletime (3 Nov 2023): 'comercializacao de seus servicos moveis por rede propria 4G e 5G em 24 cidades' (verified)",
         parent_group=('independent', "founders' group: José Roberto Nogueira 33.00% of ordinary shares plus relatives, free float 21.12%, shareholder agreement with the founding partners (InvestNews); no telecom group controls it (parentA 2026-12-11)"),
         share=V(0.42, ANATEL_ZIP, ANATEL_NOTE.format(who='BRISANET 1,179,131 (0.42%)'), 2026),
         share_source='regulator',
         subs=V(1179131, ANATEL_ZIP, 'Anatel open data, Sep 2026: mobile accesses of the BRISANET economic group, all product types incl. M2M', '2026-09'),
         launch=V(2023, BRI_16A,
                  "Teletime (16 Aug 2023): 'A Brisanet comecou nesta semana a comercializacao de servicos moveis 5G no Nordeste. A operacao teve pontape inicial em duas "
                  "cidades - Pereiro (CE) e Sao Miguel (RN)' (verified); 5G FWA from 25-26 Jul 2024 (not the launch year)"),
         ran5=[R('Huawei', 'not_disclosed', BRI_HW,
                 "Teletime (12 May 2022): contract of about R$230 million with Huawei 'para a compra das primeiras estacoes radio base (ERBs) para pilotos de 5G' "
                 "(verified); no share wording")],
         ran4=[], ran4_note="4G RAN vendor not collected: Teletime (12 May 2022) reports 400 LTE base stations at end-2021 without naming a vendor (follow-up)",
         core=V('Huawei', BRI_CORE,
                "Teletime (4 Jul 2022): 'Brisanet projeta ativar dois nucleos (core) para redes de quinta geracao ... (a empresa tem a Huawei como primeira "
                "fornecedora)' (verified); 'first supplier' wording, later changes not found"),
         first_contract=V('2022-03', BRI_HW,
                          "Teletime (12 May 2022): 'o negocio foi fechado em marco' (the ~R$230m Huawei contract for the first 5G base stations; month only, "
                          "verified)"),
         vendor_operates=ND('no source states a vendor operates the network'),
         gov=[], gov_dropped=[],
         gov_note="shareholder register not read; Verde Asset (asset manager) 5.42% in 2021 (Teletime 19 Oct 2021, not read); no state holder seen (follow-up: B3 reference form)"),

    dict(region='Latin America & Caribbean', country='Brazil', operator_name='Unifique',
         name_note='Unifique Telecomunicacoes S.A. (Santa Catarina); 5G through the 5G Sul consortium (Unifique 62.77% / Ligga 37.23% per TeleGeography)',
         network_model='own_network', wholesale_network='not_applicable',
         network_model_note="census row: own_network. Minha Operadora (9 Nov 2023): 'ativacao da sua rede propria pela cidade de Garuva' (verified)",
         parent_group=('independent', "Teletime (23 Nov 2026): controlling shareholder Unitá Participações holds 65.04% (founders' holding company); no telecom group controls it (parentA 2026-12-11)"),
         share=V(0.14, ANATEL_ZIP, ANATEL_NOTE.format(who='UNIFIQUE 381,525 (0.14%)'), 2026),
         share_source='regulator',
         subs=V(381525, ANATEL_ZIP, 'Anatel open data, Sep 2026: mobile accesses of the UNIFIQUE economic group, all product types incl. M2M', '2026-09'),
         launch=V(2023, UNI_MO,
                  "Minha Operadora (9 Nov 2023): launch 'no proximo sabado (11)' in Garuva (SC) with a store selling 'planos combinados de celular e banda larga' "
                  "(verified); TeleGeography: 'launch 5G mobile technology on November 11, 2023, in Garuva' (verified); Teletime (10 Apr 2024) says combined sales "
                  "rose 'desde novembro de 2023'. 5G SA pilot network"),
         ran5=[R('ZTE', 'not_disclosed', UNI_ZTE,
                 "DPL News (19 Apr 2023, citing Estadao): 'A Unifique contratou a chinesa ZTE para fornecer equipamentos para a rede 5G' (verified); no share wording")],
         ran4=[], ran4_note="4G RAN vendor not collected (follow-up)",
         core=V('ZTE', UNI_CORE,
                "Teletime (10 Aug 2023): 'core de rede da ZTE que exigiu investimento de US$ 5 milhoes' (verified)"),
         first_contract=ND("DPL News (19 Apr 2023): the ZTE deal 'teria sido firmado' during President Lula's China trip the previous week (hedged, via Estadao); no contract date stated"),
         vendor_operates=ND('no source states a vendor operates the network'),
         gov=[], gov_dropped=[],
         gov_note="shareholder register not read; no state holder seen. Partner in 5G Sul: Ligga Telecom (formerly Copel Telecom); not checked (follow-up)"),

    dict(region='Latin America & Caribbean', country='Brazil', operator_name='Veloso NET', sample_status_note='regional licence',
         name_note='Veloso.NET (Amazonas regional ISP, small provider; SCM licence)',
         network_model='own_network', wholesale_network='not_applicable',
         network_model_note=("census row: own_network. Mobile Time (27 Nov 2023): runs 5G NSA and 4G on secondary 700 MHz and 2.6 GHz spectrum with 'dois cores e todos os outros "
                             "equipamentos da Huawei'; 'nao tem licenca de SMP, mas de SCM' - SIM plans work only in the locality (verified)"),
         parent_group=('not_yet_collected', 'parentA 2026-12-11: no operator, regulator or press page read names Veloso NET owners (BNamericas names Junior Veloso as founder/CEO only; registry aggregators not usable)'),
         share=ND("not in Anatel's mobile accesses file (Sep 2026): no SMP licence, an SCM provider; Teletime (4 Jan 2023): Veloso Net 'nao apresenta base no banco de dados da Anatel'"),
         launch=V(2023, VEL,
                  "Mobile Time/Teletime (27 Nov 2023): 'Tambem tem plano pos-pago com 5G por R$ 50 mensais' (verified). Year of the earliest page showing a paid 5G plan; "
                  "the first-sale date was not found"),
         ran5=[R('Huawei', 'not_disclosed', VEL,
                 "same page: 'Com dois cores e todos os outros equipamentos da Huawei' for its 4G/5G network; generation not stated, so the 'all' wording is coded to 4G only")],
         ran4=[R('Huawei', 'all', VEL,
                 "Mobile Time (27 Nov 2023): 'Com dois cores e todos os outros equipamentos da Huawei' (whole 4G/5G network, no generation; coded to 4G only; verified)")],
         core=V('Huawei', VEL, "same page: 'Com dois cores e todos os outros equipamentos da Huawei' (two cores; 5G NSA, so the cores serve the 4G/5G NSA network; verified)"),
         first_contract=ND('no 5G supply contract date found; Teletime (4 Jan 2023) reports a Huawei/Veloso Net 4G and 5G connectivity project'),
         vendor_operates=ND('no source states a vendor operates the network'),
         gov=[], gov_dropped=[], gov_note='no ownership source read; no state holder seen (follow-up)'),

    dict(region='Latin America & Caribbean', country='Brazil', operator_name='iez!',
         name_note='iez! telecom (formerly Cloud2U, Grupo Greatek)',
         network_model='wholesale', wholesale_network='not_applicable',
         network_model_note=("coordinator 2026-12-11: wholesale (partner ISPs sell the mobile service on iez!'s network; census row said own_network). Teletime (7 May 2026): 5G mobile operation in Itau de Minas 'em parceria com a NetSpeed'; partner ISPs 'vendem servicos "
                             "moveis utilizando infraestrutura e capacidade de rede fornecidas por outra empresa' (iez!'s network; verified)"),
         parent_group=('not_yet_collected', "Teletime (19 Oct 2022): Cloud2U is 'parte do Grupo Greatek'; parentA 2026-12-11: searches found no page naming Greatek's owners"),
         share=ND("not in Anatel's mobile accesses file (Sep 2026): 5G operation began only on 18 Apr 2026 and the plans are sold by the partner ISP NetSpeed"),
         launch=V(2026, IEZ_MAY,
                  "Teletime (7 May 2026): 'iniciou uma operacao movel 5G em Itau de Minas (MG) em parceria com a NetSpeed ... A operacao comecou em 18 abril ... A NetSpeed passou "
                  "a comercializar planos moveis com franquias de 50 GB e 100 GB' (verified); one town, a very small start"),
         ran5=[R('Ericsson', 'not_disclosed', IEZ_ERI,
                 "Teletime (19 Oct 2022): Cloud2U 'escolheu a Ericsson como fornecedora para elementos de rede de acesso e nucleo (core)'; first phase a reference network and 5G lab. "
                 "Not shown that the commercial Itau de Minas RAN is Ericsson (a Jan 2024 report on the Highline tower deal said suppliers were still being chosen; not read)")],
         ran4=[], ran4_note='no 4G network: iez! holds only 5G-band licences',
         core=ND("Ericsson was chosen for the core in Oct 2022 for the lab, but iez! signed 'Core as a Service' with Algar in 2024 (charging, provisioning, NOC, data centre; Convergencia Digital 8 May 2024), so the commercial core vendor is not shown"),
         first_contract=V('2022-10-19', IEZ_ERI,
                          "Teletime (19 Oct 2022): Ericsson agreement for access and core network elements plus support, design, installation and integration services (first phase: reference "
                          "network and lab); verified. Announcement date"),
         vendor_operates=ND('no source states a vendor operates the network'),
         gov=[], gov_dropped=[], gov_note='no ownership source read; no state holder seen (follow-up)'),

    # ------------------------------------------------------------------ Italy
    dict(region='Western Europe', country='Italy', operator_name='Eolo', sample_status_note='fixed-wireless only',
         name_note='EOLO S.p.A. (Busto Arsizio), fixed-wireless ISP; 26 GHz 5G FWA network, also sold wholesale',
         network_model='own_network', wholesale_network='not_applicable',
         network_model_note="census row: own_network. Punto Informatico (27 Oct 2025): the RAN was supplied by Nokia and ZTE; EOLO's wholesale platform makes the service available to other operators (verified)",
         parent_group=('independent', 'Partners Group (Swiss private-equity manager, for its clients) took 75% in Oct 2021, founder Luca Spada keeps 25% through Cometa (Latham & Watkins, 2021); financial owner, no telecom group'),
         share=ND("fixed-wireless ISP with no mobile subscribers; Punto Informatico (27 Oct 2025) cites AGCOM for a 27.9% share of the FWA market, which is not a mobile share and is not coded"),
         launch=V(2025, EOLO_PI,
                  "Punto Informatico (27 Oct 2025): 'EOLO ha annunciato il lancio della nuova rete FWA 5G ... gia disponibile in oltre 300 Comuni ... per migliaia di famiglie e imprese' "
                  "(verified); TuttoTech (27 Oct 2025): 'ha annunciato ufficialmente il lancio della sua nuova rete FWA 5G a 1 Gbps' (verified). 26 GHz; earlier FWA offers were up to 300 Mbps"),
         ran5=[R('Nokia', 'not_disclosed', EOLO_PI, "Punto Informatico (27 Oct 2025): 'La tecnologia necessaria per l'infrastruttura di accesso radio, nota come RAN, e stata fornita da Nokia e ZTE' (verified); no split given"),
               R('ZTE', 'not_disclosed', EOLO_PI, "same sentence: RAN 'fornita da Nokia e ZTE' (verified); no split given")],
         ran4=[], ran4_note='EOLO is a fixed-wireless network; 4G/LTE FWA vendors not collected (follow-up)',
         core=V('Mavenir', EOLO_PI,
                "Punto Informatico (27 Oct 2025): 'Mavenir, 6WIND e Thales hanno invece fornito i componenti per la Core Network 5G' (verified); three suppliers of core components, "
                "no split given, so Mavenir (the only canonical vendor) is coded with 6WIND and Thales in the note"),
         first_contract=ND('no contract date found; TuttoTech: network built in about a year with Nokia, ZTE, Mavenir, 6WIND, Thales and Qualcomm'),
         vendor_operates=ND('no source states a vendor operates the network'),
         gov=[], gov_dropped=[],
         gov_note="owners per Latham & Watkins (2021): Partners Group 75% for its clients, Spada's Cometa 25%; no state holder found (dated, 2021; follow-up)"),

    dict(region='Western Europe', country='Italy', operator_name='OpNet',
         sample_status_note='fixed-wireless only; network transferred to WindTre, Aug 2024',
         name_note='OpNet S.p.A. (formerly Linkem); 5G standalone FWA, wholesale',
         network_model='own_network', wholesale_network='not_applicable',
         network_model_note=("census row: own_network, for the 2021 launch. CorCom (5 Feb 2024): WindTre buys 100% of a NewCo holding all OpNet's telecom activities; "
                             "OpNet's Feb 2026 L3 FWA sheet: service 'erogata su rete mobile 4G/5G del Gruppo WindTre' (verified)"),
         parent_group=('CK Hutchison', "the service is sold by WindTre (CK Hutchison): CK Hutchison release (1 Aug 2024) 'WINDTRE has completed the acquisition of OpNet' (100% of the company holding OpNet's business unit and assets, excluding Tessellis); OpNet S.p.A. itself keeps only Tessellis and wholesale (parentA 2026-12-11)"),
         share=ND('wholesale FWA operator with no mobile subscribers; no regulator share found'),
         launch=V(2021, OPN_EDP,
                  "Linea EDP (28 Nov 2022, Ericsson release): 'Nel 2021 ... OpNet - allora Linkem - e stato il primo operatore italiano ... a commercializzare su tutto il territorio "
                  "nazionale un servizio che utilizza l'architettura 5G standalone su banda di frequenza 3,5GHz' (verified); the 5G Core deployment began Sep 2021"),
         ran5=[], ran5_note='no RAN vendor named on the pages read (Linea EDP names only the Ericsson 5G Core)',
         ran4=[], ran4_note='not collected (OpNet was Linkem; FWA LTE vendors not researched)',
         core=V('Ericsson', OPN_EDP,
                "Linea EDP (28 Nov 2022): OpNet 'ha scelto la tecnologia 5G Core dual-mode di Ericsson'; 'Ericsson fornira a OpNet l'intero cloud-native 5G Core' (verified)"),
         first_contract=ND('Linea EDP gives only that the 5G Core deployment began in Sep 2021; no contract date'),
         vendor_operates=ND('no source states a vendor operates the network'),
         gov=[], gov_dropped=[],
         gov_note="no shareholder source read for OpNet; the network and FWA spectrum went to WindTre (CK Hutchison), which holds no state stake (follow-up)"),

    # ------------------------------------------------------------------ Romania
    dict(region='Central Asia & Eastern Europe', country='Romania', operator_name='Telekom Romania Mobile',
         sample_status_note='merged into Vodafone Romania, Jun 2026',
         name_note="Telekom Romania Mobile Communications S.A. (brand Telekom Mobile; OTE group until Oct 2025)",
         network_model='own_network', wholesale_network='not_applicable',
         network_model_note="census row: own_network; 5G 'folosind spectrul existent' (existing spectrum). Vodafone took the post-paid side on 1 Oct 2025 (verified)",
         parent_group=('Vodafone', "Vodafone completed the acquisition of TKRM on 1 Oct 2025 (Vodafone, verified; prepaid business to Digi) and Vodafone Romania absorbed it at end-Jun 2026 (wall-street.ro 27 May 2026: 'vor fuziona la finalul zilei de 30 iunie 2026'); OTE/Deutsche Telekom owned it before"),
         share=ND("no regulator figure read: ANCOM's end-2025 release lists only Orange, Digi and Vodafone, and ancom.ro failed our fetch (TLS); no per-operator TKRM figure found"),
         subs=V(3517000, 'https://report.telekom.com/annual-report-2025/management-report/development-of-business-in-the-operating-segments/europe.html',
                "Deutsche Telekom Annual Report 2025, Europe segment table 'Romania - Mobile customers' (thousands): 3,517 at Dec 31 2024 (3,798 at Dec 31 2023; 0 at Dec 31 2025 after "
                "the 1 Oct 2025 sale); DT's definition: 'one mobile communications card corresponds to one customer' (SIM cards incl. non-human use; last count before the sale). "
                "Parent's own report, no share stated [sharesB 2026-12-11]", '2024-12-31'),
         launch=V(2023, TK_GADGET,
                  "gadget.ro (14 Jun 2023): Telekom Mobile 'ofera acces la tehnologia 5G in Bucuresti ... si in alte zece orase'; 'permite accesarea conectivitatii 5G atat pe cartela preplatita, cat si pe "
                  "abonament' (verified); first notifications from April 2023. Official launch 14 Jun 2023"),
         ran5=[], ran5_note='no RAN vendor read for the Telekom 5G network (operator press pages refuse our fetches; follow-up)',
         ran4=[], ran4_note='not collected (follow-up)',
         core=ND('no page read names the core vendor'),
         first_contract=ND('not found'),
         vendor_operates=ND('no source states a vendor operates the network'),
         gov=[G('United Arab Emirates', 'Emirates Telecommunications Group Company PJSC (e&)', 'state_owned_company', 17.005026, 'Vodafone Group Plc',
                'via_parent', '2026-03-31', VODAFONE_AR,
                "reused from coded_batch_core7.py (Vodafone Romania): the Vodafone filing names e& but does not call it state-owned; e&'s 2025 integrated annual report gives the "
                "Emirates Investment Authority 60%, ultimately controlled by the UAE Federal Government. Applies from the Oct 2025 acquisition",
                link_url=E_AND_AR, chain='Vodafone Group Plc -> Vodafone Romania S.A. (absorbed Telekom Romania Mobile Communications, Jul 2026); percentage not stated (group subsidiaries 100% unless indicated)')],
         gov_dropped=['Norges Bank 3.0004% of Vodafone Group Plc (2026-03-31; board seat not checked)'],
         gov_note="OTE/Deutsche Telekom chain (owner until Oct 2025: German state holders via DT, Hellenic holders in OTE) not coded; only the current Vodafone chain (follow-up)"),
]
