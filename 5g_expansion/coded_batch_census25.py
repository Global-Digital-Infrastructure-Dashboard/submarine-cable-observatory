"""Coder coding of second-half census batch census25 (New Zealand: 2degrees, One, Spark; Åland Islands: Ålcom; Guernsey: JT; 5 operators),
coded on 2026-12-11 under Prof. Shen's schema (schema.py) and the Stage 3 brief. Values come only from pages read at coding time.
Per-fact log: 5g_expansion/verify_2026-12-11_census25.csv.

Batch notes:
- New Zealand shares: Commerce Commission, 2025 Telecommunications Monitoring Report (29 Jun 2026), Figure 5.14 'MNO market shares 2021-2025', Jun-25 bars: Spark 38%, One NZ 37%, 2degrees 22%, MVNOs 3% (chart labels, p.217 of the saved PDF; the Commission's footnote: subscribers = prepaid (six-month) + on-account residential + on-account business). No subscriber counts are published in the figure, so subs is omitted.
- NZ government holders: Spark FY26 annual report p.60 top-20 (30 Jun 2026) lists Accident Compensation Corporation 3.62% and New Zealand Superannuation Fund Nominees 2.88% (both below 5%, so gov_dropped; no board seat read). Infratil FY26 top-20 (31 Mar 2026) lists no state fund; the NZ Super Fund appears in the report only as Infratil's co-investor in other assets, not as a holder of Infratil or One NZ. 2degrees' owners (Macquarie Asset Management funds, Aware Super) are not government holders per the sources read.
- Spark first 5G customers were fixed-wireless in Alexandra (Sept 2019); census row says Jul 2020 (mobile). The brief counts FWA-first launches, so 2019 is coded.
- Ålcom: owned 55.2% Mariehamns Telefon / 44.8% Ålands Telefon (user-owned cooperative); no government stake read, but who holds the other 42.4% of Mariehamns Telefon is not stated (gap). Share, 5G vendor and core ND. Åland government_level rule not needed (no stake coded).
- JT (Guernsey): Government of Jersey 100% of JT Group via_parent, level territory (the Jersey government, not Guernsey's); source is the CEO's quote in the Jersey Evening Post (States Assembly annual report pages returned 403). Share computed inside the Statistics Jersey/GCRA/JCRA 2023 report (latest text-readable edition). ZTE 4G and the June 2023 Ericsson contract appear only in blocked sources, so not coded.
"""
from schema import G, ND, R, V, register

CODED_AT = '2026-12-11'

AP = 'Asia-Pacific'
ND_OP = ND('no source read states that an equipment vendor operates or manages the mobile network')
NZ_MON = 'https://www.comcom.govt.nz/assets/Uploads/2025-Telecommunications-Monitoring-Report-29-June-2026.pdf'
NZ_SHARE_NOTE = ("Commerce Commission, 2025 Telecommunications Monitoring Report (29 Jun 2026), Figure 5.14 'MNO market shares 2021-2025', Jun-25 bars (chart labels, p.217 of the saved PDF; series order Spark, One NZ, 2degrees, MVNOs; Jun-25 values 38%, 37%, 22%, 3%); text: 'Over the past year, One NZ was the only MNO to grow its market share'; footnote 240: share = prepaid (six-month) + on-account residential + on-account business mobile subscribers (verified in data/5g_direct/census25/mon2025.pdf)")
RANCO = 'https://www.comcom.govt.nz/assets/Documents/timeline/RANCo-JV-Clearance-application-25-September-2026.pdf'
ERI_2D = 'https://www.ericsson.com/en/news/2021/4/2degrees-new-zealand-opts-for-ericsson-5g'
ERI_2D22 = 'https://www.ericsson.com/en/press-releases/7/2022/2degrees-5g-is-live-in-new-zealand'
TWO_LIVE = 'https://www.2degrees.nz/media-releases/2degrees-5g-is-here'
BB_HUAWEI = 'https://billbennett.co.nz/nz-telecoms-after-huawei/'
INF_AR26 = 'https://infratil.com/for-investors/annual-reports/annual-report-2026/'
CIO_VF = 'https://www.cio.com/article/204002/vodafone-5g-network-goes-live-across-new-zealand.html'
BB_VF = 'https://billbennett.co.nz/vodafone-5g-surcharge/'
ERI_ONE = 'https://www.ericsson.com/en/press-releases/7/2025/ericsson-partners-with-one-new-zealand-on-multi-year-core-modernisation-to-deliver-future-ready-connectivity-and-security'
SPARK_AR26 = 'https://investors.sparknz.co.nz/FormBuilder/_Resource/_module/gXbeer80tkeL4nEaF-kwFA/doc/FY26_Annual_Report.pdf'
CW_SPARK = 'https://www.computerworld.com/article/1669791/spark-announces-more-fixed-5g-service-areas-in-nz.html'
NZX_SPARK = 'https://www.nzx.com/announcements/344396'
RCR_SPARK = 'https://rcrwireless.com/20240924/network-infrastructure/spark-new-zealand-selects-nokia-as-majority-5g-ran-partner'
ERI_SPARK = 'https://www.ericsson.com/en/press-releases/7/2023/spark-appoints-ericsson-as-5g-core-supplier-for-its-5g-standalone-network'

