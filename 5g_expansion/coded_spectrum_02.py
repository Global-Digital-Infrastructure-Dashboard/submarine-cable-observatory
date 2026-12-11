"""Spectrum/restrictions batch spectrum02: Canada (7), United States (3 non-core rows: C Spire, Cellcom, GCI).
Notes: ISED's per-licensee spectrum tables were not reachable (the 3500 MHz results page gives only aggregates; fcc.gov
refuses fetches), so every spectrum band and licence is ND. Canada: 2022 policy statement of INTENT (Telecommunications Act
amendments; Bill C-26 status not confirmed from a page read), so bindingness = proposed. US: Secure and Trusted
Communications Networks Act regime as in the core panel; participation of C Spire/Cellcom/GCI in the Reimbursement Program
could not be confirmed (FCC list pages blocked; FCC third report to Congress names none of them), so scope and deadline ND.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schema import V, ND, register
register(domains={'government': ['www.canada.ca', 'docs.fcc.gov']})
CODED_AT = '2026-12-11'
COUNTRIES = {
    'Canada': dict(
        vendor_restriction_exists=V('yes', 'https://www.canada.ca/en/innovation-science-economic-development/news/2022/05/policy-statement--securing-canadas-telecommunications-system.html', "ISED policy statement: 'intends to prohibit Canadian telecommunications service providers from deploying Huawei and ZTE products'"),
        restriction_instrument_type=V(['administrative_designation'], 'https://www.canada.ca/en/innovation-science-economic-development/news/2022/05/policy-statement--securing-canadas-telecommunications-system.html', 'policy statement to be implemented through Telecommunications Act amendments providing for prohibitions on designated suppliers'),
        restriction_bindingness=V('proposed', 'https://www.canada.ca/en/innovation-science-economic-development/news/2022/05/policy-statement--securing-canadas-telecommunications-system.html', "statement of government intent ('intends to prohibit'); Bill C-26 / binding order status not confirmed from a page read"),
        restriction_scope=ND('statement covers 5G equipment and managed services without naming network elements'),
        rip_and_replace_deadline=ND('statement gives removal dates (5G 2024-06-28, 4G 2027-12-31) but by technology, not by network element'),
        spectrum_award_mechanism=V(['auction'], 'https://www.canada.ca/en/innovation-science-economic-development/news/2021/07/3500-mhz-auction--process-and-results.html', "3500 MHz: 'The auction followed a clock auction format'"),
    ),
    'United States': dict(
        vendor_restriction_exists=V('yes', 'https://docs.fcc.gov/public/attachments/DOC-399600A1.pdf', 'Secure and Trusted Communications Networks Act of 2019 (47 U.S.C. 1601-09) directs a reimbursement program to remove covered equipment posing national security risks; regime as in core panel. Applicability to these three carriers not confirmed (USF/program participation unchecked)'),
        restriction_instrument_type=V(['statute'], 'https://docs.fcc.gov/public/attachments/DOC-399600A1.pdf', 'Pub. L. 116-124, codified 47 U.S.C. 1601-09'),
        restriction_bindingness=V('binding', 'https://docs.fcc.gov/public/attachments/DOC-399600A1.pdf', 'statutory program with removal obligations on recipients'),
        restriction_scope=ND('FCC pages listing covered equipment by element not readable (fcc.gov refuses fetches)'),
        rip_and_replace_deadline=ND('no source read shows C Spire, Cellcom or GCI as a Reimbursement Program recipient or its deadline'),
    ),
}
OPERATORS = {
    'Canada|Bell': dict(
        spectrum_low=ND('no per-licensee ISED/FCC holding table read'),
        spectrum_mid=ND('no per-licensee ISED/FCC holding table read'),
        spectrum_high=ND('no per-licensee ISED/FCC holding table read'),
        licenses=ND('no per-licensee licence record read'),
    ),
    'Canada|Rogers': dict(
        spectrum_low=ND('no per-licensee ISED/FCC holding table read'),
        spectrum_mid=ND('no per-licensee ISED/FCC holding table read'),
        spectrum_high=ND('no per-licensee ISED/FCC holding table read'),
        licenses=ND('no per-licensee licence record read'),
    ),
    'Canada|Telus': dict(
        spectrum_low=ND('no per-licensee ISED/FCC holding table read'),
        spectrum_mid=ND('no per-licensee ISED/FCC holding table read'),
        spectrum_high=ND('no per-licensee ISED/FCC holding table read'),
        licenses=ND('no per-licensee licence record read'),
    ),
    'Canada|SaskTel': dict(
        spectrum_low=ND('no per-licensee ISED/FCC holding table read'),
        spectrum_mid=ND('no per-licensee ISED/FCC holding table read'),
        spectrum_high=ND('no per-licensee ISED/FCC holding table read'),
        licenses=ND('no per-licensee licence record read'),
    ),
    'Canada|Eastlink': dict(
        spectrum_low=ND('no per-licensee ISED/FCC holding table read'),
        spectrum_mid=ND('no per-licensee ISED/FCC holding table read'),
        spectrum_high=ND('no per-licensee ISED/FCC holding table read'),
        licenses=ND('no per-licensee licence record read'),
    ),
    'Canada|Freedom Mobile / Vidéotron': dict(
        spectrum_low=ND('no per-licensee ISED/FCC holding table read'),
        spectrum_mid=ND('no per-licensee ISED/FCC holding table read'),
        spectrum_high=ND('no per-licensee ISED/FCC holding table read'),
        licenses=ND('no per-licensee licence record read'),
    ),
    'Canada|Xplornet': dict(
        spectrum_low=ND('no per-licensee ISED/FCC holding table read'),
        spectrum_mid=ND('no per-licensee ISED/FCC holding table read'),
        spectrum_high=ND('no per-licensee ISED/FCC holding table read'),
        licenses=ND('no per-licensee licence record read'),
    ),
    'United States|C Spire': dict(
        spectrum_low=ND('no per-licensee ISED/FCC holding table read'),
        spectrum_mid=ND('no per-licensee ISED/FCC holding table read'),
        spectrum_high=ND('no per-licensee ISED/FCC holding table read'),
        licenses=ND('no per-licensee licence record read'),
        spectrum_award_mechanism=ND('no FCC auction page read'),
    ),
    'United States|Cellcom': dict(
        spectrum_low=ND('no per-licensee ISED/FCC holding table read'),
        spectrum_mid=ND('no per-licensee ISED/FCC holding table read'),
        spectrum_high=ND('no per-licensee ISED/FCC holding table read'),
        licenses=ND('no per-licensee licence record read'),
        spectrum_award_mechanism=ND('no FCC auction page read'),
    ),
    'United States|GCI': dict(
        spectrum_low=ND('no per-licensee ISED/FCC holding table read'),
        spectrum_mid=ND('no per-licensee ISED/FCC holding table read'),
        spectrum_high=ND('no per-licensee ISED/FCC holding table read'),
        licenses=ND('no per-licensee licence record read'),
        spectrum_award_mechanism=ND('no FCC auction page read'),
    ),
}
