"""Researcher coding of second-half census batch census02 (Peru, Bermuda, Japan, Fiji, Iceland; 5 operators), coded in-session
on 2026-12-08 from the cached stage 3 searches in data/5g_expansion_searches.jsonl (keys cen|share|..., cen|ran|..., cen|core|...,
cen|gov|...) under Prof. Shen's revised schema (schema.py), following 5g_expansion/stage3_coding_brief.md. Values come only from the
cited source; anything a source didn't state is not_disclosed. Every coded value was checked against the primary page at coding
time; the per-fact log is 5g_expansion/verify_2026-12-08_census02.csv (copies of fetched pages and PDFs in data/5g_direct/census02/).
Not cited at all: Wikipedia, personal LinkedIn profiles, Scribd, eSIM/aggregator sites (bermuda.fm, MarketScreener, Investing.com).

Batch notes:
- Shares are the regulators' own figures: OSIPTEL (Peru, lines with traffic, end Q1 2026), the Regulatory Authority of Bermuda
  (annual market analysis 2023-2024, subscriptions 2024), MIC Japan (quarterly data, end June 2026; Rakuten's share is its MNO
  share, MVNOs 18.6% are reported separately), Fjarskiptastofa (Iceland, total subscriptions end-2025). The cached search cited
  the Bermuda report from bermuda.fm, a third-party document repository; the same PDF (byte-identical) is on ra.bm and that is
  cited. Fiji's TAF publishes no operator split, so Digicel Fiji's share is not_disclosed.
- Launch years: Entel Peru's first commercial 5G was 5G NR fixed-wireless on its own 3.5 GHz spectrum (priced offer, Surquillo,
  Lima, March 2021); the census row's 'Mar 2020' (Wikipedia list) is not supported by any source read. Síminn is coded 2021 from its
  own Q2 and Q4 2021 releases (5G 'opened for traffic this autumn'; by year-end it 'covered most of the capital area'); neither says
  in so many words that paying customers used it in 2021 (flagged for the researcher).
- Digicel Fiji is NOT in the Digicel Group (O'Brien) chain: Telstra's 2026 financial report lists Digicel (Fiji) Pte Limited as 100%
  owned within Digicel Pacific, which Telstra PM Group acquired 100% in July 2022. The cached gov search's Digicel Group chain is
  wrong for Fiji, so the batch 7 Digicel template is not reused. The Australian Government holds 'equity-like securities' in Telstra
  PM Group (A$951m non-controlling interest at 30 Jun 2026; no voting rights or earnings) - not coded as a stake, flagged for the
  researcher.
- Síminn: from 1 Jul 2026 the telecom business sits in the subsidiary Síminn ehf. (formerly Síminn Rekstur ehf.) of the listed
  parent Ásar hf. (formerly Síminn hf.). The two largest pension holders are from their own major-holding notices of 30 Nov and
  1 Dec 2026: LSR (Pension Fund for State Employees) 9.99% meets the pension rule (law_coverage: the fund's site says its members'
  rights are governed by the Act on the Pension Fund for State Employees no. 1/1997; the Minister of Finance also appoints 4 of 8
  directors); Brú (municipal employees' fund) 11.43% was founded by agreement, not by law, and the Association of Local Authorities
  appoints 3 of 6 directors, so it is a pension_rule = partial row (not government-linked), as for BPOPF.
- Rakuten Mobile (researcher, 2026-12-08): coded as for Germany via Deutsche Telekom - one government_ministry row for the
  Government of Japan (Minister of Finance) holding 36.43% of Japan Post Holdings (30 Sep 2026, Japan Post's own shareholder table,
  stated_in_source), via_parent with the chain Japan Post Holdings 6.04% of Rakuten Group (Dec 2025) -> Rakuten Group 100% of
  Rakuten Mobile. Japan Post is not coded as a state_owned_company: the state holds a minority of it.
- New vendor name registered: Airspan (Rakuten 5G 1.7 GHz radios). 1Finity ('a Fujitsu offshoot', Light Reading) is coded as Fujitsu;
  Altiostar (acquired by Rakuten) is coded as Rakuten Symphony.
"""
from schema import G, ND, R, V, register

