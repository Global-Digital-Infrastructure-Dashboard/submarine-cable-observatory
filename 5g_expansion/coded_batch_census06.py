"""Researcher coding of second-half census batch census06 (stc in Saudi Arabia, Kuwait and Bahrain; e& Egypt and Mobily; Yettel
Serbia; Maroc Telecom and its subsidiaries Moov Africa Benin and Gabon Telecom; Batelco and its subsidiaries Dhiraagu and Umniah;
12 operators), coded in-session on 2026-12-08 from the cached Stage 3 searches (cen|share, cen|ran, cen|core, cen|gov keys in
data/5g_expansion_searches.jsonl) under Prof. Shen's schema (schema.py) and the Stage 3 brief (stage3_coding_brief.md). Values come
only from the cited page, read at coding time; anything a page didn't state is not_disclosed. The per-fact log is
5g_expansion/verify_2026-12-08_census06.csv (copies of the fetched PDFs and their text in data/5g_direct/census06/).
Not cited at all: Wikipedia, personal LinkedIn profiles, PowerTec, MarketScreener, Mubasher, Simply Wall St, Investing.com,
allAfrica, Opensignal (refuses fetches) and market-research sellers (Ken Research, Mordor, IndexBox).

Batch notes:
- Shared parents. e& (Emirates Telecommunications Group Company PJSC) is coded as in the earlier e&-held rows (Vodafone,
  Yettel Hungary/Bulgaria, O2 Slovakia): one state_owned_company row for e&, whose owner body (EIA 60%, e& 2025 integrated
  report) G() fills from schema.OWNER_BODIES. The Yettel Serbia row reuses core7's e& PPF Telecom Group figure (50% plus one
  share, e& PPF FY2025 accounts). stc (Saudi Telecom Company) is new here: PIF 62% at 31 Dec 2025 (stc annual report 2025,
  PDF p.109, 'the ultimate controlling party'); stc's own row codes PIF directly, and stc Kuwait and stc Bahrain code stc as a
  state_owned_company with PIF as owner body (same pattern as e&). Beyon (Batelco's listed parent) is new: Mumtalakat 36.67%,
  Social Insurance Organization 20.31%, Amber Holding Company 20% (Beyon annual report 2025, governance, 31 Dec 2025).
- NOT CODED, needs follow-up: Bahrain's Social Insurance Organization (20.31% of Beyon, two directors 'appointed by Social
  Insurance Organization'). It is a pension fund not in schema.PENSION_FUNDS, and its own site (sio.gov.bh), the Bahrain
  legislation portal (lloc.gov.bh) and ILO NATLEX all refused our fetches, so the pension rule could not be checked from the
  fund's site or founding law. It is left out of the Batelco, Dhiraagu and Umniah gov rows and listed in each gov_note.
- NOT CODED, unverifiable: stc Kuwait's Public Institution for Social Security (8.9%) and Kuwait Investment Authority (6.0%, with
  a board representative). Both appear only in stc Kuwait's own shareholder file (cws.stc.com.kw, 403 to every fetch) and on
  aggregators. Listed in the stc Kuwait gov_note.
- Shares: regulator figures for Serbia (RATEL Q2 2026), Benin (ARCEP Bénin T1 2026, Moov's share as printed in the regulator's
  chart; the counts are in subs) and Gabon (ARCEP Gabon Q1 2026). Bahrain (TRA Q1 2026) and Morocco (ANRT, Dec 2025) are the
  regulators' figures as reported by Telecom Review and Finances News Hebdo: the TRA's S3 host and anrt.ma did not answer our
  fetches. Saudi Arabia (CST publishes no operator split found), Egypt, Kuwait, Jordan and the Maldives: share not_disclosed,
  with the operator's own count in subs where one was found.
- Launch years: e& Egypt 2025 (e& 2025 report: 'the commercial launch of 5G'); Yettel Serbia 2025 (all three operators
  activated 5G on 3 Dec 2025, European Commission 5G Observatory); Moov Africa Benin 2026 (24 Apr 2026); Gabon Telecom 2026
  (official launch 26 Oct 2026, after GSA's 18 Aug 2026 cutoff; Gabonreview calls it the official launch, not 'commercial').
- Gabon Telecom's other holder: le360 (7 May 2024) says Maroc Telecom acquired 51% at privatisation, 'le reliquat étant détenu
  par l'Etat gabonais'. The 49% is that remainder; no source gives the figure in so many words (flagged).
- Maroc Telecom's 2025 financial report is cited from casabourse.ma, a Moroccan market-information site that republishes the
  company's own regulated filing; iam.ma refuses our fetches (403). Registered as a company document by URL override.
- Kingdom of Morocco (22% of Maroc Telecom) and the Government of Maldives (41.8% of Dhiraagu) are coded government_ministry
  (the holding ministry is not named in the sources read).
- Egyptian National Post Authority (20% of Etisalat Misr): the only source read is Gulf News (last updated 16 Sep 2018), which
  says it is overseen by the Ministry of Communications and Information Technology. Coded as a dated stake, flagged.

Follow-up retrofit, 2026-12-09 (coordinator's Stage 3 follow-up searches, cen|fu-* keys; each value re-read on the primary page,
rows appended to verify_2026-12-08_census06.csv; CODED_AT unchanged). Supersedes the notes above where they differ:
- e& Egypt: the 20% holder is now coded from its own site: Post For Investment (PFI), 'the Investment Holding of Egypt Post',
  says 'PFI owns a 20% stake' in Etisalat Egypt, investment status 'Active' (page undated, read 2026-12-09); replaces the Gulf
  News 2018 row. Owner body: Egypt Post (Egyptian National Post Organization), per PFI's about page.
- Dhiraagu: board_seat = yes for the Government of Maldives from Dhiraagu's Articles of Association (art. 69: five Majority
  Shareholder Directors, three Government Directors 'appointed by the Government', one Public Director; art. 70: the chair is a
  non-executive Government Director while the Government holds 5% or more). The 2025 annual report (soegateway, '452,000
  customers') still refused our fetch, so subs stays empty and share ND.
- Bahrain shares: Batelco and stc Bahrain now use the TRA's own Quarterly Market Indicators Report Q2 2026 (p.7: Batelco 38.3%,
  STC 32.4%, Zain 29.3%), replacing Telecom Review's Q1 2026 figures, so the three Bahrain operators (census05 Zain Bahrain) share
  one regulator table. The TRA's own Q1 2026 bars (38.7 / 32.1 / 29.2) differ slightly from Telecom Review's (38.6 / 32.3 / 29.2).
- Social Insurance Organization (Bahrain): its founding law could now be read (sio.gov.bh, Legislative Decree No. 24 of 1976),
  but it does not settle the pension rule: Article 3 excludes 'Bahraini employees and workers of the Government, appointed to
  established posts' (they fall under the separate pensions law, Law No. 13 of 1975), and Article 8 has a 15-member board 'formed
  by an order of the Prime Minister' with eight members 'representing the Government', three employers and three insured workers.
  The 2008 merger that put the government pension fund under the SIO was not read. Still NOT CODED: researcher question.
- stc Kuwait: still unverifiable (cws.stc.com.kw 403 again). Note the follow-up answer gives KIA 8.9% and PIFSS 6.0% (with a
  PIFSS-designated director from 1 Jul 2025), the reverse of the figures recorded below from the original search; PIFSS would now
  meet the pension rule (both; census05 retrofit), so the stakes only need a readable register.
- Gabon Telecom: unchanged (49% remains the remainder; Maroc Telecom's 2025 report and Moov Africa Gabon's own page state only
  that the State ceded 51%).
"""
from schema import G, ND, R, V, register

