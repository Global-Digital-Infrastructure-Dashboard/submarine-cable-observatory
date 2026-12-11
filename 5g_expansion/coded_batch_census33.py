"""Coder coding of second-half census batch census33 (Belarus: beCloud wholesale network and retailer life:); Brunei: retailers DST, imagine,
Progresif on the UNN wholesale network; 5 operators), coded on 2026-12-11 under the Stage 3 brief. Verify log: 5g_expansion/verify_2026-12-11_census33.csv.

Batch notes:
- Brunei: DST, imagine, Progresif copy UNN's vendor rows 'via UNN' (Huawei not_disclosed, unverified advertorial; core ND). Launch 2023 (AITI joint release,
  22 Jun 2023). Shares ND (AITI publishes no per-operator shares found). Gov: only Progresif has a source ('government-linked company under Darussalam
  Assets'): Darussalam Assets coded, pct ND. DST and imagine ownership is stated by no citable page: gov [] (follow-up). UNN's 100% Government figure is
  not copied because no page read says the Government holds the retailers directly.
- Belarus: beCloud wholesale, launch 2026, no RAN vendor coded (Irteya named only as a partner; coordinator 2026-12-11), core ND, state holding unconfirmed (50%
  Tsepkalo claim / 51% investigative-outlet snippet; gov []). life:) main: launched to subscribers 1 Apr 2026; no source states a separate 5G fee, coded main
  under the launch rule. Turkcell owns 100% of BeST since Dec 2022 (Interfax), so no Belarus state holder; Turkey's TVF BTIH 26.2% / TWF reused from coded_batch2.
- vbr.ru (20 Oct 2026) '199-299 rubles' MTS 5G is MTS RUSSIA (Minцifry, rubles, Kommersant), not Belarus. MTS Belarus launched 5G to subscribers 3 Apr 2026 (Onliner,
  myfin); A1 Belarus had not launched by 26 May 2026 (Onliner). Not edited here: the coordinator should reconsider MTS Belarus pilot_only.
"""
from schema import G, ND, R, S, V, register

CODED_AT = '2026-12-11'

AITI23 = 'https://aiti.gov.bn/news/2023/5th-generation-5g-mobile-services-now-available-nationwide/'
UNN_ABOUT = 'https://unn.com.bn/index.php/about'
UNN_AFF = 'https://unn.com.bn/affiliate-partners'
PROG_ABOUT = 'https://www.progresif.com/about-us'
HUAWEI_ADV = 'https://digitalmag.theceomagazine.com/advertorial-huawei-technologies-brunei/'

register(
    vendors=['Irteya'],
    domains={
        'government': ['aiti.gov.bn'],
        'company': ['unn.com.bn', 'progresif.com', 'imagine.com.bn', 'dst.com.bn', 'becloud.by', 'interfax.com'],
        'news': ['digitalmag.theceomagazine.com', 'tech.onliner.by', 'reform.news', 'primepress.by', 'myfin.by', 'nashaniva.com', 'devby.io'],
    },
)


