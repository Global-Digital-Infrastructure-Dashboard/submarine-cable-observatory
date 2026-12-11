"""Coder coding of second-half census batch census14 (Taiwan: Asia Pacific Telecom, Chunghwa Telecom, FET, Taiwan Mobile, Taiwan Star;
5 operators), coded on 2026-12-10 under Prof. Shen's schema (schema.py) and the Stage 3 brief (stage3_coding_brief.md). Values come only
from the cited page, read at coding time; anything a page didn't state is not_disclosed. The per-fact log is
5g_expansion/verify_2026-12-10_census14.csv (copies of the fetched pages, the NCC statistics PDF with extracted text, Chunghwa's
2025 Form 20-F and FET's 2025 annual report, in data/5g_direct/census14/). Not cited at all: Wikipedia, LinkedIn, PowerTec, factrail,
marketscreener, Simply Wall St, investing.com, mpmonitor and the like. Pages from ericsson.com refuse curl (Cloudflare); their text
was read with WebFetch and is not saved (the verify rows say so).

Batch notes:
- Shares are computed within one regulator table (allowed by the brief): NCC, 'Mobile communications market statistics, 2025 Q4'
  (2025 年第 4 季行動通訊市場統計資訊, Table 2, 行動通訊用戶數 by operator, unit 萬戶, the third month of the quarter, IoT numbers
  excluded): total 2,831.9, Chunghwa 1,123.9, Taiwan Mobile 893.5, Far EasTone 814.5 (the three sum exactly to the total). Shares
  39.69%, 31.55%, 28.76%. NCC's own quarterly 'market share observation' PDF and the 2024/2025 Communications Market Reports (Q4 2023:
  40.26 / 30.08 / 29.67; Q2 2025: 39.1 / 32.6 / 28.3, per the NCC site's search snippet, not read by us) give the same kind of
  figure; ncc.gov.tw files refuse our fetches (403), so only the Q4 2025 PDF, served from api.ncc.gov.tw, was read. Counts are in
  the NCC table's unit of 10,000 lines, so subs are rounded to 10,000 and the note says so.
- Asia Pacific Telecom and Taiwan Star no longer exist as separate operators. NCC Q4 2025 table note 5: '2023 年 12 月台灣大哥大及台灣之星、遠傳及亞太合併'
  (Taiwan Mobile and Taiwan Star, FET and APT merged in Dec 2023); the table has columns for the three survivors only. The brief's
  rule 'keep the separate row until a source says the networks or brands merged' is therefore met for both: a source says they merged.
  Both rows are still coded (the census row and the batch require them, sample_status 'main' as in the census list) with their
  historical 5G facts (launch, vendors, core, first contract), share ND (no regulator share for them was found; the 2020-21 NCC
  reports did not publish one and the ncc.gov.tw 2023 statistics PDF could not be fetched) and no subs. Whether a dissolved
  operator should stay in the 5G sample: settled 2026-12-11 (Prof. Shen wants nothing excluded and filters herself): both rows
  stay main with sample_status_note 'merged into <operator>, Dec 2023' and are left out of the GSA-comparable count.
- Launch years. Chunghwa: 2020, 'We launched 5G services on June 30, 2020' (20-F FY2025). Taiwan Mobile: 2020 (press launch 30 Jun,
  live at midnight 1 Jul). FET: 2020 (Ericsson, 3 Jul 2020: 'The commercial network went live today, July 3'; RCR says July). Taiwan
  Star: 2020 (RCR 6 Aug 2020; Nokia 19 Jul 2021: 'TST launched 5G services last summer'). Asia Pacific Telecom: 2020, 22 Oct 2020
  (Taipei Times 23 Oct 2020: 'APT made the remarks after launching its 5G services on 3.5-gigahertz and millimeter-wave on the 28-gigahertz
  band'; RCR: 'launched commercial 5G services in October via a spectrum sharing agreement with FET'). Nokia says APT's own 5G NSA
  core and MOCN service went live in 'mid-August' 2021 (Ericsson: 'The network went live in August 2021'); the census row lists
  Aug 2021; Oct 2020. The rule is the first date paying customers could use 5G, so 2020; the 2021 date is kept in the note.
  The NCC (Q4 2025 table, note 4) says 'from July 2020 the five operators successively provided 5G'.
- APT RAN: Nokia (4 Aug 2020, 'single vendor for 5G New Radio (NR)', 28 GHz mmWave) and Ericsson (15 Jan / 19 Aug 2021, shared 3.5 GHz
  and 700 MHz MOCN RAN with FET; 'APT's radio access network (RAN) equipment has been replaced with Ericsson's high-performing RAN
  solutions') both coded not_disclosed: Nokia's 'single vendor' wording dates from before the Ericsson/FET MOCN, so neither is 'all'.
  No source names the replaced vendor for 5G, so no switch is logged (the 'replaced' RAN is APT's 4G RAN, installed by Ericsson in 2016
  per the cached answer, not read).
- Taiwan Star core: the May 2020 Nokia deal names Subscriber Data Management and NetAct for an NSA network (which uses the existing
  EPC); no 5G core or EPC vendor is named, so ND (not coded from SDM alone).
- Government holders: Chunghwa Telecom is the only Taiwanese operator with a state holder. MOTC 35.29% (20-F FY2025: 'the government of
  the ROC, through the MOTC'; stake unchanged since 2023), board_seat yes ('all non-independent board members were appointed by the
  MOTC'). The 20-F's table puts the 'ROC government' (MOTC 'and other government-controlled entities') at 40.76% on 28 Feb 2026;
  the other ~5.5% is not itemised (the cached answer's Chunghwa Post 2.06%, Labor funds are not from a page we read), so only
  the MOTC row is coded. Taiwan Mobile: 'No government agency individually owns more than 5%' (15 Jul 2026; 'Government agencies' as a
  category hold 6.60%, unnamed). FET: Chunghwa Post 2.37% and Labor Pension Fund (New Scheme) 1.56% (15 Jul 2025), both below 5%.
  APT: Hon Hai ~40% (private; no state holder found). Taiwan Star: no source read.
- parent_group is 'independent' for all five: Chunghwa is state-controlled (precedent: ANTEL, Uzbektelecom); FET's largest holder
  Yuan Ding Investment (29.58%) is 100% Far Eastern New Century Corporation, a non-telecom conglomerate with no other operator in
  the panel; Taiwan Mobile has no controlling holder (Taiwan Fixed Network 11.03% largest); APT (Hon Hai ~40%) and Taiwan Star
  merged into FET and Taiwan Mobile.
"""
from schema import G, ND, R, S, V, register