RETROFIT_AT = '2026-12-09'   # Prof. Shen's answers of 2026-12-09 (SIO coded under the pension rule)
CODED_AT = '2026-12-08'

# ------------------------------------------------------------------ sources
STC_AR25 = 'https://www.stc.com/content/dam/groupsites/en/pdf/stc2025-annual-report-en.pdf'
STC_TCTV = 'https://www.telecomtv.com/content/news/stc-group-launches-5g-commercial-services-in-saudi-arabia-35561/'
STC_TP_MULTIVENDOR = 'https://www.telecompaper.com/news/stc-completes-global-multi-vendor-integration-on-its-5g-network--1286863'
STC_ERIC_CORE = 'https://www.ericsson.com/en/press-releases/5/2022/stc-partners-with-ericsson-5g-core-and-bss-transformation-for-5g-standalone'
STC_ERIC_MS = 'https://www.ericsson.com/en/press-releases/2021/2/saudi-telecom-company-stc-opts-for-ericsson-operations-engine-managed-services'
STC_RCR = 'https://rcrwireless.com/20191227/business/saudi-carriers-accelerate-deployment-commercial-5g-networks'
VIVA_KW_HUAWEI = 'https://www.zawya.com/en/press-release/viva-announces-nationwide-5g-services-with-huawei-in-2019-qahp34ad'
STC_BH_WINWIN = 'https://www.huawei.com/en/publications/winwin-magazine/36/on-the-road-to-5g-for-all-with-stc-bahrain'
STC_BH_SA = 'https://www.stc.com.bh/media-center/template?id=2673'
BH_TRA_Q1_26 = 'https://www.telecomreview.com/articles/reports-and-coverage/29955-bahrains-data-traffic-surges-to-673-pb-amid-fiber-led-boom/'
MOBILY_AR25 = 'https://ir.mobily.link/2025/pdfs/Mobily%20Annual%20Report%202025%20-%20English.pdf'
MOBILY_AR20 = 'https://ir.mobily.link/2020/assets/img/pdfs/Mobily_AR_2020.pdf'
MOBILY_AR21 = 'https://ir.mobily.link/2021/assets/img/pdfs/mobily_ar21_eng.pdf'
MOBILY_ERIC_MOU = 'https://www.argaam.com/en/article/articledetail/id/450112'
E_AND_AR = 'https://www.eand.com/content/dam/eand/assets/docs/annual-report/2025/eand-integrated-annualreporten.pdf'
EAND_EG_SR24 = 'https://www.etisalat.eg/etisalat/notification/sustainability/assets/img/pdf/e&Egypt2024SustainabilityReport.pdf'
EAND_EG_ERIC_5G = 'https://www.ericsson.com/en/press-releases/5/2024/ericsson-and-e-egypt-partner-to-launch-5g-in-egypt'
EAND_EG_ERIC_CORE = 'https://www.ericsson.com/en/press-releases/5/2025/ericsson-and-e-egypt-sign-four-year-core-network-and-it-modernization-agreement'
EAND_EG_SAMENA_2019 = 'https://www.samenacouncil.org/samena_daily_news?news=72185'
EAND_EG_LAUNCH = 'https://www.samenacouncil.org/samena_daily_news?news=106192'
EG_GULFNEWS = 'https://gulfnews.com/amp/story/technology%2Fegyptian-government-wants-etisalat-to-list-1.1399379'
EAND_PPF = 'https://www.datocms-assets.com/56100/1771365178-fr39_20260217_eand_ppf_telecom_group_fy2025_annual_accounts_public.pdf'
RATEL_Q2_26 = 'https://www.ratel.rs/storage/upload/2026/09/Q2-2026-(1).pdf'
EC_RS_5G = 'https://digital-strategy.ec.europa.eu/en/miscellaneous/serbia-all-three-mobile-operators-launch-5g-services'
IAM_RFA25 = 'https://casabourse.ma/wp-content/uploads/bourse-maroc-reports/maroc-telecom/RFA/IAM_RFA_2025.pdf'
MA_FNH = 'https://fnh.ma/articles/telephone-mobile-maroc-2025-decembre'
MA_TP_LAUNCH = 'https://www.telecompaper.com/news/maroc-telecom-inwi-and-orange-launch-5g-commercial-offers-in-morocco--1553492'
MA_AUJ_4G = 'https://aujourdhui.ma/high-tech/pour-equiper-son-reseau-4g-maroc-telecom-sassocie-aux-meilleurs-fournisseurs-119594'
BJ_ARCEP_T1_26 = 'https://arcep.bj/wp-content/uploads/2026/05/Observatoire-T%C3%A9l%C3%A9phonie-Mobile-T1_2026.pdf'
BJ_ECOFIN = 'https://www.ecofinagency.com/news-digital/2704-55043-moov-africa-benin-enters-5g-race-as-telecom-competition-intensifies'
GA_ARCEP_Q1_26 = 'https://www.arcep.ga/public/uploads/observatoires/mobile/Mobile%202026-1.pdf'
GA_GABONREVIEW = 'https://www.gabonreview.com/gabon-moov-africa-gabon-telecom-lance-la-5g-dans-le-grand-libreville-et-a-port-gentil/'
GA_LE360 = 'https://afrique.le360.ma/economie/maroc-telecom-va-t-il-perdre-sa-filiale-gabonaise_LWRAIHXPXZCZNPSBH2E4OOBX4Y/'
GA_DEVTEL_TRIAL = 'https://developingtelecoms.com/telecom-technology/wireless-networks/8976-5g-trials-underway-in-nigeria-and-gabon.html'
BEYON_AR25 = 'https://beyon.com/wp-content/uploads/2026/03/Beyon_AR2025_English.pdf'
BEYON_AR24 = 'https://beyon.com/wp-content/uploads/2025/05/Beyon_AR2024_English-updated-May-2025.pdf'
BATELCO_TP_LAUNCH = 'https://www.telecompaper.com/news/batelco-launches-commercial-5g-network-in-bahrain--1295384'
BATELCO_DEVTEL = 'https://www.developingtelecoms.com/telecom-technology/wireless-networks/10078-bahrain-s-batelco-claims-5g-first.html'
BATELCO_ERIC_25 = 'https://www.ericsson.com/en/press-releases/5/2025/ericsson-and-batelco-expand-mobile-network-in-bahrain'
BATELCO_ERIC_26 = 'https://www.ericsson.com/en/press-releases/5/2026/batelco-and-ericsson-advance-5g-and-ai-in-bahrain'
BATELCO_TRIAL = ('http://bahrainbourse.com/sysimages/companyannouncement/documents/Batelco%20and%20Ericsson%205G%20Trial%20-%20%20'
                 'English.pdf_30129.pdf')
