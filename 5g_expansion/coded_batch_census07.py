"""Researcher coding of second-half census batch census07 (Vodafone/Vodacom, MTN and Airtel opcos: Egypt, Lesotho, Tanzania x2,
Congo, Rwanda, South Africa, Gabon, Seychelles, India; 10 operators), coded in-session on 2026-12-09 from the cached Stage 3
searches (cen|share, cen|ran, cen|core, cen|gov keys in data/5g_expansion_searches.jsonl) under Prof. Shen's schema (schema.py)
and the Stage 3 brief (stage3_coding_brief.md). Values come only from the cited page, read at coding time; anything a page didn't
state is not_disclosed. The per-fact log is 5g_expansion/verify_2026-12-09_census07.csv (copies of fetched PDFs in
data/5g_direct/census07/). Not cited at all: Wikipedia, personal LinkedIn profiles, Scribd, aggregators (MarketScreener,
Powertec, 4g5gworld, cellmapper, data-landscapers).

Batch notes:
- Shared parents reused exactly (brief, shared-parent rule):
  * Vodacom/Vodafone (census01 Vodacom South Africa): GEPF 11.27% of Vodacom Group (Vodacom IR 2026 share information,
    31 Mar 2026) and e& 17.005026% of Vodafone Group (Vodafone annual report, 31 Mar 2026), VOD_DROPPED for Norges Bank.
    Vodacom Group's own stakes in the opcos are from its consolidated and separate financial statements FY2026, note 28 (PDF
    p.76): Vodafone Egypt 55.0%, Vodacom Tanzania 75.0%, Vodacom Lesotho 80.0%; Vodafone Group 65.10% of Vodacom Group (p.12).
  * MTN (batch 5/6 gepf template): GEPF 19.94% of MTN Group (FY2025 AFS p.146), with MTN Group's percentage of each opco from
    the FY2025 AFS group-composition chart (printed p.107): MTN Congo S.A. 100%, MTN Rwandacell 80%, Mobile Telephone Networks
    (Pty) Ltd 100% (under Mobile Telephone Networks Holdings Ltd 100%).
  * Airtel Africa (batch 1/5/6 Airtel Kenya/Zambia template): AIRTEL_DROPPED (Qatar Holding 3.67%, NBIM) and the OPEN note on
    Singtel. New fact for the researcher: Singtel's FY2026 MD&A (SGX, May 2026) states that Singtel holds 49.4% of Bharti
    Telecom Ltd (BTL) and BTL 40.5% of Bharti Airtel (31 Mar 2026). It is used for India Airtel (Temasek row, coded as batch
    6's AIS row: Temasek 50.55% of Singtel, chain with each link). The Airtel Africa opco rows (here and in batches 1/5/6) keep
    the earlier OPEN wording; whether to add the Temasek -> Singtel -> BTL -> Bharti Airtel -> Airtel Africa chain to them is
    a question for the researcher (not retrofitted).
- Vodafone Egypt: Telecom Egypt holds 44.95% (TE interim FS 30 Sep 2025, investments in associates), coded state_owned_company
  (the Egyptian government owns 70% of TE, 'represented by the Ministry of Finance'), with a separate Government of Egypt row
  for its 70% of TE (via_parent), as for Kcell's Kazakhtelecom/Samruk-Kazyna pair (census01). Not summed or multiplied.
- Vodacom Tanzania: GEPF also holds 7.3% of Vodacom Tanzania PLC directly ('Government Employees Pension Fund (Public
  Investment Corporation SOC Limited, the Republic of South Africa)', AR 2025 share information); coded as its own direct row
  besides the via-Vodacom-Group row (census01 Kcell precedent of one holder with a direct and a via-parent row).
- Airtel Tanzania: the Government of Tanzania's 49% comes from the 2019 settlement (Bharti Airtel Tanzania B.V. accounts
  FY2020: new shares issued 'such that the GoT will own 49%'); Airtel Africa's FY2026 accounts still show Airtel Tanzania plc
  51.00% owned and 49% NCI, without naming the NCI.
- Shares: regulators for Tanzania (TCRA Sep 2026), Rwanda (RURA Q2 2026), Gabon (ARCEP Gabon Q1 2026, same table as census06's
  Gabon Telecom row) and India (TRAI, Oct 2026, computed within one Annexure-II table). MTN's own FY2025 data sheets for Congo
  (ARPCE's observatory could not be reached; press citing it gives mixed bases) and South Africa (ICASA has no operator split;
  MTN publishes its own share, as batch 6's MTN Benin). Seychelles: the only figure is the 2018 Delta Partners estimate printed
  in Airtel Africa's 2019 registration document. Egypt (NTRA no split; Vodafone Egypt's own report site refused our fetch) and
  Lesotho (LCA annual report 2024/25 gives national totals only) are ND with the Vodacom count in subs.
- Launch years: Vodacom Lesotho 2018 is fixed wireless only (two enterprise customers; census row marked fixed-wireless only).
  Airtel Gabon 2026 = official national launch 26 Oct 2026 (as census06's Gabon Telecom). MTN Congo 2024 (Telecompaper 3 Oct
  2024 'commercial 5G services'; MTN Group 25 Nov 2024 'official commercial launch').
"""
from schema import G, ND, R, S, V, register

# ---- 2026-12-11 govB: Temasek -> Singtel -> Bharti -> Airtel Africa plc -> opco (shared by the Airtel Africa rows)
_TEM_LETTER = 'https://cdn1.singteldigital.com/content/dam/singtel/investorRelations/annualReports/2026/Letter-to-Shareholders.pdf'
_AA_TR1 = 'https://www.investegate.co.uk/announcement/rns/airtel-africa--aaf/holding-s-in-company/9637696'
_AA_FS26 = 'https://assets.airtel.in/static-assets/cms/investor/docs/annual_results_2025_26/Airtel-Africa-Plc.pdf'
_TEM_NOTE = ('same figure, date and source as batch 1 Singtel row; holder_type is a researcher classification (state link from '
             'data/state_holders.csv: wholly owned by the Minister for Finance). Bharti Airtel -> Airtel Africa plc: TR-1 notification '
             "(22 Jun 2026): 'Ordinary Shares GB00BKDRYJ47 595204251 2288691385 16.350000 62.870000 Sub Total 8.A 2883895636 79.220000%' "
             "(verified), after the 22 Jun 2026 share-for-share transfer of ICIL's 16.35%; the 62.32% in earlier notes is superseded")
def _temasek_airtel(opco, pct, note36):
    return G('Singapore', 'Temasek Holdings', 'state_holding_company', 50.55, 'Singtel', 'via_parent', '2026-06-30', _TEM_LETTER,
             _TEM_NOTE + '. Opco link: ' + note36, link='reference_list',
             chain=("Singtel 49.4% of Bharti Telecom Ltd (Singtel FY2026 MD&A note 4, 31 Mar 2026) -> Bharti Telecom 39.51% of Bharti Airtel "
                    "Ltd (shareholding pattern 30 Jun 2026); Singtel also holds 7.31% of Bharti Airtel directly through Pastel Ltd, its indirect "
                    "wholly-owned subsidiary (SGX announcement 16 May 2025; shareholding pattern 30 Jun 2026) -> Bharti Airtel Ltd 79.22% of "
                    "Airtel Africa plc (16.35% direct + 62.87% via Network i2i Ltd -> Airtel Africa Mauritius Ltd; TR-1, 22 Jun 2026) -> "
                    "Airtel Africa plc group " + pct + "% of " + opco + " (FY2026 note 36)"))
