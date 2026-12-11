"""Spectrum/restrictions batch spectrum09: American Samoa, Australia, Bangladesh, Bhutan, Brunei, Cambodia, Fiji, French Polynesia, Guam N. Mariana Islands, Hong Kong (27 non-core operators).
Notes: acma.gov.au (HTML too), homeaffairs.gov.au, minister.communications.gov.au and btrc pages refused/timed out, so Australia is all ND
(2018 Huawei/ZTE guidance and 2023 3.4/3.7 GHz results not page-read). Hong Kong: per-MNO new 5G spectrum from OFCA consultancy study (Table 4,
Jan 2024; existing 2G-4G holdings not given, so every figure is partial) + CA's June 2024 26/28 GHz second-round release (600 MHz each; term not stated;
the 3.5 GHz auction is the only auction named in the page read, 26/28 GHz was an administrative assignment, so mechanism coded from the auction quote only
and the 26/28 GHz route is noted here). Hong Kong vendor regime ND (no source read). Bangladesh: March 2022 auction from The Daily Star
(GP/Robi 60 MHz at 2.6 GHz, Robi implied by 'the same'); GP's later 700 MHz purchase not read; licence terms not stated; vendor regime ND.
American Samoa/Guam (US territories): no source read stating the Secure Networks Act reaches these carriers -> ND. French Polynesia: law 2019-810 coverage
not checked -> ND. Bhutan, Brunei (incl. UNN/retailers), Cambodia, Fiji: no regulator/press page read -> ND.
"""
import os, sys, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schema import V, ND, register
register(domains={'government': ['www.ofca.gov.hk', 'www.info.gov.hk'], 'news': ['www.thedailystar.net']})
CODED_AT = '2026-12-11'
LOG = []
def v(op, field, claim, url, quote, val):
    LOG.append((op, field, claim, url, quote)); return V(val, url, quote)
OF = 'https://www.ofca.gov.hk/filemanager/ofca/common/reports/consultancy/cr_202401_01_en.pdf'
GI = 'https://www.info.gov.hk/gia/general/202406/11/P2024061100545.htm'
DS = 'https://www.thedailystar.net/business/economy/news/mobile-operators-buy-tk-10645cr-spectrum-2995541'
NOREG = 'no source describing the national high-risk-vendor regime was page-read (government pages refused fetches)'
ND4 = lambda why: dict(spectrum_low=ND(why), spectrum_mid=ND(why), spectrum_high=ND(why), licenses=ND(why))
COUNTRIES = {c: dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source on the 5G spectrum assignment page-read'))
             for c in ['American Samoa', 'Australia', 'Bhutan', 'Brunei', 'Cambodia', 'Fiji', 'French Polynesia', 'Guam N. Mariana Islands']}
COUNTRIES['Australia']['spectrum_award_mechanism'] = ND('ACMA pages refuse fetches; 3.4/3.7 GHz results not page-read')
COUNTRIES['Bangladesh'] = dict(vendor_restriction_exists=ND(NOREG),
    spectrum_award_mechanism=v('Bangladesh', 'spectrum_award_mechanism', 'March 2022 auction', DS, "Yesterday's auction came to a close at a stunning pace of only one hour.", ['auction']))
COUNTRIES['Hong Kong'] = dict(vendor_restriction_exists=ND(NOREG),
    spectrum_award_mechanism=v('Hong Kong', 'spectrum_award_mechanism', '3.5 GHz band auctioned (26/28 GHz administratively assigned, per notes)', OF, 'funded by successful bidders in the auction for the 3.5 GHz band', ['auction']))
