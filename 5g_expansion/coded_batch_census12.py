"""Researcher coding of second-half census batch census12 (South Korea: LG U+, KT, SK Telecom; Philippines: Globe; Guam N. Mariana
Islands: GTA; 5 operators), coded in-session on 2026-12-09 from the cached Stage 3 searches (cen|share, cen|ran, cen|core, cen|gov keys in
data/5g_expansion_searches.jsonl) under Prof. Shen's schema (schema.py) and the Stage 3 brief (stage3_coding_brief.md). Values come only
from the cited page, read at coding time; anything a page didn't state is not_disclosed. The per-fact log is
5g_expansion/verify_2026-12-09_census12.csv (copies of the fetched pages, PDFs, the MSIT workbooks and the NPS holdings files, with
extracted text, in data/5g_direct/census12/). Not cited at all: Wikipedia, LinkedIn, Scribd, eSIM/travel sites, PowerTec, mvno-index,
empor.top, factrail, stoqterminal, worldtopindex, marketscreener, Simply Wall St, investing.com, heyholder, bongstocks.

Batch notes:
- Korean shares are computed within one regulator table (allowed by the brief): MSIT, 'Wired and wireless telecommunications service
  subscription status and wireless data traffic statistics (end of Sep 2026)', published 25 Nov 2026, sheet 'wireless', table 1-1-1
  'handset lines by use and operator', customer-use lines (고객용) at end Sep 2026: SKT 21,916,302, KT 13,204,058, LGU+ 11,048,165,
  MVNO 10,532,932, subtotal 56,701,457 (the four rows sum exactly to the subtotal). Shares: SKT 38.65%, KT 23.29%, LG U+ 19.48%, MVNOs
  18.58%. Customer-use handset lines exclude tablets/wearables (가입자 기반 단말장치), IoT (사물지능통신) and the 'other lines'
  (internal lines and inbound roaming, reclassified since Jan 2024). Each MNO's share is its own subscribers only, with MVNOs reported
  separately (precedent: Japan, census02, MIC shares with MVNOs 18.6% as their own row). On all handset lines incl. 'other' (total
  57,722,437) the shares are SKT 39.08%, KT 23.18%, LG U+ 19.48%. The count is in subs for Prof. Shen to check.
- Korean launch years are 2019 (3 Apr 2019, smartphone 5G). MSIT's own 5G+ strategy says '5G mobile network services based on mobile
  routers (dongles) were launched (Dec. 1, 2018) initially for corporate customers (B2B)' but dates commercialization to 3 Apr 2019
  ('5G commercialization was achieved for the first time in the world on April 3rd 2019'). The census row (Wikipedia list) gives
  Dec 2018. Whether a B2B router service counts is the same open question as Vodacom Lesotho 2018 (census07); flagged.
- National Pension Service (Korea) is a government-linked pension fund under Prof. Shen's rule, pension_rule = both, from its founding
  law (National Pension Act, KLRI English translation incl. amendments to Act No. 20447, 20 Sep 2024): Art. 24 'The National Pension
  Service ... shall be established to effectively provide services commissioned by the Minister of Health and Welfare'; Art. 6 'Korean
  citizens residing in the Republic of Korea over the age of 18 and below the age of 60 shall be eligible' (general public, as Jordan's
  SSC); Art. 30(2) 'The chief executive officer shall be appointed and dismissed by the President upon the recommendation of the
  Minister of Health and Welfare; the standing directors, directors (excluding the ex officio director) and auditor shall be appointed
  and dismissed by the Minister of Health and Welfare' (board appointed by government, as Qatar's GRSIA). Not in schema.PENSION_FUNDS:
  the coordinator may add it. NPS holds >5% of each Korean operator and of both listed parents (SK Inc., LG Corp.): one row per link,
  never summed. Parent stakes come from NPS's own large-holdings reports (국민연금공단_대량보유주식 보고내역, quarterly files on
  data.go.kr; the latest report per company is used: LG Corp. 6.29% on 2026-05-08, LG Uplus 7.38% on 2025-09-10, SK Inc. 7.45% on
  2023-03-13, the last SK Inc. report in the 16 quarterly files from Jul 2022 to Jun 2026). KT and SK Telecom direct stakes come from
  their 2025 Form 20-F (31 Dec 2025), which is newer than NPS's last reports for them (KT 7.51% on 2024-03-20; SKT 8.71% on 2024-12-19).
- Globe: Temasek -> Singtel -> Singapore Telecom International (STI, 'a wholly-owned subsidiary of Singtel', Globe 17-A 2025) -> Globe.
  Temasek 50.55% of Singtel, same figure, date and source as batch 1 (Letter to Shareholders 2026). STI holds 46.64% of Globe's common
  shares (43.36% registered + 4,732,823 shares through PCD Nominee) but 22.24% of total outstanding shares incl. voting preferred
  (20.68% + 1.56%, 31 Dec 2025); Asiacom Philippines (100% of the voting preferred, 52.32% of the total; an Ayala-Singtel vehicle whose
  split is not stated in the 17-A) is not traced. Globe's 17-A: 'None of these companies exercise control over Globe Telecom'.
  Social Security System accounts are below 1% (gov_dropped).
- Globe launch 2019: 17-A 2025 'commercial launch of 5G technology for Fixed Wireless Access in selected towns in June 20, 2019 and 5G
  enhanced Mobile Broadband in February 6, 2020' (fixed wireless counts: precedent e&, batch 1 / census01).
- Globe RAN: the 17-A names Huawei and Nokia Shanghai Bell (coded Nokia) as 'suppliers of mobile equipment' without a generation;
  Philstar (24 Sep 2020): '80 percent of its equipment is from Huawei and the remainder are "non-Huawei," such as Ericsson and Nokia'
  (whole-network, no generation -> 4G only per the brief; Huawei 'most'). The same article states Globe 'has begun to replace its
  Huawei-supplied equipment' -> one switch, element and generation not stated, completion not confirmed.
- GTA (TeleGuam Holdings LLC): no state holder. Stonepeak's closing release (3 Jan 2024): 'Huntsman Family Investments and its affiliates
  ("HFI") will continue to be the majority owner of GTA'; GTA calls itself 'a U.S.-owned, locally managed company'. The Government of
  Guam owned GTA until its 2004 privatisation (cached answer; not read, not relevant now). The cached core answer's Ericsson notice
  (bsp.guam.gov) concerns IT&E's 5G project, not GTA (per the cached RAN answer; not read). No RAN, core or share source for GTA.
- Multi-vendor cores: SK Telecom (Samsung core for the NSA launch, Ericsson Cloud Packet Core in the commercial 5G core from Nov 2019)
  and LG U+ (Ericsson 'preferred 5G core network vendor'; Samsung 'provided 5G core solutions to the three carriers') each have two
  named core vendors; one is coded (the operator-specific statement for the launch core) and the other is in the note. Flagged.
- New publisher domains registered below; Globe's 17-A and public ownership report are company filings on the PSE EDGE host.
"""
from schema import G, ND, R, S, V, register

