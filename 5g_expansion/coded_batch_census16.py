"""Coder coding of second-half census batch census16 (India: Jio, Vi; Bhutan: Bhutan Telecom, Tashicell; Sri Lanka: SLT-Mobitel; 5 operators),
coded on 2026-12-10 under Prof. Shen's schema (schema.py) and the Stage 3 brief (stage3_coding_brief.md). Values come only from the cited
page, read at coding time; anything a page didn't state is not_disclosed. The per-fact log is 5g_expansion/verify_2026-12-10_census16.csv
(copies of the pages and PDFs read are in data/5g_direct/census16/). Not cited: Wikipedia, LinkedIn, aggregators, stock-summary sites.
ericsson.com refuses curl; its Bhutan Telecom page was read with WebFetch and is not saved (the verify row says so).

Batch notes:
- India shares are computed within one TRAI table, as for Airtel (census07): 'Highlights of Telecom Subscription Data at the end of October
  2026' (Press Release 166/2026, 1 Dec 2026), Annexure-II 'Wireless (Mobile) Subscriber Base', Total row (PDF p.20), Oct-26: Reliance Jio
  513,713,203; Bharti Airtel 496,914,062; Vodafone Idea 200,422,259; BSNL 94,796,509; MTNL 145,539; total 1,305,991,572 (the five sum
  exactly to the total). Jio 39.34%, Vi 15.35%. The base includes M2M cellular connections. TRAI's quarterly report for April-June 2026
  (12 Oct 2026, Table 1.19) gives Jio 39.27% and Vi 15.50% (503.58 / 198.82 of 1,282.38 million); the later monthly table is used for
  consistency with Airtel. Vi's own annual report quotes 15.7% 'as per TRAI' (31 Mar 2026), company wording, not used.
- Jio core: Jio's managing director (Akash Ambani, Hindu BusinessLine, Oct 2026) says Jio 'developed our own end-to-end 5G SA stack';
  no third-party core vendor is named anywhere read, and no in-house vendor name exists in schema.VENDORS, so core is ND with the quote
  (question for the researcher: register 'Jio Platforms' as a vendor, as 'Viettel High Tech' is for Viettel).
- Jio RAN: Ericsson, Nokia and Samsung are named for 5G (RCR/Ericsson 17 Oct 2022; Light Reading 7 Jun 2024: 'almost entirely using 5G
  RAN from prominent vendors Ericsson, Samsung and Nokia'); no per-vendor share wording, so all not_disclosed. Samsung is 4G 'all'
  (Economic Times 30 Sep 2021: 'Samsung is the sole supplier to Reliance Jio'; Light Reading 2025: 'During the 4G era, Jio hired Samsung to
  provide the traditional RAN equipment'). The ET sentence has no generation; coded to 4G only (brief). Light Reading (13 Mar 2025) says
  Jio 'pivoted largely to Ericsson and Nokia' for 5G; 'largely' is not a share category. No switch is coded (no source says Samsung
  4G equipment was replaced).
- Jio launch: 2022. Jio's own release (22 Oct 2022) calls the Welcome Offer 'launched recently in Delhi, Mumbai, Kolkata, and Varanasi'
  and adds Chennai; the 5 Oct 2022 beta start (invited users, news only, not read) is the same year. The Welcome Offer was free to Jio
  users; the first-use rule (customers could use 5G) is met in 2022 either way.
- Government (Jio): LIC (Life Insurance Corporation of India) 6.68% of Reliance Industries Ltd (RIL AR 2025-26, note 13.2, 31 Mar 2026);
  RIL holds 66.43% of Jio Platforms Ltd, which holds 100% of Reliance Jio Infocomm Ltd (RIL AR 2025-26 p.23). Brief: LIC is a state-owned
  insurer, not a pension fund: state_owned_company, via_parent with the chain. State link: LIC's Aug 2026 post-OFS shareholding pattern
  (President of India 90.00%, 'Central Government'), and its Mar 2025 pattern text 'Promoter of the Corporation is the President of India
  acting through the Ministry of Finance Government of India'. 75 central/state-government holders collectively 0.10% of RIL (RIL AR) are
  unnamed and below 5%. Jio Platforms' own holders were not read (the cached answer lists none above 5% that is state).
- parent_group Jio = independent (Reliance: single-country conglomerate, brief). Vi = independent: Government of India 49.00%
  (not a telecom group); promoters Aditya Birla Group and Vodafone Group together 25.64% (30 Sep 2026); the annual report lists Vodafone
  Group entities as 'Entities having significant influence' (AR 2025-26 p.234), not control, and no source read says Vodafone consolidates
  Vi (brief: not control). Vodafone Group's holding is reported by Vi's AR as about 16.07% (cached answer, not re-read here).
- Vi government: Government of India 49.00% direct (DIPAM, 53,08,31,84,899 shares) in the 30 Sep 2026 shareholding pattern (latest
  filing wins; the 31 Mar 2026 AR gives the same 49.00%, up from 22.60% after the 8 Apr 2025 spectrum-dues conversion). No government
  nominee director was found (not searched in depth), board_seat not_checked.
- Vi launch: 2025 ('In March 2025, your Company launched 5G services in Mumbai', AR 2024-25 p.33); census row's 'Jan 2025' is not
  supported by any page read. Vi first contract: 'September 2024' (month only; AR 2024-25 p.20: contracts of about Rs 300 Bn with Nokia,
  Ericsson and Samsung for network equipment). The AR gives no per-generation or per-vendor share, so all three are not_disclosed under
  5G and no ran4 vendor is coded (Huawei's 4G role rests on Reuters 2022, a host we did not fetch). Core: the AR says only that the core is
  'fully equipped to support 5G non-standalone'; no vendor named.
- Bhutan shares: the regulator's own operator split could not be read (BICMA 2021-22 annual report gives the split only in a chart; the
  2023-24 URL in the cached answer is 404). The National Statistics Bureau's Socio-Economic Indicators of Bhutan, 4th Quarterly Issue 2025,
  telecommunications table (source line 'MoIT and BICMA'), lists B-Mobile (Bhutan Telecom) 509,220 and Tashicell 336,439 subscribers;
  the 3rd-quarter issue's last column (508,115 / 319,766) equals this issue's first column, so the issue's second column is Q4 2025.
  Share computed within the one table: 509,220 / 845,659 = 60.22% and 336,439 / 845,659 = 39.78% (two operators only). Bhutan Telecom's
  own AR 2025 reports 471,017 'active' mobile subscribers (different definition). share_source 'regulator' (BICMA data republished by NSB);
  flagged as a question.
- Bhutan Telecom: Ericsson (21 Sep 2021): 5G NSA with 'Ericsson Radio System products and solutions', 'Packet Core upgrade'; Ericsson
  'has partnered with Bhutan Telecom since 2004'. Core coded Ericsson from the 'Packet Core upgrade' (NSA, used for 5G); RAN share not
  stated. The cached answer's 'Ericsson is responsible for network rollout and services' is not on the page read: vendor_operates ND.
  Launch 2021: BBS 'Bhutan Telecom launched the 5G commercial network today' (article date not on the saved page; the cached answer gives
  27 Dec 2021). Government: DHI 100% direct (BT AR 2025 p.40 shareholder table, p.61 'wholly owned subsidiary'), all directors appointed
  by DHI (p.17); Ministry of Finance, RGoB, DHI's sole shareholder (DHI AR 2024 p.72), so 100% via_parent.
- Tashicell: private (Tashi Group of Companies); no shareholder register or percentage found. The company's own page says the board
  includes 'the Director of National Pension and Provident Fund of Bhutan' as a non-executive director. NPPF is not on
  schema.PENSION_FUNDS and no NPPF shareholding is stated, so no gov row is coded; this is a question for the researcher. Launch 2021
  (press release 15 Dec 2021). No 5G RAN, core or contract source found.
- SLT-Mobitel: share 24.6% = TRCSL's retail cellular mobile market review ('Mobitel accounted for 24.6% of mobile subscriptions at
  end-September 2025'; Dialog 62%, Hutch 13.4%), the regulator's own figure. TRCSL's Q4 2025 statistics report has no operator split.
  Launch 2025: SLT AR 2025 chairman's review ('the commercial launch of 5G in December 2025'); Developing Telecoms (19 Dec 2025, a Friday)
  says both operators launched 'on Thursday' (18 Dec 2025, inferred). The only vendor item read is ZTE radio equipment for a 5G-Advanced
  trial (a trial, not coded); no commercial RAN or core vendor named. Government: Secretary to the Treasury 50.23% of Sri Lanka Telecom
  PLC (31 Dec 2025), which has Mobitel (Pvt) Ltd as subsidiary (percentage not stated on the pages read); the Treasury nominated
  directors (Directors' report), so board_seat yes. Employees' Provident Fund 1.40% (dropped, below 5%). Global Telecommunications Holdings
  N.V. 44.98%: ownership not read. parent_group independent (state-controlled, as other state operators).
"""
from schema import G, ND, R, S, V, register