_AIRTEL_EXTRA_DROPPED = ['Life Insurance Corporation of India 4.14% of Bharti Airtel Ltd (2026-06-30, LICI New Pension Plus Secured Fund 258,208,931 shares; the only LIC scheme named; LIC total 25.82 crore shares per ET, Q1 FY27; below 5%)',
                         'Government of Singapore 1.03% of Bharti Airtel Ltd (2026-06-30 shareholding pattern, FPI category; board seat not checked)']

RETROFIT_AT = '2026-12-11'   # 2026-12-11 govB: Temasek chain on Airtel Tanzania/Gabon/Seychelles, Pastel in India chain, LIC 4.14% dropped; 2026-12-09: Prof. Shen's answers of 2026-12-09 (notes only)
CODED_AT = '2026-12-09'

register(
    domains={
        'government': ['tcra.go.tz', 'rura.rw', 'trai.gov.in', 'arcep.ga'],
        'company': ['vodacom-reports.co.za', 'vodacom.com', 'ir.te.eg', 'ericsson.com', 'huawei.com', 'mtn.com',
                    'mtn-investor.com', 'mtn.co.rw', 'airtel.in', 'airtel.africa', 'links.sgx.com', 'singteldigital.com'],
        'news': ['telecompaper.com', 'developingtelecoms.com', 'lightreading.com', 'ecofinagency.com', 'telecomlead.com',
                 'telcotitans.com', 'techcentral.co.za', 'telecomreviewafrica.com', 'allafrica.com', 'nation.sc', 'itweb.africa'],
        'research_industry_group': ['samenacouncil.org'],
    },
    overrides={
        # Telecom Egypt's own condensed interim financial statements, filed on the London Stock Exchange RNS
        'https://www.rns-pdf.londonstockexchange.com/rns/3305H_2-2025-11-12.pdf': 'company',
        # Vodacom Tanzania's own annual integrated report, filed on the Dar es Salaam Stock Exchange
        'https://dse.co.tz/storage/securities/VODA/financial_statement/Annual/D0K1mlbBS5RNwFu7oMlR27VzPMuIrsz3cN93ox7U.pdf': 'company',
        # Ericsson's own press release distributed by Cision
        'https://news.cision.com/ericsson/r/airtel-deploys-4g-lte-network-in-seychelles-with-ericsson,c2245466': 'company',
    },
)

# ------------------------------------------------------------------ shared: Vodacom / Vodafone (census01 template)
VODACOM_IR26_SHARES = 'https://vodacom-reports.co.za/integrated-reports/ir-2026/documents/Share-information.pdf'
VODACOM_AFS26 = 'https://vodacom-reports.co.za/integrated-reports/ir-2026/documents/vodacom-consolidated-and-separate-financial-statements-2026.pdf'
VODACOM_FY26 = 'https://www.vodacom.com/pdf/investor/annual-results/2026/results-booklet.pdf'
VODAFONE_AR = 'https://reports.investors.vodafone.com/view/500231330/239/'
E_AND_AR = 'https://www.eand.com/content/dam/eand/assets/docs/annual-report/2025/eand-integrated-annualreporten.pdf'
E_AND_NOTE = ("the Vodafone filing names e& but does not call it state-owned; e&'s 2025 integrated annual report gives the "
              "Emirates Investment Authority 60% and says the EIA is ultimately controlled by the UAE Federal Government")
VOD_DROPPED = "Norges Bank 3.0004% of Vodafone Group Plc (2026-03-31; NBIM's file shows 1.56% at 2025-12-31; board seat not checked)"
GEPF_VODACOM_NOTE = ("Vodacom integrated report 2026, share information (31 Mar 2026): 'Government Employees Pension Fund 234 160 239 "
                     "11.27 %' of 2 077 841 204 shares (also Vodacom FY2026 AFS PDF p.11, verified). Same figure as census01 Vodacom "
                     "South Africa, batch 1 Safaricom and batch 5 Vodacom Mozambique")


def vodacom_gov(opco, pct):
    """GEPF (via Vodacom Group) and e& (via Vodafone Group) rows, as census01; pct = Vodacom Group's stake in the opco."""
    link = (f"Vodacom Group {pct}% of {opco} (Vodacom FY2026 consolidated and separate financial statements, note 28 'Interest "
            f"in subsidiaries', PDF p.76, 31 Mar 2026; verified)")
    return [G('South Africa', 'Government Employees Pension Fund (GEPF)', 'pension_fund', 11.27, 'Vodacom Group Limited',
              'via_parent', '2026-03-31', VODACOM_IR26_SHARES, GEPF_VODACOM_NOTE, parent_pct=pct, chain=link),
            G('United Arab Emirates', 'e& (Emirates Telecommunications Group)', 'state_owned_company', 17.005026,
              'Vodafone Group Plc', 'via_parent', '2026-03-31', VODAFONE_AR, E_AND_NOTE, link_url=E_AND_AR,
              chain=("Vodafone Group Plc 65.10% of Vodacom Group (Vodacom FY2026 AFS PDF p.12: 'ultimately controlled by Vodafone "
                     f"Group Plc which owns 65.10%') -> {link}"))]


# ------------------------------------------------------------------ shared: MTN Group (batch 5/6 template)
MTN_AFS = 'https://www.mtn.com/wp-content/uploads/2026/03/MTN-Group-FY-25-Annual-Financial-Statements.pdf'
MTN_DATA25 = 'https://www.mtn-investor.com/reporting/annuals-2025/pdf/data-sheets-spreads.pdf'
GEPF_MTN_NOTE = ("MTN FY2025 annual financial statements, p.146, beneficial shareholders of 5% or more: 'Government Employees "
                 "Pension Fund 365 722 328 19.94' (19.44% in 2024; verified). Coded under Prof. Shen's pension rule (2026-11-26) as "
                 "in batches 4-6")


def gepf_mtn(parent_pct, chain):
    return G('South Africa', 'Government Employees Pension Fund (GEPF)', 'pension_fund', 19.94, 'MTN Group Limited', 'via_parent',
             '2025-12-31', MTN_AFS, GEPF_MTN_NOTE, parent_pct=parent_pct, chain=chain)


MTN_MARKET = ("MTN Group FY2025 data sheets, 'Market analysis' (PDF p.24), market share column (company figure; basis not "
              "stated) (verified)")

# ------------------------------------------------------------------ shared: Airtel Africa / Bharti (batch 1/5/6 template)
AIRTEL_AFRICA_FS26 = 'https://assets.airtel.in/static-assets/cms/investor/docs/annual_results_2025_26/Airtel-Africa-Plc.pdf'
AIRTEL_DROPPED = ["Qatar Holding LLC 3.67% of Airtel Africa plc (2025-03-31; no Qatar nominee on the Airtel Africa board per the 2025 annual report and leadership page)",
                  'Norges Bank Investment Management 0.39% of Airtel Africa plc (2025-12-31; board seat not checked)',
                  'Norges Bank Investment Management 1.06% of Bharti Airtel Ltd (2025-12-31; board seat not checked)']