def brunei_retail(name_note, who):
    return dict(region='Asia-Pacific', country='Brunei', name_note=name_note,
                network_model='retail_on_wholesale', wholesale_network='UNN',
                network_model_note=("census row: retail_on_wholesale on UNN (wholesale rule, Prof. Shen 2026-12-09). AITI joint release (22 Jun 2023): "
                                    "'Unified National Networks Sdn Bhd (UNN), Datastream Digital Sdn Bhd (DST), Imagine Sdn Bhd (imagine) and Progresif Sdn Bhd "
                                    "(Progresif)' announced '5G services is now available, starting on 22 June 2023' (verified). " + who),
                share=ND('AITI publishes no operator-level subscription shares or counts that could be found; the only figure seen (DST ~78%, Oxford '
                         'Business Group 2016 citing Ericsson) is third-party and 10 years old'),
                launch=V(2023, AITI23, "AITI/UNN/DST/imagine/Progresif joint press release (22 Jun 2023): '5G services is now available, starting on "
                         "22 June 2023' (verified, WebFetch). Same date on UNN's page https://unn.com.bn/brunei-darussalam-is-5g-ready (verified)"),
                ran5=[R('Huawei', 'not_disclosed', HUAWEI_ADV, "via UNN (row Brunei|UNN): Huawei advertorial, UNVERIFIED (403 at UNN coding time, not re-read); "
                        "no share, RAN scope not stated")],
                ran5_note="via UNN; the 5G network is UNN's, coded once on the wholesale row (UNN's own Single RAN rollout began 2020; no source names the radio vendor)",
                ran4=[], ran4_note="retailer's own 4G RAN not applicable: the mobile network is UNN's",
                core=ND("via UNN (row Brunei|UNN): UNN names Ericsson a 'major strategic supplier' for parts of its core (IMS), but no source names the 5G core or NSA EPC vendor"),
                first_contract=ND("the network's vendor contract is UNN's (row Brunei|UNN)"),
                vendor_operates=ND("network operated by UNN (row Brunei|UNN); not a retailer fact"))


