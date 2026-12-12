"""Coder coding of second-half census batch census20 (Russia: MTS, MegaFon, Beeline, T2; Armenia: MTS; 5 operators), coded on 2026-12-11
under Prof. Shen's schema (schema.py) and the Stage 3 brief. Values come only from pages read at coding time; anything a page did not
state is not_disclosed. Per-fact log: 5g_expansion/verify_2026-12-11_census20.csv. Rostelecom AR 2025 saved in data/5g_direct/census20/.

Batch notes:
- Russia launch: Interfax (11 Sep 2026, citing the Digital Development Ministry): 'Mobile TeleSystems (MTS), Vimpelcom, MegaFon and T2
  have put their first 5G networks into commercial operation' (16 cities, on frequencies previously allocated for LTE). All four coded
  2026. Earlier zones, 2017-21 pilots and demos (census list dates from Wikipedia) are not commercial service. The census row for
  Beeline says FWA / fixed-wireless only; Interfax calls the launch mobile. sample_status_note kept from the census row.
- Shares: no regulator operator-share publication could be read for Russia or Armenia; no company-stated share (MTS AR 2025 says only
  'No. 1 in mobile business revenue and subscriber count'). Aggregator shares (TelecomLead, Mordor) are third party: not used. Share ND
  everywhere; the operator's own count goes in subs where a page states one (MTS 83.4 M; T2 48.9 M; Viva Armenia 2,344,193).
- T2 government: Rostelecom AR 2025 p.187 (shareholding structure, 31 Dec 2025): 35.91% of charter capital / 38.20% of ordinary shares for
  'Shareholder 1', but holder names are in a graphic. The identity (Federal Agency for State Property Management: 38.2% of ordinary, 35.91%
  of equity) is Interfax 15 Apr 2022, and the percentages are identical at 31 Dec 2025. Rostelecom calls itself 'partially government-
  owned' (AR p.188), so coded as a minority holder via parent (Germany/DT and Japan/Rakuten precedent). The 20.98% (Telecom Investments)
  and 8.44% (VTB, ordinary) rows are unnamed on that page: VTB's identity and state control are not verified, so not coded (follow-up).
  T2 100% owned by Rostelecom: AR p.11 'Transaction completed to consolidate 100 % of Rostelecom's mobile subsidiary' (2020).
- MegaFon and Beeline ownership (MegaFon 50% USM Telecom / 50% AF Telecom; PJSC VimpelCom sold by VEON in 2023, shareholder JSC Copernicus-
  Invest 3) is in cached answers only; the primary pages were not readable, so gov is [] and the gap is stated in gov_note.
- Vendors: MTS and T2 have 2017/2019 Ericsson '5G-ready' supply deals (company releases read). No page read names a vendor for the 2026
  commercial networks or any 5G core; those fields are ND. Ericsson and Nokia stopped deliveries to Russia in 2022 (cached answers).
- Armenia MTS is Viva Armenia CJSC (renamed Mar 2024) after MTS PJSC sold 100% in Jan 2024: Fedilco Group Ltd 80%, Republic of Armenia 20%
  (Interfax 7 Aug 2025). Viva's own FS 2025 (viva.am) fails certificate verification here, so Interfax is the source.
"""
from schema import G, ND, R, V, register

CODED_AT = '2026-12-11'
RETROFIT_AT = '2026-12-11'   # share-gap sweep B (MegaFon subs); vendV2 (MTS 5G RAN IRTEYA)

register(vendors=['IRTEYA'], domains={
    'company': ['company.rt.ru', 'ar2025.mts.ru', 'ir.mts.ru', 'sec.gov', 'ericsson.com'],
    'news': ['interfax.com', 'news.am', 'b24.am', 'aysor.am', 'mobile-review.com'],
})

IRTEYA_PR = 'https://mobile-review.com/all/press_releases/mts-i-irteya-pervymi-v-rossii-podklyuchili-otechestvennuyu-bazovuyu-stancziyu-5g-k-kommercheskoj-seti/'
IFX_LAUNCH = 'https://interfax.com/newsroom/top-stories/119085/'
RT_AR = 'https://www.company.rt.ru/en/ir/agm/files/2025/Annual_report_2025_eng.pdf'
IFX_RT = 'https://interfax.com/newsroom/top-stories/78251/'
MTS_AR = 'https://ar2025.mts.ru/en/mts-ecosystem-vectors-and-results-of-development/mts-group-in-2025/'
MTS_OWN = 'https://ar2025.mts.ru/en/corporate-governance/capital-and-securities/'
MTS_6K17 = 'https://www.sec.gov/Archives/edgar/data/1115837/000110465917063189/a17-24328_16k.htm'
T2_ERI = 'https://www.ericsson.com/en/press-releases/2019/2/ericsson-to-transform-tele-2-russia-network-towards-5g'
IFX_VIVA = 'https://interfax.com/newsroom/top-stories/113123/'
B24 = 'https://en.b24.am/10794.html'
NEWSAM = 'https://news.am/en/news/876932'

