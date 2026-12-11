"""Coder coding of second-half census batch census35 (retailers on wholesale networks: Belarus MTS on beCloud; South Africa Afrihost on Comsol),
coded on 2026-12-11 under the Stage 3 brief. Verify log: 5g_expansion/verify_2026-12-11_census35.csv; pages read are in data/5g_direct/census35/.

Batch notes:
- Belarus|MTS: retail_on_wholesale on beCloud; launch 2026 (Onliner 3 Apr 2026: MTS 'сообщил о запуске мобильной связи пятого поколения', 1.1 thousand base
  stations, Minsk, Brest, Vitebsk, Gomel, Mogilev) under the life:) precedent (census33: 5G opened to subscribers counts; no separate fee stated). RAN/core
  'via beCloud' (beCloud row codes no vendor; Onliner names none). Share ND (no regulator split, as census33). Ownership: ComNews 2012 (and 2008) gives
  Beltelecom (RUP, state) 51% / MTS PJSC 49%: dated, no 2024-26 source found; Beltelecom coded state_owned_company 51% direct. MTS PJSC's 49% is not
  state. Whether MTS PJSC consolidates MTS Belarus was not found: parent_group not_yet_collected (question below). Census20 Russia|MTS: Sistema 42.09% of MTS PJSC, no state holder.
- South Africa|Afrihost: fixed-wireless only, retail_on_wholesale on Comsol. Launch 2026 (listed three Comsol products by 20 Aug 2026; 'already sells' by 10 Nov 2026;
  first-sale date unfound, as the Comsol row). Share ND (ISP, no mobile share), no subs stated. RAN/core copied 'via Comsol' (ZTE). Owners: MTN took 50.02% in 2014
  and announced its disposal in Jun 2016 (ITWeb); current shareholders not found, no government holder: gov [].
"""
from schema import G, ND, R, S, V, register

CODED_AT = '2026-12-11'
RETROFIT_AT = '2026-12-11'   # parent_group resolution (parentA)

register(
    domains={
        'news': ['comnews.ru', 'tech.onliner.by', 'techcentral.co.za', 'billionaires.africa', 'itweb.africa'],
    },
)

ONL_MTS = 'https://tech.onliner.by/2026/04/03/mts-zapuskaet-5g-set-dlya-svoix-abonentov'
CN12 = 'https://www.comnews.ru/content/66186/2012-06-01/mts-dozhidaetsya-shchedrogo-pokupatelya'
CN08 = 'https://www.comnews.ru/content/18787/2008-11-24/takaya-korova-nuzhna-samomu-belorussiya-sohranit-kontrol-v-mts'
BA = 'https://www.billionaires.africa/2026/08/20/two-south-african-billionaires-are-backing-a-new-5g-network/'
TC_AFH = 'https://techcentral.co.za/comsol-5g-network-pricing/288215/'
TC_MTN14 = 'https://techcentral.co.za/mtn-buys-controlling-stake-in-afrihost/190110/'
ITW_MTN16 = 'https://itweb.africa/article/mtn-to-dispose-shareholding-in-south-africas-afrihost/O2rQGqAnErLvd1ea'