CODED_AT = '2026-12-08'

GNW = 'https://ml-eu.globenewswire.com/Resource/Download/'
SIMINN_Q2_2021 = GNW + 'eb48ed64-3657-4461-b45f-2055f3844e79'
SIMINN_Q4_2021 = GNW + '11e56ab2-e193-4f41-ad5f-7771804352e0'
LSR_FLAG = GNW + 'e2154a75-f35a-479f-b78b-7d7cbd434cec'
BRU_FLAG = GNW + '7f8a484f-f956-4baf-9be0-b614a2302274'
IS_STATS = ('https://assets.ctfassets.net/8k0h54kbe6bj/file-81cdc969-e8d5-46fa-bcaf-bb1a4fc1273e/d0c6fd9d8b5fc4f3302a2f5dc758f040/'
            'T%C3%B6lfr%C3%A6%C3%B0isk%C3%BDrsla__Fjarskiptastofu_2023_2025.pdf')
SIMINN_RESTRUCT = ('https://www.mfn.se/one/a/siminn/siminn-hf-fyrirhugadar-breytingar-a-skipuriti-felagsins-vegna-breytinga-a-'
                   'skipulagi-samstaedunnar-f316ddd5')

register(
    domains={
        'government': ['osiptel.gob.pe', 'ra.bm', 'soumu.go.jp'],
        'company': ['huawei.com', 'rakuten.com', 'rakuten.co.jp', 'japanpost.jp', 'samsung.com', 'cisco.com', 'digicelpacific.com',
                    'lsr.is', 'lifbru.is', 'telstra.com.au', 'almendral.cl'],
        'news': ['royalgazette.com', 'sdxcentral.com', 'lightreading.com', 'developingtelecoms.com', 'dplnews.com', 'telecomtv.com'],
    },
    overrides={
        # Fjarskiptastofa's statistics report, served from the island.is content CDN
        IS_STATS: 'government',
        # Síminn/Ásar releases and holders' major-holding notices (the funds writing about their own holdings), on GlobeNewswire's CDN
        SIMINN_Q2_2021: 'company', SIMINN_Q4_2021: 'company', LSR_FLAG: 'company', BRU_FLAG: 'company',
        SIMINN_RESTRUCT: 'company',
    },
    vendors=['Airspan'],
)

# ------------------------------------------------------------------ Peru
OSIPTEL_Q1 = ('https://www.osiptel.gob.pe/portal-del-usuario/noticias/mercado-peruano-alcanzo-los-39-4-millones-de-lineas-moviles-'
              'al-cierre-del-primer-trimestre-de-2026')
ENTEL_FWA = 'https://developingtelecoms.com/telecom-technology/wireless-networks/10835-entel-enters-the-5g-fray-in-peru.html'
# ------------------------------------------------------------------ Bermuda
RA_BM = 'https://www.ra.bm/reports/2023-2024-electronic-communications-sector-market-analysis'
ONE_ERICSSON = ('https://www.ericsson.com/en/press-releases/latin-america/2023/as-frontrunners-in-the-caribbean-one-communications-'
                'and-ericsson-launch-5g-in-bermuda')
# ------------------------------------------------------------------ Japan
MIC_Q1 = 'https://www.soumu.go.jp/main_content/001093189.pdf'
RAK_NEC = 'https://global.rakuten.com/corp/news/press/2019/0605_01.html'
LR_RAK_2026 = 'https://www.lightreading.com/open-ran/rakuten-faces-surge-in-4g-5g-costs-as-kddi-cuts-it-off'
SDX_RAK = 'https://www.sdxcentral.com/news/rakuten-mobile-delivers-its-virtualized-reality/'
RAK_HOLDERS = 'https://global.rakuten.com/corp/investors/stock/overview.html'
RAK_OVERVIEW = 'https://corp.mobile.rakuten.co.jp/english/about/overview/'
JP_POST = 'https://www.japanpost.jp/en/ir/stock/index10.html'
# ------------------------------------------------------------------ Fiji
DIGICEL_FJ = ('https://www.digicelpacific.com/news/the-dawn-of-5g-digicel-fiji-powers-up-parts-of-suva-nadi-lautoka-ushering-in-a-ne')
# ------------------------------------------------------------------ Iceland
SIMINN_ERIC_2019 = 'https://www.ericsson.com/en/news/2019/5/5g-and-massive-iot-in-iceland'
SIMINN_ERIC_2021 = 'https://www.ericsson.com/en/news/3/2021/icelands-siminn-selects-ericsson-5g'
LSR_HISTORY = 'https://www.lsr.is/en/about-lsr/history-of-lsr/'
BRU_BOARD = 'https://www.lifbru.is/en/about-bru-pension-fund/board'
ASAR_CHAIN = ("Ásar hf. (listed; formerly Síminn hf.) -> Síminn ehf. (telecom and media operations moved to the subsidiary Síminn "
              "Rekstur ehf. from 1 Jul 2026, Síminn hf. release 27 May 2026; renamed Síminn ehf., Ásar release 26 Nov 2026; "
              "percentage not stated in either)")