DHIRAAGU_Q4_25 = 'https://informinvestor.cmda.gov.mv/storage/uploads/eGw1eLwE/f2yj0d76.pdf'
DHIRAAGU_SAMENA = 'https://www.samenacouncil.org/samena_daily_news?news=74684'
UMNIAH_SAMENA = 'https://www.samenacouncil.org/samena_daily_news?news=95441'
UMNIAH_ERIC_25 = 'https://www.ericsson.com/en/press-releases/5/2025/umniah-partners-ericsson-to-boost-jordan-connectivity'
UMNIAH_DEVTEL_23 = 'https://developingtelecoms.com/telecom-business/operator-news/14528-umniah-taps-ericsson-for-5g-launch-in-jordan.html'
# Follow-up retrofit 2026-12-09
PFI_ETISALAT = 'https://pfi.com.eg/investments/etisalat-misr/'
PFI_ABOUT = 'https://pfi.com.eg/about/'
DHIRAAGU_AOA = ('https://www.dhiraagu.com.mv/clients/Dhiraagu_CA2BB809-3A22-485B-A518-DA6B6DE653A5/contentms/img/about-us/investor/2024/'
                '2025%20(2024%20Update%20Jan%2030)/AOA001-compressed.pdf')
SIO_LAW24 = 'https://www.sio.gov.bh/en/law-no-24-of-1976'
TRA_BH_Q2_26 = ('https://ir-tra-website-prod-01.s3-eu-west-1.amazonaws.com/Media/Documents/Market-indicators/'
                '20261005140548064_wao5nxy0_mbk.pdf')
TRA_BH_NOTE = ("TRA (Telecommunications Regulatory Authority, Bahrain), Quarterly Market Indicators Report Q2 2026, p.7 'Total Mobile "
               "Market share': Q2 2026 Zain 29.3%, Batelco 38.3%, STC 32.4% (Q1 2026 bars: 29.2 / 38.7 / 32.1); 2,312,393 mobile "
               "subscriptions at end Q2 2026, p.6 (verified; chart labels). Follow-up retrofit 2026-12-09, replacing Telecom Review's "
               "report of the Q1 2026 results")

register(
    domains={
        'company': ['stc.com', 'stc.com.bh', 'ir.mobily.link', 'eand.com', 'etisalat.eg', 'beyon.com', 'huawei.com', 'ericsson.com',
                    'pfi.com.eg', 'dhiraagu.com.mv'],
        'government': ['ratel.rs', 'arcep.bj', 'arcep.ga', 'digital-strategy.ec.europa.eu', 'sio.gov.bh'],
        'news': ['telecomtv.com', 'telecompaper.com', 'rcrwireless.com', 'zawya.com', 'telecomreview.com', 'argaam.com',
                 'gulfnews.com', 'fnh.ma', 'aujourdhui.ma', 'ecofinagency.com', 'gabonreview.com', 'le360.ma',
                 'developingtelecoms.com'],
        'research_industry_group': ['samenacouncil.org'],
    },
    overrides={
        # e& PPF Telecom Group's own annual accounts on a CDN host (as in core6/core8, which import after this batch)
        EAND_PPF: 'company',
        # Maroc Telecom's own 2025 financial report, republished by casabourse.ma (iam.ma refuses our fetches)
        IAM_RFA25: 'company',
        # Batelco's own press release, filed on Bahrain Bourse
        BATELCO_TRIAL: 'company',
        # Dhiraagu's own Q4 2025 quarterly report, filed with the Capital Market Development Authority
        DHIRAAGU_Q4_25: 'company',
        # VIVA Kuwait's own press release, republished in Zawya's press-release section
        VIVA_KW_HUAWEI: 'company',
        # the TRA's own quarterly market indicators report, served from its S3 bucket (follow-up retrofit 2026-12-09)
        TRA_BH_Q2_26: 'government',
    },
)

# ------------------------------------------------------------------ shared-parent rows
PIF_NOTE = ("stc annual report 2025, note 1 (PDF p.109): 'The Public Investment Fund (\"PIF\") is the ultimate controlling party of "
            "the Company through its ownership of 62% as at 31 December 2025 (2024: 62%)'; ownership chart (PDF p.14): 62% Public "
            "Investment Fund, 38% public float (verified)")
STC_OWNER = ("Public Investment Fund (62% of Saudi Telecom Company and its 'ultimate controlling party', 31 Dec 2025)", STC_AR25)
E_AND_HOLDER = 'Emirates Telecommunications Group Company PJSC (e&)'


def stc_row(pct, pct_of, note, board_seat='not_checked'):
    return G('Saudi Arabia', 'Saudi Telecom Company (stc)', 'state_owned_company', pct, pct_of, 'direct', '2025-12-31', STC_AR25,
             note + '. stc is state-controlled: ' + PIF_NOTE, board_seat=board_seat, owner_body=STC_OWNER[0],
             owner_body_url=STC_OWNER[1])


def maroc_parent_gov(operator, parent_pct):
    chain_ma = f'Maroc Telecom {parent_pct:g}% of {operator} (Maroc Telecom 2025 financial report, consolidation scope, PDF p.40)'
    return [G('Morocco', 'Kingdom of Morocco', 'government_ministry', 22.0, 'Itissalat Al-Maghrib (Maroc Telecom)', 'via_parent',
              '2025-12-31', IAM_RFA25,
              "Maroc Telecom 2025 financial report (PDF p.27): 'At December 31, 2025 ... Etisalat: 53%; Kingdom of Morocco: 22%; "
              "Other: 25%' (verified). Holding ministry not named", parent_pct=parent_pct, chain=chain_ma),
            G('United Arab Emirates', E_AND_HOLDER, 'state_owned_company', 53.0, 'Itissalat Al-Maghrib (Maroc Telecom)', 'via_parent',
              '2025-12-31', E_AND_AR,
              "e& 2025 integrated report, subsidiaries note (PDF p.207): Etisalat Investment North Africa LLC 100%, SPT 100%, Maroc "
              "Telecom 53% (i): 'e& has voting rights of 53% in Maroc Telecom ... including the appointment of a majority of the "
              "Board of Directors' (verified); Maroc Telecom's report gives 'Etisalat: 53%' (PDF p.27)",
              link_url=E_AND_AR, parent_pct=parent_pct,
              chain=('e& 100% -> Etisalat Investment North Africa LLC 100% -> Société de Participation dans les Télécommunications '
                     f'(SPT) 53% -> Maroc Telecom; {chain_ma}'))]


MUMTALAKAT_NOTE = ("Beyon annual report 2025, governance (PDF p.41): 'Mumtalakat Holding Company 609,840,000 36.67% Government "
                   "Local' among shareholders holding 5% or more at 31/12/2025; directors 'Appointed by Mumtalakat' (PDF p.33-35; "
                   "verified). holder_type sovereign_wealth_fund is a researcher classification (Mumtalakat is not on "
                   "data/state_holders.csv); the state link is Beyon's own 'Government' classification")
SIO_NOTE = ("Social Insurance Organization 20.31% of Beyon B.S.C. ('Government Local', two directors 'Appointed by Social Insurance "
            "Organization', Beyon annual report 2025). Coded 2026-12-09 under the pension rule (Prof. Shen's instruction to check it "
            "from the fund's own law): Law No. 3 of 2008 on the SIO (lloc.gov.bh, Arabic, read 2026-12-09), art. 2: the SIO manages the "
            "funds set up under Law No. 13 of 1975 (pensions of government employees), the Social Insurance Law (Decree-Law No. 24 of "
            "1976) and Decree-Law No. 6 of 1991 (defence and security forces), so it is the fund set up by law for public employees and "
            "private-sector workers (law_coverage); its chairman and members are appointed 'by decree ... on the nomination of the Prime "
            "Minister' (gov_appoints_board): both. Earlier note: Decree-Law 24/1976 alone excluded established government employees, "
            "which the 2008 law brought under the SIO. Amber Holding Company 20% of Beyon is classified 'Organization Foreign' and "
            "not identified as state-owned")


