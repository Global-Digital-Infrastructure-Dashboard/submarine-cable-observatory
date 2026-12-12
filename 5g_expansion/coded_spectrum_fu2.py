"""Spectrum/restrictions follow-up fu2 (2026-12-11): Canada (7), United States C Spire/Cellcom/GCI, Australia (4 operators).
Field-level overrides. Sources: operators' annual reports/AIFs/filings (BCE AIF, Rogers AR, TELUS AIF+AR, Vidéotron 6-K, Telstra AR), ISED subordination
decisions (Eastlink 700 MHz/AWS; SaskTel 2500 MHz), SaskTel and Xplornet releases, trade press (Light Reading, Telecompetitor, RCR Wireless).
No source gives a COMPLETE holding in a class for any of these operators, so every figure is partial (mhz=None). Not filled: GCI (10-K and the
2025 S-1/A say only that GCI Holdings holds various licences, no bands: stays ND), NBN Co (not among the 26 GHz winners named; no 3.4/3.7 GHz page
readable), Telstra/Optus/Vodafone mid-band (ACMA and minister pages refuse fetches), Telstra/Optus/TPG annual reports give no holdings table.
Canada: Bill C-8 (45-1, successor to C-26) received royal assent 2026-06-15 (Statutes of Canada 2026 c. 9), so instrument=statute, bindingness=binding;
it gives the Governor in Council power to prohibit use of / order removal of a specified person's products; no order naming Huawei/ZTE was read.
Australia: ND -> yes from the 2018 5G security guidance (Home Affairs TSSR report) and the 2025 CISC guidance; the guidance names no vendors, so this is a
judgment call (statute, binding) flagged for the coordinator. accc_cmr_2024-25.pdf: not present in data/5g_direct.
Refused fetches: acma.gov.au, minister.infrastructure.gov.au, convergedigest, telecomtalk, mobileworldlive, canada.ca (some), accc.gov.au Mobile Infrastructure Report.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schema import V, ND, register
register(domains={'government': ['www.parl.ca', 'www.homeaffairs.gov.au', 'www.cisc.gov.au', 'ised-isde.canada.ca', 'www.canada.ca'],
                   'company': ['www.bce.ca', 'about.rogers.com', 'www.telstra.com.au', 'www.sasktel.com', 'www.xplore.ca', 'www.sec.gov'],
                   'news': ['www.rcrwireless.com', 'www.telecompetitor.com', 'www.lightreading.com']},
         overrides={'https://newswire.ca/news-releases/xplornet-acquires-spectrum-in-3500-mhz-auction-838724636.html': 'company'})
CODED_AT = '2026-12-11'
OVERRIDES = True
COUNTRIES = {
    'Canada': dict(
        restriction_instrument_type=V(['statute'], 'https://www.parl.ca/Content/Bills/451/Government/C-8/C-8_4/C-8_4.PDF', "Statutes of Canada 2026 c. 9 (Bill C-8, successor to C-26) amends the Telecommunications Act: Governor in Council order may prohibit a provider from using, or direct removal of, a specified person's products. Replaces the 2022 policy-statement coding"),
        restriction_bindingness=V('proposed', 'https://www.parl.ca/legisinfo/en/bill/45-1/c-8', 'coordinator 2026-12-11: the enabling statute is law (assented 2026-06-15; Statutes of Canada 2026 c. 9), but the prohibition on Huawei/ZTE operates only through a Governor in Council order and none was read, so the restriction on the designated vendors stays at the 2022 statement of intent (proposed); recode binding once an order naming them is read'),
    ),
    'Australia': dict(
        vendor_restriction_exists=ND("coordinator 2026-12-11: TSSR (Telecommunications Act Part 14) is a vendor-agnostic security duty; the 2025 CISC guidance says there is no list of vendors or countries, and the minister's 23 Aug 2018 5G guidance was not read, so no source read shows a restriction on designated vendors: ND (user rule: no 'yes' or 'no' without a source saying so)"),
        restriction_instrument_type=ND("coordinator 2026-12-11: TSSR (Telecommunications Act Part 14) is a vendor-agnostic security duty; the 2025 CISC guidance says there is no list of vendors or countries, and the minister's 23 Aug 2018 5G guidance was not read, so no source read shows a restriction on designated vendors: ND (user rule: no 'yes' or 'no' without a source saying so)"),
        restriction_bindingness=ND("coordinator 2026-12-11: TSSR (Telecommunications Act Part 14) is a vendor-agnostic security duty; the 2025 CISC guidance says there is no list of vendors or countries, and the minister's 23 Aug 2018 5G guidance was not read, so no source read shows a restriction on designated vendors: ND (user rule: no 'yes' or 'no' without a source saying so)"),
        restriction_scope=ND("coordinator 2026-12-11: TSSR (Telecommunications Act Part 14) is a vendor-agnostic security duty; the 2025 CISC guidance says there is no list of vendors or countries, and the minister's 23 Aug 2018 5G guidance was not read, so no source read shows a restriction on designated vendors: ND (user rule: no 'yes' or 'no' without a source saying so)"),
        rip_and_replace_deadline=ND("coordinator 2026-12-11: TSSR (Telecommunications Act Part 14) is a vendor-agnostic security duty; the 2025 CISC guidance says there is no list of vendors or countries, and the minister's 23 Aug 2018 5G guidance was not read, so no source read shows a restriction on designated vendors: ND (user rule: no 'yes' or 'no' without a source saying so)"),
        spectrum_award_mechanism=V(['auction'], 'https://www.rcrwireless.com/20210423/5g/five-australian-operators-secure-26mhz-spectrum-5g', '26 GHz auction April 2021; 3.4/3.7 GHz (2023) results not page-read, so mechanism coded from the 26 GHz auction only'),
    ),
}
OPERATORS = {
    'Canada|Bell': dict(
        spectrum_low=V({'mhz': None, 'label': '600 MHz, 700 MHz, 850 MHz: deployed, MHz per band not stated (partial)'}, 'https://www.bce.ca/cs-assets/2025-bce-annual-information-form.pdf-blt20614b86ec65e8b6', 'BCE 2025 AIF p.28: bands deployed; MHz not given per band (total >8.6 billion MHz-Pop, about 234 MHz per Canadian, all classes)'),
        spectrum_mid=V({'mhz': None, 'label': '3500 MHz + 3800 MHz: 3.5 billion MHz-Pop combined; 2300, 2500, 1900 MHz and AWS also deployed, MHz not stated (partial)'}, 'https://www.bce.ca/cs-assets/2025-bce-annual-information-form.pdf-blt20614b86ec65e8b6', 'BCE 2025 AIF p.28; MHz-Pop is not MHz, so mhz=None'),
        licenses=V([{'band': '3500 MHz', 'award': '2021', 'expiry': 'not stated', 'renewal': 'not stated'}, {'band': '3800 MHz', 'award': '2024-05-29', 'expiry': 'not stated', 'renewal': 'not stated'}, {'band': 'residual licences (63)', 'award': '2026-02', 'expiry': 'not stated', 'renewal': 'not stated'}], 'https://www.bce.ca/cs-assets/2025-bce-annual-information-form.pdf-blt20614b86ec65e8b6', 'BCE 2025 AIF p.28: 3500 MHz from the 2021 auction; 3800 MHz acquired 2024-05-29; 2026 residual auction provisional results announced 2026-02-06 (63 licences, band not stated). Expiry/renewal not stated (AIF: intends to renew existing licences)'),
    ),
    'Canada|Rogers': dict(
        spectrum_low=V({'mhz': None, 'label': '600 MHz: 20-40; 700 MHz: 24 (major markets); 850 MHz: 25 (varies by area) (partial)'}, 'https://about.rogers.com/wp-content/uploads/Rogers-2025-Annual-Report.pdf', 'Rogers 2025 Annual Report p.34 (as at 2025-12-31); 600 MHz given as a range and 700 MHz only for major markets, so no single national sum (mhz=None)'),
        spectrum_mid=V({'mhz': None, 'label': '1900 MHz: 60 (40-50 some areas); AWS 1700/2100: 20-40; 2500 MHz: 40 FDD + 20 TDD key areas; 3500 MHz: 60-80 urban (30 Edmonton); 3800 MHz: 20-40 urban; 2300 MHz via Orion JV (varies by area) (partial)'}, 'https://about.rogers.com/wp-content/uploads/Rogers-2025-Annual-Report.pdf', 'Rogers 2025 Annual Report p.34; holdings vary by area, so no single total (mhz=None). 2300 MHz is Orion, a 50% joint operation with Bell'),
        licenses=V([{'band': '3500 MHz', 'award': 'not stated', 'expiry': 'not stated', 'renewal': 'not stated'}, {'band': '3800 MHz', 'award': '2024', 'expiry': 'not stated', 'renewal': 'not stated'}, {'band': 'residual licences (30, mostly 3800 MHz)', 'award': '2026-02', 'expiry': 'not stated', 'renewal': 'not stated'}], 'https://about.rogers.com/wp-content/uploads/Rogers-2025-Annual-Report.pdf', 'Rogers 2025 Annual Report: 3800 MHz acquisition paid in 2024; February 2026 residual auction win of 30 licences. 3500 MHz award date and expiry not stated in the pages read'),
    ),
    'Canada|Telus': dict(
        spectrum_low=V({'mhz': None, 'label': '600 MHz, 700 MHz, 850 MHz: deployed, MHz per band not stated (partial)'}, 'https://www.sec.gov/Archives/edgar/data/868675/000110465926039249/tm2610149d2_ex99-1.pdf', 'TELUS 2025 Annual Report p.26 (average 270 MHz nationally across all classes, not split by class)'),
        spectrum_mid=V({'mhz': None, 'label': '3500 MHz + 3800 MHz: approx. 100 MHz nationally; 2300, 2500, 1900 MHz and AWS also deployed, MHz not stated (partial)'}, 'https://www.sec.gov/Archives/edgar/data/868675/000110465926013854/tu-20251231xex99d3.htm', 'TELUS 2025 AIF: covers 3500+3800 MHz only; other mid-band holdings not quantified, so mhz=None'),
        licenses=V([{'band': '3500 MHz', 'award': '2021', 'expiry': 'not stated', 'renewal': 'not stated'}, {'band': '3800 MHz (1,430 licences)', 'award': '2023-11', 'expiry': 'not stated', 'renewal': 'not stated'}], 'https://www.sec.gov/Archives/edgar/data/868675/000110465926013854/tu-20251231xex99d3.htm', 'TELUS 2025 AIF; 3500 MHz secured in 2021. Expiry/renewal not stated'),
    ),
    'Canada|SaskTel': dict(
        spectrum_mid=V({'mhz': None, 'label': '3500 MHz (2021) and 3800 MHz (2023, covering Saskatchewan); 2500 MHz subordinate licences from TELUS; MHz not stated (partial)'}, 'https://www.sasktel.com/about-us/news/2023/sasktel-invests-to-aquire-3800mhz-spectrum', 'SaskTel news release 2023-11-30; MHz not given'),
        licenses=V([{'band': '3500 MHz', 'award': '2021', 'expiry': 'not stated', 'renewal': 'not stated'}, {'band': '3800 MHz', 'award': '2023-11', 'expiry': 'not stated', 'renewal': 'not stated'}, {'band': '2500 MHz (subordinate licences from TELUS, Saskatchewan)', 'award': 'not stated', 'expiry': '2035-06-23', 'renewal': 'not stated'}], 'https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/node/2358', 'ISED decision on subordination of TELUS 2500 MHz licences to SaskTel; subordinate licence expiry 2035-06-23 per annex; SaskTel release for 3500/3800 MHz'),
    ),
    'Canada|Eastlink': dict(
        spectrum_low=V({'mhz': None, 'label': '700 MHz: 2x5 (746-751/777-782) in Newfoundland and Labrador (partial)'}, 'https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/node/2479', 'ISED subordination decision annex lists one Eastlink 700 MHz licence (NL); other 700 MHz areas not read, so mhz=None'),
        spectrum_mid=V({'mhz': None, 'label': 'AWS-1/AWS-3: 1720-1730/2120-2130 and 1730-1735/2130-2135 (Newfoundland and Labrador), 1755-1770/2155-2170 (Northern Ontario subdivision) (partial)'}, 'https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/node/2479', 'ISED decision annex; only the licences named in the subordination are known, so mhz=None'),
        licenses=V([{'band': '700 MHz (NL)', 'award': 'not stated', 'expiry': '2034-04-02', 'renewal': 'not stated'}, {'band': 'AWS-1/AWS-3 (NL)', 'award': 'not stated', 'expiry': '2038-12-14', 'renewal': 'not stated'}, {'band': 'AWS-3 (Northern Ontario subdivision)', 'award': 'not stated', 'expiry': '2038-12-14', 'renewal': 'not stated'}], 'https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/node/2479', 'ISED annex expiry dates; award dates and renewal terms not stated'),
    ),
    'Canada|Freedom Mobile / Vidéotron': dict(
        spectrum_mid=V({'mhz': None, 'label': '3800 MHz: 305 blocks (2024); other mid-band holdings not read (partial)'}, 'https://www.sec.gov/Archives/edgar/data/890746/000110465925075021/tm2519902d1_6k.htm', 'Vidéotron 6-K (Q2 2025): Freedom is wholly owned by Vidéotron and was folded into it 2025-12-31 per CRTC chart; blocks not converted to MHz'),
        licenses=V([{'band': '3800 MHz (305 blocks)', 'award': '2024-05-29', 'expiry': 'not stated', 'renewal': 'not stated'}], 'https://www.sec.gov/Archives/edgar/data/890746/000110465925075021/tm2519902d1_6k.htm', 'Vidéotron 6-K; expiry/renewal not stated'),
    ),
    'Canada|Xplornet': dict(
        spectrum_low=V({'mhz': None, 'label': '600 MHz, 700 MHz: held, MHz not stated (partial)'}, 'https://newswire.ca/news-releases/xplornet-acquires-spectrum-in-3500-mhz-auction-838724636.html', 'Xplornet (Xplore) 2021 release; MHz not stated'),
        spectrum_mid=V({'mhz': None, 'label': '3500 MHz: 99 licence areas; 2500 MHz and AWS-1 also held, MHz not stated (partial)'}, 'https://newswire.ca/news-releases/xplornet-acquires-spectrum-in-3500-mhz-auction-838724636.html', 'Xplornet release 2021-07-30; MHz not stated'),
        licenses=V([{'band': '3500 MHz (99 licence areas)', 'award': '2021-07', 'expiry': 'not stated', 'renewal': 'not stated'}], 'https://newswire.ca/news-releases/xplornet-acquires-spectrum-in-3500-mhz-auction-838724636.html', 'Xplornet release; expiry/renewal not stated'),
    ),
    'United States|C Spire': dict(
        spectrum_mid=V({'mhz': None, 'label': '3.7 GHz C-band: licences won in FCC Auction 107 (count and MHz not stated) (partial)'}, 'https://www.lightreading.com/5g/verizon-atandt-t-mobile-here-are-c-band-auction-results-/d/d-id/767661', 'Light Reading winners table (C-band auction): C Spire licensee Cellular South Licenses, LLC, $49,850,284; no licence count or MHz given'),
        licenses=V([{'band': '3.7 GHz C-band', 'award': 'not stated', 'expiry': 'not stated', 'renewal': 'not stated'}], 'https://www.lightreading.com/5g/verizon-atandt-t-mobile-here-are-c-band-auction-results-/d/d-id/767661', 'award date, expiry, renewal not stated on the page'),
    ),
    'United States|Cellcom': dict(
        spectrum_low=V({'mhz': None, 'label': '600 MHz and 850 MHz: held, MHz not stated (partial)'}, 'https://www.lightreading.com/5g/from-invention-of-telephone-to-5g-nsight-perseveres/d/d-id/775302', 'Light Reading on Nsight/Cellcom; Telecompetitor: seven 600 MHz licences won in 2017; MHz not stated'),
        spectrum_mid=V({'mhz': None, 'label': 'C-band 3.7 GHz ($5.4M) and 3.45-3.55 GHz ($4.7M) licences, MHz not stated (partial)'}, 'https://www.lightreading.com/5g/from-invention-of-telephone-to-5g-nsight-perseveres/d/d-id/775302', 'Light Reading: spend only; licence count and MHz not stated'),
        spectrum_high=V({'mhz': None, 'label': '28 GHz: licences in six Wisconsin counties; 24 GHz: two licences (partial)'}, 'https://www.telecompetitor.com/cellcom-spends-nearly-1-million-on-wisconsin-5g-spectrum/', 'Telecompetitor; MHz not stated; 37/39/47 GHz holdings (Light Reading mentions mmWave bought 2019) not read'),
        licenses=V([{'band': '600 MHz (7 licences)', 'award': '2017-04', 'expiry': 'not stated', 'renewal': 'not stated'}, {'band': '3.7 GHz C-band', 'award': 'not stated', 'expiry': 'not stated', 'renewal': 'not stated'}, {'band': '3.45 GHz (Auction 110)', 'award': 'not stated', 'expiry': 'not stated', 'renewal': 'not stated'}, {'band': '28 GHz (six WI counties)', 'award': 'not stated', 'expiry': 'not stated', 'renewal': 'not stated'}, {'band': '24 GHz (2 licences)', 'award': 'not stated', 'expiry': 'not stated', 'renewal': 'not stated'}], 'https://www.lightreading.com/5g/from-invention-of-telephone-to-5g-nsight-perseveres/d/d-id/775302', '600 MHz win from Telecompetitor (winner list 13 April 2017); award dates for other bands not stated; expiry/renewal not stated'),
    ),
    'Australia|Telstra': dict(
        spectrum_high=V({'mhz': None, 'label': '26 GHz: 1,000 MHz in all major cities and regional areas where sold (2021 auction); 28 GHz and other bands not read (partial)'}, 'https://www.rcrwireless.com/20210423/5g/five-australian-operators-secure-26mhz-spectrum-5g', 'RCR Wireless on the ACMA 26 GHz auction (April 2021); holdings vary by area and 28 GHz is not covered, so mhz=None'),
        licenses=V([{'band': '26 GHz', 'award': '2021-04', 'expiry': '2036', 'renewal': '15-year term; renewal not stated'}], 'https://www.rcrwireless.com/20210423/5g/five-australian-operators-secure-26mhz-spectrum-5g', 'RCR Wireless; licences come into force later in 2021'),
    ),
    'Australia|Optus': dict(
        spectrum_high=V({'mhz': None, 'label': '26 GHz: 800 MHz in Sydney, Melbourne, Brisbane, Perth, Adelaide, Canberra and some regional areas; 600 MHz in Hobart and Margaret River (2021 auction) (partial)'}, 'https://www.rcrwireless.com/20210423/5g/five-australian-operators-secure-26mhz-spectrum-5g', 'RCR Wireless on the ACMA 26 GHz auction (April 2021); holdings vary by area and 28 GHz is not covered, so mhz=None'),
        licenses=V([{'band': '26 GHz', 'award': '2021-04', 'expiry': '2036', 'renewal': '15-year term; renewal not stated'}], 'https://www.rcrwireless.com/20210423/5g/five-australian-operators-secure-26mhz-spectrum-5g', 'RCR Wireless; licences come into force later in 2021'),
    ),
    'Australia|Vodafone': dict(
        spectrum_high=V({'mhz': None, 'label': '26 GHz: 400 MHz in Sydney, Melbourne, Perth; 600 MHz in Brisbane and all other areas (2021 auction, bidder named TPG Telecom) (partial)'}, 'https://www.rcrwireless.com/20210423/5g/five-australian-operators-secure-26mhz-spectrum-5g', "RCR Wireless on the ACMA 26 GHz auction (April 2021); holdings vary by area and 28 GHz is not covered, so mhz=None; Vodafone Australia is TPG Telecom's mobile brand"),
        licenses=V([{'band': '26 GHz', 'award': '2021-04', 'expiry': '2036', 'renewal': '15-year term; renewal not stated'}], 'https://www.rcrwireless.com/20210423/5g/five-australian-operators-secure-26mhz-spectrum-5g', 'RCR Wireless; licences come into force later in 2021'),
    ),
}
