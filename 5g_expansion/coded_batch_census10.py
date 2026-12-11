"""Researcher coding of second-half census batch census10 (Digicel in Bermuda, Cayman Islands, Samoa and Tonga; Telstra, Optus and
Vodafone in Australia; Vodafone Fiji and Telecom Fiji; TCC Tonga; Neotel Nauru; Bluesky American Samoa; 12 operators), coded
in-session on 2026-12-09 from the cached Stage 3 searches (cen|share, cen|ran, cen|core, cen|gov keys in
data/5g_expansion_searches.jsonl) under Prof. Shen's schema (schema.py) and the Stage 3 brief (stage3_coding_brief.md). Values come
only from the cited page, read at coding time; anything a page didn't state is not_disclosed. The per-fact log is
5g_expansion/verify_2026-12-09_census10.csv (copies of the fetched pages and PDFs, with extracted text, in data/5g_direct/census10/).
Not cited at all: Wikipedia, personal LinkedIn profiles and posts, Scribd, eSIM/travel sites (roamix, siima, esimdb), PowerTec,
mvno-index, Simply Wall St, operatorwatch (blog), market-research sellers (Mordor, BuddeComm, IndexBox).

Batch notes:
- Two Digicels. Digicel Bermuda and Digicel Cayman are in the Digicel Group (Denis O'Brien / post-2023 creditor) chain: the 2024
  SEC Form T-3/A lists the Bermuda entities (Telecommunications (Bermuda & West Indies) Limited, The Bermuda Telephone Company
  Limited) and Digicel Holdings Limited 96.9% of Digicel Cayman Limited, with no state holder (as batch 7, Barbados). Digicel Samoa
  and Digicel Tonga are NOT: Telstra's 2026 financial report lists Digicel (Tonga) Limited (100%) and Digicel (Samoa) Limited (80%)
  inside Digicel Pacific, held 100% by Telstra PM Group since Jul 2022 (same finding as census02 for Digicel Fiji). The cached gov
  answers for Samoa and Tonga put them in the O'Brien chain; logged as wrong. The Australian Government's Export Finance Australia
  'equity-like securities' in Telstra PM Group are left uncoded, pending the researcher's decision already raised for Digicel Fiji.
- Digicel Samoa's other 20%: the Samoa National Provident Fund holds it 'through CSL Mobile Ltd' (Samoa Observer, 7 Apr 2026; CSL
  Mobile was owned by SNPF, Samoa Life Assurance Corporation and CSL Ltd in 2016). NOT CODED: SNPF is not in schema.PENSION_FUNDS and
  neither its site (snpf.ws, no answer) nor the National Provident Fund Act 1972 (PacLII, 403) could be read, so the pension rule
  could not be checked (as census06's Bahrain SIO). Listed in the gov_note; follow-up needed.
- ATH (Amalgamated Telecom Holdings, SPX-listed) is the shared parent of Vodafone Fiji (51%; FNPF holds the other 49% directly),
  Telecom Fiji (100%) and Bluesky American Samoa (100% via Amalgamated Bluesky Telecom Holdings LLC). ATH annual report 2026: FNPF
  72.71% and the Government of Fiji 15.25% of ATH; board 'FNPF (Strategic Investor) - 4 Directors, Government - 3 Directors'. FNPF is
  coded under the pension rule's first criterion (law_coverage): its own site says it is 'mandated by law to collect compulsory
  contributions from employees and employers towards the retirement savings of all workers in Fiji', guided by the FNPF Act 2011
  (a fund set up by law for the general workforce; precedent: Jordan's SSC, batch 2). For Vodafone Fiji FNPF has two rows: 49% held
  directly and 72.71% of ATH via_parent (never summed). FNPF is new to schema.PENSION_FUNDS (coordinator may add it).
- Australia shares: the regulators publish operator shares (ACMA trends reports and supporting papers, ACCC communications market
  report), but acma.gov.au PDFs and the ACCC report refuse our fetches, so every Australian share is not_disclosed, with the
  operator's own count in subs (Telstra 26.0m retail mobile SIOs, Jun 2026; Optus 10.722m mobile customers, Mar 2026; TPG Telecom
  5.74m mobile subscribers, Dec 2025). Optus's own report also prints a 31.1% 'mobile customer market share' (not coded; flagged).
  Fiji (TAF), Samoa, Tonga, Cayman (OfReg: handsets in operation only), Nauru and American Samoa publish no operator split.
- Vodafone Australia is the census row for TPG Telecom's mobile network (Vodafone Australia Pty Limited, 100% of TPG Telecom). Its
  government link is e& through Vodafone Group (same figure and source as the other Vodafone rows: 17.005026%, 31 Mar 2026); Vodafone
  Group holds TPG through Vodafone International Operations (10.55%) and the 50:50 VHA joint venture (26.35%; the 50:50 split is not
  stated in the TPG report read). CK Hutchison and WHSP are private.
- Optus: Temasek 50.55% of Singtel (direct shares, same figure, date and source as batch 1); Singtel Optus Pty Limited is Singtel's
  wholly-owned subsidiary (Singtel FY2026 MD&A). Only the direct Temasek row is coded here (batch 1's 1.43% deemed row is tied to
  Singtel's own board seat).
- Launch years. Digicel Samoa 2024 (8 Jul 2024, own release) although GSA's April 2026 report counts it as a 2026 launch, the same
  kind of conflict as the Al-Madar question held for Prof. Shen. Digicel Bermuda 2025 is inferred: no source gives the launch date,
  but on 29 Jul 2025 it already ran an 'island-wide 5G+ network' and 'the launch of Digicel 5G+ also came with a new suite of postpaid
  plans' (Royal Gazette); flagged. Vodafone Australia 2020 rests on its own network history ('the first Vodafone 5G sites are
  switched on'), with SMH (Dec 2019) calling them 'the first sites available for the mobile provider's customers'; flagged. Optus
  2019 (commercial launch Nov 2019, incl. 5G fixed wireless). TCC 2024. Neotel 2025 (25 Jan 2025 inauguration, a government source).
- TCC: the Government of Tonga is coded with pct not_disclosed. The TCC Act 2000 s.10 makes it 'the sole owner of all the issued
  shares' subject to investor participation (capped at 10% for the Tongan scheme) and requires it to 'retain majority ownership';
  the Minister of Finance exercises the shareholder's rights. No current percentage was found (a 2008 study gives 90%; not read).
- Neotel (Telikom Nauru Corporation): the Nauru Bulletin calls it the 'joint venture partner' of 'state-owned Cenpac Corporation',
  with no percentage; not coded, follow-up needed. Its Blue Arcus core and Nokia radios appear only in LinkedIn posts (not cited).
- Vendor switch recorded where a source states one: Vodafone Australia, Huawei to Nokia (SMH, 30 Dec 2019: 'As we implement 5G we
  will be switching Huawei products to Nokia'); completion not confirmed.
- New publisher domains registered below; ATH's and TPG's annual reports are company filings on stock-exchange hosts (URL overrides).
"""
from schema import E_AND_AR, G, ND, R, S, V, register

