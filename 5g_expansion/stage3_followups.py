"""Stage 3 coordinator follow-up searches, one list per round (run by research_searches.py --fu ROUND).

Each entry is (census key 'COUNTRY|OPERATOR', tag, question). The cache key is 'cen|fu-TAG|COUNTRY|OPERATOR', so the
spend counts against the Stage 3 'cen|' cap and show.py lists it with the operator's country. Questions come from the
coders' reports; they ask for primary sources (regulator, filings, the company's own pages) with URLs.
"""

FU = {
    1: [
        ('Tunisia|Orange Tunisie', 'gov2', "Who holds the 51% of Orange Tunisie not held by Orange S.A., as of 2025-2026 "
         "(Investec, the stake confiscated from Marouane Mabrouk in 2011, Al Karama Holding)? Is that holder owned or "
         "managed by the Tunisian State, according to which official source or filing?"),
        ('Morocco|Orange', 'gov2', "Médi Telecom (Orange Maroc) shareholders: the percentages held by Orange S.A., "
         "CDG / Fipar-Holding and O Capital Group (FinanceCom), with the date, from Médi Telecom, Orange, CDG or the "
         "Moroccan regulator's own documents."),
        ('Liberia|Orange Liberia', 'gov2', "Does the State of Côte d'Ivoire hold shares in Orange Côte d'Ivoire after "
         "the December 2022 transaction (percentage, board seat), according to Orange CI's own annual report, BRVM "
         "filings or Orange's documents?"),
        ('Senegal|Orange', 'launch2', "Did Sonatel (Orange Senegal) launch commercial 5G service for paying customers, "
         "and on what date? Distinguish pilot or test phases from commercial offers (mobile and fixed wireless)."),
        ('Moldova|Orange Moldova', 'launch2', "The date Orange Moldova launched commercial 5G service, and its 5G radio "
         "network vendor(s), with sources."),
        ('Argentina|Claro', 'launch2', "The date Claro Argentina first launched commercial mobile 5G service for "
         "customers (not trials or the 2021 DSS test), with the source that dates it."),
        ('Chile|Claro', 'launch2', "The date Claro Chile (ClaroVTR) launched commercial 5G service for customers, after "
         "the 2024 3.5 GHz spectrum award, with the source that dates it."),
        ('Puerto Rico US Virgin Islands|Claro', 'launch2', "The date Claro Puerto Rico launched commercial 5G service "
         "for customers, with the source that dates it."),
        ('Guatemala|Claro', 'share2', "Mobile lines by operator in Guatemala (Claro/Telgua and Tigo) from the "
         "Superintendencia de Telecomunicaciones (SIT) statistics, latest period, with the report name and URL."),
        ('Oman|Vodafone', 'gov2', "Shareholders of Oman Future Telecommunications Co. (Vodafone Oman) holding 5% or "
         "more, by name and percentage (e.g. Oman Investment Authority, Social Protection Fund, Vodafone), from the "
         "company's own reports, Muscat Stock Exchange filings or its listing prospectus."),
        ('Oman|Ooredoo', 'gov2', "Shareholders of Ooredoo Oman (Omani Qatari Telecommunications Company SAOG) holding "
         "5% or more, by name and percentage, from its annual report or Muscat Stock Exchange disclosures."),
        ('Qatar|Vodafone', 'gov2', "Is Qatar Foundation for Education, Science and Community Development a state "
         "entity (established by Emiri decree, chaired by a member of the ruling family, state funded)? What share of "
         "Vodafone Qatar P.Q.S.C. does it hold via Vodafone and Qatar Foundation LLC and the Qatar Foundation "
         "Endowment, per Vodafone Qatar's 2025 annual report?"),
        ('Kuwait|Zain', 'gov2', "Kuwait's Public Institution for Social Security (PIFSS): which law established it "
         "and who appoints its board? What percentage of Mobile Telecommunications Company K.S.C.P. (Zain) does it "
         "hold, per Zain's 2025 annual report or Boursa Kuwait?"),
        ('Kuwait|Zain', 'share2', "Zain Kuwait's share of mobile subscribers in Kuwait, latest period, from CITRA or "
         "Zain's own 2025 report."),
        ('Kuwait|stc', 'gov2', "Shareholders of Kuwait Telecommunications Company (stc Kuwait) holding 5% or more "
         "(stc, Public Institution for Social Security, Kuwait Investment Authority), with percentages and board "
         "seats, from its 2025 annual report or Boursa Kuwait disclosures."),
        ('Bahrain|Batelco', 'gov2', "Bahrain's Social Insurance Organization (SIO): which law established it, does it "
         "cover state employees, and who appoints its board? Its percentage of Beyon (Batelco) per Beyon's 2025 "
         "annual report."),
        ('Egypt|e&', 'gov2', "Shareholders of Etisalat Misr (e& Egypt) as of 2025-2026: the percentages of e& and "
         "the Egyptian National Post Authority, from e&'s annual report, Etisalat Misr or Egyptian official sources."),
        ('Gabon|Gabon Telecom', 'gov2', "Shareholders of Gabon Telecom: Maroc Telecom's percentage and the Gabonese "
         "State's percentage, from Maroc Telecom's 2025 annual/financial report or Gabonese official sources."),
        ('Bahrain|Zain', 'share2', "Mobile subscriptions by operator in Bahrain (Batelco, Zain Bahrain, stc Bahrain) "
         "from the TRA's market indicators, latest quarter, with the report name and URL."),
        ('Maldives|Dhiraagu', 'share2', "Dhiraagu's mobile subscriber count and market share, latest period, from "
         "Dhiraagu's 2025 annual report or the Communications Authority of Maldives; and how many board members the "
         "Government of Maldives appoints."),
    ],
    2: [
        ('Egypt|Vodafone', 'share2', "Vodafone Egypt FY2025/26: its share of Egypt's mobile subscriptions, with period, from NTRA or Vodafone Egypt/Vodacom reports. Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Congo|MTN', 'share2', "ARPCE Congo (Brazzaville) observatoire 2025: mobile subscriptions by operator (MTN Congo, Airtel Congo). Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Rwanda|MTN', 'gov2', "MTN Rwandacell Plc 2025 shareholders (MTN International (Mauritius), MTN REL, public float): is any Rwandan state entity a holder of 5% or more? Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('South Africa|MTN', 'ran2', "Nokia's 2023 5G RAN deal with MTN South Africa: which regions and what share of sites; is ZTE a third MTN SA RAN vendor? Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Gabon|Airtel Gabon', 'ran2', "ZTE's own October 2026 release on Airtel Gabon FDD/TDD Massive MIMO: is it 4G or 5G, and what scope? Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Tanzania|Vodacom', 'ran2', "Vodacom Tanzania's Nokia-to-Huawei RAN swap (2025): which generations, what scope, and is it complete? Vodacom filings. Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Tanzania|Airtel', 'gov2', "Airtel Tanzania's current shareholders: the Government of Tanzania (Treasury Registrar) 49%, per an Airtel Africa or Tanzanian government filing. Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Seychelles|Airtel Seychelles', 'share2', "Seychelles mobile subscriptions by operator (Airtel vs Cable & Wireless), latest year, from the Department of ICT or the Communications Authority. Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('India|Airtel', 'gov2', "Is Pastel Ltd a Singtel subsidiary, and what percentage of Bharti Airtel does it hold (Singtel FY2026 annual report)? Also LIC of India's total holding across schemes in Bharti Airtel. Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Argentina|Movistar', 'launch2', "The first date Movistar Argentina (Telefónica Móviles Argentina) customers could use commercial 5G: late 2023 or 2024? Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Peru|Movistar', 'launch2', "Movistar Peru / Integratel's first commercial 5G service for customers: the 2021 NSA launch or the Dec 2025 3.5 GHz one? Date. Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Guatemala|Tigo', 'subs2', "Tigo Guatemala mobile customers at 31 Dec 2025 (Millicom annual report or MD&A), and any SIT bulletin with lines by operator. Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('El Salvador|Tigo', 'share2', "El Salvador mobile subscriptions by operator from SIGET, or Tigo El Salvador's mobile customers at Dec 2025 from Millicom. Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Colombia|Tigo', 'ran2', "RAN vendors of the shared Tigo-Movistar 5G network in Colombia (Ericsson, Nokia, Huawei?). Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Cayman Islands|FLOW', 'vo2', "Was Ericsson's 2016 managed-services contract for Cable & Wireless/Flow North Caribbean renewed after 2019? Date and scope. Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Mexico|Movistar', 'gov2', "Has the sale of Telefónica's Mexico unit (Pegaso PCS) to OXIO / Newfoundland Capital Management closed? Closing date from Telefónica's CNMV filing. Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Mexico|Movistar', 'gov3', "Telefónica's 2025 corporate governance report: SEPI's and PIF/stc's board representatives (proprietary directors) and percentages. Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Reunion|Zeop Mobile', 'launch2', "Zeop Mobile (Réunion) first commercial 5G offer: date, from a Zeop release or local press (Clicanoo, Imaz Press). Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Senegal|Free', 'share2', "ARTP Senegal's latest quarterly mobile market report: Free/Yas share of mobile subscriptions. Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Togo|Togocom', 'gov2', "The Togolese State's current percentage of Togocom (2024-2026), from an Axian, Togolese government or IFC document. Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Reunion|Telco OI', 'gov2', "Telco OI (Telecom Réunion Mayotte) shareholders: iliad 50% and Axian 50%? From a regulator decision or company filing. Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('French Polynesia|Vodafone', 'gov2', "Pacific Mobile Telecom (Vodafone French Polynesia) shareholders, from the Polynesian Competition Authority or a company filing. Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Tanzania|Tigo', 'launch2', "Tigo/Yas Tanzania's first commercial 5G tariff or offer for customers: date (2022-2023). Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Samoa|Digicel', 'gov2', "Samoa National Provident Fund Act 1972: who must contribute and who appoints the board? Who holds CSL Mobile Ltd's 20% of Digicel Samoa today? Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Nauru|Neotel', 'gov2', "Shareholders of Telikom Nauru Corporation (Neotel): the Government of Nauru or Cenpac Corporation, and percentages. Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Tonga|TCC', 'gov2', "The Government of Tonga's current percentage of Tonga Communications Corporation (TCC annual report or Ministry of Public Enterprises). Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Bermuda|Digicel', 'launch2', "The date Digicel Bermuda launched commercial 5G (Digicel or Regulatory Authority of Bermuda release). Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Australia|Telstra', 'share2', "Mobile market shares of Telstra, Optus and TPG/Vodafone for 2024-25 from ACMA's Communications report or ACCC's telecommunications report. Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Australia|Vodafone', 'core2', "Vodafone Australia (TPG Telecom) 5G core / NSA EPC vendor, from an Ericsson, Nokia or TPG release. Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Fiji|Vodafone Fiji', 'ran2', "Vodafone Fiji's 5G RAN and core vendors (2025 launch), from Vodafone Fiji, ATH or the vendor. Give primary sources (regulator, filings, the company's own pages) with URLs."),
        ('Fiji|Telecom Fiji', 'ran2', "Telecom Fiji's 5G RAN and core vendors (Dec 2025 launch), from Telecom Fiji, ATH or the vendor. Give primary sources (regulator, filings, the company's own pages) with URLs."),
    ],
}
