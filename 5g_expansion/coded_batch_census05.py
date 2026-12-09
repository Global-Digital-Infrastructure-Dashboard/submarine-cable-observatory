"""Researcher coding of second-half census batch census05 (Ooredoo, Zain and Vodafone-brand operators in the Gulf, Jordan, the
Maldives, Algeria and Tunisia; 12 operators), coded in-session on 2026-12-08 from the cached Stage 3 searches (cen|share, cen|ran,
cen|core, cen|gov keys in data/5g_expansion_searches.jsonl) under Prof. Shen's schema (schema.py) and the Stage 3 brief
(stage3_coding_brief.md). Values come only from the cited page, read at coding time; anything a page didn't state is
not_disclosed. The per-fact log is 5g_expansion/verify_2026-12-08_census05.csv (copies of the fetched pages and PDFs in
data/5g_direct/census05/). Not cited at all: Wikipedia, personal LinkedIn profiles, Scribd, aggregators (Mubasher, Simply Wall
St, MarketScreener, gohub/powertec device sites).

Batch notes:
- Ooredoo parent (shared with batch 1 StarHub and batch 4 Indosat): QIA 53% and GRSIA 13% of Ooredoo Q.P.S.C. at 31 Dec 2025
  are reused with the same figures, date and source (Ooredoo annual report 2025, major-shareholder table, verified again here).
  ADIA 4.99%, the General Military Retirement and Social Insurance Authority 2% and NBIM 1.88% stay in gov_dropped as in the
  earlier batches. NEW for the coordinator: the 2025 corporate-governance table also lists Qatar National Bank (QNB),
  25,000,880 shares (about 0.78%), as a board member 'represented by Mr. Abdulla Mubarak Al-Khalifa'. QNB's state status was not
  checked and the earlier batches don't code it; kept in gov_dropped here for consistency, flagged.
- Ooredoo chains: the group's 2025 consolidated statements give 'group effective shareholding' only (Kuwait 92.1%, Oman 55%,
  Tunisia 84.1%, Algeria 74.4%, Maldives 83.3%); Ooredoo Kuwait's 2024 statements give its own effective holdings (WTA 71%,
  Ooredoo Tunisie 75%, Wataniya International 100% -> Ooredoo Maldives 90.5%). These are stated effective percentages, not
  multiplied by us; they go in chain with parent_pct = None. The holders of the rest of Ooredoo Tunisie (about 16%) and of
  Wataniya Telecom Algerie (about 26%) are not named in any source read: flagged as follow-up searches.
- Zain parent (new to the panel): the Zain Sustainability Report 2025 (Company Overview) gives Oman Telecommunications Group
  21.9% ('indirect ownership'), Kuwait Investment Authority 15.9% (direct), Public Institution for Social Security 6.0%
  (indirect) and Al-Sharq Holding 5.05% (indirect). Coded: Omantel as state_owned_company (its own 2025 statements say it is
  ultimately controlled by the Government of Oman through the OIA, 51% via UITIL; same figure and source as census01's Omantel
  row) and KIA as sovereign_wealth_fund (reference_list). NOT CODED: PIFSS, because no fund page or founding law could be read
  for the pension rule (pifss.gov.kw has no readable about page; the ILO NATLEX copy of its guide returns 403) - follow-up
  search; Al-Sharq Holding, not identified as a state entity. zain.com's annual-report pages sit behind a JavaScript challenge
  and could not be read, so Zain board seats are not_checked and Zain Kuwait's own market share (33%, per the search) is not
  coded.
- Shares: Qatar is computed within the CRA's Quarterly Report No. 1/2024 (active mobile broadband subscriptions chart, Q1 2024:
  Ooredoo 2.6m, Vodafone 2.1m, total 4.7m; values printed to 0.1m, so the share carries about +/-1 point of rounding). Tunisia
  is computed from the INT dashboard already used for Tunisie Telecom (census01). Algeria is computed from ARPCE's Q4 2025
  observatory table. Kuwait (2022) and Oman (Dec 2024) are the operators' own figures, as no regulator split was found
  (precedent: census01 Omantel). The Maldives, Bahrain, Saudi Arabia, Jordan, Kuwait (Zain) and Oman (Vodafone) are
  not_disclosed; where the operator's own count was read it is in subs.
- Launch years: Ooredoo Qatar's 'world's first commercial 5G network' (14 May 2018) had no customer devices (RCR, June 2018:
  the first home-broadband devices were 'being tested ... before distribution'); coded 2019, when Ooredoo let Qatarna and Al
  Nokhba 750 postpaid customers with 5G devices use 5G (registration by 28 Oct 2019) and sold the HTC 5G Hub (QR2,499).
  Flagged. Vodafone Qatar's GigaHome made 5G 'commercially available' on 23 Apr 2019 (switched on Aug 2018 without commercial
  offers). Ooredoo Oman's first commercial 5G was priced 5G Home Internet plans (4 May 2020; FWA, as for e&/Omantel).
- Vodafone Qatar and Vodafone Oman are not Vodafone Group subsidiaries: Vodafone Group sold its Vodafone Qatar stake in 2018
  (Vodafone Qatar annual report 2025 timeline), and Vodafone Oman (Oman Future Telecommunications Company SAOC) is a Vodafone
  partner market 'owned by local shareholders'. The e& / Vodafone Group template is therefore not used for either.
- Vodafone Qatar: GRSIA 6.81% (31 May 2026, company's major-shareholder page) is coded via schema.PENSION_FUNDS. Not coded,
  researcher questions: Vodafone and Qatar Foundation LLC (45%; its own shareholders are not disclosed and the 2025 statements
  say Vodafone Qatar has no parent) and Qatar Foundation Endowment LLC (5.00%), both 'Corporation' in the company's table;
  Qatar Foundation is not one of the five holder types unless the researcher treats it as a state-owned company.
- Vodafone Oman: the company says its shareholders 'represent Omani institutions such as government pensions and investment
  funds, as well as private investors' but names none and gives no percentages; gov = [] with the statement in gov_note.
- Zain Bahrain: Gulf International Bank B.S.C. (c) 6.54% is not coded: GIB's own pages (which, per the search, say it is owned
  by GCC governments with Saudi Arabia's PIF as principal shareholder) returned 403. Follow-up.
- Ooredoo Oman: an aggregator gives the Social Protection Fund 8.976% and the OIA 7.169%; Ooredoo Oman's report lists only
  holders above 10%, so neither is coded (precedent: census01 Omantel's unconfirmed OIA ~6%). Two directors are the Social
  Protection Fund's CEO and a former director-general of the Civil Service Employees' Pension Fund, but neither is described as
  a shareholder representative.
- Ooredoo Maldives: the Maldives Pension Administration Office (5.64%) meets the pension rule (both): the Maldives Pension Act
  (8/2009, consolidated translation on the Pension Office's site) establishes the Office to administer the pension schemes
  under the Act, and all board members are appointed by the President, three of them civil servants designated by ministers.

Follow-up retrofit, 2026-12-09 (coordinator's Stage 3 follow-up searches, cen|fu-* keys; each value re-read on the primary page,
rows appended to verify_2026-12-08_census05.csv; CODED_AT unchanged). Supersedes the PIFSS and Bahrain-share notes above:
- Zain parent: the Public Institution for Social Security (PIFSS, 6.0% of Zain Group, 'indirect') is now coded as a pension_fund
  with pension_rule = both, applying the pension rule as for Qatar's GRSIA (schema.PENSION_FUNDS: a general social-insurance fund
  set up by its own law, government-appointed board) and Iceland's LSR (census02): PIFSS's own site says it was established under
  Amiri Decree-Law No. 61 of 1976 and that the law applied from 1977 to 'civilians employed in the public sector as well as the
  private and oil sectors'; its board page lists a minister as chair and members representing the Ministries of Defense, Interior
  and Social Affairs and the Civil Service Commission; the English High Court ([2026] EWHC 2847 (Comm), para 740) summarises
  Article 5 of the Social Security Law: board chaired by the Minister of Finance, four members nominated by government bodies and
  the Minister, three experts nominated by the Minister and appointed by Emiri decree. Added to every Zain row through zain_gov().
- Zain Kuwait: subs filled (2.6m active customers at 31 Dec 2025, Zain Sustainability Report 2025, Customer Base); share stays ND
  (the 33% is on zain.com's annual-report pages, still behind a JavaScript challenge).
- Zain Bahrain: share 29.3% from the TRA's own Quarterly Market Indicators Report Q2 2026 (Total Mobile Market share chart, p.7;
  the TRA's S3 host answered this time). census06's Batelco and stc Bahrain rows are moved to the same report.
- Ooredoo Oman: chain refined (Seyoula International Investment W.L.L., an Ooredoo subsidiary, holds the 55%: Ooredoo Oman 2025
  statements); the Social Protection Fund and OIA stakes remain unconfirmed (the 2025 statements list holders of 10% or more only).
- Vodafone Oman: Oman Observer (29 Sep 2021) says Omani pension funds hold 'the balance 55 per cent' of Oman Future
  Telecommunications, but names no fund and no individual percentage; still gov = [] (researcher question in gov_note).
- Vodafone Qatar: unchanged (Qatar Foundation's state status is still a researcher question; the 2025 annual report could not be
  fetched: vodafone.qa served an error page, and the PDF exceeds the fetch tool's size limit).
"""
from schema import G, ND, R, V, register