CODED_AT = '2026-12-10'
ERI_VI = 'https://www.ericsson.com/en/press-releases/2/2025/5/vi-deploys-ericssons-high-performing-radio-solutions-for-5g-rollout-in-delhi'
RETROFIT_AT = '2026-12-11'   # govC: Tashicell NPPF and SLT GTH notes; vendV1: Vi Ericsson 5G radio (own release)

register(
    domains={
        'government': ['trai.gov.in', 'nsb.gov.bt', 'trc.gov.lk'],
        'company': ['myvi.in', 'ril.com', 'licindia.in', 'bseindia.com', 'nseindia.in', 'bt.bt', 'dhi.bt', 'tashicell.com', 'slt.lk',
                    'sec.gov', 'ericsson.com', 'nokia.com', 'prnewswire.com'],
        'news': ['bbs.bt', 'rcrwireless.com', 'thehindubusinessline.com', 'lightreading.com', 'economictimes.indiatimes.com',
                 'developingtelecoms.com'],
    },
    vendors=['Jio Platforms'],
)

TRAI_PR = 'https://trai.gov.in/sites/default/files/2026-12/PR_No166of2026.pdf'
TRAI_PR_TXT = ("TRAI Press Release 166/2026 (1 Dec 2026), Annexure-II Wireless (Mobile) Subscriber Base, Total row (PDF p.20), Oct-26: Reliance "
               "Jio 513,713,203; Bharti Airtel 496,914,062; Vodafone Idea 200,422,259; BSNL 94,796,509; MTNL 145,539; total 1,305,991,572 "
               "(the five sum exactly to the total; verified). Wireless (mobile) includes M2M cellular connections (PDF p.1 note). Share "
               "computed within this one regulator table")