def sio_row(chain, parent_pct=None):
    return G('Bahrain', 'Social Insurance Organization (Bahrain)', 'pension_fund', 20.31, 'Beyon B.S.C.',
             'direct' if not chain else 'via_parent', '2025-12-31', BEYON_AR25, SIO_NOTE, board_seat='yes',
             parent_pct=parent_pct, chain=chain)


def mumtalakat_row(chain, parent_pct=None):
    return G('Bahrain', 'Mumtalakat Holding Company B.S.C. (c)', 'sovereign_wealth_fund', 36.67, 'Beyon B.S.C.',
             'direct' if not chain else 'via_parent', '2025-12-31', BEYON_AR25, MUMTALAKAT_NOTE, board_seat='yes',
             parent_pct=parent_pct, chain=chain)


OPERATORS = [
    # ------------------------------------------------------------------ Saudi Arabia: stc
    dict(region='Middle East', country='Saudi Arabia', operator_name='stc', name_note='Saudi Telecom Company (stc), KSA operations',
         share=ND("CST (Communications, Space and Technology Commission) publishes no operator split that we found; stc reports a 72% "
                  "KSA market share by revenue only (annual report 2025, at a glance), not subscriptions. Opensignal's 49.0% is a "
                  "panel-based estimate (not used). Count in subs"),
         subs=V(30000000, STC_AR25,
                "stc annual report 2025, Commercial Unit 'Subscribers at a glance' (PDF p.38): KSA mobile subscribers 30.0 million at "
                "Q4 2025 (prepaid 22.2m, postpaid 6.5m, M2M 1.3m; 28.3m at Q4 2024; figures not audited) (verified); M2M included",
                '2025-Q4'),
         launch=V(2019, STC_TCTV,
                  "TelecomTV (24 Jun 2019): 'STC Group has officially announced the launch of 5G commercial services in Saudi Arabia', "
                  "available to customers in several cities, first phase with home routers sold at stc outlets (verified)"),
         ran5=[R('Ericsson', 'not_disclosed', STC_TP_MULTIVENDOR,
                 "Telecompaper (1 Apr 2019): the deployment blends 'Huawei and Cisco cores' with 'Ericsson and Nokia-supplied Radio Access "
                 "Networks' (verified); RCR Wireless (27 Dec 2019): 'STC is also using Ericsson commercial hardware and solutions'"),
               R('Nokia', 'not_disclosed', STC_TP_MULTIVENDOR,
                 "same Telecompaper item: 'Ericsson and Nokia-supplied Radio Access Networks' (verified); RCR Wireless (27 Dec 2019): 'In "
                 "February 2019, STC and Nokia had signed an agreement to deploy a 5G network using Nokia's end-to-end 5G solutions'")],
         ran5_note=("Huawei NOT CODED for RAN: RCR says stc 'inked a deal with Huawei to collaborate in the field of 5G'; the Dammam "
                    "SuperLink deployment is reported only by Opensignal (refuses fetches). Nokia's own Feb 2019 release returned 403"),
         ran4=[], ran4_note="no 4G/LTE RAN vendor named with a generation in a verified source",
         gov=[G('Saudi Arabia', 'Public Investment Fund', 'sovereign_wealth_fund', 62.0, 'Saudi Telecom Company (stc)', 'direct',
                '2025-12-31', STC_AR25,
                PIF_NOTE + ". Board: the ninth-term board (elected 24 Jul 2024) includes non-executive directors whose current "
                "occupation is a PIF post (e.g. 'PIF, Deputy Governor, Head of MENA Investments', PDF p.92), but the report does not "
                "call them PIF representatives", board_seat='none_found')],
         gov_note=("The Government of Saudi Arabia is not coded separately: the report says the government sold 30% in 2002 and names "
                   "PIF as the controlling holder; 38% public float. GOSI holds no disclosed 5% stake (a director is GOSI's governor)"),
         gov_dropped=[],
         core=V('Ericsson', STC_ERIC_CORE,
                "Ericsson (2 Feb 2022): stc selected 'Ericsson 5G Standalone Core (5GC), Policy and Charging solutions' (cloud-native "
                "packet core, 5G subscriber data management) for 5G SA (verified). The 2019 NSA launch used 'Huawei and Cisco cores' "
                "(Telecompaper, 1 Apr 2019, verified); researcher may prefer the NSA core vendor"),
         first_contract=ND("stc's Huawei 5G collaboration agreement (reported for Feb 2018) and Cisco MoU (Mar 2018) appear only in a "
                           "Saudi Gazette article that returned 402; RCR (verified) mentions the Huawei deal without a date. Nokia's 5G "
                           "deployment deal (Feb 2019) is not shown to be the first"),
         vendor_operates=V(True, STC_ERIC_MS,
                           "Ericsson (11 Feb 2021): stc opts for Ericsson Operations Engine managed services, supporting 'Network "
                           "Operation, IT Operations and Field Support and Maintenance' for stc's networks, 'covering technology "
                           "domains from the core to access, including 5G' (verified); duration not stated")),
    # ------------------------------------------------------------------ Kuwait: stc
    dict(region='Middle East', country='Kuwait', operator_name='stc',
         name_note='Kuwait Telecommunications Company K.S.C.P. (stc Kuwait, formerly VIVA), 51.8% owned by Saudi Telecom Company',
         share=ND("no regulator (CITRA) operator split found; stc Kuwait's own 35% (FY2024 highlights) is unverifiable: cws.stc.com.kw "
                  "refuses every fetch (403). Count in subs"),
         subs=V(2300000, STC_AR25,
                "stc annual report 2025, stc Kuwait page (PDF p.72): 'the number of subscribers reached 2.3 million' in 2025 (verified; "
                "mobile not specified, rounded)", '2025'),
         launch=V(2019, STC_TCTV,
                  "TelecomTV (24 Jun 2019): stc's Saudi launch 'coincides with the launching of the same commercial services a few days "
                  "ago by VIVA Kuwait', the first operator in Kuwait (verified)"),
         ran5=[R('Huawei', 'not_disclosed', VIVA_KW_HUAWEI,
                 "VIVA press release (2019, via Zawya): 'VIVA Kuwait chose Huawei as strategic partner to support its 5G rollout', a "
                 "nationwide network 'with over 1000 5G NR sites' (verified); the sites are not attributed to Huawei")],
         ran5_note="stc group's 2025 report: stc Kuwait 'launched the 5G-Advanced network' in 2025 (vendor not named)",
         ran4=[], ran4_note='no 4G/LTE RAN vendor named in a verified source',
         gov=[stc_row(51.8, 'Kuwait Telecommunications Company (stc Kuwait)',
                      "stc annual report 2025 (PDF p.72): 'As at 31 December 2025, stc group owns a 51.8% stake' in stc Kuwait; "
                      "subsidiaries table (PDF p.120): 51.84% (verified)")],
         gov_note=("NOT CODED, unverifiable: the Public Institution for Social Security (8.9%) and the Kuwait Investment Authority (6.0%, "
                   "with a director representing KIA since Sep 2024) are named only in stc Kuwait's own 2025 shareholder section "
                   "(cws.stc.com.kw, 403) and on aggregators. Follow-up 2026-12-09: cws.stc.com.kw refused again; the follow-up answer "
                   "gives the reverse split (KIA 8.9% with a director since Sep 2024; PIFSS 6.0% with a designated director from 1 Jul "
                   "2025), so the figures are unsettled. PIFSS now meets the pension rule (both; census05 retrofit)"),
         gov_dropped=[],
         core=ND("stc Kuwait's Q4 2023 investor presentation (per the search) mentions a Huawei 5G MoU; cws.stc.com.kw refuses fetches. "
                 "Ericsson's 2022 5G core deal is stc Saudi Arabia's"),
         first_contract=ND('the Huawei MoU has no date in any readable source'),
         vendor_operates=ND('no managed-services operation of the network found')),
    # ------------------------------------------------------------------ Bahrain: stc
    dict(region='Middle East', country='Bahrain', operator_name='stc', name_note='stc Bahrain B.S.C. (c) (formerly VIVA Bahrain), wholly owned by stc',
         share=V(32.4, TRA_BH_Q2_26,
                 TRA_BH_NOTE + ". Previously coded 32.3% (TRA Q1 2026 via Telecom Review, 24 Aug 2026)", 2026),
         launch=V(2019, STC_BH_WINWIN,
                  "Huawei WinWin interview with stc Bahrain's CEO Nezar Banabeela: 'In 2019, we adopted the latest 5G core technologies, "
                  "spectrum sharing between LTE and 5G ... using Huawei's solutions. We thus became the first operator in Bahrain to "
                  "commercially provide a 5G network to its customers' (verified; undated page). TelecomTV (24 Jun 2019) said VIVA "
                  "Bahrain was 'in the process of launching this service commercially soon'"),
         ran5=[R('Huawei', 'not_disclosed', STC_BH_WINWIN,
                 "same interview: 'Following the successful completion of the largest 5G network in partnership with Huawei' (verified); "
                 "stc Bahrain (May 2022): first 5G SA network launched 'in collaboration with' Huawei")],
         ran4=[], ran4_note="Huawei's 2016 triple-beam antenna deployment appears only on PowerTec (aggregator, not cited)",
         gov=[stc_row(100.0, 'stc Bahrain B.S.C. (c)',
                      "stc annual report 2025, subsidiaries table (PDF p.120): 'stc Bahrain BSC (c) ... Kingdom of Bahrain 100% 100%' "
                      "(2025, 2024) (verified)")],
         gov_note='wholly owned by stc; no direct Bahraini state holder',
         gov_dropped=[],
         core=V('Huawei', STC_BH_WINWIN,
                "stc Bahrain's CEO (Huawei WinWin): 'In 2019, we adopted the latest 5G core technologies ... using Huawei's solutions' "
                "(verified); the May 2022 5G SA network was launched with Huawei (stc Bahrain release, verified; it does not say '5G core')"),
         first_contract=ND("no dated 5G agreement between stc Bahrain and a vendor; Ericsson's Feb 2019 reseller deal is with STC Solutions"),
         vendor_operates=ND('no managed-services operation of the network found')),
    # ------------------------------------------------------------------ Egypt: e&
    dict(region='Africa', country='Egypt', operator_name='e&', name_note='Etisalat Misr S.A.E. (e& Egypt), 66.4% owned by e&',
         share=ND("NTRA publishes no operator split that we found; no single source gives e& Egypt's share. Count in subs"),
         subs=V(38000000, EAND_EG_SR24,
                "e& Egypt 2024 Sustainability Report, business review (PDF p.15): 'subscriber base growth of 12% reaching 38.0 million' "
                "(verified; year-end 2024, mobile not separated). The e& 2025 report gives no Egypt count", '2024-12-31'),
         launch=V(2025, E_AND_AR,
                  "e& 2025 integrated report (PDF p.45): 'In Egypt, the commercial launch of 5G delivered significantly higher speeds' "
                  "(verified); SAMENA (24 Jun 2025): e& Egypt 'has officially launched its 5G services' (verified)"),
         ran5=[R('Ericsson', 'not_disclosed', EAND_EG_ERIC_5G,
                 "Ericsson (28 Oct 2024): 'Ericsson will supply its latest energy-efficient 5G portfolio to build the network'; its "
                 "'5G Radio Access Network (5G RAN) portfolio will be deployed with the Ericsson Radio System' for '5G across the "
                 "country' (verified); no sole-supplier wording")],
         ran4=[R('Ericsson', 'not_disclosed', EAND_EG_SAMENA_2019,
                 "SAMENA (27 Feb 2019): Ericsson contracts with Etisalat Misr for 'Ericsson's 5G-ready radio systems' adding capacity in "
                 "Cairo and to expand its 4G capabilities (verified)")],
         ran4_note="Huawei, Nokia and ZTE 4G roles appear only in personal LinkedIn profiles (not cited)",
         gov=[G('United Arab Emirates', E_AND_HOLDER, 'state_owned_company', 66.4, 'Etisalat Misr S.A.E.', 'direct', '2025-12-31', E_AND_AR,
                "e& 2025 integrated report, subsidiaries note (PDF p.207): 'Etisalat Misr S.A.E. Egypt Telecommunications services "
                "66.4%' (2025 and 2024) (verified); e& states the EIA (60%) is ultimately controlled by the UAE Federal Government",
                link_url=E_AND_AR),
              G('Egypt', 'Post For Investment (PFI), investment holding of Egypt Post', 'state_owned_company', 20.0,
                'Etisalat Misr S.A.E.', 'direct', '2026-12-09', PFI_ETISALAT,
                "Post For Investment, 'Etisalat Egypt' page: 'PFI owns a 20% stake with an amount of EGP 4.2bn', 'INVESTMENT START "
                "DATE 2007', 'Investment Status Active' (verified; page undated, as_of is the reading date). PFI about page: 'Post For "
                "Investment (PFI) is the Investment Holding of Egypt Post', mission 'to fully support the Egyptian National Post "
                "Organization (ENPO)' (verified). Earlier sources: Gulf News (last updated 16 Sep 2018) gives the Egyptian National "
                "Post Authority 20%, 'overseen by the Ministry of Communications and Information Technology'; SAMENA (15 Feb 2018) "
                "names 'Al-Bared Investment Company'. Follow-up retrofit 2026-12-09, replacing the Gulf News 2018 row",
                link_url=PFI_ABOUT,
                owner_body=("Egypt Post (Egyptian National Post Organization), PFI's parent; overseen by the Ministry of Communications "
                            "and Information Technology (Gulf News, 2018)"),
                owner_body_url=PFI_ABOUT)],
         gov_note=("the rest of Etisalat Misr (about 14%) is held by smaller UAE and Saudi investors (SAMENA, 2018); none identified as "
                   "state-owned"),
         gov_dropped=[],
         core=ND("Ericsson's four-year core agreement (14 Oct 2025, verified) modernises 'core network' applications (IMS, UDM, SAPC) "
                 "toward '5G readiness' without saying 5G core, 5GC or EPC"),
         first_contract=V('2024-10-28', EAND_EG_ERIC_5G,
                          "Ericsson (28 Oct 2024): partnership with e& Egypt 'to launch 5G in Egypt' (verified). The Feb 2019 contract was "
                          "for '5G-ready radio systems' (not a 5G contract, as for du's 5G-ready core in batch 7)"),
         vendor_operates=V(True, EAND_EG_SAMENA_2019,
                           "SAMENA (27 Feb 2019): 'a five-year extension of the current managed services deal' between Ericsson and "
                           "Etisalat Misr (verified); scope not described and the extension would run to about 2024; the Oct 2025 "
                           "Ericsson release says e& Egypt 'currently operates' Ericsson's BOSS and core-management portfolios itself")),
    # ------------------------------------------------------------------ Saudi Arabia: Mobily
    dict(region='Middle East', country='Saudi Arabia', operator_name='Mobily', name_note='Etihad Etisalat Company (Mobily), 27.99% owned by e&',
         share=ND("CST publishes no operator split that we found; Mobily's report gives no share. Count in subs"),
         subs=V(14400000, MOBILY_AR25,
                "Mobily annual report 2025 (PDF p.25): 'Mobile subscribers increased by 17.4% to 14.4 million, comprising 12.3 million "
                "prepaid and 2.1 million postpaid customers' (verified; 2025 year-end)", '2025-12-31'),
         launch=V(2019, MOBILY_AR20,
                  "Mobily annual report 2020, about Mobily (PDF p.8): '4G services were launched in 2011 and 5G services in 2019' "
                  "(verified); 'Investment in 5G infrastructure began in 2019' (PDF p.35). No commercial launch date found"),
         ran5=[R('Ericsson', 'not_disclosed', MOBILY_AR21,
                 "Mobily annual report 2021 (PDF p.55): 'Mobily has also partnered with Ericsson to deploy a new software package on its "
                 "5G network to boost upload speeds' (verified); the 2020 report records a Sep 2020 Ericsson Spectrum Sharing trial on "
                 "800/1800 MHz")],
         ran5_note=("Huawei's Mar 2019 contract (Arabian Reseller, verified) is about service quality and operating costs, with no RAN or "
                    "5G scope; Mobily's 2023 report names Ericsson, Nokia and Huawei as 5G solution partners without equipment roles"),
         ran4=[], ran4_note="Nokia manages and maintains the radio network (managed services), but no source says it supplied it",
         gov=[G('United Arab Emirates', E_AND_HOLDER, 'state_owned_company', 27.99, 'Etihad Etisalat Company (Mobily)', 'direct',
                '2025-12-31', MOBILY_AR25,
                "Mobily annual report 2025: major shareholder 'Emirates Telecommunication Corporation 27.99% 215,541,832 shares' (PDF "
                "p.16); 'Mobily's major shareholder, Etisalat Emirates Group, holds a 27.99% stake' (PDF p.7) (verified). Board: e&'s "
                "CEO Hatem Dowidar ('CEO of e& Company (2020-Present)') and Khalifa Alshamsi (CEO of e& Life) are non-executive "
                "directors (PDF p.83-84), not described as e& representatives", link_url=E_AND_AR, board_seat='none_found')],
         gov_note="the Government of Singapore holds 1.09% (top international shareholders, PDF p.16); no other 5% holder disclosed",
         gov_dropped=['Government of the Republic of Singapore 1.09% of Mobily (2025-12-31; no board representative found)'],
         core=ND("Ericsson's five-year managed-services extension (Dec 2020) covers 'Ericsson Charging System, PS Core and Intelligent "
                 "Network' (annual report 2020, verified), without saying 5G core or the EPC used for 5G"),
         first_contract=V('2016-10-19', MOBILY_ERIC_MOU,
                          "Argaam (19 Oct 2016): Mobily and Ericsson signed a 'preliminary' MoU at GITEX 2016 to deploy 5G technology "
                          "'across the kingdom' and 'turn 4G networks into 5G' (verified); an MoU, the earliest 5G agreement found"),
         vendor_operates=V(True, MOBILY_AR20,
                           "Mobily annual report 2020 (PDF p.13, 22 Dec 2020): 'a five-year extension to its managed services "
                           "partnership with Ericsson, which covers fully managed end-to-end operations and optimization services with "
                           "Ericsson Operations Engine in Saudi Arabia's Western region'; annual report 2021 (PDF p.55): a new three-year "
                           "agreement under which 'Nokia will also manage and maintain the radio and transport network in Riyadh and "
                           "other regions' (both verified)")),
    # ------------------------------------------------------------------ Serbia: Yettel
    dict(region='Central Asia & Eastern Europe', country='Serbia', operator_name='Yettel',
         name_note='Yettel d.o.o. Beograd (e& PPF Telecom Group; SBB merged into Yettel on 1 Apr 2026)',
         share=V(32.16, RATEL_Q2_26,
                 "RATEL, Overview of the Electronic Communications Market, Q2 2026, p.7 'Business entities' market shares by number of "
                 "active subscribers', Q2 2026: Telekom Srbija 41.48%, Yettel 32.16%, A1 Srbija 26.36% (Q1 2026: 32.27%) (verified "
                 "from the rendered chart)", 2026),
         launch=V(2025, EC_RS_5G,
                  "European Commission 5G Observatory ('Serbia, 3 December 2025'): 'Telekom Srbija, Yettel and A1 Srbija simultaneously "
                  "activated their next-generation networks' after the Nov 2025 auction (verified)"),
         ran5=[], ran5_note=("Ookla (refuses fetches) says Yettel/CETIN shifts 'from Huawei, used historically for its RAN, to Ericsson "
                             "for its 5G buildout', and that Ericsson and Nokia supply 5G base stations; unverifiable, not coded"),
         ran4=[], ran4_note='Huawei as historical RAN vendor appears only in the Ookla article (unverifiable)',
         gov=[G('United Arab Emirates', E_AND_HOLDER, 'state_owned_company', 50.0, 'e& PPF Telecom Group B.V.', 'via_parent', '2025-12-31',
                EAND_PPF,
                "same figure, date and source as core7/core8: e& PPF Telecom Group FY2025 accounts (PDF p.3): e& Group '50% plus one "
                "share', 'ultimately controlled by the United Arab Emirates Federal Government'; PPF Group 50% less one share (Kellner) "
                "(verified)",
                chain=('e& PPF Telecom Group B.V. -> PPF TMT Bidco 1 B.V. 100% -> Yettel d.o.o. Beograd 100% (FY2025 accounts, '
                       'subsidiaries, PDF p.35)'))],
         gov_note="PPF's side of the partnership is privately held (Kellner family)",
         gov_dropped=[],
         core=ND('no source names the 5G core or NSA EPC vendor (the Amdocs 2022 deal is BSS/digital)'),
         first_contract=ND('no dated 5G contract with a network vendor found'),
         vendor_operates=ND('the network is run with CETIN Serbia (70% e& PPF group infrastructure company, not an equipment vendor)')),
    # ------------------------------------------------------------------ Morocco: Maroc Telecom
    dict(region='Africa', country='Morocco', operator_name='Maroc Telecom', name_note='Itissalat Al-Maghrib S.A. (Maroc Telecom), e& group',
         share=V(32.29, MA_FNH,
                 "ANRT quarterly dashboard, end Dec 2025, as reported by Finances News Hebdo (16 Mar 2026): total mobile parc 59.16m; "
                 "Wana Corporate 34.12%, Medi Telecom 33.59%, Itissalat Al-Maghrib 32.29% (verified). anrt.ma did not answer our fetch",
                 2025),
         subs=V(19188000, IAM_RFA25,
                "Maroc Telecom 2025 financial report, operational indicators (PDF p.13): Morocco mobile customer base 19,188 thousand at "
                "end 2025 (active in the last three months, plus non-terminated postpaid) (verified)", '2025-12-31'),
         launch=V(2025, MA_TP_LAUNCH,
                  "Telecompaper (7 Nov 2025): Maroc Telecom, Inwi and Orange 'have all introduced their first 5G commercial offers on 07 "
                  "November' (verified)"),
         ran5=[], ran5_note=("no 5G RAN vendor named in a verified source; the 2025 report lists 'Network maintenance contracts with "
                             "Ericsson' (PDF p.68) without generation"),
         ran4=[R('Nokia', 'not_disclosed', MA_AUJ_4G,
                 "Aujourd'hui le Maroc (13 Jul 2015): for its 4G+ network Maroc Telecom chose three suppliers: 'Il s'agit du finlandais "
                 "Nokia, du suédois Ericsson et du chinois Huawei' (verified); no shares"),
               R('Ericsson', 'not_disclosed', MA_AUJ_4G, 'same article (verified)'),
               R('Huawei', 'not_disclosed', MA_AUJ_4G, 'same article (verified)')],
         gov=[G('Morocco', 'Kingdom of Morocco', 'government_ministry', 22.0, 'Itissalat Al-Maghrib (Maroc Telecom)', 'direct',
                '2025-12-31', IAM_RFA25,
                "Maroc Telecom 2025 financial report (PDF p.27): 'Etisalat: 53%; Kingdom of Morocco: 22%; Other: 25%' (verified). "
                "Holding ministry not named"),
              G('United Arab Emirates', E_AND_HOLDER, 'state_owned_company', 53.0, 'Itissalat Al-Maghrib (Maroc Telecom)', 'via_parent',
                '2025-12-31', E_AND_AR,
                "e& 2025 integrated report, subsidiaries note (PDF p.207): 'e& has voting rights of 53% in Maroc Telecom ... including "
                "the appointment of a majority of the Board of Directors' (verified)",
                link_url=E_AND_AR, board_seat='yes',
                chain='e& 100% -> Etisalat Investment North Africa LLC 100% -> SPT 53% -> Maroc Telecom')],
         gov_note="the 25% 'Other' is not broken down; no other state holder found",
         gov_dropped=[],
         core=ND('no source names the 5G core or NSA EPC vendor'),
         first_contract=ND("no 5G contract with a network vendor found; the Mar 2025 deal with Inwi is an operator joint venture"),
         vendor_operates=ND("Ericsson holds 'network maintenance contracts' (2025 report, PDF p.68) without a stated operations scope")),
    # ------------------------------------------------------------------ Benin: Moov Africa Benin
    dict(region='Africa', country='Benin', operator_name='Moov Africa Benin', name_note='Moov Africa Bénin (Maroc Telecom group, 100%)',
         share=V(27.86, BJ_ARCEP_T1_26,
                 "ARCEP Bénin, Observatoire de la téléphonie mobile T1 2026: Graphique 3 'Part de marché en volume' Spacetel Bénin "
                 "38.60%, Moov Africa Bénin 27.86%, Celtiis 33.54%; Tableau 1 active mobile subscriptions T1 2026: Spacetel 7,337,108, "
                 "Moov 5,296,538, Celtiis 6,376,335, total 19,009,981 (source line 'Données Opérateurs, 2026') (verified)", 2026),
         subs=V(5296538, BJ_ARCEP_T1_26, 'ARCEP Bénin T1 2026, Tableau 1, active mobile subscriptions (total 19,009,981)', '2026-Q1'),
         launch=V(2026, BJ_ECOFIN,
                  "Ecofin Agency (27 Apr 2026): 'Moov Africa Benin launched its commercial 5G services on April 24', with 'more than 230 "
                  "5G sites nationwide' (verified)"),
         ran5=[], ran5_note='no source names a 5G RAN vendor',
         ran4=[], ran4_note='no source names a 4G RAN vendor',
         gov=maroc_parent_gov('Moov Africa Benin', 100.0),
         gov_note=("wholly owned by Maroc Telecom (acquired 26 Jan 2015; 2025 report PDF p.7 and p.40); no direct Beninese state "
                   "holder found"),
         gov_dropped=[],
         core=ND('a Huawei vEPC appears only in a personal LinkedIn profile (not cited)'),
         first_contract=ND('no dated 5G contract with a network vendor found'),
         vendor_operates=ND('Huawei and Ericsson managed-services roles appear only in a personal LinkedIn profile (not cited)')),
    # ------------------------------------------------------------------ Gabon: Gabon Telecom
    dict(region='Africa', country='Gabon', operator_name='Gabon Telecom', name_note='Gabon Telecom S.A. (Moov Africa Gabon Télécom), Maroc Telecom 51%',
         share=V(50.16, GA_ARCEP_Q1_26,
                 "ARCEP Gabon, Observatoire des marchés, téléphonie mobile, 1er trimestre 2026 (Tableau 3): at end Mar 2026, of 3,223,137 "
                 "subscriptions, Gabon Telecom Mobile 1,616,784 (50.16%), Airtel Gabon 1,606,353 (49.84%) (verified)", 2026),
         subs=V(1616784, GA_ARCEP_Q1_26, 'ARCEP Gabon Q1 2026, Tableau 3, March 2026 (total declared parc 3,223,137)', '2026-03'),
         launch=V(2026, GA_GABONREVIEW,
                  "Gabonreview (26 Oct 2026): Moov Africa Gabon Télécom 'a officiellement lancé ce lundi 26 octobre 2026, la 5G dans le "
                  "Grand Libreville et à Port-Gentil' (verified); the article does not describe offers or paying customers. After GSA's "
                  "18 Aug 2026 cutoff; main in the census"),
         ran5=[], ran5_note=("Nokia and Huawei equipment was used in the Nov 2019 Libreville 5G trial (Developing Telecoms, per the "
                             "search); a trial, not coded"),
         ran4=[], ran4_note='no source names the 4G RAN vendor',
         gov=[G('Gabon', 'Gabonese State', 'government_ministry', 49.0, 'Gabon Telecom S.A.', 'direct', '2024-05-07', GA_LE360,
                "le360 Afrique (7 May 2024): Maroc Telecom has held '51% du capital de sa filiale gabonaise depuis sa privatisation en "
                "2007', 'le reliquat étant détenu par l'Etat gabonais' (verified); 49% is that remainder (not printed as a figure). "
                "The article reports the national dialogue's recommendation to renationalise the operator. Holding ministry not named")]
             + maroc_parent_gov('Gabon Telecom', 51.0),
         gov_note="Maroc Telecom 51% at 31 Dec 2025 (2025 financial report PDF p.7 and p.40)",
         gov_dropped=[],
         core=ND('no source names the 5G core or NSA EPC vendor'),
         first_contract=ND('no dated 5G contract with a network vendor found'),
         vendor_operates=ND('no managed-services operation by an equipment vendor found')),
    # ------------------------------------------------------------------ Bahrain: Batelco
    dict(region='Middle East', country='Bahrain', operator_name='Batelco',
         name_note='Batelco by Beyon: the Bahrain telecom business of Beyon B.S.C. (formerly Bahrain Telecommunications Company)',
         share=V(38.3, TRA_BH_Q2_26,
                 TRA_BH_NOTE + ". Previously coded 38.6% (TRA Q1 2026 via Telecom Review, 24 Aug 2026)", 2026),
         launch=V(2019, BATELCO_TP_LAUNCH,
                  "Telecompaper (4 Jun 2019): 'Batelco has announced the commercial launch of 5G in Bahrain in collaboration with "
                  "partners', first in key locations (verified)"),
         ran5=[R('Ericsson', 'not_disclosed', BATELCO_DEVTEL,
                 "Developing Telecoms (5 Oct 2020): 'in March last year ... Batelco signed a partnership agreement with Ericsson' to "
                 "'build a national 5G mobile network over a period of two years' (verified); Ericsson (2 Nov 2026): Batelco 'will deploy "
                 "Ericsson's latest radio access network (RAN) solutions' (verified)")],
         ran5_note="Nokia's 2025 deal with Batelco is for private 5G (Alba), not the public RAN",
         ran4=[R('Ericsson', 'not_disclosed', BATELCO_ERIC_25,
                 "Ericsson (29 Jan 2025): Batelco deployed Ericsson Massive MIMO antennas, dual-mode triple-band radios and AIR 3218 to "
                 "'enhance its 4G and 5G capabilities' 'across Bahrain', a 'long-standing partnership' (verified); no share wording")],
         gov=[mumtalakat_row(''), sio_row('')],
         gov_note=SIO_NOTE,
         gov_dropped=[],
         core=V('Ericsson', BATELCO_ERIC_26,
                "Ericsson (2 Nov 2026): Batelco will 'modernize its core network with Ericsson's cloud-native dual-mode 5G Core solution', "
                "'upgrading its packet core and Unified Data Management systems' (verified); the original NSA EPC vendor is not named"),
         first_contract=V('2016-10', BATELCO_TRIAL,
                          "Batelco press release (24 May 2017, Bahrain Bourse): 'During Gitex 2016 in Dubai, Batelco and Ericsson signed a "
                          "Memorandum of Understanding (MoU) aimed at driving innovation and early IoT applications on 5G' (verified; "
                          "GITEX 2016 was held in October)"),
         vendor_operates=ND('no managed-services operation of the network by an equipment vendor found')),
    # ------------------------------------------------------------------ Maldives: Dhiraagu
    dict(region='Asia-Pacific', country='Maldives', operator_name='Dhiraagu', name_note='Dhivehi Raajjeyge Gulhun Plc (Dhiraagu), Beyon 52%',
         share=ND("the Communications Authority of Maldives publishes national totals only; Dhiraagu's reports give no share. Its 2025 "
                  "count ('over 452,000' customers, annual report 2025) is on soegateway.finance.gov.mv, which refused our fetch (again "
                  "on 2026-12-09, now redirecting to soegateway.pcb.gov.mv); the Q4 2025 report says only 'over half a million customers'"),
         launch=V(2019, DHIRAAGU_SAMENA,
                  "SAMENA (5 Aug 2019): Dhiraagu announced 'the commercial launch of 5G services'; customers with 5G devices in covered "
                  "areas connect on their existing SIM (verified); the operator's own release (31 Jul 2019) returned 403"),
         ran5=[R('Huawei', 'not_disclosed', DHIRAAGU_SAMENA,
                 "SAMENA (5 Aug 2019): the CEO thanks Huawei, 'the leading 5G vendor', for 'the equipment and providing implementation "
                 "services in a timely manner' (verified); network element not stated")],
         ran4=[], ran4_note='no 4G RAN vendor named',
         gov=[G('Maldives', 'Government of Maldives', 'government_ministry', 41.8, 'Dhivehi Raajjeyge Gulhun Plc (Dhiraagu)', 'direct',
                '2025-12-31', DHIRAAGU_Q4_25,
                "Dhiraagu Q4 2025 report, shareholding at 31 Dec 2025 (PDF p.41): 'BTC Islands Limited 52.0% 39,520,000; Government of "
                "Maldives 41.8% 31,770,150; Public 6.2%' (verified). Board (follow-up retrofit 2026-12-09): Dhiraagu's Articles of "
                "Association, art. 69(A): 'the Board shall consist of five (5) Majority Shareholder Directors, three (3) Government "
                "Directors and one (1) Public Director'; 69(B)(i): 'any Government Director shall be appointed by the Government'; "
                "70(A)(ii): 'To the extent the Government holds at least five per cent (5%) of the issued share capital of the "
                "Company, the Chairperson shall be a non-executive Government Director' (verified, " + DHIRAAGU_AOA + ")",
                board_seat='yes'),
              mumtalakat_row('Beyon B.S.C. -> BTC Islands Limited 100% (Beyon annual report 2024, subsidiaries) -> 52.0% of Dhiraagu'), sio_row('Beyon B.S.C. -> BTC Islands Limited 100% (Beyon annual report 2024, subsidiaries) -> 52.0% of Dhiraagu')],
         gov_note=SIO_NOTE,
         gov_dropped=[],
         core=ND("Huawei supplied 'the equipment' for the 2019 launch; no source says 5G core or NSA EPC"),
         first_contract=ND('the Huawei relationship is reported only at the Jul 2019 launch; no contract date'),
         vendor_operates=ND("no managed-services operation found; Infovista's Nov 2025 partnership is network planning and assurance")),
    # ------------------------------------------------------------------ Jordan: Umniah
    dict(region='Middle East', country='Jordan', operator_name='Umniah', name_note='Umniah Mobile Company PSC (Umniah by Beyon), Beyon 96%',
         share=ND("TRC's mobile market review omits operator figures ('Numbers Omitted'); Beyon reports Umniah's revenue share only "
                  "(22.0% to Sep 2025, Beyon annual report 2025), not subscriptions; no subscriber count found"),
         launch=V(2023, UMNIAH_SAMENA,
                  "SAMENA (17 May 2023): Umniah is 'the first national telecom operator to offer 5G technology in Irbid, Zarqa, and the "
                  "capital city, Amman' and 'calls on its subscribers with 5G-supported devices to visit any of its showrooms' "
                  "(verified); TelecomTalk (17 May 2023) the same (verified)"),
         ran5=[R('Ericsson', 'all', UMNIAH_ERIC_25,
                 "Ericsson (5 Nov 2025): a five-year agreement making Ericsson Umniah's 'exclusive radio access network (RAN) provider for "
                 "3G, 4G, and 5G technologies' (verified); Developing Telecoms (10 Feb 2023): the first phase of 5G uses Ericsson radio "
                 "access technology (verified)")],
         ran4=[R('Ericsson', 'all', UMNIAH_ERIC_25, "same release: 'exclusive radio access network (RAN) provider for 3G, 4G, and 5G' (verified)")],
         ran4_note="'exclusive' is the 2025 agreement's wording; the release does not say whether another vendor's 4G equipment remains",
         gov=[mumtalakat_row('Beyon B.S.C. -> Batelco Middle East Holding Co. 100% -> Batelco Middle East Jordan LLC 100% -> Umniah '
                             'Mobile Company PSC 96% (Beyon annual report 2024, consolidated subsidiaries, at 31 Dec 2024)'), sio_row('Beyon B.S.C. -> Batelco Middle East Holding Co. 100% -> Batelco Middle East Jordan LLC 100% -> Umniah '
                             'Mobile Company PSC 96% (Beyon annual report 2024, consolidated subsidiaries, at 31 Dec 2024)')],
         gov_note=SIO_NOTE,
         gov_dropped=["Student Support Fund (Ministry of Higher Education and Scientific Research, Jordan) 4% of Umniah (Umniah 2022 "
                      "sustainability report, per the search; not fetched; no board representative found)"],
         core=ND("Ericsson supplies '5G products and solutions' with integration and support (Developing Telecoms, 10 Feb 2023); no source "
                 "names the 5G core or NSA EPC vendor"),
         first_contract=V('2023-02-10', UMNIAH_DEVTEL_23,
                          "Developing Telecoms (10 Feb 2023): Umniah partners Ericsson for 'the first phase of 5G'; Ericsson supplies '5G "
                          "products and solutions in Umniah's 5G networks' plus integration and support (verified)"),
         vendor_operates=ND('integration and support services (2023) are not operation of the network')),
]