OPERATORS = [
    # ------------------------------------------------------------------ Peru
    dict(region='Latin America & Caribbean', country='Peru', operator_name='Entel', name_note='Entel Perú S.A. (Entel Chile group)',
         share=V(22.54, OSIPTEL_Q1,
                 "OSIPTEL (8 Jun 2026): mobile lines that carried traffic in the last three months, end Q1 2026, total 39.4m: Claro 33.35%, "
                 "Bitel 24.01%, Entel 22.54%, Movistar 19.81% (verified). OSIPTEL's end-2025 figure: Entel 19.2% of 38.2m (27 Feb 2026)", 2026),
         launch=V(2021, ENTEL_FWA,
                  "Developing Telecoms (10 Mar 2021): Entel 'has announced the launch of a 5G New Radio (NR) fixed-wireless broadband "
                  "offering' on its 3.5 GHz holdings at PEN150 a month (verified); DPL News (10 Mar 2021): FWA available in Surquillo, "
                  "Lima, mobile 5G still awaiting MTC approval for NSA. Commercial FWA counts as a launch. The census row's 'Mar 2020' "
                  "(Wikipedia list) is not supported by any source read"),
         ran5=[R('Huawei', 'not_disclosed', 'https://www.huawei.com/en/news/2024/7/first-dualband-aau',
                 "Huawei (25 Jul 2024): Entel Peru deployed Huawei's 2.3 GHz + 3.5 GHz dual-band AAU on its 5G network and 'uses dualband "
                 "AAUs to deploy 5G on a large scale' (verified); no share wording")],
         ran5_note="no other 5G RAN supplier named in any source read",
         ran4=[], ran4_note=("no 4G/LTE RAN vendor named with a generation; TelecomTV (Apr 2026) says Entel 'deployed a wireless network "
                             "using Meta AAU equipment' from Huawei, with no generation or share"),
         gov=[], gov_note=("Almendral S.A. holds 54.86% of Entel S.A. (Almendral integrated report 2025, 31 Dec 2025), and Almendral's "
                           "controlling group (78.42%) is the Matte, Fernández León, Hurtado Vicuña, Izquierdo and Gianoli family entities. "
                           "Entel's 2024 report: AFPs (pension fund administrators) 17.56% in aggregate, foreign investors 13.44%, no state "
                           "holder named. Entel Perú S.A. is held 100% within the Entel group (Entel 2024 report ownership chart: Entel "
                           "Internacional SpA, Entel Inversiones SpA and Entel Chile)"),
         gov_dropped=['Norges Bank Investment Management 2.45% of Empresa Nacional de Telecomunicaciones S.A. and 1.39% of Almendral S.A. '
                      '(2025-12-31; board seat not checked)'],
         core=ND('Huawei is named as 5GC supplier only in a personal LinkedIn profile (not cited)'),
         first_contract=ND('no dated 5G contract with a network vendor found'),
         vendor_operates=ND("no managed-services operation of Entel Peru's network found (TelecomTV 2026: Entel runs its own operations; "
                            "an SES satellite backhaul service is not network operation)")),
    # ------------------------------------------------------------------ Bermuda
    dict(region='Latin America & Caribbean', country='Bermuda', operator_name='One',
         name_note='One Communications Ltd (ATN International), Bermuda territory',
         share=V(52.0, RA_BM,
                 "Regulatory Authority of Bermuda, Annual Market Analysis 2023-2024 (29 Aug 2025): 'In 2024, One Communications and "
                 "Digicel held 52% and 44% of the market, respectively' (market share by subscription; 62,668 mobile subscriptions in "
                 "2024; verified). The report says only two providers were active, though the two shares sum to 96%", 2024),
         launch=V(2023, 'https://www.royalgazette.com/business/local-business/article/20231123/onecomm-offers-5g-mobile-network/',
                  "Royal Gazette (23 Nov 2023): OneComm's 5G network rolled out from Hamilton, 'initially accessible to Postpaid customers "
                  "with iPhone models 12 and newer' (verified); Ericsson (20 Dec 2023): 'the first commercial 5G network in Bermuda'"),
         ran5=[R('Ericsson', 'all', ONE_ERICSSON,
                 "Ericsson (20 Dec 2023): '100 percent of One Communications' 5G mobile network infrastructure in Bermuda is powered by "
                 "Ericsson's Radio Access Network (RAN) and Core Network solutions'; Ericsson Radio System, 5G NSA (verified)")],
         ran4=[], ran4_note="no 4G/LTE RAN vendor named (the 5G NSA network is 'supported by the existing infrastructure 4G network')",
         gov=[], gov_note=("ATN International, Inc. (Nasdaq-listed) 'owns a controlling interest in the Company' (One Communications annual "
                           "report 2019; percentage not stated, and One was later delisted from the BSX); no state holder named in the "
                           "One report or ATN's 2024 10-K"),
         gov_dropped=[],
         core=V('Ericsson', ONE_ERICSSON,
                "Ericsson (20 Dec 2023): 'Ericsson Cloud Core' products 'including Packet Core, Policy and Unified Data Management' for the "
                "5G NSA network, within the '100 percent' statement (verified)"),
         first_contract=ND('the Ericsson release (20 Dec 2023) gives no contract date'),
         vendor_operates=ND('no managed-services operation of the network found')),
    # ------------------------------------------------------------------ Japan
    dict(region='Asia-Pacific', country='Japan', operator_name='Rakuten Mobile', name_note='Rakuten Mobile, Inc. (Rakuten Group)',
         share=V(3.8, MIC_Q1,
                 "MIC quarterly data (25 Sep 2026), mobile communications contracts at end June 2026 (231.29m): NTT Docomo 32.2%, KDDI group "
                 "26.5%, SoftBank 19.1%, Rakuten Mobile 3.8%, MVNOs 18.6% (verified). Note 5: Rakuten's share is its share as an MNO; "
                 "including MVNO contracts on its network it is 4.8%", 2026),
         launch=V(2020, 'https://corp.mobile.rakuten.co.jp/english/about/history/',
                  "Rakuten Mobile history: 'September 2020: Launch of 5G services with new plan, Rakuten UN-LIMIT V' (verified)"),
         ran5=[R('NEC', 'not_disclosed', RAK_NEC,
                 "Rakuten (5 Jun 2019): 'NEC has been selected to be the 5G network equipment provider' to co-develop a 3.7 GHz massive "
                 "MIMO 5G radio unit (verified); Light Reading (3 Sep 2025): 'NEC figuring prominently in 5G' (not a share category)"),
               R('Samsung', 'not_disclosed',
                 'https://www.samsung.com/global/business/networks/insights/press-release/0303-rakuten-mobile-selects-samsung-as-nationwide-5g-open-ran-radio-provider-in-japan/',
                 "Samsung (3 Mar 2026): 'a full suite of O-RAN compliant radios' (700 MHz, 1.7 GHz, 3.8 GHz massive MIMO) to 'support its "
                 "nationwide mobile network across Japan'; Rakuten calls Samsung 'our leading Open RAN partner' (verified)"),
               R('Airspan', 'not_disclosed', LR_RAK_2026,
                 "Light Reading (11 Aug 2026): 'Rakuten Mobile is collaborating with Airspan to deploy 5G 1700MHz RUs across our network in "
                 "Japan' (verified)"),
               R('Fujitsu', 'not_disclosed', LR_RAK_2026,
                 "Light Reading (11 Aug 2026): Rakuten turned to 1Finity, 'a Fujitsu offshoot', 'for new radio units (RUs) that will operate "
                 "in its 3.7GHz band' (verified); name found: 1Finity")],
         ran5_note="RAN software is Rakuten's own (Altiostar, 'subsequently acquired' by Rakuten; Light Reading, Sep 2025)",
         ran4=[R('Nokia', 'not_disclosed', SDX_RAK,
                 "SDxCentral (8 Apr 2020): the 4G LTE network uses 'antennas from Nokia and Altiostar' (verified); Light Reading (18 Feb "
                 "2019): Nokia supplies AirScale remote radio heads"),
               R('Rakuten Symphony', 'not_disclosed', SDX_RAK,
                 "same report (verified); name found: Altiostar, in which Rakuten held a majority share and which it later acquired "
                 "(Light Reading, 3 Sep 2025); coded as the Rakuten vendor unit")],
         gov=[G('Japan', 'Government of Japan (Minister of Finance)', 'government_ministry', 36.43, 'Japan Post Holdings Co., Ltd.',
                'via_parent', '2026-09-30', JP_POST,
                "Japan Post Holdings' major shareholders (as of 30 Sep 2026): 'Minister of Finance | 996,880 | 36.43' (thousand shares, %; "
                "verified). Japan Post Holdings holds 131,004,000 shares (6.04%) of Rakuten Group at 31 Dec 2025 (Rakuten Group major "
                "shareholders, verified), and Rakuten Mobile is 'Wholly owned by Rakuten Group, Inc.'. Coded as for Germany via Deutsche "
                "Telekom (researcher, 2026-12-08): the government's stake in the intermediate holder, not Japan Post as a state-owned "
                "company (the state holds a minority of it)",
                chain='Japan Post Holdings 6.04% of Rakuten Group, Inc. (Dec 2025) -> Rakuten Group 100% of Rakuten Mobile, Inc.',
                parent_pct=None, board_seat='not_checked')],
         gov_note=("Japan Post Holdings 6.04% of Rakuten Group (31 Dec 2025, " + RAK_HOLDERS + "); other Rakuten Group holders above 5% are "
                   "private: The Master Trust Bank of Japan (trust account, 10.84%), Crimson Group LLC (10.43%), Hiroshi Mikitani (8.14%), "
                   "Haruko Mikitani (5.19%)"),
         gov_dropped=['Norges Bank Investment Management 0.54% of Rakuten Group Inc (2025-12-31; board seat not checked)'],
         core=V('Cisco',
                'https://newsroom.cisco.com/c/r/newsroom/en/us/a/y2025/m07/rakuten-mobile-selects-cisco-nokia-and-f5-as-partners-for-5g-sa-network-revolutionizing-mobile-connectivity-in-japan.html',
                "Cisco (31 Jul 2025): Rakuten Mobile will deploy Cisco's 'mobile Packet Core Portfolio as the foundation for the next "
                "phase' of its 5G SA network; Nokia supplies cloud-native functions (authentication, user data management, signalling, "
                "IMS) (verified). This is a selection for the SA core; the NSA-era packet core vendor is not named in any source read "
                "(Light Reading 2019: Cisco supplied 'other core network software')"),
         first_contract=V('2019-06-05', RAK_NEC,
                          "Rakuten and NEC announced a partnership with NEC 'selected to be the 5G network equipment provider' (verified); "
                          "no earlier 5G-specific vendor agreement found; the release does not call it a contract"),
         vendor_operates=V(True, 'https://www.lightreading.com/virtualization/nokia-lands-core-role-at-rakuten-mobile',
                           "Light Reading (25 Feb 2020): Nokia will 'operate the virtualized core platform' of Rakuten Mobile 'as part of a "
                           "managed services contract' for 'zero touch' 4G/5G operations (verified); end date not stated")),
    # ------------------------------------------------------------------ Fiji
    dict(region='Asia-Pacific', country='Fiji', operator_name='Digicel', name_note='Digicel (Fiji) Pte Limited (Digicel Pacific, Telstra)',
         share=ND("the Telecommunications Authority of Fiji publishes countrywide mobile figures only; no operator split or Digicel count found"),
         launch=V(2025, DIGICEL_FJ,
                  "Digicel Pacific (15 Sep 2025): 'Digicel Fiji has launched its 5G network in Suva, Nadi and Lautoka' and '5G smartphones are "
                  "now available in Digicel Fiji stores' (verified); the Ministry says the 5G spectrum licences took effect that day"),
         ran5=[R('Nokia', 'not_disclosed', DIGICEL_FJ, "'Digicel Fiji's 5G network with Nokia equipment' (15 Sep 2025, verified)")],
         ran5_note="Developing Telecoms (18 Mar 2024): Digicel Fiji 'is working with Nokia to upgrade its cell sites' with AirScale for 5G",
         ran4=[], ran4_note='no 4G/LTE RAN vendor named',
         gov=[], gov_note=("Telstra Financial Report 2026: Telstra PM Group 'holds 100 per cent of the shares in Digicel Pacific' (acquired Jul "
                           "2022) and Digicel (Fiji) Pte Limited is 100% owned in the group. NOT CODED, needs a researcher decision: the "
                           "acquisition 'was partly funded by equity-like securities issued by the Telstra PM Group to the Australian "
                           "Government, through Export Finance Australia' (A$951m non-controlling interest at 30 Jun 2026; the securities "
                           "'do not grant the Australian Government any recourse, voting rights, or earnings'). Telstra's substantial "
                           "holders (20 Jul 2026) are AustralianSuper (565.7m shares, about 5.1%, a private industry super fund) and State "
                           "Street. WRONG IN SEARCH: the cached gov answer put Digicel Fiji in Digicel Group's (O'Brien) chain"),
         gov_dropped=['Commonwealth Superannuation Corporation 0.72% of Telstra Group Ltd (account in HSBC Custody Nominees, top-20 holders '
                      '20 Jul 2026; board seat not checked)',
                      'Norges Bank Investment Management 0.62% of Telstra Group Ltd (2025-12-31; board seat not checked)'],
         core=ND('no source names the 5G core or NSA EPC vendor'),
         first_contract=ND("Developing Telecoms (18 Mar 2024) reports Digicel Fiji 'working with Nokia' on 5G site upgrades, announced on "
                           "Friday 15 Mar 2024; no contract or agreement is named or dated"),
         vendor_operates=ND("the Cisco Meraki 'managed services' (Jul 2024) are a business-customer product, not network operation")),
    # ------------------------------------------------------------------ Iceland
    dict(region='Western Europe', country='Iceland', operator_name='Síminn',
         name_note='Síminn ehf. (telecom subsidiary of Ásar hf., formerly Síminn hf., since 1 Jul 2026)',
         share=V(36.8, IS_STATS,
                 "Fjarskiptastofa, Statistics on the Icelandic telecommunications market, whole year 2025 (May 2026), Table 9 total "
                 "subscriptions (voice and data-only) at end-2025, total 554,350: Síminn 204,248 (36.8%), Nova 174,028 (31.4%), Sýn 139,257 "
                 "(25.1%), Hringdu 35,008 (6.3%), others 0.3% (verified)", 2025),
         subs=V(204248, IS_STATS, "Fjarskiptastofa statistics 2025, Table 9 total subscriptions (voice and data-only), Síminn at end-2025 "
                "(same table as the share; verified)", '2025-12-31'),
         launch=V(2021, SIMINN_Q4_2021,
                  "Síminn Q2 2021 release (31 Aug 2021): '5G will be opened for traffic this autumn'; Q4 2021 release (15 Feb 2022): 'At the "
                  "end of the year, the 5G system covered most of the capital area' and 31 5G sites were installed, and 'In March, Síminn "
                  "customers with 5G devices will have the option of a stronger connection, regardless of subscription options' (verified). "
                  "Neither says in so many words that paying customers used 5G in 2021; flagged"),
         ran5=[R('Ericsson', 'not_disclosed', SIMINN_ERIC_2021,
                 "Ericsson (3 May 2021): Síminn 'has selected Ericsson as a 5G radio access network (5G RAN) partner', Ericsson Radio System "
                 "incl. Ericsson Spectrum Sharing (verified); five-year 4G/5G RAN contract with Síminn and Míla (Ericsson, 8 Feb 2022)")],
         ran5_note=("Síminn's Q4 2021 release: 'Síminn in the core system and Míla in the RAN system' (Míla, then Síminn-owned, built the 5G "
                    "sites; sold to Ardian in 2022)"),
         ran4=[R('Ericsson', 'not_disclosed', 'https://www.lightreading.com/mobile-core/s-237-minn-to-bring-4g-to-iceland',
                 "Light Reading (25 Apr 2013): 'Under the five-year agreement, Ericsson will be the supplier of 4G/3G/2G radio access "
                 "equipment and the common core network' (verified; not described as sole)")],
         gov=[G('Iceland', 'Lífeyrissjóður starfsmanna ríkisins (LSR, Pension Fund for State Employees)', 'pension_fund', 9.99,
                'Ásar hf. (formerly Síminn hf.)', 'via_parent', '2026-11-30', LSR_FLAG,
                "LSR major-holding notice (1 Dec 2026): after a share issue and sales on 27 and 30 Nov 2026, A-division 9.40% and "
                "B-division 0.59%, 'Samtals ... 9,99%' (verified; fell below 10%). Pension rule, law_coverage (first criterion, re-checked "
                "2026-12-08): the fund's own history page says 'The first real pension fund was created on 28 November, 1919, with the "
                "entry into force of Act no. 72/1919 on the Establishment of a Pension Fund for Officials', 'With Act no. 101/1943, the name "
                "of the fund was changed to the Pension Fund for State Employees', and 'The Act on the Pension Fund for State Employees was "
                "reissued with the current Act no. 1/1997'. Board split not relied on (Minister of Finance appoints 4 of 8)",
                link_url=LSR_HISTORY, pension_rule='law_coverage', chain=ASAR_CHAIN),
              G('Iceland', 'Brú lífeyrissjóður starfsmanna sveitarfélaga (Brú, Pension Fund for Municipal Employees)', 'pension_fund',
                11.43, 'Ásar hf. (formerly Síminn hf.)', 'via_parent', '2026-11-27', BRU_FLAG,
                "Brú major-holding notice (30 Nov 2026): all divisions together 306,321,401 shares, '11,43% af útgefnu hlutafé' (AV division "
                "9.361%) after Ásar's share issue of 27 Nov 2026 (verified, scanned PDF). Pension rule PARTIAL, not government-linked: Brú "
                "was founded 'by means of agreement' between BHM, BSRB, KÍ and the Icelandic Association of Local Authorities, not by law, "
                "and the Association of Local Authorities appoints 3 of 6 directors (fund website)",
                link='not_government_linked', link_url=BRU_BOARD, pension_rule='partial', level='local', chain=ASAR_CHAIN)],
         gov_note=("Ásar's other holders at or above 5% per aggregator data only (MarketScreener/Investing.com, not cited): Stoðir hf. (an "
                   "investment company), Lífeyrissjóður verzlunarmanna and Gildi lífeyrissjóður (occupational funds); none checked against the "
                   "pension rule, so not coded. Brú is a partial row (not counted). Ásar's holding in Síminn ehf. is not stated in a source read"),
         gov_dropped=[],
         core=V('Ericsson', SIMINN_ERIC_2019,
                "Ericsson (2 May 2019): 'Ericsson Cloud Packet Core portfolio upgrades to support the transition from 4G to 5G', plus "
                "virtual User Data Consolidation (verified); Síminn's Q4 2021 release says Síminn runs 'the core system' of 5G. That the "
                "upgraded packet core is the one used for 5G is the researcher's reading"),
         first_contract=V('2019-05', SIMINN_ERIC_2019,
                          "Ericsson and Síminn 'partnering to ramp up the move towards 5G through a core network and radio access "
                          "modernization partnership' incl. 5G trials (2 May 2019, verified); the first explicit 5G RAN selection is 3 May "
                          "2021. Signing date not stated"),
         vendor_operates=ND("Comarch's managed services (2016) cover billing and IT operations, not the network")),
]
