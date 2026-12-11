"""Spectrum/restrictions batch spectrum03: 10 countries, 19 non-core operators + Romania (country entry, Telekom Romania Mobile).
Notes: regulator tables mostly unreachable (ancom.ro/anrceti.md fail certificate/redirect; arka.am, news.am 403), so
spectrum rests on regulator press releases (EKIP, ComCom Georgia), operator pages (Vodafone Albania, Tele2) and trade
press (Developing Telecoms). Band MHz are partial unless a source gives the full holding. Vendor restriction: Romania yes
(Law 163/2021, CMS guide), Montenegro no (CMS guide); other countries ND (no source describing the national regime read;
North Macedonia/Albania/Georgia/Moldova US Clean Network MoUs are not restrictions; Latvia 2020 US declaration is
non-binding). Moldova (ANRCETI 2025 auction), Armenia, Belarus, Kazakhstan per-operator: ND, see reasons.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schema import V, ND, register
register(domains={'government': ['ekip.me', 'comcom.ge', 'www.comcom.ge'], 'company': ['vodafone.al', 'www.vodafone.al', 'tele2.com', 'www.tele2.com'],
                  'research_industry_group': ['cms.law'], 'news': ['eng.lsm.lv']})
CODED_AT = '2026-12-11'
NOREG = "no source describing the national high-risk-vendor regime was found (page-read)"
COUNTRIES = {
    'Albania': dict(
        vendor_restriction_exists=ND('CMS guide only says "restrictions on high-risk suppliers" without naming an instrument; the US Clean Network MoU is not a restriction; no act read'),
        spectrum_award_mechanism=V(['auction'], 'https://www.vodafone.al/en/per-median/lajmerime/-vodafone-albania-fiton-spektrin-e-kerkuar-3400-3800-mhz-hapet-frekuenca-5gnbsp/', 'Vodafone Albania: new 3400-3800 MHz spectrum won in the latest auction run by AKEP'),
    ),
    'Armenia': dict(
        vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=ND('PSRC award pages not readable (arka.am, news.am 403)'),
    ),
    'Belarus': dict(
        vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=ND('no regulator source on the 5G assignment read'),
    ),
    'Georgia': dict(
        vendor_restriction_exists=ND(NOREG + '; Georgia signed a US Clean Network MoU, not a restriction'),
        spectrum_award_mechanism=V(['auction'], 'https://comcom.ge/en/yvela-siaxle/all-three-major-operators-will-supply-5g-services.page', 'ComCom 5G auctions 2023, 2024, 2025 (third auction, 11 lots, lot N1 sold)'),
    ),
    'Kazakhstan': dict(
        vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=V(['auction'], 'https://developingtelecoms.com/telecom-business/telecom-regulation/14369-kazakhtelecom-units-bag-all-available-spectrum-in-5g-auction.html', 'Developing Telecoms: 3600-3700 and 3700-3800 MHz lots sold in the 5G auction (reserve KZT1.76 billion each, final bids KZT62.7 and 93.4 billion)'),
    ),
    'Latvia': dict(
        vendor_restriction_exists=ND('only a non-binding 2020 US-Latvia 5G declaration found (LSM); no statute or decision read, and no recent source on the regime'),
        spectrum_award_mechanism=V(['auction'], 'https://www.tele2.com/media/news/2021/tele2-wins-latvian-5g-frequencies/', 'Tele2: 700 MHz block won in the first part of the Latvian 700 MHz spectrum auction'),
    ),
    'Moldova': dict(
        vendor_restriction_exists=ND(NOREG + '; US Clean Network MoU is not a restriction'),
        spectrum_award_mechanism=ND('ANRCETI 2025 award page unreachable (redirects); only aggregator results seen'),
    ),
    'Montenegro': dict(
        vendor_restriction_exists=V('no', 'https://cms.law/en/int/expert-guides/cms-expert-guide-to-5g-regulation-and-law/montenegro', 'CMS guide: "There are no legislative restrictions on the possible use of Chinese technology"; government made no specific comments on 5G cybersecurity'),
        spectrum_award_mechanism=V(['auction'], 'https://ekip.me/media/documents/1676466354_Saopstenje_za_javnost_14042023.PDF', 'EKIP press release 15 Feb 2023: public auction (spectrum auction) 20-27 Dec 2022 for 700 MHz, 3.6 GHz and 26 GHz'),
    ),
    'North Macedonia': dict(
        vendor_restriction_exists=ND('CMS guide describes supplier risk assessment and a list of critical components but no restriction instrument; the 2020 Clean Network MoU is not a restriction'),
        spectrum_award_mechanism=V(['auction'], 'https://cms.law/en/int/expert-guides/cms-expert-guide-to-5g-regulation-and-law/5g-regulation-and-law-in-north-macedonia', 'CMS guide: "The licences will go to the highest bidder in each category"'),
    ),
    'Romania': dict(
        vendor_restriction_exists=V('yes', 'https://cms.law/en/int/expert-guides/cms-expert-guide-to-5g-regulation-and-law/romania', 'Law no. 163/2021 ("5G Law"): providers "must only use 5G technologies, equipment and software from authorised manufacturers/providers"; authorisation by the Prime Minister on CSAT recommendation'),
        restriction_instrument_type=V(['statute'], 'https://cms.law/en/int/expert-guides/cms-expert-guide-to-5g-regulation-and-law/romania', 'Law no. 163/2021; authorisation is a prime-ministerial decision on CSAT opinion (core panel also lists administrative_designation, from the Huawei refusal, not confirmed here)'),
        restriction_bindingness=V('binding', 'https://cms.law/en/int/expert-guides/cms-expert-guide-to-5g-regulation-and-law/romania', 'fines of 1-5% of turnover for non-compliance'),
        restriction_scope=V(['core', 'ran'], 'https://cms.law/en/int/expert-guides/cms-expert-guide-to-5g-regulation-and-law/romania', 'applies to "all manufacturers/providers of technology, equipment and software"; grace periods distinguish network core products from the rest of the network'),
        rip_and_replace_deadline=ND('CMS gives 30 Jun 2028 (core) / 30 Jun 2030 (network) only in a 2024 DRAFT amendment; enacted deadlines not read, core panel has none'),
        spectrum_award_mechanism=V(['auction'], 'https://cms.law/en/int/expert-guides/cms-expert-guide-to-5g-regulation-and-law/romania', 'CMS guide: ANCOM "set up a competitive selection process" with bid increments (2022 5G tender, multi-round auction); operators Orange, Vodafone, Digi won'),
    ),
}
OPERATORS = {
    'Albania|Vodafone Albania': dict(
        spectrum_low=ND('no per-operator source read'),
        spectrum_mid=V(dict(mhz=None, label='3400-3800 MHz: block size not stated (partial)'), 'https://www.vodafone.al/en/per-median/lajmerime/-vodafone-albania-fiton-spektrin-e-kerkuar-3400-3800-mhz-hapet-frekuenca-5gnbsp/', 'Vodafone Albania: won spectrum in 3400-3800 MHz bands in the AKEP auction'),
        spectrum_high=ND('AKEP results table not read; no mmWave source'),
        licenses=V([dict(band='3400-3800 MHz', award='2024-11', expiry='2039', renewal='not stated')], 'https://www.vodafone.al/en/per-median/lajmerime/-vodafone-albania-fiton-spektrin-e-kerkuar-3400-3800-mhz-hapet-frekuenca-5gnbsp/', 'announcement dated 25.11.2024; licence valid until 2039'),
    ),
    'Albania|One Albania': dict(
        spectrum_low=ND('no per-operator source read'),
        spectrum_mid=ND('no source read gives One Albania 3.5 GHz holding'),
        spectrum_high=ND('no per-operator source read'),
        licenses=ND('no per-operator source read'),
    ),
    'Armenia|MTS': dict(
        spectrum_low=ND('no per-operator source read'),
        spectrum_mid=ND('PSRC assignment table not readable (arka.am and news.am returned 403)'),
        spectrum_high=ND('no per-operator source read'),
        licenses=ND('no per-operator source read'),
    ),
    'Armenia|UCOM': dict(
        spectrum_low=ND('no per-operator source read'),
        spectrum_mid=ND('PSRC assignment table not readable'),
        spectrum_high=ND('no per-operator source read'),
        licenses=ND('no per-operator source read'),
    ),
    'Belarus|beCloud': dict(
        spectrum_low=ND('no regulator or operator source on band holdings read'),
        spectrum_mid=ND('no regulator or operator source on band holdings read (aggregator listings excluded)'),
        spectrum_high=ND('no per-operator source read'),
        licenses=ND('no per-operator source read'),
    ),
    'Belarus|life:)': dict(
        spectrum_low=ND('no regulator or operator source on band holdings read'),
        spectrum_mid=ND('no regulator or operator source on band holdings read (aggregator listings excluded)'),
        spectrum_high=ND('no per-operator source read'),
        licenses=ND('no per-operator source read'),
    ),
    'Belarus|MTS': dict(
        spectrum_low=ND('no regulator or operator source on band holdings read'),
        spectrum_mid=ND('no regulator or operator source on band holdings read (aggregator listings excluded)'),
        spectrum_high=ND('no per-operator source read'),
        licenses=ND('no per-operator source read'),
    ),
    'Georgia|Cellfie': dict(
        spectrum_low=V(dict(mhz=None, label='700 MHz: block size not stated (partial)'), 'https://www.comcom.ge/en/yvela-siaxle/cellfie-mobile-wins-the-5g-auction.page', 'ComCom: Cellfie won 700 MHz and 3400-3600 MHz'),
        spectrum_mid=V(dict(mhz=None, label='3400-3600 MHz (partial)'), 'https://www.comcom.ge/en/yvela-siaxle/cellfie-mobile-wins-the-5g-auction.page', 'ComCom: 700 MHz and 3400-3600 MHz frequency ranges'),
        spectrum_high=ND('no mmWave award source read'),
        licenses=V([dict(band='700 MHz; 3400-3600 MHz', award='2023-08', expiry='not stated', renewal='not stated')], 'https://www.comcom.ge/en/yvela-siaxle/cellfie-mobile-wins-the-5g-auction.page', 'ComCom page dated 17 Aug 2023; term not stated'),
    ),
    'Georgia|MagtiCom': dict(
        spectrum_low=V(dict(mhz=None, label='700 MHz: block size not stated (partial)'), 'https://comcom.ge/en/yvela-siaxle/magticom-wins-the-second-5g-auction.page', 'ComCom: 700 MHz and 3410-3710 MHz'),
        spectrum_mid=V(dict(mhz=None, label='3410-3710 MHz (partial)'), 'https://comcom.ge/en/yvela-siaxle/magticom-wins-the-second-5g-auction.page', 'ComCom: combined lot N1'),
        spectrum_high=ND('no mmWave award source read'),
        licenses=V([dict(band='700 MHz; 3410-3710 MHz', award='2024-10', expiry='2039', renewal='not stated')], 'https://comcom.ge/en/yvela-siaxle/magticom-wins-the-second-5g-auction.page', 'page dated 18 Oct 2024; licence for a period of 15 years (expiry computed from award)'),
    ),
    'Georgia|Silknet': dict(
        spectrum_low=V(dict(mhz=None, label='700 MHz: block size not stated (partial)'), 'https://comcom.ge/en/yvela-siaxle/all-three-major-operators-will-supply-5g-services.page', 'ComCom: lot N1, 700 MHz and 3400-3800 MHz'),
        spectrum_mid=V(dict(mhz=None, label='3400-3800 MHz (partial)'), 'https://comcom.ge/en/yvela-siaxle/all-three-major-operators-will-supply-5g-services.page', 'ComCom third auction, lot N1'),
        spectrum_high=ND('no mmWave award source read'),
        licenses=V([dict(band='700 MHz; 3400-3800 MHz', award='2025-06', expiry='not stated', renewal='not stated')], 'https://comcom.ge/en/yvela-siaxle/all-three-major-operators-will-supply-5g-services.page', 'third auction, page dated 27 Jun 2025'),
    ),
    'Kazakhstan|Kcell': dict(
        spectrum_low=ND('no per-operator source read'),
        spectrum_mid=V(dict(mhz=None, label='3600-3800 MHz: held via Kcell/Mobile Telecom Service consortium, split not stated (partial)'), 'https://developingtelecoms.com/telecom-business/telecom-regulation/14369-kazakhtelecom-units-bag-all-available-spectrum-in-5g-auction.html', 'consortium of Kazakhtelecom subsidiaries Kcell and Mobile Telecom Service (Tele2-Altel) won both 100 MHz lots; per-operator split not stated'),
        spectrum_high=ND('no per-operator source read'),
        licenses=ND('licence terms not stated in the source read'),
    ),
    'Kazakhstan|Tele2': dict(
        spectrum_low=ND('no per-operator source read'),
        spectrum_mid=V(dict(mhz=None, label='3600-3800 MHz: held via Kcell/Mobile Telecom Service consortium, split not stated (partial)'), 'https://developingtelecoms.com/telecom-business/telecom-regulation/14369-kazakhtelecom-units-bag-all-available-spectrum-in-5g-auction.html', 'consortium of Kazakhtelecom subsidiaries Kcell and Mobile Telecom Service (Tele2-Altel) won both 100 MHz lots; per-operator split not stated'),
        spectrum_high=ND('no per-operator source read'),
        licenses=ND('licence terms not stated in the source read'),
    ),
    'Latvia|LMT': dict(
        spectrum_low=ND('no per-operator source read'),
        spectrum_mid=V(dict(mhz=None, label='3750-3775 MHz: 25 (partial)'), 'https://www.developingtelecoms.com/telecom-business/telecom-regulation/15777-lmt-and-tele2-bag-5g-spectrum-in-latvia.html', 'LMT won 3750-3775 MHz; earlier 3.5 GHz holdings not covered'),
        spectrum_high=ND('no per-operator source read'),
        licenses=V([dict(band='3750-3775 MHz', award='2024-01-01', expiry='2043-12-31', renewal='not stated')], 'https://www.developingtelecoms.com/telecom-business/telecom-regulation/15777-lmt-and-tele2-bag-5g-spectrum-in-latvia.html', 'licence 20-year period 1 Jan 2024 to 31 Dec 2043'),
    ),
    'Latvia|Tele2': dict(
        spectrum_low=V(dict(mhz=None, label='700 MHz: 2x10 (703-713/758-768) (partial)'), 'https://www.tele2.com/media/news/2021/tele2-wins-latvian-5g-frequencies/', 'Tele2 700 MHz block'),
        spectrum_mid=V(dict(mhz=None, label='3775-3800 MHz: 25 (partial)'), 'https://www.developingtelecoms.com/telecom-business/telecom-regulation/15777-lmt-and-tele2-bag-5g-spectrum-in-latvia.html', 'Tele2 won 3775-3800 MHz; Tele2 also holds earlier 3.6 GHz spectrum (amount not read)'),
        spectrum_high=ND('no per-operator source read'),
        licenses=V([dict(band='700 MHz', award='2022-02-01', expiry='2042-01-31', renewal='not stated'), dict(band='3775-3800 MHz', award='2024-01-01', expiry='2043-12-31', renewal='not stated')], 'https://www.tele2.com/media/news/2021/tele2-wins-latvian-5g-frequencies/', '700 MHz licence 1 Feb 2022 to 31 Jan 2042; 3775-3800 MHz per Developing Telecoms'),
    ),
    'Latvia|Bite': dict(
        spectrum_low=ND('no per-operator source read'),
        spectrum_mid=ND('no source read gives Bite holdings'),
        spectrum_high=ND('no per-operator source read'),
        licenses=ND('no per-operator source read'),
    ),
    'Moldova|Orange Moldova': dict(
        spectrum_low=ND('ANRCETI 2025 results page unreachable (redirects); only an aggregator table seen'),
        spectrum_mid=ND('ANRCETI results unreachable'),
        spectrum_high=ND('no per-operator source read'),
        licenses=ND('no per-operator source read'),
    ),
    'Montenegro|Crnogorski Telekom': dict(
        spectrum_low=V(dict(mhz=None, label='700 MHz: 2x10 (partial)'), 'https://www.developingtelecoms.com/telecom-business/telecom-regulation/14373-crnogorski-telekom-mtel-and-one-win-in-montenegro-s-5g-auctions.html', '2x10 MHz 700 MHz block; earlier 800/900 MHz awards not totalled'),
        spectrum_mid=V(dict(mhz=None, label='3.6 GHz: 140 (partial)'), 'https://www.developingtelecoms.com/telecom-business/telecom-regulation/14373-crnogorski-telekom-mtel-and-one-win-in-montenegro-s-5g-auctions.html', 'single 140 MHz block of 3.6 GHz; earlier 2-2.6 GHz awards not totalled'),
        spectrum_high=V(dict(mhz=0, label='none held'), 'https://www.developingtelecoms.com/telecom-business/telecom-regulation/14373-crnogorski-telekom-mtel-and-one-win-in-montenegro-s-5g-auctions.html', '26 GHz band: no operator won any block'),
        licenses=V([dict(band='700 MHz; 3.6 GHz', award='2023-02-09', expiry='2038-02', renewal='not stated')], 'https://ekip.me/media/documents/1676466354_Saopstenje_za_javnost_14042023.PDF', 'permits granted by Agency Council 9 Feb 2023, valid 15 years (expiry computed)'),
    ),
    'Montenegro|One': dict(
        spectrum_low=V(dict(mhz=None, label='700 MHz: 2x10 (partial)'), 'https://www.developingtelecoms.com/telecom-business/telecom-regulation/14373-crnogorski-telekom-mtel-and-one-win-in-montenegro-s-5g-auctions.html', '2x10 MHz of 700 MHz'),
        spectrum_mid=V(dict(mhz=None, label='3.6 GHz: 120 (partial)'), 'https://www.developingtelecoms.com/telecom-business/telecom-regulation/14373-crnogorski-telekom-mtel-and-one-win-in-montenegro-s-5g-auctions.html', '120 MHz of 3.6 GHz; earlier awards not totalled'),
        spectrum_high=V(dict(mhz=0, label='none held'), 'https://www.developingtelecoms.com/telecom-business/telecom-regulation/14373-crnogorski-telekom-mtel-and-one-win-in-montenegro-s-5g-auctions.html', '26 GHz band: no operator won any block'),
        licenses=V([dict(band='700 MHz; 3.6 GHz', award='2023-02-09', expiry='2038-02', renewal='not stated')], 'https://ekip.me/media/documents/1676466354_Saopstenje_za_javnost_14042023.PDF', 'permits granted 9 Feb 2023, valid 15 years (expiry computed)'),
    ),
    'North Macedonia|Telekom': dict(
        spectrum_low=ND('no per-operator source read'),
        spectrum_mid=ND('CMS guide names Macedonian Telecom as an awardee but gives no band or MHz; AEK decisions not read'),
        spectrum_high=ND('no per-operator source read'),
        licenses=V([dict(band='not stated', award='not stated', expiry='not stated', renewal='extendable for another five years')], 'https://cms.law/en/int/expert-guides/cms-expert-guide-to-5g-regulation-and-law/5g-regulation-and-law-in-north-macedonia', 'CMS: 15-year licences that can be extended for another five years; operator-specific bands not stated'),
    ),
    'Romania|Telekom Romania Mobile': dict(
        spectrum_low=ND('Telekom Romania Mobile did not take part in the 2022 ANCOM auction; no other holding source read'),
        spectrum_mid=ND('did not bid in the 2022 3400-3800 MHz auction; other holdings not read'),
        spectrum_high=ND('no per-operator source read'),
        licenses=ND('no 5G licence read; did not bid in 2022 auction'),
    ),
}