OPERATORS = {}
for o in ['American Samoa|Bluesky', 'Guam N. Mariana Islands|Docomo', 'Guam N. Mariana Islands|GTA', 'Australia|Telstra', 'Australia|Optus', 'Australia|Vodafone', 'Australia|NBN Co',
          'Bhutan|Bhutan Telecom', 'Bhutan|Tashicell', 'Brunei|UNN', 'Brunei|DST', 'Brunei|imagine', 'Brunei|Progresif', 'Cambodia|Metfone', 'Cambodia|Smart', 'Cambodia|Cellcom'.replace('Cellcom', 'Cellcard'),
          'Fiji|Digicel', 'Fiji|Vodafone Fiji', 'Fiji|Telecom Fiji', 'French Polynesia|Vini', 'French Polynesia|Vodafone']:
    OPERATORS[o] = ND4('no regulator or press page on band holdings page-read')
# Bangladesh
OPERATORS['Bangladesh|GP'] = dict(spectrum_low=ND('GP 700 MHz purchase not page-read'),
    spectrum_mid=v('Bangladesh|GP', 'spectrum_mid', '2022 auction 2.6 GHz', DS, 'with market leader Grameenphone buying 60 MHz in 2600 band for Tk 3,361 crore.', dict(mhz=None, label='2600 MHz: 60 (2022 auction; earlier holdings not totalled) (partial)')),
    spectrum_high=ND('no source read'), licenses=ND('licence term not stated in the page read'))
OPERATORS['Bangladesh|Robi'] = dict(spectrum_low=ND('no source read'),
    spectrum_mid=v('Bangladesh|Robi', 'spectrum_mid', '2022 auction 2.6 GHz (same as GP)', DS, 'The same was done by Robi, the second largest operator.', dict(mhz=None, label='2600 MHz: 60 (2022 auction; earlier holdings not totalled) (partial)')),
    spectrum_high=ND('no source read'), licenses=ND('licence term not stated in the page read'))
# Hong Kong
HK = {'CMHK': ('20', '20', '60', '80', '580'), 'HKT': ('20', '30', '50', '40', '540'), 'HTCL': ('20', '30', '40', None, '90'), 'SmarTone': ('10', '20', '50', '40', '520')}
ROW = {'700': '700 MHz 20 MHz 20 MHz 20 MHz 10 MHz', '3.3': '3.3 GHz 20 MHz 30 MHz 30 MHz 20 MHz', '3.5': '3.5 GHz 60 MHz 50 MHz 40 MHz 50 MHz', '4.9': '4.9 GHz 80 MHz 40 MHz nil 40 MHz'}
OPNAME = {'CMHK': 'China Mobile', 'HKT': 'HKT', 'HTCL': '3', 'SmarTone': 'SmarTone'}
for k, (l, a, b, c, _) in HK.items():
    op = 'Hong Kong|' + OPNAME[k]
    mid = f'3.3 GHz: {a}; 3.5 GHz: {b}' + (f'; 4.9 GHz: {c}' if c else '; 4.9 GHz: nil') + ' (new 5G spectrum; existing 2G-4G holdings not given) (partial)'
    OPERATORS[op] = dict(
        spectrum_low=v(op, 'spectrum_low', '700 MHz new 5G spectrum', OF, ROW['700'], dict(mhz=None, label=f'700 MHz: {l} (new 5G spectrum; existing holdings not given) (partial)')),
        spectrum_mid=v(op, 'spectrum_mid', '3.3/3.5/4.9 GHz new 5G spectrum', OF, f"{ROW['3.3']}; {ROW['3.5']}; {ROW['4.9']}", dict(mhz=None, label=mid)),
        spectrum_high=v(op, 'spectrum_high', '26/28 GHz 2024 second round', GI, 'the four MNOs will each receive 600 MHz of the spectrum.', dict(mhz=None, label='26/28 GHz: 600 (CA second-round assignment, Q3 2024) (partial)')),
        licenses=ND('assignment term/expiry not stated in the pages read'))
if __name__ == '__main__':
    pass
def write_log(path=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'verify_2026-12-11_spectrum09.csv')):
    with open(path, 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['operator_id', 'field', 'claim', 'url', 'result', 'quote_or_reason'])
        for op, fld, cl, u, q in LOG: w.writerow([op, fld, cl, u, 'confirmed', q])