TRAI_QPIR = 'https://trai.gov.in/sites/default/files/2026-10/QPIR_12102026.pdf'
RIL_MEDIA = 'https://www.ril.com/sites/default/files/2023-01/media-release-22-october-2022.pdf'
PRN_ERI = 'https://www.prnewswire.com/in/news-releases/ericsson-partners-with-jio-to-build-indias-first-5g-standalone-network-to-achieve-indias-digital-leadership-301650492.html'
RCR_JIO = 'https://www.rcrwireless.com/20221017/5g/reliance-jio-selects-ericsson-nokia-5g-deployment'
LR_JIO24 = 'https://www.lightreading.com/5g/what-we-know-about-jio-s-homegrown-5g-solution'
LR_JIO25 = 'https://www.lightreading.com/5g/jio-upended-indian-mobile-now-it-seeks-radio-buddies-to-go-global'
ET_JIO = ('https://economictimes.indiatimes.com/industry/telecom/telecom-news/telecom-service-quality-may-be-hit-if-semiconductor-'
          'shortage-continues/printarticle/86645224.cms')
HBL_JIO = ('https://www.thehindubusinessline.com/info-tech/we-want-to-be-a-global-technology-provider-moving-beyond-equipment-vendor-'
           'role-akash-ambani/article71604606.ece')
RIL_AR = 'https://nsearchives.nseindia.in/annual_reports/AR_29285_RELIANCE_2025_2026_A_11007429_28052026133947.pdf'
LIC_SHP_AUG26 = 'https://www.bseindia.com/xml-data/corpfiling/AttachHis/3a47d5bb-24fb-4538-a355-be147a11b51a.pdf'
LIC_SHP_MAR25 = ('https://www.licindia.in/documents/20121/88375/shareholding+pattern+March+2025.pdf/b018fb6e-4a1a-7938-121c-b512272dd0c9'
                 '?t=1744713340455')
VIL_AR25 = 'https://www.myvi.in/documents/106724/171100/VIL-Annual-Report-2024-25.pdf'
VIL_AR26 = 'https://www.myvi.in/documents/106724/171100/VIL-Annual-Report-2025-26.pdf'
VIL_SHP = 'https://www.myvi.in/documents/106724/182747/SHP-Report-30-09-2026.html'
NSB_Q4 = 'https://www.nsb.gov.bt/wp-content/uploads/2026/08/4th-QTR-2025-A5-size-Executives-35-copies.pdf'
NSB_Q3 = 'https://www.nsb.gov.bt/wp-content/uploads/2026/08/3rd-Quarter-Socio-Economic-Indicators-2025.pdf'
NSB_TXT = ("National Statistics Bureau, Socio-Economic Indicators of Bhutan, 4th Quarterly Issue 2025, p.12 (PDF p.14), telecommunications "
           "table, source line 'MoIT and BICMA': 'B-Mobile Subscribers 508,115 509,220', 'Tashicell Subscribers 319,766 336,439' (columns "
           "Q3, Q4 2025; the 3rd-quarter issue ends in 508,115 / 319,766, verified). Share computed within this one table over the two "
           "operators (509,220 + 336,439 = 845,659)")