CODED_AT = '2026-12-10'

register(
    domains={
        'government': ['ncc.gov.tw'],
        'company': ['sec.gov', 'taiwanmobile.com', 'fetnet.net', 'ericsson.com', 'nokia.com'],
        'news': ['rcrwireless.com', 'taipeitimes.com', 'lightreading.com'],
    },
)

NCC = ('https://api.ncc.gov.tw/chncc/app/data/doc?id=587&module=commonMessage587&detailNo=1486197007730085888'
       '&serno=2f0f3c29-8aa4-4bed-86cb-365e2a1e02c2&type=s&preview=undefined&aplistdn=undefined')
NCC_TABLE = ("NCC, 'Mobile communications market statistics, 2025 Q4' (2025 年第 4 季行動通訊市場統計資訊), Table 2 行動通訊用戶數 (unit 萬戶, "
             "third month of the quarter, IoT numbers excluded): 2025 Q4 total 2,831.9, Chunghwa 1,123.9, Taiwan Mobile 893.5, Far EasTone "
             "814.5 (columns 所有業者 / 中華 / 台灣大哥大 / 遠傳; the three sum exactly to the total; verified). Share computed within "
             "this one regulator table")
NCC_NOTE4 = ("NCC table note 4: '自 2020 年 7 月起，5 大電信業者陸續提供 5G 服務' (from July 2020 the five operators successively provided "
             "5G; verified)")
NCC_MERGER = ("NCC Q4 2025 table note 5: '2023 年 12 月台灣大哥大及台灣之星、遠傳及亞太合併' (in Dec 2023 Taiwan Mobile and Taiwan Star, "
              "FET and APT merged; verified); the table has columns for Chunghwa, Taiwan Mobile and FET only")