RETROFIT_AT = '2026-12-11'   # fuA: Vodafone AU launch evidence (Mar 2020 release); earlier: Prof. Shen's answers of 2026-12-09 (Optus share, launch notes)
CODED_AT = '2026-12-09'

ATH_AR26 = 'https://announcements.spx.com.fj/ftp/news/9102026152738ATH.PDF'
TPG_AR25 = 'https://announcements.asx.com.au/asxpdf/20260227/pdf/06wv74pm9z2zb1.pdf'

register(
    domains={
        'government': ['ra.bm', 'ofreg.ky', 'ago.gov.to', 'nauru.gov.nr'],
        'company': ['sec.gov', 'digicelpacific.com', 'digicelgroup.com', 'telstra.com.au', 'ericsson.com', 'nokia.com',
                    'prnewswire.com', 'optus.com.au', 'singteldigital.com', 'vodafone.com.au', 'reports.investors.vodafone.com',
                    'eand.com', 'vodafone.com.fj', 'telecom.com.fj', 'myfnpf.com.fj', 'bluesky.as'],
        'news': ['royalgazette.com', 'caribbeannationalweekly.com', 'sdxcentral.com', 'matangitonga.to', 'samoaobserver.ws',
                 'eftm.com', 'rcrwireless.com', 'lightreading.com', 'smh.com.au'],
    },
    overrides={
        # ATH's annual report on the South Pacific Stock Exchange's announcements host; TPG's annual report on the ASX host
        ATH_AR26: 'company',
        TPG_AR25: 'company',
    },
)

# ------------------------------------------------------------------ Digicel Group (Bermuda, Cayman)
RA_BM = 'https://www.ra.bm/reports/2023-2024-electronic-communications-sector-market-analysis'
RG_CUP = 'https://www.royalgazette.com/technology/business/article/20250729/digicel-beefs-up-cup-match-communications'
RG_DATA = 'https://www.royalgazette.com/technology/business/article/20250806/digicel-cup-match-data-usage-soars/'
DIGICEL_T3A = 'https://www.sec.gov/Archives/edgar/data/1988418/000095010324000809/dp198396_t3a.htm'
CNW_KY = 'https://www.caribbeannationalweekly.com/posts/digicel-launches-5g-services-in-grand-cayman'
DIGICEL_GROUP_NOTE = ("Digicel's SEC Form T-3/A (Jan 2024): Digicel Investments Limited and entities 'controlled by or acting jointly with "
                      "Mr. Denis O'Brien' held a majority of Digicel Group Holdings Limited (DGHL 99.94% Digicel Investments); after the "
                      "reorganisation PGIM was expected to hold 48.4% and Contrarian 16.2% of the voting securities; no state holder in "
                      "the filing (as batch 7, Digicel Barbados)")
# ------------------------------------------------------------------ Digicel Pacific (Samoa, Tonga) and Telstra
TELSTRA_AR26 = ('https://www.telstra.com.au/content/dam/tcom/about-us/investors/pdf-i/'
                'telstra-financial-results-and-annual-report-for-the-year-ended-30-jun-2026.pdf')
EFA_NOTE = ("NOT CODED, pending the researcher's decision raised for Digicel Fiji (census02): Telstra PM Group's acquisition of Digicel "
            "Pacific 'was partly funded by equity-like securities issued by the Telstra PM Group to the Australian Government, through "
            "Export Finance Australia' (A$951m non-controlling interest at 30 Jun 2026); the securities 'do not grant the Australian "
            "Government any recourse, voting rights, or earnings in respect of the Telstra Group'")
TELSTRA_DROPPED = ['Commonwealth Superannuation Corporation 0.72% of Telstra Group Ltd (account in HSBC Custody Nominees, top-20 holders '
                   '20 Jul 2026; board seat not checked; as census02)',
                   'Norges Bank Investment Management 0.62% of Telstra Group Ltd (2025-12-31; board seat not checked)']
DP_SAMOA_5G = 'https://www.digicelpacific.com/news/digicel-samoa-unleashes-the-future-5g-lights-up-apia-cbd'
DP_SAMOA_READY = 'https://www.digicelpacific.com/news/digicel-samoa-gets-5g-ready'
DP_TONGA_5G = 'https://www.digicelpacific.com/news/digicel-tonga-launches-5g-in-the-kingdom'
SDX_TONGA = 'https://www.sdxcentral.com/news/tcc-and-digicel-tonga-roll-out-commercial-5g/'
# ------------------------------------------------------------------ Tonga TCC
TCC_ACT = 'https://ago.gov.to/cms/images/LEGISLATION/PRINCIPAL/2000/2000-0021/TongaCommunicationsCorporationAct2000_1.pdf'
MT_TCC_DIV = 'https://matangitonga.to/2021/05/07/tcc-pays-dividend-to%20govt'
# ------------------------------------------------------------------ Australia
TLS_5G_2019 = 'https://www.telstra.com.au/aboutus/media/media-releases/Adelaide-at-5G-forefront-with-launch-of-5G-smartphone-and-network'
ERIC_TLS_2018 = 'https://www.ericsson.com/en/news/2018/10/ericsson-and-telstra-5g-partnership'
ERIC_TLS_CASE = 'https://www.ericsson.com/en/cases/2021/telstra-and-ericsson'
PRN_TLS_2025 = ('https://www.prnewswire.com/news-releases/ericsson-and-telstra-pioneer-the-first-programmable-network-in-asia-pacific-'
                '302380950.html')