ERI_BT = 'https://www.ericsson.com/en/news/2021/9/bhutan-telecom-gets-ericsson-5g'
BBS_BT = 'https://www.bbs.bt/163766/'
BT_AR25 = 'https://www.bt.bt/wp-content/uploads/2026/06/Annual-Report-2025-printing.pdf'
DHI_AR24 = 'https://dhi.bt/content/publication/2025/Annual-Report-2024.pdf'
TASHI_PR = 'https://www.tashicell.com/storage/app/media/Press%20Release.pdf'
TASHI_ABOUT = 'https://www.tashicell.com/about-us'
TRC_MKT = ('https://www.trc.gov.lk/content/files/news/comments_MAR/2.%20Retail%20Cellular%20Mobile%20Voice%20and%20Broadband%20'
           'Markets_Public%20V1.pdf')
SLT_CHAIR = 'https://www.slt.lk/reports-html/annual/2025/steering_with_vision_and_resolve/group_chairman_s_review.html'
SLT_INV = 'https://www.slt.lk/reports-html/annual/2025/supplementary_information/investor_information.html'
SLT_DIR = ('https://www.slt.lk/reports-html/annual/2025/financial_reports/annual_report_of_the_board_of_directors_on_the_affairs_of_'
           'the_company.html')
DT_SLT = ('https://developingtelecoms.com/telecom-technology/wireless-networks/19518-dialog-axiata-and-slt-mobitel-launch-commercial-'
          '5g-services.html')

ND_OPERATES = ND('no source read states that an equipment vendor operates or manages the mobile network')


def own_network(note='census row: own_network'):
    return dict(network_model='own_network', wholesale_network='not_applicable', network_model_note=note)


