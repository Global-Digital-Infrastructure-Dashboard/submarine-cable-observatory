"""Spectrum/restrictions batch spectrum10: India, Indonesia, Japan, Laos, Macau, Malaysia, Maldives, Nauru, New Zealand, Pakistan (29 non-core operators).
Notes: India per-operator 2022 auction totals from PIB (total MHz across bands; per-band MHz not stated, so labels list bands only); DoT's own
pages refuse fetches (403), so the trusted-sources directive is cited from ANI/Lokmat (CCS approval, Dec 2020, minister's briefing) and PIB (2026);
scope and rip-and-replace ND. Japan from MIC's annual white-paper text (2019 assignment, 100 MHz slots) and MIC's 2019 comparative-examination
document; vendor restriction coded 'no' (CMS: no regulation; 2018/2019 procurement guidance binds ministries, not operators; judgment call).
Pakistan quotes (Dawn) were read through WebFetch, not saved. Indonesia: only the 2021 2.3 GHz auction read (Telkomsel); Indosat/XLSmart ND.
Malaysia: DNB holds the 5G bands (Star/Bernama; MHz not stated); CelcomDigi/Maxis/unifi/YTL ND (retail on DNB, no source says they hold nothing).
New Zealand 3.5 GHz 80 MHz each (RCR Wireless); mechanism ND (page does not name it). Laos, Maldives, Nauru, Macau: no source on holdings/regime read.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schema import V, ND, register
register(domains={'government': ['pib.gov.in', 'www.soumu.go.jp', 'soumu.go.jp', 'telecommunications.ctt.gov.mo'],
                  'research_industry_group': ['cms.law'],
                  'news': ['lokmattimes.com', 'www.lokmattimes.com', 'www.thestar.com.my', 'thestar.com.my', 'www.dawn.com', 'dawn.com',
                           'rcrwireless.com', 'www.rcrwireless.com', 'developingtelecoms.com', 'www.developingtelecoms.com']})
CODED_AT = '2026-12-11'
LOG = []
def v(op, field, claim, url, quote, val):
    LOG.append((op, field, claim, url, quote)); return V(val, url, quote)
PIB = 'https://pib.gov.in/PressReleasePage.aspx?PRID=1847279'
PIB2 = 'https://pib.gov.in/PressReleasePage.aspx?PRID=2245073'
LM = 'https://www.lokmattimes.com/national/ccs-approves-national-security-directive-on-telecom-sector-govt-to-declare-list-of-trusted-sources'
JPW = 'https://www.soumu.go.jp/main_content/000654167.pdf'
JPC = 'https://www.soumu.go.jp/main_content/000613735.pdf'
JCMS = 'https://cms.law/en/int/expert-guides/cms-expert-guide-to-5g-regulation-and-law/japan'
NZC = 'https://cms.law/en/int/expert-guides/cms-expert-guide-to-5g-regulation-and-law/new-zealand'
NZR = 'https://rcrwireless.com/20230516/featured/new-zealand-telcos-get-3-5-ghz-spectrum-boost-5g-coverage'
DAWN = 'https://www.dawn.com/news/1980754'
IDT = 'https://developingtelecoms.com/telecom-technology/wireless-networks/11045-idonesia-telkomsel-smartfren-win-5g-frequency-auction.html'
MYC = 'https://cms.law/en/int/expert-guides/cms-expert-guide-to-5g-regulation-and-law/malaysia'
MYS = 'https://www.thestar.com.my/tech/tech-news/2022/07/26/deputy-minister-identified-5g-spectrum-allocated-to-dnb'
NOREG = 'no source describing the national high-risk-vendor regime was found (page-read)'
ND4 = lambda why: dict(spectrum_low=ND(why), spectrum_mid=ND(why), spectrum_high=ND(why), licenses=ND(why))
COUNTRIES = {
    'India': dict(
        vendor_restriction_exists=v('India', 'vendor_restriction_exists', 'CCS-approved directive: telecom providers connect only designated trusted products', LM, 'Telecom Sevice providers are required to connect new devices which are designated, trusted products.', 'yes'),
        restriction_instrument_type=v('India', 'restriction_instrument_type', 'implemented via licence conditions', LM, 'DoT will make appropriate modifications in the license conditions for the implementation of provisions of the directive', ['licence_condition']),
        restriction_bindingness=v('India', 'restriction_bindingness', 'operators required to connect only trusted products', LM, 'Telecom Sevice providers are required to connect new devices which are designated, trusted products.', 'binding'),
        restriction_scope=ND('sources read say only "telecommunication equipment"; no element (core/RAN/transport) named'),
        rip_and_replace_deadline=ND('directive covers new devices connected; no replacement deadline stated in sources read'),
        spectrum_award_mechanism=v('India', 'spectrum_award_mechanism', '2022 5G auction', PIB, 'Government of India had put 72,098 MHz spectrum to auction', ['auction'])),
    'Japan': dict(
        vendor_restriction_exists=v('Japan', 'vendor_restriction_exists', 'no regulation on Chinese technology (procurement guidance covers ministries)', JCMS, 'There are no official comments or regulations regarding the use of Chinese technology at the moment.', 'no'),
        spectrum_award_mechanism=v('Japan', 'spectrum_award_mechanism', 'MIC comparative examination of four applicants', JPC, '競願時審査基準', ['comparative_selection'])),
    'New Zealand': dict(
        vendor_restriction_exists=v('New Zealand', 'vendor_restriction_exists', 'no vendor ban; TICSA process', NZC, 'New Zealand does not ban any telecommunications vendor', 'no'),
        spectrum_award_mechanism=ND('RCR Wireless page does not name the assignment mechanism; no regulator page read')),
    'Pakistan': dict(vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=v('Pakistan', 'spectrum_award_mechanism', '2026 auction', DAWN, '480 megahertz (MHz) sold for $507 million at the end of the third round of bidding', ['auction'])),
    'Indonesia': dict(vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=v('Indonesia', 'spectrum_award_mechanism', '2.3 GHz auction (2021)', IDT, 'announced the auction results for the 2.3GHz frequency', ['auction'])),
    'Malaysia': dict(
        vendor_restriction_exists=v('Malaysia', 'vendor_restriction_exists', 'government open to any vendor meeting technical and security standards', MYC, 'the Malaysian government is open to adopting technology from any country for roll-out of the second 5G network as long as the technology meets the required technical and security standards', 'no'),
        spectrum_award_mechanism=v('Malaysia', 'spectrum_award_mechanism', '5G bands assigned to DNB without tender', MYC, 'the 5G Spectrums were ultimately assigned to DNB by way of apparatus assignments without a public tender', ['direct_award'])),
    'Laos': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source on any 5G assignment read')),
    'Macau': dict(
        vendor_restriction_exists=ND('CMS says Macau "has made no comments in connection with the use of Chinese technology"; no instrument describing restrictions or their absence'),
        spectrum_award_mechanism=ND('CTT page shows a public tender for the 5G licence, but no page read says whether selection was by price (auction) or comparative')),
    'Maldives': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source on any 5G assignment read')),
    'Nauru': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source on any 5G assignment read')),
}
OPERATORS = {}
# India (PIB: total MHz per operator across bands; no per-band MHz)
def ind(op, low, mid, high, q, tot):
    c = f' (2022 auction; {tot} MHz total across bands, per-band MHz not stated; earlier holdings not totalled) (partial)'
    d = dict(licenses=ND('PIB release gives no award date per licence or expiry'))
    d['spectrum_low'] = v(op, 'spectrum_low', '2022 auction sub-1 GHz bands', PIB, q, dict(mhz=None, label=low + c)) if low else ND('no sub-1 GHz band bought in the 2022 auction; earlier holdings not read')
    d['spectrum_mid'] = v(op, 'spectrum_mid', '2022 auction mid-bands', PIB, q, dict(mhz=None, label=mid + c))
    d['spectrum_high'] = v(op, 'spectrum_high', '2022 auction 26 GHz', PIB, q, dict(mhz=None, label=high + c))
    return d
OPERATORS['India|Jio'] = ind('India|Jio', '700 MHz; 800 MHz', '1800 MHz; 3300 MHz', '26 GHz', 'M/s Reliance Jio Infocomm Ltd has obtained 24,740 MHz spectrum in 700, 800, 1800, 3300 MHz and 26 GHz.', '24,740')
OPERATORS['India|Airtel'] = ind('India|Airtel', '900 MHz', '1800 MHz; 2100 MHz; 3300 MHz', '26 GHz', 'M/s Bharti Airtel Ltd has obtained 19,867.8 MHz in 900, 1800, 2100, 3300 MHz and 26 GHz bands.', '19,867.8')
OPERATORS['India|Vi'] = ind('India|Vi', None, '1800 MHz; 2100 MHz; 2500 MHz; 3300 MHz', '26 GHz', 'M/s Vodafone Idea Ltd has obtained 6,228 MHz spectrum in 1800, 2100, 2500, 3300 MHz and 26 GHz.', '6,228')
# Japan (MIC white paper: 2019 assignment slots of 100 MHz (3.7/4.5 GHz) and 400 MHz (28 GHz))
J37 = '3.7GHz 帯の 100MHz 幅について'
def jp(op, midlabel, midq, highq):
    return dict(
        spectrum_low=ND('no source read on sub-1 GHz holdings'),
        spectrum_mid=v(op, 'spectrum_mid', '2019 5G assignment, MIC', JPW, midq, dict(mhz=None, label=midlabel + ' (2019 assignment; 4G holdings not totalled) (partial)')),
        spectrum_high=v(op, 'spectrum_high', '2019 5G 28 GHz assignment', JPW, highq, dict(mhz=None, label='28 GHz: 400 (2019 assignment) (partial)')),
        licenses=ND('MIC white-paper text gives only "April 2019" for the assignment and no licence term'))
H28 = '28GHz 帯の 400MHz 幅については、楽天、ドコモ、KDDI/沖セル及びソフトバンクに対し１枠ずつ割り当てた'
OPERATORS['Japan|NTT Docomo'] = jp('Japan|NTT Docomo', '3.7 GHz: 100; 4.5 GHz: 100', '4.5GHz 帯の 100MHz 幅について、ドコモに対して１枠割り当てる', H28)
OPERATORS['Japan|au'] = jp('Japan|au', '3.7 GHz: 200 (2 slots of 100)', 'KDDI/沖セル」という。）に対しては２枠を割り当てた', H28)
OPERATORS['Japan|Softbank'] = jp('Japan|Softbank', '3.7 GHz: 100', 'ソフトバンク株式会社（以下「ソフトバンク」という。）に対しては１枠を', H28)
OPERATORS['Japan|Rakuten Mobile'] = jp('Japan|Rakuten Mobile', '3.7 GHz: 100', '楽天モバイル株式会社（以下「楽天」という。）及びソフトバンク株式会社', H28)
# New Zealand
for o in ['Spark', 'One', '2degrees']:
    op = 'New Zealand|' + o
    OPERATORS[op] = dict(spectrum_low=ND('no source read on sub-1 GHz holdings'),
        spectrum_mid=v(op, 'spectrum_mid', '3.5 GHz long-term rights', NZR, 'the country’s three mobile network operators each received 80 megahertz of spectrum in the 3.5 GHz band', dict(mhz=None, label='3.5 GHz: 80 (earlier holdings not totalled) (partial)')),
        spectrum_high=ND('no source read on mmWave holdings'), licenses=ND('RCR page gives no award date or expiry'))
# Pakistan (Dawn, 2026 auction)
def pk(op, low, mid, q, tot):
    d = dict(spectrum_high=ND('no mmWave lot in the auction reported by the page read'), licenses=ND('Dawn page gives no licence dates or terms'))
    d['spectrum_low'] = v(op, 'spectrum_low', '2026 auction 700 MHz', DAWN, q, dict(mhz=None, label=low + ' (2026 auction; earlier holdings not totalled) (partial)')) if low else ND('no sub-1 GHz lot won in the 2026 auction; earlier holdings not read')
    d['spectrum_mid'] = v(op, 'spectrum_mid', '2026 auction mid-bands', DAWN, q, dict(mhz=None, label=mid + ' (2026 auction; earlier holdings not totalled) (partial)'))
    return d
OPERATORS['Pakistan|Jazz'] = pk('Pakistan|Jazz', '700 MHz: 20', '2300 MHz: 50; 2600 MHz: 70; 3500 MHz: 50', 'Jazz acquired 20MHz in the 700MHz band, 50MHz in the 2,300MHz band, 70MHz in the 2,600MHz band', 190)
OPERATORS['Pakistan|Ufone'] = pk('Pakistan|Ufone', None, '2600 MHz: 60; 3500 MHz: 120', 'Ufone purchased 60MHz in the 2,600MHz band and 120MHz in the 3,500MHz band', 180)
OPERATORS['Pakistan|Zong'] = pk('Pakistan|Zong', None, '2600 MHz: 60; 3500 MHz: 50', 'Zong obtained 60MHz in the 2,600MHz band and 50MHz in the 3,500MHz band', 110)
# Indonesia
OPERATORS['Indonesia|Telkomsel'] = dict(spectrum_low=ND('no source read on sub-1 GHz holdings'),
    spectrum_mid=v('Indonesia|Telkomsel', 'spectrum_mid', '2.3 GHz blocks A and C, 10 MHz each', IDT, 'The company gets two blocks, namely A and C.', dict(mhz=None, label='2.3 GHz: 2 blocks of 10 = 20 (2021 auction; earlier holdings not totalled) (partial)')),
    spectrum_high=ND('no source read on mmWave holdings'), licenses=ND('no licence dates or terms in the page read'))
for o in ['Indosat Ooredoo Hutchison', 'XLSmart']: OPERATORS['Indonesia|' + o] = ND4('only the 2021 2.3 GHz auction page was read, which names Telkomsel and Smartfren as winners; no source on this operator')
# Malaysia
OPERATORS['Malaysia|DNB'] = dict(
    spectrum_low=v('Malaysia|DNB', 'spectrum_low', '700 MHz allocated to DNB', MYS, 'All the identified 5G spectrum bands, namely the 700MHz, 3.5GHz and 28GHz bands, have been allocated to Digital Nasional Berhad (DNB)', dict(mhz=None, label='700 MHz (MHz not stated) (partial)')),
    spectrum_mid=v('Malaysia|DNB', 'spectrum_mid', '3.5 GHz allocated to DNB', MYS, 'All the identified 5G spectrum bands, namely the 700MHz, 3.5GHz and 28GHz bands, have been allocated to Digital Nasional Berhad (DNB)', dict(mhz=None, label='3.5 GHz (MHz not stated) (partial)')),
    spectrum_high=v('Malaysia|DNB', 'spectrum_high', '28 GHz allocated to DNB', MYS, 'All the identified 5G spectrum bands, namely the 700MHz, 3.5GHz and 28GHz bands, have been allocated to Digital Nasional Berhad (DNB)', dict(mhz=None, label='28 GHz (MHz not stated) (partial)')),
    licenses=ND('sources read give no assignment date or expiry'))
UM = 'Pursuant to the Ministerial Direction No. 1 of 2024 on the Second Carriers of the 700MHz and 3.5 GHz Frequency Bands'
OPERATORS['Malaysia|U Mobile'] = dict(
    spectrum_low=ND("MCMC (source MYC) says two 20 MHz 700 MHz blocks 'to be assigned' to U Mobile: planned, not held (coordinator 2026-12-11)"),
    spectrum_mid=ND("MCMC (source MYC): 100 MHz at 3.5 GHz 'will be assigned to U Mobile': planned, not held (coordinator 2026-12-11)"),
    spectrum_high=ND('no source read on mmWave holdings'), licenses=ND('no assignment date or expiry in the source read'))
for o in ['CelcomDigi', 'Maxis', 'unifi Mobile', 'YTL Yes']:
    OPERATORS['Malaysia|' + o] = ND4('retails 5G on DNB; no source read says this operator holds no spectrum or gives its holdings')
for k in ['Laos|LaoTel', 'Laos|Unitel', 'Maldives|Ooredoo', 'Maldives|Dhiraagu', 'Nauru|Neotel', 'Macau|CTM', 'Macau|China Telecom']:
    OPERATORS[k] = ND4('no regulator, operator or trade-press page on band holdings read')