OPERATORS = [
    dict(brunei_retail("Datastream Digital Sdn Bhd (DST); sells 5G on UNN", "DST is named in the release and on UNN's partner pages"),
         operator_name='DST',
         parent_group=('independent', 'No source read states DST\'s owner; not a foreign telecom group as far as the sources show (follow-up)'),
         gov=[], gov_dropped=[],
         gov_note=("No page read states who owns DST (UNN, AITI, invest.gov.bn pages do not; DST's own About page 404; a Wikipedia-derived page "
                   "says Darussalam Assets and PowerTec says the royal family, neither citable). Ownership unverified: follow-up search; "
                   "Darussalam Assets is the likely holder (all Brunei telcos are in its group per Wikipedia-derived pages)")),
    dict(brunei_retail("imagine Sdn Bhd (formerly Telekom Brunei, TelBru); sells 5G on UNN", "imagine is named in the release"),
         operator_name='imagine',
         parent_group=('independent', 'No source read states imagine\'s owner; not a foreign telecom group as far as the sources show (follow-up)'),
         gov=[], gov_dropped=[],
         gov_note=("No page read states who owns imagine (imagine.com.bn/about-us has no ownership wording). Wikipedia-derived search results list "
                   "Darussalam Assets and UNN, and one infobox mentions a pending sale to Ooredoo (not confirmed): none citable. Follow-up search")),
    dict(brunei_retail("Progresif Sdn Bhd (formerly Progresif Cellular, B-Mobile); sells 5G on UNN", "Progresif is named in the release"),
         operator_name='Progresif',
         parent_group=('independent', "Progresif describes itself as 'a government-linked company under Darussalam Assets' (state holding company, not a telecom group)"),
         gov=[G('Brunei', 'Darussalam Assets Sdn Bhd', 'state_holding_company', None, 'Progresif Sdn Bhd', 'direct', '2026-12-11', PROG_ABOUT,
                "Progresif's About page (verified): 'a government-linked company under Darussalam Assets in Brunei Darussalam'; UNN's affiliate-partners "
                "page repeats it (verified). Percentage not stated (Wikipedia-derived pages say 100%, not citable): pct ND. State link: UNN says UNN "
                "is '100% wholly owned by His Majesty's Government of Brunei Darussalam' and a government-linked company under Darussalam Assets",
                link_url=UNN_ABOUT)],
         gov_dropped=[],
         gov_note="Darussalam Assets is coded as the holder, as its relation to the Government is stated only through UNN's page; percentage ND"),

    # ------------------------------------------------------------------ Belarus
    dict(region='Central Asia & Eastern Europe', country='Belarus', operator_name='beCloud',
         name_note="Limited Liability Company 'Belarusian Cloud Technologies' (TM beCloud), the unified infrastructure operator; 4G/5G network used by the mobile operators",
         network_model='wholesale', wholesale_network='not_applicable',
         network_model_note=("census row: wholesale 5G network (Prof. Shen, 2026-12-09). Nasha Niva (1 Apr 2026): 'The technical basis for the network is "
                             "provided by the infrastructure operator beCloud'; reform.news (2 Apr 2026): 'The network is being launched in stages in "
                             "partnership with unified infrastructure operator beCloud'; beCloud (dev.by, 1 Apr 2026): it 'gave all operators the "
                             "opportunity to provide services to their subscribers'. life:) and MTS sell 5G on it; A1 had not launched by 26 May 2026 (Onliner)"),
         parent_group=('independent', 'Belarusian infrastructure operator established by presidential decree (Dec 2012); no telecom group controls it. Owners not '
                       'stated by any citable source (see gov_note)'),
         share=ND('not applicable: beCloud is a wholesale infrastructure operator with no retail subscribers'),
         launch=V(2026, 'https://becloud.by/customers/ob-lte-advanced/',
                  "beCloud, Unified 4G/5G network page: 'Сеть 5G запущена с начала 2026 года' (verified, WebFetch). reform.news (2 Apr 2026) quotes beCloud's "
                  "CEO: 'we ensured the operation of the 5G network from Jan. 1, 2026'; myfin.by (6 Oct 2026): launched in Minsk, Gomel, Brest, Vitebsk and "
                  "Mogilev 'в январе 2026 года' (Grodno later). Retail operators announced to subscribers on 1 Apr (life:) and 3 Apr 2026 (MTS); "
                  "year 2026 either way. SA/NSA: beCloud says the radio network 'может работать в архитектуре как NSA, так и SA' (Onliner 29 Jun 2026)"),
         ran5=[],  # coordinator 2026-12-11: Irteya row removed: a named partner for 'further deployment and operation', not shown supplying equipment (DirecTV census31 precedent)
         ran5_note=("Irteya is the only vendor any page read names for beCloud's 5G; no share wording. Huawei/ZTE/Ericsson/Nokia/Samsung are not named for beCloud by "
                    "any page read (a search answer mentioning Huawei for beCloud was a 2020 pilot reference, not read)"),
         ran4=[], ran4_note="beCloud's 4G LTE-Advanced RAN vendors not collected (follow-up)",
         gov=[], gov_dropped=[],
         gov_note=("Ownership not stated by any citable page read: becloud.by About page and the Ministry (mpt.gov.by) news item name no owners. "
                   "The Insider (5 May 2021) reports as a claim by Valery Tsepkalo that 'beCloud 50% belongs to the state, and 50% to the Cypriot "
                   "offshore company SABSICCA HOLDINGS'; Belarus Investigative Center is said to give 51% to the state via the National Centre of "
                   "Traffic Exchange (search snippet; page 403). Neither is a stated source; a state stake would qualify (5% or more) but the holder "
                   "and percentage are unconfirmed, so not coded (follow-up: Belarus EGR extract)"),
         core=ND("no page read names the 5G core vendor; beCloud says only that the radio network can run NSA or SA"),
         first_contract=ND('no dated 5G vendor contract found'),
         vendor_operates=ND('no managed-services deal found')),

    dict(region='Central Asia & Eastern Europe', country='Belarus', operator_name='life:)',
         name_note='CJSC Belarusian Telecommunications Network (BeST), brand life:); sells 5G on beCloud',
         network_model='retail_on_wholesale', wholesale_network='beCloud',
         network_model_note=("census row: retail_on_wholesale on beCloud (wholesale rule, Prof. Shen 2026-12-09). reform.news (2 Apr 2026): 'The network is "
                             "being launched in stages in partnership with unified infrastructure operator beCloud'; Nasha Niva (1 Apr 2026): 'The technical "
                             "basis for the network is provided by the infrastructure operator beCloud'"),
         parent_group=('Turkcell', "Turkcell İletişim Hizmetleri A.Ş. holds 100% of BeST since Dec 2022 (Interfax, 12 Dec 2022: Turkcell 'has assumed 100% "
                       "ownership of the shares'); Turkcell's site lists BeST/life:) among its subsidiaries"),
         share=ND('no regulator or operator-stated share found: the Ministry (MPT) and Onliner pages searched give market totals only'),
         launch=V(2026, 'https://tech.onliner.by/2026/04/01/life-obyavil-o-zapuske-seti-5g-v-belarusi',
                  "Onliner (1 Apr 2026): 'Оператор Life сообщил о запуске мобильной связи пятого поколения — 5G', more than 1,000 base stations, certain Android "
                  "models; Nasha Niva (1 Apr 2026): 'The first operator to open access to this technology for its subscribers was the company life:)'; "
                  "users saw the 5G icon about a week earlier. Reform.news (2 Apr 2026): 'Life has become the first mobile operator to fully launch a "
                  "fifth-generation network in Belarus' (all verified). CHECK PAID OFFER: no page states a separate 5G fee or option; 5G is offered to the "
                  "operator's paying subscribers on their tariffs (Onliner 13 Aug 2026: life:) expanded 5G roaming), so coded main under the launch rule "
                  "(paying customers could use 5G)"),
         ran5=[],
         ran5_note="via beCloud; the 5G radio network is beCloud's, coded once on the wholesale row (no vendor coded there: Irteya is a named partner only)",
         ran4=[], ran4_note="life:)'s 4G RAN vendors not collected (follow-up); its 4G runs partly on the beCloud unified LTE network",
         gov=[G('Turkey', 'TVF Bilgi Teknolojileri İletişim Hizmetleri (TVF BTIH)', 'state_holding_company', 26.2, 'Turkcell İletişim Hizmetleri A.Ş.',
                'via_parent', '2025-12-31', 'https://www.turkcell.com.tr/en-en/about-us/investor-relations/corporate-governance/shareholder-structure/detail',
                "Same figure, date and source as coded_batch2 (Turkcell): TVF BTIH holds 26.2% of Turkcell, wholly owned by the Türkiye Wealth Fund, and "
                "appoints 5 of 9 directors including the chair. Turkcell's 100% of BeST: Interfax, 12 Dec 2022 (verified). Not re-read here",
                link_url='https://www.sec.gov/Archives/edgar/data/1071321/000110465924060657/tkc-20231231x20f.htm', parent_pct=100.0,
                chain='Türkiye Wealth Fund -> TVF BTIH (26.2% of Turkcell İletişim Hizmetleri A.Ş.) -> Turkcell, 100% of CJSC BeST (life:)) since Dec 2022',
                board_seat='yes'),
              G('Turkey', 'Türkiye Wealth Fund (TVF)', 'sovereign_wealth_fund', 100.0, 'TVF BTIH', 'via_parent', '2025-12-31',
                'https://www.sec.gov/Archives/edgar/data/1071321/000110465924060657/tkc-20231231x20f.htm',
                "Same as coded_batch2 (Turkcell): Turkcell's filing calls TWF 'the wealth fund of the Republic of Türkiye' and its ultimate parent",
                parent_pct=26.2, chain='TWF 100% of TVF BTIH -> 26.2% of Turkcell -> Turkcell 100% of BeST', board_seat='yes')],
         gov_note=("Belarus's own state sold its last 20% of BeST to Turkcell in Dec 2022 (Interfax: Turkcell 'has assumed 100% ownership'), so no Belarusian "
                   "government holder remains. The Turkish state is reached through Turkcell as in coded_batch2; the 2020 Sorainen/PrimePress items "
                   "about TWF buying a minority of BeST concern TWF's Turkcell purchase and are not a direct holding. Newer Turkcell filing than "
                   "the 2023 20-F not read (follow-up)"),
         gov_dropped=[],
         core=ND("via beCloud (row Belarus|beCloud): no page read names the 5G core vendor"),
         first_contract=ND("the network's vendor contract is beCloud's (row Belarus|beCloud)"),
         vendor_operates=ND("network operated by beCloud; not a retailer fact")),
]