RETROFIT_AT = '2026-12-11'   # 2026-12-11 govC: SKT NPS 8.70% (6-K Sep 2026), SK Inc. NPS 7.75% (press Feb 2026), operators' own launch releases; earlier: Prof. Shen's answers of 2026-12-09
CODED_AT = '2026-12-09'

GLOBE_17A = 'https://edge.pse.com.ph/downloadFile.do?file_id=1898749'
GLOBE_POR = 'https://edge.pse.com.ph/downloadHtml.do?file_id=1790746'

register(
    domains={
        'government': ['msit.go.kr', 'elaw.klri.re.kr', 'data.go.kr'],
        'company': ['sec.gov', 'samsung.com', 'lgcorp.com', 'gta.net', 'stonepeak.com', 'singteldigital.com', 'nokia.com',
                    'ericsson.com', 'prnewswire.com', 'sktelecom.com', 'lguplus.com', 'kt.com'],
        'news': ['rcrwireless.com', 'businesskorea.co.kr', 'philstar.com', 'ekn.kr'],
    },
    overrides={
        # Globe Telecom's SEC Form 17-A (FY2025) and its PSE public ownership report, served from the Philippine Stock Exchange's EDGE host
        GLOBE_17A: 'company',
        GLOBE_POR: 'company',
    },
)

# ------------------------------------------------------------------ South Korea (shared)
MSIT_SEP26 = 'https://www.msit.go.kr/bbs/view.do?sCode=user&mId=99&mPid=74&bbsSeqNo=79&nttSeqNo=3173727'
MSIT_TABLE = ("MSIT, 'Wired and wireless telecommunications service subscription status and wireless data traffic statistics (end of Sep "
              "2026)' (published 25 Nov 2026; attached workbook, sheet 무선통신서비스, table 1-1-1 가, handset lines by use and operator), "
              "customer-use handset lines (고객용) at end Sep 2026: SKT 21,916,302, KT 13,204,058, LGU+ 11,048,165, MVNO 10,532,932, "
              "subtotal 56,701,457 (verified; the four rows sum to the subtotal). Excludes tablets/wearables, IoT and 'other lines' "
              "(internal lines, inbound roaming). MVNOs are reported separately (precedent Japan, census02). On all handset lines incl. "
              "'other' (57,722,437): SKT 39.08%, KT 23.18%, LG U+ 19.48%")