CODED_AT = '2026-12-08'

# ------------------------------------------------------------------ shared Ooredoo parent
OOREDOO_AR = 'https://www.ooredoo.com/wp-content/uploads/2026/03/2025-Ooredoo-Annual-Report_English_FINAL.pdf'
OOREDOO_GOV = 'https://www.ooredoo.com/2025-annual-report/pdfs/Ooredoo_English_2025_Corporate-Governance.pdf'
OOREDOO_FS = 'https://www.ooredoo.com/wp-content/uploads/2026/02/2512-Ooredoo-Consol-FS-English-Signed.pdf'
OKW_AR24 = 'https://www.ooredoo.com.kw/assets/portal/Frontend/Reports/AnnualReport_2024_EN.pdf'
QIA_NOTE = ("Ooredoo annual report 2025, 'Shares Held by Major Shareholders': 'Qatar Investment Authority Qatar 1,705,933,087 53%'; "
            "financial report: 'Qatar Investment Authority - the sovereign wealth fund of the State of Qatar - is the Parent and "
            "Ultimate controlling party of the Group' (verified). Same figure, date and source as batch 1 (StarHub) and batch 4 (Indosat)")
GRSIA_NOTE = ("Ooredoo annual report 2025: 'General Retirement & Social Insurance Authority Qatar 407,680,690 13%'; board attendance "
              "table: 'General Retirement & Social Insurance Authority, represented by H.E Mr. Ahmed Ali Al Hammadi' (verified). Same "
              "figure, date and source as batches 1 and 4")
OOREDOO_DROPPED = [
    'Abu Dhabi Investment Authority 4.99% of Ooredoo Q.P.S.C. (2025-12-31; no board representative; sold shares in a 2025 secondary offering)',
    'General Military Retirement and Social Insurance Authority 2% of Ooredoo Q.P.S.C. (2025-12-31; no board representative in the 2025 governance report)',
    'Norges Bank Investment Management 1.88% of Ooredoo Q.P.S.C. (2025-12-31; board seat not checked)',
    "Qatar National Bank (QNB) 25,000,880 shares (about 0.78%) of Ooredoo Q.P.S.C. with a board member 'represented by Mr. Abdulla "
    "Mubarak Al-Khalifa' (Ooredoo annual report 2025); QNB's state status not checked and not coded in batches 1 and 4 - flagged for the coordinator",
]


def ooredoo_gov(chain, direct=False):
    basis = 'direct' if direct else 'via_parent'
    ch = '' if direct else chain
    return [G('Qatar', 'Qatar Investment Authority', 'sovereign_wealth_fund', 53.0, 'Ooredoo Q.P.S.C.', basis, '2025-12-31', OOREDOO_AR,
              QIA_NOTE, chain=ch),
            G('Qatar', 'General Retirement & Social Insurance Authority', 'pension_fund', 13.0, 'Ooredoo Q.P.S.C.', basis, '2025-12-31',
              OOREDOO_AR, GRSIA_NOTE, chain=ch, board_seat='yes')]


# ------------------------------------------------------------------ shared Zain parent
ZAIN_SR25 = 'https://zain.com/SR2025/wp-content/uploads/2026/04/02-Company-Overview.pdf'
ZAIN_SR25_CUST = 'https://zain.com/SR2025/wp-content/uploads/2026/04/16-Customer-Base.pdf'
OMANTEL_FS25 = 'https://ir.omantel.om/media/egze4v5i/english-fs-oman-telecommunication-company-saog-dec-2025.pdf'
ZAIN_SH_QUOTE = ("Zain Sustainability Report 2025, Company Overview: 'Oman Telecommunications Group holds the largest single stake in the "
                 "Company, with an indirect ownership of 21.9%. This is followed by the Kuwait Investment Authority, which holds a direct "
                 "stake of 15.9%. The Public Institution for Social Security holds an indirect stake of 6.0%, while Al-Sharq Holding Co. "
                 "holds an indirect stake of 5.05%' (verified)")
OMANTEL_STATE = ("Omantel consolidated financial statements 2025 (note 1): 'The Company is ultimately controlled by the Government of "
                 "Sultanate of Oman through Oman Investment Authority' (verified in census01)")
OMANTEL_OWNER = ('Oman Investment Authority (51% of Omantel through its wholly owned United International Telecommunications Investment '
                 'and Projects LLC; Omantel 2025 financial statements, as coded for census01 Omantel)')
ZAIN_GOV_NOTE = ("Not coded: Al-Sharq Holding Co. (5.05% of Zain Group, indirect), not identified as a state entity. The Public "
                 "Institution for Social Security (6.0%, indirect) is coded since the 2026-12-09 follow-up retrofit (pension rule: both). "
                 "Zain board seats not checked (zain.com annual-report pages are behind a JavaScript challenge)")
# Follow-up retrofit 2026-12-09: PIFSS pension rule sources
PIFSS_JOURNEY = 'https://www.pifss.gov.kw/sites/En/pages/abouttaminat/ourjourney.aspx'
PIFSS_BOARD = 'https://www.pifss.gov.kw/sites/En/Pages/AboutTaminat/BoardDirectors.aspx'
EWHC_PIFSS = 'https://caselaw.nationalarchives.gov.uk/ewhc/comm/2026/2847'
PIFSS_NOTE = ("Pension rule (both), follow-up retrofit 2026-12-09: PIFSS 'Our Journey': 'The first Social Security Law was issued in the "
              "State of Kuwait in 1976 ... by Law No. (61) of 1976. The Public Institution for Social Security was established to "
              "undertake the implementation of the system'; 1977: 'Application of insurance against old-age, disability, sickness and "
              "death for civilians employed in the public sector as well as the private and oil sectors' (verified). Board: PIFSS board "
              "page lists 'Minister of State for Economic Affairs and Investment and the Chairman of the Board' and members "
              "'representing the Ministry of Defense', 'Ministry of Interior', 'Ministry of Social Affairs and Labour', 'Civil Service "
              "Commission' (verified, " + PIFSS_BOARD + "); [2026] EWHC 2847 (Comm) para 740: Article 5 of the Social Security Law "
              "provides a board 'under the chairmanship of the Minister of Finance', with representatives 'nominated by the "
              "organisations/departments and the MoF' and 'three experts nominated by the MoF and appointed by Emiri decree' "
              "(verified, " + EWHC_PIFSS + ")")


def zain_gov(chain, parent_pct=None, direct=False):
    basis = 'direct' if direct else 'via_parent'
    ch = '' if direct else chain
    pp = None if direct else parent_pct
    return [G('Oman', 'Oman Telecommunications Company SAOG (Omantel)', 'state_owned_company', 21.9,
              'Mobile Telecommunications Company K.S.C.P. (Zain Group)', basis, '2025-12-31', ZAIN_SR25,
              ZAIN_SH_QUOTE + ". The holding is 'indirect' (through Omantel's holding vehicle; the vehicle's percentage is not stated). "
              + OMANTEL_STATE, link_url=OMANTEL_FS25, chain=ch, parent_pct=pp,
              owner_body=OMANTEL_OWNER, owner_body_url=OMANTEL_FS25),
            G('Kuwait', 'Kuwait Investment Authority', 'sovereign_wealth_fund', 15.9, 'Mobile Telecommunications Company K.S.C.P. (Zain Group)',
              basis, '2025-12-31', ZAIN_SR25, ZAIN_SH_QUOTE + '. KIA is on data/state_holders.csv; the report does not describe it',
              link='reference_list', chain=ch, parent_pct=pp),
            G('Kuwait', 'Public Institution for Social Security (PIFSS)', 'pension_fund', 6.0,
              'Mobile Telecommunications Company K.S.C.P. (Zain Group)', basis, '2025-12-31', ZAIN_SR25,
              ZAIN_SH_QUOTE + ". The holding is 'indirect' (vehicle not named). " + PIFSS_NOTE,
              pension_rule='both', link_url=PIFSS_JOURNEY, chain=ch, parent_pct=pp)]