CHT20F = 'https://www.sec.gov/Archives/edgar/data/1132924/000119312526155848/cht-20251231.htm'
RCR_CHT = 'https://rcrwireless.com/20200318/5g/chunghwa-telecom-selects-ericsson-nokia-5g-vendors'
NOK_CHT = 'https://www.nokia.com/newsroom/nokia-secures-5g-contract-with-chunghwa-telecom/'
ERI_CHT = 'https://www.ericsson.com/en/news/2020/7/chunghwa-telecom-launches-commercial-5g-with-ericsson'
LR_CHT = 'https://www.lightreading.com/5g/nokia-bags-5g-small-cell-deal-with-chunghwa-telecom'
NOK_TWM = 'https://www.nokia.com/about-us/news/releases/2020/06/29/nokia-wins-exclusive-taiwan-mobile-5g-deal/'
NOK_TWM_SA = 'https://www.nokia.com/newsroom/nokia-deploys-5g-standalone-core-network-for-taiwan-mobile/'
TWM_LAUNCH = 'https://english.taiwanmobile.com/about/news/pressReleases_20200811_100217.html'
TWM_MAJOR = 'https://english.taiwanmobile.com/investor/majorInstitutionalShareholders.html'
ERI_FET = 'https://www.ericsson.com/en/news/2020/7/fet-launches-ericsson-powered-5g-in-taiwan'
ERI_FET_2020 = 'https://www.ericsson.com/en/press-releases/2020/3/far-eastone-selects-ericsson-for-5g'
ERI_FET_2021 = 'https://www.ericsson.com/en/press-releases/2021/3/far-eastone-taiwan-expands-exclusive-ericsson-5g-partnership'
RCR_1M = 'https://www.rcrwireless.com/20201216/business/taiwan-5g-users-exceed-1-million-five-months'
FET_AR = ('https://www.fetnet.net/content/dam/fetnet/user_resource/corp/documents/en/Shareholders-Meeting/2026/'
          '2025%20Annual%20reprot(E).pdf')
NOK_APT = 'https://www.nokia.com/newsroom/nokia-selected-by-asia-pacific-telecom-as-sole-5g-nsasa-vendor/'
NOK_APT_LIVE = ('https://www.nokia.com/newsroom/nokia-and-asia-pacific-telecom-launch-live-5g-service-using-taiwans-first-shared-'
                'wireless-network/')
ERI_APT_2021 = 'https://www.ericsson.com/en/press-releases/2021/1/ericsson-selected-by-apt-for-first-5g-multi-operator-core-network-in-taiwan'
ERI_APT_AUG = ('https://www.ericsson.com/en/news/2021/8/ericsson-supports-asia-pacific-telecom-to-launch-taiwans-first-5g-non-'
               'standalone-multi-operator-core-network')
TPT_APT = 'https://taipeitimes.com/News/biz/archives/2020/10/23/2003745607'
NOK_TST = 'https://www.nokia.com/newsroom/nokia-selected-by-taiwan-star-telecom-as-5g-network-provider/'
NOK_TST_2021 = 'https://www.nokia.com/newsroom/nokia-extends-5g-installed-base-with-taiwan-star-telecom-expansion-deal/'
NOK_TST_2019 = ('https://www.nokia.com/newsroom/taiwan-star-telecom-expands-lte-services-and-prepares-for-5g-migration-with-nokia-'
                'end-to-end-portfolio/')
RCR_TST = 'https://www.rcrwireless.com/20200806/5g/taiwan-start-launches-commercial-5g-services'

ND_OPERATES = ND('no source states that an equipment vendor operates or manages the mobile network')


def own_network(note='census row: own_network'):
    return dict(network_model='own_network', wholesale_network='not_applicable', network_model_note=note)