BHARTI_OPEN = ("OPEN (as for Airtel Kenya/Zambia): Bharti Airtel's foreign promoter group is not identified in a current filing, so "
               "a Singtel stake was not coded on the Airtel Africa rows. NEW (census07): Singtel's FY2026 MD&A states Singtel holds "
               "49.4% of Bharti Telecom Ltd, which holds 40.5% of Bharti Airtel (31 Mar 2026); coded for India Airtel only, "
               "pending the researcher's decision on the Africa rows")
SINGTEL_MDA = 'https://links.sgx.com/1.0.0/corporate-announcements/7DAX544PTU347WL1/889652_FY26-MDA.pdf'
TEMASEK_LETTER = 'https://cdn1.singteldigital.com/content/dam/singtel/investorRelations/annualReports/2026/Letter-to-Shareholders.pdf'

# ------------------------------------------------------------------ country sources
# Egypt
TE_INTERIM = 'https://www.rns-pdf.londonstockexchange.com/rns/3305H_2-2025-11-12.pdf'
TE_IR = 'https://ir.te.eg/IRMedia/Financial_Information/2026/Financial_Information173467e6-c593-4286-9fb7-ee16490de8b8.pdf'
VFE_ERICSSON24 = 'https://www.ericsson.com/en/press-releases/5/2024/vodafone-egypt-to-deploy-ericssons-global-first-triple-band-radio-technology-as-part-of-its-network-modernization'
VFE_DEVTEL26 = 'https://developingtelecoms.com/telecom-technology/wireless-networks/20850-vodafone-egypt-upgrades-ericsson-rans-with-ai-chips.html'
# Tanzania
TCRA_SEP26 = 'https://tcra.go.tz/tovuti/2026/mamlaka-website/documents/quarterly-statistics/Communications_Sector_performance_report_September_17112026_c2a82b1dd3.pdf'
TCRA_NOTE = ("TCRA Communications Sector Performance Report, quarter ending September 2026, Table 1.1.2.1 'Subscriptions per "
             "Operator' (P2P + M2M) and Figure 1.1.2.1 'Market Share by subscription per Operator' (report p.15), September 2026: "
             "Vodacom 41,067,069 (33.33%), Yas 35,439,270 (28.76%), Airtel 24,248,458 (19.68%), Halotel 20,643,044 (16.76%), TTCL "
             "1,806,492 (1.47%); total 123,204,333 (verified)")
VODACOM_TZ_AR25 = 'https://dse.co.tz/storage/securities/VODA/financial_statement/Annual/D0K1mlbBS5RNwFu7oMlR27VzPMuIrsz3cN93ox7U.pdf'
BHARTI_TZ_BV20 = 'https://assets.airtel.in/teams/simplycms/web/docs/70_Bharti_Airtel_Tanzania_BV.pdf'
# Rwanda
RURA_Q2_26 = 'https://www.rura.rw/fileadmin/user_upload/RURA/Documents/Sectors/ICT/Statistics/Quarterly_publication/ICT_Sector_Statistics_Report_as_of_the_Second_Quarter_of_the_year_2026.pdf'
# Gabon
GA_ARCEP_Q1_26 = 'https://www.arcep.ga/public/uploads/observatoires/mobile/Mobile%202026-1.pdf'
# India
TRAI_OCT26 = 'https://trai.gov.in/sites/default/files/2026-12/PR_No166of2026.pdf'
AIRTEL_SHP = 'https://assets.airtel.in/static-assets/cms/investor/docs/Shareholding-Pattern-June-30-2026.pdf'
AIRTEL_5G_DEALS = 'https://www.airtel.in/press-release/08-2022/airtel-to-commence-5g-deployment-from-august-2022-signs-5g-network-agreements-with-ericsson-nokia-and-samsung'