OPERATORS = [
    dict(region='Asia-Pacific', country='India', operator_name='Jio',
         name_note='Reliance Jio Infocomm Limited (RJIL), 100% Jio Platforms Limited, 66.43% Reliance Industries Limited',
         **own_network('census row: own_network; wiki note: also FWA VoNR'),
         parent_group=('independent', 'Reliance Industries: single-country conglomerate (operators in India only), holds 66.43% of Jio Platforms, '
                                      'which holds 100% of RJIL (RIL AR 2025-26 p.23); no telecom group above'),
         share=V(39.34, TRAI_PR, "Reliance Jio 513,713,203 / 1,305,991,572. " + TRAI_PR_TXT, 2026),
         share_source='regulator',
         subs=V(513713203, TRAI_PR, 'TRAI Oct 2026, Annexure-II, Reliance Jio wireless (mobile) subscribers incl. M2M', '2026-10'),
         launch=V(2022, RIL_MEDIA,
                  "Reliance Jio Infocomm media release (22 Oct 2022): 'the Jio Welcome Offer launched recently in Delhi, Mumbai, Kolkata, and "
                  "Varanasi'; 'Jio TRUE 5G EXPANDED TO CHENNAI AFTER DELHI, MUMBAI, KOLKATA AND VARANASI' (verified). The offer was free to Jio "
                  "users; the 5 Oct 2022 beta start (invite-only, news, not read) is the same year"),
         ran5=[R('Ericsson', 'not_disclosed', PRN_ERI,
                 "Ericsson (17 Oct 2022): 'long-term strategic 5G contract with ... Reliance Jio'; 'Ericsson's energy-efficient 5G Radio Access "
                 "Network (RAN) products ... and E-band microwave mobile transport solutions will be deployed in the 5G network for Jio' "
                 "(verified); no share wording. Light Reading (7 Jun 2024): Jio is 'almost entirely using 5G RAN from prominent vendors "
                 "Ericsson, Samsung and Nokia' (verified)"),
               R('Nokia', 'not_disclosed', RCR_JIO,
                 "RCR Wireless (17 Oct 2022): Nokia 'has been selected as a major supplier by Reliance Jio to supply 5G Radio Access Network "
                 "equipment from its AirScale portfolio countrywide in a multi-year deal' (verified); 'major supplier' is not a share category"),
               R('Samsung', 'not_disclosed', LR_JIO24,
                 "Light Reading (7 Jun 2024): Jio 'is almost entirely using 5G RAN from prominent vendors Ericsson, Samsung and Nokia' "
                 "(verified); no per-vendor share. Light Reading (13 Mar 2025): 'In 5G, it has pivoted largely to Ericsson and Nokia' "
                 "(verified), not a share category")],
         ran4=[R('Samsung', 'all', ET_JIO,
                 "Economic Times (30 Sep 2021): 'Samsung is the sole supplier to Reliance Jio' (verified; no generation stated, so coded to "
                 "4G only per the brief); Light Reading (13 Mar 2025): 'During the 4G era, Jio hired Samsung to provide the traditional RAN "
                 "equipment for its network' (verified)")],
         gov=[G('India', 'Life Insurance Corporation of India', 'state_owned_company', 6.68, 'Reliance Industries Limited', 'via_parent',
                '2026-03-31', RIL_AR,
                "RIL Integrated Annual Report 2025-26, standalone note 13.2 (PDF p.110), shareholders holding more than 5% at 31 Mar 2026: "
                "'Life Insurance Corporation of India 90,44,43,047 6.68' (verified). RIL AR p.23: 'The Company holds 66.43% of paid-up equity "
                "share capital of Jio Platforms Limited (JPL). JPL holds 100% of paid-up equity share capital of RJIL' (verified). LIC is a "
                "state-owned insurer, not a pension fund (brief). State link: LIC's post-OFS shareholding pattern (report date 7 Aug 2026, "
                "filed 19 Aug 2026): 'PRESIDENT OF INDIA' under Central Government/State Government(s), 11,384,912,004 shares, 90.00%, "
                "verified; LIC's Mar 2025 pattern: 'Promoter of the Corporation is the President of India acting through the Ministry of "
                "Finance Government of India' (verified)",
                link='stated_in_source', link_url=LIC_SHP_AUG26,
                chain='LIC 6.68% of Reliance Industries Ltd (31 Mar 2026) -> RIL 66.43% of Jio Platforms Ltd -> JPL 100% of Reliance Jio Infocomm Ltd',
                owner_body='President of India acting through the Ministry of Finance, Government of India (90.00% of LIC after the Aug 2026 offer for sale; 96.50% before)',
                owner_body_url=LIC_SHP_AUG26, board_seat='not_checked')],
         gov_note=("RIL AR 2025-26: 75 central/state-government or President-of-India shareholders collectively hold 0.10% of RIL (unnamed, "
                   "none at 5%). No other holder at 5% or more of RIL is a state body (Srichakra, Devarshi, Karuna, Tattvam LLPs are promoter "
                   "entities). Jio Platforms' minority holders were not read"),
         gov_dropped=[],
         core=V('Jio Platforms', HBL_JIO, "in-house (coordinator 2026-12-10, Viettel High Tech precedent, coded_batch1). Jio's own stack: Akash Ambani (Hindu BusinessLine, Oct 2026): 'Our team designed, built and deployed the Jio network "
                 "primarily on proprietary technology, from the radio access network to the core. We developed our own end-to-end 5G SA "
                 "stack' (verified). No third-party core vendor is named"),
         first_contract=V('2022-10-17', PRN_ERI,
                          "Ericsson (17 Oct 2022): 'has entered into a long-term strategic 5G contract with ... Reliance Jio Infocomm Ltd. "
                          "(Jio)'; 'the first partnership between Jio and Ericsson for radio access network deployment' (verified); Nokia's "
                          "deal was announced the same day (RCR, verified). Samsung's 5G contract date is not stated"),
         vendor_operates=ND_OPERATES),
    dict(region='Asia-Pacific', country='India', operator_name='Vi',
         name_note='Vodafone Idea Limited (Vi); Government of India 49.00%',
         **own_network(),
         parent_group=('independent', 'Government of India 49.00%; promoters Aditya Birla Group and Vodafone Group 25.64% together (30 Sep 2026); '
                                      'the AR lists Vodafone entities as having significant influence, not control (AR 2025-26 p.234); no source '
                                      'says Vodafone consolidates Vi'),
         share=V(15.35, TRAI_PR, "Vodafone Idea 200,422,259 / 1,305,991,572. " + TRAI_PR_TXT, 2026),
         share_source='regulator',
         subs=V(200422259, TRAI_PR, 'TRAI Oct 2026, Annexure-II, Vodafone Idea wireless (mobile) subscribers incl. M2M', '2026-10'),
         launch=V(2025, VIL_AR25,
                  "Vodafone Idea AR 2024-25 p.33: 'In March 2025, your Company launched 5G services in Mumbai, Maharashtra'; p.21: 'initiated "
                  "the rollout of 5G services in March 2025' (verified). The census row's 'Jan 2025' is not supported by any page read"),
         ran5=[R('Nokia', 'not_disclosed', VIL_AR25,
                 "Vi AR 2024-25 p.20: 'in September 2024 ... concluded contracts for approximately ₹300 Bn with three global technology "
                 "partners-Nokia, Ericsson, and Samsung-for the supply of network equipment over a three-year period' (verified); no vendor "
                 "or generation split"),
               R('Ericsson', 'not_disclosed', ERI_VI, "Ericsson release (14 May 2025): 'Vi has deployed Ericsson\'s high-performing Massive MIMO radios to launch its 5G service in the capital city' (verified; AIR 3268 and AIR 3255, Delhi NCR); the Oct 2024 contract is said to increase Ericsson's 'footprint and market share with Vi' (no percentage). Also named in the AR 2024-25 p.20 sentence above [vendV1]"),
               R('Samsung', 'not_disclosed', VIL_AR25, "same AR sentence (verified); no share wording")],
         ran4=[], ran4_note=("no 4G RAN vendor split in any page read: the Sep 2024 contracts cover 'network equipment' without generation; "
                             "Huawei's 4G role appears only in the cached answer (Reuters, 11 Mar 2022; host not fetched)"),
         gov=[G('India', 'Department of Investment and Public Asset Management (Government of India), acting through the President of India',
                'government_ministry', 49.0, 'Vodafone Idea Limited', 'direct', '2026-09-30', VIL_SHP,
                "Vi shareholding pattern for the quarter ended 30-09-2026: Central Government / President of India, 1 holder, 53,083,184,899 "
                "shares, 49 % of 108,343,035,001 (verified). AR 2025-26 (31 Mar 2026, pp.92, 205): 'Department of Investment and Public Asset "
                "Management (Government of India) 53,08,31,84,899 49.00%' against 22.60% a year earlier (verified); p.65 and note 4 record "
                "the allotment on conversion of spectrum dues. Latest filing wins",
                board_seat='not_checked')],
         gov_note=("No other government holder at 5%: AR 2025-26 and the Sep 2026 pattern list no State Government/Governor holding and no "
                   "government-promoted body corporate; sovereign wealth funds 0.02% in aggregate (cached answer)"),
         gov_dropped=[],
         core=ND("Vi AR 2024-25: 'The Pan-India core network is fully equipped to support 5G non-standalone (NSA) technology' (verified, "
                 "PDF p.21); no core vendor named in any page read"),
         first_contract=V('2024-09', VIL_AR25,
                          "Vi AR 2024-25 p.20: 'A major milestone was achieved in September 2024 when your Company concluded contracts for "
                          "approximately ₹300 Bn with three global technology partners-Nokia, Ericsson, and Samsung' (verified); month only, "
                          "no day stated"),
         vendor_operates=ND_OPERATES),
    dict(region='Asia-Pacific', country='Bhutan', operator_name='Bhutan Telecom',
         name_note='Bhutan Telecom Limited (B-Mobile), 100% Druk Holding and Investments Ltd',
         **own_network(),
         parent_group=('independent', 'Wholly owned by Druk Holding and Investments (DHI), whose sole shareholder is the Ministry of Finance, '
                                      'Royal Government of Bhutan (BT AR 2025; DHI AR 2024); state-owned, no telecom parent'),
         share=V(60.22, NSB_Q4, "B-Mobile 509,220 / 845,659. " + NSB_TXT + ". BICMA's own split could not be read", 2025),
         share_source='regulator',
         subs=V(509220, NSB_Q4, "NSB Q4 2025 table (source MoIT and BICMA), B-Mobile subscribers; Bhutan Telecom's AR 2025 reports 471,017 "
                                "'active' mobile subscribers (different definition)", '2025-Q4'),
         launch=V(2021, BBS_BT,
                  "BBS: 'Bhutan Telecom launched the 5G commercial network today for its users in the core town areas of Thimphu, Paro and "
                  "Phuentshogling' (verified; the saved page carries no date, the cached answer gives 27 Dec 2021). Census row: Dec 2021"),
         ran5=[R('Ericsson', 'not_disclosed', ERI_BT,
                 "Ericsson (21 Sep 2021): 'The contract includes 5G Non-Standalone (NSA) deployment that covers Ericsson Radio System "
                 "products and solutions' (WebFetch extraction; page refuses curl); no share wording")],
         ran4=[R('Ericsson', 'not_disclosed', ERI_BT,
                 "Ericsson (21 Sep 2021): 'Ericsson has partnered with Bhutan Telecom since 2004 when the first mobile network was deployed "
                 "in the country' (WebFetch extraction); no share wording; the 2013 LTE contract and 'prime vendor' wording are in the cached "
                 "answer only")],
         gov=[G('Bhutan', 'Druk Holding and Investments Limited (DHI)', 'state_holding_company', 100.0, 'Bhutan Telecom Limited', 'direct',
                '2025-12-31', BT_AR25,
                "BT AR 2025 (PDF p.40, share capital note): shareholder 'Druk Holding & Investment Ltd.' 3,894,610 shares, 100%; p.61: 'The "
                "Company is formed as a wholly owned subsidiary of Druk Holding & Investments Limited (DHI)'; p.17: 'All the members of the "
                "Board of BT are identified and appointed by the DHI' (verified)", board_seat='yes'),
            G('Bhutan', 'Ministry of Finance, Royal Government of Bhutan', 'government_ministry', 100.0, 'Druk Holding and Investments Limited',
              'via_parent', '2024-12-31', DHI_AR24,
              "DHI AR 2024 (PDF p.72): 'The Ministry of Finance, Royal Government of Bhutan (RGoB) is DHI's sole shareholder'; p.131: "
              "'Ministry of Finance (MoF), Royal Government of Bhutan 100% 100%'; p.109: Bhutan Telecom Ltd 100% (verified)",
              chain='Ministry of Finance 100% of DHI (2024) -> DHI 100% of Bhutan Telecom Ltd (31 Dec 2025)', board_seat='not_checked')],
         gov_note="No other holder: BT AR 2025 lists DHI as the only shareholder",
         gov_dropped=[],
         core=V('Ericsson', ERI_BT,
                "Ericsson (21 Sep 2021): the contract includes 'Packet Core upgrade, OSS/BSS 5G enhancements initially' and '5G Standalone "
                "(SA) introduction in subsequent years' (WebFetch extraction): the NSA packet core used for 5G; no SA core deployment stated"),
         first_contract=V('2021-09-21', ERI_BT,
                          "Ericsson announcement dated 21 Sep 2021 of the 5G NSA contract (WebFetch extraction); the signing date is not stated "
                          "(announcement date)"),
         vendor_operates=ND_OPERATES),
    dict(region='Asia-Pacific', country='Bhutan', operator_name='Tashicell',
         name_note='Tashi InfoComm Private Limited (TashiCell), under Tashi Group of Companies',
         **own_network(),
         parent_group=('independent', 'Private company, a separate entity under Tashi Group of Companies (Bhutan; not a telecom group with other '
                                      'operators); no shareholder register found (tashicell.com/about-us)'),
         share=V(39.78, NSB_Q4, "Tashicell 336,439 / 845,659. " + NSB_TXT + ". BICMA's own split could not be read", 2025),
         share_source='regulator',
         subs=V(336439, NSB_Q4, 'NSB Q4 2025 table (source MoIT and BICMA), Tashicell subscribers', '2025-Q4'),
         launch=V(2021, TASHI_PR,
                  "TashiCell press release (15 Dec 2021): 'TashiCell ... today introduced its 5G services'; 'The 5G services are initially "
                  "available in Thimphu, Paro and Phuntsholing Thromdes' (verified)"),
         ran5=[], ran5_note='no 5G RAN vendor named in any page read (company press release and network page name none); vendV1 2026-12-11: two further searches found none',
         ran4=[], ran4_note='no 4G RAN vendor named in any page read',
         gov=[], gov_note=("No state holder found: Tashicell's own page names no shareholders. Its board includes 'the Director of National "
                           "Pension and Provident Fund of Bhutan' as a non-executive director (tashicell.com/about-us, verified); NPPF is not in "
                           "schema.PENSION_FUNDS and no NPPF shareholding is stated. govC 2026-12-11: no shareholding source found (Tashicell's page names no shareholders; searches of BICMA/MoF/NPPF material found none). NPPF was not set up by its own Act: secondary sources say a Royal Charter (30 Mar 2000) / Executive Order 2002, operating under the NPPF Rules and Regulations 2002; a dedicated Act is still a bill (Bhutan press, 2025-26). The first pension criterion (own law) is therefore not met and the board-composition criterion is unread (nppf.org.bt board pages unreadable), so the board seat alone is not coded. fu2 2026-12-11 (user rule: a stake only if a source says NPPF holds Tashicell shares; a director alone is a note): NPPF Annual Report 2025 p.30 board table lists its Company Secretary Kinga Dema with 'Directorship in other organizations: Tashi InfoCom Pvt. Ltd' (data/5g_direct/fu2/nppf_ar2025.pdf); the report names no NPPF shareholding in Tashi InfoComm, so no stake is coded"),
         gov_dropped=[],
         core=ND('no 5G core or NSA EPC vendor named in any page read'),
         first_contract=ND('no vendor contract date found'),
         vendor_operates=ND_OPERATES),
    dict(region='Asia-Pacific', country='Sri Lanka', operator_name='SLT-Mobitel',
         name_note='Mobitel (Pvt) Ltd, mobile subsidiary of Sri Lanka Telecom PLC (SLT-Mobitel)',
         **own_network(),
         parent_group=('independent', 'Sri Lanka Telecom PLC: Secretary to the Treasury 50.23% (31 Dec 2025), state-controlled; the other 44.98% holder '
                                      '(Global Telecommunications Holdings N.V.) is a minority; no telecom group controls it'),
         share=V(24.6, TRC_MKT, "TRCSL, Retail Cellular Mobile Voice and Broadband Markets (market review), p.10: 'Mobitel accounted for 24.6% of "
                                "mobile subscriptions at end-September 2025' (Dialog 62%, Hutch 13.4%; verified)", 2025),
         share_source='regulator',
         launch=V(2025, SLT_CHAIR,
                  "SLT Annual Report 2025, Group Chairman's review: 'A historic milestone in our technological journey was the commercial "
                  "launch of 5G in December 2025' (verified). Developing Telecoms (19 Dec 2025): Dialog Axiata and SLT-Mobitel 'commercially "
                  "launched their respective 5G networks on Thursday' (18 Dec 2025, inferred; verified)"),
         ran5=[], ran5_note=("no 5G RAN vendor named for the commercial network: Developing Telecoms says only that Mobitel 'was trialling "
                             "5G-Advanced technology with radio equipment from ZTE' (a trial, not coded). vendV1 2026-12-11: three further searches found no commercial RAN vendor (Rakuten Symphony Open RAN is an MoU pilot, Huawei a 2019 demo)"),
         ran4=[], ran4_note='no 4G RAN vendor named in any page read',
         gov=[G('Sri Lanka', 'Secretary to the Treasury (Government of Sri Lanka)', 'government_ministry', 50.23, 'Sri Lanka Telecom PLC',
                'via_parent', '2025-12-31', SLT_INV,
                "SLT Annual Report 2025, investor information, major shareholders at 31 Dec 2025: '1. Secretary to the treasury 906,564,409 "
                "50.23' (verified). Directors' report: Mobitel (Pvt) Ltd is a subsidiary of the Company (mobile telecommunication services; "
                "holding percentage not stated on the page read). 'Notices have been received from the two major shareholders, Secretary to "
                "the Treasury and the Global Telecommunications Holdings N.V. ... nominating' directors (verified)",
                chain='Secretary to the Treasury 50.23% of Sri Lanka Telecom PLC (31 Dec 2025) -> SLT holds Mobitel (Pvt) Ltd (subsidiary; % not stated)',
                link='stated_in_source', link_url=SLT_DIR, board_seat='yes')],
         gov_note=("SLT major shareholders (31 Dec 2025): Secretary to the Treasury 50.23%, Global Telecommunications Holdings N.V. 44.98% "
                   "(SLT Annual Report 2019 p.48: 'Global Telecommunications Holdings N.V. is the holding company of Maxis, the Malaysia-based telecommunication company'; a non-controlling shareholder, not a parent of SLT; no source read ties GTH or Maxis to a government, so no row; SLT AR 2025 names no owner of GTH), Employee's Provident Fund 1.40%, Sri Lanka Insurance Corporation Life Fund 0.98%"),
         gov_dropped=["Employees' Provident Fund 1.40% of Sri Lanka Telecom PLC (31 Dec 2025, SLT investor information; pension fund below "
                      "5%; board seat not checked)"],
         core=ND('no 5G core or NSA EPC vendor named in any page read (ZTE appears only for a 5G-Advanced radio trial)'),
         first_contract=ND('no vendor contract date found'),
         vendor_operates=ND_OPERATES),
]