ND_OP = ND('no source read states that an equipment vendor operates or manages the mobile network')
SHARE_RU = ('no regulator operator-share table could be read for Russia and no operator states a share; aggregator shares are third party')
CORE_RU = 'no page read names the vendor of a 5G core or NSA EPC for the September 2026 commercial network'
RAN_RU = ('no page read names the RAN vendors of the September 2026 commercial network (Interfax names none); Ericsson and Nokia stopped '
          'deliveries to Russia in 2022 per cached answers')
LAUNCH_NOTE = ("Interfax (11 Sep 2026, citing the Digital Development Ministry): '%s' put 'their first 5G networks into commercial operation' "
               "(verified); 16 cities in the first phase, 'Fifth generation networks provide significantly faster mobile services'")

OPERATORS = [
    dict(region='Central Asia & Eastern Europe', country='Russia', operator_name='MTS',
         name_note='PJSC Mobile TeleSystems',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('MTS', "PJSC MTS is the group's home operator; AFK Sistema PJSC holds 42.09% incl. its subsidiary (31 Dec 2025), a "
                              "private financial corporation, not a telecom group"),
         share=ND(SHARE_RU + "; MTS AR 2025: 'No. 1 in mobile business revenue and subscriber count' (no percentage)"),
         subs=V(83400000, MTS_AR, "MTS AR 2025: 'MTS Group reinforced its leadership in the subscriber base, which grew by 1 million to reach 83.4 "
                                  "million subscribers' (verified; page says figures are for Russia unless stated, so group base not split out)",
                '2025-12-31'),
         launch=V(2026, IFX_LAUNCH, LAUNCH_NOTE % 'Mobile TeleSystems (MTS)' + '; MTS cities: Moscow, St Petersburg, Yekaterinburg, '
                  'Novosibirsk, Kazan, Ufa. 2017-21 Ericsson/Huawei zones and pilots not counted'),
         ran4=[R('Ericsson', 'some', MTS_6K17, "MTS/Ericsson (23 Oct 2017, SEC 6-K): Ericsson to supply 'the latest equipment and software for "
                                              "the core network and radio access network in a number of regions of Russia', '5G ready new "
                                              "equipment' (verified); 5G-ready supply of the existing network; 'a number of regions' coded some."
                                              " Coordinator 2026-12-11: RAN rule (network-wide wording, not 5G-specific, is coded to 4G only); Ericsson stopped deliveries in 2022, before the Sep 2026 5G network")],
         ran5=[R('IRTEYA', 'small', IRTEYA_PR, "MTS/IRTEYA release (mobile-review.com, 14 Sep 2026): a Russian-made 5G base station at 4.9 GHz on the MTS commercial network in NSA mode, interworking with 'базовыми станциями других производителей' (unnamed); IRTEYA CEO: 'В Екатеринбурге наша станция 5G уже работает в коммерческой сети МТС ... Сегодня речь об одной станции' (verified in saved page). One station, so 'small'; the other 5G RAN vendors of the network are not named (vendV2)")],
         ran5_note='vendV2: only IRTEYA (one station, 11 Sep 2026) is named; the rest of the 5G RAN (other manufacturers) is unnamed on any page read; '+RAN_RU,
         gov=[], gov_note=("No state holder: MTS AR 2025 shareholder table (31 Dec 2025) lists AFK Sistema PJSC 42.09%, MTS subsidiaries and "
                           "free float 52.043%; no government holder named. Holders above Sistema not read"),
         gov_dropped=[],
         core=ND(CORE_RU + "; the IRTEYA station runs NSA on MTS's existing LTE core (vendor not named, vendV2). The 2017 Ericsson release names 'core network' equipment for 5G-ready deployment but not a 5GC or NSA EPC"),
         first_contract=ND("the 23 Oct 2017 Ericsson agreement (SEC 6-K) is for '5G ready new equipment' of the existing network, not a 5G "
                           "supply contract (coordinator 2026-12-11); the Dec 2015 5G cooperation agreement is not a supply contract"),
         vendor_operates=ND_OP),
    dict(region='Central Asia & Eastern Europe', country='Russia', operator_name='MegaFon',
         name_note='PJSC MegaFon',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('MegaFon', "MegaFon PJSC is the group's home operator; owners (USM Telecom / AF Telecom Holding, 50% each) are from "
                                  "cached answers only"),
         share=ND(SHARE_RU + "; MegaFon's own 2025 count is in subs (no share stated)"),
         subs=V(79370000, 'https://mobile-review.com/all/news/kompaniya-megafon-podvela-itogi-za-2025-god/',
                "mobile-review.com repost of MegaFon's FY2025 results release: 'ростом числа абонентов в России на 1,77% до 79,37 млн человек' "
                "(subscribers in Russia, full year 2025; definition not stated) [sharesB 2026-12-11]", '2025'),
         launch=V(2026, IFX_LAUNCH, LAUNCH_NOTE % 'MegaFon' + '; MegaFon cities: Moscow, St Petersburg, Yekaterinburg, Novosibirsk, Kazan, '
                  'Samara, Veliky Novgorod, Krasnodar, Nizhny Novgorod, Tver'),
         ran5=[], ran5_note=RAN_RU, ran4=[], ran4_note='the Nokia 2015 4G LTE contract page refuses fetches; not coded',
         gov=[], gov_note=("No state holder found: ownership 50% USM Telecom / 50% AF Telecom Holding per a sanctions list (cached answer, page "
                           "not read); a Rostelecom purchase (2023 report) is not shown to have completed. Gap, not a negative finding"),
         gov_dropped=[],
         core=ND(CORE_RU), first_contract=ND('no first 5G supply contract date on any page read (Huawei 2017-18 trial/MoU only in cached answers)'),
         vendor_operates=ND_OP),
    dict(region='Central Asia & Eastern Europe', country='Russia', operator_name='Beeline',
         name_note='PJSC VimpelCom (Beeline brand); sold by VEON in 2023',
         sample_status_note='',  # coordinator 2026-12-11: census row said FWA only; ComNews (11 Sep 2026, verify_2026-12-11_fuA.csv) describes mobile 5G
         network_model='own_network', wholesale_network='not_applicable',
         network_model_note='census row: own_network; FWA per census row (Interfax describes the Sep 2026 launch as mobile)',
         parent_group='not_yet_collected',
         share=ND(SHARE_RU),
         launch=V(2026, IFX_LAUNCH, LAUNCH_NOTE % 'Vimpelcom' + '; the article names Vimpelcom, not the Beeline brand; cities: Moscow, '
                  'St Petersburg, Yekaterinburg, Samara, Yaroslavl'),
         ran5=[], ran5_note=RAN_RU, ran4=[], ran4_note='no 4G RAN vendor named in any page read',
         gov=[], gov_note=("No state holder found: VEON's 2025 20-F says the Russian operations were sold by 2023; the new shareholder (JSC "
                           "Copernicus-Invest 3) is from cached answers only and its ownership is not stated. Gap, not a negative finding"),
         gov_dropped=[],
         core=ND(CORE_RU), first_contract=ND('Huawei 5G development agreement (May 2018, telecoms.com) is an agreement to develop, and the page refuses fetches'),
         vendor_operates=ND('Nokia 2017 five-year managed-services deal (cached answers) is not shown to continue; page not read')),
    dict(region='Central Asia & Eastern Europe', country='Russia', operator_name='T2',
         name_note='T2 Mobile LLC (formerly Tele2 Russia), 100% PJSC Rostelecom',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('Rostelecom', "Rostelecom consolidates 100% of T2 (AR 2025 p.11); Rostelecom is partially state-owned (Rosimushchestvo "
                                     "35.91% of capital), a telecom group, so T2 is coded to it"),
         share=ND(SHARE_RU + "; Rostelecom AR 2025: 'T2 ranks third in the mobile market by subscriber' (no percentage)"),
         subs=V(48900000, RT_AR, "Rostelecom AR 2025 p.118: '48.9 million mobile subscriber base' (verified; T2 section, +10% ARPU growth)",
                '2025-12-31'),
         launch=V(2026, IFX_LAUNCH, LAUNCH_NOTE % 'T2' + '; T2 cities: Moscow, St Petersburg, Yekaterinburg, Volgograd, Krasnoyarsk, Perm, Chelyabinsk'),
         ran4=[R('Ericsson', 'some', T2_ERI, "Ericsson (26 Feb 2019): Tele2 Russia 'selected ... to upgrade its network with the 5G-ready Ericsson "
                                             "Radio System' 'across 27 regions in Russia' (verified); 5G-ready upgrade of the existing "
                                             "network; 27 regions coded some."
                                             " Coordinator 2026-12-11: RAN rule (network-wide wording, not 5G-specific, is coded to 4G only); Ericsson stopped deliveries in 2022, before the Sep 2026 5G network")],
         ran5=[], ran5_note=RAN_RU,
         gov=[G('Russia', 'Federal Agency for State Property Management (Rosimushchestvo)', 'government_ministry', 35.91, 'PJSC Rostelecom',
                'via_parent', '2025-12-31', RT_AR,
                "Rostelecom AR 2025 p.187, shareholding structure at 31 Dec 2025: 'Shareholder 1' 35.91% of charter capital, 38.20% of ordinary "
                "shares (names in a graphic). Identity: Interfax (15 Apr 2022): 'The Federal Property Agency owns 38.2% of Rostelecom common "
                "shares (35.91% of equity)' (verified; identical percentages). AR p.188 calls Rostelecom a 'partially government-owned' company. "
                "Minority stake in the parent, coded as the government via parent (Germany/DT precedent)",
                link='stated_in_source', link_url=IFX_RT,
                chain='Rosimushchestvo 35.91% of Rostelecom (31 Dec 2025) -> Rostelecom 100% of T2 (since 2020)', parent_pct=100.0,
                board_seat='not_checked')],
         gov_note=("Unnamed Rostelecom rows on AR p.187: 20.98% of ordinary (AO Telekom Investitsii per cached answers) and 8.44% (VTB per cached "
                   "answers; 7.93% of capital); identity and state control not verified on a page read, so not coded. VEB.RF 3.36% of ordinary "
                   "(cached answer) is below 5%"),
         gov_dropped=[],
         core=ND(CORE_RU + " (a Cisco packet core in the 2019-20 Kazan metro pilot is in a cached answer only)"),
         first_contract=ND("Ericsson (26 Feb 2019): a '5G-ready' upgrade of the existing network across 27 regions, not a 5G supply contract "
                           "(coordinator 2026-12-11)"),
         vendor_operates=ND_OP),
    dict(region='Central Asia & Eastern Europe', country='Armenia', operator_name='MTS',
         name_note='Viva Armenia CJSC (formerly MTS Armenia CJSC, brand Viva-MTS), sold by MTS PJSC in Jan 2024',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group='independent',
         share=ND('no regulator (PSRC/Armstat) operator-share page could be read; a 58.45% 2022 figure is in MTS PJSC AR 2022 (page refuses '
                  'our fetch certificate) and MTS no longer owns the operator; aggregator 2024 shares are third party'),
         subs=V(2344193, NEWSAM, "news.am: 'Viva reported 2,344,193 active subscribers at the end of 2024' (verified, from the page extraction)",
                '2024-12-31'),
         launch=V(2023, B24, "b24.am (6 Jun 2023): Viva-MTS General Director: 'Recently, for the first in Armenia, we have launched 5G' (verified); "
                             "news.am: 'Viva is the first Company in Armenia to launch a 5G network in the centers of Yerevan and Gyumri'. "
                             "6 Apr 2023 (Yerevan) / 14 Apr 2023 (Gyumri) dates are from a search answer; the arkatelecom page refuses fetches"),
         ran5=[], ran5_note='no page read names the 5G RAN vendor (Huawei appears only in a contractor portfolio and a Scribd document)',
         ran4=[], ran4_note='no 4G RAN vendor coded from pages read',
         gov=[G('Armenia', 'Republic of Armenia (Government)', 'government_ministry', 20.0, 'Viva Armenia CJSC', 'direct', '2025-08-07',
                IFX_VIVA,
                "Interfax (7 Aug 2025): 'The Armenian government holds a 20% stake' in Viva Armenia, 'which Fedilco donated to the state in "
                "2024'; the government may sell it for $50 million under an option (verified from the page extraction). Fedilco Group Ltd "
                "(Cyprus) holds 80%; beneficiaries Zhe Zhang and Konstantin Sokolov",
                board_seat='not_checked')],
         gov_note=("Viva's own FS 2025 (viva.am) fails certificate verification, so the 20% rests on Interfax; the board seat was not checked. "
                   "Cached answers say the FS lists Armenia 20% 'directly' at 31 Dec 2025"),
         gov_dropped=[],
         core=ND('no page read names the 5G core or NSA EPC vendor'),
         first_contract=ND('no 5G supply contract date on any page read'),
         vendor_operates=ND_OP),
]
