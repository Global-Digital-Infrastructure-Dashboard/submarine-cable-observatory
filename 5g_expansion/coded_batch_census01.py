"""Researcher coding of second-half census batch census01 (Tunisia, South Africa, Gambia, Oman, Kazakhstan; 5 operators), coded
in-session on 2026-12-08 from the cached Stage 3 searches (cen|share, cen|ran, cen|core, cen|gov keys in
data/5g_expansion_searches.jsonl) under Prof. Shen's schema (schema.py) and the Stage 3 brief (stage3_coding_brief.md). Values
come only from the cited page, read at coding time; anything a page didn't state is not_disclosed. The per-fact log is
5g_expansion/verify_2026-12-08_census01.csv (copies of the fetched pages in data/5g_direct/census01/).
Not cited at all: Wikipedia, personal LinkedIn profiles, Scribd, aggregators (Zavia, FT markets data, Mubasher, MarketScreener).

Batch notes:
- Shares: Tunisia and Gambia are from the regulator (INT quarterly dashboard Q1 2026, computed; PURA annual report 2021).
  Oman's TRA annual report 2025 has no operator split and Kazakhstan's statistics bureau is cited only through Kcell, so
  Omantel and Kcell use the operators' own 2025 reports. South Africa: ICASA publishes no operator split (State of the ICT
  Sector 2026 checked); the only figure is a prepaid-only share in an independent competition report by iMobility (Pty) Ltd
  hosted on ICASA's site; per the researcher (2026-12-08) it is kept in the ND note only.
- Vodacom (South Africa) uses the panel's Vodacom Group template (batch 1 Safaricom, batch 5 Vodacom Mozambique): GEPF and
  e& 17.005026% of Vodafone Group. Researcher decision 2026-12-08: GEPF updated in all three rows to 11.27% at 31 Mar 2026
  (Vodacom integrated report 2026, share information; was 12.24% from the 2025 AGM notice).
- Vodacom share is not_disclosed (Prof. Shen, 2026-12-08: no share from separate company reports); the operator's own
  customer count is in subs.
- Tunisie Telecom: the Tunisian Government's 65% is coded with the same figure, date and source as batch 2's GO row (GO's
  2025 annual report). Batch 2's note says Emirates International Telecommunications owns the other 35%; Developing Telecoms
  (29 Nov 2017) reports Tunisia's communications minister saying Abraaj 'has obtained a 35% stake in Tunisie Telecom' from
  EIT. Either way the 35% holder is not coded (neither is identified as state-owned).
- Kcell: Kazakhtelecom (51%, state_owned_company), Samruk-Kazyna (5.64% direct, and 79.24% of Kazakhtelecom) and the Unified
  Accumulative Pension Fund (7.06%) are coded. The UAPF is not in schema.PENSION_FUNDS; its own website names its sole
  shareholder as the Committee of State Property and Privatization of the Ministry of Finance, and its board is chaired by
  a deputy chairman of the National Bank with ministry officials as members, so it meets the pension rule
  (gov_appoints_board; now in schema.PENSION_FUNDS, 2026-12-08).
- Launch years: Kcell's Turkestan zone (14 Dec 2021) is called 'the first pre-commercial 5G zone' by Kcell and is not
  coded; 2023 is the year of the 5G spectrum rollout and Kcell's first 5G retail product. Omantel says it launched
  'commercial 5G services in late 2019' and 5G for mobile devices in Jan 2021; coded 2019 (as for e&, whose first
  commercial 5G was fixed wireless), flagged.
"""
from schema import G, ND, R, V, register

CODED_AT = '2026-12-08'

ICASA_IMOBILITY = 'https://www.icasa.org.za/uploads/files/Independent-Competition-Analysis-Report-270325.pdf'

register(
    domains={
        'government': ['intt.tn', 'pura.gm', 'icasa.org.za', 'tra.gov.om'],
        'company': ['vodacom-reports.co.za', 'kcell.kz', 'telecom.kz', 'kase.kz', 'enpf.kz', 'omantel.om', 'vodacom.com', 'huawei.com', 'nokia.com'],
        'news': ['kursiv.media', 'gdnonline.com', 'telecomlead.com', 'pipelinepub.com', 'rcrwireless.com', 'telecompaper.com',
                 'developingtelecoms.com', 'connectingafrica.com'],
    },
    overrides={
        # independent competition report written by iMobility (Pty) Ltd, a consultancy, and hosted on ICASA's site
        ICASA_IMOBILITY: 'research_industry_group',
        # Kcell's own annual reports and releases, filed on the Kazakhstan Stock Exchange
        'https://kase.kz/files/emitters/KCEL/kcelp_2017_eng.pdf': 'company',
        'https://kase.kz/files/emitters/KCEL/kcelp_2024_eng.pdf': 'company',
    },
)