# ------------------------------------------------------------------ Qatar
CRA_Q1_2024 = 'https://www.cra.gov.qa/-/media/System/8/9/E/3/89E36BFB598F503C8EA9F943246963BC/Quarterly-Report-No-1-2024-EN.ashx'
QA_NOTE = ("computed from the CRA (Communications Regulatory Authority) Telecommunications Market Report - Qatar, Quarterly Report No. "
           "1/2024, p.15 'Active mobile broadband subscriptions (million)' by service provider, Q1/24: Ooredoo Qatar 2.6, Vodafone Qatar "
           "2.1, total 4.7 (mobile broadband subscriptions incl. voice & data and broadband-only, excluding voice-only and M2M). Values "
           "printed to 0.1m, so the share is accurate to about +/-1 point. No later CRA quarterly report found; the CRA gives no "
           "percentages itself")
OQ_RCR_2018 = 'https://www.rcrwireless.com/20180611/5g/ooredoo-launches-5g-home-broadband-devices-qatar-tag23'
OQ_CORP_5G = ('https://www.ooredoo.qa/web/en/press-release/corporate-customers-with-5g-compatible-devices-to-be-able-to-experience-power'
              '-of-5g/')
OQ_HTC = 'https://ooredoo.qa/web/en/press-release/personal-new-htc5g-hub'
OQ_ERIC25 = 'https://www.ooredoo.qa/web/en/press-release/ooredoo-selects-ericsson-to-elevate-connectivity-across-qatar-with-advanced-5g-features/'
OQ_ERIC19 = 'https://telecomlead.com/mwc/ericsson-signs-5g-network-deal-with-ooredoo-qatar-89270'
OQ_NOKIA_CORE20 = 'https://www.nokia.com/newsroom/ooredoo-qatars-5g-commercial-services-go-live-with-nokia-cloud-native-5g-core-network/'
OQ_NOKIA_CORE25 = ('https://www.nokia.com/newsroom/ooredoo-qatar-taps-nokia-5g-standalone-core-to-deliver-advanced-network-services-'
                   'and-generate-new-revenue-streams/')
VQ_AR25 = 'https://www.vodafone.qa/en/investor-relations/media/document/1551520003328/vfqs-annual-report-2025-(en).pdf'
VQ_FS25 = ('https://www.vodafone.qa/en/investor-relations/media/document/1551519774594/vfqs-consolidated-financial-statements-31-dec-25-'
           '(en).pdf')
VQ_MAJOR = 'https://www.vodafone.qa/en/investor-relations/shareholder-structure/major-shareholders'
VQ_HOMES = 'https://www.vodafone.qa/en/investor-relations/news/vodafone-makes-5g-available-in-homes-of-qatar'
VQ_ALL = 'https://www.vodafone.qa/en/about-us/media/press-release/vodafone-qatar-makes-5G-available-for-all-customers'
VQ_HUAWEI = ('https://www.vodafone.qa/en/investor-relations/news/vodafone-qatar-continues-investing-in-its-wireless-network-through-a-'
             'strategic-partnership-with-huawei')
VQ_NOKIA = ('https://www.nokia.com/newsroom/vodafone-qatar-selects-nokia-in-major-network-modernization-deal-to-drive-expanded-5g-'
            'coverage-reliability-and-services/')
# ------------------------------------------------------------------ Kuwait
OKW_AR22 = 'https://ooredoo.com.kw/assets/portal/Frontend/Reports/Annual_report_English.pdf'
OKW_LAUNCH = 'https://www.telecompaper.com/news/ooredoo-kuwait-launches-5g-commercial-broadband-services--1297644'
OKW_HUAWEI_MS = 'https://technicalreviewmiddleeast.com/it/communication/huawei-to-provide-ict-transformation-for-ooredoo-kuwait'
OOREDOO_HUAWEI20 = 'https://www.rcrwireless.com/20200309/5g/huawei-boost-ooredoo-5g-operations-four-markets'
OOREDOO_HUAWEI20_TP = 'https://www.telecompaper.com/news/ooredoo-group-selects-huawei-for-5g-network-in-5-countries--1329496'
ZKW_OBG = ('https://oxfordbusinessgroup.com/reports/kuwait/2019-report/economy/come-on-line-investment-in-next-generation-technology-has-'
           'been-improving-communication-speed-and-capacity')
ZKW_TELECOMTV = 'https://www.telecomtv.com/content/5g/zain-first-operator-to-offer-5g-technology-in-kuwait-and-gcc-35295'
ZKW_ARABTIMES = 'https://www.arabtimesonline.com/news/zains-5g-network-set-to-go-live-across-strategic-sites-in-kuwait/'
ZKW_DEVTEL_HUAWEI = ('https://developingtelecoms.com/telecom-business/operator-news/12122-zain-kuwait-and-huawei-sign-mou-to-advance-5g-'
                     'infrastructure.html')
# ------------------------------------------------------------------ Oman
OOM_Q4_2024 = 'https://www.ooredoo.om/wp-content/uploads/2024/12/Ooredoo_Oman_Q4_2024_conference_call_Presentation_Final.pdf'
OOM_FS25 = 'https://www.ooredoo.om/wp-content/uploads/annualreport/Ooredoo_FS_English_2025.pdf'
OOM_5GHOME = 'https://www.ooredoo.om/en/press-release/a-new-digital-age-is-here-with-ooredoo-5g-home-internet/'
OOM_HUAWEI_MS = 'https://developingtelecoms.com/telecom-technology/oss-service-management/11991-ooredoo-oman-taps-huawei-for-managed-services.html'
VOM_DECREE = 'https://www.vodafone.om/royal-decree-license-vodafone'
VOM_TPAPER = 'https://www.telecompaper.com/news/vodafone-oman-starts-services-as-third-mobile-operator-in-country--1409393'
VOM_OBS_ERIC = 'https://www.omanobserver.om/article/1107467/business/vodafone-omans-new-5g-network-to-be-powered-by-ericsson'
VOM_DEVTEL_ERIC = 'https://developingtelecoms.com/telecom-technology/wireless-networks/12009-vodafone-oman-selects-ericsson-as-core-network-supplier.html'
VOM_OBS_FUNDS = 'https://www.omanobserver.om/article/1107469/business/omans-third-telecom-operator-gears-up-for-launch'
VOM_ZAWYA = 'https://www.zawya.com/en/economy/gcc/vodafone-oman-hits-17-share-as-growth-accelerates-349551'
# ------------------------------------------------------------------ Maldives
OMV_AR25 = 'https://storage.googleapis.com/informinvestor.cmda.gov.mv/Z3qlZywX/cvauaoxp.pdf'
OMV_EDITION = 'https://edition.mv/news/21081'
MPAO_ACT = ('https://storage.googleapis.com/prod-storage/strapi/Translation_of_Consolidated_Version_2_of_Pension_Actf_3d700e555b/'
            'Translation_of_Consolidated_Version_2_of_Pension_Actf_3d700e555b.pdf')
# ------------------------------------------------------------------ Algeria / Tunisia
ARPCE_Q4_2025 = 'https://www.arpce.dz/en/file/z7m9w7'
OAL_TAFN = 'https://techafricanews.com/2025/12/05/ooredoo-algeria-and-zte-launch-landmark-5g-commercial-service-in-algiers/'
OAL_SAMENA = 'https://www.samenacouncil.org/samena_daily_news?news=109272'
OAL_NOKIA = 'https://www.nokia.com/asset/i/210530/'
OOREDOO_NOKIA23 = ('https://www.zawya.com/en/press-release/companies-news/nokia-selected-by-ooredoo-group-to-deploy-5g-ready-network-'
                   'in-algeria-and-tunisia-579162')
INT_TR1_2026 = 'https://intt.tn/upload/files/TB%20Trimestriel-TR1-2026.pdf'
TN_LAUNCH = 'https://www.telecompaper.com/news/tunisian-operators-launch-5g-services--1527944'
OTN_NOKIA_CORE = 'https://www.nokia.com/newsroom/nokia-prepares-ooredoo-tunisia-for-5g-with-cloud-mobile-core-project/'
# ------------------------------------------------------------------ Bahrain / Saudi Arabia / Jordan
TRA_BH_Q2_26 = ('https://ir-tra-website-prod-01.s3-eu-west-1.amazonaws.com/Media/Documents/Market-indicators/'
                '20261005140548064_wao5nxy0_mbk.pdf')
ZBH_AR25 = 'http://www.bh.zain.com/sites/default/files/ImagesDir/Investor%20Relations/Zain%20Bahrain%20Annual%20Report%202025%20-%20English.pdf'
ZBH_BOURSE19 = ('https://bahrainbourse.com/sysimages/companyannouncement/documents/Zain%205G%20agreement%20with%20Ericsson%20-%20ENG.pdf_'
                '41557.pdf?637090665299305894')
