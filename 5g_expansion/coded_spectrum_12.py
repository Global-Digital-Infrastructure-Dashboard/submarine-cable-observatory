"""Spectrum/restrictions batch spectrum12: Argentina, Barbados, Bermuda, Bolivia, Brazil, British Virgin Islands, Cayman Islands, Chile,
Colombia, Costa Rica, Dominican Republic (32 non-core operators).
Notes: Brazil from the Anatel Nov 2021 auction as reported by Teletime/Convergencia Digital/Canaltech/Olhar Digital (Anatel results page not read;
lot sizes from Teletime; Brisanet's Centro-Oeste lot size and Unifique's share of Consorcio 5G Sul not stated, so partial). 2026 Anatel 700 MHz
auction: only proposals reported (no award/licence), so not counted as held. Argentina (ENACOM Oct 2023) from DPL News/Telesemana/RCR;
Colombia (MinTIC Dec 2023) from RCR: Tigo and Movistar bid as one joint venture (one 80 MHz block, split not stated), 2.5 GHz block size not stated.
Chile from Diario Financiero: 2021 concurso (Movistar, Entel, WOM 5x10 MHz each at 3.5 GHz) and 2024 (Claro 5x10); sealed-bid price concurso coded
'auction' (press calls the tie-break rounds subasta). Costa Rica: Decree 44196-MSP-MICITT (La Nacion) is binding on 5G equipment purchase from
non-Budapest-Convention countries; scope/instrument details not stated in pages read (court challenge: a provisional suspension was reported,
then a later article reports the injunction request rejected; status of the decree not verified beyond that), so restriction yes/binding, scope ND.
Vendor restriction other countries ND (no regime source read). Barbados, Bermuda, Bolivia, BVI, Cayman, Dominican Republic: no page read (ND).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schema import V, ND, register
register(domains={'news': ['teletime.com.br', 'convergenciadigital.com.br', 'canaltech.com.br', 'olhardigital.com.br', 'rcrwireless.com',
                           'dplnews.com', 'telesemana.com', 'df.cl', 'nacion.com', 'www.nacion.com', 'www.df.cl', 'www.telesemana.com']})
CODED_AT = '2026-12-11'
LOG = []
def v(op, field, claim, url, quote, val):
    LOG.append((op, field, claim, url, quote)); return V(val, url, quote)
TELE = 'https://teletime.com.br/04/11/2021/claro-tim-e-vivo-levam-blocos-nacionais-de-35-ghz-no-leilao-de-5g/'
CD = 'https://convergenciadigital.com.br/telecom/com-vrias-disputas-anatel-vende-lotes-regionais-de-5g-por-r-1918-bilho/'
CT = 'https://canaltech.com.br/telecom/leilao-do-5g-termina-com-r-467-bi-e-6-operadoras-estreantes-na-internet-movel-200976/'
OD = 'https://olhardigital.com.br/2021/11/05/pro/leilao-do-5g/'
TT26 = 'https://teletime.com.br/04/05/2026/brisanet-unifique-amazonia-5g-e-iez-vencem-leilao-de-700-mhz/'
AR = 'https://dplnews.com/?p=211546'
CO = 'https://www.rcrwireless.com/20231221/spectrum/colombian-operators-secure-5g-spectrum'
CL21 = 'https://www.df.cl/empresas/telecom-tecnologia/gobierno-logra-recaudar-mas-de-us-450-millones-en-las-tres-bandas'
CL24 = 'https://www.df.cl/empresas/telecom-tecnologia/claro-gana-el-concurso-publico-de-5g-tras-ofrecer-casi-us-90-millones'
CRN = 'https://www.nacion.com/el-pais/servicios/gobierno-excluye-a-china-para-proveer-tecnologia/JHUNMNMCDJAMRABB7B5OQPMSHA/story/'
NOREG = 'no source describing the national high-risk-vendor regime was found (page-read)'
ND4 = lambda why: dict(spectrum_low=ND(why), spectrum_mid=ND(why), spectrum_high=ND(why), licenses=ND(why))
COUNTRIES = {
    'Brazil': dict(vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=v('Brazil', 'spectrum_award_mechanism', 'auction', CD, 'Sercomtel, Brisanet, Consórcio 5G Sul, Cloud2u e Algar venceram com ágios de 358% a 13.741%', ['auction'])),
    'Argentina': dict(vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=v('Argentina', 'spectrum_award_mechanism', 'auction', AR, 'Subasta 5G en Argentina: Claro, Personal y Movistar ganan espectro en 3.5 GHz', ['auction'])),
    'Colombia': dict(vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=v('Colombia', 'spectrum_award_mechanism', 'auction', CO, 'have all secured 5G licenses in a spectrum auction carried out by Colombia’s ICT Ministry MinTIC', ['auction'])),
    'Chile': dict(vendor_restriction_exists=ND(NOREG),
        spectrum_award_mechanism=v('Chile', 'spectrum_award_mechanism', 'concurso with sealed price bids', CL21, 'Tras recibir los sobres cerrados con las propuestas, se declaró como vencedores a Movistar Chile, Entel y WOM.', ['auction'])),
    'Costa Rica': dict(
        vendor_restriction_exists=v('Costa Rica', 'vendor_restriction_exists', 'decree limits 5G equipment to Budapest Convention countries', CRN, 'establece la obligación de que solo se podrán adquirir equipos o programas para servicios de 5G de empresas que provengan de países que hayan ratificado el Convenio sobre la Ciberdelincuencia', 'yes'),
        restriction_instrument_type=v('Costa Rica', 'restriction_instrument_type', 'executive decree', CRN, 'El decreto Nº 44196-MSP-MICITT, publicado el 31 de agosto en el Diario Oficial La Gaceta', ['statute']),
        restriction_bindingness=v('Costa Rica', 'restriction_bindingness', 'obligation', CRN, 'establece la obligación de que solo se podrán adquirir equipos o programas para servicios de 5G', 'binding'),
        restriction_scope=ND('pages read do not say which network elements (core/RAN) are covered'),
        rip_and_replace_deadline=ND('no source read states a rip-and-replace requirement'),
        spectrum_award_mechanism=ND('no source on any 5G assignment read')),
    'Barbados': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source on any 5G assignment read')),
    'Bermuda': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source on any 5G assignment read')),
    'Bolivia': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source on any 5G assignment read')),
    'British Virgin Islands': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source on any 5G assignment read')),
    'Cayman Islands': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source on any 5G assignment read')),
    'Dominican Republic': dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source on any 5G assignment read')),
}
OPERATORS = {}
NOHI = 'no source read on sub-1 GHz holdings'
# Brazil
def brmid(op, label, q, url=TELE, mhz=None):
    return v(op, 'spectrum_mid', '2021 auction 3.5 GHz', url, q, dict(mhz=mhz, label=label))
Q100 = 'Dessa forma, as três grandes operadoras móveis asseguraram 100 MHz em 3,5 GHz cada uma.'
OPERATORS['Brazil|Vivo'] = dict(spectrum_low=ND(NOHI), spectrum_mid=brmid('Brazil|Vivo', '3.5 GHz: 100 (2021 auction; other bands not totalled) (partial)', Q100),
    spectrum_high=v('Brazil|Vivo', 'spectrum_high', '26 GHz lots', OD, 'Os lotes G3, G4 e G5 ficaram com a Vivo por R$ 52,824 milhões cada.', dict(mhz=None, label='26 GHz: lots G3, G4, G5 (MHz not stated) (2021 auction) (partial)')),
    licenses=ND('Anatel authorisation dates not read (press: rights last up to 20 years)'))
OPERATORS['Brazil|Claro'] = dict(spectrum_low=ND(NOHI), spectrum_mid=brmid('Brazil|Claro', '3.5 GHz: 100 (2021 auction; other bands not totalled) (partial)', Q100),
    spectrum_high=v('Brazil|Claro', 'spectrum_high', '26 GHz lots', OD, 'A Claro arrematou o lote por R$ 52,825 milhões.', dict(mhz=None, label='26 GHz: lot G1 (MHz not stated) (2021 auction) (partial)')),
    licenses=ND('Anatel authorisation dates not read'))
OPERATORS['Brazil|TIM'] = dict(spectrum_low=ND(NOHI), spectrum_mid=brmid('Brazil|TIM', '3.5 GHz: 100 (2021 auction; other bands not totalled) (partial)', Q100),
    spectrum_high=v('Brazil|TIM', 'spectrum_high', '26 GHz lot', OD, 'a Tim arrematou o bloco I6 por R$ 26 milhões', dict(mhz=None, label='26 GHz: lot I6 (MHz not stated) (2021 auction) (partial)')),
    licenses=ND('Anatel authorisation dates not read'))
OPERATORS['Brazil|Algar'] = dict(spectrum_low=ND(NOHI),
    spectrum_mid=brmid('Brazil|Algar', '3.5 GHz: 80 (lot C8, restricted sectors; 2021 auction; other bands not totalled) (partial)', 'E a Algar, com lance de R$ 2,35 milhões, que representa um ágio 358,5% sobre o preço mínimo, venceu a Fly Link na disputa pelo último lote de 80 MHz em 3,5 GHz', CD),
    spectrum_high=v('Brazil|Algar', 'spectrum_high', '26 GHz lots', OD, 'Os lotes H37, H38, H39 e H40 ficaram com a Algar Telecom', dict(mhz=None, label='26 GHz: lots H37-H40 (MHz not stated) (2021 auction) (partial)')),
    licenses=ND('Anatel authorisation dates not read'))
OPERATORS['Brazil|Brisanet'] = dict(spectrum_low=ND('2026 700 MHz auction proposals reported but no award or licence stated, not counted as held'),
    spectrum_mid=brmid('Brazil|Brisanet', '3.5 GHz: 80 Nordeste (lot C4); Centro-Oeste lot C5 (size not stated here) (2021 auction) (partial)', 'A Brisanet, que atualmente é a quarta maior provedora de conexões fixas de banda larga no país, despachou os competidores com um lance de R$ 1,25 bilhão pelos 80 MHz do 5G na Região Nordeste', CD),
    spectrum_high=ND('no source read on mmWave holdings'), licenses=ND('Anatel authorisation dates not read'))
OPERATORS['Brazil|Unifique'] = dict(spectrum_low=ND('2026 700 MHz auction proposals reported but no award or licence stated, not counted as held'),
    spectrum_mid=brmid('Brazil|Unifique', '3.5 GHz: 80 South via Consorcio 5G Sul with Copel (Unifique share not stated; 2021 auction) (partial)', 'o Consórcio 5G Sul, que é uma parceria entre a Copel e a Unifique', CD),
    spectrum_high=ND('no source read on mmWave holdings'), licenses=ND('Anatel authorisation dates not read'))
OPERATORS['Brazil|Veloso NET'] = ND4('no source read on Veloso NET spectrum')
OPERATORS['Brazil|iez!'] = ND4('2026 700 MHz auction proposal reported (iez! telecom) but no award or licence stated; nothing else read')
# Argentina
def ar(op, label, q):
    return dict(spectrum_low=ND(NOHI), spectrum_mid=v(op, 'spectrum_mid', '2023 auction 3.5 GHz', AR, q, dict(mhz=None, label=label)),
                spectrum_high=ND('no source read on mmWave holdings'), licenses=ND('ENACOM licence dates and terms not read'))
OPERATORS['Argentina|Claro'] = ar('Argentina|Claro', '3.5 GHz: 100 (3300-3400; 2023 auction; other bands not totalled) (partial)', 'Claro y Personal se quedaron con un bloque de 100 MHz cada uno, mientras que Telefónica se hizo de 50 MHz.')
OPERATORS['Argentina|Personal'] = ar('Argentina|Personal', '3.5 GHz: 100 (3400-3500; 2023 auction; other bands not totalled) (partial)', 'Claro y Personal se quedaron con un bloque de 100 MHz cada uno, mientras que Telefónica se hizo de 50 MHz.')
OPERATORS['Argentina|Movistar'] = ar('Argentina|Movistar', '3.5 GHz: 50 (3550-3600; 2023 auction; other bands not totalled) (partial)', 'la porción 3,550-3,600 MHz fue adjudicada a Telefónica por 175 millones 013 mil dólare')
# Colombia
Q80 = 'Each telco secured a block of 80 megahertz in the 3.5 GHz band, while Claro secured an additional block of spectrum in the 2.5 GHz band.'
def co(op, label, q=Q80):
    return dict(spectrum_low=ND(NOHI), spectrum_mid=v(op, 'spectrum_mid', '2023 auction 3.5 GHz', CO, q, dict(mhz=None, label=label)),
                spectrum_high=ND('no source read on mmWave holdings'), licenses=ND('MinTIC permit dates and terms not read'))
OPERATORS['Colombia|Claro'] = co('Colombia|Claro', '3.5 GHz: 80; 2.5 GHz: 1 block (size not stated) (2023 auction; other bands not totalled) (partial)')
JV = 'Tigo and Movistar previously confirmed that they formed a joint venture (JV) to participate in the spectrum auction.'
for o in ['Movistar', 'Tigo']:
    OPERATORS['Colombia|' + o] = co('Colombia|' + o, '3.5 GHz: 80 block won by the Tigo-Movistar joint venture (Union Temporal; split between partners not stated) (2023 auction) (partial)', JV)
OPERATORS['Colombia|DirecTV'] = ND4('no source read on DirecTV Colombia spectrum')
# Chile
def cl(op, label, url, q):
    return dict(spectrum_low=ND(NOHI), spectrum_mid=v(op, 'spectrum_mid', 'Subtel 3.5 GHz concurso', url, q, dict(mhz=None, label=label)),
                spectrum_high=ND('no source read on mmWave holdings'), licenses=ND('Subtel concession dates and terms not read'))
Q21 = 'Cada una obtuvo cinco bloques de 10 MHz, dejando a Claro y Borealnet con las manos vacías.'
OPERATORS['Chile|Movistar'] = cl('Chile|Movistar', '3.5 GHz: 5x10 (2021 concurso; other bands not totalled) (partial)', CL21, Q21)
OPERATORS['Chile|Entel'] = cl('Chile|Entel', '3.5 GHz: 5x10 (2021 concurso; other bands not totalled) (partial)', CL21, Q21)
OPERATORS['Chile|WOM'] = dict(cl('Chile|WOM', '3.5 GHz: 5x10 (2021 concurso; other bands not totalled) (partial)', CL21, Q21),
    spectrum_high=v('Chile|WOM', 'spectrum_high', 'WOM total spectrum incl. 26 GHz', CL21, 'WOM resaltó que aumentó su base espectral desde de 60 MHz -sólo en la banda AWS- a sumar 500 MHz a través de la licitación, con bandas que van desde la 700 MHz hasta la milimétrica de 26 GHz.', dict(mhz=None, label='26 GHz: held (MHz not stated; part of 500 MHz total WOM cites) (partial)')))
OPERATORS['Chile|Claro'] = cl('Chile|Claro', '3.5 GHz: 5x10 (2024 concurso; Claro earlier holdings not totalled) (partial)', CL24, 'Claro se adjudicó los cinco bloques de 10 MHz de la banda de 3,5 GHz que fueron licitados por casi US$ 90 millones.')
# Remaining: ND
for k in ['Dominican Republic|Claro', 'Dominican Republic|Altice', 'Barbados|FLOW', 'Barbados|Digicel', 'Bermuda|One', 'Bermuda|Digicel', 'Bermuda|Paradise Mobile',
          'Costa Rica|Claro', 'Costa Rica|Liberty Latin America', 'Cayman Islands|FLOW', 'Cayman Islands|Digicel', 'British Virgin Islands|CCT', 'Bolivia|Entel']:
    OPERATORS[k] = ND4('no regulator or press page on band holdings page-read')