OPERATORS = [
    dict(region='Central Asia & Eastern Europe', country='Belarus', operator_name='MTS',
         name_note='SOOO (Foreign LLC) MTS, Belarus (MTS Belarus); sells 5G on beCloud',
         network_model='retail_on_wholesale', wholesale_network='beCloud',
         network_model_note=("census row: retail_on_wholesale on beCloud (wholesale rule, Prof. Shen 2026-12-09). Onliner (3 Apr 2026): 'активное тестирование "
                             "совместно с инфраструктурным оператором beCloud стартовало в декабре 2025 года' (verified)"),
         parent_group=('independent', "Beltelecom (state) 51% controls; MTS PJSC 49% is not consolidated: MTS AR2019 financial overview 'MTS owns a 49% stake in MTS JLLC in Belarus, which is not consolidated' (parentA 2026-12-11)"),
         share=ND('no regulator or operator-stated share found: the Ministry (MPT) gives market totals only (census33 finding)'),
         launch=V(2026, ONL_MTS,
                  "Onliner (3 Apr 2026): 'Оператор МТС сообщил о запуске мобильной связи пятого поколения. Сообщается, что высокоскоростной интернет 5G доступен в "
                  "Минске, Бресте, Витебске, Гомеле и Могилеве благодаря 1,1 тысячи базовых станций' (verified). No separate 5G fee or option is stated, so 5G is "
                  "coded main under the launch rule (life:) precedent, census33); 3 Apr 2026"),
         ran5=[], ran5_note="via beCloud; the 5G radio network is beCloud's, coded once on the wholesale row (no vendor coded there; Onliner names no equipment vendor)",
         ran4=[], ran4_note="MTS Belarus's 4G RAN vendors not collected (follow-up)",
         core=ND("via beCloud (row Belarus|beCloud): no page read names the 5G core vendor. Onliner says only that MTS 'модернизировали опорную сеть' for 5G"),
         first_contract=ND("the network's vendor contract is beCloud's (row Belarus|beCloud)"),
         vendor_operates=ND("network operated by beCloud; not a retailer fact"),
         gov=[G('Belarus', 'Beltelecom (RUP Beltelecom)', 'state_owned_company', 51.0, 'SOOO MTS (MTS Belarus)', 'direct', '2012-06-01', CN12,
                "ComNews (1 Jun 2012, 'Досье'): 'Учредителями являются РУП \"Белтелеком\" (51%) и ОАО \"МТС\" (49%)' (verified); ComNews (24 Nov 2008): "
                "'контрольный пакет - за белорусским национальным оператором \"Белтелеком\", которым владеет государство' (verified). DATED: no 2024-26 source "
                "found confirming the split (follow-up: Belarus EGR / MTS PJSC AR)",
                link_url=CN08, owner_body='State of Belarus (Beltelecom is a republican unitary enterprise owned by the state; ComNews 2008)',
                owner_body_url=CN08, board_seat='not_checked')],
         gov_dropped=[],
         gov_note=("MTS PJSC's 49% is not state (Russia|MTS, census20: Sistema 42.09%, free float 52.043%, no state holder). Newer ownership figure not found; "
                   "2011-12 reports of Belarus offering its 51% for sale did not complete as far as the ComNews dossier shows")),

    dict(region='Africa', country='South Africa', operator_name='Afrihost', sample_status='main', sample_status_note='fixed-wireless only',
         name_note='Afrihost (Pty) Ltd, South African ISP; sells 5G-Advanced fixed wireless on Comsol',
         network_model='retail_on_wholesale', wholesale_network='Comsol',
         network_model_note=("census row: retail_on_wholesale on Comsol (wholesale rule, Prof. Shen 2026-12-09). billionaires.africa (20 Aug 2026): 'Afrihost has "
                             "listed three Comsol products, starting with an uncapped 25Mbps service at R275 a month, rising to R549 for 75Mbps and R875 for a "
                             "package including a router' (verified); TechCentral (10 Nov 2026): Afrihost 'already sells packages on the network' (verified)"),
         parent_group=('independent', "MTN took 50.02% in 2014 and sold it to the ISP's management team (TechCentral 23 Jun 2016: 'dispose of its 50,02% stake in Afrihost' 'to the Internet service provider's management team'); no telecom group owns it; later ownership changes not checked (parentA 2026-12-11)"),
         share=ND('not applicable: Afrihost is an ISP with no mobile subscriber share; no regulator share'),
         launch=V(2026, TC_AFH,
                  "billionaires.africa (20 Aug 2026): 'Afrihost has listed three Comsol products'; TechCentral (10 Nov 2026): Afrihost 'already sells packages on "
                  "the network' (Comsol's service 'becomes fully commercial in early September', billionaires.africa). First-paying-customer date not found "
                  "(as the Comsol row); 2026 holds on either source"),
         ran5=[R('ZTE', 'all', BA, "via Comsol (row South Africa|Comsol): billionaires.africa (20 Aug 2026): 'Comsol selected ZTE ... on a turnkey basis covering both the "
                 "core and the radio infrastructure' (verified); coded 'all' as on the Comsol row")],
         ran5_note='via Comsol; the network is Comsol\'s, coded once on the wholesale row (turnkey ZTE core and radio)',
         ran4=[], ran4_note='retailer has no RAN: the network is Comsol\'s (standalone 5G, no 4G anchor)',
         core=V('ZTE', BA, "via Comsol (row South Africa|Comsol): billionaires.africa (20 Aug 2026): ZTE 'on a turnkey basis covering both the core and the radio "
                "infrastructure'; 'The network runs a standalone 5G core without a 4G anchor' (verified)"),
         first_contract=ND("the network's vendor contract is Comsol's (row South Africa|Comsol)"),
         vendor_operates=ND("network operated by Comsol; not a retailer fact"),
         gov=[], gov_dropped=[],
         gov_note=("No government holder found. MTN held 50% plus one share from 2014 (TechCentral, 2 Jun 2014) and announced its 50.02% disposal on 24 Jun 2016 "
                   "(ITWeb); buyer not stated on the page read, and the current shareholder register was not found (follow-up). Nothing coded")),
]