MSIT_5GPLUS = 'https://msit.go.kr/ssm/file/fileDown.do?atchFileNo=30009&fileOrd=1'
KR_LAUNCH_NOTE = ("MSIT, 5G+ Strategy (PDF p.14-15): 'Smart phone-based 5G was commercialized for the first time in the world (Apr. 3, 2019)'; "
                  "'5G commercialization was achieved for the first time in the world on April 3rd 2019' (verified). The same page: '5G "
                  "mobile network services based on mobile routers (dongles) were launched (Dec. 1, 2018) initially for corporate customers "
                  "(B2B)'. The census row gives Dec 2018. Launch rule (Prof. Shen, 2026-12-09): business customers count, so the launch is "
                  "the B2B router service of 1 Dec 2018 (coded 2019, the smartphone date, until 2026-12-09)")
NPA = 'https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=68719'
NPS_RULE_NOTE = ("Pension rule 'both' (founding law, National Pension Act, KLRI English translation): Art. 24 establishes the Service; "
                 "Art. 6 covers 'Korean citizens residing in the Republic of Korea over the age of 18 and below the age of 60' (law_coverage, "
                 "general public, as Jordan's SSC); Art. 30(2) the CEO is 'appointed and dismissed by the President upon the recommendation of "
                 "the Minister of Health and Welfare' and the directors and auditor by the Minister (gov_appoints_board, as Qatar's GRSIA). "
                 "Not yet in schema.PENSION_FUNDS")
NPS_FILES = 'https://www.data.go.kr/data/15106890/fileData.do'
NPS_FILES_NOTE = ("NPS's own large-holdings reports, 국민연금공단_대량보유주식 보고내역 (quarterly files on data.go.kr, issuer, report base date, "
                  "stake %)")
NPS = 'National Pension Service (NPS)'
KR_ND_VENDOR_OPS = ND('no managed-services operation of the network by an equipment vendor found')
# SK Telecom
SKT_20F = 'https://www.sec.gov/Archives/edgar/data/1015650/000119312526188763/d78252d20f.htm'
SAMSUNG_SKT = 'https://news.samsung.com/us/samsung-5g-nr-solution-sk-telecom/'
RCR_SKT = 'https://www.rcrwireless.com/20180914/5g/korea-sk-telecom-selects-potential-vendors-5g-networks'
BK_2018 = 'https://www.businesskorea.co.kr/news/articleView.html?idxno=26433'
ERIC_SKT_CORE = 'https://www.ericsson.com/en/press-releases/2019/11/ericssons-cloud-packet-core-to-strengthen-sk-telecoms-5g-network'
SKT_6K = 'https://www.sec.gov/Archives/edgar/data/1015650/000119312526493787/d173242d6k.htm'
SKT_PR_5G = 'https://www.sktelecom.com/en/press/press_detail.do?idx=1366&currentPage=1'
SKTINC_NPS_PRESS = 'https://www.ekn.kr/web/view.php?key=20260227022312094'
KT_IR2019 = 'https://corp.kt.com/archive/ipgrpt/attach/now/IR2019_KOR.pdf'
LGU_PR_5G = 'https://news.lguplus.com/8908'
# KT
KT_20F = 'https://www.sec.gov/Archives/edgar/data/892450/000162828026028096/kt-20251231.htm'
ERIC_KT = 'https://www.ericsson.com/en/press-releases/2019/3/ericsson-wins-5g-commercial-deal-with-kt'
SAMSUNG_KT_2019 = 'https://news.samsung.com/global/kt-and-samsung-achieve-1gbps-speed-over-the-air-on-the-5g-commercial-network-in-seoul'
SAMSUNG_KT_SA = 'https://news.samsung.com/us/samsung-kt-launch-first-commercial-5g-standalone-network-in-korea/'
# LG U+
LGCORP_FS25 = 'https://lgcorp.com/ir/dataroom/report/annual/files/64521'
ERIC_LGU = 'https://www.ericsson.com/en/press-releases/2019/10/koreas-lg-u-selects-ericsson-as-a-5g-ran-and-5g-core-vendor'
RCR_SAMSUNG_53K = 'https://www.rcrwireless.com/20190410/5g/samsung-electronics-supplies-53000-5g-base-stations-korean-carriers'
RCR_LGU_NOKIA = 'https://www.rcrwireless.com/20210419/business/lg-uplus-selects-nokia-provide-indoor-5g-small-cells-solutions'
RCR_LGU_2018 = 'https://www.rcrwireless.com/20180629/5g/south-korea-lg-uplus-likely-buy-huawei-equipment-5g-network-tag23'
# ------------------------------------------------------------------ Philippines (Globe)
SINGTEL_LETTER = 'https://cdn1.singteldigital.com/content/dam/singtel/investorRelations/annualReports/2026/Letter-to-Shareholders.pdf'
TEMASEK_TYPE_NOTE = ('holder_type is a researcher classification; the state link comes from data/state_holders.csv '
                     '(wholly owned by the Minister for Finance)')