# Shared Vodacom / Vodafone template (batch 1 Safaricom, batch 5 Vodacom Mozambique)
VODACOM_IR26_SHARES = 'https://vodacom-reports.co.za/integrated-reports/ir-2026/documents/Share-information.pdf'
VODACOM_FY26 = 'https://www.vodacom.com/pdf/investor/annual-results/2026/results-booklet.pdf'
VODAFONE_AR = 'https://reports.investors.vodafone.com/view/500231330/239/'
E_AND_AR = 'https://www.eand.com/content/dam/eand/assets/docs/annual-report/2025/eand-integrated-annualreporten.pdf'
E_AND_NOTE = ("the Vodafone filing names e& but does not call it state-owned; e&'s 2025 integrated annual report gives the "
              "Emirates Investment Authority 60% and says the EIA is ultimately controlled by the UAE Federal Government")
VOD_DROPPED = "Norges Bank 3.0004% of Vodafone Group Plc (2026-03-31; NBIM's file shows 1.56% at 2025-12-31; board seat not checked)"
VODACOM_SA_CHAIN = "Vodacom Group Limited -> Vodacom (Pty) Ltd (South Africa); Vodacom Group's percentage not checked"
# Tunisia
GO_AR25 = 'https://rizzofarrugia.com/wp-content/uploads/GO-2025-Annual-Report.pdf'
INT_TR1_2026 = 'https://intt.tn/upload/files/TB%20Trimestriel-TR1-2026.pdf'
TN_NOTE = ("computed from INT (Instance Nationale des Télécommunications), Tableau de bord trimestriel TR1-2026, p.10 "
           "'Abonnements Téléphonie Mobile' (thousands) at TR1-2026: Tunisie Télécom 4,495; Ooredoo Tunisie 6,550; Orange Tunisie "
           "3,799; total 14,887 (the three operators; Lycamobile not shown). TR2-2025 from the same series: 4,393 / 14,686 = 29.91")
TT_ERICSSON = 'https://developingtelecoms.com/telecom-business/operator-news/18266-tunisie-telecom-and-ericsson-dish-details-on-tdd-5g-deployment.html'
# Gambia
PURA_AR21 = 'https://pura.gm/wp-content/uploads/2023/10/PURA-ANNUAL-2021-FOR-WEBSITE.pdf'
QCELL_DEVTEL = 'https://developingtelecoms.com/telecom-technology/wireless-networks/15094-qcell-brings-5g-to-gambia.html'
# Oman
OMANTEL_AR25_BP = 'https://annualreport.omantel.om/2025/value-drivers/business-performance/'
OMANTEL_FS25 = 'https://ir.omantel.om/media/egze4v5i/english-fs-oman-telecommunication-company-saog-dec-2025.pdf'
# Kazakhstan
KCELL_AR25 = 'https://static.kcell.kz/files/new_investors/Annual_Report_2025_en.pdf'
KCELL_AR23 = 'https://kase.kz/files/emitters/KCEL/kcelp_2024_eng.pdf'
KAZTEL_GMS = 'https://ar2025.telecom.kz/en/5-2-general-meeting-of-shareholders.html'
ENPF_CORP = 'https://www.enpf.kz/en/corporate/'
KCELL_STATE = ("Kcell annual report 2025 (share capital, PDF p.43): 'The controlling interest is held by Kazakhtelecom, which is "
               "ultimately controlled by the Government of the Republic of Kazakhstan through the Samruk-Kazyna Sovereign Wealth Fund'")

