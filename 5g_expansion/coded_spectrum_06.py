"""Spectrum/restrictions batch spectrum06: Algeria, Angola, Benin, Botswana, Comoros, Congo, Egypt, Eswatini, Ethiopia, Gabon,
Gambia, Ghana, Kenya, Lesotho, Liberia (25 non-core operators).
Notes: web access was patchy (CMS guides for most of these countries 404, GSMA/NTRA/telecoms.com/mobileworldlive blocked),
so most per-operator holdings are ND. Kenya: only reported 2600 MHz (Safaricom 60) and Airtel 3500 MHz (100) coded as partial
mid-band (per-operator holdings not totalled). Kenya vendor 'no' from CMS ("no regulations that restrict the use of Chinese
technology for 5G"); all other countries ND (no source on the national regime read). Egypt: licence award dates only; MHz per
operator and terms not read. Ghana: NGIC keeps its spectrum assignment (NCA); MTN/Telecel 2026 award not page-read (sources blocked).
Algeria: ARPCE tender ('appel a concurrence') held; auction vs comparative selection not stated in pages read.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schema import V, ND, register
register(domains={'news': ['developingtelecoms.com', 'www.developingtelecoms.com', 'itweb.africa', 'www.telecomtv.com', 'www.connectingafrica.com', 'connectingafrica.com'],
                  'research_industry_group': ['cms.law'],
                  'government': ['nca.org.gh', 'news.radioalgerie.dz']})
CODED_AT = '2026-12-11'
NOREG = 'no source describing the national high-risk-vendor regime was found (page-read)'
D = 'https://developingtelecoms.com/'
CMSKE = 'https://cms.law/en/int/expert-guides/cms-expert-guide-to-5g-regulation-and-law/kenya'
DTAIR = D + 'telecom-business/operator-news/21064-airtel-kenya-bags-100-mhz-of-3500-mhz-spectrum-for-us-65m.html'
DTSAF = D + 'telecom-business/operator-news/13461-safaricom-issued-2600mhz-spectrum-ahead-of-5g-launch.html'
DTEG = D + 'telecom-technology/wireless-networks/17424-vodafone-orange-and-e-bag-5g-licences-in-egypt.html'
DTALG = D + 'telecom-technology/wireless-networks/19453-algeria-to-get-5g-as-mobilis-djezzy-and-ooredoo-commence-rollouts.html'
RADIO = 'https://news.radioalgerie.dz/fr/node/67301'
CMSAO = 'https://cms.law/en/int/expert-guides/cms-expert-guide-to-5g-regulation-and-law/angola'
NCA = 'https://nca.org.gh/?p=20123'
ITLES = 'https://itweb.africa/article/vodacom-launches-5g-service-in-lesotho/Pero3qZxP3r7Qb6m'
DTLES = D + 'telecom-technology/wireless-networks/8003-vodacom-launches-commercial-5g-in-lesotho.html'
TCTV = 'https://www.telecomtv.com/content/5g/orange-launches-its-first-commercial-5g-network-in-africa-and-focuses-on-fwa-push-45927'

def nd_op(why):
    return dict(spectrum_low=ND(why), spectrum_mid=ND(why), spectrum_high=ND(why), licenses=ND(why))

COUNTRIES = {
    'Algeria': dict(vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=ND('ARPCE announced results of an "appel a concurrence" (tender); pages read do not say auction or comparative selection')),
    'Angola': dict(vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=ND('CMS says licences came via public tender but trade press describes a direct INACOM award; sources conflict')),
    'Benin': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no regulator or trade-press source on the 5G assignment read')),
    'Botswana': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no regulator or trade-press source on the 5G assignment read')),
    'Comoros': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source read')),
    'Congo': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source read')),
    'Egypt': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('NTRA awards reported by trade press; mechanism not stated in the page read')),
    'Eswatini': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source read')),
    'Ethiopia': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source on the 5G spectrum assignment read')),
    'Gabon': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source read')),
    'Gambia': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source read')),
    'Ghana': dict(vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=ND('NGIC holds a direct assignment (wholesale licence); the 2026 round for other operators was not page-read')),
    'Kenya': dict(
        vendor_restriction_exists=V('no', CMSKE, 'Kenya has no regulations that restrict the use of Chinese technology for 5G.'),
        spectrum_award_mechanism=ND('CMS says CAK awards spectrum through direct allocation and competitive bidding; the 5G assignment method was not page-read')),
    'Lesotho': dict(vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=ND('trade press says only that the regulator allocated the 3.5 GHz spectrum; method not stated')),
    'Liberia': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source read')),
}

OPERATORS = {}
for k in ['Algeria|Ooredoo Algeria', 'Algeria|Djezzy', 'Angola|Africell', 'Angola|Unitel']:
    pass

ALG = lambda: V([dict(band='5G licence (bands per operator not stated)', award='2025-07', expiry='not stated', renewal='not stated')], DTALG,
                'Algeria’s Postal and Electronic Communications Regulatory Authority (ARPCE) granted the licences to Mobilis, Djezzy and Ooredoo in July.')
for k in ['Algeria|Ooredoo Algeria', 'Algeria|Djezzy']:
    w = 'DT/ARPCE announcements read give no per-operator MHz or bands'
    OPERATORS[k] = dict(spectrum_low=ND(w), spectrum_mid=ND(w), spectrum_high=ND(w), licenses=ALG())

AOL = lambda: V([dict(band='3.3-3.7 GHz', award='not stated', expiry='not stated', renewal='not stated')], CMSAO,
                'The Angolan Institute of Communications (INACOM) has allocated 5G frequency licenses in the 3.3 to 3.7 GHz bands to Africell, Movicel, and Unitel.')
for k in ['Angola|Africell', 'Angola|Unitel']:
    OPERATORS[k] = dict(spectrum_low=ND('no per-operator source on sub-1 GHz'),
        spectrum_mid=V(dict(mhz=None, label='3.3-3.7 GHz: MHz per operator not stated (partial)'), CMSAO,
                       'The Angolan Institute of Communications (INACOM) has allocated 5G frequency licenses in the 3.3 to 3.7 GHz bands to Africell, Movicel, and Unitel.'),
        spectrum_high=ND('no source read'), licenses=AOL())

w = 'no regulator or operator source on band holdings read for this operator'
for k in ['Benin|MTN', 'Benin|Moov Africa Benin', 'Botswana|Mascom', 'Comoros|Yas Comores', 'Congo|MTN', 'Eswatini|Eswatini Mobile',
          'Ethiopia|Ethio telecom', 'Gabon|Gabon Telecom', 'Gabon|Airtel Gabon', 'Gambia|Qcell', 'Liberia|Orange Liberia',
          'Lesotho|Econet Telecom Lesotho']:
    OPERATORS[k] = nd_op(w)

OPERATORS['Botswana|Orange'] = dict(spectrum_low=ND(w),
    spectrum_mid=V(dict(mhz=None, label='3.5 GHz band: MHz not stated (partial)'), TCTV,
                   'Orange has launched its first commercial 5G network in Africa, having acquired spectrum in the 3.5GHz band'),
    spectrum_high=ND(w), licenses=ND('award date, expiry and renewal not stated in the page read'))

for k in ['Egypt|Vodafone', 'Egypt|Orange', 'Egypt|e&']:
    OPERATORS[k] = dict(spectrum_low=ND('NTRA per-operator MHz not read'), spectrum_mid=ND('NTRA per-operator MHz not read'),
        spectrum_high=ND('NTRA per-operator MHz not read'),
        licenses=V([dict(band='5G licence (bands not stated)', award='2024-10', expiry='not stated', renewal='not stated')], DTEG,
                   'All four of Egypt’s mobile operators are officially clear to offer 5G services after the National Telecommunications Regulatory Authority (NTRA) awarded 5G licences to Vodafone Egypt, Orange Egypt, and e& Egypt on Monday.'))
OPERATORS['Egypt|Telecom Egypt'] = dict(spectrum_low=ND('NTRA per-operator MHz not read'), spectrum_mid=ND('NTRA per-operator MHz not read'),
    spectrum_high=ND('NTRA per-operator MHz not read'),
    licenses=V([dict(band='5G licence (bands not stated)', award='2024-01', expiry='not stated', renewal='not stated')], DTEG,
               'secured its 5G licence from the NTRA in January'))

OPERATORS['Ghana|Next-Gen Infraco'] = dict(spectrum_low=ND('no source gives its bands'), spectrum_mid=ND('no source gives its bands'),
    spectrum_high=ND('no source gives its bands'),
    licenses=V([dict(band='5G wholesale spectrum assignment (bands not stated)', award='not stated', expiry='not stated', renewal='not stated')], NCA,
               'NGIC therefore retains all its other rights and obligations under the Licence, including its spectrum assignment.'))

OPERATORS['Kenya|Safaricom'] = dict(spectrum_low=ND('no source gives its sub-1 GHz holding'),
    spectrum_mid=V(dict(mhz=None, label='2600 MHz: 60 (partial)'), DTSAF,
                   'Safaricom has reportedly been granted 60MHz of spectrum in the 2600MHz band by the Communications Authority of Kenya (CA) in preparation for its commercial 5G launch.'),
    spectrum_high=ND('no source read on mmWave'),
    licenses=V([dict(band='2600 MHz', award='2022-05', expiry='not stated', renewal='not stated')], DTSAF,
               'Safaricom has reportedly been granted 60MHz of spectrum in the 2600MHz band by the Communications Authority of Kenya (CA) in preparation for its commercial 5G launch.'))
OPERATORS['Kenya|Airtel'] = dict(spectrum_low=ND('no source gives its sub-1 GHz holding'),
    spectrum_mid=V(dict(mhz=None, label='3500 MHz: 100; 2600 MHz holding not totalled (partial)'), DTAIR,
                   'Airtel Kenya has reportedly acquired 100 MHz of 5G spectrum in the 3500 MHz band for US$65 million after the Communications Authority of Kenya granted it a 25-year licence for the spectrum.'),
    spectrum_high=ND('no source read on mmWave'),
    licenses=V([dict(band='3500 MHz', award='not stated (reported 2026-11-03)', expiry='not stated', renewal='not stated')], DTAIR,
               'Communications Authority of Kenya granted it a 25-year licence for the spectrum.'))

OPERATORS['Lesotho|Vodacom'] = dict(spectrum_low=ND('no source gives its sub-1 GHz holding'),
    spectrum_mid=V(dict(mhz=None, label='3.5 GHz band: MHz not stated (partial)'), ITLES,
                   'using its assigned 3.5GHz spectrum to initially deliver Fixed-Wireless Access broadband services to two local enterprises.'),
    spectrum_high=ND('no source read on mmWave'), licenses=ND('award date, expiry and renewal not stated in the pages read'))