NOKIA_GLOBE = 'https://www.nokia.com/newsroom/nokia-selected-by-globe-telecom-to-rollout-5g-in-the-philippines-in-three-year-deal/'
PHILSTAR_GLOBE = 'https://www.philstar.com/headlines/2020/09/24/2044697/globe-moving-away-huawei'
PRN_GLOBE_2018 = 'https://www.prnewswire.com/news-releases/globe-telecom-brings-5g-technology-to-the-philippines-300661639.html'
# ------------------------------------------------------------------ Guam (GTA)
GTA_5G = 'https://news.gta.net/220366-gta-launches-5g-on-guam-s-best-mobile-service/'
STONEPEAK_GTA = 'https://stonepeak.com/?p=4460'


def nps(pct, pct_of, basis, as_of, url, note, chain='', parent_pct=None):
    return G('South Korea', NPS, 'pension_fund', pct, pct_of, basis, as_of, url, note + '. ' + NPS_RULE_NOTE, link_url=NPA,
             pension_rule='both', chain=chain, parent_pct=parent_pct)


OPERATORS = [
    # ------------------------------------------------------------------ South Korea
    dict(region='Asia-Pacific', country='South Korea', operator_name='LG U+', name_note='LG Uplus Corp. (LG Corp. 38.62%)',
         share=V(19.48, MSIT_SEP26, "LGU+ 11,048,165 / 56,701,457 customer-use handset lines. " + MSIT_TABLE, 2026),
         subs=V(11048165, MSIT_SEP26, 'MSIT customer-use handset lines (고객용), excl. tablets/wearables, IoT and other lines', '2026-09'),
         launch=V(2018, LGU_PR_5G, "LG U+ own press release (news.lguplus.com, 3 Dec 2018): 'LG유플러스(부회장 하현회/www.uplus.co.kr)는 1일(토) 세계 최초 5G 상용화 서비스를 개시했다고 밝혔습니다' "
                  "(launched the world's first commercial 5G service on Saturday 1 Dec 2018); '5G 상용 서비스는 제조업 분야의 기업 고객에게 먼저 제공됩니다. ... 국내 1호 고객은 ... LS엠트론' "
                  "(business customers first; first customer LS Mtron) (verified). Operator's own release replaces MSIT as the source (Shen rule, 2026-12-11); " + KR_LAUNCH_NOTE),
         ran5=[R('Huawei', 'not_disclosed', BK_2018,
                 "BusinessKorea (9 Nov 2018): 'LG U+ included Huawei among its equipment vendors to ensure compatibility between its 5G "
                 "network and 4G LTE network' (verified); RCR (19 Apr 2021): 'LG Uplus also uses 5G equipment from Huawei, Samsung and "
                 "Ericsson'. A 'primary RAN vendor in the capital region' claim appears only on an aggregator (not cited)"),
               R('Samsung', 'not_disclosed', RCR_SAMSUNG_53K,
                 "RCR (10 Apr 2019): Samsung 'has already provided a total of 53,000 5G radio base stations to Korea's three mobile "
                 "operators', named as SK Telecom, KT Corp. and LG Uplus; no per-operator split (verified)"),
               R('Ericsson', 'not_disclosed', ERIC_LGU,
                 "Ericsson (18 Oct 2019): 'selected by Korean communication service provider LG U+ as a 5G radio access network (RAN) "
                 "vendor' for its 3.5 GHz NSA network; 'a' vendor, no share (verified)"),
               R('Nokia', 'not_disclosed', RCR_LGU_NOKIA,
                 "RCR (19 Apr 2021): LG Uplus 'installing small cell solutions from Nokia's AirScale portfolio' 'across the country' in "
                 "'indoor locations, including shopping malls and office buildings' (verified; indoor small cells, no share wording)")],
         ran4=[R('Huawei', 'not_disclosed', RCR_LGU_2018,
                 "RCR (29 Jun 2018): LG U+ picked Huawei for its LTE infrastructure in 2013 (verified); BusinessKorea (9 Nov 2018): 'LG U+ "
                 "used equipment from the Chinese vendor for its LTE services'"),
               R('Samsung', 'not_disclosed', RCR_LGU_2018,
                 "RCR (29 Jun 2018): 'The Korean telco also used equipment from Samsung Electronics, Nokia and Ericsson for LTE "
                 "deployments' (verified)"),
               R('Nokia', 'not_disclosed', RCR_LGU_2018, 'same sentence (verified)'),
               R('Ericsson', 'not_disclosed', RCR_LGU_2018, 'same sentence (verified)')],
         gov=[nps(7.38, 'LG Uplus Corp.', 'direct', '2025-09-10', NPS_FILES,
                  NPS_FILES_NOTE + ": file 20250930, '(주)LG유플러스, 2025-09-10, 7.38' (verified; NPS's latest report for LG Uplus in the "
                  "files to Jun 2026; earlier 8.42% on 2025-05-12). LG Uplus's own shareholder page refused our fetch (403); the cached "
                  "answer's 7.02% at 31 Dec 2024 is older"),
              nps(6.29, 'LG Corp.', 'via_parent', '2026-05-08', NPS_FILES,
                  NPS_FILES_NOTE + ": file 20260630, '(주)LG, 2026-05-08, 6.29' (verified)",
                  chain=("LG Corp. 38.62% of LG Uplus Corp. (LG Corp. consolidated FS 2025, note on associates: 'LG Uplus Corp. 8,866,858 "
                         "38.62%', ownership rate reflecting treasury shares; verified)"), parent_pct=38.62)],
         gov_note=("LG Corp.'s related parties and major shareholders at 31 Dec 2025 are the Koo family (Koo Kwang Mo 15.96%) and LG "
                   "foundations (LG Corp. FS 2025, note 1; verified); NPS is not listed there and its 6.29% comes from NPS's own report. "
                   "NPS board seats not checked"),
         gov_dropped=[],
         core=V('Ericsson', ERIC_LGU,
                "Ericsson (18 Oct 2019): 'Ericsson has already been selected by LG U+ as a preferred 5G core network vendor' (verified; "
                "5GC vs NSA EPC not stated). ALSO: RCR (10 Apr 2019) says Samsung 'had provided 5G core solutions to the three carriers' "
                "(SKT, KT, LG Uplus; verified). Multi-vendor core (rule 2026-12-09): one vendor in the field, the others here; Ericsson's own release (company) outranks RCR (news); no source says one replaced the other, so no switch"),
         first_contract=ND("no dated 5G contract or selection found: LG U+ said in Jun 2018 it would name its 5G contractors 'by the third "
                           "quarter of 2018' (RCR, 29 Jun 2018); Ericsson's 'already selected' core role is undated"),
         vendor_operates=KR_ND_VENDOR_OPS),
    dict(region='Asia-Pacific', country='South Korea', operator_name='KT', name_note='KT Corporation (no controlling shareholder)',
         share=V(23.29, MSIT_SEP26, "KT 13,204,058 / 56,701,457 customer-use handset lines. " + MSIT_TABLE, 2026),
         subs=V(13204058, MSIT_SEP26, 'MSIT customer-use handset lines (고객용), excl. tablets/wearables, IoT and other lines', '2026-09'),
         launch=V(2018, KT_IR2019,
                  "KT Integrated Report 2019 (KT's own, p.8): '2018년 12월 1일 5G 주파수 송출, 세계 최초 5G B2B 상용화, 2019년 4월 5G 스마트폰 상용화에 성공하였습니다' "
                  "(5G frequency broadcast on 1 Dec 2018, world's first 5G B2B commercialisation, April 2019 smartphone) (verified). No KT newsroom release of "
                  "1 Dec 2018 was found (press: KT made no formal announcement that day), so the operator's own report is the source; "
                  "Samsung (26 Mar 2019) says KT's network 'has been providing 5G mobility commercial service from December 1, 2018'. " + KR_LAUNCH_NOTE),
         ran5=[R('Samsung', 'not_disclosed', SAMSUNG_KT_2019,
                 "Samsung (26 Mar 2019): 'After KT selected Samsung as the key 5G network solution provider in November 2018, the companies "
                 "have jointly built the 5G commercial network'; Gwanghwamun network 'comprised of Samsung's 5G NR end-to-end network "
                 "solutions including 5G radio and virtual core' (verified). 'key' is not a share category"),
               R('Ericsson', 'not_disclosed', ERIC_KT,
                 "Ericsson (21 Mar 2019): 5G NR hardware and software for 'KT's 3.5 GHz Non-Standalone (NSA) network', 'the first since "
                 "Ericsson was selected as a 5G supplier to KT in November 2018' (verified)"),
               R('Nokia', 'not_disclosed', BK_2018,
                 "BusinessKorea (9 Nov 2018): KT 'has selected Samsung Electronics, Ericsson, and Nokia as the equipment suppliers for its "
                 "5G mobile telecommunication network' (verified); no Nokia deployment statement found")],
         ran4=[R('Samsung', 'not_disclosed', BK_2018,
                 "BusinessKorea (9 Nov 2018), on KT: 'It used equipment from Samsung Electronics, Ericsson, and Nokia for its LTE services' "
                 "(verified). KT's 2019 20-F lists 'Samsung Electronics, Ericsson, Nokia, Juniper and Cisco Systems' among fixed-line and "
                 "mobile equipment suppliers"),
               R('Ericsson', 'not_disclosed', BK_2018, 'same sentence (verified)'),
               R('Nokia', 'not_disclosed', BK_2018, 'same sentence (verified)')],
         gov=[nps(7.09, 'KT Corporation', 'direct', '2025-12-31', KT_20F,
                  "KT 2025 Form 20-F, Item 7.A (as of 31 Dec 2025): 'National Pension Service 17,868,096 7.09 %' of 252,021,685 issued "
                  "shares (verified). NPS's own last report: 7.51% on 2024-03-20 (data.go.kr file 20240331)")],
         gov_note=("KT has no parent; the other 5%+ holders are Wellington Management 6.53% and Shinhan Financial Group 5.75% (not state); "
                   "Hyundai Motor 4.86% (20-F 2025, verified). NPS board seat not checked"),
         gov_dropped=[],
         core=V('Samsung', SAMSUNG_KT_SA,
                "Samsung (15 Jul 2021): 'Samsung provided KT its end-to-end 5G network solutions from Radio Access Network (RAN) to Core'; "
                "'KT ... using Samsung's 5G RAN and Core, which can support 5G SA and NSA simultaneously', following 'Korea's first 5G SA "
                "and Non-Standalone (NSA) common core' (verified). Samsung (26 Mar 2019): the 2019 commercial network included Samsung's "
                "'5G radio and virtual core (vCore) supporting both 4G LTE and 5G'"),
         first_contract=V('2018-11', ERIC_KT,
                          "Ericsson: 'selected as a 5G supplier to KT in November 2018' (verified); Samsung (26 Mar 2019): 'KT selected "
                          "Samsung as the key 5G network solution provider in November 2018'. Day not stated; selection date (precedent: "
                          "A1 Serbia/Slovenia, census04). First commercial contract announced 21 Mar 2019 (Ericsson)"),
         vendor_operates=KR_ND_VENDOR_OPS),
    dict(region='Asia-Pacific', country='South Korea', operator_name='SK Telecom', name_note='SK Telecom Co., Ltd. (SK Inc. 30.57%)',
         share=V(38.65, MSIT_SEP26, "SKT 21,916,302 / 56,701,457 customer-use handset lines. " + MSIT_TABLE, 2026),
         subs=V(21916302, MSIT_SEP26, 'MSIT customer-use handset lines (고객용), excl. tablets/wearables, IoT and other lines', '2026-09'),
         launch=V(2018, SKT_PR_5G, "SK Telecom own press release (29 Nov 2018): 'SK Telecom will launch 5G service at midnight, December 1, 2018 in central areas of Seoul, "
                  "Seoul Metropolitan Area and six metropolitan cities'; 'The commercial 5G service will first be provided to an enterprise customer in the manufacturing "
                  "sector. Its first customer will be Myunghwa Industry' (verified; the release headline misprints 'December 1, 2019'). The 1 Dec 2018 start is "
                  "confirmed by MSIT. Operator's own release replaces MSIT as the source (Shen rule, 2026-12-11); " + KR_LAUNCH_NOTE),
         ran5=[R('Samsung', 'not_disclosed', SAMSUNG_SKT,
                 "Samsung (17 Sep 2018): 'selected by SK Telecom to supply the company with 5G solutions, including core and RAN'; "
                 "commercial deployments from Oct 2018 using NSA (verified)"),
               R('Ericsson', 'not_disclosed', BK_2018,
                 "BusinessKorea (9 Nov 2018): 'SK Telecom announced in September it has selected Samsung Electronics, Ericsson, and Nokia "
                 "as its equipment vendors' (verified); RCR (14 Sep 2018): 'preferred bidders for its 5G network equipment'"),
               R('Nokia', 'not_disclosed', BK_2018, 'same sentence (verified)')],
         ran4=[R('Samsung', 'not_disclosed', SKT_20F,
                 "SKT 2025 Form 20-F: 'As of December 31, 2025, our 5G, LTE and WCDMA networks had an aggregate of 58,567 base stations. "
                 "To date, we have purchased substantially all of the equipment for our networks from Samsung Electronics, Ericsson-LG and "
                 "Nokia' (verified). 'substantially all' is joint, not per vendor; whole network with no generation -> 4G only (brief)"),
               R('Ericsson', 'not_disclosed', SKT_20F, "same sentence; named 'Ericsson-LG' (verified)"),
               R('Nokia', 'not_disclosed', SKT_20F, 'same sentence (verified)')],
         gov=[nps(8.70, 'SK Telecom Co., Ltd.', 'direct', '2026-09-30', SKT_6K,
                  "SKT Form 6-K (interim financial statements, 30 Sep 2026), note 1: 'National Pension Service 18,694,188 8.70' % of total shares issued "
                  "(214,790,053); 'SK Inc. 65,668,397 30.57' (verified). Newer than the 2025 20-F, whose note 1 table has two columns: 31 Dec 2025 6.67% (14,332,207 shares) and 31 Dec 2024 8.79% (18,878,265); Item 7.A gives 6.7 / 8.8 / 7.5 for 2025 / 2024 / 2023. All on the same 214,790,053 issued shares, so 8.70% at 30 Sep 2026 is NPS's latest official figure (fu2 2026-12-11 check)"),
              nps(7.75, 'SK Inc.', 'via_parent', '2026-02-27', SKTINC_NPS_PRESS,
                  "Energy Economics (ekn.kr, Korean trade press, 27 Feb 2026): '국민연금공단이 SK㈜ 주식 7.75%를 들고 있다' (NPS holds 7.75% of SK Inc.) "
                  "(verified; the article gives no filing date, so as_of is the publication date; a press figure, newer than NPS's own last report in the "
                  "data.go.kr files, 7.45% on 2023-03-13, which lists only changes of 1% or more). SK Inc.'s own 2025 business report on DART was unreachable",
                  chain="SK Inc. 30.57% of SK Telecom (6-K 30 Sep 2026: 'SK Inc. 65,668,397 30.57'; verified)", parent_pct=30.57)],
         gov_note=("20-F: 'other than companies in the SK Group, no other persons or entities ... own in excess of 5.0%' besides NPS. SK Inc.'s "
                   "other holders were not checked (family holdings; no state holder named in a source read). NPS board seats not checked"),
         gov_dropped=[],
         core=V('Samsung', SAMSUNG_SKT,
                "Samsung (17 Sep 2018): 5G solutions 'including core and RAN' for SKT's NSA deployment from Oct 2018 (verified). ALSO: "
                "Ericsson (28 Nov 2019): 'turning on a Cloud Packet Core in the operator's commercial 5G core network' (verified). "
                "Multi-vendor core (rule 2026-12-09): one vendor in the field, the others here; no source says one replaced the other, so no switch"),
         first_contract=V('2018-09-14', RCR_SKT,
                          "RCR (14 Sep 2018): 'SK Telecom has selected Samsung Electronics, Nokia and Ericsson as preferred bidders for its "
                          "5G network equipment' (verified); Samsung (17 Sep 2018) confirms it 'has been selected by SK Telecom'. Selection "
                          "date (precedent: A1, census04)"),
         vendor_operates=ND("Ericsson's Cloud Packet Core 'will positively impact SK Telecom's network operations' (a product claim, not "
                            "managed services)")),
    # ------------------------------------------------------------------ Philippines
    dict(region='Asia-Pacific', country='Philippines', operator_name='Globe', name_note='Globe Telecom, Inc.',
         share=ND("no NTC publication of mobile subscriptions by operator found; Globe's own count in subs"),
         subs=V(65800000, GLOBE_17A,
                "Globe SEC Form 17-A FY2025: 'ending 2025 with 65.8 million mobile subscribers, broken down into 2.4 million postpaid and "
                "63.3 million prepaid subscribers' (verified; rounded)", '2025-12-31'),
         launch=V(2019, GLOBE_17A,
                  "17-A FY2025: 'Globe's successful commercial launch of 5G technology for Fixed Wireless Access in selected towns in June 20, "
                  "2019 and 5G enhanced Mobile Broadband in February 6, 2020' (verified). Fixed wireless counts (precedent: e&); mobile 2020"),
         ran5=[R('Huawei', 'not_disclosed', PHILSTAR_GLOBE,
                 "Philstar (24 Sep 2020), Globe's general counsel to the Senate: 'Globe has an agreement with Huawei for its 5G rollout' "
                 "(verified)"),
               R('Nokia', 'not_disclosed', NOKIA_GLOBE,
                 "Nokia (24 Feb 2021): 'Nokia will provide equipment and services from its comprehensive 5G AirScale portfolio to build out "
                 "the Radio Access Network (RAN)'; 'The deployment will cover the second and third largest islands of Mindanao and Visayas' "
                 "(over 1,000 sites, 3 years; verified). Regional, no share wording")],
         ran5_note="17-A FY2025 lists Huawei and Nokia Shanghai Bell as mobile-equipment suppliers without a generation (coded in ran4)",
         ran4=[R('Huawei', 'most', PHILSTAR_GLOBE,
                 "Philstar (24 Sep 2020): 'He said 80 percent of its equipment is from Huawei and the remainder are \"non-Huawei,\" such as "
                 "Ericsson and Nokia' (verified; all equipment, no generation -> 4G per the brief). 17-A FY2025: 'The Company's suppliers of "
                 "mobile equipment include Huawei International Pte. Ltd. (Singapore), Huawei Technologies Phils. Inc. and Nokia Shanghai "
                 "Bell Co., Ltd. (China)' (verified)"),
               R('Nokia', 'not_disclosed', GLOBE_17A,
                 "17-A FY2025 mobile-equipment suppliers incl. 'Nokia Shanghai Bell Co., Ltd. (China)' (coded Nokia; verified); in "
                 "Philstar's 'remainder' with Ericsson"),
               R('Ericsson', 'not_disclosed', PHILSTAR_GLOBE,
                 "Philstar (24 Sep 2020): the remaining equipment is 'non-Huawei,' such as Ericsson and Nokia' (verified; no share)")],
         switches=[S('RAN', 'not_stated', 'Huawei', 'not_disclosed', '2020-09-23', 'not_confirmed', PHILSTAR_GLOBE,
                     "Philstar (24 Sep 2020, Senate hearing 'yesterday'): 'Globe Telecom has begun to replace its Huawei-supplied equipment "
                     "to \"non-Huawei\" devices'; network element and generation not stated (verified)")],
         gov=[G('Singapore', 'Temasek Holdings', 'state_holding_company', 50.55, 'Singtel', 'via_parent', '2026-06-30', SINGTEL_LETTER,
                "same figure as coded for Singtel in batch 1: 8,304,071,181 direct shares (Letter to Shareholders 2026; direct + deemed "
                "51.99%, verified in the census10 copy). " + TEMASEK_TYPE_NOTE,
                link='reference_list',
                chain=("Singtel 100% of Singapore Telecom International Pte. Ltd. ('STI, a wholly-owned subsidiary of Singtel', Globe 17-A "
                       "FY2025); STI 46.64% of Globe's common shares (62,646,487 registered, 43.36%, + 4,732,823 via PCD Nominee; 31 Dec 2025 "
                       "and PSE public ownership report 30 Jun 2025) = 22.24% of total outstanding shares incl. voting preferred (20.68% + "
                       "1.56%); Asiacom Philippines (Ayala-Singtel; 100% of voting preferred, 52.32% of total) not traced (verified)"))],
         gov_note=("Globe 17-A FY2025: major stockholders Ayala Corporation, STI (Singtel) and Asiacom; 'None of these companies exercise "
                   "control over Globe Telecom'. PSE public ownership report (30 Jun 2025): 'E. Government' holdings 0. Singtel's own holders "
                   "below 5% are listed on batch 1's Singtel row"),
         gov_dropped=['Social Security System (Philippines) 0.66% of Globe common shares (top 20 holders, 31 Dec 2025, 17-A FY2025; board seat '
                      'not checked); SSS assigned to Employees Compensation Fund 0.10%; SSS assigned to Mandatory Provident Fund 0.02%'],
         core=ND("no source names Globe's 5G core or NSA EPC vendor; the 17-A says Globe uses 'Containerized Network Functions (CNFs) to "
                 "deliver Globe's 5G services' without a vendor"),
         first_contract=ND("Globe's 'agreement with Huawei for its 5G rollout' (Philstar 2020) is undated; the 7 Jun 2018 Globe release says "
                           "'Globe and China's Huawei are collaborating in this journey, ensuring network readiness' (no contract); Nokia's "
                           "24 Feb 2021 deal postdates the 2019 Huawei-based launch"),
         vendor_operates=ND("Nokia supplies NetAct 'for network management and seamless daily network operations' (2021 deal), a tool, not "
                            "outsourced operation; the 17-A lists Huawei among network-management/OSS providers")),
    # ------------------------------------------------------------------ Guam
    dict(region='Asia-Pacific', country='Guam N. Mariana Islands', operator_name='GTA',
         name_note='TeleGuam Holdings, LLC (GTA); majority owner Huntsman Family Investments',
         share=ND('no Guam or CNMI regulator publication of mobile subscriptions by operator, and no GTA subscriber count, found'),
         launch=V(2022, GTA_5G,
                  "GTA (17 Nov 2022): 'announced the launch of 5G on its wireless network'; 'All GTA Postpaid wireless customers get 5G access "
                  "for free with a compatible 5G smartphone' (verified)"),
         ran5=[], ran5_note=("no GTA 5G RAN vendor named in any source read; the Ericsson equipment in a Government of Guam notice concerns "
                             "IT&E's project (per the cached answer)"),
         ran4=[], ran4_note='no GTA 4G/LTE RAN vendor named',
         gov=[], gov_note=("Stonepeak (3 Jan 2024, closing of its up to $200m investment in TeleGuam Holdings): 'Huntsman Family Investments and "
                           "its affiliates (\"HFI\") will continue to be the majority owner of GTA and operate the asset' (verified); GTA: "
                           "'a U.S.-owned, locally managed company'. No state holder"),
         gov_dropped=[],
         core=ND('no source names the 5G core or NSA EPC vendor'),
         first_contract=ND('no dated 5G contract with a network vendor found'),
         vendor_operates=ND('no managed-services operation of the network by an equipment vendor found')),
]
