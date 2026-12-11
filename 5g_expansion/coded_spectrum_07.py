"""Spectrum/restrictions batch spectrum07: Africa B (Libya ... Senegal) plus Mayotte and Reunion (25 non-core operators).
Notes: Reunion/Mayotte per-operator 700 MHz and 3.4-3.8 GHz ranges come from the Arcep authorisation decisions (22-0875/76/78/79/80,
25-0749/50/51); MHz totals are never coded (operators also hold older 900/1800/2100 bands), so low/mid are partial with the
Arcep sub-band ranges as the label. French vendor law (loi 2019-810) was NOT confirmed to extend to the overseas departments
(Legifrance blocked, no source read), so Reunion/Mayotte restriction = ND. Morocco ANRT 2025: MHz per operator known (IAM 120,
Orange/Inwi 70) but bands not stated, so spectrum classes ND. Nigeria: 100 MHz lot size appears only in search snippets, not in
saved pages, so MHz not coded; Airtel's Dec 2022 award is 'sole bidder, assignment stage' (completion not read). Mauritania
(Apr 2026) and Mozambique (Jun 2026) awards give no per-operator bands. Namibia: only the Oct 2023 700/800 MHz auction is
sourced (MTC Lot C); the 3.5 GHz re-auction outcome was not found. Libya, Madagascar, Malawi, Rwanda: no source on a 5G award
page-read (ND). Vendor restriction: Mozambique no (CMS: Chinese technology welcomed); all others ND (CMS Morocco/Mauritius say the
government made no cybersecurity statement; no instrument found elsewhere). Mozambique award page is innovation-village.com
(tech news site, not a regulator; flagged for the coordinator).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schema import V, ND, register
register(domains={'government': ['arcep.fr', 'www.arcep.fr', 'icta.mu', 'www.icta.mu'],
                  'news': ['developingtelecoms.com', 'www.developingtelecoms.com', 'peopleandpowerngr.com', 'thisdaylive.com', 'www.thisdaylive.com',
                           'dakaractu.com', 'www.dakaractu.com', 'fr.le360.ma', 'innovation-village.com'],
                  'research_industry_group': ['cms.law']})
CODED_AT = '2026-12-11'
NOREG = 'no source describing the national high-risk-vendor regime was found (page-read)'
NOAWARD = 'no regulator or trade-press source on this operator\'s 5G spectrum was found (page-read)'
ND4 = lambda why: dict(spectrum_low=ND(why), spectrum_mid=ND(why), spectrum_high=ND(why), licenses=ND(why))
HIGH = ND('no source on mmWave (above 24 GHz) holdings read')
AR = 'https://www.arcep.fr/uploads/tx_gsavis/22-%s.pdf'
ARP = 'https://www.arcep.fr/actualites/les-communiques-de-presse/detail/n/attribution-frequences-reunion-mayotte-310522.html'
A49 = 'https://arcep.fr/uploads/tx_gsavis/25-0749.pdf'
A50 = 'https://arcep.fr/uploads/tx_gsavis/25-0750.pdf'
A51 = 'https://arcep.fr/uploads/tx_gsavis/25-0751.pdf'
PPN = 'https://peopleandpowerngr.com/2021/12/mtn-mafab-emerge-winners-of-nigerias-5g-spectrum-auction/'
TD = 'https://www.thisdaylive.com/2022/12/08/airtel-wins-5g-licence-emerges-sole-bidder-for-additional-two-lots-in-3-5ghz-spectrum-auction/'
L360 = 'https://fr.le360.ma/economie/telecoms-maroc-telecom-wana-et-orange-obtiennent-la-licence-5g-en-contrepartie-de-21-milliards-de_JD5DMZQX2RCSVDPISZQQZFFYNU/'
DKR = 'https://www.dakaractu.com/ARTP-Attribution-de-la-Licence-5G-La-SONATEL-est-l-unique-operateur-attributaire-a-345-milliards-de-Francs-CFA_a235815.html'
ICTA = 'https://www.icta.mu/5g-licences-mobile'
DTMU = 'https://www.developingtelecoms.com/telecom-business/telecom-regulation/11376-mauritius-takes-a-different-approach-to-5g-licensing.html'
DTMR = 'https://developingtelecoms.com/telecom-business/telecom-regulation/20112-mauritanian-telcos-bid-us-27-1-million-for-5g-licences.html'
DTMZ = 'https://developingtelecoms.com/telecom-business/telecom-regulation/19280-mozambique-pledges-mandatory-5g-in-all-provinces-drops-spectrum-auction.html'
IVMZ = 'https://innovation-village.com/mozambique-awards-5g-spectrum-licences-paving-way-for-next-generation-connectivity/'
CMSMZ = 'https://cms.law/en/int/expert-guides/cms-expert-guide-to-5g-regulation-and-law/mozambique'
DTNA = 'https://developingtelecoms.com/telecom-business/telecom-regulation/15584-mtc-telecom-namibia-and-loc8-mobile-bag-5g-licences-at-auction.html'

COUNTRIES = {
    'Libya': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no regulator decision on Libya 5G spectrum assignment found')),
    'Madagascar': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no ARTEC 5G assignment found; 2020 Telma 5G launch was suspended, no later award read')),
    'Malawi': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source on a MACRA 5G spectrum award read')),
    'Mauritania': dict(vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=V(['auction'], DTMR, '5G licences being auctioned by the Autorité de Régulation (ARE)')),
    'Mauritius': dict(vendor_restriction_exists=ND('CMS guide: ICTA made no cybersecurity comment (no regime described); CMS page not saved, quote not confirmed here'),
        spectrum_award_mechanism=V(['comparative_selection'], DTMU, 'Each operator was asked to specify its preferred frequency blocks and to set out its commitments to network coverage. Based on this, the authority decided which blocks the operators would get.')),
    'Mayotte': dict(vendor_restriction_exists=ND('French loi 2019-810 / CPCE L.34-11: no source read states it covers Mayotte (Legifrance blocked)'),
        spectrum_award_mechanism=V(['administrative_allocation'], A50, 'la société SRR a demandé à l’Arcep l’attribution d’une autorisation d’utilisation de 120 MHz en bande 3,4 – 3,8 GHz')),
    'Morocco': dict(vendor_restriction_exists=ND('CMS guide: government gave no 5G cybersecurity information; no instrument found'),
        spectrum_award_mechanism=V(['comparative_selection'], L360, 'Les notes attribuées aux candidats dans le cadre de l’évaluation sont de 87 pour Itissalat Al-Maghrib, 85 pour Médi Telecom et 87 pour Wana Corporate.')),
    'Mozambique': dict(
        vendor_restriction_exists=V('no', CMSMZ, 'No significant comments. Mozambique has welcomed the use of Chinese technology'),
        spectrum_award_mechanism=V(['administrative_allocation'], DTMZ, 'the country will adopt an administrative allocation model to accelerate 5G rollout')),
    'Namibia': dict(vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=V(['auction'], DTNA, 'The Communications Regulatory Authority of Namibia (CRAN) has issued three 5G licences following its sale of spectrum in the 700MHz and 800MHz bands last week.')),
    'Nigeria': dict(vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=V(['auction'], PPN, 'with ascending clock auction system adopted by the commission')),
    'Reunion': dict(vendor_restriction_exists=ND('French loi 2019-810 / CPCE L.34-11: no source read states it covers La Reunion (Legifrance blocked)'),
        spectrum_award_mechanism=V(['auction', 'administrative_allocation'], ARP, 'Les enchères principales, qui se sont tenues le 15 décembre 2021, ont permis de déterminer l’obtention par les lauréats, à l’issue des procédures, du reste des fréquences disponibles dans les bandes 700 MHz')),
    'Rwanda': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no RURA 5G assignment found (MTN launched 5G Jun 2025; band not stated in sources read)')),
    'Senegal': dict(vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=V(['comparative_selection'], DKR, 'un appel à candidature, restreint aux opérateurs nationaux, a été lancé')),
}
OPERATORS = {}
for k in ['Libya|Al-Madar', 'Madagascar|Telma', 'Malawi|TNM', 'Rwanda|MTN', 'Senegal|Free']:
    OPERATORS[k] = ND4(NOAWARD)
OPERATORS['Senegal|Free'] = ND4('Free (Saga Africa Holding) bid was not accepted in the 2023 5G tender; no 5G licence found')
OPERATORS['Mauritania|Mattel'] = ND4('Mattel provisional 5G licence winner (Apr 2026) but no band or MHz stated in sources read')
OPERATORS['Mauritania|Chinguitel'] = ND4('Chinguitel provisional 5G licence winner (Apr 2026) but no band or MHz stated in sources read')
OPERATORS['Mauritania|Rimatel'] = ND4('Rimatel provisional 5G licence winner (Apr 2026) but no band or MHz stated in sources read')
for k in ['Mauritania|Mattel', 'Mauritania|Chinguitel', 'Mauritania|Rimatel']:
    OPERATORS[k]['licenses'] = V([dict(band='5G (bands not stated)', award='2026-04 (provisional)', expiry='not stated', renewal='not stated')], DTMR,
                                 'ARE has validated all four bids, which means all four telcos are provisional winners.')

# Nigeria
NGW = 'MTN Nigeria Plc and Mafab Communications Ltd have emerged the two successful winners of the 3.5 gigahertz (GHz) spectrum auction'
for k in ['Nigeria|MTN', 'Nigeria|MCOM']:
    OPERATORS[k] = dict(spectrum_low=ND('no source read on sub-1 GHz holdings'),
        spectrum_mid=V(dict(mhz=None, label='3.5 GHz: one lot, MHz not stated in page (partial)'), PPN, NGW),
        spectrum_high=HIGH,
        licenses=V([dict(band='3.5 GHz', award='2021-12', expiry='not stated', renewal='not stated')], PPN, NGW))
OPERATORS['Nigeria|Airtel'] = dict(spectrum_low=ND('no source read on sub-1 GHz holdings'),
    spectrum_mid=V(dict(mhz=None, label='3.5 GHz: one lot, sole bidder Dec 2022, assignment stage (partial)'), TD, 'Having met all the provision in the IM, Airtel has, therefore, emerged as the sole Bidder.'),
    spectrum_high=HIGH,
    licenses=V([dict(band='3.5 GHz', award='2022-12', expiry='not stated', renewal='not stated')], TD, 'Consequently, there shall be no further bidding and the Commission will proceed to the Assignment Stage'))

# Morocco
MA = 'Les contreparties financières versées pour l’obtention des licences s’élèvent à 900 millions de dirhams toutes taxes comprises pour Itissalat Al-Maghrib en contrepartie de 120 MHz, et à 600 millions de dirhams pour Médi Telecom et Wana Corporate, chacune pour 70 MHz.'
for k in ['Morocco|Orange', 'Morocco|Maroc Telecom', 'Morocco|Inwi']:
    OPERATORS[k] = dict(spectrum_low=ND('le360 gives MHz per operator but not the bands'), spectrum_mid=ND('le360 gives MHz per operator but not the bands'), spectrum_high=HIGH,
        licenses=V([dict(band='5G (bands not stated; %s MHz)' % ('120' if 'Telecom' in k else '70'), award='2025-07', expiry='not stated', renewal='not stated')], L360, MA))

# Senegal Orange
OPERATORS['Senegal|Orange'] = dict(spectrum_low=ND('no band or MHz stated'), spectrum_mid=ND('no band or MHz stated'), spectrum_high=HIGH,
    licenses=V([dict(band='5G (bands not stated)', award='2023-07 (provisional)', expiry='not stated', renewal='concession conventions renewed with 5G scope')], DKR,
               'La commission a ainsi sélectionné l’opérateur SONATEL SA comme attributaire provisoire pour son offre technique conforme'))

# Mauritius
MU = 'Cellplus Ltd, Emtel Ltd and Mahanagar Telecom Mauritius Limited (MTML) are the three mobile operators braced for deploying 5G services'
for k in ['Mauritius|Emtel', 'Mauritius|Mauritius Telecom']:
    OPERATORS[k] = dict(spectrum_low=ND('no per-operator holdings stated'), spectrum_mid=ND('ICTA: 300 MHz in 2.6 and 3.5 GHz made available; per-operator blocks not stated'), spectrum_high=HIGH,
        licenses=V([dict(band='2.6 GHz and 3.5 GHz (per-operator blocks not stated)', award='2021-06', expiry='not stated', renewal='not stated')], ICTA, MU))

# Mozambique
MZ = 'The licences were issued by the National Institute of Communications of Mozambique (INCM) to Tmcel, Vodacom Mozambique , and Movitel'
for k in ['Mozambique|Vodacom', 'Mozambique|Tmcel']:
    OPERATORS[k] = dict(spectrum_low=ND('per-operator bands not stated'), spectrum_mid=ND('per-operator bands not stated'), spectrum_high=HIGH,
        licenses=V([dict(band='bids opened 700 MHz, 2.6 GHz, 3.5 GHz (per-operator bands not stated)', award='2026-06', expiry='not stated', renewal='not stated')], IVMZ, MZ))

# Namibia
OPERATORS['Namibia|MTC'] = dict(
    spectrum_low=V(dict(mhz=None, label='800 MHz: 2x20 (Lot C) (partial)'), DTNA, 'MTC bid NAD15.4 million for Lot C (2×20MHz in the 800Mhz band)'),
    spectrum_mid=ND('3.5 GHz re-auction outcome not found'), spectrum_high=HIGH,
    licenses=V([dict(band='800 MHz (Lot C)', award='2023', expiry='not stated (valid for ten years)', renewal='option to renew for a similar amount of time')], DTNA,
               'The licences are valid for ten years, and holders will have the option to renew them for a similar amount of time.'))

# Reunion / Mayotte (Arcep authorisations)
def arc(low, lowq, mid, midq, url_low, url_mid, award, exp, expq, renew, expurl=None, expurl_tag=''):
    return dict(spectrum_low=V(dict(mhz=None, label=low), url_low, lowq), spectrum_mid=V(dict(mhz=None, label=mid), url_mid, midq), spectrum_high=HIGH,
                licenses=V([dict(band=('700 MHz and ' if 'Mayotte' not in expurl_tag else '') + mid.split(':')[0], award=award, expiry=exp, renewal=renew)], expurl or url_mid, expq))
REN = 'extension to 2042-05-23 subject to holder agreement; renewal conditions notified two years before expiry'
EXQ = 'arrive à échéance le 23 mai 2037'
OPERATORS['Reunion|Orange'] = arc('700 MHz: 708-718/763-773 (partial)', 'Les fréquences attribuées à la société Orange dans la bande 700 MHz à La Réunion sont les suivantes : 708 - 718 MHz et 763 - 773 MHz.',
    '3.4-3.8 GHz: 3600-3700 (partial)', 'Les fréquences attribuées à la société Orange dans la bande 3, 4 - 3,8 GHz à La Réunion sont les suivantes : 3600 - 3700 MHz.',
    AR % '0875', AR % '0875', '2022-05-24', '2037-05-23', 'mai 2022 et arrive à échéance le 23 mai 2037', REN)
OPERATORS['Reunion|SRR'] = arc('700 MHz: 728-733/783-788 (partial)', 'dans la bande 700 MHz pour les deux sous-bandes 728 - 733 MHz et 783 - 788 MHz',
    '3.4-3.8 GHz: 3500-3600 (partial)', '3500 - 3600 MHz',
    AR % '0876', AR % '0876', '2022-05-24', '2037-05-23', 'et arrive à échéance le 23 mai 2037', REN)
OPERATORS['Reunion|Telco OI'] = arc('700 MHz: 718-728/773-783 (partial)', 'Les fréquences attribuées à la société Telco OI dans la bande 700 MHz à La Réunion sont les suivantes : 718 - 728 MHz et 773 - 783 MHz',
    '3.4-3.8 GHz: 3700-3800 (partial)', 'dans la bande 3, 4 - 3,8 GHz à La Réunion sont les suivantes : 3700 - 3800 MHz',
    AR % '0878', AR % '0878', '2022-05-24', '2037-05-23', 'et arrive à échéance le 23 mai 2037', REN)
OPERATORS['Reunion|Zeop Mobile'] = arc('700 MHz: 703-708/758-763 (partial)', 'Les fréquences attribuées à la société ZEOP MOBILE dans la bande 700 MHz à La Réunion sont les suivantes : 703 - 708 MHz et 758 - 763 MHz',
    '3.4-3.8 GHz: 3420-3500 (partial)', 'dans la bande 3, 4 - 3,8 GHz à La Réunion sont les suivantes : 3420 - 3500 MHz',
    AR % '0879', AR % '0879', '2022-05-24', '2037-05-23', 'et arrive à échéance le 23 mai 2037', REN)
OPERATORS['Mayotte|Orange'] = arc('700 MHz: 708-718/763-773 (partial)', 'Les fréquences attribuées à la société Orange dans la bande 700 MHz à Mayotte sont les suivantes : 708 - 718 MHz et 763 - 773 MHz',
    '3.4-3.8 GHz: 3420-3540 (partial)', 'Les fréquences attribuées à la société Orange à Mayotte sont les suivantes : 3420 – 3540 MHz',
    AR % '0880', A49, '2025-04-17', '2040-04-17', 'Elle arrive à échéance le 17 avril 2040.', 'conditions of renewal notified at least two years before expiry', expurl_tag='Mayotte')