OPERATORS = [
    dict(region='Asia-Pacific', country='Taiwan', operator_name='Asia Pacific Telecom',
         name_note='Asia Pacific Telecom Co., Ltd. (APT); merged into Far EasTone in Dec 2023, no longer a separate operator',
         sample_status_note='merged into FET, Dec 2023',
         **own_network('census row: own_network; RAN-sharing with FET (MOCN since Aug 2021); merged into FET Dec 2023'),
         parent_group=('independent', 'Hon Hai ~40% (private, non-telecom; Taipei Times 23 Oct 2020); merged into FET Dec 2023 (NCC), whose '
                                      'largest holder is Far Eastern New Century (non-telecom). No telecom group above'),
         share=ND('merged into FET in Dec 2023 (' + NCC_MERGER + '); no regulator share for APT found: the 2023 NCC report lists only the '
                  'three largest operators, and the ncc.gov.tw 2023 statistics PDF refused our fetch'),
         launch=V(2020, TPT_APT,
                  "Taipei Times (23 Oct 2020): 'APT made the remarks after launching its 5G services on 3.5-gigahertz and millimeter-wave on "
                  "the 28-gigahertz band'; 'APT yesterday unveiled its 5G tariffs, ranging from NT$599 to a flat rate starting at NT$1,399' "
                  "(launch ceremony 22 Oct 2020; verified). RCR (16 Dec 2020): 'Asia Pacific Telecom launched commercial 5G services in "
                  "October via a spectrum sharing agreement with FET' (verified). Nokia (26 Oct 2021): APT 'launched 5G services on "
                  "Taiwan's 3.5GHz frequency band by utilizing Nokia's 5G NSA Core in mid-August' (2021, its own core and MOCN service; "
                  "the census row lists Aug 2021; Oct 2020). First-use rule: 2020. " + NCC_NOTE4),
         ran5=[R('Nokia', 'not_disclosed', NOK_APT,
                 "Nokia (4 Aug 2020): APT selected Nokia 'as the single vendor for 5G New Radio (NR) in a deal that also encompasses 5G "
                 "core (non-standalone and standalone), security and monetization'; 28 GHz mmWave (verified). Superseded in practice by "
                 "the shared MOCN RAN below, so not coded 'all'"),
               R('Ericsson', 'not_disclosed', ERI_APT_AUG,
                 "Ericsson (19 Aug 2021): 'APT's radio access network (RAN) equipment has been replaced with Ericsson's high-performing RAN "
                 "solutions' for the 5G NSA MOCN shared with FET (WebFetch extraction; page refuses curl); Ericsson (15 Jan 2021): "
                 "5G-ready Radio System products, 700 MHz shared RAN for 4G and 5G")],
         ran4=[R('Ericsson', 'not_disclosed', ERI_APT_2021,
                 "Ericsson (15 Jan 2021): APT's nationwide LTE network modernised; 'currently installed Ericsson basebands will be "
                 "modernized to the latest 5G technology standard' (WebFetch extraction; page refuses curl). Airspan TD-LTE small cells "
                 "(2.6 GHz) appear only in a cached answer (not read)")],
         gov=[], gov_note=("No state holder found: Taipei Times (23 Oct 2020) 'APT, 40 percent owned by Hon Hai Precision Industry Co' "
                           "(private). No APT shareholder register read; the company no longer exists (merged into FET)"),
         gov_dropped=[],
         core=V('Nokia', NOK_APT_LIVE,
                "Nokia (26 Oct 2021): 'its 5G Core is serving Asia Pacific Telecom Co. Ltd.'s (APT) live 5G Non-Standalone (NSA) and VoLTE "
                "service, using the Multi-Operator Core Networks (MOCN) capability to share the 5G RAN' (Nokia Cloud Packet Core, "
                "Registers, Signaling, Policy, Charging); Nokia (4 Aug 2020): the deal 'encompasses 5G core (non-standalone and "
                "standalone)' (verified)"),
         first_contract=V('2020-08-04', NOK_APT,
                          "Nokia (4 Aug 2020): 'selected by Taiwanese mobile operator Asia Pacific Telecom (APT) as the single vendor for 5G "
                          "New Radio (NR)' (verified). Ericsson's 2016 LTE award and Jan 2021 RAN modernisation are not first 5G contracts"),
         vendor_operates=ND_OPERATES),
    dict(region='Asia-Pacific', country='Taiwan', operator_name='Chunghwa Telecom',
         name_note='Chunghwa Telecom Co., Ltd. (MOTC 35.29%)',
         **own_network(),
         parent_group=('independent', 'Government of the ROC through the MOTC, 35.29% and appoints all non-independent directors (20-F FY2025); '
                                      'state-controlled, no telecom parent (as ANTEL, Uzbektelecom)'),
         share=V(39.69, NCC, "Chunghwa 1,123.9 / 2,831.9 (10,000-line units). " + NCC_TABLE, 2025),
         share_source='regulator',
         subs=V(11239000, NCC, 'NCC Table 2 mobile subscriptions, 1,123.9 萬戶 (rounded to 10,000; excludes IoT numbers)', '2025-Q4'),
         launch=V(2020, CHT20F,
                  "Chunghwa Telecom 20-F FY2025 (filed 15 Apr 2026): 'We launched 5G services on June 30, 2020' (verified); Ericsson "
                  "(Jul 2020): 'launched commercial services, the first in Taiwan, on June 30'. " + NCC_NOTE4),
         ran5=[R('Ericsson', 'not_disclosed', ERI_CHT,
                 "Ericsson (Jul 2020): 'Ericsson has deployed Ericsson Radio System 5G non-standalone technology on the 3.5GHz and 2.1GHz "
                 "bands for CHT' (WebFetch extraction; page refuses curl); RCR (18 Mar 2020): 'selected Ericsson and Nokia as 5G RAN "
                 "vendors' (verified). No share wording"),
               R('Nokia', 'some', NOK_CHT,
                 "Nokia (18 Mar 2020): 'Nokia is responsible for 5G radio network deployment in the Central and Southern Region of Taiwan' "
                 "(verified): a regional share, coded 'some'")],
         ran4=[R('Nokia', 'not_disclosed', LR_CHT,
                 "Light Reading (Oct 2020), CHT's mobile-division president: 'We are an existing customer of Nokia's 4G small cells "
                 "portfolio'; 'over 2,500 sets of 4G small cells' (verified): small cells only, no whole-network share. No source read "
                 "names CHT's macro 4G RAN vendors")],
         gov=[G('Taiwan', 'Ministry of Transportation and Communications (MOTC), on behalf of the ROC government', 'government_ministry',
                35.29, 'Chunghwa Telecom Co., Ltd.', 'direct', '2026-02-28', CHT20F,
                "20-F FY2025, Item 7.A table: MOTC 2,737,718,976 shares, 35.29% (unchanged at 31 Mar 2023, 2024, 2025 and 28 Feb 2026); "
                "'As of December 31, 2025, our largest shareholder, the government of the ROC, through the MOTC, owned approximately "
                "35.29% of our outstanding common shares... as all non-independent board members were appointed by the MOTC' (verified). "
                "The table's 'ROC government' line (MOTC 'and other government-controlled entities') is 40.76% at 28 Feb 2026; the "
                "other holders are not itemised, so no separate row. Company says it was privatised 12 Aug 2005 (state below 50%)",
                board_seat='yes')],
         gov_note=("Chunghwa 20-F FY2025: 'the government, through its control over our board, as all non-independent board members were "
                   "appointed by the MOTC, may continue to have the ability to control our business'. ROC government incl. other "
                   "government-controlled entities 40.76% (28 Feb 2026); the 5.47% beyond MOTC is not named. Other 5% holder: Shin Kong "
                   "Life Insurance (private)"),
         gov_dropped=[],
         core=V('Ericsson', RCR_CHT,
                "RCR (18 Mar 2020): 'Ericsson said that Chunghwa Telecom will use the vendor's Radio System base stations and Ericsson's 5G "
                "Core, including its 5G Evolved Packet Core' (verified); Ericsson (Jul 2020): 'Ericsson is also the sole provider of CHT's "
                "5G Core network' (NSA EPC used for 5G; WebFetch extraction). The company-tier source outranks RCR and agrees"),
         first_contract=V('2020-03-18', NOK_CHT,
                          "Nokia (18 Mar 2020): 'Nokia today announced that it has been selected as 5G RAN vendor by Chunghwa Telecom' "
                          "(verified); RCR (18 Mar 2020): Ericsson and Nokia both selected that day. Contract signing day not stated "
                          "(announcement date)"),
         vendor_operates=ND_OPERATES),
    dict(region='Asia-Pacific', country='Taiwan', operator_name='FET',
         name_note='Far EasTone Telecommunications Co., Ltd. (absorbed Asia Pacific Telecom in Dec 2023)',
         **own_network('census row: own_network; RAN-sharing with Asia Pacific Telecom (merged into FET Dec 2023)'),
         parent_group=('independent', 'Yuan Ding Investment Corporation 29.58% of FET (15 Jul 2025), 100% owned by Far Eastern New Century '
                                      'Corporation (FET AR 2025 p.22, 28 Feb 2026), a non-telecom conglomerate; no telecom group above'),
         share=V(28.76, NCC, "FET 814.5 / 2,831.9 (10,000-line units). " + NCC_TABLE + ". Includes the former APT after the Dec 2023 merger", 2025),
         share_source='regulator',
         subs=V(8145000, NCC, 'NCC Table 2 mobile subscriptions, 814.5 萬戶 (rounded to 10,000; excludes IoT numbers)', '2025-Q4'),
         launch=V(2020, ERI_FET,
                  "Ericsson (3 Jul 2020): 'The commercial network went live today, July 3' (WebFetch extraction; page refuses curl); RCR (16 "
                  "Dec 2020): 'Far EasTone has signed up about 300,000 5G subscribers since the launch of its services in July' (verified). "
                  + NCC_NOTE4),
         ran5=[R('Ericsson', 'all', ERI_FET,
                 "Ericsson (3 Jul 2020): RAN and 5G core technology 'provided solely by Ericsson'; Ericsson Taiwan's president: 'the sole "
                 "supplier of its 5G radio access network' (WebFetch extraction); Ericsson (13 Mar 2020): Ericsson to deploy FET's 5G RAN "
                 "across low, mid and high bands; Ericsson (2 Mar 2021): Radio System products incl. AIR for mid-band and mmWave. FET AR "
                 "2025 p.132 also names Nokia and MediaTek as partners in spectrum-efficiency/AI work, not as RAN suppliers")],
         ran4=[R('Ericsson', 'all', ERI_FET_2020,
                 "Ericsson (13 Mar 2020): 'Ericsson is currently the sole provider of FET's 4G LTE network' (WebFetch extraction; page "
                 "refuses curl)")],
         gov=[], gov_note=("FET AR 2025 top-ten holders (15 Jul 2025): Yuan Ding Investment 29.58% (100% Far Eastern New Century), Chunghwa Post "
                           "2.37%, Labor Pension Fund (New Scheme) 1.56%; none a state holder at 5% (verified). The cached answer's "
                           "'Government agencies 4.60%' category (31 Dec 2025, sustainability report) was not read. FENC's own holders "
                           "not checked"),
         gov_dropped=['Chunghwa Post Co., Ltd. 2.37% of FET (state-owned post office; top-ten list 15 Jul 2025, FET AR 2025; board seat not '
                      'checked)',
                      'Labor Pension Fund (New Scheme) 1.56% of FET (top-ten list 15 Jul 2025, FET AR 2025; board seat not checked)'],
         core=V('Ericsson', ERI_FET_2021,
                "Ericsson (2 Mar 2021): FET selected Ericsson 'for 5G Standalone (SA) and Non-standalone (NSA) dual-mode 5G Core and Voice "
                "over LTE (VoLTE) services' (WebFetch extraction); Ericsson (3 Jul 2020): Ericsson 'has been the sole provider of FET's "
                "Evolved Packet Core (EPC) network', software-upgraded to a 5G EPC for the NSA launch"),
         first_contract=V('2020-03-13', ERI_FET_2020,
                          "Ericsson (13 Mar 2020): FET selects Ericsson for 5G, 5G RAN across low, mid and high bands (WebFetch extraction). "
                          "The 28 Jun 2016 FET-Ericsson 5G MoU is an MoU, not a supply contract (cached answer, not read)"),
         vendor_operates=ND_OPERATES),
    dict(region='Asia-Pacific', country='Taiwan', operator_name='Taiwan Mobile',
         name_note='Taiwan Mobile Co., Ltd. (absorbed Taiwan Star Telecom in Dec 2023)',
         **own_network(),
         parent_group=('independent', 'No controlling holder: largest Taiwan Fixed Network 11.03% (15 Jul 2026, Taiwan Mobile investor page); '
                                      'no telecom group above'),
         share=V(31.55, NCC, "Taiwan Mobile 893.5 / 2,831.9 (10,000-line units). " + NCC_TABLE + ". Includes the former Taiwan Star after the Dec 2023 merger", 2025),
         share_source='regulator',
         subs=V(8935000, NCC, 'NCC Table 2 mobile subscriptions, 893.5 萬戶 (rounded to 10,000; excludes IoT numbers)', '2025-Q4'),
         launch=V(2020, TWM_LAUNCH,
                  "Taiwan Mobile press release: 'Taiwan Mobile Officially Launches 5G Services at Midnight on July 1'; 'held an official "
                  "press launch for its 5G services today (June 30th)' (verified). " + NCC_NOTE4),
         ran5=[R('Nokia', 'all', NOK_TWM,
                 "Nokia (29 Jun 2020): 'selected by Taiwan Mobile (TWM) as the sole supplier of its 5G network in a three-year framework "
                 "deal worth approximately 400 million euros... includes 5G RAN, 5G Core and 5G IMS' (verified). Nokia's later (2022, "
                 "2024, 2026) expansion releases were not read")],
         ran4=[R('Nokia', 'not_disclosed', NOK_TWM,
                 "Nokia (29 Jun 2020): 'We have enjoyed a long-standing partnership with Taiwan Mobile, supporting them in the delivery "
                 "of 2G, 3G, 4G networks' (verified); no share wording")],
         gov=[], gov_note=("Taiwan Mobile investor page (shares at 15 Jul 2026): 'No government agency individually owns more than 5% of "
                           "the total shares and voting rights'; 'Government agencies' as a category (7 holders) hold 6.60% (245,679,045 "
                           "shares), not itemised; top holders Taiwan Fixed Network 11.03%, Ming Dong 4.96%, Taiwan Cellular 4.44% (100% "
                           "owned by Taiwan Mobile), Fubon Life 4.05% (verified)"),
         gov_dropped=[],
         core=V('Nokia', NOK_TWM,
                "Nokia (29 Jun 2020): initial phase 'includes 5G RAN, 5G Core and 5G IMS' (NSA first); Nokia (22 Oct 2021): 'deployed its "
                "5G standalone core network for Taiwan Mobile Co.', incl. voice core, cloud packet core, subscriber data management, "
                "signaling, network exposure, policy controller (verified)"),
         first_contract=V('2020-06-29', NOK_TWM,
                          "Nokia (29 Jun 2020): exclusive three-year 5G framework deal, worth about 400 million euros (verified)"),
         vendor_operates=ND_OPERATES),
    dict(region='Asia-Pacific', country='Taiwan', operator_name='Taiwan Star',
         name_note='Taiwan Star Telecom Co., Ltd. (TST); merged into Taiwan Mobile in Dec 2023, no longer a separate operator',
         sample_status_note='merged into Taiwan Mobile, Dec 2023',
         **own_network('census row: own_network; merged into Taiwan Mobile Dec 2023'),
         parent_group=('independent', 'Merged into Taiwan Mobile in Dec 2023 (NCC), which has no controlling holder; no telecom group above'),
         share=ND('merged into Taiwan Mobile in Dec 2023 (' + NCC_MERGER + '); no regulator share for Taiwan Star found: the NCC reports read '
                  'in the cached answers list only the three largest operators, and the ncc.gov.tw 2023 statistics PDF refused our fetch'),
         launch=V(2020, RCR_TST,
                  "RCR (6 Aug 2020): 'Taiwan Star launched its commercial 5G services in the country, Taiwanese press reported' (verified); "
                  "Nokia (19 Jul 2021): 'TST launched 5G services last summer utilizing the 40 MHz of bandwidth in the 3.5GHz band' "
                  "(verified). Exact day not stated by a source read. " + NCC_NOTE4),
         ran5=[R('Nokia', 'all', NOK_TST,
                 "Nokia (18 May 2020): 'Nokia supply TST with its end-to-end AirScale Radio Access network portfolio helping the operator "
                 "to launch 5G non-standalone (NSA) networks... Nokia is the only supplier in this deal'; initial rollout across 126 "
                 "districts (verified)")],
         ran4=[R('Nokia', 'not_disclosed', NOK_TST,
                 "Nokia (18 May 2020): 'Nokia previously installed TST's LTE network, which will now be migrated to 5G' (verified); Nokia "
                 "(5 Jul 2019, 'Nokia sole supplier chosen to make TST network 5G-ready'): sole supplier for the LTE expansion only. No "
                 "whole-network share")],
         gov=[], gov_note=("No Taiwan Star register read; the company was dissolved in the Dec 2023 merger. Taiwan Mobile's own disclosure "
                           "(15 Jul 2026) shows no government agency above 5%; the cached answer's 2023 Taiwan Mobile figures (government "
                           "agencies 7.99%, Labor Pension Fund 2.10%, 8 Jul 2023) concern the survivor and were not read"),
         gov_dropped=[],
         core=ND("Nokia's May 2020 deal names Subscriber Data Management, NetAct and Smart Plan Suite for a non-standalone network (which "
                 "uses the existing EPC); no 5G core or EPC vendor is named in any source read"),
         first_contract=V('2020-05-18', NOK_TST,
                          "Nokia (18 May 2020): 'Nokia today announced details of a new 5G deal with Taiwan Star Telecom (TST)' (verified). "
                          "Nokia's 5 Jul 2019 LTE 5G-ready deal is not a 5G supply contract"),
         vendor_operates=ND("Nokia Global Services 'will execute rollouts, network design and optimization along with technical software "
                            "and hardware support' (18 May 2020): a rollout/support service, not operation of the network")),
]