ZBH_DEVTEL20 = 'https://www.developingtelecoms.com/telecom-technology/wireless-networks/9709-zain-brings-commercial-5g-to-bahrain.html'
ZBH_TELETIMES25 = 'https://teletimesinternational.com/2025/ericsson-zain-bahrain-mobile-broadband-network/'
ZSA_AR25 = 'https://sa.zain.com/sites/default/files/media/2026-03/Zain_KSA_AR25_English%20Combined%5B90%5D_13.pdf'
ZSA_RCR19 = 'https://www.rcrwireless.com/20191007/5g/zain-commercial-5g-saudi-arabia'
ZSA_NOKIA19 = 'https://www.nokia.com/newsroom/zain-brings-5g-to-saudi-arabia-with-nokia/'
ZSA_TELETIMES19 = 'https://teletimesinternational.com/2019/zain-5g-digital-life-ksa/'
ZSA_CSR24 = 'https://sa.zain.com/about/wp-content/uploads/2026/06/Corporate-Sustainability-Report-24-ENG_0-1.pdf'
ZJO_PULSE = 'https://www.jordanpulse.com/article/2869'
ZJO_NOKIA = ('https://developingtelecoms.com/telecom-technology/wireless-networks/14831-nokia-to-supply-5g-ran-equipment-and-modernise-4g-'
             'for-zain-jordan.html')

register(
    domains={
        'government': ['cra.gov.qa', 'arpce.dz', 'intt.tn', 'pifss.gov.kw', 'caselaw.nationalarchives.gov.uk'],
        'company': ['ooredoo.com.kw', 'ooredoo.om', 'ooredoo.qa', 'zain.com', 'vodafone.qa', 'vodafone.om', 'ir.omantel.om'],
        'news': ['rcrwireless.com', 'telecomlead.com', 'technicalreviewmiddleeast.com', 'arabtimesonline.com', 'developingtelecoms.com',
                 'omanobserver.om', 'zawya.com', 'edition.mv', 'techafricanews.com', 'teletimesinternational.com', 'jordanpulse.com'],
    },
    overrides={
        # Ooredoo Maldives' annual report 2025, filed with the CMDA and served from the CMDA's Google Cloud bucket
        OMV_AR25: 'company',
        # the Maldives Pension Act (consolidated translation) published by the Maldives Pension Administration Office
        MPAO_ACT: 'government',
        # Zain Bahrain's own announcement, filed on Bahrain Bourse
        ZBH_BOURSE19: 'company',
        # Teletimes piece written by Nokia (vendor writing about its own contract)
        ZSA_TELETIMES19: 'company',
        # the TRA's own quarterly market indicators report, served from its S3 bucket (follow-up retrofit 2026-12-09)
        TRA_BH_Q2_26: 'government',
    },
)