OPTUS_MDA = 'https://www.optus.com.au/content/dam/optus/cloud/documents/about-us/media-centre/financial-reports/2026/FY26-MDA.pdf'
ERIC_OPTUS_CASE = 'https://www.ericsson.com/4a233b/assets/local/ran/doc/ericsson-optus-case-study.pdf'
EFTM_OPTUS = 'https://eftm.com/2019/11/optus-launches-5g-and-4k-live-video-outdoes-telstra-for-coverage-still-worth-waiting-though-68011'
RCR_OPTUS = 'https://www.rcrwireless.com/20190131/5g/optus-launches-5g-home-broadband-services-two-australian-cities'
NOKIA_OPTUS_MS = 'https://www.nokia.com/newsroom/nokia-wins-five-year-managed-services-agreement-to-manage-optus-network/'
LR_OPTUS_VOICE = 'https://www.lightreading.com/mobile-core/nokia-lands-optus-voice-core-deal-from-under-ericsson-s-nose'
SINGTEL_LETTER = 'https://cdn1.singteldigital.com/content/dam/singtel/investorRelations/annualReports/2026/Letter-to-Shareholders.pdf'
TEMASEK_TYPE_NOTE = ('holder_type is a researcher classification; the state link comes from data/state_holders.csv '
                     '(wholly owned by the Minister for Finance)')
NOKIA_VHA = 'https://www.nokia.com/newsroom/vodafone-partners-with-nokia-to-deliver-5g/'
VF_AU_5G = 'https://www.vodafone.com.au/support/network/5g'
VF_AU_PARRAMATTA = 'https://www.vodafone.com.au/news/archive/5g-sites-parramatta'
SMH_VHA = 'https://www.smh.com.au/business/companies/vodafone-signs-nokia-for-5g-huawei-sites-to-be-scaled-back-20191230-p53ni6.html'
VODAFONE_AR = 'https://reports.investors.vodafone.com/view/500231330/239/'
E_AND_NOTE = ("the Vodafone filing names e& but does not call it state-owned; e&'s 2025 integrated annual report gives the "
              "Emirates Investment Authority 60% and says the EIA is ultimately controlled by the UAE Federal Government")
VOD_DROPPED = "Norges Bank 3.0004% of Vodafone Group Plc (2026-03-31; board seat not checked)"
AU_SHARE_ND = ("ACMA (trends reports, spectrum supporting paper) and the ACCC (communications market report) publish operator shares, "
               "but acma.gov.au PDFs and the ACCC report refuse our fetches (unverifiable); the operator's own count is in subs")
# ------------------------------------------------------------------ Fiji (ATH group) and American Samoa
FNPF_ABOUT = 'https://www.myfnpf.com.fj/about-us/'
FNPF_RULE_NOTE = ("Pension rule, law_coverage (first criterion): FNPF's own site says it is 'mandated by law to collect compulsory "
                  "contributions from employees and employers towards the retirement savings of all workers in Fiji' and 'The operations "
                  "of the Fund is guided by the FNPF Act 2011' (a fund set up by law for the general workforce; precedent Jordan SSC). "
                  "ATH's report: 'FNPF Act 2011 under which FNPF has been constituted'")
ATH_FNPF_NOTE = ("ATH annual report 2026: 'FNPF decreased its shareholding from 73.22% to 72.71% when the non-renounceable rights issue "
                 "offer closed on 31 May 2021'; note 31: 'The ultimate parent company is Fiji National Provident Fund (FNPF)'; top 20: "
                 "'THE FIJI NATIONAL PROVIDENT FUND BOARD 347,964,953'; FNPF nominates 4 of 7 ATH directors (verified). ")
ATH_GOV_NOTE = ("ATH annual report 2026, note 31: 'The Government of Fiji has significant influence over the Group through its shareholding "
                "of 15.25% in the Holding Company' (top 20: 'REPUBLIC OF FIJI ISLANDS 72,966,105'); board 'Government - 3 Directors "
                "(including 2 Independent Directors)' of 7 (verified)")
ATH_DROPPED_NOTE = ("other ATH holders in the 2026 top 20 are below 5% (Unit Trust of Fiji 22.9m shares, iTaukei Trust Fund Board 6.6m, "
                    "Retirement Fund Board (Tonga) 4.0m, Samoa NPF 1.7m, provincial councils) and their state status was not checked")


def ath_gov(chain):
    return [G('Fiji', 'Fiji National Provident Fund (FNPF)', 'pension_fund', 72.71, 'Amalgamated Telecom Holdings Limited (ATH)',
              'via_parent', '2026-06-30', ATH_AR26, ATH_FNPF_NOTE + FNPF_RULE_NOTE, link_url=FNPF_ABOUT, pension_rule='law_coverage',
              chain=chain, board_seat='yes'),
            G('Fiji', 'Government of Fiji', 'government_ministry', 15.25, 'Amalgamated Telecom Holdings Limited (ATH)', 'via_parent',
              '2026-06-30', ATH_AR26, ATH_GOV_NOTE, chain=chain, board_seat='yes')]


