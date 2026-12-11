"""Spectrum/restrictions batch spectrum13: Ecuador, El Salvador, French Guiana, Guadeloupe, Guatemala, Jamaica, Martinique, Mexico, Paraguay, Peru,
Puerto Rico US Virgin Islands, Saint-Martin, Suriname, Trinidad and Tobago, Uruguay, Venezuela (31 non-core operators).
Notes: Peru from the Sep 2025 MTC special assignment mechanism (TeleSemana; Bitel = Viettel, Movistar = Integratel per Convergencia Latina contract report),
coded comparative_selection (blocks chosen in order of an evaluation-committee score on investment commitments). Ecuador from TeleSemana's Dec 2025 review
(direct assignment). Uruguay from DPL News 2023 (auction; Antel's block reserved, price = average, so Antel coded direct_award). Venezuela: Jan 2025 CONATEL
auction (TeleSemana). Guatemala: 2023 SPF01-2023 2.5 GHz and 700 MHz auctions only (no 3.5 GHz award page found; the 2022 auction hint was not found).
Paraguay: Claro 200 MHz at 3.5 GHz (TeleSemana); award mechanism ND (page gives bids, not the format). Mexico: Telcel 3.5 GHz 100 MHz bought from Telmex/Axtel
(RCR 2023); IFT-12 excluded 3.5 GHz and was cancelled Jan 2025 (not coded as holdings). Puerto Rico: FCC Auction 105 licence counts (DPL/El Nuevo Dia).
French territories: Arcep holdings table (bands and AUF expiry only, no MHz; page names 'Orange', 'Digicel AFG', 'Free Caraibe', 'Outremer Telecom',
never 'SFR Caraibe' or 'Orange Caraibe', and the Martinique table is an image) so Martinique and SFR Caraibe are ND; no source says French law 2019-810 covers
the overseas departments, so vendor restriction ND everywhere. Jamaica, Suriname, Trinidad and Tobago, El Salvador: no usable page read, ND.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schema import V, ND, register
register(domains={'news': ['telesemana.com', 'www.telesemana.com', 'dplnews.com', 'convergencialatina.com', 'www.convergencialatina.com', 'rcrwireless.com', 'www.rcrwireless.com'],
                  'government': ['arcep.fr', 'www.arcep.fr']})
CODED_AT = '2026-12-11'
LOG = []
def v(op, field, claim, url, quote, val):
    LOG.append((op, field, claim, url, quote)); return V(val, url, quote)
PE = 'https://www.telesemana.com/blog/2025/09/12/se-hizo-peru-entrego-espectro-400-mhz-de-espectro-para-5g-a-viettel-claro-entel-e-integratel/'
PEC = 'https://www.convergencialatina.com/Section-Analysis/371240-3-8-Bitel_Claro_Entel_and_Movistar_sign_contracts_for_5G_rollout'
UY = 'https://dplnews.com/?p=191764'
PY = 'https://www.telesemana.com/blog/2025/08/26/claro-y-nubicom-se-hicieron-de-espectro-5g-en-paraguay-y-se-preve-que-el-lanzamiento-de-servicios-sea-en-marzo-de-2026/'
EC = 'https://www.telesemana.com/blog/2025/12/18/america-latina-acelero-la-adjudicacion-de-espectro-en-2025-seis-paises-asignaron-2-590-mhz-y-el-ritmo-crecio-mas-de-25/'
GT25 = 'https://www.telesemana.com/blog/2023/06/02/tigo-se-quedo-con-casi-todo-el-espectro-de-la-banda-de-2-5-ghz-que-se-subasto-este-viernes-en-guatemala/'
GT7 = 'https://www.telesemana.com/blog/2023/09/15/guatemala-recaudo-us127-millones-por-la-banda-de-700-mhz/'
MX = 'https://www.rcrwireless.com/20230606/featured/telcel-plans-participate-mexico-5g-spectrum-auction-report'
PRD = 'https://dplnews.com/claro-y-aeronet-ganan-espectro-para-impulsar-5g/'
VE = 'https://www.telesemana.com/blog/2025/01/30/venezuela-volvio-a-subastar-espectro-despues-de-una-decada-y-digitel-y-movistar-fueron-las-ganadoras/'
ARC = 'https://www.arcep.fr/la-regulation/grands-dossiers-thematiques-transverses/regulation-telecom-outre-mer/le-patrimoine-de-frequences-des-operateurs-mobiles-outre-mer.html'
NOREG = 'no source describing the national high-risk-vendor regime was found (page-read)'
ND4 = lambda why: dict(spectrum_low=ND(why), spectrum_mid=ND(why), spectrum_high=ND(why), licenses=ND(why))
NOHIGH = 'no source read on mmWave holdings'
COUNTRIES = {}
for c in ['Ecuador', 'El Salvador', 'French Guiana', 'Guadeloupe', 'Guatemala', 'Jamaica', 'Martinique', 'Mexico', 'Paraguay', 'Peru', 'Puerto Rico US Virgin Islands',
          'Saint-Martin', 'Suriname', 'Trinidad and Tobago', 'Uruguay', 'Venezuela']:
    COUNTRIES[c] = dict(vendor_restriction_exists=ND(NOREG), spectrum_award_mechanism=ND('no source on the 5G assignment mechanism read'))
COUNTRIES['Peru']['spectrum_award_mechanism'] = v('Peru', 'spectrum_award_mechanism', 'special assignment mechanism ranked by committee score', 'PE_PLACEHOLDER',
    'Esa valoración estaba relacionada a las propuestas presentadas por las operadoras en relación a los COI planteados y las localidades que se propusieran para dar cobertura', ['comparative_selection']) if False else None
COUNTRIES['Peru']['spectrum_award_mechanism'] = v('Peru', 'spectrum_award_mechanism', 'special assignment mechanism ranked by committee score', PE,
    'Esa valoración estaba relacionada a las propuestas presentadas por las operadoras en relación a los COI planteados y las localidades que se propusieran para dar cobertura', ['comparative_selection'])
COUNTRIES['Ecuador']['spectrum_award_mechanism'] = v('Ecuador', 'spectrum_award_mechanism', 'direct assignment', EC, 'El año lo cerró Ecuador, también con un proceso de asignación directa,', ['direct_award'])
COUNTRIES['Uruguay']['spectrum_award_mechanism'] = v('Uruguay', 'spectrum_award_mechanism', 'auction', UY, 'la resolución de la subasta en 3.5 GHz llevó algo más de tres horas', ['auction'])
COUNTRIES['Venezuela']['spectrum_award_mechanism'] = v('Venezuela', 'spectrum_award_mechanism', 'two-phase auction', VE, 'La subasta estuvo planteada en dos fases.', ['auction'])
COUNTRIES['Guatemala']['spectrum_award_mechanism'] = v('Guatemala', 'spectrum_award_mechanism', '2023 public auction of 2.5 GHz for 4G and 5G', GT25,
    'realizó la Subasta Pública de Frecuencias SPF01-2023 en la que se ofrecieron 120 MHz en la banda de 2.5 GHz (2500-2550 MHz y 2604-2680 MHz) para robustecer los servicios móviles 4G y 5G', ['auction'])
COUNTRIES['Paraguay']['spectrum_award_mechanism'] = ND('page reports offers of USD 2,021,200 and 2 million and a verification of offers but does not name the award format')
OPERATORS = {}
def mk(op, low=None, mid=None, high=None, lic=None):
    return dict(spectrum_low=low or ND('no source read on sub-1 GHz holdings'), spectrum_mid=mid or ND('no source read on mid-band holdings'),
                spectrum_high=high or ND(NOHIGH), licenses=lic or ND('no source read on licence dates and terms'))
# Peru
def peru(op, who, quote, rng):
    return mk(op, mid=v(op, 'spectrum_mid', '2025 3.5 GHz block', PE, quote, dict(mhz=None, label='3.5 GHz: ' + rng + ', 100 (2025 award); earlier holdings not totalled (partial)')),
              lic=v(op, 'licenses', '3.5 GHz concession contract signed', PEC, 'has signed concession contracts for the assignment of radio spectrum in the 3.5 GHz band with operators Bitel, Claro, Entel, and Movistar',
                    [dict(band='3.5 GHz ' + rng, award='not stated (selection held 12 September; year not in the quoted sentence)', expiry='not stated', renewal='not stated')]))
OPERATORS['Peru|Claro'] = peru('Peru|Claro', 'Claro', 'Detrás fue Claro, cuyo puntaje fue de 488.58, y quien optó por el de 3.500 a 3.600 MHz.', '3,500-3,600 MHz')
OPERATORS['Peru|Entel'] = peru('Peru|Entel', 'Entel', 'En tercer lugar y con 380.04 puntos se ubicó Entel y quien se quedó con el rango que va entre los 3.300 hasta los 3.400 MHz.', '3,300-3,400 MHz')
OPERATORS['Peru|Bitel'] = peru('Peru|Bitel', 'Bitel', 'Viettel obtuvo 1.000 puntos por parte del Comité Evaluador y esto le permitió ser la primera operadora habilitada para elegir el rango espectral: el que va de los 3.400 MHz a los 3.500 MHz.', '3,400-3,500 MHz')
OPERATORS['Peru|Movistar'] = peru('Peru|Movistar', 'Movistar', 'Por último, Integratel obtuvo 269.65 puntos y el recurso ubicado entre los 3.600 y los 3.700 MHz.', '3,600-3,700 MHz (awarded as Integratel, ex Telefonica del Peru)')
# Uruguay
UYQ = 'se quedaron con un bloque de 100 MHz cada uno mientras que el tercero ya le había sido reservado a la Administración Nacional de Telecomunicaciones (Antel), por su naturaleza de estatal'
OPERATORS['Uruguay|Claro'] = mk('Uruguay|Claro', mid=v('Uruguay|Claro', 'spectrum_mid', '2023 3.5 GHz block', UY, 'Claro (América Móvil) se quedó con el bloque de 3.3 a 3.4 GHz por 28.1 millones de dólares,', dict(mhz=None, label='3.5 GHz: 3.3-3.4 GHz, 100 (2023 auction); earlier holdings not totalled (partial)')))
OPERATORS['Uruguay|Movistar'] = mk('Uruguay|Movistar', mid=v('Uruguay|Movistar', 'spectrum_mid', '2023 3.5 GHz block', UY, 'Movistar (Telefónica) se hizo del bloque de 3.7 a 3.8 GHz por 28.05 millones de dólares', dict(mhz=None, label='3.5 GHz: 3.7-3.8 GHz, 100 (2023 auction); earlier holdings not totalled (partial)')))
OPERATORS['Uruguay|ANTEL'] = mk('Uruguay|ANTEL', mid=v('Uruguay|ANTEL', 'spectrum_mid', '2023 3.5 GHz block reserved', UY, 'Antel deberá pagar el promedio de ambos, unos 28.075 millones de dólares', dict(mhz=None, label='3.5 GHz: 3.6-3.7 GHz, 100 (2023, block reserved for Antel); earlier holdings not totalled (partial)')))
OPERATORS['Uruguay|ANTEL']['spectrum_award_mechanism'] = v('Uruguay|ANTEL', 'spectrum_award_mechanism', 'block reserved for the state operator at the average price', UY, UYQ, ['direct_award'])
# Paraguay
OPERATORS['Paraguay|Claro'] = mk('Paraguay|Claro', mid=v('Paraguay|Claro', 'spectrum_mid', '2025 3.5 GHz 200 MHz', PY, 'a Claro, a las frecuencias de 3,500 a 3,700 MHz', dict(mhz=None, label='3.5 GHz: 3,500-3,700 MHz, 200 (2025); earlier holdings not totalled (partial)')))
# Ecuador
OPERATORS['Ecuador|Claro Ecuador'] = mk('Ecuador|Claro Ecuador',
    low=v('Ecuador|Claro Ecuador', 'spectrum_low', '2025 700 MHz addition', EC, 'Claro se hizo con otros 100 MHz de espectro tanto en 3.5 GHz como en la banda de 700 MHz, donde sumó 30 MHz, además de otros 40 MHz en AWS extendida.', dict(mhz=None, label='700 MHz: 30 added (2025); earlier holdings not totalled (partial)')),
    mid=v('Ecuador|Claro Ecuador', 'spectrum_mid', '2025 3.5 GHz and extended AWS', EC, 'Claro se hizo con otros 100 MHz de espectro tanto en 3.5 GHz como en la banda de 700 MHz, donde sumó 30 MHz, además de otros 40 MHz en AWS extendida.', dict(mhz=None, label='3.5 GHz: 100 (2025); extended AWS: 40 (2025); earlier holdings not totalled (partial)')))
OPERATORS['Ecuador|CNT'] = mk('Ecuador|CNT', mid=v('Ecuador|CNT', 'spectrum_mid', '2025 3.5 GHz 100 MHz', EC, 'CNT Telecom se quedó con 100 MHz en la banda de 3.5 GHz.', dict(mhz=None, label='3.5 GHz: 100 (2025); earlier holdings not totalled (partial)')))
# Guatemala
OPERATORS['Guatemala|Claro'] = mk('Guatemala|Claro',
    low=v('Guatemala|Claro', 'spectrum_low', '2023 700 MHz auction', GT7, 'Claro Guatemala se adjudicó 40 MHz de los bloques B y C pertenecientes a la banda de 700 MHz', dict(mhz=None, label='700 MHz: 40 (2023 auction); earlier holdings not totalled (partial)')),
    mid=v('Guatemala|Claro', 'spectrum_mid', '2023 2.5 GHz blocks A and A-prime (Telgua)', GT25, 'para el bloque A y A´, el ganador fue Telecomunicaciones de Guatemala (Telgua), que en el país opera la marca Claro', dict(mhz=None, label='2.5 GHz: blocks A and A´ (2023 auction; MHz not stated here); 3.5 GHz not covered (partial)')))
OPERATORS['Guatemala|Tigo'] = mk('Guatemala|Tigo',
    low=v('Guatemala|Tigo', 'spectrum_low', '2023 700 MHz block A', GT7, 'Tigo, que tiene en este país la operación más importante de la región, se hizo del bloque A de esta banda, por un total de 20 MHz', dict(mhz=None, label='700 MHz: 20 (2023 auction); earlier holdings not totalled (partial)')),
    mid=v('Guatemala|Tigo', 'spectrum_mid', '2023 2.5 GHz blocks B-H', GT25, 'El resto de los bloques quedaron en manos de Tigo: el bloque B + B´', dict(mhz=None, label='2.5 GHz: blocks B+B´, C, D, E, F, G, H (2023 auction; MHz not stated here); 3.5 GHz not covered (partial)')))
# Mexico
OPERATORS['Mexico|Telcel'] = mk('Mexico|Telcel', mid=v('Mexico|Telcel', 'spectrum_mid', '3.5 GHz 100 MHz from Telmex and Axtel', MX, 'Telcel already owns 100 megahertz of spectrum in the 3.5 GHz band, after it acquired these frequencies from local operators Telmex and Axtel.', dict(mhz=None, label='3.5 GHz: 100 (acquired from Telmex and Axtel; other bands not totalled) (partial)')))
OPERATORS['Mexico|AT&T'] = mk('Mexico|AT&T', mid=v('Mexico|AT&T', 'spectrum_mid', '2.5 GHz used for 5G launch', MX, 'AT&T had initially launched 5G services in Mexico in December last year using spectrum in the 2.5 GHz band.', dict(mhz=None, label='2.5 GHz: used for 5G launch (MHz not stated) (partial)')))
OPERATORS['Mexico|Movistar'] = ND4('no source read on Movistar Mexico holdings')
# Venezuela
OPERATORS['Venezuela|Digitel'] = mk('Venezuela|Digitel',
    low=v('Venezuela|Digitel', 'spectrum_low', '2025 900 MHz blocks', EC, 'Digitel se adjudicó 50 MHz en uno de los bloques de la banda de 3.5 GHz y bloques adicionales en la banda de 900 MHz para 4G.', dict(mhz=None, label='900 MHz: additional blocks (MHz not stated) (2025) (partial)')),
    mid=v('Venezuela|Digitel', 'spectrum_mid', '2025 3.5 GHz 50 MHz', EC, 'Digitel se adjudicó 50 MHz en uno de los bloques de la banda de 3.5 GHz', dict(mhz=None, label='3.5 GHz: 50 (2025 auction); earlier holdings not totalled (partial)')))
# Puerto Rico
OPERATORS['Puerto Rico US Virgin Islands|Claro'] = mk('Puerto Rico US Virgin Islands|Claro', mid=v('Puerto Rico US Virgin Islands|Claro', 'spectrum_mid', 'FCC 3.5 GHz auction licences', PRD, 'Tras obtener 231 licencias por $18.88 millones, la proveedora de telecomunicaciones Claro fue la principal ganadora en Puerto Rico', dict(mhz=None, label='3.5 GHz: 231 licences in the FCC auction (MHz not stated) (partial)')))
OPERATORS['Puerto Rico US Virgin Islands|Claro']['spectrum_award_mechanism'] = v('Puerto Rico US Virgin Islands|Claro', 'spectrum_award_mechanism', 'FCC 3.5 GHz spectrum auction', PRD, 'la reciente subasta de espectro de la banda de 3.5 gigahercios (Ghz) que la Comisión Federal de Comunicaciones (FCC) cerró la semana pasada', ['auction'])
OPERATORS['Puerto Rico US Virgin Islands|Aeronet'] = mk('Puerto Rico US Virgin Islands|Aeronet', mid=v('Puerto Rico US Virgin Islands|Aeronet', 'spectrum_mid', 'FCC 3.5 GHz auction licences', PRD, 'obtuvo 224 concesiones con una inversión de $11.213 millones', dict(mhz=None, label='3.5 GHz: 224 licences in the FCC auction (MHz not stated) (partial)')))
OPERATORS['Puerto Rico US Virgin Islands|Aeronet']['spectrum_award_mechanism'] = OPERATORS['Puerto Rico US Virgin Islands|Claro']['spectrum_award_mechanism']
OPERATORS['Puerto Rico US Virgin Islands|Liberty'] = ND4('no page read states Liberty holdings (only that additional spectrum was activated, MHz not given)')
OPERATORS['Puerto Rico US Virgin Islands|T-Mobile'] = ND4('no source read on T-Mobile Puerto Rico holdings')
# French territories (Arcep AUF table: bands only)
def fr(op, lowq, lowl, midq, midl, lic):
    return mk(op, low=v(op, 'spectrum_low', 'Arcep holdings table', ARC, lowq, dict(mhz=None, label=lowl + ' (MHz amounts not stated) (partial)')),
              mid=v(op, 'spectrum_mid', 'Arcep holdings table', ARC, midq, dict(mhz=None, label=midl + ' (MHz amounts not stated) (partial)')),
              lic=v(op, 'licenses', 'Arcep AUF expiry for 700/3.4-3.8 GHz', ARC, lic[0], [dict(band=lic[1], award='not stated', expiry=lic[2], renewal='not stated')]))
OPERATORS['Guadeloupe|Orange Caraïbe'] = fr('Guadeloupe|Orange Caraïbe', 'Orange 700/900 MHz et 3,4 - 3,8 GHz 17/02/2040 2025-0123', '700 MHz; 900 MHz',
    '800/1800 MHz et 2,1/2,6 GHz 21/11/2036 2023-1985', '3.4-3.8 GHz; 1800 MHz; 2.1 GHz; 2.6 GHz; table lists "Orange" without the Caraibe suffix',
    ('Orange 700/900 MHz et 3,4 - 3,8 GHz 17/02/2040 2025-0123', '700/900 MHz and 3.4-3.8 GHz', '2040-02-17'))
OPERATORS['French Guiana|Orange Caraïbe'] = fr('French Guiana|Orange Caraïbe', 'Orange 700 MHz et 3,4 - 3,8 GHz 24/07/2038 2023-1986', '700 MHz',
    '800/900/1800 MHz et 2,1/2,6 GHz 21/11/2036 2023-1985', '3.4-3.8 GHz; 1800 MHz; 2.1 GHz; 2.6 GHz; table lists "Orange" without the Caraibe suffix',
    ('Orange 700 MHz et 3,4 - 3,8 GHz 24/07/2038 2023-1986', '700 MHz and 3.4-3.8 GHz', '2038-07-24'))
OPERATORS['Saint-Martin|Orange'] = fr('Saint-Martin|Orange', 'Orange 700 MHz et 2,1/3,4 - 3,8 GHz 24/07/2038 2023-1989', '700 MHz',
    '800/900/1800 MHz et 2,1/2,6 GHz 21/11/2036 2023-1985', '2.1 GHz; 3.4-3.8 GHz; 1800 MHz; 2.6 GHz; table groups Saint-Barthelemy and Saint-Martin',
    ('Orange 700 MHz et 2,1/3,4 - 3,8 GHz 24/07/2038 2023-1989', '700 MHz and 2.1/3.4-3.8 GHz', '2038-07-24'))
for k in ['Guadeloupe|SFR Caraïbe', 'Martinique|SFR Caraïbe', 'French Guiana|SFR Caraïbe']:
    OPERATORS[k] = ND4('the Arcep table names Outremer Telecom, not SFR Caraibe, and no page read links them')
OPERATORS['Martinique|Orange Caraïbe'] = ND4('the Arcep Martinique holdings table is an image with no extractable text')
# Not covered
OPERATORS['Jamaica|FLOW'] = ND4('read pages give only a USD 24 million spectrum licence spend, no MHz or bands')
OPERATORS['Suriname|Telesur'] = ND4('no regulator or press page on Telesur 5G spectrum found')
OPERATORS['Trinidad and Tobago|bmobile'] = ND4('no regulator or press page on bmobile 5G spectrum found')
OPERATORS['El Salvador|Tigo'] = ND4('no page read on a SIGET 5G assignment to Tigo (search found only AWS and a 2.6 GHz auction notice)')
