"""Subscriber counts for panel rows coded before the mobile_subscribers column existed (added 2026-12-08).

Prof. Shen (via the researcher, 2026-12-08): where only subscriber counts exist, record each operator's count with its
date and leave the share not_disclosed; she computes shares. Where we computed a share from one regulator (or one
publisher's) table, the count is recorded too so she can check it. Every count below is the figure already quoted in
that row's share note, from the same source URL (verified at coding time, see the batch's verify CSV); nothing new is
researched here. Batches coded from 2026-12-08 put `subs=V(...)` in the operator entry instead.

Not recorded: Pakistan (Jazz, Ufone, Zong). The PTA Annual Report 2023 counts in those notes came only from searches,
and the PTA PDF could not be fetched, so they are unverified.
"""
from schema import V

TELCOBRIEF_UY = 'https://www.telcobrief.com/en/market-data/uruguay'
TADVISER_TJ = 'https://tadviser.com/index.php/Article:Communications_(Tajik_market)'
INDOTEL = 'https://indotel.gob.do/wp-content/uploads/2025/03/Data-Cruda-Trimetre-3-2024.xlsx'
WB_ET = 'https://openknowledge.worldbank.org/server/api/core/bitstreams/cd3c5bfa-7199-4574-8ea2-02e1e8201db3/content'
INCM = 'https://www.incm.gov.mz/wp-content/uploads/2026/10/Relatorio-de-Regulacao-2024-Versao-ENG.pdf'
WB_MG = 'https://openknowledge.worldbank.org/server/api/core/bitstreams/edae10ff-b1ce-5507-981a-08abd91d70fc/content'
ANATEL = 'https://www.anatel.gov.br/dadosabertos/paineis_de_dados/acessos/acessos_telefonia_movel.zip'
E_AND_Q4 = 'https://www.eand.com/content/dam/eand/assets/docs/earning-release/2025/earning-release-q4-2025-en.pdf'
DU_AR = 'https://feeds.dfm.ae/documents/2026/Mar/19/9569a4e2-7b46-4b32-86c1-d71e637ed2b6/Du%20Integrated%20Annual.pdf'
BNETZA = 'https://www.bundesnetzagentur.de/DE/Fachthemen/Telekommunikation/Marktdaten/Mobilfunkteilnehmer/start.html'

UY = 'URSEC subscription counts via TelcoBrief, Dec 2025 (market total 4,932,915)'
TJ = 'rounded in the source; 2024 counts for six operators via TAdviser (market total 7.856m)'
DR = 'INDOTEL raw data, mobile lines at Sep 2024, residential + non-residential, prepaid + postpaid (market total 10,708,716)'
MZ = 'INCM Communications Regulation Report 2024 p.41, active mobile voice subscribers (market total 17,119,897)'
BR = ('Anatel open data, mobile accesses at Sep 2026 by economic group, all product types incl. M2M '
      '(market total 281,693,871)')
DE = ('Bundesnetzagentur, registered SIM profiles by network operator, Q3 2026, in thousands in the source '
      '(market total 230,899k; includes second and reserve devices and M2M)')
UAE = ("operator's own report; TDRA publishes no operator split, so no share is computed from the two companies' reports "
       "(rule 2026-12-08)")

SUBS = {
    'Uruguay|Movistar': V(1_344_705, TELCOBRIEF_UY, UY, '2025-12'),
    'Uruguay|Claro': V(1_139_384, TELCOBRIEF_UY, UY, '2025-12'),
    'Tajikistan|Tcell': V(2_660_000, TADVISER_TJ, '2.66m ' + TJ, '2024'),
    'Tajikistan|MegaFon': V(1_800_000, TADVISER_TJ, '1.80m ' + TJ, '2024'),
    'Dominican Republic|Claro': V(6_708_433, INDOTEL, DR, '2024-09'),
    'Dominican Republic|Altice': V(3_602_836, INDOTEL, DR, '2024-09'),
    'Ethiopia|Ethio telecom': V(80_500_000, WB_ET, '80.5m SIM subscriptions (World Bank Ethiopia Telecom Market Assessment, '
                                '2025, Figure 1, source GSMA; market total 87.6m); SIMs, not unique subscribers', '2024'),
    'Mozambique|Vodacom': V(8_589_615, INCM, MZ, '2024'),
    'Mozambique|Tmcel': V(1_373_456, INCM, MZ, '2024'),
    'Madagascar|Telma': V(4_500_000, WB_MG, "4.5 million (World Bank Madagascar Digital Economy Assessment, footnote 10, "
                          "source ARTEC; Orange 2.6m, Airtel 2.6m)", '2018'),
    'Brazil|Vivo': V(106_423_201, ANATEL, BR, '2026-09'),
    'Brazil|Claro': V(92_817_027, ANATEL, BR, '2026-09'),
    'Brazil|TIM': V(61_583_872, ANATEL, BR, '2026-09'),
    'Brazil|Algar': V(5_477_516, ANATEL, BR, '2026-09'),
    'United Arab Emirates|e& (Etisalat)': V(14_600_000, E_AND_Q4, "e& UAE 'mobile customer base ... reaching 14.6 million' "
                                            "(e& Q4 2025 earnings release p.5); " + UAE, '2025-12'),
    'United Arab Emirates|du': V(9_700_000, DU_AR, "'Mobile subscribers 9.7 mn' (du integrated annual report 2025 p.37); "
                                 + UAE, '2025-12'),
    'Germany|Telekom Deutschland': V(78_745_000, BNETZA, '78,745k; ' + DE, '2026-Q3'),
    'Germany|Vodafone Germany': V(101_818_000, BNETZA, '101,818k; ' + DE, '2026-Q3'),
    'Germany|Telefónica Germany': V(35_362_000, BNETZA, '35,362k; ' + DE, '2026-Q3'),
    'Germany|1&1': V(14_974_000, BNETZA, '14,974k; ' + DE, '2026-Q3'),
}
