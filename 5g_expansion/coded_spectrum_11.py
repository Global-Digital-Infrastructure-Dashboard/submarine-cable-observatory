"""Spectrum/restrictions batch spectrum11: Philippines, Samoa, Singapore, South Korea, Sri Lanka, Taiwan, Thailand, Tonga, Vietnam (24 non-core operators).
Notes: Taiwan from the Jan 2020 NCC auction (Taipei Times, RCR); vendor restriction 'yes' (NCC ban on Chinese core telecom equipment, Focus Taiwan and
Taipei Times; statute/licence-condition type chosen from the NCC amendment of its Regulations; no replacement deadline stated). Korea from MSIT 2018 auction
(3.5 GHz 100/100/80; 28 GHz 800 each, later revoked: KT and LG U+ Dec 2022, SK Telecom May 2023 -> spectrum_high is 0 held-now only stated as revoked).
Singapore from CMS guide quoting IMDA 5G CFP (TPG named, SIMBA ND: no page links the brand). Thailand from the Feb 2020 NBTC auction (licence counts;
block sizes only where the page states them); Vietnam from the 2024 MIC auctions (VnExpress-type pages not used; VietnamPlus, VNS) + VNPT 700 MHz (2025).
Sri Lanka from TelecomTV/Daily FT (Dec 2025 auction). Philippines: only the 2016 NTC 700 MHz approval read (no MHz); DITO ND. Samoa, Tonga: no regulator/press
page on holdings read (Tonga: only 5G test permission). Vendor restriction ND where no national-regime source was read; Singapore 'no' (CMS).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schema import V, ND, register
register(domains={'news': ['taipeitimes.com', 'www.taipeitimes.com', 'rcrwireless.com', 'www.rcrwireless.com', 'focustaiwan.tw', 'koreatimes.co.kr', 'www.koreatimes.co.kr',
                            'lightreading.com', 'www.lightreading.com', 'nationthailand.com', 'www.nationthailand.com', 'en.vietnamplus.vn', 'vietnamnews.vn',
                            'vietnamnet.vn', 'telecomtv.com', 'www.telecomtv.com', 'ft.lk', 'www.ft.lk', 'gmanetwork.com', 'www.gmanetwork.com'],
                  'research_industry_group': ['cms.law']})
CODED_AT = '2026-12-11'
LOG = []
def v(op, field, claim, url, quote, val):
    LOG.append((op, field, claim, url, quote)); return V(val, url, quote)
TP = 'https://www.taipeitimes.com/News/front/archives/2020/01/17/2003729389'
TR = 'https://www.rcrwireless.com/20200117/5g/taiwanese-carriers-secure-5g-spectrum-following-competitive-auction'
TF = 'https://focustaiwan.tw/politics/201812080008'
TT = 'https://www.taipeitimes.com/News/front/archives/2019/03/07/2003710994'
KT = 'https://www.koreatimes.co.kr/amp/business/tech-science/20180618/skt-kt-win-100mhz-in-35-ghz-spectrum-at-5g-auction'
KR = 'https://rcrwireless.com/20180620/5g/south-korea-completes-5g-pectrum-auction-tag23'
KL = 'https://www.lightreading.com/digital-infrastructure/korea-cancels-28ghz-allocations-over-missed-rollout-targets/d/d-id/781881'
KS = 'https://www.rcrwireless.com/20230515/5g/korean-government-cancels-sk-telecom-28-ghz-license'
CMS = 'https://cms.law/en/int/expert-guides/cms-expert-guide-to-5g-regulation-and-law/singapore'
TH = 'https://rcrwireless.com/20200217/5g/thailand-raises-3-2-billion-in-5g-spectrum-auctions-48-licenses-sold'
THN = 'https://www.nationthailand.com/business/30382237'
VP = 'https://en.vietnamplus.vn/viettel-vnpt-win-vietnam-s-first-5g-spectrum-auctions/284207.vnp'
VNS = 'https://vietnamnews.vn/economy/1659756/mobifone-wins-the-auction-for-the-5g-spectrum.html'
VNN = 'https://vietnamnet.vn/en/vnpt-wins-bid-for-700-mhz-spectrum-to-power-4g-and-5g-expansion-2442053.html'
LT = 'https://www.telecomtv.com/content/5g/5g-arrives-in-sri-lanka-54568/'
LF = 'https://www.ft.lk/front-page/Govt-raises-about-Rs-10-b-from-5G-spectrum-auction-Dialog-SLT-Mobitel-secure-licences/44-785838'
GMA = 'https://www.gmanetwork.com/news/money/companies/568217/globe-smart-get-ntc-nod-to-use-frequencies-in-700-mhz-spectrum/story'
NOREG = 'no source describing the national high-risk-vendor regime was found (page-read)'
ND4 = lambda why: dict(spectrum_low=ND(why), spectrum_mid=ND(why), spectrum_high=ND(why), licenses=ND(why))
Q_TWV = 'Taiwan has had a ban in place for the past five years on the use of core telecommunications equipment manufactured by Chinese companies'
COUNTRIES = {
    'Taiwan': dict(
        vendor_restriction_exists=v('Taiwan', 'vendor_restriction_exists', 'NCC ban on Chinese core telecom equipment', TF, Q_TWV, 'yes'),
        restriction_instrument_type=v('Taiwan', 'restriction_instrument_type', 'NCC amended its licensing regulations to reject construction plans', TT,
            'it amended the Regulations for Administration of Mobile Broadband Businesses', ['licence_condition']),
        restriction_bindingness=v('Taiwan', 'restriction_bindingness', 'ban stated as in place', TF, Q_TWV, 'binding'),
        restriction_scope=v('Taiwan', 'restriction_scope', 'core telecom equipment', TF, Q_TWV, ['core']),
        rip_and_replace_deadline=ND('no source states a replacement deadline'),
        spectrum_award_mechanism=v('Taiwan', 'spectrum_award_mechanism', 'auction', TR, 'each carrier could be awarded a maximum of 100 megahertz bandwidth in the 3.5 GHz band', ['auction'])),
    'South Korea': dict(vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=v('South Korea', 'spectrum_award_mechanism', 'auction', KR, 'South Korea has completed a tender process through which it awarded spectrum in both 3.5 GHz and 28 GHz bands', ['auction'])),
    'Singapore': dict(
        vendor_restriction_exists=v('Singapore', 'vendor_restriction_exists', 'no vendor excluded', CMS, 'the government has not excluded any company from being a vendor for the nationwide 5G roll-out', 'no'),
        spectrum_award_mechanism=v('Singapore', 'spectrum_award_mechanism', 'IMDA 5G Call for Proposal', CMS, 'The (i) mmWave and (ii) 3.5 GHz Spectrum Rights were auctioned through the 5G Call for Proposal (CFP).', ['comparative_selection'])),
    'Thailand': dict(vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=v('Thailand', 'spectrum_award_mechanism', 'NBTC auction', THN, 'from its  auction of  49 licences of  three spectrum band', ['auction'])),
    'Vietnam': dict(vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=v('Vietnam', 'spectrum_award_mechanism', 'auction', VNS, 'MobiFone Corporation won the auction for the right to use the radio frequency band 3,800-3,900MHz', ['auction'])),
    'Sri Lanka': dict(vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=v('Sri Lanka', 'spectrum_award_mechanism', 'clock auction', LF, 'Licences have been issued for a 10-year period under a clock-auction framework.', ['auction'])),
    'Philippines': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('only the 2016 NTC approval of 700 MHz co-use read; no source on the 5G assignment mechanism')),
    'Samoa': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source on any 5G assignment read')),
    'Tonga': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('only a test-permission for 2500/3500 MHz read; no source on the assignment mechanism')),
}
OPERATORS = {}
PART = '(2020 auction; earlier holdings not totalled) (partial)'
# Taiwan
def tw(op, mid, midq, high, highq):
    return dict(
        spectrum_low=ND('no source read on sub-1 GHz holdings'),
        spectrum_mid=v(op, 'spectrum_mid', '2020 3.5 GHz auction result', TP, midq, dict(mhz=None, label=mid)) if mid else ND('Taipei Times says APT withdrew its 3.5 GHz bid; no source states its mid-band holding'),
        spectrum_high=v(op, 'spectrum_high', '2020 28 GHz auction result', TP, highq, dict(mhz=None, label=high)),
        licenses=ND('NCC licence dates and terms not read'))
OPERATORS['Taiwan|Chunghwa Telecom'] = tw('Taiwan|Chunghwa Telecom', '3.5 GHz: 90 ' + PART, 'Chunghwa Telecom (中華電信) secured 90MHz of bandwidth in the 3.5GHz band', '28 GHz: 600 ' + PART, 'Chunghwa Telecom secured 600MHz')
OPERATORS['Taiwan|FET'] = tw('Taiwan|FET', '3.5 GHz: 80 ' + PART, 'followed by Far EasTone Telecommunications (遠傳電信) with 80MHz', '28 GHz: 400 ' + PART, 'Far EasTone and Asia Pacific Telecom garnered 400MHz each')
OPERATORS['Taiwan|Taiwan Mobile'] = tw('Taiwan|Taiwan Mobile', '3.5 GHz: 60 ' + PART, 'Taiwan Mobile (台灣大哥大), Taiwan’s second-largest telecom, only secured 60MHz of bandwidth in the band', '28 GHz: 200 ' + PART, 'Taiwan Mobile obtained 200MHz')
OPERATORS['Taiwan|Taiwan Star'] = tw('Taiwan|Taiwan Star', '3.5 GHz: 40 ' + PART, 'Taiwan Star Telecom (台灣之星) obtained 40MHz', '28 GHz: none won in the 2020 auction (partial)', 'Taiwan Star did not bid for the bandwidth in this frequency band')
OPERATORS['Taiwan|Asia Pacific Telecom'] = tw('Taiwan|Asia Pacific Telecom', None, None, '28 GHz: 400 ' + PART, 'Far EasTone and Asia Pacific Telecom garnered 400MHz each')
# South Korea
RV = 'KT, LG Uplus lose their mmWave spectrum after failing to comply with license conditions on network buildouts.'
def KCOM(op, mid, midq, hq, rq, rurl):
    LOG.append((op, 'spectrum_high', 'later revocation of the 28 GHz allocation', rurl, rq))
    return dict(
    spectrum_low=ND('no source read on sub-1 GHz holdings'),
    spectrum_mid=v(op, 'spectrum_mid', '2018 3.5 GHz award', KR, midq, dict(mhz=None, label=mid)),
    spectrum_high=v(op, 'spectrum_high', '2018 28 GHz award, 800 MHz each', KR, 'In the 28 GHz segment, each operator secured 800 megahertz', dict(mhz=None, label=hq)),
    licenses=v(op, 'licenses', '3.5 GHz 10-year and 28 GHz 5-year periods of use', KT, 'The minimum bid for the 3.5-gigahertz blocks was 2.65 trillion won with a period of use for 10 years, and for the 28-gigahertz blocks was 621.6 billion won with a period of use for five years.',
              [dict(band='3.5 GHz', award='not stated', expiry='not stated (10 years of use)', renewal='not stated'), dict(band='28 GHz', award='not stated', expiry='not stated (5 years of use); revoked', renewal='not stated')]))
OPERATORS['South Korea|SK Telecom'] = KCOM('South Korea|SK Telecom', '3.5 GHz: 100 (2018 auction; earlier holdings not totalled) (partial)', 'SK Telecom paid nearly 1.22 trillion won ($1.1 billion) for 100 megahertz of spectrum',
    '28 GHz: 800 MHz in 2018, license cancelled in May 2023 (partial)', 'South Korea’s ICT ministry canceled a license owned by local carrier SK Telecom to offer 5G services via 28 GHz spectrum', KS)
OPERATORS['South Korea|KT'] = KCOM('South Korea|KT', '3.5 GHz: 100 (2018 auction; earlier holdings not totalled) (partial)', 'with KT paying 968 billion won ($870 million) for the same amount',
    '28 GHz: 800 MHz in 2018, allocation withdrawn in Dec 2022 (partial)', RV, KL)
OPERATORS['South Korea|LG U+'] = KCOM('South Korea|LG U+', '3.5 GHz: 80 (2018 auction; earlier holdings not totalled) (partial)', 'LG U+ acquired an 80 megaherz license in this range',
    '28 GHz: 800 MHz in 2018, allocation withdrawn in Dec 2022 (partial)', RV, KL)
# Singapore
SGQ = 'SingTel and Starhub-M1 JVCo each had to pay the spectrum clearing price of SGD 55,010,000 (USD 41m) for one 100 MHz lot in the 3.5 GHz band.'
MMQ = 'M1, Singtel and StarHub submitted the winning assignment bids of SGD 250,001, SGD 750,128 and SGD 1 respectively for the 400MHz lots.'
OPERATORS['Singapore|Singtel'] = dict(spectrum_low=ND('no source read on sub-1 GHz holdings'),
    spectrum_mid=v('Singapore|Singtel', 'spectrum_mid', '3.5 GHz 100 MHz lot', CMS, SGQ, dict(mhz=None, label='3.5 GHz: 100 (2021 right; 2.1 GHz right of 2022 not sized in the source; earlier holdings not totalled) (partial)')),
    spectrum_high=v('Singapore|Singtel', 'spectrum_high', 'mmWave 400 MHz lot', CMS, MMQ, dict(mhz=None, label='26/28 GHz: one 400 MHz lot (2020) (partial)')),
    licenses=v('Singapore|Singtel', 'licenses', 'IMDA rights list', CMS, 'SingTel: (i) mmWave Spectrum Right (2020), (ii) 3.5 GHz Spectrum Right (2021), (iii) 2.1 GHz Spectrum Right (2022)',
               [dict(band='mmWave', award='2020', expiry='not stated', renewal='not stated'), dict(band='3.5 GHz', award='2021', expiry='not stated', renewal='not stated'), dict(band='2.1 GHz', award='2022', expiry='not stated', renewal='not stated')]))
OPERATORS['Singapore|StarHub'] = dict(spectrum_low=ND('no source read on sub-1 GHz holdings'),
    spectrum_mid=v('Singapore|StarHub', 'spectrum_mid', '3.5 GHz via JVCo', CMS, SGQ, dict(mhz=None, label='3.5 GHz: 100 held by the StarHub-M1 JVCo, shared with M1 (2021); earlier holdings not totalled (partial)')),
    spectrum_high=v('Singapore|StarHub', 'spectrum_high', 'mmWave 400 MHz lot', CMS, MMQ, dict(mhz=None, label='26/28 GHz: one 400 MHz lot (2020) (partial)')),
    licenses=v('Singapore|StarHub', 'licenses', 'IMDA rights list', CMS, 'StarHub -M1 JVCo: (i) 3.5 GHz Spectrum Right (2021), (ii) 2.1 GHz Spectrum Right (2022)',
               [dict(band='3.5 GHz (JVCo with M1)', award='2021', expiry='not stated', renewal='not stated'), dict(band='2.1 GHz (JVCo with M1)', award='2022', expiry='not stated', renewal='not stated')]))
OPERATORS['Singapore|M1'] = OPERATORS['Singapore|StarHub'].copy()
OPERATORS['Singapore|M1'].update(
    spectrum_mid=v('Singapore|M1', 'spectrum_mid', '3.5 GHz via JVCo', CMS, SGQ, dict(mhz=None, label='3.5 GHz: 100 held by the StarHub-M1 JVCo, shared with StarHub (2021); earlier holdings not totalled (partial)')),
    spectrum_high=v('Singapore|M1', 'spectrum_high', 'mmWave 400 MHz lot', CMS, MMQ, dict(mhz=None, label='26/28 GHz: one 400 MHz lot (2020) (partial)')),
    licenses=v('Singapore|M1', 'licenses', 'IMDA rights list', CMS, 'M1: mmWave Spectrum Right (2020)', [dict(band='mmWave', award='2020', expiry='not stated', renewal='not stated'), dict(band='3.5 GHz and 2.1 GHz (via StarHub-M1 JVCo)', award='2021; 2022', expiry='not stated', renewal='not stated')]))
OPERATORS['Singapore|SIMBA'] = ND4('IMDA/CMS text names TPG (mmWave and 2.1 GHz rights) but no page read links it to the SIMBA brand')
# Thailand
OPERATORS['Thailand|AIS'] = dict(spectrum_low=v('Thailand|AIS', 'spectrum_low', '700 MHz licence won 2020', THN, 'AWN already has 2x10MHz bandwidth of the 700MHz.', dict(mhz=None, label='700 MHz: 2x10 held before the 2020 auction plus one 2x5 licence won in 2020 (partial)')),
    spectrum_mid=v('Thailand|AIS', 'spectrum_mid', '2600 MHz licences won 2020', TH, 'The operator now has one license for the 700 MHz range, 10 for the 2600 MHz band and 12 for the 26 GHz band.', dict(mhz=None, label='2600 MHz: 10 licences won in 2020 (block size not stated on this page); earlier holdings not totalled (partial)')),
    spectrum_high=v('Thailand|AIS', 'spectrum_high', '26 GHz licences won 2020', TH, 'The operator now has one license for the 700 MHz range, 10 for the 2600 MHz band and 12 for the 26 GHz band.', dict(mhz=None, label='26 GHz: 12 licences won in 2020 (100 MHz blocks per the same page) (partial)')),
    licenses=v('Thailand|AIS', 'licenses', 'payment terms', TH, 'those who secured licenses in the 700 MHz and 2600 MHz bands are required to pay the government over a 10-year period', [dict(band='700 MHz; 2600 MHz; 26 GHz', award='2020-02', expiry='not stated', renewal='not stated')]))
OPERATORS['Thailand|True'] = dict(spectrum_low=ND('no sub-1 GHz licence won in the 2020 auction (page); earlier holdings not read'),
    spectrum_mid=v('Thailand|True', 'spectrum_mid', '2600 MHz licences won 2020', TH, 'True Corporation the second-largest operator obtained 17 licenses—nine from 2600 MHz range and the rest from 26 GHz band', dict(mhz=None, label='2600 MHz: 9 licences won in 2020 (block size not stated on this page); earlier holdings not totalled (partial)')),
    spectrum_high=v('Thailand|True', 'spectrum_high', '26 GHz licences won 2020', THN, 'TUC offered Bt17.873 billion to win nine licences of 2600MHz and Bt3.577 billion to win eight licences of 26GHz.', dict(mhz=None, label='26 GHz: 8 licences won in 2020 (partial)')),
    licenses=ND('licence dates and terms not read'))
# Vietnam
OPERATORS['Vietnam|Viettel'] = dict(spectrum_low=ND('no source read on Viettel sub-1 GHz holdings'),
    spectrum_mid=v('Vietnam|Viettel', 'spectrum_mid', 'B1 band 2024', VP, 'B1 band (2,500-2,600 MHz) for the next 15 years', dict(mhz=None, label='2.6 GHz: B1 band 2,500-2,600 (2024 auction); earlier holdings not totalled (partial)')),
    spectrum_high=ND('no source read'),
    licenses=v('Vietnam|Viettel', 'licenses', 'March 2024 B1 award, 15 years', VP, 'In March, Viettel secured the rights to', [dict(band='2.6 GHz (B1, 2,500-2,600 MHz)', award='2024-03', expiry='not stated (15 years)', renewal='not stated')]))
OPERATORS['Vietnam|VinaPhone'] = dict(
    spectrum_low=v('Vietnam|VinaPhone', 'spectrum_low', '700 MHz B1-B1 block 2025', VNN, 'VNPT successfully acquired the 703-713 MHz and 758-768 MHz blocks (B1-B1’)', dict(mhz=None, label='700 MHz: 703-713 and 758-768 (2025 re-auction); earlier holdings not totalled (partial)')),
    spectrum_mid=v('Vietnam|VinaPhone', 'spectrum_mid', 'C2 band 2024', VP, 'The VNPT emerged as the winner for the C2 band after 17 rounds of bidding.', dict(mhz=None, label='3.7 GHz: C2 band 3,700-3,800 (2024 auction); earlier holdings not totalled (partial)')),
    spectrum_high=ND('no source read'), licenses=ND('licence terms for VNPT not read'))
OPERATORS['Vietnam|MobiFone'] = dict(spectrum_low=ND('no source read on MobiFone sub-1 GHz holdings'),
    spectrum_mid=v('Vietnam|MobiFone', 'spectrum_mid', 'C3 band 2024', VNS, 'MobiFone Corporation won the auction for the right to use the radio frequency band 3,800-3,900MHz for 5G', dict(mhz=None, label='3.8 GHz: C3 band 3,800-3,900 (2024 re-auction); earlier holdings not totalled (partial)')),
    spectrum_high=ND('no source read'),
    licenses=v('Vietnam|MobiFone', 'licenses', 'MIC award decision 20 July', VNS, 'Decision No 1219/QĐ-BTTTT on July 20', [dict(band='3.8 GHz (C3, 3,800-3,900 MHz)', award='not stated (decision dated 20 July, year not on page)', expiry='not stated', renewal='not stated')]))
# Sri Lanka
SLQ = 'licences for 100 MHz of spectrum in the 3.5 GHz band to both Dialog Axiata and SLT Mobitel and a licence for 200 MHz of spectrum in the 27 GHz band to mobile market leader Dialog Axiata'
LIC = v('Sri Lanka|Dialog', 'licenses', '10-year term', LF, 'Licences have been issued for a 10-year period under a clock-auction framework.', [dict(band='3.5 GHz; 27 GHz', award='not stated', expiry='not stated (10-year period)', renewal='not stated')])
OPERATORS['Sri Lanka|Dialog'] = dict(spectrum_low=ND('no source read on sub-1 GHz holdings'),
    spectrum_mid=v('Sri Lanka|Dialog', 'spectrum_mid', '3.5 GHz 100 MHz', LT, SLQ, dict(mhz=None, label='3.5 GHz: 100 (Dec 2025 auction); earlier holdings not totalled (partial)')),
    spectrum_high=v('Sri Lanka|Dialog', 'spectrum_high', '27 GHz 200 MHz', LT, SLQ, dict(mhz=None, label='27 GHz: 200 (Dec 2025 auction) (partial)')), licenses=LIC)
OPERATORS['Sri Lanka|SLT-Mobitel'] = dict(spectrum_low=ND('no source read on sub-1 GHz holdings'),
    spectrum_mid=v('Sri Lanka|SLT-Mobitel', 'spectrum_mid', '3.5 GHz 100 MHz', LT, SLQ, dict(mhz=None, label='3.5 GHz: 100 (Dec 2025 auction); earlier holdings not totalled (partial)')),
    spectrum_high=ND('the 27 GHz licence is reported for Dialog only; no source says SLT-Mobitel holds no mmWave'),
    licenses=v('Sri Lanka|SLT-Mobitel', 'licenses', '10-year term', LF, 'Licences have been issued for a 10-year period under a clock-auction framework.', [dict(band='3.5 GHz', award='not stated', expiry='not stated (10-year period)', renewal='not stated')]))
# Philippines
PQ = 'The NTC has today approved the use by Smart Communications Inc. of certain radio frequencies in the 700 megahertz (MHz), 900MHz, 1800 MHz, 2300 MHz, and 2500 MHz bands'
OPERATORS['Philippines|Smart'] = dict(
    spectrum_low=v('Philippines|Smart', 'spectrum_low', '2016 NTC approval', GMA, PQ, dict(mhz=None, label='700 MHz; 900 MHz (MHz amounts not stated) (partial)')),
    spectrum_mid=v('Philippines|Smart', 'spectrum_mid', '2016 NTC approval', GMA, PQ, dict(mhz=None, label='1800 MHz; 2300 MHz; 2500 MHz (MHz amounts not stated; 3.5 GHz not covered) (partial)')),
    spectrum_high=ND('no source read'), licenses=ND('NTC licence terms not read'))
OPERATORS['Philippines|Globe'] = dict(
    spectrum_low=v('Philippines|Globe', 'spectrum_low', '2016 NTC approval of 700 MHz co-use', GMA, 'the National Telecommunications Commission (NTC) has given Globe Telecom Inc. and Smart Communications Inc. the permission to co-use certain radio frequencies in the coveted 700 megahertz spectrum', dict(mhz=None, label='700 MHz: co-use with Smart (MHz not stated) (partial)')),
    spectrum_mid=ND('no source read on Globe mid-band holdings'), spectrum_high=ND('no source read'), licenses=ND('NTC licence terms not read'))
OPERATORS['Philippines|DITO'] = ND4('no NTC or press page on DITO holdings page-read')
OPERATORS['Samoa|Digicel'] = ND4('no regulator or press page on Samoa 5G spectrum page-read')
OPERATORS['Tonga|Digicel'] = ND4('only a 5G test permission for 2500 and 3500 MHz was read, not holdings')
OPERATORS['Tonga|TCC'] = ND4('only a 5G test permission for 2500 and 3500 MHz was read, not holdings')