OPERATORS = [
    # ------------------------------------------------------------------ Tunisia
    dict(region='Africa', country='Tunisia', operator_name='Tunisie Telecom',
         name_note='Société Nationale des Télécommunications (Tunisie Telecom), state-controlled',
         share=V(30.19, INT_TR1_2026, TN_NOTE, 2026),
         subs=V(4495000, INT_TR1_2026, 'INT TR1-2026 p.10, thousands in source (market total 14,887k)', '2026-Q1'),
         launch=V(2025, 'https://www.telecompaper.com/news/tunisian-operators-launch-5g-services--1527944',
                  "Telecompaper (18 Feb 2025): 'Tunisie Telecom started running 5G in every region of the country at midnight on 14 "
                  "February' (verified; the article reports all three operators 'officially launched'). Developing Telecoms (1 Apr 2025): "
                  "the operator 'has commenced offering NSA (non-standalone) 5G services'"),
         ran5=[R('Ericsson', 'not_disclosed', TT_ERICSSON,
                 "Developing Telecoms (1 Apr 2025): 'According to Ericsson, Tunisie Telecom's 5G network comprises TDD sites using the "
                 "3.5 GHz band and FDD sites using refarmed 4G spectrum in the 2100 and 1800 MHz bands'; the CEO: 'Thanks to [Ericsson], "
                 "we were able to meet the challenge of a very tight schedule' (verified). Not described as sole supplier")],
         ran5_note="Ericsson's own release (28 Mar 2025) was not fetched (ericsson.com refuses our fetches)",
         ran4=[R('Huawei', 'not_disclosed', 'https://www.huawei.com/en/news/2018/5/tunisie-telecom-lte-network-tunisia-4t4r',
                 "Huawei (31 May 2018): 4T4R, carrier aggregation and 256QAM tests on the commercial LTE network 'jointly performed by "
                 "Tunisie Telecom and Huawei', and 'Tunisie Telecom's resolution to build a large-scale 4T4R network with Huawei in "
                 "2018' (verified); 'large-scale' is not a share category")],
         ran4_note="an Alcatel-to-Ericsson 2G/3G swap appears only in a personal LinkedIn profile (not cited, not coded)",
         gov=[G('Tunisia', 'Tunisian Government', 'government_ministry', 65.0, 'Tunisie Telecom', 'direct', '2025-12-31', GO_AR25,
                "same figure, date and source as batch 2's GO row: GO's 2025 annual report, 'the Tunisian Government holds a 65% "
                "shareholding in Tunisie Telecom'; Developing Telecoms (29 Nov 2017): 'The remaining 65% majority stake in Tunisie "
                "Telecom is held by the country's government' (verified). The holding ministry is not named")],
         gov_note=("The other 35%: EIT (a Dubai Holding subsidiary) per batch 2's reading of GO's report; Developing Telecoms (29 Nov "
                   "2017) reports the minister saying Abraaj obtained EIT's 35% stake. Neither is identified as state-owned, so not coded"),
         gov_dropped=[],
         core=ND("Ericsson is the named 5G deployment partner for an NSA service; no source names the EPC used for 5G or a 5G core vendor"),
         first_contract=ND('no 5G contract date found; the Ericsson announcements (Mar-Apr 2025) follow the 14 Feb 2025 launch'),
         vendor_operates=ND('no managed-services or outsourced operation by an equipment vendor found')),
    # ------------------------------------------------------------------ South Africa
    dict(region='Africa', country='South Africa', operator_name='Vodacom',
         name_note='Vodacom (Pty) Ltd, the South African operation of Vodacom Group Limited (Vodafone group)',
         share=ND("no regulator split (ICASA's State of the ICT Sector report, Mar 2026, gives national totals only) and no share from separate company reports (Prof. Shen, 2026-12-08). Only figure found, prepaid only: 42.8% at Sep 2023 (Vodacom 47.26m, MTN 36.80m, Telkom 18.29m, Cell C 8.20m, total 110.50m; the share row is mislabelled 'December 2022'), iMobility (Pty) Ltd 'Independent Competition Analysis Report' hosted on ICASA's site (Mar 2025), Figure 7, p.20: " + ICASA_IMOBILITY),
         subs=V(46122000, VODACOM_FY26,
                "Vodacom Group FY2026 results booklet, 'South Africa key telecom indicators for the quarter ended 31 Mar 2026' "
                "(PDF p.45): Customers (thousand) 46 122 (prepaid 39 139, contract 6 983); customers 'based on the total number of "
                "mobile customers using any service during the last three months' (verified); IoT connections 9 267k excluded",
                '2026-03-31'),
         launch=V(2020, 'https://www.vodacom.com/news-article.php?articleID=7485',
                  "Vodacom (4 May 2020): 'Vodacom has switched on Africa's first live 5G mobile network in three cities' (Johannesburg, "
                  "Pretoria, Cape Town); customers with 5G devices in coverage 'are now able to access' it; 'This network will support "
                  "both mobile and fixed wireless services' (verified). The release does not use the word commercial"),
         ran5=[R('Nokia', 'not_disclosed', 'https://rcrwireless.com/20201028/business/vodacom-selects-nokia-5g-services-south-africa',
                 "RCR Wireless (28 Oct 2020): Nokia 'deployed 5G radio, core and fixed network solutions across' Vodacom's network; AirScale "
                 "radio 'will enable Vodacom to deploy 5G services across several spectrum bands' (3.5 GHz, 2.6 GHz, 700/800 MHz) (verified)")],
         ran5_note=("Huawei NOT CODED: MyBroadband reports Vodacom's 'multi-vendor approach' with 'Huawei and Nokia as Radio Access "
                    "Network vendors', but mybroadband.co.za returned 403 (unverifiable). Nokia's Oct 2025 Vodafone/Vodacom AirScale "
                    "extension is group-wide"),
         ran4=[], ran4_note=("MyBroadband names Huawei and Nokia as Vodacom's 4G radio vendors (403, unverifiable); no other source names "
                             "a 4G vendor"),
         gov=[G('South Africa', 'Government Employees Pension Fund (GEPF)', 'pension_fund', 11.27, 'Vodacom Group Limited', 'via_parent',
                '2026-03-31', VODACOM_IR26_SHARES,
                "Vodacom integrated report 2026, share information (FY2026, 31 Mar 2026): 'Government Employees Pension Fund 234 160 239 "
                "11.27 %' of 2 077 841 204 shares (verified; 12.24% at 31 Mar 2025 per the 2025 AGM notice). Same figure as the batch 1 "
                "Safaricom and batch 5 Vodacom Mozambique rows (retrofit 2026-12-08)", chain=VODACOM_SA_CHAIN),
              G('United Arab Emirates', 'e& (Emirates Telecommunications Group)', 'state_owned_company', 17.005026, 'Vodafone Group Plc',
                'via_parent', '2026-03-31', VODAFONE_AR, E_AND_NOTE, link_url=E_AND_AR,
                chain=("Vodafone Group Plc -> Vodacom Group 65.10% (Vodacom integrated report 2026, share information) -> Vodacom (Pty) Ltd (percentage not checked)"))],
         gov_note=("as for the other Vodacom rows: YeboYethu (5.51% of Vodacom Group) is a BEE vehicle, not identified as a state "
                   "entity; the Public Investment Corporation manages GEPF's assets and is not coded separately"),
         gov_dropped=[VOD_DROPPED],
         core=ND("Nokia's Oct 2020 deal covers 'Subscriber Data Management (SDM) / Home Subscriber Server (HSS) products' (RCR Wireless, "
                 "verified), not the 5G core or packet core; the 2017 MoU named Nokia's AirGile core for trials only"),
         first_contract=V('2017-11-07', 'https://www.vodacom.com/news-article.php?articleID=4446',
                          "Vodacom (7 Nov 2017): 'Nokia and Vodacom have signed an MoU under which the companies will trial Nokia 5G "
                          "technology', incl. AirScale radio access and AirGile cloud-native core (verified); a trial MoU, the earliest "
                          "5G agreement with a vendor found"),
         vendor_operates=ND("Liquid Telecom's Dec 2019 agreement (managed network services, national roaming) is with an operator, not "
                            "an equipment vendor")),
    # ------------------------------------------------------------------ Gambia
    dict(region='Africa', country='Gambia', operator_name='Qcell', name_note='QCell Limited (QCell Gambia), privately owned',
         share=V(31.0, PURA_AR21,
                 "PURA annual report 2021, section 3.2.3 MNO Market Share (p.11): 'AFRICELL continues to be lead in the market with 63%. "
                 "QCELL follows with 31% (+3% increase)' (verified). PURA's website gives 738,000 subscribers, 28%, alongside a Dec 2020 "
                 "total of about 2.7m. Newest PURA operator figures found", 2021),
         launch=V(2023, 'https://www.connectingafrica.com/5g-networks/qcell-launches-5g-in-the-gambia',
                  "Connecting Africa (9 Jun 2023): 'Gambian mobile operator QCell has launched the West African country's first "
                  "commercial 5G service', in select locations in Banjul and other areas (verified)"),
         ran5=[R('Huawei', 'not_disclosed', QCELL_DEVTEL,
                 "Developing Telecoms (9 Jun 2023): 'QCell has partnered with Huawei West Africa for the deployment of the network' "
                 "(verified); Connecting Africa quotes Huawei West Africa's GM calling Huawei 'QCell's technology partner'. No share wording")],
         ran4=[], ran4_note=("no 4G vendor named; a US trade guide says Huawei installed 'network cables' for all four operators "
                             "(not RAN equipment)"),
         gov=[], gov_note=("no state holder found: PURA's operators page describes QCell as 'owned by a Gambian' and labels only Gamcel "
                           "'State Owned' (verified); no shareholder register found"),
         gov_dropped=[],
         core=ND('Huawei is the technology partner; no source says it supplies the 5G core or NSA EPC'),
         first_contract=ND('no contract date; the Huawei partnership is reported only at the June 2023 launch'),
         vendor_operates=ND('no managed-services arrangement found')),
    # ------------------------------------------------------------------ Oman
    dict(region='Middle East', country='Oman', operator_name='Omantel', name_note='Oman Telecommunications Company SAOG (Omantel)',
         share=V(40.2, OMANTEL_AR25_BP,
                 "Omantel integrated annual report 2025, business performance: 'In 2025, Omantel maintained a 40.2% mobile market share' "
                 "(verified; resellers not stated; the FY2024 chairman's report gives 40.2% at Dec 2024 excluding mobile resellers). "
                 "The TRA annual report 2025 gives national totals only (6.6m mobile subscriptions), no operator split", 2025),
         launch=V(2019, OMANTEL_AR25_BP,
                  "Omantel integrated annual report 2025: 'launching commercial 5G services in late 2019 and subsequently becoming the "
                  "first to introduce 5G for mobile devices in January 2021' (verified). The 2019 service is not described; the census "
                  "list notes 'Also FWA'. Coded 2019 as for e& (first commercial 5G was fixed wireless); 2021 if the researcher counts "
                  "mobile devices only"),
         ran5=[R('Ericsson', 'not_disclosed', 'https://www.pipelinepub.com/news/11785',
                 "Pipeline (Ericsson announcement, July 2020 per the search): 'Omantel has selected Ericsson' for Advanced Antenna Systems "
                 "and 5G New Radio, a 'multi-year partnership' to support 'commercial 5G deployment at key locations across Oman' incl. "
                 "Salalah, Nizwa and Sur (verified); 'key locations' is not a share category")],
         ran5_note="Huawei appears in Omantel's reports for its cloud only, not 5G RAN",
         ran4=[R('Ericsson', 'not_disclosed', 'https://telecomlead.com/4g-lte/omantel-signs-managed-services-lte-4g-deal-with-ericsson-20891',
                 "TelecomLead (9 Oct 2012): 'The telecom operator has selected Ericsson to build its 4G/LTE network and transform Omantel's "
                 "Radio Access Network (RAN)' (verified)")],
         ran4_note="the same article says 'Earlier press reports suggested that Omantel selected ... Ericsson and Huawei' for TD-LTE; not coded",
         gov=[G('Oman', 'Oman Investment Authority (through its wholly owned United International Telecommunications Investment and '
                'Projects LLC, UITIL)', 'sovereign_wealth_fund', 51.0, 'Oman Telecommunications Company SAOG (Omantel)', 'direct',
                '2025-12-31', OMANTEL_FS25,
                "Omantel consolidated financial statements 2025: share capital note (PDF p.61), UITIL 382,500,345 shares, 51%; note 1 "
                "(PDF p.16): 'The Company is a subsidiary of United International Telecommunications Investment and Projects LLC which "
                "is wholly owned by Oman Investment Authority. The Company is ultimately controlled by the Government of Sultanate of "
                "Oman through Oman Investment Authority'; related parties (PDF p.69): the Government 'indirectly owns 51%' (verified). "
                "holder_type sovereign_wealth_fund is a researcher classification (OIA is not on data/state_holders.csv). Board: five "
                "directors' profiles give current OIA roles, but the 2025 governance report lists every director as 'Not shareholder' "
                "and none as an OIA representative", board_seat='none_found')],
         gov_note=("NOT CODED: a separate direct OIA holding of about 6% (5.991%, FT markets data; 6.011%, Mubasher) appears only on "
                   "aggregators; the financial statements list only holders of 10% or more, and the 2025 governance report names no "
                   "holder. One Government of Oman row is not added because its 51% is the same stake as the OIA/UITIL row"),
         gov_dropped=[],
         core=ND("Ericsson's managed-services scope covers 'access and core technologies', and a 2012 report (per the search, not verified) calls "
                 "Ericsson the sole packet-core vendor for 2G/3G data; no source names the 5G core or the NSA EPC vendor"),
         first_contract=ND("Ericsson's July 2020 5G RAN expansion postdates the late-2019 launch; the announcement mentions Ericsson's "
                           "5G trials 'over the last three years' without a contract date"),
         vendor_operates=V(True, 'https://www.gdnonline.com/Details/786273/Omantel-renews-managed-services-deal-with-Ericsson',
                           "GDN Online (14 Mar 2020): Omantel renewed its Ericsson managed-services deal 'for another five years', a 'fully "
                           "managed end-to-end multivendor operations service' covering nationwide network operations and field support "
                           "for fixed access and 2G/3G/4G and 'future 5G access', 'including access and core technologies' (verified). "
                           "Managed services since the 2012 LTE deal (TelecomLead); expiry not stated")),
    # ------------------------------------------------------------------ Kazakhstan
    dict(region='Central Asia & Eastern Europe', country='Kazakhstan', operator_name='Kcell', name_note='Kcell JSC (Kazakhtelecom group)',
         share=V(31.7, KCELL_AR25,
                 "Kcell annual report 2025, market share: 'At year-end 2025, Kcell's subscriber base reached 8.7 million active SIM "
                 "cards, representing 31.7% of the total mobile subscriber market in Kazakhstan. Mobile Telecom-Service and Kar-Tel "
                 "accounted for 25.3% and 43.1%' (source line: 'Bureau of National Statistics, ASPR RK; Kcell; VEON Ltd.'; verified). "
                 "No regulator publication by operator found", 2025),
         launch=V(2023, KCELL_AR23,
                  "Kcell annual report 2023: after the Dec 2022 3.6-3.8 GHz auction (won with Mobile Telecom-Service) the consortium "
                  "committed to 782 5G base stations in Astana, Almaty and Shymkent in 2023; by year-end 480 5G base stations in 17 cities "
                  "and 'up to half a million Kazakhstan residents received access'; September 2023: 'Launch of a new product - 5G Home "
                  "Internet - Kcell Auleti'; 'In the retail segment, 5G monetization and new customer inflows drove growth' (verified). "
                  "NOT coded 2021: Kcell's 14 Dec 2021 release calls the Turkestan zone 'the first pre-commercial 5G zone' (verified), "
                  "although it says Kcell and activ subscribers could connect; free 5G testing on 12 sites in Mar 2023 (Developing "
                  "Telecoms, per the search). Researcher decision flagged"),
         ran5=[R('Ericsson', 'not_disclosed', 'https://kz.kursiv.media/en/2023-04-07/kcell-acquires-5g-equipment-from-sweden/',
                 "Kursiv (7 Apr 2023): 'Kcell has reached a deal with Ericsson'; 'the Swedish telecommunication hardware producer will "
                 "supply Kcell with 5G equipment' (verified; element not stated). Ericsson's release (5 Sep 2023, per the search) names "
                 "it a '5G RAN partner' and 'key partner' for Almaty, Shymkent and other areas; ericsson.com not fetched")],
         ran5_note="Kcell's 2023 report: Sept 2023 agreement with Ericsson 'on continuing cooperation for the full-scale implementation and development of 5G technology' (verified)",
         ran4=[], ran4_note=("no 4G vendor named in a verified source: Ericsson's 2023 release (not fetched) mentions a single RAN with "
                             "the existing 2G/3G/4G network; a 2024 academic article says Kcell bought Ericsson and ZTE equipment from 2011 "
                             "(no generation); 4G is partly on Mobile Telecom-Service's MOCN network"),
         gov=[G('Kazakhstan', 'Kazakhtelecom JSC', 'state_owned_company', 51.0, 'Kcell JSC', 'direct', '2025-12-31', KCELL_AR25,
                "Kcell annual report 2025, equity ownership structure (PDF p.43): Kazakhtelecom JSC 51.00% (verified). Board: 'Yerzhan "
                "Meiramov Representative of major shareholder Kazakhtelecom JSC' and Askar Kairov (same; board at 31 Dec 2025). "
                + KCELL_STATE, link_url=KCELL_AR25, board_seat='yes',
                owner_body="Samruk-Kazyna Sovereign Wealth Fund JSC (79.24% of Kazakhtelecom's issued ordinary shares, 80.85% of outstanding, 31 Dec 2025)",
                owner_body_url=KAZTEL_GMS),
              G('Kazakhstan', 'Samruk-Kazyna Sovereign Wealth Fund JSC', 'sovereign_wealth_fund', 5.64, 'Kcell JSC', 'direct', '2025-12-31',
                KCELL_AR25, "Kcell annual report 2025 (PDF p.43): 5.64% (2.97% at 31 Dec 2024) (verified). No Samruk-Kazyna representative on "
                "the board list. " + KCELL_STATE, link_url=KCELL_AR25, board_seat='none_found'),
              G('Kazakhstan', 'Samruk-Kazyna Sovereign Wealth Fund JSC', 'sovereign_wealth_fund', 79.24, 'Kazakhtelecom JSC', 'via_parent',
                '2025-12-31', KAZTEL_GMS,
                "Kazakhtelecom integrated annual report 2025, shareholder structure at 31.12.2025 (Table 78): SWF Samruk-Kazyna JSC "
                "8,655,561 shares, 79.24% of issued (80.85% of outstanding) ordinary shares (verified); the other >5% holder is PC "
                "Telecom Systems Ltd 7.97%. Not summed with the 5.64% direct row. " + KCELL_STATE,
                link_url=KCELL_AR25, parent_pct=51.0, chain='Samruk-Kazyna 79.24% of Kazakhtelecom JSC -> 51.00% of Kcell JSC'),
              G('Kazakhstan', 'Unified Accumulative Pension Fund JSC (UAPF/ENPF)', 'pension_fund', 7.06, 'Kcell JSC', 'direct',
                '2025-12-31', KCELL_AR25,
                "Kcell annual report 2025 (PDF p.43): 7.06% (7.10% at 31 Dec 2024) (verified). Pension rule (schema.PENSION_FUNDS, "
                "gov_appoints_board): the fund's own site says 'Responsible for corporate governance is the sole shareholder "
                "of UAPF JSC - \"Committee of State Property and Privatization of the Ministry of Finance of the Republic of "
                "Kazakhstan\" State Institution'; its board is chaired by a Deputy Chairman of the National Bank and includes the "
                "chairman of that committee and a vice minister of labour (enpf.kz board page, verified)",
                board_seat='none_found')],
         gov_note=("Not state holders: KC Holding Ltd 14.87% ('private company', with a board representative) and Alatau City Bank JSC "
                   "9.08% (former Jusan Bank, bought by Vyacheslav Kim in Jul 2025 per news searches). The Government of Kazakhstan is "
                   "not coded as a separate row: Kcell names it only as the ultimate controller through Samruk-Kazyna"),
         gov_dropped=['Kazpost JSC 3.01% of Kcell JSC (2025-12-31; state status not verified; no board representative listed)',
                      'Zhasyl Damu JSC 2.08% of Kcell JSC (2025-12-31; state status not verified; no board representative listed)'],
         core=ND('no source names the 5G core or NSA EPC vendor; Ericsson is named for 5G equipment and RAN'),
         first_contract=V('2017-12', 'https://kase.kz/files/emitters/KCEL/kcelp_2017_eng.pdf',
                          "Kcell annual report 2017 (p.27): 'In December 2017, Kcell agreed with Ericsson to implement Kazakhstan's "
                          "first 5G network demonstration in 2018' (verified); a demonstration agreement. Later: Strategic Agreement of "
                          "Intent with Ericsson, 14 Dec 2021 (Kcell release, verified)"),
         vendor_operates=ND('no managed-services arrangement found; the Kar-Tel (2020) and Mobile Telecom-Service network-sharing deals '
                            'are with operators')),
]
