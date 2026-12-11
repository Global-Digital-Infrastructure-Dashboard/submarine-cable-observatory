"""Spectrum/restrictions batch spectrum05: Middle East, 10 countries, 28 non-core operators.
Notes: sources read via WebFetch (saved text not kept): CST Saudi 2024 auction release, BTK Turkey 2025 results page,
Developing Telecoms (Israel 2020), TeleGeography Gulf guide (2018-19), RCR Wireless (Qatar), CMS guide (Oman, UAE, Turkiye).
Band MHz are partial unless a source gives the full holding. Vendor restriction: UAE no, Oman no (CMS guide); all others
ND (CMS Turkiye: only "No specific comments"; Israel FDI screening is not a vendor restriction). Turkey BTK page gives
package winners but not which band each package covers, so Turkish spectrum is ND. CITRA Kuwait PDF unreadable via fetch;
Jordan, Bahrain, Iran: no per-operator source read.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schema import V, ND, register
register(domains={'government': ['btk.gov.tr', 'www.btk.gov.tr', 'cst.gov.sa', 'www.cst.gov.sa'],
                  'news': ['resources.telegeography.com', 'rcrwireless.com', 'www.rcrwireless.com'],
                  'research_industry_group': ['cms.law']})
CODED_AT = '2026-12-11'
CST = 'https://cst.gov.sa/en/mediacenter/pressreleases/Pages/2024111101.aspx'
BTK = 'https://btk.gov.tr/en/news/turkiye-yi-iletisimde-ileriye-tasiyacak-5g-ihalesi-tamamlandi'
DT_IL = 'https://developingtelecoms.com/telecom-business/telecom-regulation/9888-israel-shares-out-5g-spectrum.html'
TG = 'https://resources.telegeography.com/5g-spectrum-auctions-in-gulf-states-bahrain-kuwait-oman-qatar-saudi-arabia-and-uae'
RCR = 'https://rcrwireless.com/20190103/business/qatar-awards-5g-frequencies-under-new-unified-telecom-licenses'
CMS_OM = 'https://cms.law/en/int/expert-guides/cms-expert-guide-to-5g-regulation-and-law/oman'
CMS_AE = 'https://cms.law/en/int/expert-guides/cms-expert-guide-to-5g-regulation-and-law/united-arab-emirates'
CMS_TR = 'https://cms.law/en/int/expert-guides/cms-expert-guide-to-5g-regulation-and-law/turkiye'
NOREG = 'no source describing the national high-risk-vendor regime was found (page-read)'
Q = dict(
    cst_auction='the Spectrum Auction in the Frequency Bands (600, 700, 3800) MHz for Mobile Telecommunication Networks',
    stc='STC won a total of (40) MHz in the frequency band (600) MHz and a total of (100) MHz in the frequency band (3800) MHz',
    mobily_low='while Mobily won a total of (20) MHz in the frequency band (700) MHz',
    mobily_mid='and a total of (100) MHz in the frequency band (3800) MHz',
    zain='and Zain won a total of (30) MHz in the frequency band (600) MHz.',
    btk_tc='Turkcell İletişim Hizmetleri A.Ş. acquired a total of 5 frequency packages: A1, B1, B4, B5, and B6',
    btk_tt='Türk Telekomünikasyon A.Ş. won 4 licenses for A3, B2, B7, and B8 packages',
    btk_vf='Vodafone Telekomünikasyon A.Ş. acquired 2 frequency rights including A2 and B3 packages',
    btk_exp='The winners of the tender will be authorized until December 31, 2042.',
    il_partner='Partner Communications and HOT Mobile now have 10 MHz in the 700 MHz frequency band, 20 MHz in the 2.6 GHz band',
    il_cellcom='Cellcom and its partners to the shared cellular network secured 10 MHz in the 700 MHz band, 20 MHz in the 2.6 GHz band',
    qa='The CRA has initially assigned to each company 100 megahertz within the 3.5 – 3.8 GHz frequency band',
    om_omantel='Omantel allocated 100MHz in the 3400MHz-3500MHz band and Ooredoo awarded the 3500MHz-3600MHz frequencies.',
    om_cms='Omantel and Ooredoo have been granted rights to use 100MHz of 5G spectrum',
    om_noreg='there have been no specific public statements or regulatory measures in Oman addressing cybersecurity concerns',
    ae_e='Of the n78 frequency band, 300 MHz (3300 MHz to 3600 MHz) is allocated to e& and 200 MHz (3600 MHz to 3800 MHz) to Du,',
    ae_e41='and 94 MHz (2596 MHz to 2690 MHz) to e&.',
    ae_du41='while in the n41 frequency band, 100 MHz (2496 M Hz to 2596 MHz) is allocated to Du,',
    ae_mm='n 2021 both e& and Du were allocated 1 GHz each of millimetre wave spectrum in 25.527.5 GHz to support eMBB applications.',
    ae_noreg='The UAE does not have any official policy against the use of Chinese technology.',
)
COUNTRIES = {
    'Bahrain': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('TRA assignment decisions not read; TeleGeography 2018-19 guide only forecasts assignment')),
    'Iran': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no regulator source on a 5G assignment read')),
    'Israel': dict(vendor_restriction_exists=ND(NOREG + '; FDI screening committee is not a vendor restriction'),
                   spectrum_award_mechanism=ND('Globes/Developing Telecoms pages describe a ministry tender but do not state the award format')),
    'Jordan': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source read states how 5G spectrum was assigned')),
    'Kuwait': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('CITRA 5G-Advanced PDF could not be read; TeleGeography gives no Kuwait award')),
    'Oman': dict(vendor_restriction_exists=V('no', CMS_OM, Q['om_noreg']),
                 spectrum_award_mechanism=ND('CMS says the TRA "has allocated spectrum" but not by what procedure')),
    'Qatar': dict(vendor_restriction_exists=ND(NOREG),
                  spectrum_award_mechanism=ND('RCR/TeleGeography report CRA assignment via licence amendments; procedure type not stated')),
    'Saudi Arabia': dict(vendor_restriction_exists=ND(NOREG),
                         spectrum_award_mechanism=V(['auction'], CST, Q['cst_auction'])),
    'Turkey': dict(vendor_restriction_exists=ND('CMS guide: only "No specific comments have been made about 5G cybersecurity or the potential use of Chinese technology"; no instrument read'),
                   spectrum_award_mechanism=ND('BTK page names package winners and bid amounts but its text does not state the procedure in English wording read')),
    'United Arab Emirates': dict(vendor_restriction_exists=V('no', CMS_AE, Q['ae_noreg']),
                                 spectrum_award_mechanism=ND('CMS page read does not give a quotable statement of the assignment procedure')),
}
def _nd(reason='no per-operator source read'):
    return dict(spectrum_low=ND(reason), spectrum_mid=ND(reason), spectrum_high=ND(reason), licenses=ND(reason))
def _turkey(q):
    return dict(spectrum_low=ND('BTK page does not say which band each package covers'),
                spectrum_mid=ND('BTK page does not say which band each package covers'),
                spectrum_high=ND('no source read'),
                licenses=V([dict(band='700 MHz and 3.5 GHz packages (per-operator band not stated)', award='not stated', expiry='2042-12-31', renewal='not stated')], BTK, Q['btk_exp']))
OPERATORS = {
    'Saudi Arabia|stc': dict(
        spectrum_low=V(dict(mhz=None, label='600 MHz: 40 (partial)'), CST, Q['stc']),
        spectrum_mid=V(dict(mhz=None, label='3800 MHz: 100 (partial)'), CST, Q['stc']),
        spectrum_high=ND('no source read on stc mmWave'), licenses=ND('licence terms not stated in the CST release read')),
    'Saudi Arabia|Mobily': dict(
        spectrum_low=V(dict(mhz=None, label='700 MHz: 20 (partial)'), CST, Q['mobily_low']),
        spectrum_mid=V(dict(mhz=None, label='3800 MHz: 100 (partial)'), CST, Q['mobily_mid']),
        spectrum_high=ND('no source read on Mobily mmWave'), licenses=ND('licence terms not stated in the CST release read')),
    'Saudi Arabia|Zain': dict(
        spectrum_low=V(dict(mhz=None, label='600 MHz: 30 (partial)'), CST, Q['zain']),
        spectrum_mid=ND('Zain won no 3800 MHz in this auction; earlier 3.5 GHz holding not read'),
        spectrum_high=ND('no source read on Zain mmWave'), licenses=ND('licence terms not stated in the CST release read')),
    'Turkey|Turkcell': _turkey(Q['btk_tc']),
    'Turkey|Türk Telekom': _turkey(Q['btk_tt']),
    'Turkey|Vodafone': _turkey(Q['btk_vf']),
    'Israel|Partner': dict(
        spectrum_low=V(dict(mhz=None, label='700 MHz: 10 (jointly with HOT Mobile) (partial)'), DT_IL, Q['il_partner']),
        spectrum_mid=V(dict(mhz=None, label='2.6 GHz: 20 (jointly with HOT Mobile) (partial)'), DT_IL, Q['il_partner']),
        spectrum_high=ND('no source read'), licenses=ND('no licence terms read')),
    'Israel|HOT': dict(
        spectrum_low=V(dict(mhz=None, label='700 MHz: 10 (jointly with Partner) (partial)'), DT_IL, Q['il_partner']),
        spectrum_mid=V(dict(mhz=None, label='2.6 GHz: 20 (jointly with Partner) (partial)'), DT_IL, Q['il_partner']),
        spectrum_high=ND('no source read'), licenses=ND('no licence terms read')),
    'Israel|Cellcom': dict(
        spectrum_low=V(dict(mhz=None, label='700 MHz: 10 (with partners to the shared network) (partial)'), DT_IL, Q['il_cellcom']),
        spectrum_mid=V(dict(mhz=None, label='2.6 GHz: 20 (with partners to the shared network) (partial)'), DT_IL, Q['il_cellcom']),
        spectrum_high=ND('no source read'), licenses=ND('no licence terms read')),
    'Israel|Pelephone': _nd('no per-operator spectrum source read'),
    'Qatar|Ooredoo': dict(
        spectrum_low=ND('no per-operator source read'),
        spectrum_mid=V(dict(mhz=None, label='3.5-3.8 GHz: 100 (initial assignment) (partial)'), RCR, Q['qa']),
        spectrum_high=ND('no source read on mmWave assignment'), licenses=ND('no licence terms read')),
    'Qatar|Vodafone': dict(
        spectrum_low=ND('no per-operator source read'),
        spectrum_mid=V(dict(mhz=None, label='3.5-3.8 GHz: 100 (initial assignment) (partial)'), RCR, Q['qa']),
        spectrum_high=ND('no source read on mmWave assignment'), licenses=ND('no licence terms read')),
    'Oman|Omantel': dict(
        spectrum_low=ND('no per-operator source read'),
        spectrum_mid=V(dict(mhz=None, label='3400-3500 MHz: 100 (partial)'), TG, Q['om_omantel']),
        spectrum_high=ND('no source read'), licenses=ND('no licence terms read')),
    'Oman|Ooredoo': dict(
        spectrum_low=ND('no per-operator source read'),
        spectrum_mid=V(dict(mhz=None, label='3500-3600 MHz: 100 (partial)'), CMS_OM, Q['om_cms']),
        spectrum_high=ND('no source read'), licenses=ND('no licence terms read')),
    'Oman|Vodafone': _nd('no source read gives the third operator\'s holding'),
    'United Arab Emirates|e& (Etisalat)': dict(
        spectrum_low=ND('no per-operator source read'),
        spectrum_mid=V(dict(mhz=None, label='3300-3600 MHz (n78): 300; 2596-2690 MHz (n41): 94 (partial)'), CMS_AE, Q['ae_e'] + ' ' + Q['ae_e41']),
        spectrum_high=V(dict(mhz=None, label='25.5-27.5 GHz: 1000 (partial)'), CMS_AE, Q['ae_mm']),
        licenses=ND('no licence terms read')),
    'United Arab Emirates|du': dict(
        spectrum_low=ND('no per-operator source read'),
        spectrum_mid=V(dict(mhz=None, label='3600-3800 MHz (n78): 200; 2496-2596 MHz (n41): 100 (partial)'), CMS_AE, Q['ae_e'] + ' ' + Q['ae_du41']),
        spectrum_high=V(dict(mhz=None, label='25.5-27.5 GHz: 1000 (partial)'), CMS_AE, Q['ae_mm']),
        licenses=ND('no licence terms read')),
}
for k in ['Iran|MCI', 'Iran|MTN Irancell', 'Jordan|Orange', 'Jordan|Zain Jordan', 'Jordan|Umniah', 'Kuwait|Ooredoo', 'Kuwait|Zain',
          'Kuwait|stc', 'Bahrain|Zain', 'Bahrain|stc', 'Bahrain|Batelco', 'Omantel_placeholder']:
    if k != 'Omantel_placeholder':
        OPERATORS[k] = _nd('no regulator or operator source read for this holding')
