"""Spectrum/restrictions batch spectrum04: Russia, Serbia, Slovenia, Tajikistan, Ukraine, Uzbekistan (20 non-core operators).
Notes: Slovenia AKOS per-operator results are images (not readable), so only licences for A1/Telekom/Telemach (named as
700 MHz winners, 15-year term) are coded; mid-band ND. Serbia RATEL 2025 auction: per-operator MHz not published in any
source read (EC 5G Observatory gives only prices); licence term from CMS. Ukraine: no 5G-band (3.4-3.8 GHz) auction found
(NCEC said it would wait for the end of the war); the Nov 2024 2100/2300/2600 MHz auction is coded as partial mid-band.
Vendor restriction: Serbia no (CMS: no formal legal restrictions; the 2020 Serbia-Kosovo US-brokered commitment is not a
legal restriction); Slovenia ND (ZEKom-2 high-risk vendor wording and the 5G decree were not readable: sta.si/sloveniatimes
block fetches, CMS only mentions the Clean Network declaration); Ukraine ND (CMS: no specific comments); Russia, Tajikistan,
Uzbekistan ND (no source on the regime read; Russian 4.63-4.99 GHz reports found only on LinkedIn/Izvestia snippets, not page-read).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schema import V, ND, register
register(domains={'government': ['akos-rs.si', 'www.akos-rs.si', 'digital-strategy.ec.europa.eu'], 'research_industry_group': ['cms.law'],
                  'news': ['developingtelecoms.com', 'www.developingtelecoms.com']})
CODED_AT = '2026-12-11'
NOREG = "no source describing the national high-risk-vendor regime was found (page-read)"
AK = 'https://akos-rs.si/en/akos-for-media/press-releases/news/results-of-multiband-auction'
EC = 'https://digital-strategy.ec.europa.eu/en/miscellaneous/serbia-5g-licences-awarded-yettel-telekom-serbia-and-a1'
CS = 'https://cms.law/en/int/expert-guides/cms-expert-guide-to-5g-regulation-and-law/serbia'
DT = 'https://developingtelecoms.com/telecom-business/telecom-regulation/17647-ukrainian-telcos-spend-us-67-7m-on-new-spectrum.html'
ND_OP = lambda why: dict(spectrum_low=ND(why), spectrum_mid=ND(why), spectrum_high=ND(why), licenses=ND(why))
COUNTRIES = {
    'Russia': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('GKRCh decisions not page-read; only unofficial snippets (LinkedIn, Izvestia) conflict on auction vs administrative assignment')),
    'Serbia': dict(
        vendor_restriction_exists=V('no', CS, 'CMS guide (Mar 2025): "There are no formal legal restrictions." The 2020 Serbia-Kosovo commitment on untrusted vendors is an agreement, not a restriction on operators'),
        spectrum_award_mechanism=V(['auction'], EC, 'RATEL multi-band auction 3-7 November 2025 (694-790 MHz ... 3400-3800 MHz); licences awarded to Yettel, Telekom Serbia, A1'),
    ),
    'Slovenia': dict(
        vendor_restriction_exists=ND('CMS guide only notes the Clean Network declaration; the ZEKom-2 / 5G risk decree provisions were not readable (sta.si, sloveniatimes.com block fetches)'),
        spectrum_award_mechanism=V(['auction'], AK, 'AKOS: results of the 2021 multiband public auction (700 MHz, 1500 MHz, 2100 MHz, 2300 MHz, 3600 MHz, 26 GHz)'),
    ),
    'Tajikistan': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no regulator or trade-press source on the 5G assignment read')),
    'Ukraine': dict(
        vendor_restriction_exists=ND('CMS guide: no specific comments on Chinese technology, and no instrument described; no source on a vendor ban read'),
        spectrum_award_mechanism=ND('no 5G-band (3.4-3.8 GHz) award found; the Nov 2024 auction covered 2100/2300/2600 MHz only'),
    ),
    'Uzbekistan': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no regulator decision on 5G assignment found')),
}
OPERATORS = {}
for k in ['Russia|MTS','Russia|MegaFon','Russia|Beeline','Russia|T2','Tajikistan|Tcell','Tajikistan|MegaFon','Tajikistan|Babilon Mobile',
          'Uzbekistan|Ucell','Uzbekistan|Uzbektelecom','Uzbekistan|Mobiuz']:
    OPERATORS[k] = ND_OP('no regulator or operator source on band holdings page-read for this country')

SLV = lambda: V([dict(band='700 MHz (multiband auction)', award='2021-04', expiry='2036', renewal='extension possible under the new electronic communications law, for a fee')], AK,
                'AKOS: 700 MHz winners include A1 Slovenija, Telekom Slovenije and Telemach; all frequencies assigned for 15 years (expiry computed from 2021 award)')
for k in ['Slovenia|A1', 'Slovenia|Telekom', 'Slovenia|Telemach']:
    OPERATORS[k] = dict(spectrum_low=ND('AKOS per-operator result tables are images, not readable'), spectrum_mid=ND('AKOS per-operator result tables are images, not readable'),
                        spectrum_high=ND('AKOS per-operator result tables are images, not readable'), licenses=SLV())
OPERATORS['Slovenia|T-2'] = ND_OP('AKOS per-operator result tables are images, not readable; T-2 not named in the readable text')
SL = lambda: V([dict(band='multi-band incl. 3400-3800 MHz (per-operator bands not published)', award='2025-11', expiry='2047-03', renewal='possible renewal')], CS,
               'CMS: auction licences "valid until March 2047 with possibility of renewal"; RATEL awarded licences to Yettel, Telekom Serbia and A1 (EC 5G Observatory, 14 Nov 2025)')
for k in ['Serbia|A1', 'Serbia|Yettel', 'Serbia|mts']:
    OPERATORS[k] = dict(spectrum_low=ND('RATEL per-operator lot results not read; EC page gives only prices'), spectrum_mid=ND('RATEL per-operator lot results not read; EC page gives only prices'),
                        spectrum_high=ND('RATEL per-operator lot results not read'), licenses=SL())
def ua(label, quote, extra=''):
    return dict(spectrum_low=ND('no per-operator source read for sub-1 GHz'),
                spectrum_mid=V(dict(mhz=None, label=label), DT, quote),
                spectrum_high=ND('no per-operator source read'),
                licenses=V([dict(band=label.replace(' (partial)', ''), award='2024-11', expiry='2039', renewal='not stated')], DT, 'licences good for 15 years (expiry computed from Nov 2024 award); 2100/2300/2600 MHz auction, not a 3.6 GHz award'))
OPERATORS['Ukraine|Kyivstar'] = ua('2100 MHz: 2x5 (1940-1945/2130-2135); 2300 MHz: 40 (2355-2395); earlier holdings not totalled (partial)', 'Kyivstar bought two lots of spectrum in the 1940-1945/2130-2135 MHz and 2355-2395 MHz bands')
OPERATORS['Ukraine|Vodafone'] = ua('2100 MHz: 2x5 (1945-1950/2135-2140); 2600 MHz: 35 (2575-2610); earlier holdings not totalled (partial)', 'Vodafone Ukraine also bought two lots in the 1945-1950/2135-2140 MHz and 2575-2610 MHz bands')
OPERATORS['Ukraine|lifecell'] = ua('2100 MHz: 2x5 (1935-1940/2125-2130); earlier holdings not totalled (partial)', 'Lifecell took the fifth lot for the 1935-1940/2125-2130 MHz bands.')