OPERATORS = [
    # ------------------------------------------------------------------ Qatar
    dict(region='Middle East', country='Qatar', operator_name='Ooredoo',
         name_note='Ooredoo Q.P.S.C. (Ooredoo Qatar is the domestic operation of the listed group parent)',
         share=V(55.3, CRA_Q1_2024, QA_NOTE + '; 2.6 / 4.7 = 55.3', 2024),
         subs=V(2600000, CRA_Q1_2024, 'CRA Quarterly Report No. 1/2024 p.15: 2.6 million active mobile broadband subscriptions (rounded '
                'to 0.1m; excludes voice-only and M2M). Ooredoo itself reports 3.0 million Qatar customers in 2025 (annual report)', '2024-Q1'),
         launch=V(2019, OQ_CORP_5G,
                  "Ooredoo Qatar release (2019): 'All Qatarna and Al Nokhba 750 customers with 5G-compatible devices will be able to use "
                  "their local data allowances via Ooredoo's groundbreaking 5G network at no extra charge until 28 January 2020, simply by "
                  "sending an SMS to register by 28 October 2019' (verified); the HTC 5G Hub was sold 'At a retail price of just QR2,499' "
                  "(ooredoo.qa, verified). NOT coded 2018: the 14 May 2018 'live commercial 5G network' had no customer devices; RCR (11 "
                  "Jun 2018): the first 5G home broadband devices 'are currently being tested on Ooredoo's 5G network before distribution' "
                  "(verified). Researcher decision flagged"),
         ran5=[R('Ericsson', 'not_disclosed', OQ_ERIC19,
                 "TelecomLead (MWC, Feb 2019): 'Ooredoo Qatar has selected Ericsson to supply its Ericsson Radio System, 5G New Radio "
                 "solutions, and 10 Gbps microwave solutions to modernize its existing mobile networks across Qatar' (verified). 2025: "
                 "Ericsson chosen 'to supply and deploy the latest Radio Access Network', incl. 'nationwide deployment of a new 5G layer at "
                 "2.3 GHz' (ooredoo.qa, verified). No share wording")],
         ran5_note="Nokia's Feb 2018 framework agreement covered 'AirScale radio platform' collaboration from 2018 (RCR) but no Qatar RAN deployment is stated",
         ran4=[R('Ericsson', 'not_disclosed', OQ_ERIC25,
                 "Ooredoo Qatar (2025): the Ericsson deal 'includes the annual expansion of indoor and outdoor sites, spectrum refarming "
                 "and deployment of newly acquired spectrum for 4G/5G' (verified); the 2019 deal modernised the 'existing mobile networks'")],
         gov=ooredoo_gov('', direct=True),
         gov_note='Ooredoo Q.P.S.C. holds the Qatar licence itself, so the parent holders are coded as direct',
         gov_dropped=OOREDOO_DROPPED,
         core=V('Nokia', OQ_NOKIA_CORE20,
                "Nokia (29 Jul 2020): 'Ooredoo Qatar has launched a Nokia-powered cloud-native core network for commercial 5G services'; "
                "'The new cloud core network supports 5G Non-Standalone (NSA) architecture' (verified). 13 Feb 2025: Ooredoo Qatar selected "
                "Nokia to move to 'a 5G standalone core network' (Nokia 5G voice core, packet core, SDM; verified). The core used at the "
                "2018-2019 launch is not named"),
         first_contract=V('2018-02', OQ_RCR_2018,
                          "RCR (11 Jun 2018): 'In February this year, Ooredoo Group strengthened its framework agreement with Finnish vendor "
                          "Nokia to pave the way for 5G adoption ... Under the terms of the deal, Ooredoo and Nokia will collaborate on 5G "
                          "deployments starting in 2018 in Qatar' (verified). A group framework agreement; Ericsson's 5G deal followed in Feb 2019"),
         vendor_operates=ND('no managed-services operation of the network by an equipment vendor found (Waseela runs DAS; Netcracker runs BSS)')),
    dict(region='Middle East', country='Qatar', operator_name='Vodafone', name_note='Vodafone Qatar P.Q.S.C. (a Vodafone partner, not a Vodafone Group subsidiary)',
         share=V(44.7, CRA_Q1_2024, QA_NOTE + '; 2.1 / 4.7 = 44.7', 2024),
         subs=V(2100000, CRA_Q1_2024, "CRA Quarterly Report No. 1/2024 p.15: 2.1 million active mobile broadband subscriptions (rounded to "
                "0.1m). Vodafone Qatar's annual report 2025: 'serving 2.2 million mobile customers as of 31 December 2025' (verified)", '2024-Q1'),
         launch=V(2019, VQ_HOMES,
                  "Vodafone Qatar (Doha, 23 April 2019): 'it is making 5G technology commercially available with the launch of its latest "
                  "innovation- Vodafone GigaHome' (verified); 25 Aug 2019: 'all Vodafone SIM cards are now 5G-ready' for prepaid and postpaid "
                  "customers with the Huawei Mate 20 X 5G and Xiaomi Mi 5G (verified). The network was switched on in Aug 2018 (no "
                  "commercial offer then)"),
         ran5=[R('Huawei', 'not_disclosed', VQ_HUAWEI,
                 "Vodafone Qatar (29 April 2019): 'Vodafone Qatar and Huawei have entered into a strategic agreement to significantly expand "
                 "and enhance Vodafone Qatar's entire wireless network infrastructure including a largescale 5G technology rollout'; 'Huawei "
                 "will ensure providing its end-to-end 5G solutions in Qatar' (verified). 'Entire' describes the network to be expanded, not "
                 "Huawei's share")],
         ran5_note=("Nokia NOT CODED for RAN: its 2 Jun 2025 deal is a 'nationwide network modernization' covering 'Core modernization, "
                    "expanded 5G capacity, and enhanced broadband', but the release names core, IP/optical and operations software, not "
                    "radio products (verified)"),
         ran4=[R('Huawei', 'not_disclosed', VQ_HUAWEI,
                 "same release: the agreement covers 'Vodafone Qatar's entire wireless network infrastructure' (no generation stated; coded "
                 "to 4G as well because 4G+ is the network being expanded)")],
         gov=[G('Qatar', 'General Retirement & Social Insurance Authority', 'pension_fund', 6.81, 'Vodafone Qatar P.Q.S.C.', 'direct',
                '2026-05-31', VQ_MAJOR,
                "Vodafone Qatar major shareholders 'as at 31 May 2026 holding 5% and above': 'General Retirement and Social Insurance "
                "Authority Government Qatar 287,856,621 6.81%' (verified). At 31 Dec 2025 (annual report 2025, section 14.4): 'Pension Fund "
                "- General Retirement and Social Insurance Authority Government Qatar 303,431,013 7.18%' (verified)")],
         gov_note=("NOT CODED, researcher question: 'Vodafone and Qatar Foundation LLC' 45.00% and 'Qatar Foundation Endowment LLC' 5.00% "
                   "(both category 'Corporation', 31 May 2026). The 2025 statements: 'Vodafone and Qatar Foundation LLC (VFQF) owns 45% ... "
                   "By virtue of agreements entered into by the shareholders of VFQF, the Company is not controlled or consolidated by VFQF "
                   "or any other parties. Hence, there is no parent or ultimate parent' (verified); VFQF's own shareholders are not "
                   "disclosed. Vodafone Group sold its equity stake in 2018 (annual report timeline). The company's shareholder base page "
                   "gives 'Qatar Government' 17.2% of capital in aggregate. Follow-up 2026-12-09: the answer cites the 2025 annual report "
                   "for 45.00% / 5.00% and for Qatar Foundation Endowment LLC being wholly owned by Qatar Foundation for Education, "
                   "Science and Community Development, but found no source on Qatar Foundation's state status; the report could not be "
                   "fetched (error page / over the size limit). Still a researcher question"),
         gov_dropped=["Military Pension Fund - General Retirement Authority 5.26% of Vodafone Qatar (2025-12-31, annual report 2025); not in "
                      "the 31 May 2026 list of holders of 5% and above, so below 5% now; board seat not checked"],
         core=V('Nokia', VQ_NOKIA,
                "Nokia (2 Jun 2025): 'Nokia's multi-cloud core software solutions, including Packet Core, Converged Charging, and Networks "
                "Data Analytics Function ... will bring cloud-native grade automation ... to Vodafone Qatar's multi-access core network' "
                "(verified). The current core modernisation; the 2019 Huawei agreement promised 'end-to-end 5G solutions', so the launch "
                "core may have been Huawei's (not stated)"),
         first_contract=V('2019-04-29', VQ_HUAWEI,
                          "Vodafone Qatar (29 April 2019): strategic agreement with Huawei 'including a largescale 5G technology rollout' "
                          "(verified). Earliest dated 5G vendor agreement found; the 5G network had been switched on in Aug 2018 with no "
                          "vendor named"),
         vendor_operates=V(True, VQ_NOKIA,
                           "Nokia (2 Jun 2025): 'a five-year managed services agreement for core operations' (verified); scope is core "
                           "operations only; end date not stated")),
    # ------------------------------------------------------------------ Kuwait
    dict(region='Middle East', country='Kuwait', operator_name='Ooredoo',
         name_note='National Mobile Telecommunications Company K.S.C.P. (Ooredoo Kuwait)',
         share=V(35.8, OKW_AR22,
                 "Ooredoo Kuwait annual report 2022: 'Ooredoo Kuwait enjoys a 35.8% share of the mobile market in the country, with some "
                 "2.7 million subscribers' (verified). No regulator (CITRA) operator split found; the 2023 and 2024 reports give no "
                 "customer share for Kuwait", 2022),
         subs=V(2700000, OKW_AR22, "same report: 'some 2.7 million subscribers' (rounded; basis not stated)", '2022'),
         launch=V(2019, OKW_LAUNCH,
                  "Telecompaper (20 Jun 2019): 'Ooredoo Kuwait said it has commercially launched 5G service, offering customers faster "
                  "mobile broadband internet' (verified)"),
         ran5=[R('Huawei', 'not_disclosed', OOREDOO_HUAWEI20,
                 "RCR (9 Mar 2020): '5G services have already been launched by Ooredoo in Kuwait in collaboration with Huawei' (verified); "
                 "the element supplied is not stated")],
         ran4=[], ran4_note='no 4G RAN vendor named in a source read',
         gov=ooredoo_gov("Ooredoo Q.P.S.C. group effective shareholding 92.1% of National Mobile Telecommunications Company K.S.C.P. (Ooredoo "
                         "2025 consolidated statements, note 3.2); Ooredoo Kuwait 'is a subsidiary of Ooredoo International Investments "
                         "L.L.C., (\"the Parent Company\"), a subsidiary of Ooredoo Q.P.S.C.' (Ooredoo Kuwait 2024 statements); intermediate "
                         "percentage not stated"),
         gov_note='the other ~7.9% of Ooredoo Kuwait is listed on Boursa Kuwait; no other state holder of 5% or more found',
         gov_dropped=OOREDOO_DROPPED,
         core=ND("the Feb 2024 Ooredoo-Huawei core modernisation covers Kuwait among seven markets (TechAfrica News), but it also lists Qatar, "
                 "whose 5G core is Nokia's, so it does not establish Kuwait's 5G core vendor"),
         first_contract=ND('no dated 5G agreement for Ooredoo Kuwait found; the Huawei group deal (Mar 2020) postdates the June 2019 launch'),
         vendor_operates=V(True, OKW_HUAWEI_MS,
                           "Technical Review Middle East (16 Sep 2015): 'Ooredoo Kuwait and Huawei have announced the signing of an IT and "
                           "network managed services contract'; 'Huawei will provide managed IT and network operations, network performance "
                           "management and service quality improvement' (verified). Whether it is still in force is not stated")),
    dict(region='Middle East', country='Kuwait', operator_name='Zain', name_note='Mobile Telecommunications Company K.S.C.P. (Zain Group; Zain Kuwait is its domestic operation)',
         share=ND("no regulator split found. Zain's annual report 2025 (zain.com) gives Zain Kuwait 2.6 million customers and a 33% share per "
                  "the search, but zain.com's report pages sit behind a JavaScript challenge and could not be read (again on "
                  "2026-12-09). Count in subs"),
         subs=V(2600000, ZAIN_SR25_CUST, "Zain Sustainability Report 2025, 'Customer Base': Kuwait 'Active Customers (M)' 2.6 at "
                "December 31, 2025 (2.6 at December 31, 2024), 5% of the group's 50.9 million (verified; active customers, mobile "
                "not separated). Follow-up retrofit 2026-12-09", '2025-12-31'),
         launch=V(2019, ZKW_OBG,
                  "Oxford Business Group, Kuwait 2019 report: 'In June 2019 Zain Kuwait launched the country's first fully integrated 5G "
                  "mobile internet service' (verified). TelecomTV (28 May 2019): network 'fully ready for the commercial launch' (verified)"),
         ran5=[], ran5_note=("no 5G RAN supplier named: the Huawei MoU (Oct 2021) is to 'advance its 5G infrastructure' and explore SA "
                             "(Developing Telecoms, verified), not a supply contract; Rakuten Symphony's 2025 Open RAN MoU (Mobile World "
                             "Live) could not be read"),
         ran4=[], ran4_note="an ITP report of a Huawei SingleRAN LTE 1800 network with 'national coverage' could not be read (page did not load)",
         gov=zain_gov('', direct=True),
         gov_note=("Zain Group itself operates in Kuwait, so the group's holders are coded as direct. " + ZAIN_GOV_NOTE),
         gov_dropped=[],
         core=ND("no 5G core vendor named; Rakuten's 2025 announcement says Zain provides its own 'existing 5G SA core' (search, not read)"),
         first_contract=V('2018-10', ZKW_ARABTIMES,
                          "Arab Times (3 Dec 2018): 'This announcement follows the MoU signed during twoday strategy summit held in Shanghai in "
                          "October 2018 between Zain and Huawei whereby the two companies discussed and assessed the expected business cases "
                          "for 5G in the region' (verified). A group-level MoU; exact day not stated"),
         vendor_operates=ND('no managed-services operation by an equipment vendor found')),
    # ------------------------------------------------------------------ Oman
    dict(region='Middle East', country='Oman', operator_name='Ooredoo', name_note='Omani Qatari Telecommunications Company S.A.O.G. (Ooredoo Oman)',
         share=V(33.4, OOM_Q4_2024,
                 "Ooredoo Oman Q4 2024 conference-call presentation: 'Our mobile customer market share stood at 33.4% as of December 2024' "
                 "(verified). The TRA annual report 2025 gives national totals only (census01); no newer operator figure found", 2024),
         launch=V(2020, OOM_5GHOME,
                  "Ooredoo Oman (4 May 2020): 'Ooredoo Oman launches its highly anticipated 5G Home Internet plans. At just OMR 28 per month "
                  "...'; customers in Muscat, Barka, Sohar, Salalah, Al Buraimi and Nizwa (verified). Fixed wireless, coded as for e& and "
                  "Omantel; 5G for mobile handsets came in 2021 (search)"),
         ran5=[R('Huawei', 'not_disclosed', OOREDOO_HUAWEI20,
                 "RCR (9 Mar 2020): Ooredoo Group 'has selected Huawei to make its network fully 5G-enabled in Oman, Indonesia, Tunisia and "
                 "Maldives over the next five years'; 'Huawei will deploy its 5G SingleRAN radio solution with advanced massive MIMO "
                 "technology' (verified). No share wording")],
         ran5_note="Ericsson's 2021 five-year agreement 'to develop its 5G platform' (Developing Telecoms, per the search) was not found on the page read",
         ran4=[], ran4_note='no 4G RAN vendor named in a source read (a LinkedIn profile names Huawei for 2G/3G/4G; not cited)',
         gov=ooredoo_gov("Ooredoo Q.P.S.C. group effective shareholding 55% of Omani Qatari Telecommunications Company S.A.O.G. (Ooredoo 2025 "
                         "consolidated statements); held through Seyoula International Investment W.L.L. (Doha), 358,019,310 shares, 55% "
                         "(Ooredoo Oman 2025 statements, major shareholders of 10% or more; 'The Company is a subsidiary of Seyoula "
                         "International Investment W.L.L ... The ultimate parent of the Company is Ooredoo Q.P.S.C.'); Ooredoo's percentage "
                         "of Seyoula not stated. Ooredoo Oman's 2025 governance report: 'Ooredoo Group is the only shareholder that holds "
                         "more than 10% of the Company's issued shares'"),
         gov_note=("NOT CODED: the Social Protection Fund (8.976%) and the Oman Investment Authority (7.169%) appear only on an aggregator "
                   "(Mubasher, per the search); Ooredoo Oman's report names holders above 10% only (Omanis held 40.03% at Dec 2025). Board: "
                   "Dr. Faisal Al Farsi is 'currently the CEO of the Social Protection Fund' and Shabib Al Darmaki 'previously held the "
                   "position of Director-General of the Civil Service Employees' Pension Fund' (2025 governance report, verified), but "
                   "neither is described as a shareholder representative. Follow-up 2026-12-09: the answer found no holder of 5% or more "
                   "other than Seyoula; the 2025 statements list only holders of 10% or more, so the two stakes remain unconfirmed"),
         gov_dropped=OOREDOO_DROPPED,
         core=V('Huawei', OOREDOO_HUAWEI20,
                "same RCR report: the deal covers '5G cloud core solution with a convergent platform' for the five markets incl. Oman "
                "(verified); the Feb 2024 Huawei agreement modernises Ooredoo Oman's core for 5G/5.5G (TechAfrica News, verified)"),
         first_contract=V('2020-03-09', OOREDOO_HUAWEI20,
                          "RCR (9 Mar 2020): Ooredoo Group selected Huawei for 5G in Oman (verified). Earliest dated 5G vendor agreement "
                          "covering Oman found"),
         vendor_operates=V(True, OOM_HUAWEI_MS,
                           "Developing Telecoms (29 Sep 2021): 'Ooredoo Oman has signed a new ICT and managed services agreement with "
                           "Huawei which will come into effect on 1st January 2022'; the three-year contract 'will see Huawei provide Ooredoo "
                           "with network performance management services as well as operations and maintenance'; 'Our partnership, which "
                           "began in 2012' (verified)")),
    dict(region='Middle East', country='Oman', operator_name='Vodafone',
         name_note="Oman Future Telecommunications Company SAOC (Vodafone Oman), a Vodafone partner market owned by local shareholders",
         share=ND("no regulator split (TRA annual report 2025: national totals only). Oman Observer via Zawya (8 Apr 2026): 'Vodafone Oman has "
                  "captured around 17 per cent of the Sultanate of Oman's telecom market' (verified; a telecom-market figure, not a mobile "
                  "subscriber share)"),
         launch=V(2022, VOM_TPAPER,
                  "Telecompaper (3 Jan 2022): 'Vodafone Oman announced the launch of its service operations in the country ... initially by "
                  "bringing next-generation 5G network and cloud services' (verified); launch offer of 77GB/777 minutes. The census list's "
                  "'Dec 2021' is not supported by a source read"),
         ran5=[R('Ericsson', 'not_disclosed', VOM_OBS_ERIC,
                 "Oman Observer (29 Sep 2021): 'Vodafone Oman has signed an agreement with global telecom giant Ericsson to deploy, operate "
                 "and maintain a new 4G and 5G core and radio access (RAN) greenfield network'; 'Ericsson to deploy end-to-end products and "
                 "solutions spanning core, radio and transport' (verified). A single greenfield contract and no other vendor found, but no sole-supplier wording, so not_disclosed")],
         ran4=[R('Ericsson', 'not_disclosed', VOM_OBS_ERIC, 'same agreement: the greenfield 4G and 5G RAN (verified)')],
         gov=[], gov_note=("Vodafone Oman: 'The shareholders of the \"Oman Future Telecommunications Company SAOC\" represent Omani "
                           "institutions such as government pensions and investment funds, as well as private investors' (vodafone.om, "
                           "verified); no holder is named and no percentage is given (a closed SAOC). A third-party profile names Oman 70 "
                           "Holding / Itqan Tech Development as promoter (not cited). Follow-up 2026-12-09: Oman Observer (29 Sep 2021): "
                           "'Muscat-based Oman 70 Holding is a primary shareholder in Oman Future Telecommunications (OFT). Private "
                           "investors, including Oman 70 Holding, account for around 45 per cent of OFT's equity, while the balance 55 per "
                           "cent is made up of Omani pension funds' (verified, " + VOM_OBS_FUNDS + "). NOT CODED, researcher question: the "
                           "funds are not named and no fund's own percentage is given, and holders are never summed"),
         gov_dropped=[],
         core=V('Ericsson', VOM_OBS_ERIC,
                "Oman Observer (29 Sep 2021): 'Ericsson will supply a complete core network solution based on Ericsson Cloud Core, NFVI and "
                "Cloud VoLTE' for the 4G and 5G network (verified)"),
         first_contract=V('2021-09-29', VOM_OBS_ERIC, 'the Ericsson agreement, Oman Observer 29 Sep 2021 (verified); no earlier 5G vendor agreement found'),
         vendor_operates=V(True, VOM_DEVTEL_ERIC,
                           "Developing Telecoms (1 Oct 2021): 'The agreement places Ericsson in charge of deploying, running and maintaining "
                           "the networks' (verified); Telecompaper: 'A five-year management services agreement has been signed'")),
    # ------------------------------------------------------------------ Maldives
    dict(region='Asia-Pacific', country='Maldives', operator_name='Ooredoo', name_note='Ooredoo Maldives PLC',
         share=ND("the Communications Authority of Maldives publishes national totals only (839,615 mobile subscriptions, May 2026, per the "
                  "search); no operator split found"),
         subs=V(426000, OMV_AR25, "Ooredoo Maldives annual report 2025: 'reaching over 426,000 subscribers' (verified; 'over', basis not stated)", '2025'),
         launch=V(2020, OMV_EDITION,
                  "Edition.mv (21 Dec 2020): 'Ooredoo commercially launched its 5G services in Maldives on December 20' (verified)"),
         ran5=[R('Huawei', 'not_disclosed', OOREDOO_HUAWEI20_TP,
                 "Telecompaper (9 Mar 2020): Ooredoo Group and Huawei 'strategic partnership to launch 5G networks across five countries - "
                 "Kuwait, Oman, Indonesia, Tunisia and Maldives'; 'Ooredoo will leverage Huawei's 5G SingleRAN radio platform with advanced "
                 "Massive MIMO technology' (verified)")],
         ran5_note="Nokia's Nov 2021 group framework agreement initially included the Maldives (Light Reading, per the search) without a stated deployment",
         ran4=[], ran4_note="Ooredoo Maldives' own 'first LTE network in partnership with Huawei' (2013) page did not show that text when read",
         gov=ooredoo_gov("Ooredoo Q.P.S.C. -> Ooredoo Kuwait (group effective 92.1%) -> Wataniya International FZ-LLC (100%) -> 90.5% of "
                         "Ooredoo Maldives PLC (Ooredoo Maldives annual report 2025); group effective 83.3% (Ooredoo 2025 statements)")
             + [G('Maldives', 'Maldives Pension Administration Office', 'pension_fund', 5.64, 'Ooredoo Maldives PLC', 'direct', '2025-12-31',
                  OMV_AR25,
                  "Ooredoo Maldives annual report 2025: 'Maldives Pension Administration Office 8,333,330 Shares 5.64%' (verified). No "
                  "director appointed by it (all directors appointed by Wataniya International except one by 'General Shareholders'). "
                  "Pension rule (both): the Maldives Pension Act s.2 establishes the 'Maldives Pension Administration Office' to "
                  "administer the pension schemes under the Act, incl. schemes 'funded from the government budget, in order to provide "
                  "pension to employees'; s.8(b): 'Members of the Board of the Pension Office shall be appointed by the President', three "
                  "of them civil servants designated by ministers (consolidated translation, verified)",
                  link_url=MPAO_ACT, pension_rule='both', board_seat='none_found')],
         gov_note='Wataniya International FZ-LLC appoints seven of the eight directors; it is an Ooredoo group company, not separately state-owned',
         gov_dropped=OOREDOO_DROPPED,
         core=V('Huawei', OOREDOO_HUAWEI20_TP,
                "Telecompaper (9 Mar 2020): for the five countries incl. the Maldives, Ooredoo 'will leverage ... the 5G Cloud Core with a "
                "convergent platform' (verified); group-level deal, Maldives deployment not separately confirmed"),
         first_contract=V('2020-03-09', OOREDOO_HUAWEI20_TP, 'the Huawei five-country agreement (verified); earliest dated 5G vendor agreement covering the Maldives found'),
         vendor_operates=ND('no managed-services operation by an equipment vendor found')),
    # ------------------------------------------------------------------ Algeria
    dict(region='Africa', country='Algeria', operator_name='Ooredoo Algeria', name_note='Wataniya Télécom Algérie S.P.A. (Ooredoo Algeria)',
         share=V(26.63, ARPCE_Q4_2025,
                 "computed from ARPCE, Observatory of the Mobile Telephony Market in Algeria - Q4 2025, table 1 'Total base of mobile network "
                 "subscribers by operator': Mobilis 23,610,905; Djezzy 17,809,645; Wataniya Télécom Algérie (Ooredoo) 15,032,964; total "
                 "56,453,514 (GSM, 3G and 4G) (verified); 15,032,964 / 56,453,514 = 26.63", 2025),
         subs=V(15032964, ARPCE_Q4_2025, 'ARPCE Q4 2025, table 1 (GSM, 3G and 4G subscribers)', '2025-Q4'),
         launch=V(2025, OAL_TAFN,
                  "TechAfrica News (5 Dec 2025): 'Ooredoo Algeria (OA), in collaboration with ZTE, has officially launched 5G commercial "
                  "services in Algiers' (verified)"),
         ran5=[R('ZTE', 'not_disclosed', OAL_SAMENA,
                 "SAMENA (ZTE release, Jan 2026): 'ZTE is providing OA with an efficient and high-quality 5G solution. The upcoming deployment "
                 "of 5G dual-band AAUs fully supports the currently commercialized 3.5 GHz band' (verified)")],
         ran4=[R('Nokia', 'some', OOREDOO_NOKIA23,
                 "Nokia via Zawya (1 Mar 2023): selected 'to upgrade its existing radio access networks (RAN), as well as deploy new sites in "
                 "Algeria and Tunisia'; 'Nokia will increase its share in Ooredoo Algeria's network to almost 50 percent' (verified). "
                 "Whole-network share with no generation, coded to 4G only (rule)")],
         ran4_note=("ZTE's March 2023 RAN award for '2G to 4G modernisation' (Ooredoo release, ooredoo.com returned 403) could not be read; "
                    "the 2023 group report's swap of 2,877 RAN sites names no vendor"),
         gov=ooredoo_gov("Ooredoo Q.P.S.C. group effective shareholding 74.4% of Wataniya Telecom Algerie S.P.A. (Ooredoo 2025 statements), "
                         "partly through Ooredoo Kuwait (group effective 92.1%), which itself holds an effective 71% of WTA (Ooredoo Kuwait "
                         "2024 statements)"),
         gov_note='the holders of the remaining ~26% of WTA are not named in any source read; follow-up search',
         gov_dropped=OOREDOO_DROPPED,
         core=V('Nokia', OAL_NOKIA,
                "Nokia case study: 'Ooredoo chose Nokia as a 100% single-vendor networking solution provider that includes: Cloud-native "
                "packet core ... Subscriber Data Management having AUSF and UDM capabilities', 'Building a foundation for 5G standalone "
                "deployments' (verified; undated, pre-launch)"),
         first_contract=ND('no dated 5G contract found; the Nokia (Mar 2023) and ZTE deals are 2G-4G modernisation preparing for 5G'),
         vendor_operates=ND("P.I. Works' nationwide managed service (2022) is RAN optimisation by a software firm, not an equipment vendor; a "
                            "Huawei managed service appears only on a LinkedIn profile (not cited)")),
    # ------------------------------------------------------------------ Tunisia
    dict(region='Africa', country='Tunisia', operator_name='Ooredoo Tunisie', name_note='Ooredoo Tunisie S.A.',
         share=V(44.00, INT_TR1_2026,
                 "computed from INT, Tableau de bord trimestriel TR1-2026, p.10 'Abonnements Téléphonie Mobile' (thousands): Tunisie Télécom "
                 "4,495; Ooredoo Tunisie 6,550; Orange Tunisie 3,799; total 14,887 (same table as census01 Tunisie Telecom; copy in "
                 "data/5g_direct/census01/); 6,550 / 14,887 = 44.00", 2026),
         subs=V(6550000, INT_TR1_2026, 'INT TR1-2026 p.10, thousands in source', '2026-Q1'),
         launch=V(2025, TN_LAUNCH,
                  "Telecompaper (18 Feb 2025): 'Tunisian mobile operators Orange, Ooredoo and Tunisie Telecom all have officially launched "
                  "their respective 5G mobile services after receiving their 5G licenses' (verified)"),
         ran5=[R('Nokia', 'not_disclosed', OOREDOO_NOKIA23,
                 "Nokia via Zawya (1 Mar 2023): 'Nokia will replace the existing radio network for Ooredoo Tunisia, as well as expand the "
                 "network', with AirScale base stations 'supporting multiple generations of radio technology from 2G, 3G and 4G to 5G' and "
                 "massive MIMO, to 'prepare for a launch of 5G services' (verified). The share figure below is whole-network, so not used here")],
         ran5_note="Huawei's 2020 five-country 5G deal included Tunisia (RCR, verified) and a 2023 Huawei 'advanced wireless solutions, including 5G' deal was reported (Connecting Africa, not readable); not coded",
         ran4=[R('Nokia', 'some', OOREDOO_NOKIA23,
                 "same release: 'Nokia will increase its share ... in Ooredoo Tunisia's network to around 40 percent' (verified); "
                 "whole-network share, coded to 4G only (rule)")],
         ran4_note="ZTE says it supplied RAN in 'Tunis' for the group (Dec 2021, per the search; not read)",
         gov=ooredoo_gov("Ooredoo Q.P.S.C. group effective shareholding 84.1% of Ooredoo Tunisie S.A. (Ooredoo 2025 statements), through "
                         "Ooredoo Tunisia Holdings Ltd. (92.1%) and Ooredoo Kuwait (group effective 92.1%, itself holding an effective 75% "
                         "of Ooredoo Tunisie per its 2024 statements)"),
         gov_note=('the holders of the remaining ~16% of Ooredoo Tunisie are not named in any source read (a Tunisian state interest from '
                   'the post-2011 confiscations is possible but unverified); follow-up search'),
         gov_dropped=OOREDOO_DROPPED,
         core=ND("conflicting: Nokia (30 Oct 2019) said 'Nokia's AirGile cloud-native core will enable Ooredoo Tunisia's transition to 5G' "
                 "(verified), while the Mar 2020 Huawei deal covered '5G cloud core' for Tunisia (RCR, verified); which core carries 5G since "
                 "the Feb 2025 launch is not stated"),
         first_contract=V('2019-10-30', OTN_NOKIA_CORE,
                          "Nokia (30 Oct 2019): 'Nokia prepares Ooredoo Tunisia for 5G with cloud mobile core project' (verified); earliest "
                          "dated 5G-related vendor agreement found"),
         vendor_operates=ND('no managed-services operation by an equipment vendor found')),
    # ------------------------------------------------------------------ Bahrain
    dict(region='Middle East', country='Bahrain', operator_name='Zain', name_note='Zain Bahrain B.S.C.',
         share=V(29.3, TRA_BH_Q2_26,
                 "TRA (Telecommunications Regulatory Authority, Bahrain), Quarterly Market Indicators Report Q2 2026, p.7 'Total Mobile "
                 "Market share': Q2 2026 Zain 29.3%, Batelco 38.3%, STC 32.4% (Q1 2026: 29.2 / 38.7 / 32.1); 2,312,393 mobile "
                 "subscriptions at end Q2 2026 (p.6) (verified; read from the chart labels). Follow-up retrofit 2026-12-09", 2026),
         launch=V(2020, ZBH_DEVTEL20,
                  "Developing Telecoms (30 Jun 2020): 'Zain Bahrain has launched commercial 5G using equipment from Ericsson'; 'The commercial "
                  "launch in Bahrain follows the launch of 5G services in Zain Kuwait and Zain Saudi Arabia during 2019' (verified)"),
         ran5=[R('Ericsson', 'not_disclosed', ZBH_BOURSE19,
                 "Zain Bahrain (10 Nov 2019, Bahrain Bourse filing): Zain 'have selected Ericsson's ... 5G portfolio to deploy a 5G radio "
                 "network in the Kingdom of Bahrain'; Ericsson 'will provide Zain Bahrain with 3GPP standards-based 5G New Radio (NR) hardware "
                 "and software ... including Massive MIMO solutions as well as the Ericsson Packet Core' (verified). Zain Bahrain 2025 report: "
                 "'long-standing partnership with Ericsson' to 'expand and modernize the Company's 4G and 5G networks' (verified)")],
         ran4=[R('Ericsson', 'not_disclosed', ZBH_AR25,
                 "Zain Bahrain annual report 2025: Ericsson agreements 'to expand and modernize the Company's 4G and 5G networks', leveraging "
                 "'Ericsson's energy-efficient Radio Access Network technologies' (verified)")],
         gov=zain_gov("Mobile Telecommunications Company K.S.C.P. (Zain Group) 64.38% of Zain Bahrain B.S.C. (Zain Bahrain annual report 2025, "
                      "236,935,155 shares; the report names Oman Telecommunications Company SAOG as 'Ultimate Parent Company'). Zain's "
                      "sustainability report gives 65.11%", parent_pct=64.38),
         gov_note=("NOT CODED: Gulf International Bank B.S.C. (c) 6.54% direct (24,085,097 shares, Zain Bahrain annual report 2025): GIB's "
                   "own pages, which per the search say it is owned by GCC governments with Saudi Arabia's PIF as principal shareholder "
                   "(97.2%), returned 403, so the state link is unverified (follow-up). " + ZAIN_GOV_NOTE),
         gov_dropped=['Social Insurance Organisation (Pension) - Civil 2.04% of Zain Bahrain (2025-12-31; board seat not checked)',
                      'Social Insurance Organisation (Pension) - Military 2.04% of Zain Bahrain (2025-12-31; board seat not checked)',
                      'Minors Estate Directorate 0.65% of Zain Bahrain (2025-12-31)',
                      'Beit Alquran 0.01% of Zain Bahrain (2025-12-31)'],
         core=V('Ericsson', ZBH_BOURSE19,
                "the Nov 2019 5G agreement includes 'the Ericsson Packet Core' (verified); 2025: 'the deployment of Ericsson's cloud-native "
                "Evolved Packet Core' (annual report 2025), 'part of Ericsson's dual-mode 5G Core solution' (Teletimes, verified)"),
         first_contract=V('2019-11-07', ZBH_BOURSE19,
                          "Zain Bahrain (10 Nov 2019): 'The new multi-year agreement was signed ... on Thursday, 7th November' (verified)"),
         vendor_operates=V(True, ZBH_TELETIMES25,
                           "Teletimes (5 Mar 2025): the agreement 'will also extend their Managed Services collaboration for an additional "
                           "three years'; 'As part of the extended Managed Services contract, Ericsson will continue to use data-driven "
                           "methodologies' (verified); start date of the original contract not stated")),
    # ------------------------------------------------------------------ Saudi Arabia
    dict(region='Middle East', country='Saudi Arabia', operator_name='Zain', name_note='Mobile Telecommunications Company Saudi Arabia (Zain KSA)',
         share=ND("no operator split from the CST; the Zain KSA annual report 2025 gives the market total (68.2m mobile subscribers, 'Source: "
                  "CST') and its own base separately, and the two are not combined (Prof. Shen, 2026-12-08)"),
         subs=V(8100000, ZSA_AR25, "Zain KSA annual report 2025: 'Zain KSA's subscriber base comprised 8.1 million subscribers in 2025 compared "
                "to 9.3 million the prior year' (verified; basis not stated)", '2025'),
         launch=V(2019, ZSA_RCR19,
                  "RCR Wireless (7 Oct 2019): 'Zain has launched commercial 5G operations in Saudi Arabia'; 'The 5G service will provide "
                  "prepaid and post-paid customers with high-speed internet connectivity' (verified); Nokia: launched 5 Oct 2019"),
         ran5=[R('Nokia', 'not_disclosed', ZSA_NOKIA19,
                 "Nokia (27 Jun 2019): Zain KSA's 'roll out of its 5G network using Nokia's end-to-end portfolio. Under a three-year deal, "
                 "thousands of 5G sites are being deployed'; 'This contract, which includes 5G RAN, backhaul, security and services' (verified)")],
         ran5_note=("Huawei not coded: Zain KSA's 2024 sustainability report says 'we partnered with leading global and local organizations "
                    "Huawei and Nokia to deploy energy-efficient 5G infrastructure' (verified), which does not say Huawei supplies RAN"),
         ran4=[], ran4_note='no 4G RAN vendor named in a source read',
         gov=zain_gov("Mobile Telecommunications Company K.S.C.P. (Zain Group) 37.045% of Zain KSA (332,935,919 shares at 31 Dec 2025, the only "
                      "holder of 5% or more; Zain KSA annual report 2025); Zain KSA's statements name Oman Telecommunications Company SAOG "
                      "as Zain Group's ultimate parent", parent_pct=37.045),
         gov_note=('no Saudi state holder of 5% or more in Zain KSA (annual report 2025 shareholder table). ' + ZAIN_GOV_NOTE),
         gov_dropped=[],
         core=ND('no 5G core or NSA EPC vendor named; the Nokia contract covers RAN, backhaul, security and services'),
         first_contract=V('2017', ZSA_TELETIMES19,
                          "Nokia, in Teletimes (5 Dec 2019): 'Zain and Nokia have been working together on 5G in KSA since we signed a "
                          "Memorandum of understanding back in 2017. In June 2019, we firmed up the relationship with a three-year, "
                          "end-to-end contract' (verified); exact date of the MoU not stated"),
         vendor_operates=ND("Nokia's 2019 deal includes turnkey services, not network operation; Netcracker's 2023 managed services cover its BSS/OSS software")),
    # ------------------------------------------------------------------ Jordan
    dict(region='Middle East', country='Jordan', operator_name='Zain Jordan', name_note='Jordan Mobile Telecommunications Services Co. (JMTS, Zain Jordan)',
         share=ND("the TRC publishes national totals (8.48m mobile subscriptions, Q3 2025, per the search); the only operator-level TRC figures "
                  "found are unnamed Q1 2019 counts; no current split"),
         launch=V(2023, ZJO_PULSE,
                  "Jordan Pulse (6 Dec 2023): 'Zain Jordan announced the official start of the fifth generation (5G) network ... and offered "
                  "the service commercially to its customers and subscribers' (verified)"),
         ran5=[R('Nokia', 'not_disclosed', ZJO_NOKIA,
                 "Developing Telecoms (10 Apr 2023): 'Zain Jordan has selected Nokia in a multi-year deal to supply 5G radio access network "
                 "(RAN) equipment throughout the country'; 'the deal, which totals over 3,000 sites nationwide' (verified). 'Throughout the "
                 "country' is coverage, not a stated share")],
         ran4=[R('Nokia', 'not_disclosed', ZJO_NOKIA, "same article: 'In parallel to deploying 5G, Nokia will also modernize Zain's existing 4G infrastructure' (verified)")],
         ran4_note="a contractor's project list names a 'Zain-Huawei LTE Expansion' and a 'Zain-Nokia Swap (2G, 3G, LTE)' (2016-2020); not read, not coded",
         gov=zain_gov("Mobile Telecommunications Company K.S.C.P. (Zain Group) 96.516% of Pella Investment Company -> 'Pella owns 100% of Jordan "
                      "Mobile Telecommunications Services Co. JSC - \"JMTS\"' (Zain Sustainability Report 2025)"),
         gov_note=ZAIN_GOV_NOTE,
         gov_dropped=[],
         core=ND("Nokia was reportedly selected for Zain Jordan's 5G core (DatacenterDynamics, per the search; host refuses our fetches)"),
         first_contract=V('2023-04-10', ZJO_NOKIA, 'date of the Nokia 5G RAN deal report (Developing Telecoms, verified); signing date not stated; earliest 5G vendor agreement found'),
         vendor_operates=ND('no managed-services operation by an equipment vendor found')),
]
