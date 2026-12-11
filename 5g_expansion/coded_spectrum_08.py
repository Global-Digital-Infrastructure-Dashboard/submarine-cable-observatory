"""Spectrum/restrictions batch spectrum08: Seychelles, Somalia, South Africa, Tanzania, Togo, Tunisia, Uganda, Zambia, Zimbabwe (23 non-core operators).
Notes: South Africa from the ICASA 2022 auction (ICASA's page gives only the unsold lot; per-operator MHz from TechCentral quoting
ICASA's results; ICASA's results PDF not fetched). Tanzania: TCRA PDFs refuse fetches (blocked), so 2022 per-operator blocks come from
Connecting Africa (block sizes not stated) and the July 2025 3.6-3.8 GHz winners are ND (unnamed in readable sources). Uganda from UCC's
own 5 June 2023 results (read via PDF); Tunisia from Developing Telecoms + Webdo (JORT decrees). Zambia only Airtel's 2022 purchase read
(split between 800/2600 not stated); MTN Zambia ND. Somalia: Hormuud band list only (no MHz); Telesom/Somtel ND. Togo, Seychelles, Zimbabwe
ND (no regulator or press page on band holdings read). Vendor restriction: South Africa 'no' (CMS: no outright bans), others ND (no source read).
Comsol, Afrihost ND (no source says they hold nothing / retail on a named network).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schema import V, ND, register
register(domains={'government': ['icasa.org.za', 'www.icasa.org.za', 'ucc.co.ug', 'www.ucc.co.ug'],
                  'research_industry_group': ['cms.law'],
                  'news': ['techcentral.co.za', 'connectingafrica.com', 'developingtelecoms.com', 'www.developingtelecoms.com', 'webdo.tn', 'www.webdo.tn']})
CODED_AT = '2026-12-11'
LOG = []
def v(op, field, claim, url, quote, val):
    LOG.append((op, field, claim, url, quote)); return V(val, url, quote)
IC = 'https://icasa.org.za/news/2022/icasa-concludes-successful-spectrum-auction-and-collects-more-than-r14-4-billion-proceeds'
TC = 'https://techcentral.co.za/mtn-vodacom-spend-big-in-spectrum-auction/208947/'
CMS = 'https://cms.law/en/int/expert-guides/cms-expert-guide-to-5g-regulation-and-law/south-africa'
CA22 = 'https://connectingafrica.com/regulation/tanzania-rakes-in-us-187-5m-from-spectrum-auction'
UCC = 'https://www.ucc.co.ug/wp-content/uploads/2023/11/RESULTS-OF-THE-MULTI-BAND-RADIO-FREQUENCY-05.-JUNE.-2023.pdf'
DTU = 'https://developingtelecoms.com/telecom-business/telecom-regulation/15204-mtn-and-airtel-win-big-in-uganda-s-5g-spectrum-awards.html'
DTT = 'https://developingtelecoms.com/telecom-business/operator-news/17697-tunisian-telcos-win-5g-licences-eye-2025-launch.html'
WB = 'https://www.webdo.tn/fr/actualite/national/lancement-de-la-5g-en-tunisie-licences-accordees-aux-trois-operateurs-mobiles/219320/'
CAZ = 'https://connectingafrica.com/regulation/airtel-zambia-spends-29m-on-more-spectrum'
DTS = 'https://developingtelecoms.com/telecom-business/operator-news/14269-hormuud-gains-first-somali-spectrum-licence.html'
NOREG = 'no source describing the national high-risk-vendor regime was found (page-read)'
ND4 = lambda why: dict(spectrum_low=ND(why), spectrum_mid=ND(why), spectrum_high=ND(why), licenses=ND(why))
COUNTRIES = {
    'South Africa': dict(
        vendor_restriction_exists=v('South Africa', 'vendor_restriction_exists', 'no outright ban', CMS, 'have not imposed outright bans on Chinese technology', 'no'),
        spectrum_award_mechanism=v('South Africa', 'spectrum_award_mechanism', 'auction', IC, 'one unsold spectrum lot of 2x10MHz in the IMT800 Band', ['auction'])),
    'Tanzania': dict(vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=v('Tanzania', 'spectrum_award_mechanism', 'auction', CA22, 'through an auction held on October 11, 2022', ['auction'])),
    'Uganda': dict(vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=v('Uganda', 'spectrum_award_mechanism', 'competitive multi-band process with evaluation', UCC, 'competitive spectrum award process', ['comparative_selection'])),
    'Somalia': dict(vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=v('Somalia', 'spectrum_award_mechanism', 'on application, not auction', DTS, 'it would issue upon application instead of auction', ['administrative_allocation'])),
    'Tunisia': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('licences granted by ministry decree after a tender process; no source says whether comparative or direct')),
    'Zambia': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('only a press report of Airtel purchase read; no regulator page on the mechanism')),
    'Zimbabwe': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source on any 5G assignment read')),
    'Togo': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source on any 5G assignment read')),
    'Seychelles': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source on any 5G assignment read')),
}
OPERATORS = {}
# South Africa (TechCentral quoting ICASA results; amounts are the main-stage lots, earlier holdings not totalled, so partial)
def sa(op, low, mid, lowq, midq):
    d = dict(spectrum_high=ND('no source read on mmWave holdings'), licenses=ND('ICASA licence award dates and terms not read'))
    d['spectrum_low'] = v(op, 'spectrum_low', '2022 auction sub-1 GHz lots', TC, lowq, dict(mhz=None, label=low)) if lowq else ND('no sub-1 GHz lot won in the 2022 auction; earlier holdings not read')
    d['spectrum_mid'] = v(op, 'spectrum_mid', '2022 auction mid-band lots', TC, midq, dict(mhz=None, label=mid))
    return d
OPERATORS['South Africa|Vodacom'] = sa('South Africa|Vodacom', '700 MHz: 20 (2022 auction; earlier holdings not totalled) (partial)', '2.6 GHz: 80; 3.5 GHz: 10 (2022 auction; earlier holdings not totalled) (partial)', '20MHz at 700MHz', '80MHz at 2.6GHz')
OPERATORS['South Africa|MTN'] = sa('South Africa|MTN', '800 MHz: 20 (2022 auction; earlier holdings not totalled) (partial)', '2.6 GHz: 40; 3.5 GHz: 40 (2022 auction; earlier holdings not totalled) (partial)', '20MHz in the 800MHz band', '40MHz in the 3.5GHz band')
OPERATORS['South Africa|Telkom'] = sa('South Africa|Telkom', '800 MHz: 20 (2022 auction; earlier holdings not totalled) (partial)', '3.5 GHz: 22 (2022 auction; earlier holdings not totalled) (partial)', 'Telkom: 20MHz at 800MHz and 22MHz at 3.5GHz for a total of R2.2-billion', 'Telkom: 20MHz at 800MHz and 22MHz at 3.5GHz for a total of R2.2-billion')
OPERATORS['South Africa|Rain'] = sa('South Africa|Rain', '700 MHz: 20 (2022 auction; earlier holdings not totalled) (partial)', '2.6 GHz: 20 (2022 auction; earlier holdings not totalled) (partial)', 'Rain: 20MHz at 700MHz and 20MHz at 2.6GHz for a total of R1.4-billion', 'Rain: 20MHz at 700MHz and 20MHz at 2.6GHz for a total of R1.4-billion')
OPERATORS['South Africa|Comsol'] = ND4('no source says what spectrum Comsol holds or which network it retails on')
OPERATORS['South Africa|Afrihost'] = ND4('no source read says Afrihost holds no spectrum or which network it retails on')
# Tanzania (2022 blocks; sizes not stated in the source)
def tz(op, low, mid, q):
    d = dict(spectrum_high=ND('no source read'), licenses=ND('TCRA licence PDFs refuse fetches; licence dates/terms not read'))
    d['spectrum_low'] = v(op, 'spectrum_low', '2022 auction 700 MHz', CA22, q, dict(mhz=None, label=low)) if low else ND('no sub-1 GHz lot in the 2022 auction; earlier holdings not read')
    d['spectrum_mid'] = v(op, 'spectrum_mid', '2022 auction mid-band blocks', CA22, q, dict(mhz=None, label=mid))
    return d
OPERATORS['Tanzania|Vodacom'] = tz('Tanzania|Vodacom', '700 MHz: 1 block (size not stated) (partial)', '2300 MHz: 2 blocks; 2600 MHz: 1 block (sizes not stated; 2022 auction) (partial)', 'Vodacom paid about $63.2 million for a block of 700MHz, two blocks of 2300MHz and one block of 2600MHz spectrum')
OPERATORS['Tanzania|Airtel'] = tz('Tanzania|Airtel', None, '2600 MHz: 2 blocks; 3500 MHz: 2 blocks (sizes not stated; 2022 auction) (partial)', 'Airtel paid $60.1 million for two blocks of 2600MHz and two blocks of 3500MHz')
OPERATORS['Tanzania|Tigo'] = tz('Tanzania|Tigo', None, '3500 MHz: 2 blocks (size not stated; 2022 auction) (partial)', 'Tigo spent $34 million on two blocks of 3500MHz spectrum')
# Uganda (UCC results table; table rows are plain page text)
OPERATORS['Uganda|MTN'] = dict(
    spectrum_low=v('Uganda|MTN', 'spectrum_low', '700 MHz award', UCC, '700 MHz (FDD) 2(2x5)', dict(mhz=None, label='700 MHz: 2(2x5) (2023 award; earlier holdings not totalled) (partial)')),
    spectrum_mid=v('Uganda|MTN', 'spectrum_mid', '2300/2600 awards', UCC, '2300 MHz (TDD) 1x100 -', dict(mhz=None, label='2300 MHz: 1x100 TDD; 2600 MHz: 2x10 FDD (2023 award; earlier holdings not totalled) (partial)')),
    spectrum_high=v('Uganda|MTN', 'spectrum_high', 'E-band award', UCC, '71-76/81-86 GHz 2(2x250) 2(2x250)', dict(mhz=None, label='71-76/81-86 GHz: 2(2x250) (2023 award) (partial)')),
    licenses=ND('UCC results give no licence term or award date'))
OPERATORS['Uganda|Airtel'] = dict(
    spectrum_low=v('Uganda|Airtel', 'spectrum_low', '800 MHz award', UCC, '800 MHz (FDD) - 2(2x5)', dict(mhz=None, label='800 MHz: 2(2x5) (2023 award; earlier holdings not totalled) (partial)')),
    spectrum_mid=v('Uganda|Airtel', 'spectrum_mid', '3500 MHz award', UCC, '3500MHz (TDD) - 1x100', dict(mhz=None, label='3500 MHz: 1x100 TDD (2023 award; earlier holdings not totalled) (partial)')),
    spectrum_high=v('Uganda|Airtel', 'spectrum_high', 'E-band award', UCC, '71-76/81-86 GHz 2(2x250) 2(2x250)', dict(mhz=None, label='71-76/81-86 GHz: 2(2x250) (2023 award) (partial)')),
    licenses=ND('UCC results give no licence term or award date'))
# Tunisia
def tn(op):
    return dict(
        spectrum_low=v(op, 'spectrum_low', '700 MHz in 5G licence', DTT, '5 MHz of duplexed spectrum in the 700-MHz band', dict(mhz=None, label='700 MHz: 5 duplexed (5G licence; earlier holdings not totalled) (partial)')),
        spectrum_mid=v(op, 'spectrum_mid', '3.5 GHz in 5G licence', DTT, '100 MHz of TDD spectrum in the 3.5 GHz band', dict(mhz=None, label='3.5 GHz: 100 TDD (5G licence; earlier holdings not totalled) (partial)')),
        spectrum_high=ND('no mmWave source read; other 5G bands to be released in later phases'),
        licenses=v(op, 'licenses', '5G licence agreement date and 15-year term', WB, 'Ces accords ont été signés le 30 novembre 2024', [dict(band='700 MHz; 3.5 GHz', award='2024-11-30', expiry='not stated (term 15 years per Developing Telecoms)', renewal='not stated')]))
for o in ['Tunisie Telecom', 'Orange Tunisie', 'Ooredoo Tunisie']: OPERATORS['Tunisia|' + o] = tn('Tunisia|' + o)
# Zambia
OPERATORS['Zambia|Airtel'] = dict(
    spectrum_low=v('Zambia|Airtel', 'spectrum_low', '2022 purchase across 800/2600', CAZ, 'Airtel Zambia purchased 60MHz of additional spectrum spread across the 800MHz and 2600MHz bands', dict(mhz=None, label='800 MHz: part of 60 MHz additional (800 and 2600 split not stated; 2022) (partial)')),
    spectrum_mid=v('Zambia|Airtel', 'spectrum_mid', '2022 purchase across 800/2600', CAZ, 'Airtel Zambia purchased 60MHz of additional spectrum spread across the 800MHz and 2600MHz bands', dict(mhz=None, label='2600 MHz: part of 60 MHz additional (800 and 2600 split not stated; 2022) (partial)')),
    spectrum_high=ND('no source read'), licenses=ND('ZICTA licence terms not read'))
OPERATORS['Zambia|MTN'] = ND4('no ZICTA or press page on MTN Zambia holdings page-read')
# Somalia
OPERATORS['Somalia|Hormuud Telecom'] = dict(
    spectrum_low=v('Somalia|Hormuud Telecom', 'spectrum_low', 'NCA licence band list', DTS, '700MHz, 800MHz, 900MHz, 1.8GHz, 2.1GHz, 2.3GHz, 2.6GHz, and 3.5GHz', dict(mhz=None, label='700 MHz; 800 MHz; 900 MHz (MHz amounts not stated) (partial)')),
    spectrum_mid=v('Somalia|Hormuud Telecom', 'spectrum_mid', 'NCA licence band list', DTS, '700MHz, 800MHz, 900MHz, 1.8GHz, 2.1GHz, 2.3GHz, 2.6GHz, and 3.5GHz', dict(mhz=None, label='1.8 GHz; 2.1 GHz; 2.3 GHz; 2.6 GHz; 3.5 GHz (MHz amounts not stated) (partial)')),
    spectrum_high=ND('no source read'), licenses=ND('licence date and term not stated in the page read'))
for o in ['Telesom', 'Somtel']: OPERATORS['Somalia|' + o] = ND4('no NCA or press page on band holdings page-read')
OPERATORS['Zimbabwe|Econet'] = ND4('no POTRAZ or press page on band holdings page-read (only test spectrum reported in search snippets)')
OPERATORS['Togo|Togocom'] = ND4('no ARCEP or press page on band holdings page-read')
for o in ['Airtel Seychelles', 'C&W']: OPERATORS['Seychelles|' + o] = ND4('no regulator or press page on band holdings page-read')
