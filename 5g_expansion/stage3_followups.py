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
}