JT_GSY = 'https://www.jtglobal.com/guernsey/jt-begins-island-wide-5g-rollout-in-guernsey-with-first-sites-now-live/'
ERI_JT = 'https://www.ericsson.com/en/press-releases/3/2025/jersey-telecoms-new-5g-network-goes-live'
SJ_STATS = 'https://www.gov.je/SiteCollectionDocuments/Government%20and%20administration/Telecoms%202023%20Final%20report.pdf'
JEP_JT = 'https://jerseyeveningpost.com/news/2026/05/19/biggest-ever-taxpayer-deal-as-jts-500m-purchase-of-manx-telecom-completes/'

register(domains={
    'company': ['2degrees.nz', 'ericsson.com', 'infratil.com', 'sparknz.co.nz', 'media.one.nz', 'nzx.com', 'alcom.ax', 'jtglobal.com'],
    'news': ['jerseyeveningpost.com', 'alandsradio.ax', 'cio.com', 'billbennett.co.nz', 'computerworld.com', 'rcrwireless.com'],
    'government': ['comcom.govt.nz', 'gov.je'],
})

OPERATORS = [
    dict(region=AP, country='New Zealand', operator_name='2degrees',
         name_note='Two Degrees New Zealand Limited (2degrees); merged with Vocus Group NZ in 2022 under Voyage Digital (NZ) Limited',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', "Commerce Commission RANCo application (25 Sep 2026) p.27: '2degrees' ultimate parents are Macquarie Asset Management ... through its managed funds and clients ... and Aware Super Pty Ltd as trustee of Aware Super' (financial owners, not a telecom group); 2022 acquisition by Voyage Digital (NZ) Limited (verified)"),
         share=V(22.0, NZ_MON, NZ_SHARE_NOTE, 2025),
         share_source='regulator',
         launch=V(2022, TWO_LIVE, "2degrees release 'posted on 28 February 2022': 'its 5G network is officially launched, and ready to use'; 'available to customers in the central areas of Auckland and Wellington' and 'in limited areas of Christchurch' (verified via WebFetch); Ericsson release dated 27 Feb 2022 (UTC) says the same. 28 Feb 2022"),
         ran5=[R('Ericsson', 'all', ERI_2D, "Ericsson (14 Apr 2021) headline: 'New Zealand's 2degrees selects Ericsson as sole 5G RAN partner' (verified via WebFetch); Ericsson 2022: '2degrees is the only New Zealand telco to partner with Ericsson for its radio access network'")],
         ran4=[R('Ericsson', 'not_disclosed', ERI_2D, "Ericsson (14 Apr 2021): 'The nationwide modernization includes the replacement of existing 4G and 3G technology across 2degrees' network' (verified); Ericsson 2022: providing expertise for the 3G and 4G RAN upgrade; no share wording"),
               R('Huawei', 'some', BB_HUAWEI, "Bill Bennett (2 Aug 2024) quoting 2degrees: 'We have some Huawei equipment in our network but we are moving to Ericsson and other vendors' (verified via WebFetch); whole-network wording, so coded to 4G only (brief)")],
         gov=[], gov_dropped=[],
         gov_note="No government holder: ultimate parents are Macquarie Asset Management funds and Aware Super (RANCo application p.27, verified); percentages not stated and neither is described as state-owned in the page read. Aware Super is a profit-for-members superannuation fund (an industry fund, not an approved state pension fund, not on schema.PENSION_FUNDS): not coded. An Aug 2014 report of Telkom Indonesia buying 27% was a 'reportedly' story and is historical",
         core=V('Ericsson', ERI_2D, "Ericsson (14 Apr 2021): the programme 'includes the deployment of Ericsson Cloud Packet Core, Policy and NFVI solutions' (verified via WebFetch); the page does not label it 5GC or NSA EPC, so this is the core supporting the 5G launch, as in the cached answer"),
         first_contract=V('2021-04-14', ERI_2D, "Ericsson release 14 Apr 2021: 2degrees selects Ericsson as sole 5G RAN partner (verified; announcement date; the same programme started core modernisation in late 2020 per a cached answer, not read)"),
         vendor_operates=ND_OP),
    dict(region=AP, country='New Zealand', operator_name='One',
         name_note='One New Zealand Group Limited / One NZ (ex Vodafone New Zealand); 99.8% owned by Infratil',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', "Infratil Limited (NZ-listed infrastructure investment company managed by Morrison & Co) holds 99.8% of One NZ Capital Limited (Infratil AR FY26 p.21, p.40); not a telecom group"),
         share=V(37.0, NZ_MON, NZ_SHARE_NOTE, 2025),
         share_source='regulator',
         launch=V(2019, CIO_VF, "CIO (10 Dec 2019): 'Vodafone New Zealand has switched on 5G in parts of Auckland, Wellington, Christchurch and Queenstown' (verified via WebFetch); Bill Bennett (11 Dec 2019): 'Vodafone switched on 5G operations on 100 cell towers in Auckland, Wellington, Christchurch and Queenstown'. 10 Dec 2019 (matches census Dec 2019)"),
         ran5=[R('Nokia', 'not_disclosed', BB_HUAWEI, "One NZ statement (Bill Bennett, 2 Aug 2024): 'we have a long-standing partnership with Nokia to provide 2G, 3G, 4G and 5G for our customers' (verified via WebFetch); CIO 10 Dec 2019: 'adding Nokia 5G technology to more than 1,500 existing cell sites'; no share wording")],
         ran4=[R('Nokia', 'not_disclosed', BB_HUAWEI, "same One NZ statement: Nokia provides 2G, 3G, 4G and 5G; 'One NZ doesn't use Huawei equipment in our mobile access or mobile core networks' (verified); no share wording")],
         gov=[], gov_dropped=[],
         gov_note="Infratil AR FY26 (31 Mar 2026) p.115 twenty largest holders: no state fund or state company; TECT Holdings Limited 17,605,277 of 999,312,470 shares (1.76%, a community trust, below 5%, not a government holder under the brief). One NZ Capital is 99.8% Infratil (p.40). NZ Super Fund is Infratil's co-investor in other assets (p.53-56), not a holder of Infratil or One NZ. One NZ and 2degrees are applying for a RAN joint venture (RANCo, Sep 2026) which is not an ownership change of One NZ",
         core=V('Ericsson', ERI_ONE, "Ericsson (5 Mar 2025): 'Ericsson will deploy its cloud-native dual-mode 5G Core solution replacing the legacy solutions already in place'; 'run 4G and 5G networks on a unified platform'; 'The deployment will begin in 2025' (verified via WebFetch). Completion not read; legacy core vendor (reportedly Nokia) not read in a primary source"),
         first_contract=ND("no page read dates One NZ's first 5G supply contract: Nokia partnership is undated; the 5 Mar 2025 Ericsson core deal replaces an existing core"),
         vendor_operates=ND_OP),
    dict(region=AP, country='New Zealand', operator_name='Spark',
         name_note='Spark New Zealand Limited (listed NZX/ASX)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', "Spark New Zealand Limited is the listed group head (operates in NZ only); substantial holders at 30 Jun 2026 are BlackRock 9.08% and Firstcape Group 5.06% (AR FY26 p.60), no controller"),
         share=V(38.0, NZ_MON, NZ_SHARE_NOTE, 2025),
         share_source='regulator',
         launch=V(2019, CW_SPARK, "Computerworld (18 Nov 2019): 'Spark switched-on the first 5G customer services ... in Alexandra in September using spectrum in the 2600MHz band normally used for 4G services' (fixed wireless broadband; verified via WebFetch); mobile 5G 'from mid-2020' (census row Jul 2020 is the mobile launch). FWA-first launches count (brief), so Sept 2019; DSS/4G-band use counts"),
         ran5=[R('Nokia', 'most', RCR_SPARK, "RCR Wireless (24 Sep 2024): Nokia 'selected by Spark as the majority supplier for this transformative 5G project', 5G AirScale at 'more than 700 sites' (verified via WebFetch); Computerworld 2019: 'Nokia supplied the RAN for the Alexandra rollout'"),
               R('Samsung', 'not_disclosed', RCR_SPARK, "RCR Wireless (24 Sep 2024): Spark 'previously worked with Samsung on its 5G rollout in Christchurch' (verified); NZX release 18 Nov 2019: 'Spark now has three companies - Nokia, Samsung and Huawei - on its roster of preferred RAN equipment suppliers for 5G'; no share wording")],
         ran5_note="Huawei was on the 2019 preferred list (NZX release, verified) but Spark's 2024 statement says its 5G rollout 'does not include any Huawei equipment' (Bill Bennett 2 Aug 2024, verified), so not coded as a 5G supplier",
         ran4=[R('Nokia', 'not_disclosed', RCR_SPARK, "RCR Wireless (24 Sep 2024): the Nokia work is an 'expansion of its existing 4G and 5G program in cities' (verified); no share wording"),
               R('Huawei', 'not_disclosed', BB_HUAWEI, "Bill Bennett (2 Aug 2024): Spark 'first deployed Huawei radio gear for 3G and 4G in 2013'; Spark: 'Our upcoming 3G network shutdown will also include the removal of Huawei's 3G RAN equipment from our network' (verified via WebFetch). A 2021 'entire 4G RAN' wording appears only in a cached search answer, not read, so no share")],
         gov=[], gov_dropped=['Accident Compensation Corporation 3.62% of Spark (AR FY26 p.60, 30 Jun 2026; below 5%; board seat not checked)', 'New Zealand Superannuation Fund Nominees Limited 2.88% of Spark (same table; below 5%; board seat not checked)'],
         gov_note="Spark AR FY26 p.60: 20 largest registered holders and substantial holders (BlackRock 9.08%, Firstcape Group 5.06%) at 30 Jun 2026; the only state-linked names are ACC and NZ Super Fund Nominees, both below 5% (verified in data/5g_direct/census25/spark26.pdf)",
         core=V('Ericsson', ERI_SPARK, "Ericsson (18 Jul 2023): Spark 'has appointed Ericsson to supply its 5G Core solution to power Spark's 5G Standalone (SA) network' (verified via WebFetch); 'enabling an efficient co-existence with deployed 4G Core networks'. The 2019 NSA core vendor was not read"),
         first_contract=ND("NZX release 18 Nov 2019 gives a 'preferred supplier' roster and Nokia supplied the Sept 2019 Alexandra RAN, but no supply-contract date was read (Samsung agreement announced Mar 2020 per a cached search answer, not read)"),
         vendor_operates=ND_OP),
    dict(region='Western Europe', country='Åland Islands', operator_name='Ålcom',
         name_note='Ålands Telekommunikation Ab (Ålcom), an associate company owned 55.2% by Mariehamns Telefon and 44.8% by Ålands Telefon (own page)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', "Ålcom's own page: 'Ålands egen teleoperatör, ägd av ålänningar för ålänningar' - 'Mariehamns Telefon innehar 55,2 % av intressebolaget Ålcom', 'Ålands Telefon innehar 44,8 %'; Ålands Telefon is a user-owned cooperative turned holding company (1 Jan 2025) with over 7,000 local co-owners; no telecom group"),
         share=ND("no regulator or company share found: the Ålcom and Ålands Telefon pages read give no market share or subscriber figures; a cached search answer cites only a third-party MVNO index listing three MNOs (Ålcom, Telia, Elisa) without shares. Follow-up: Traficom / ÅSUB / Ålands landskapsregering telecom statistics"),
         launch=V(2022, 'https://www.alcom.ax/privat/mobil/5g', "Ålcom's own 5G page: 'Onsdagen den 14 december 2022 lanserar vi 5G till alla våra kunder utan extra kostnad'; 'Vi börjar med att lansera 5G i Mariehamn och därefter byggs nätet ut område för område' (verified via WebFetch); Ålands Radio (13 Dec 2022): 'Ålcom lanserar nu 5G kommersiellt på Åland med start den 14 december 2022'. 14 Dec 2022"),
         ran5=[], ran5_note='no page read names a 5G RAN vendor for the commercial network (the Ålcom 5G page and Ålands Radio article do not name one; Ericsson only for the June 2018 field test)',
         ran4=[R('Ericsson', 'not_disclosed', 'https://www.ericsson.com/en/news/2018/6/off-the-beaten-path-with-5g', "Ericsson (28 Jun 2018): 'Ericsson is the supplier of Ålcom's current LTE network including radio and core components' (verified via WebFetch); 2018 statement, no share wording")],
         gov=[], gov_dropped=[],
         gov_note="Ålcom's owners per its own page are Mariehamns Telefon (55.2%) and Ålands Telefon (44.8%); Ålands Telefon holds 57.6% of Mariehamns Telefon and is a user-owned cooperative (Ålands Telefonandelslag, holding company since 1 Jan 2025). The page does not say who holds the other 42.4% of Mariehamns Telefon, and no municipality or Åland government stake appears in any page read: gap, not a negative finding (follow-up: Mariehamns Telefon shareholder list, in case the Town of Mariehamn is a holder)",
         core=ND("only the 2018 Ericsson statement on the LTE network 'including radio and core components' was read; no page names the vendor of the 5G core or the NSA EPC for the Dec 2022 5G service"),
         first_contract=ND("no page read dates a 5G supply contract; the 26-27 Jun 2018 Ericsson 5G field test on 3.5 GHz is a trial, not a supply contract"),
         vendor_operates=ND_OP),
    dict(region='Western Europe', country='Guernsey', operator_name='JT',
         name_note='JT (Guernsey) Limited, a subsidiary of JT Group Limited (Jersey); JT Group is wholly owned by the Government of Jersey (JEP, 19 May 2026)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', "JT Group Limited is wholly owned by the Government of Jersey (CEO, Jersey Evening Post 19 May 2026: 'JT remains wholly owned by the Government of Jersey'); a state-owned operator in Jersey, Guernsey and the Isle of Man (Manx Telecom bought May 2026), not a telecom group controlled by another telecom company"),
         share=V(21.5, SJ_STATS, "Statistics Jersey, Telecommunications Statistics and Market Report 2023 (compiled on behalf of the GCRA and JCRA from operators' returns; active subscriptions on a 90-day cycle), Figure 39 Guernsey mobile subscriptions at end-2023: Sure 43,146, JT 16,186, Airtel 15,794; total Guernsey 75,126 (text p.26); JT 16,186 / 75,126 = 21.5% (computed inside one regulator report, as the brief allows; Table 6 percentage is an image and was not extracted). The 2024 edition's tables are images with no extractable text, so 2023 is the latest readable (follow-up)", 2023),
         share_source='regulator',
         subs=V(16186, SJ_STATS, "same report, Figure 39: JT Guernsey active mobile subscriptions in 2023 (pre- and post-paid, 90-day active; total 75,126)", '2023-12-31'),
         launch=V(2026, JT_GSY, "JT release (17 Jun 2026): 'has today announced the launch' of its island-wide 5G rollout in Guernsey; the first two sites are live in and around St Peter Port (verified via WebFetch); census row: commercial launch 17 Jun 2026. Page does not say in so many words that customers could use 5G from that day beyond 'first sites now live'. Network is 5G NSA and SA"),
         ran5=[R('Ericsson', 'not_disclosed', JT_GSY, "JT release (17 Jun 2026): 'Built in partnership with Ericsson, the network is being deployed as a fully end-to-end combo 4G, 5G Non-Standalone (5G NSA) and 5G Standalone (5G SA) network' (verified); Ericsson release (27 May 2025, Jersey): 'one of the few networks globally to have end-to-end Ericsson technology'; no explicit 'all' share wording for Guernsey")],
         ran4=[R('Ericsson', 'not_disclosed', JT_GSY, "same JT release: the Ericsson build is a combined 4G, 5G NSA and 5G SA network (verified); no share wording")],
         ran4_note="A cached trade-press answer (DCD, blocked host) says JT's existing 4G is ZTE kit being replaced; not read in a primary source, so ZTE is not coded and no switch is logged",
         gov=[G('Jersey', 'States of Jersey (Government of Jersey; shareholder represented by the Minister for Treasury and Resources)', 'government_ministry', 100.0, 'JT Group Limited',
                'via_parent', '2026-05-19', JEP_JT,
                "Jersey Evening Post (19 May 2026), CEO Daragh McDermott: 'JT remains wholly owned by the Government of Jersey' (verified via WebFetch). Chain: Government of Jersey 100% of JT Group Limited -> JT Group Limited owns JT (Guernsey) Limited; the 100% direct holding of JT (Guernsey) by JT Group appears only in a cached answer citing the 2015 annual report (not read), so JT (Guernsey)'s own percentage is unconfirmed. JT is a Jersey company serving Guernsey; the stake is the territory government of Jersey, a different government from Guernsey's",
                chain='Government of Jersey 100% of JT Group Limited -> JT Group Limited owns JT (Guernsey) Limited (percentage not read in a current source)',
                level='territory')],
         gov_dropped=[],
         core=V('Ericsson', ERI_JT, "Ericsson release (27 May 2025, Jersey): the network relies on 'end-to-end Ericsson technology'; 'JT has already invested in extensive core network equipment in Guernsey as part of this initiative' (verified via WebFetch). The page names no specific core product (5GC/EPC), so this is the end-to-end reading as for Monaco Telecom in census24; JT's Guernsey release (17 Jun 2026) describes a 5G NSA and 5G SA network built with Ericsson"),
         first_contract=ND("a cached answer quotes JT's 2024 annual report: 'In June 2023, we signed a contract with Ericsson to deliver our new 5G network to the Channel Islands' (host blocked, not read); the Ericsson release (27 May 2025) says only that the launch comes 'just two years on from JT partnering with Ericsson'. Follow-up: JT annual report 2024"),
         vendor_operates=ND("Ericsson release (27 May 2025) mentions JT engineers working with Ericsson's operations centre for the Jersey launch; the 2023 report's 'managed Services networks' upgrade is not shown to cover Guernsey's current network operation")),
    # --- end operators
]