OPERATORS = [
    # ------------------------------------------------------------------ Bermuda
    dict(region='Latin America & Caribbean', country='Bermuda', operator_name='Digicel',
         name_note=("Digicel Bermuda (Digicel Group); the T-3/A lists Telecommunications (Bermuda & West Indies) Limited and The Bermuda "
                    "Telephone Company Limited among the Bermuda entities; the licensed operating entity is not named in a source read"),
         share=V(44.0, RA_BM,
                 "Regulatory Authority of Bermuda, Annual Market Analysis 2023-2024 (29 Aug 2025): 'In 2024, One Communications and Digicel "
                 "held 52% and 44% of the market, respectively' (market share by subscription; 62,668 mobile subscriptions in 2024; "
                 "verified; same report as census02's One). The cached search cited a bermuda.fm copy; the regulator's copy is cited", 2024),
         launch=V(2025, RG_DATA,
                  "No source read gives the launch date. Royal Gazette (6 Aug 2025): 'The launch of Digicel 5G+ also came with a new suite "
                  "of postpaid plans'; Royal Gazette (29 Jul 2025): 'Digicel Bermuda has enhanced its island-wide 5G+ network' for Cup "
                  "Match (both verified). Paying customers used it by Jul 2025; an earlier start is not excluded ('data usage ... increased "
                  "eightfold ... year-over-year'). The census row's Jul 2025 is from the Wikipedia list. Flagged" + ". One follow-up search (2026-12-09) found no operator source for an earlier paid offer (only a travel site, not cited); kept"),
         ran5=[], ran5_note='no 5G RAN vendor named in any source read',
         ran4=[], ran4_note=("no Bermuda 4G vendor named; Digicel's 2020 SEC filing names Huawei, Ericsson, ZTE and Alcatel as group-wide "
                             "suppliers without allocating markets; an Ericsson-to-ZTE swap appears only in a personal LinkedIn profile"),
         gov=[], gov_note=DIGICEL_GROUP_NOTE,
         gov_dropped=[],
         core=ND('no source names the 5G core or NSA EPC vendor'),
         first_contract=ND('no dated 5G contract with a network vendor found'),
         vendor_operates=ND('no managed-services operation of the network by an equipment vendor found')),
    # ------------------------------------------------------------------ Cayman Islands
    dict(region='Latin America & Caribbean', country='Cayman Islands', operator_name='Digicel',
         name_note='Digicel Cayman Limited (Digicel Holdings Limited 96.9%; Digicel Group)',
         share=ND("OfReg's ICT statistics (Aug 2026) give only quarter-end mobile handsets in operation (e.g. 125,299 at the latest quarter) "
                  "and the number of mobile licensees (3); no figures by operator (verified)"),
         launch=V(2024, CNW_KY,
                  "Caribbean National Weekly (14 Jun 2024): 'the launch of its 5G services in Grand Cayman on Friday, June 14, 2024' "
                  "(verified); Cayman Compass (same day) refused our fetches. OfReg (22 Aug 2024): '5G ... is now available in the Cayman "
                  "Islands'"),
         ran5=[], ran5_note="no 5G RAN vendor named; 'Ericsson' for Cayman 5G appears only in a personal LinkedIn profile (not cited)",
         ran4=[], ran4_note='no 4G/LTE RAN vendor named for Cayman',
         gov=[], gov_note=(DIGICEL_GROUP_NOTE + "; affiliates list: 'Digicel Cayman Limited Cayman Islands Digicel Holdings Limited 96.9%' "
                           "(holder of the other 3.1% not named)"),
         gov_dropped=[],
         core=ND("Digicel Business Cayman lists Ericsson and Huawei as technology partners without a core role"),
         first_contract=ND('no dated 5G contract with a network vendor found'),
         vendor_operates=ND("managed connectivity is a Digicel Business customer product, not network operation")),
    # ------------------------------------------------------------------ Samoa
    dict(region='Asia-Pacific', country='Samoa', operator_name='Digicel',
         name_note="Digicel (Samoa) Limited (80% Digicel Pacific / Telstra; 20% Samoa National Provident Fund via CSL Mobile Ltd)",
         share=ND('no operator subscription figures from the Office of the Regulator found; Samoa has two mobile operators (Digicel, Vodafone '
                  'Samoa)'),
         launch=V(2024, DP_SAMOA_5G,
                  "Digicel Pacific (Monday 8 Jul 2024): 'five 5G sites going live in the Apia CBD today, kicking off its 5G rollout and "
                  "offering customers the opportunity to connect to 5G' (verified). CONFLICT: GSA's State of the Market (Apr 2026) lists "
                  "Digicel Samoa among the 2026 commercial launches (census row); same kind of question as Al-Madar. Launch rule (Prof. Shen, 2026-12-09): the operator's own announcement wins, so 2024 stands; "
                  "GSA's 2026 is in gsa_launch_year"),
         ran5=[R('Nokia', 'not_disclosed', DP_SAMOA_READY,
                 "Digicel Samoa (11 Mar 2024): 'it is working with Nokia to upgrade cell tower sites' for 5G; Nokia: 'Our industry-leading "
                 "AirScale portfolio ... will bring enhanced mobile broadband services' (verified); no share wording")],
         ran5_note="Developing Telecoms reports the deployment as Nokia AirScale 5G NSA over the existing 4G network",
         ran4=[], ran4_note=("existing 4G vendor not named; Telstra's plan to replace Huawei with Nokia across Digicel Pacific (reported "
                             "Mar 2024) does not name Samoa"),
         gov=[], gov_note=("Telstra 2026 financial report: 'Digicel (Samoa) Limited Samoa ... 80.0' within Digicel Pacific, which Telstra "
                           "PM Group 'holds 100 per cent' (verified). " + EFA_NOTE + ". ALSO NOT CODED: the Samoa National Provident Fund "
                           "holds 20% 'through CSL Mobile Ltd' (Samoa Observer, 7 Apr 2026; in 2016 CSL Mobile was 'owned by S.N.P.F, "
                           "S.L.A.C and C.S.L Ltd'); SNPF is not in schema.PENSION_FUNDS and its site and the National Provident Fund Act "
                           "1972 (PacLII, 403) could not be read, so the pension rule is unchecked (as census06's Bahrain SIO). WRONG IN "
                           "SEARCH: the cached gov answer put Digicel Samoa in Digicel Group's (O'Brien) chain"),
         gov_dropped=TELSTRA_DROPPED,
         core=ND("the 5G deployment is NSA on the existing 4G core; no source names the EPC or 5GC vendor"),
         first_contract=ND("Digicel Samoa (11 Mar 2024) says it 'is working with Nokia'; no contract or agreement is named or dated "
                           "(census02 Digicel Fiji precedent)"),
         vendor_operates=ND("the Cisco Meraki 'managed services' (Jul 2024) are a business-customer product, not network operation")),
    # ------------------------------------------------------------------ Tonga
    dict(region='Asia-Pacific', country='Tonga', operator_name='Digicel', name_note='Digicel (Tonga) Limited (Digicel Pacific, Telstra)',
         share=ND('no Tonga regulator publication with operator subscription figures found'),
         launch=V(2024, DP_TONGA_5G,
                  "Digicel Pacific (Friday 29 Nov 2024): 'Digicel Tonga has launched six 5G sites today'; '5G smartphones and modems are now "
                  "available in our stores' (verified); SDxCentral (9 Dec 2024): both TCC and Digicel 'launched their commercial 5G networks'"),
         ran5=[], ran5_note="SDxCentral (9 Dec 2024): 'The carrier didn't state which vendor it had partnered with' (verified)",
         ran4=[], ran4_note=("Huawei 2G/3G-era equipment appears only in a personal blog; a JICA report says Digicel Tonga replaced "
                             "'high-risk vendor' equipment with Nokia, NEC and others after Telstra's acquisition (not read)"),
         gov=[], gov_note=("Telstra 2026 financial report: 'Digicel (Tonga) Limited Tonga ... 100.0' within Digicel Pacific, held 100% by "
                           "Telstra PM Group (verified). " + EFA_NOTE + ". Digicel Tonga is itself a 16.61% shareholder of Tonga Cable "
                           "Limited (government 66.78%), an investee, not a parent. WRONG IN SEARCH: the cached gov answer put Digicel "
                           "Tonga in Digicel Group's (O'Brien) chain"),
         gov_dropped=TELSTRA_DROPPED,
         core=ND('no source names the 5G core or NSA EPC vendor'),
         first_contract=ND('no dated 5G contract with a network vendor found'),
         vendor_operates=ND("SES's 2019 satellite restoration and the Cisco Meraki business service are not network operation")),
    dict(region='Asia-Pacific', country='Tonga', operator_name='TCC', name_note='Tonga Communications Corporation (U-Call brand), state-owned',
         share=ND('no Tonga regulator publication with operator subscription figures found'),
         launch=V(2024, SDX_TONGA,
                  "SDxCentral (9 Dec 2024): TCC and Digicel Tonga 'have both launched their commercial 5G networks', TCC 'last week under its "
                  "U Cell brand in partnership with Chinese vendor Huawei' (verified); Matangi Tonga (4 Dec 2024): 'A 5G network service ... "
                  "was launched today by the Prime Minister'"),
         ran5=[R('Huawei', 'not_disclosed', SDX_TONGA,
                 "SDxCentral (9 Dec 2024): TCC launched 'in partnership with Chinese vendor Huawei'; 'a live speed test carried out by Huawei "
                 "during TCC's 5G launch' (verified); not called a RAN supplier in so many words, no share")],
         ran4=[], ran4_note='no 4G/LTE RAN vendor named (an APNIC blog mentions an unnamed "current vendor")',
         gov=[G('Tonga', 'Government of Tonga (Minister of Finance; Ministry of Public Enterprises)', 'government_ministry', None,
                'Tonga Communications Corporation', 'direct', '2021-05-07', TCC_ACT,
                "Percentage not disclosed. TCC Act 2000 s.10: '(1) Subject to sections 11 and 13, the Government shall be the sole owner of "
                "all the issued shares in the Corporation. (2) The Minister of Finance may, for and on behalf of the Government, exercise all "
                "rights and powers of a shareholder ... (4) The Government shall at all times retain majority ownership in the shares'; the "
                "Tongan participation scheme 'shall not exceed ten percent (10%)' (s.13) (verified). Matangi Tonga (7 May 2021, " + MT_TCC_DIV +
                "): at TCC's AGM 'The Shareholder was represented by the Prime Minister and Minister for Public Enterprises'. No current "
                "percentage found (a 2008 ANU study gives 90%; not read)", board_seat='not_checked')],
         gov_note="the government is the only holder named; whether any investor shares were ever issued is not stated in a source read",
         gov_dropped=[],
         core=ND("Huawei is named as TCC's 5G partner without a core role"),
         first_contract=ND('no dated 5G contract with Huawei or another vendor found'),
         vendor_operates=ND('no managed-services operation of the network found')),
    # ------------------------------------------------------------------ Australia
    dict(region='Asia-Pacific', country='Australia', operator_name='Telstra', name_note='Telstra Limited (Telstra Group Limited)',
         share=ND(AU_SHARE_ND),
         subs=V(26000000, TELSTRA_AR26,
                "Telstra 2026 financial report: 'Retail mobile Services in Operation (SIOs) increased by 1,079,000 ... to 26.0 million, "
                "including 8.9 million postpaid handheld retail SIOs' (verified; retail services incl. mobile broadband, IoT and wearables; "
                "rounded to 0.1m in the source)", '2026-06-30'),
         launch=V(2019, TLS_5G_2019,
                  "Telstra (28 May 2019): 'Connecting to Australia's first 5G network, customers who purchase the Samsung Galaxy S10 5G are "
                  "at the forefront of this revolutionary technology' (verified)"),
         ran5=[R('Ericsson', 'not_disclosed', PRN_TLS_2025,
                 "Ericsson (20 Feb 2025): four-year deployment incl. 'Ericsson's Open RAN-ready Massive MIMO radios and new RAN Compute "
                 "solutions' to 'increase our 5G network capacity' (verified); Ericsson (Oct 2018): Telstra 'has chosen Ericsson as its 5G "
                 "network provider'. No share wording")],
         ran4=[], ran4_note=("SMH (Sep 2018) is quoted in the search as saying Telstra's network was 'largely built with equipment from "
                             "Swedish company Ericsson', but that sentence is not in the text served to us (unverifiable)"),
         gov=[], gov_note=("no state holder of 5% or more: substantial holders are State Street and AustralianSuper (about 5.03-5.1%, a "
                           "private industry superannuation fund; as census02). The EFA equity-like securities concern Telstra PM Group "
                           "(Digicel Pacific), not the Australian operator"),
         gov_dropped=TELSTRA_DROPPED,
         core=V('Ericsson', ERIC_TLS_CASE,
                "Ericsson case (10 Sep 2021): Telstra re-shaping its core 'using Ericsson's container-based cloud-native dual-mode 5G Core', "
                "'delivered into production initially to accommodate the 5G non-standalone (NSA) and 4G traffic'; the NSA launch used the "
                "'existing EPC' upgraded in software, under the heading 'Ericsson Evolved Packet Core (EPC)' (verified)"),
         first_contract=V('2018-10-24', ERIC_TLS_2018,
                          "Ericsson: Telstra 'has chosen Ericsson as its 5G network provider under an agreement'; 'The partnership agreement "
                          "was announced on October 24, 2018 at an event in Canberra' (page header 23 Oct 2018; verified)"),
         vendor_operates=ND("the 2025 Ericsson deal adds network-management automation, not outsourced operation")),
    dict(region='Asia-Pacific', country='Australia', operator_name='Optus', name_note="Singtel Optus Pty Limited (Singtel's wholly-owned subsidiary)",
         share=V(31.1, OPTUS_MDA,
                 "company_reported (Prof. Shen, 2026-12-09: the operator's own share where no regulator figure can be read). Singtel FY2026 "
                 "MD&A, Australia product drivers, 31 Mar 2026: 'Mobile customer market share (5) 31.1%' (31.0% a year earlier); note 5: 'Based "
                 "on latest available market share either as at the end of June or December' (verified), so the year is 2025. " + AU_SHARE_ND +
                 ". The ACCC communications market report 2024-25 would win if read (URL in STAGE3_HANDOFF.md)", 2025),
         subs=V(10722000, OPTUS_MDA,
                "Singtel FY2026 MD&A, Australia product drivers: mobile customers (000s) prepaid 3,867, postpaid 5,808, connected devices "
                "(data-only SIMs) 1,047, total 10,722 at 31 Mar 2026 (verified)", '2026-03-31'),
         launch=V(2019, EFTM_OPTUS,
                  "EFTM (Nov 2019): Optus CEO 'described today as the \"Commercial launch\" of Optus 5G'; 5G home broadband available to "
                  "'almost 140,000 homes' and 5G handsets sold (verified); Ericsson's case study: 'In November 2019, Optus launched Australia's "
                  "first 5G Fixed Wireless Access services'. Earlier 2019 5G home broadband was an expressions-of-interest first wave"),
         ran5=[R('Ericsson', 'most', ERIC_OPTUS_CASE,
                 "Ericsson case study (c. Jul 2021): 'Today, Ericsson carries the majority of Optus' 5G Radio Access Network (RAN) traffic "
                 "through its leading Ericsson Radio System portfolio' (verified; basis: share of 5G RAN traffic)"),
               R('Nokia', 'not_disclosed', RCR_OPTUS,
                 "RCR Wireless (31 Jan 2019): 'In partnership with Nokia, who is supplying the 5G Radio Access Network and Fastmile 5G "
                 "customer premise equipment, Optus 5G sites are already live in two suburbs in Canberra' (verified)")],
         ran4=[], ran4_note="Ericsson's case study refers to Optus's 'existing multi-vendor LTE networks' without naming the vendors",
         gov=[G('Singapore', 'Temasek Holdings', 'state_holding_company', 50.55, 'Singtel', 'via_parent', '2026-06-30', SINGTEL_LETTER,
                "same figure as coded for Singtel in batch 1: 8,304,071,181 direct shares / 16,426,070,100 issued (Letter to Shareholders "
                "2026; direct + deemed 51.99%, verified). " + TEMASEK_TYPE_NOTE,
                link='reference_list', chain="Singtel 100% of Singtel Optus Pty Limited (Singtel FY2026 MD&A: 'Singtel's wholly-owned subsidiary')")],
         gov_note=("Temasek's deemed interest (235,133,564 shares, 1.43%) is coded only on batch 1's Singtel row; Central Provident Fund "
                   "Board holds Singtel shares below 5% (listed below as in the cached answer, not re-checked)"),
         gov_dropped=['Central Provident Fund Board 4.47% of Singtel (search answer from the Singtel 2025 annual report; not re-checked; '
                      'board seat not checked)',
                      'Norges Bank Investment Management 0.76% of Singtel (2025-12-31; board seat not checked; as batch 1)'],
         core=V('Ericsson', ERIC_OPTUS_CASE,
                "Ericsson case study: 'Ericsson also provides the backbone for Optus' 5G network through Ericsson cloud-native dual-mode 5G "
                "Core' (verified); Light Reading (30 Jul 2025): Optus 'has been heavily reliant on Sweden's Ericsson for its 5G core network "
                "functions, but it's now shifting to Nokia's CNCS for the voice component' (voice core/IMS; not coded as a core switch)"),
         first_contract=ND("Nokia was supplying the 5G RAN by Jan 2019 (RCR Wireless) but no source read dates a contract or agreement"),
         vendor_operates=V(True, NOKIA_OPTUS_MS,
                           "Nokia (16 Jan 2018): 'Nokia and Optus have signed a five-year agreement under which Nokia will manage and "
                           "maintain key components of Optus' network infrastructure, operations and field maintenance' (verified). Runs "
                           "into the 5G period (launch 2019); renewal after the five years not checked")),
    dict(region='Asia-Pacific', country='Australia', operator_name='Vodafone',
         name_note='Vodafone Australia Pty Limited (100% TPG Telecom Limited; formerly Vodafone Hutchison Australia)',
         share=ND(AU_SHARE_ND + "; ACMA reports TPG Telecom, not a Vodafone-branded share"),
         subs=V(5740000, TPG_AR25,
                "TPG Telecom annual report 2025: 'Mobile subscribers as at 31 December 2025 were 5.74 million, up 228,000 or 4.1%' "
                "(verified; all TPG mobile brands on the Vodafone network incl. postpaid, prepaid, data SIMs and MVNO; rounded)", '2025-12-31'),
         launch=V(2020, VF_AU_PARRAMATTA,
                  "Vodafone network history: '2020 The first Vodafone 5G sites are switched on in areas of Sydney, Melbourne, Brisbane, "
                  "Adelaide, Canberra and Perth' (verified); SMH (30 Dec 2019): the Parramatta 5G sites 'will be the first sites available for "
                  "the mobile provider's customers'. fuA 2026-12-11 (flag resolved): Vodafone release (5 Mar 2020): 'Vodafone Hutchison Australia today announced it has switched-on its first 5G sites around Parramatta, NSW'; 'Vodafone will offer access to 5G across its range of current and existing post-paid and prepaid mobile plans for no additional charge' (verified, saved data/5g_direct/fuA/vf_au_parramatta.html); support page: 'Vodafone will not charge its customers extra for access to our 5G network on our current phone plans'. Paying plan customers with 5G devices could use 5G from 5 Mar 2020. Earlier text: One follow-up search (2026-12-09): VHA's 5 Mar 2020 release "
                  "says only that it 'will switch on its first 5G sites within weeks' (no plan or price wording); flag kept"),
         ran5=[R('Nokia', 'not_disclosed', NOKIA_VHA,
                 "Nokia (30 Dec 2019): Vodafone Hutchison Australia deal 'including 5G radio access network (RAN), IP/Optical, Microwave, "
                 "deployment and managed services, as well as software' (verified)")],
         ran4=[R('Huawei', 'not_disclosed', SMH_VHA,
                 "SMH (30 Dec 2019): the Nokia deal 'will see banned vendor Huawei phased out of some parts of the network'; 'As we implement "
                 "5G we will be switching Huawei products to Nokia' (verified). Legacy network, generation not stated: coded to 4G only")],
         switches=[S('RAN', '4G', 'Huawei', 'Nokia', '2019-12-30', 'not_confirmed', SMH_VHA,
                     "'As we implement 5G we will be switching Huawei products to Nokia' (Vodafone CEO Iñaki Berroeta, SMH, verified); "
                     "partial ('some parts of the network'); completion not confirmed")],
         gov=[G('United Arab Emirates', 'e& (Emirates Telecommunications Group)', 'state_owned_company', 17.005026, 'Vodafone Group Plc',
                'via_parent', '2026-03-31', VODAFONE_AR, E_AND_NOTE, link_url=E_AND_AR,
                chain=("Vodafone Group Plc -> Vodafone International Operations Limited 10.55% of TPG Telecom Limited directly, and Vodafone "
                       "Hutchison (Australia) Holdings Limited (joint venture with CK Hutchison; Vodafone's share not stated in the TPG "
                       "report) 26.35% (TPG annual report 2025, top 20 at 6 Feb 2026) -> TPG Telecom 100% of Vodafone Australia Pty Limited"))],
         gov_note=("other TPG holders are private: CK Hutchison (Hutchison 3G Australia Holdings 10.55% plus the VHA joint venture), Washington "
                   "H. Soul Pattinson (WHSP Holdings 12.10%), the Teoh family; no state holder named in the TPG report"),
         gov_dropped=[VOD_DROPPED, 'Norges Bank Investment Management 0.25% of TPG Telecom Ltd (2025-12-31; board seat not checked)'],
         core=ND("Ericsson's virtualised core (Sep 2021) appears only on PowerTec (aggregator, not cited)"),
         first_contract=V('2019-12-30', SMH_VHA,
                          "SMH (30 Dec 2019): 'Vodafone Hutchison Australia has signed a five-year deal with Nokia to supply equipment for "
                          "the mobile provider's high-speed 5G rollout' (verified); Nokia's release of the same day"),
         vendor_operates=V(True, NOKIA_VHA,
                           "Nokia (30 Dec 2019): the five-year 5G deal includes 'deployment and managed services' (verified); scope and "
                           "end date of the managed services not stated")),
    # ------------------------------------------------------------------ Fiji
    dict(region='Asia-Pacific', country='Fiji', operator_name='Vodafone Fiji',
         name_note='Vodafone Fiji Pte Limited (ATH 51%, FNPF 49%; Vodafone partner-market brand)',
         share=ND("the Telecommunications Authority of Fiji publishes countrywide mobile figures only; no operator split (census02)"),
         subs=V(892000, ATH_AR26,
                "ATH annual report 2026, Vodafone Fiji review: 'serving more than 892,000 subscribers'; 'a subscriber base of 892,000 "
                "connections, representing an increase of 2% from prior year' (verified; FY to 30 Jun 2026; activity basis not stated)",
                '2026-06-30'),
         launch=V(2025, 'https://www.vodafone.com.fj/about/about-us/media-releases/media-release-2025/vodafone-fiji-goes-live-with-5g',
                  "Vodafone Fiji (Suva, 12 Sep 2025): 'it will officially go LIVE on 5G, effective September 15, 2025', first phase Suva, "
                  "Nadi, Lautoka and Denarau, 'ready to go LIVE on mobile broadband devices' (verified)"),
         ran5=[], ran5_note="no 5G RAN vendor named; Huawei and ZTE appear on Vodafone Fiji's 5G page only as customer-device brands",
         ran4=[], ran4_note="a PacNOG presentation mentions a 'Multi Vendor Environment' without naming vendors",
         gov=[G('Fiji', 'Fiji National Provident Fund (FNPF)', 'pension_fund', 49.0, 'Vodafone Fiji Pte Limited', 'direct', '2026-06-30',
                ATH_AR26,
                "ATH annual report 2026: 'Vodafone Fiji is owned on a 51%:49% basis by ATH and FNPF respectively' (verified). Same holder "
                "as the 72.71%-of-ATH row below; the two are not summed. " + FNPF_RULE_NOTE,
                link_url=FNPF_ABOUT, pension_rule='law_coverage')] +
             ath_gov('ATH 51% of Vodafone Fiji Pte Limited (ATH 2026 note 32)'),
         gov_note=("ATH (Amalgamated Telecom Holdings) was 'the vehicle through which the Fiji Government's investments in the "
                   "telecommunications sector were consolidated'. Board seats are at ATH. " + ATH_DROPPED_NOTE),
         gov_dropped=[],
         core=ND('no source names the 5G core or NSA EPC vendor'),
         first_contract=ND('no dated 5G contract with a network vendor found'),
         vendor_operates=ND("Ericsson's 2005 five-year managed-services deal (3G era) predates 5G and was not read; no later one found")),
    dict(region='Asia-Pacific', country='Fiji', operator_name='Telecom Fiji', name_note='Telecom Fiji Pte Limited (100% ATH)',
         share=ND("the Telecommunications Authority of Fiji publishes countrywide mobile figures only; no operator split or Telecom Fiji "
                  "count found"),
         launch=V(2025, 'https://www.telecom.com.fj/telecom-fiji-knowledge/telecom-fiji-officially-launches-5g-network-marking-a-major-leap-in-national-connectivity/',
                  "Telecom Fiji (press release, 7 Jan 2026): 'Telecom Fiji officially launched its 5G network on 4 December 2025', initial "
                  "rollout in Suva, Nadi, Lautoka, Denarau, Navua, Nausori and Nasinu (verified)"),
         ran5=[], ran5_note='no 5G RAN vendor named',
         ran4=[R('Huawei', 'not_disclosed',
                 'https://www.telecom.com.fj/telecom-fiji-knowledge/telecom-ensures-high-quality-service-and-security/',
                 "Telecom Fiji (27 May 2019): 'Huawei was one of our suppliers in 2016 who assisted with the rollout of 4G' (verified); "
                 "Nokia and Ericsson are listed among 'many such suppliers' without a RAN role")],
         gov=ath_gov('ATH 100% of Telecom Fiji Pte Limited (ATH 2026 note 32)'),
         gov_note=("as for Vodafone Fiji: ATH 'Telecom Fiji Pte Limited (TFL) is a 100% owned subsidiary of ATH' (verified). " + ATH_DROPPED_NOTE),
         gov_dropped=[],
         core=ND("the 2019 statement says the core network 'is built entirely on CISCO technology' (pre-5G, IP core; not a 5GC/EPC "
                 "vendor statement)"),
         first_contract=ND('no dated 5G contract with a network vendor found'),
         vendor_operates=ND('no managed-services operation of the network by an equipment vendor found')),
    # ------------------------------------------------------------------ Nauru
    dict(region='Asia-Pacific', country='Nauru', operator_name='Neotel', name_note='Telikom Nauru Corporation, trading as Neotel',
         share=ND("no operator figures; ITU's needs assessment gives about 15,000 mobile connections nationally in early 2024 (not by operator)"),
         launch=V(2025, 'https://www.nauru.gov.nr/media/202314/nauru_bulletin__2_7_feb2025__285_.pdf',
                  "Nauru Bulletin 2/2025 (7 Feb 2025), p.6: the President 'attended the inauguration of Nauru Telikom's 5G telecommunication "
                  "service, trading as Neotel. This launch marks Oceania's first nationwide 5G+ network service', 25 January, and made 'the "
                  "first call on a Neotel sim card' (verified); SDxCentral (30 Jan 2025): 'has launched 5G'"),
         ran5=[], ran5_note=("SDxCentral (30 Jan 2025): 'Details around vendor partners were not disclosed by Neotel' (verified); Nokia radios "
                             "appear only in LinkedIn posts (not cited); neotel.nr failed TLS verification"),
         ran4=[], ran4_note='Nokia for the 2024 4G/5G project appears only in LinkedIn posts (not cited)',
         gov=[], gov_note=("NOT CODED, ownership not found: the Nauru Bulletin (27 Dec 2024) calls Nauru Telikom (Neotel) the 'joint venture "
                           "partner' of 'state-owned Cenpac Corporation' (verified), but no source read gives a shareholder or percentage"),
         gov_dropped=[],
         core=ND("Blue Arcus Technologies' 4G/5G core appears only in LinkedIn posts (not cited)"),
         first_contract=ND("the 19 Jan 2024 Blue Arcus/Nokia contract appears only in LinkedIn posts (not cited)"),
         vendor_operates=ND('no managed-services operation of the network found')),
    # ------------------------------------------------------------------ American Samoa
    dict(region='Asia-Pacific', country='American Samoa', operator_name='Bluesky',
         name_note='AST Telecom, LLC, dba Bluesky Communications (100% ATH via Amalgamated Bluesky Telecom Holdings LLC)',
         share=ND('no regulator publication with operator figures found; ATH calls Bluesky the leading provider in American Samoa'),
         launch=V(2024, 'https://www.bluesky.as/5g/',
                  "Bluesky (13 Feb 2024): Bluesky and Ericsson 'announced the launch of Bluesky's new 5G non-standalone (NSA) network'; "
                  "'Bluesky can now offer 5G capabilities' (verified)"),
         ran5=[R('Ericsson', 'not_disclosed',
                 'https://www.ericsson.com/en/press-releases/6/2022/9/bluesky-selects-ericsson-to-modernize-their-network-in-american-samoa',
                 "Ericsson (26 Sep 2022): 'Ericsson will upgrade the existing core network, radios and other equipment'; 'the Ericsson Radio "
                 "System ... to support 3G, 4G and 5G Non-standalone connections' (verified); no sole/entire wording")],
         ran4=[R('Ericsson', 'not_disclosed',
                 'https://www.ericsson.com/en/press-releases/6/2022/9/bluesky-selects-ericsson-to-modernize-their-network-in-american-samoa',
                 "same release: the Ericsson Radio System upgrade supports '3G, 4G and 5G Non-standalone connections' (verified)")],
         ran4_note="a Huawei 4.5G partnership covering Samoa, American Samoa and the Cook Islands (Samoa Observer) was not read",
         gov=ath_gov('ATH 100% of Amalgamated Bluesky Telecom Holdings LLC -> 100% of AST Telecom LLC (ATH 2026 note 32)'),
         gov_note=("as for Vodafone Fiji and Telecom Fiji (ATH shared parent). An FCC filing quoted in the search gives FNPF about 72.6% and "
                   "the Fiji Government about 17.3% indirect interests (older figures; the ATH 2026 report is coded). " + ATH_DROPPED_NOTE),
         gov_dropped=[],
         core=V('Ericsson', 'https://www.bluesky.as/5g/',
                "Bluesky (13 Feb 2024): 'the modernization project included the Ericsson Radio System, Cloud Core, Cloud Unified Data "
                "Management, IP Multimedia Subsystem (IMS) solutions and a cloud execution environment to support 3G, 4G and 5G "
                "Non-standalone connections' (verified); Ericsson (2022): 'upgrade the existing core network'"),
         first_contract=V('2022-09-26',
                          'https://www.ericsson.com/en/press-releases/6/2022/9/bluesky-selects-ericsson-to-modernize-their-network-in-american-samoa',
                          "Ericsson (26 Sep 2022): Bluesky 'selects Ericsson to modernize their network', incl. 5G NSA (verified); the "
                          "release calls it a partnership, not a contract"),
         vendor_operates=ND('no managed-services operation of the network found')),
]