OPERATORS = [
    # ------------------------------------------------------------------ Egypt
    dict(region='Africa', country='Egypt', operator_name='Vodafone',
         name_note='Vodafone Egypt Telecommunications S.A.E. (Vodacom Group 55%, Telecom Egypt 44.95%)',
         share=ND("NTRA publishes no operator split that we found (as census03 Orange Egypt and census06 e& Egypt). Vodafone Egypt's "
                  "own FY2024 report reportedly gives a 33% share of active-base customers (search answer), but web.vodafone.com.eg "
                  "refused our fetch (connection reset), so it is unverified and not coded. Count in subs"),
         subs=V(52516000, VODACOM_FY26,
                "Vodacom Group FY2026 results booklet, 'Egypt key telecom indicators for the quarter ended 31 Mar 2026' (PDF p.46): "
                "90-day customers (thousand) 52 516 (prepaid 45 946, contract 6 570); customers 'based on the total number of "
                "mobile customers using any service during the last three months' (verified)", '2026-03-31'),
         launch=V(2025, 'https://www.telecompaper.com/news/vodafone-egypt-launches-commercial-5g-network--1539218',
                  "Telecompaper (12 Jun 2025): 'Vodafone Egypt has officially launched the country's first commercial 5G services'; "
                  "'initial deployment covers 2,000 sites across several governorates' (verified)"),
         ran5=[R('Ericsson', 'not_disclosed', VFE_ERICSSON24,
                 "Ericsson (3 Jun 2024): Vodafone Egypt to deploy Radio 4466, which 'simultaneously enable[s] 2G, 3G, 4G as well as "
                 "5G' on 1800/2100/2600 MHz (verified); Developing Telecoms (21 Sep 2026): AI RAN processors deployed 'across RANs "
                 "that Ericsson has supplied to the telco across Greater Cairo and the Delta' (verified). No share wording")],
         ran5_note='no other 5G RAN vendor named for Vodafone Egypt',
         ran4=[R('Ericsson', 'not_disclosed', VFE_ERICSSON24,
                 "same Ericsson release (3 Jun 2024): the radio enables 4G on the same bands, part of 'network modernization' "
                 "(verified); regional scope (Greater Cairo and the Delta) per Developing Telecoms, Sep 2026; no share wording")],
         gov=[G('Egypt', 'Telecom Egypt (WE)', 'state_owned_company', 44.95, 'Vodafone Egypt Telecommunications S.A.E.', 'direct',
                '2025-09-30', TE_INTERIM,
                "Telecom Egypt condensed interim financial statements, nine months to 30 Sep 2025 (approved 12 Nov 2025), note 17-2 "
                "investments in associates: 'Vodafone Egypt Telecommunications Company 44.95' (verified); TE's IR presentation: "
                "'Telecom Egypt holds a significant 45% ownership stake in Vodafone Egypt' (verified). Same filing: '70% of the "
                "company's shares are owned by the Egyptian government' (verified)",
                link_url=TE_INTERIM,
                owner_body=("Government of Egypt, 70% of Telecom Egypt ('The Egyptian government contributes 70% of the capital "
                            "represented by the Ministry of Finance', TE interim FS note 32-2)"),
                owner_body_url=TE_INTERIM),
              G('Egypt', 'Government of Egypt (Ministry of Finance)', 'government_ministry', 70.0, 'Telecom Egypt', 'via_parent',
                '2025-09-30', TE_INTERIM,
                "TE interim FS 30 Sep 2025, note 26 'The Egyptian Government owns 70% after offering 20% of company's shares in "
                "public offering during December 2005 and 10% during the year 2023' and note 32-2 (represented by the Ministry of "
                "Finance) (verified); TE IR presentation shareholder chart: 'The State 70%' (verified). Not summed or multiplied "
                "with the Telecom Egypt row", parent_pct=44.95,
                chain='Government of Egypt 70% of Telecom Egypt -> 44.95% of Vodafone Egypt')]
             + vodacom_gov('Vodafone Egypt Telecommunications S.A.E.', 55.0),
         gov_note=("Vodacom Group 55.0% / Telecom Egypt 44.95% (the remaining ~0.05% not identified). Board seats not checked; the "
                   "TE shareholder agreement terms in TE's IR deck (tag-along, dividends) are not coded"),
         gov_dropped=[VOD_DROPPED],
         core=ND("no source names Vodafone Egypt's 5G core or NSA EPC vendor; Ericsson's 2025 Vodafone programmable-networks deal is "
                 "group-wide and RAN-focused"),
         first_contract=ND("no 5G vendor contract date found; the 14 Oct 2024 5G licence is with the regulator, not a vendor"),
         vendor_operates=ND("Ericsson's three-year managed-services agreement (Light Reading, 5 Aug 2014: 'network field maintenance "
                            "services ... in the greater Cairo area'; verified) predates 5G; no current arrangement found")),
    # ------------------------------------------------------------------ Lesotho
    dict(region='Africa', country='Lesotho', operator_name='Vodacom', sample_status='main',
         sample_status_note='fixed-wireless only',
         name_note='Vodacom Lesotho (Pty) Limited (Vodacom Group 80%, Sekhametsi Consortium 20%)',
         share=ND("no regulator operator split: the LCA annual report 2024/25 (Table 6) gives national mobile subscriptions only "
                  "(1,663,022); Vodacom Lesotho's ESG snapshot FY2025 says only 'the largest market share'. Count in subs"),
         subs=V(1734000, VODACOM_FY26,
                "Vodacom Group FY2026 results booklet, 'International business key telecom indicators for the quarter ended "
                "31 Mar 2026' (PDF p.47): Customers (thousand), Lesotho 1 734; three-month active definition (verified)",
                '2026-03-31'),
         launch=V(2018, 'https://vodacom.com/news-article.php?articleID=4513',
                  "Vodacom (25 Aug 2018): 'created Africa's first standards-based, commercial 5G service in Lesotho using 3.5GHz "
                  "spectrum', 'to initially deliver Fixed-Wireless Access broadband services to two enterprise customers' "
                  "(verified). Fixed wireless only; no mobile 5G launch date found. Launch rule (Prof. Shen, 2026-12-09): business customers count and Vodacom calls the service commercial (the two customers are not named and it is not called a trial), so 2018 stands"),
         ran5=[], ran5_note=("no 5G RAN vendor named; Vodacom Lesotho's ESG snapshot FY2025: 'We partnered with Huawei to address "
                             "network outages and plan for future connectivity scenarios' (verified) is not a RAN supply statement"),
         ran4=[], ran4_note="no 4G vendor named (Vodacom Group's 2006/2008 reports name group-level radio suppliers only)",
         gov=vodacom_gov('Vodacom Lesotho (Pty) Limited', 80.0),
         gov_note=("Sekhametsi Consortium 20% ('Basotho individuals and community groups', ESG snapshot FY2025, verified) is not a "
                   "state holder; the Lesotho government's historical stake via Lesotho Telecommunications Corporation is not current"),
         gov_dropped=[VOD_DROPPED],
         core=ND('no source names the core vendor; the 2020 integrated report calls the mobile core "5G ready" without a vendor (search)'),
         first_contract=ND('no 5G vendor contract found; the Aug 2018 launch release names no vendor'),
         vendor_operates=ND('no managed-services arrangement found')),
    # ------------------------------------------------------------------ Tanzania: Vodacom
    dict(region='Africa', country='Tanzania', operator_name='Vodacom',
         name_note='Vodacom Tanzania Public Limited Company (Vodacom Group 75%; listed on the DSE)',
         share=V(33.33, TCRA_SEP26, TCRA_NOTE, 2026),
         subs=V(41067069, TCRA_SEP26, 'TCRA Sep 2026, Table 1.1.2.1, Vodacom subscriptions incl. 702,707 M2M (Table 1.1.1.2)', '2026-09'),
         launch=V(2022, 'https://www.ecofinagency.com/telecom/0209-43825-vodacom-launches-tanzania-s-first-5g-network',
                  "Ecofin (2 Sep 2022): Vodacom Tanzania 'launched Tanzania's first fifth-generation (5G) mobile network on Thursday, "
                  "September 1', available to fixed-network customers through 5G routers and to 5G smartphone users, starting with "
                  "sites in Dar es Salaam (verified); TelecomLead calls it a 'non-standalone 5G service'"),
         ran5=[], ran5_note=("no 5G RAN vendor named; Nokia as '5G network partner' appears only in the search answer (TelecomLead and "
                             "Ecofin, read, name no vendor)"),
         ran4=[R('Huawei', 'not_disclosed', 'https://www.samenacouncil.org/samena_daily_news?news=109782',
                 "SAMENA Daily (5 Mar 2026): 'Vodacom, in partnership with Huawei, has successfully deployed Africa's first commercial "
                 "EcoMatrix site in Tanzania'; tests 'confirmed a 1.5 dB improvement in 4G coverage' (verified); one site")],
         ran4_note=("NSN's 2011 five-year single-RAN contract replaced 'Vodacom's existing GSM and 3G base stations' (TelecomLead, 20 Dec "
                    "2011, verified): 2G/3G, so not coded as 4G"),
         switches=[S('RAN', 'not_stated', 'Nokia', 'Huawei', '2025-07-24', 'not_confirmed',
                     'https://www.telcotitans.com/vodafonewatch/vodacom-tanzania-swaps-nokia-for-huawei-in-ran-overhaul/9487.article',
                     "TelcoTitans (24 Jul 2025, paywalled; headline and summary read): 'Vodacom Tanzania swaps Nokia for Huawei in RAN "
                     "overhaul'; Vodacom Group CEO Shameel Joosub cites a 'much more attractive offer' from Huawei leading to a 'major "
                     "RAN rip-and-replace project' (verified). Generation and completion not stated")],
         gov=[G('South Africa', 'Government Employees Pension Fund (GEPF)', 'pension_fund', 7.3, 'Vodacom Tanzania PLC', 'direct',
                '2025-03-31', VODACOM_TZ_AR25,
                "Vodacom Tanzania annual integrated report FY2025, share information: 'Government Employees Pension Fund (Public "
                "Investment Corporation SOC Limited, the Republic of South Africa) 164 503 540 7.3%' (top-ten list: 'Public "
                "Investments Corporation 164 503 540 7.3%') (verified). Separate holding from the via-Vodacom-Group row; not summed")]
             + vodacom_gov('Vodacom Tanzania PLC', 75.0),
         gov_note=("Vodacom Group 75.0% of Vodacom Tanzania PLC (also AR FY2025, verified). Tanzanian public funds below 5% are listed "
                   "in gov_dropped (pension rule not checked for them)"),
         gov_dropped=[VOD_DROPPED,
                      'Public Service Social Security Fund (Tanzania) 3.8% of Vodacom Tanzania PLC (2025-03-31; pension rule not checked; board seat not checked)',
                      'National Social Security Fund - Tanzania 2.5% of Vodacom Tanzania PLC (2025-03-31; pension rule not checked; board seat not checked)',
                      'National Social Security Fund (Uganda) 1.2% of Vodacom Tanzania PLC (2025-03-31; board seat not checked)',
                      'Workers Compensation Fund (Tanzania) 1.1% of Vodacom Tanzania PLC (2025-03-31; state status not checked)',
                      'National Health Insurance Fund (Tanzania) 1.0% of Vodacom Tanzania PLC (2025-03-31; state status not checked)'],
         core=ND('no source read names the 5G core or NSA EPC vendor'),
         first_contract=ND('no dated 5G vendor contract found'),
         vendor_operates=ND("NSN's five-year managed-services contract (Light Reading, 16 Mar 2011: 'full network operations for Vodacom "
                            "Tanzania', radio, transmission and core; verified) predates 5G; no current arrangement found")),
    # ------------------------------------------------------------------ Congo (Brazzaville): MTN
    dict(region='Africa', country='Congo', operator_name='MTN', name_note='MTN Congo S.A. (Republic of the Congo), MTN Group 100%',
         share=V(58.7, MTN_DATA25,
                 MTN_MARKET + ": Congo-Brazzaville 58.7%, market position 1/2, MTN shareholding 100.00%. ARPCE's observatory was not "
                 "reachable (arpce.cg returned no content); press citing ARPCE gives mixed figures (Ecomatin, 29 Oct 2025: MTN 3.8m "
                 "'clients réguliers' vs Airtel 2m at H1 2025, verified; search answers cite 59.7% or 62.1% for end-2025, unverified)",
                 2025),
         subs=V(3868000, MTN_DATA25, "MTN FY2025 data sheets, 'Subscribers ('000)' (PDF p.4), Congo-Brazzaville 4Q25 3 868 (verified)",
                '2025-Q4'),
         launch=V(2024, 'https://www.telecompaper.com/news/mtn-congo-launches-commercial-5g-service--1514420',
                  "Telecompaper (3 Oct 2024): MTN Congo is 'the first operator in Central Africa to deploy commercial 5G services, "
                  "following a pilot phase begun in October 2022' (verified); MTN Group (25 Nov 2024): 'the official commercial launch "
                  "of 5G networks in Benin and the Republic of Congo' (verified)"),
         ran5=[], ran5_note='no source names a 5G RAN vendor (Huawei/Ericsson/ZTE work appears only in personal LinkedIn profiles)',
         ran4=[], ran4_note='a Huawei-to-Ericsson 4G swap appears only in a personal LinkedIn profile (not cited, not coded)',
         gov=[gepf_mtn(100.0, "MTN Group 100% of MTN Congo S.A. (FY2025 AFS group-composition chart, printed p.107; FY2025 data "
                              "sheets: 100.00% effective) (verified)")],
         gov_note='no Congolese state holder identified',
         gov_dropped=[],
         core=ND('no source names the 5G core or NSA EPC vendor'),
         first_contract=ND('no dated 5G vendor contract found; the Oct 2022 pilot names no vendor contract'),
         vendor_operates=ND('ZTE managed services appear only in a personal LinkedIn profile (not cited); the Jan 2024 Huawei group '
                            'managed-services deal lists other countries')),
    # ------------------------------------------------------------------ Rwanda: MTN
    dict(region='Africa', country='Rwanda', operator_name='MTN', name_note='MTN Rwandacell Plc (listed on the RSE), MTN Group 80% effective',
         share=V(65.8, RURA_Q2_26,
                 "RURA ICT Sector Statistics Report, second quarter of 2026, Table 2 (PDF p.7) and section 1.3: at 30 Jun 2026 MTN "
                 "Rwandacell 9,548,235 of 14,501,766 active mobile-cellular subscriptions; 'MTN Rwandacell Plc held a market share of "
                 "65.8%', Airtel Rwanda 34.2% (verified)", 2026),
         subs=V(9548235, RURA_Q2_26, 'RURA Q2 2026, Table 2, active subscriptions (postpaid 177,247 + prepaid 9,370,988)', '2026-06-30'),
         launch=V(2025, 'https://www.mtn.co.rw/newsabout/mtn-rwanda-delivers-strong-half-year-results-and-marks-a-major-milestone-with-5g-rollout/',
                  "MTN Rwanda (13 Aug 2025): 'In June 2025, MTN Rwanda proudly launched the country's first-ever commercial 5G "
                  "network' (verified); SAMENA Daily (11 Jun 2025): 'commercially launched its 5G service, starting with 51 sites in "
                  "Kigali' (verified)"),
         ran5=[R('Ericsson', 'not_disclosed', 'https://developingtelecoms.com/telecom-technology/wireless-networks/17575-ericsson-preps-mtn-rwanda-s-network-in-kigali-for-5g.html',
                 "Developing Telecoms (6 Nov 2024): Ericsson 'completed the expansion and modernisation of MTN Rwanda's network in "
                 "Kigali'; 'MTN Rwanda deployed Ericsson's energy-efficient multi-band and multi-sector radios'; the project 'makes "
                 "MTN Rwanda's network 5G-ready' (verified); SAMENA (11 Jun 2025): '5G-ready since November 2024 following a expansion "
                 "and modernisation project carried out by Ericsson'. Kigali only; no share wording")],
         ran4=[], ran4_note="Ericsson's 2023 nationwide LTE switch-on appears only in a personal LinkedIn profile (not cited)",
         gov=[gepf_mtn(80.0, "MTN Group 80% of MTN Rwandacell Limited (FY2025 AFS group-composition chart, printed p.107; FY2025 data "
                             "sheets: 80.00% effective) (verified). The search answer gives MTN International (Mauritius) 55% + MTN REL "
                             "(Mauritius) 25% + public 20% (MTN Rwandacell AFS 2025 on rse.rw; download timed out, unverified)")],
         gov_note='no Rwandan state holder identified',
         gov_dropped=[],
         core=ND('Ericsson is named for RAN modernisation and managed services; no source names the 5G core or NSA EPC vendor'),
         first_contract=ND('no dated 5G vendor contract found; the Ericsson Kigali modernisation completion (Nov 2024) has no contract date'),
         vendor_operates=V(True, 'https://developingtelecoms.com/telecom-technology/oss-service-management/12307-mtn-rwanda-signs-managed-services-deal-with-ericsson.html',
                           "Developing Telecoms (15 Nov 2021): 'MTN Rwanda has signed a five-year managed services agreement with "
                           "Ericsson', 'under which the Swedish vendor will deploy a new network operations centre (NOC)' (verified); "
                           "five years from Nov 2021 runs to about Nov 2026")),
    # ------------------------------------------------------------------ South Africa: MTN
    dict(region='Africa', country='South Africa', operator_name='MTN', name_note='Mobile Telephone Networks (Pty) Ltd (MTN South Africa), MTN Group 100%',
         share=V(29.8, MTN_DATA25,
                 MTN_MARKET + ": South Africa 29.8%, market position 2/4, MTN shareholding 100.00%. ICASA publishes no operator "
                 "split (census01); MTN publishes its own share, so it is coded as batch 6's MTN Benin (Vodacom South Africa, which "
                 "publishes none, is ND)", 2025),
         subs=V(40570000, MTN_DATA25, "MTN FY2025 data sheets, 'Subscribers ('000)' (PDF p.4), South Africa 4Q25 40 570 (postpaid "
                                      "10 896); the market-analysis table lists 6 253k telemetry separately (verified)", '2025-Q4'),
         launch=V(2020, 'https://www.ericsson.com/en/press-releases/1/2020/mtn-and-ericsson-launch-live-5g-network-in-south-africas-cities-bloemfontein-and-port-elizabeth',
                  "Ericsson (2 Jul 2020): MTN South Africa 'has now gone live on June 30th, 2020' with its commercial 5G offering "
                  "(verified); TechCentral (30 Jun 2020): access 'from 100 high sites around the country', 28 GHz for fixed wireless "
                  "only (verified)"),
         ran5=[R('Ericsson', 'not_disclosed', 'https://www.ericsson.com/en/press-releases/2019/11/mtn-south-africa-selects-ericsson-for-commercial-5g-core-and-radio',
                 "Ericsson (14 Nov 2019): Ericsson to supply '5G products and solutions from its Radio Access Network (RAN), transport "
                 "and Core portfolios', incl. '5G New Radios (5G NR), basebands' (verified); the Jul 2020 launch release names "
                 "Bloemfontein and Port Elizabeth (verified). No share wording"),
               R('Huawei', 'not_disclosed', 'https://www.huawei.com/en/news/2020/7/mtn-5g-dynamic-spectrum-sharing-south-africa',
                 "Huawei (2 Jul 2020): 'MTN's 5G deployment in Johannesburg uses Huawei's industry-leading Massive MIMO'; 'MTN is the "
                 "first in Africa to deploy the DSS technology in a 5G live network' (verified). Johannesburg only; no share wording")],
         ran5_note=("ZTE as a third RAN vendor and Huawei's 'majority share of equipment supply' appear only in MyBroadband (403 in "
                    "census01; not cited). Nokia's MWC23 5G deal (nokia.com) returned 403, so not coded"),
         ran4=[], ran4_note="no 4G RAN vendor named in a page we could read (MyBroadband refuses our fetches)",
         gov=[gepf_mtn(100.0, "MTN Group -> Mobile Telephone Networks Holdings Limited 100% -> Mobile Telephone Networks Proprietary "
                              "Limited 100% (FY2025 AFS group-composition chart, printed p.107; data sheets: South Africa 100.00%) (verified)")],
         gov_note=("as for the other MTN rows: the PIC manages GEPF's assets and is not coded separately; Lombard Odier (M1 Limited) "
                   "5.94% of MTN Group is not a state holder"),
         gov_dropped=[],
         core=V('Ericsson', 'https://www.ericsson.com/en/press-releases/1/2020/mtn-and-ericsson-launch-live-5g-network-in-south-africas-cities-bloemfontein-and-port-elizabeth',
                "Ericsson (2 Jul 2020): MTN had moved to Ericsson's Evolved Packet Core, which let it launch 5G as 'new radio (NR) "
                "non-standalone (NSA)' (verified); the Nov 2019 deal includes 'an Ericsson Cloud Core network, including 5G Evolved "
                "Packet Core (5G EPC)'. Ericsson (28 Feb 2024): 'selected as the sole core strategic supplier' for a five-year core "
                "modernisation of MTN South Africa and MTN Nigeria on its 'cloud-native dual-mode 5G Core' (verified)"),
         first_contract=V('2017', 'https://techcentral.co.za/mtn-launches-5g-trial-johannesburg-gets-20gbit-s/199312/',
                          "TechCentral (8 Jan 2018): 'the signing of a memorandum of understanding with Ericsson at AfricaCom, an "
                          "industry event in Cape Town, in late 2017' 'to collaborate on the roll-out of 5G' (verified); exact day not "
                          "stated. First commercial 5G contract: Ericsson, 14 Nov 2019"),
         vendor_operates=ND('no managed-services or outsourced operation by an equipment vendor found in the pages read')),
    # ------------------------------------------------------------------ Tanzania: Airtel
    dict(region='Africa', country='Tanzania', operator_name='Airtel',
         name_note='Airtel Tanzania Public Limited Company (Bharti Airtel Tanzania B.V. 51%, Government of Tanzania 49%)',
         share=V(19.68, TCRA_SEP26, TCRA_NOTE, 2026),
         subs=V(24248458, TCRA_SEP26, 'TCRA Sep 2026, Table 1.1.2.1, Airtel subscriptions incl. 373,063 M2M (Table 1.1.1.2)', '2026-09'),
         launch=V(2023, 'https://www.telecomreviewafrica.com/topics/telecom-operators/3696-airtel-rolls-out-commercial-5g-network-in-tanzania',
                  "Telecom Review Africa (23 Aug 2023): 'This commercial deployment of Airtel Tanzania's 5G network'; Airtel 'becomes "
                  "the third operator to offer commercial ultra-high-speed connectivity', 'available in specific areas' (verified)"),
         ran5=[], ran5_note='no source names a 5G RAN vendor',
         ran4=[], ran4_note=("the search answer's 'LTE equipment from Nokia, ZTE and Huawei' comes from Airtel Networks Limited's "
                             "accounts, which is Airtel Nigeria (former Econet Wireless Nigeria; verified), not Airtel Tanzania"),
         gov=[G('Tanzania', 'Government of the United Republic of Tanzania', 'government_ministry', 49.0, 'Airtel Tanzania plc', 'direct',
                '2026-03-31', AIRTEL_AFRICA_FS26,
                "Airtel Africa plc FY2026 financial statements: note 36 lists Airtel Tanzania Public Limited Company at 51.00% (PDF "
                "p.66) and the material-NCI table gives '% of ownership interest held by NCI 49%' (PDF p.51) (verified), without "
                "naming the NCI. The holder is named in Bharti Airtel Tanzania B.V.'s FY2020 accounts (2019 settlement): 'New shares "
                "to be issued by AT to the GoT at no cost such that the GoT will own 49% of the entire share capital of AT and the "
                "Company will own 51%' (verified). The holding vehicle (e.g. Treasury Registrar) is not named",
                link_url=BHARTI_TZ_BV20),
              _temasek_airtel('Airtel Tanzania Public Limited Company', '51.00', "FY2026 note 36 (PDF p.66): '80 Airtel Tanzania Public Limited ... Tanzania 51.00 51.00'")],
         gov_note="Bharti Airtel Tanzania B.V. 51% (100% Airtel Africa group). "+"Temasek chain added 2026-12-11 (govB): Temasek -> Singtel -> Bharti Telecom / Pastel -> Bharti Airtel -> Airtel Africa plc 79.22% -> Airtel Tanzania (51%; Government of Tanzania 49%). The earlier OPEN note is resolved: Pastel Ltd is Singtel's indirect wholly-owned subsidiary (SGX, 16 May 2025). LIC holds 4.14% of Bharti Airtel (below 5%, see gov_dropped)",
         gov_dropped=AIRTEL_DROPPED + _AIRTEL_EXTRA_DROPPED,
         core=ND('no source names the 5G core or NSA EPC vendor'),
         first_contract=ND('no dated 5G vendor contract found'),
         vendor_operates=ND("Nokia Siemens Networks' managed-services deal for Airtel in Tanzania and six other African countries "
                            "(Economic Times, 2011, per the search) covered 2G/3G and predates 5G; no current arrangement found")),
    # ------------------------------------------------------------------ Gabon: Airtel
    dict(region='Africa', country='Gabon', operator_name='Airtel Gabon', name_note='Airtel Gabon S.A. (100% Airtel Africa group)',
         share=V(49.84, GA_ARCEP_Q1_26,
                 "ARCEP Gabon, Observatoire des marchés, téléphonie mobile, 1er trimestre 2026 (Tableau 3): 'sur les 3 223 137 abonnés, "
                 "49,84% sont chez l'opérateur Airtel Gabon' (Airtel 1 606 353 in March 2026) (verified); same table as census06's "
                 "Gabon Telecom row", 2026),
         subs=V(1606353, GA_ARCEP_Q1_26, 'ARCEP Gabon Q1 2026, Tableau 3, March 2026 (total declared parc 3,223,137; active SIMs declared by operators)', '2026-03'),
         launch=V(2026, 'https://fr.allafrica.com/stories/202610280591.html',
                  "allAfrica / Gabonews (28 Oct 2026, Libreville 27 Oct): 'Le lancement officiel de la 5G au Gabon a été marqué hier, "
                  "le 26 octobre'; 'La 5G d'Airtel Gabon est déployée à Libreville, à Akanda et jusqu'à Ntoum' (verified). The word "
                  "commercial is not used; coded as census06's Gabon Telecom (official national launch 26 Oct 2026)"),
         ran5=[], ran5_note=("no 5G RAN vendor named. ZTE's FDD+TDD Massive MIMO on Airtel Gabon's live network (13 Oct 2026, '4G "
                             "evolution' and future 5G per the search) could not be read (Developing Telecoms 404, Mobile World Live 403)"),
         ran4=[R('Ericsson', 'not_disclosed', 'https://telecomlead.com/telecom-equipment/airtel-gabon-selects-ericsson-for-deploying-lte-network-62808',
                 "TelecomLead (27 Jul 2015): 'Airtel Gabon has selected Ericsson for deploying a new LTE network', RBS 6000 base "
                 "stations; 'Ericsson is the existing supplier of Airtel Gabon's circuit switched and packet core networks, along with "
                 "existing 2G and 3G radio networks' (verified). 'Sole supplier' appears only on an aggregator (not cited)")],
         gov=[_temasek_airtel('Airtel Gabon S.A.', '100', "FY2026 note 36 (PDF p.64): '12 Airtel Gabon S.A. ... Gabon 100 100'")],
         gov_note=("Airtel Gabon S.A. 100% in Airtel Africa's FY2026 note 36 (PDF p.64, verified). No Gabonese state holder. "+"Temasek chain added 2026-12-11 (govB): Temasek -> Singtel -> Bharti Telecom / Pastel -> Bharti Airtel -> Airtel Africa plc 79.22% -> Airtel Gabon. The earlier OPEN note is resolved: Pastel Ltd is Singtel's indirect wholly-owned subsidiary (SGX, 16 May 2025). LIC holds 4.14% of Bharti Airtel (below 5%, see gov_dropped)"),
         gov_dropped=AIRTEL_DROPPED + _AIRTEL_EXTRA_DROPPED,
         core=ND("Ericsson supplied the packet core as of 2015 (TelecomLead, verified); no source names the core used for 5G"),
         first_contract=ND('no dated 5G vendor contract found (the ZTE Massive MIMO deployment of Oct 2026 was not read)'),
         vendor_operates=ND('no managed-services arrangement found')),
    # ------------------------------------------------------------------ Seychelles: Airtel
    dict(region='Africa', country='Seychelles', operator_name='Airtel Seychelles', name_note='Airtel (Seychelles) Limited (100% Airtel Africa group)',
         share=V(49.0, 'https://www.airtel.africa/assets/pdf/registration-document.pdf',
                 "Airtel Africa registration document (May 2019), industry overview sourced to Delta Partners (PDF p.70): 'Airtel is the "
                 "second-largest telecom player in Seychelles with a total subscriber base of 89 thousand and market share of 49% as of "
                 "2018'; Cable&Wireless 94 thousand, 51% (verified). No regulator (DICT) operator statistics found; old figure", 2018),
         launch=V(2026, 'https://www.nation.sc/articles/31374/airtel-seychelles-launches-5g-network-and-partners-with-sbc-by-vidya-gappy',
                  "Seychelles Nation (4 Jul 2026): 'Airtel Seychelles has officially launched its highly anticipated 5G services' "
                  "(mobile and home internet), at a press conference the previous day (verified); coverage and pricing not stated"),
         ran5=[], ran5_note='no 5G RAN vendor named',
         ran4=[R('Ericsson', 'not_disclosed', 'https://news.cision.com/ericsson/r/airtel-deploys-4g-lte-network-in-seychelles-with-ericsson,c2245466',
                 "Ericsson (26 Nov 2014): Airtel partnered with Ericsson 'to deliver a new, nationwide LTE (Long Term Evolution) 800 MHz "
                 "network', using 'Ericsson LTE core and access equipment' incl. RBS 6000 and LTE RAN software (verified). 'Nationwide' "
                 "but no sole-supplier wording")],
         gov=[_temasek_airtel('Airtel (Seychelles) Limited', '100', "FY2026 note 36 (PDF p.66): '77 Airtel (Seychelles) Limited ... Seychelles 100 100'")],
         gov_note=("Airtel (Seychelles) Limited 100% in Airtel Africa's FY2026 note 36 (PDF p.66, verified). No Seychelles state holder. "+"Temasek chain added 2026-12-11 (govB): Temasek -> Singtel -> Bharti Telecom / Pastel -> Bharti Airtel -> Airtel Africa plc 79.22% -> Airtel Seychelles. The earlier OPEN note is resolved: Pastel Ltd is Singtel's indirect wholly-owned subsidiary (SGX, 16 May 2025). LIC holds 4.14% of Bharti Airtel (below 5%, see gov_dropped)"),
         gov_dropped=AIRTEL_DROPPED + _AIRTEL_EXTRA_DROPPED,
         core=ND("Ericsson supplied the LTE core (2014) and in Dec 2021 a turnkey project 'to relocate and modernise their existing "
                 "network and core services' to 'prepare ... for VoLTE and 5G' (ITWeb, verified); no source names the core used for "
                 "the 2026 5G launch"),
         first_contract=V('2021-12-13', 'https://itweb.africa/article/airtel-seychelles-partners-ericsson-on-turnkey-5g-project/lLn147mjg6bMJ6Aa',
                          "ITWeb (13 Dec 2021): Airtel Africa 'awarded Ericsson a turnkey project to relocate and modernise their "
                          "existing network and core services', which 'will prepare the service provider for VoLTE and 5G network "
                          "infrastructure' (verified); a 5G-preparation agreement, the earliest found. Kept 2026-12-09: a supply contract (not an "
                          "MoU, Prof. Shen's round-3 rule) that ITWeb's headline calls a 'turnkey 5G project'"),
         vendor_operates=ND('no managed-services arrangement found')),
    # ------------------------------------------------------------------ India: Airtel
    dict(region='Asia-Pacific', country='India', operator_name='Airtel', name_note='Bharti Airtel Limited',
         share=V(38.05, TRAI_OCT26,
                 "computed within one TRAI table: Telecom Subscription Data at the end of October 2026 (press release 166/2026), "
                 "Annexure-II 'Wireless (Mobile) Subscriber Base' (PDF p.20), Oct-26 totals: Bharti Airtel 496,914,062 of 1,305,991,572 "
                 "(Reliance Jio 513,713,203; Vodafone Idea 200,422,259; BSNL 94,796,509; MTNL 145,539) (verified). Wireless (mobile) "
                 "includes M2M cellular connections, excludes FWA. The search answer gives TRAI's charted share as 38.05%", 2026),
         subs=V(496914062, TRAI_OCT26, 'TRAI Oct 2026, Annexure-II, Bharti Airtel wireless (mobile) subscribers incl. M2M', '2026-10'),
         launch=V(2022, 'https://www.airtel.in/press-release/10-2022/airtel-5g-plus-launched-today',
                  "Airtel (New Delhi, 6 Oct 2022): 'Airtel 5G Plus' 'is now live in 8 cities' (Delhi, Mumbai, Chennai, Bengaluru, "
                  "Hyderabad, Siliguri, Nagpur, Varanasi); customers can use it 'on their existing data plans until roll-out is "
                  "complete' (verified)"),
         ran5=[R('Ericsson', 'not_disclosed', 'https://www.ericsson.com/en/press-releases/2022/8/airtel-awards-its-first-5g-contract-in-india-to-ericsson',
                 "Ericsson (3 Aug 2022): Airtel 'has awarded its first 5G contract in the country to Ericsson'; 'Airtel will deploy "
                 "power-efficient 5G Radio Access Network (RAN) products'; 'Ericsson will provide 5G connectivity in 12 circles' "
                 "(verified). Circles, not a share category"),
               R('Nokia', 'some', 'https://developingtelecoms.com/telecom-business/operator-news/13829-bharti-airtel-signs-up-nokia-ericsson-samsung-for-5g-rollout.html',
                 "about 45%: Developing Telecoms (3 Aug 2022): Nokia's multi-year AirScale deal, 'covering \"approximately 45 per cent "
                 "market share\"' (basis not stated) (verified); coded 'some' as core1's 45% Ericsson row. Airtel (20 Nov 2024): Nokia "
                 "multi-billion extension for 5G AirScale incl. Massive MIMO 'across key Indian cities and states' (verified)"),
               R('Samsung', 'not_disclosed', AIRTEL_5G_DEALS,
                 "Airtel (3 Aug 2022): 'Airtel will also bring in South Korean Major Samsung as a network partner to deploy #Airtel5G' "
                 "(verified); no share wording")],
         ran4=[R('Nokia', 'not_disclosed', 'https://www.airtel.in/press-release/11-2024/nokia-wins-multi-billion-5g-extension-deal-from-bharti-airtel-for-its-india-operations',
                 "Airtel (20 Nov 2024): Nokia will also upgrade Airtel's 'existing 4G network with multiband radios and baseband' across "
                 "key cities and states; Nokia has provided Airtel '2G, 3G, 4G, and 5G network equipment' for over two decades "
                 "(verified); no share wording")],
         ran4_note="Ericsson's 4G role is not stated in the pages read (the Aug 2022 release mentions 'connectivity and Pan-India managed services with Ericsson and Nokia')",
         gov=[G('Singapore', 'Temasek Holdings', 'state_holding_company', 50.55, 'Singtel', 'via_parent', '2026-06-30', TEMASEK_LETTER,
                ("same figure, date and source as batch 6's AIS row and batch 1's Singtel row. holder_type is a researcher "
                 "classification; the state link comes from data/state_holders.csv (wholly owned by the Minister for Finance)"),
                link='reference_list',
                chain=("Singtel 49.4% of Bharti Telecom Ltd (Singtel FY2026 MD&A, SGX, note 4: 'As at 31 March 2026, Singtel holds an "
                       "equity interest of 49.4% ... in BTL and an effective equity interest of 27.5% ... in Airtel'; verified) -> "
                       "Bharti Telecom Ltd 39.51% of Bharti Airtel (shareholding pattern 30 Jun 2026; 40.5% at 31 Mar 2026 per the "
                       "MD&A; verified). Singtel also holds 7.31% of Bharti Airtel directly through Pastel Ltd (shareholding pattern 30 Jun 2026; "
                       "'indirect wholly-owned subsidiary, Pastel Limited', Singtel SGX announcement 16 May 2025; verified), which with the "
                       "BTL route gives the 27.5% effective interest"))],
         gov_note=("Coded from Singtel's FY2026 MD&A, as batch 6's AIS Temasek row; the Airtel Africa rows now carry the same Temasek row "
                   "(2026-12-11 govB; Bharti Airtel holds 79.22% of Airtel Africa plc). Researcher to confirm. Bharti Telecom (promoter, 39.51%) is controlled by Bharti Enterprises (private). The June "
                   "2026 shareholding pattern shows nil Central/State Government holdings and 'Whether the listed entity is Public "
                   "Sector Undertaking (PSU)? No' (verified)"),
         gov_dropped=['Government of Singapore 1.03% of Bharti Airtel Ltd (2026-06-30 shareholding pattern, FPI category; board seat not checked)',
                      'Life Insurance Corporation of India 4.14% of Bharti Airtel Ltd (2026-06-30, LICI New Pension Plus Secured Fund 258,208,931 shares, the only LIC scheme above 1% in the pattern; LIC total 25.82 crore shares after Q1 FY27 per Economic Times, i.e. the same 4.14%, so below 5% and not coded; insurers other than LIC hold under 2.22% in total; board seat not checked)',
                      'Norges Bank Investment Management 1.06% of Bharti Airtel Ltd (2025-12-31; board seat not checked)'],
         core=V('Ericsson', 'https://www.airtel.in/press-release/02-2025/bharti-airtel-partners-ericsson-5g-core-technology-to-drive-5g-evolution/',
                "Airtel (25 Feb 2025): Airtel will 'deploy Ericsson's secure, high-performing 5G Core network offerings'; 'New agreement "
                "spans packet core, signaling, charging & policy solutions'; 'Ericsson's dual-mode 5G core' (verified). The release does "
                "not name the EPC used for the 2022 NSA launch; Nokia packet-core appliances (2025) appear only in the search answer"),
         first_contract=V('2022-08-03', 'https://www.ericsson.com/en/press-releases/2022/8/airtel-awards-its-first-5g-contract-in-india-to-ericsson',
                          "Ericsson (3 Aug 2022): Airtel 'has awarded its first 5G contract in the country to Ericsson' (verified); "
                          "Nokia and Samsung agreements announced the same day (Airtel release, verified)"),
         vendor_operates=V(True, AIRTEL_5G_DEALS,
                           "Airtel (3 Aug 2022): 'a long-standing relationship for connectivity and Pan-India managed services with "
                           "Ericsson and Nokia' (verified); a June 2025 Ericsson NOC managed-services contract appears in the search "
                           "answer only")),
]
