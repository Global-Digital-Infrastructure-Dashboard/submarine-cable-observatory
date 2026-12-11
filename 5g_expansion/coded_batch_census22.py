"""Coder coding of second-half census batch census22 (North Macedonia: Telekom; Serbia: mts; Slovenia: Telekom, T-2, Telemach; 5 operators),
coded on 2026-12-11 under Prof. Shen's schema (schema.py) and the Stage 3 brief. Values come only from pages read at coding time.
Per-fact log: 5g_expansion/verify_2026-12-11_census22.csv.

Batch notes:
- Shares: Serbia mts 41.48% from RATEL Q2 2026 (same table as census04 A1 / census06 Yettel; chart text fragmented, reassembled, sums to 100). Slovenia from the AKOS
  Open Internet report 2026 (end 2025), same treatment as census04 A1 Slovenija. North Macedonia 46.37% is AEK Q4 2025 read via Telecompaper (aek.mk has no readable file).
- Gov: Deutsche Telekom (Germany 14.1%, KfW 14.2%) reused from core7 for Makedonski Telekom (chain via Magyar Telekom -> Stonebridge 56.67%). Telekom Slovenije: Republic
  62.54% direct; Kapitalska druzba 5.59% coded as state_owned_company (sole shareholder Republic of Slovenia, KAD AR 2024) - researcher to confirm; SDH 4.25% dropped.
- Slovenia T-2: launch 2022 (AKOS: own 5G in Kranj and locally Ljubljana from autumn 2022); the census Oct/Dec 2020 is a pilot. Telemach's takeover of T-2 is not completed
  (Telecompaper: AVK leaning against), so separate rows; T-2 owners not read (parent not_yet_collected).
- Telemach Slovenija core: Nokia, United Group sole core vendor (11 Aug 2021); RAN vendor not found.
"""
from schema import G, ND, R, V, register

CODED_AT = '2026-12-11'

register(domains={
    'company': ['telekom.mk', 'mts.rs', 'telekom.si', 'kapitalska-druzba.si', 'united.group', 'nokia.com'],
    'news': ['telecompaper.com', 'seenews.com', 'dukagjini.com', 'prnewswire.com'],
    'government': ['akos-rs.si'],
})

CEE = 'Central Asia & Eastern Europe'
DT_AR = 'https://report.telekom.com/annual-report-2025/_assets/downloads/sha-to-our-shareholders-dtag-ar25.pdf'
MK_TC = 'https://www.telecompaper.com/news/north-macedonia-drops-below-2-million-mobile-lines-at-end-2025--1568106'
MK_AR22 = 'https://www.telekom.mk/content/pdf/4.1_MKT-Annual-Report-on-Operations-for-2022.pdf'
RATEL_Q2_26 = 'https://www.ratel.rs/storage/upload/2026/09/Q2-2026-(1).pdf'
EC_RS = 'https://digital-strategy.ec.europa.eu/en/miscellaneous/serbia-all-three-mobile-operators-launch-5g-services'
MTS_OWN = 'https://mts.rs/About-Telekom/Investors-and-shareholders'
DUKA = 'https://www.dukagjini.com/kredi-amerikane-pajisje-evropiane-a-po-shkeputet-serbia-nga-teknologjia-kineze-5g/'
AKOS_OI26 = ('https://www.akos-rs.si/fileadmin/user_upload/dokumenti/Raziskave__analize__porocila_in_statistika/Elektronske_komunikacije/'
             'Nacionalno_porocilo_o_odprtem_internetu_2026_-_dokument_za_objavo_eng_korigiran.pdf')
AKOS_MT = ('https://www.akos-rs.si/fileadmin/user_upload/dokumenti/Javna_posvetovanja_in_razpisi/Posvetovanja_in_razpisi_2025/'
           'Analiza_upostevnega_trga_2___Veleprodajno_zakljucevanje_govornih_klicev_v_posameznih_mobilnih_omrezjih_2025.pdf')
AKOS_NOTE = ("AKOS, National Report on Open Internet 2026 (May 2026), 3.3.2: 'Telekom Slovenije ended 2025 with the biggest market share among users, at 33.46%'; Telemach 25.55%, "
             "T-2 6.08%, A1 Slovenija 27.86%, Hot Mobil 6.26% (verified in data/5g_direct/census04/akos.txt). Section is on broadband access over mobile networks "
             "but the figure is captioned 'Market shares in mobile telephone services by operator'; same treatment as census04 A1 Slovenija. "
             "Telekom Slovenije's own half-year report (Q1 2026, citing AKOS Q1 2026 and internal figures) shows 36.7% mobile telephony: company-reported, not used (regulator wins)")
TLSG = 'https://www.telekom.si/en/about-us/investor-relations/tlsg-share'
KAD_AR = 'https://www.kapitalska-druzba.si/wp-content/uploads/2025/06/LP-KAD-2024-angl_za-WEB.pdf'
ERI_TSL = 'https://www.prnewswire.com/news-releases/telekom-slovenije-and-ericsson-roll-out-first-5g-commercial-network-in-slovenia-301110611.html'
NOKIA_T2 = 'https://nokia.com/about-us/news/releases/2021/10/18/nokia-selected-by-t-2-slovenia-in-five-year-5g-deal-as-sole-supplier'
NOKIA_UG = 'https://www.nokia.com/newsroom/nokia-chosen-by-united-group-to-upgrade-core-networks-in-bulgaria-croatia-and-slovenia/'
UG_TELEMACH = 'https://united.group/telemach-first-in-slovenia-to-offer-users-full-5g-experience/'
TC_T2 = 'https://www.telecompaper.com/news/slovenian-competition-regulator-leans-against-telemach-takeover-of-t2-report--1586618'
ND_OP = ND('no source read states that an equipment vendor operates or manages the mobile network')


def dt_gov(chain, note=''):
    return [G('Germany', 'Federal Republic of Germany', 'government_ministry', 14.1, 'Deutsche Telekom AG', 'via_parent', '2025-12-31', DT_AR,
              note, chain=chain),
            G('Germany', 'KfW', 'state_holding_company', 14.2, 'Deutsche Telekom AG', 'via_parent', '2025-12-31', DT_AR,
              "the annual report describes the Federal Republic as an indirect shareholder via KfW. " + note, chain=chain)]


OPERATORS = [
    dict(region=CEE, country='North Macedonia', operator_name='Telekom',
         name_note='Makedonski Telekom AD (MKT), brand Telekom / T-Mobile; 56.67% of voting shares held by Stonebridge Communications AD, 100% Magyar Telekom (Deutsche Telekom group)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('Deutsche Telekom', 'Magyar Telekom (DT subsidiary) is the sole shareholder of Stonebridge Communications AD, which holds 56.67% of MKT voting shares (MKT AR 2022 p.5)'),
         share=V(46.37, MK_TC, "Telecompaper republishing the Agency for Electronic Communications (AEK) Q4 2025 figures: 'A1 Makedonija held the largest market share at 47.01 percent, followed closely by Makedonski Telekom at 46.37 percent'; 'North Macedonia ended the fourth quarter of 2025 with 1.99 million active mobile lines' (verified via WebFetch). The AEK page itself (aek.mk) lists no readable report file, so the regulator figure is read via the trade-press republication", 2025),
         share_source='regulator',
         launch=V(2022, MK_AR22, "MKT Annual Report 2022 p.12: '5G was commercially launched in February 2022' (verified); p.9 'In the beginning of 2022 (February), MKT introduce[d]' 5G; Telecompaper dated the coverage announcement 18 Feb 2022 (search answer); SeEnews headline 17 Feb 2022 'first commercial 5G network in N. Macedonia'"),
         ran5=[],
         ran5_note="the only RAN statement read (MKT AR 2022 p.12: '100% of the radio network was swapped to Ericsson') is network-wide, not 5G-specific, so it is coded to 4G only (RAN rule)",
         ran4=[R('Ericsson', 'all', MK_AR22, "MKT AR 2022 p.12: 'At the end of October 2022, 100% of the radio network was swapped to Ericsson. Currently, 27 cities are covered with 5G' (verified); whole-network vendor share with no generation, coded to 4G only")],
         gov=dt_gov("Deutsche Telekom AG ~65.78% indirect of Magyar Telekom (core7 figure) -> Magyar Telekom 100% of Stonebridge Communications AD -> Stonebridge 56.67% of MKT voting shares (MKT AR 2022 p.5)",
                    "Reused from coded_batch_core7 (Magyar Telekom / Hrvatski Telekom): same figures, date and source (DT annual report 2025); MKT chain from MKT AR 2022 p.5"),
         gov_note="No North Macedonian state holder found: the AR 2022 page read names only Stonebridge (56.67% of voting shares); the remaining holders (free float) were not read, so this is a gap, not a negative finding",
         gov_dropped=[],
         core=ND("no page read names MKT's 5G core or NSA EPC vendor (a search found only the Ericsson radio swap and an unrelated One Macedonia/4iG 2026 core deal)"),
         first_contract=ND("no page read gives a date for MKT's first 5G supply contract; Meta.mk (2022) says Ericsson won the 5G infrastructure procurement (not read)"),
         vendor_operates=ND_OP),
    dict(region=CEE, country='Serbia', operator_name='mts',
         name_note='Telekom Srbija a.d. Beograd (brand mts)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', 'Telekom Srbija is itself the group head, 58.11% owned by the Republic of Serbia (a state, not a telecom group)'),
         share=V(41.48, RATEL_Q2_26, "RATEL, Overview of the Electronic Communications Market, Q2 2026, p.7 'Business entities' market shares by number of active subscribers': Telekom Srbija 41.48%, Yettel 32.16%, A1 Srbija 26.36% (sum 100.00); 7.913 million active mobile telephony subscribers. Same figure as coded_batch_census04 (A1 Srbija) and census06 (Yettel); chart text in the saved PDF is fragmented ('41 ... .48%') and was reassembled", 2026),
         share_source='regulator',
         launch=V(2025, EC_RS, "EC 5G Observatory ('Serbia, 3 December 2025'): 'Telekom Srbija, Yettel and A1 Srbija simultaneously activated their next-generation networks' (verified); Dukagjini (RFE report): 'Vendosja e rrjetit 5G ne Serbi nisi ne fund te vitit 2025' (rollout began late 2025). Same source as census04 A1 / census06 Yettel"),
         ran5=[R('Ericsson', 'not_disclosed', DUKA, "Dukagjini (report on RFE/RL, original in Albanian): Telekom Srbija says its 5G network currently relies on 'pajisje te kompanise suedeze, Ericsson, dhe asaj finlandeze, Nokia' (verified); no split given, so both not_disclosed"),
               R('Nokia', 'not_disclosed', DUKA, "same sentence: network 'bazohet aktualisht ne pajisje ... Ericsson, dhe ... Nokia' (verified); no split given")],
         ran4=[R('Huawei', 'not_disclosed', DUKA, "Dukagjini: 'Per zhvillimin e gjeneratave te meparshme te rrjeteve celulare, Telekomi i Serbise eshte mbeshtetur ne pajisjet e Huawei-t' (verified): Huawei equipment for previous generations; share not stated")],
         gov=[G('Serbia', 'Republic of Serbia', 'government_ministry', 58.11, 'Telekom Srbija a.d. Beograd', 'direct', '2026-12-11', MTS_OWN,
                "Telekom Srbija investors page: 'The majority owner of the company is the Republic of Serbia with a 58.11% stake in the company' (verified); page undated (read 2026-12-11; the same split has stood since 2012 per the company), so as_of is the read date. Others: Telekom Srbija's own shares 20%, citizens 14.95%, employees and former employees 6.94% (none a government)",
                board_seat='not_checked')],
         gov_note='The ownership page is undated; the 58.11% is the current company-stated figure',
         gov_dropped=[],
         core=ND("no page read names Telekom Srbija's 5G core vendor (Dukagjini names none; an AEI analysis says the CEO committed to a standalone core separate from Huawei's 4G, not read as a contract)"),
         first_contract=ND("no page read gives a 5G supply contract date for Telekom Srbija (Ericsson/Nokia base stations are mentioned without dates; the May 2025 EXIM loan is financing, not a supply contract)"),
         vendor_operates=ND_OP),
    dict(region=CEE, country='Slovenia', operator_name='Telekom',
         name_note='Telekom Slovenije, d.d. (mobile brand Telekom Slovenije / Mobitel)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', 'Telekom Slovenije is the group head, 62.54% owned by the Republic of Slovenia (a state, not a telecom group)'),
         share=V(33.46, AKOS_OI26, AKOS_NOTE, 2025), share_source='regulator',
         launch=V(2020, ERI_TSL, "Ericsson release (12 Aug 2020): 'Ericsson ... and leading Slovenian communications service provider, Telekom Slovenije, launched the first commercial 5G network in Slovenia on July 23, 2020' (verified); switched on by software installation on existing Ericsson Radio System and Packet Core, spectrum sharing 4G/5G on 2600 MHz FDD (DSS); census list Jul 2020. Census row also notes 5G SA launched since (GSA Aug 2026), a note only"),
         ran5=[R('Ericsson', 'not_disclosed', ERI_TSL, "Ericsson release (12 Aug 2020): 'Under the terms of the 5G deal, Ericsson is supplying Telekom Slovenije with RAN and Packet Core solutions' (verified); no share wording")],
         ran4=[], ran4_note="same release says 5G went live on 'existing Ericsson Radio System' but gives no 4G share, so not coded",
         gov=[G('Slovenia', 'Republic of Slovenia', 'government_ministry', 62.54, 'Telekom Slovenije, d.d.', 'direct', '2026-09-30', TLSG,
                "Telekom Slovenije TLSG share page, ten largest shareholders at 30 Sep 2026: 'Republic of Slovenia 62,54' (verified from the saved page); Telekom Slovenije half-year report 2026 (p.15 chart) shows 62.54% at 30 Jun 2026 and the 2025 business report the same at 31 Dec 2025",
                board_seat='not_checked'),
              G('Slovenia', 'Kapitalska druzba, d.d. (KAD)', 'state_owned_company', 5.59, 'Telekom Slovenije, d.d.', 'direct', '2026-09-30', TLSG,
                "TLSG share page, 30 Sep 2026: 'Kapitalska družba, d.d. 5,59' (verified). KAD annual report 2024 p.14: 'the sole shareholder of Kapitalska družba, d. d. is the Republic of Slovenia' (verified, 100% holding); it manages the compulsory supplementary pension fund and its own assets for the state pension system. Coded as a wholly state-owned company (not a pension fund row): see report, new question",
                link='stated_in_source', link_url=KAD_AR, board_seat='not_checked')],
         gov_dropped=['Slovenski državni holding, d.d. (SDH, the state asset manager) 4.25% of Telekom Slovenije (TLSG page, 30 Sep 2026; below 5%, board seat not checked)'],
         gov_note="Erste Group Bank fiduciary account 7.29% is a nominee holding, not coded",
         core=V('Ericsson', ERI_TSL, "Ericsson release (12 Aug 2020): 5G switched on via software on 'existing Ericsson Radio System and Packet Core equipment'; 'Ericsson is supplying Telekom Slovenije with RAN and Packet Core solutions' (verified): the Ericsson packet core carries 5G (NSA)"),
         first_contract=V('2020-07-16', ERI_TSL, "Ericsson release: 'The 5G rollout commenced within a week of the July 16th contract signing' (verified)"),
         vendor_operates=ND_OP),
    dict(region=CEE, country='Slovenia', operator_name='T-2',
         name_note='T-2 d.o.o.; Telemach Slovenija agreed in 2024 to buy it (24.9% first, then 98.06% subject to AVK approval), not completed per Telecompaper',
         network_model='own_network', wholesale_network='not_applicable',
         network_model_note="census row: own_network; AKOS: T-2 has its own 5G network since autumn 2022 in Kranj and locally in Ljubljana (2300 MHz) and uses national roaming on A1 Slovenija's network since June 2024 'to a greater extent' (so 5G coverage elsewhere may be via A1)",
         parent_group='not_yet_collected',
         share=V(6.08, AKOS_OI26, AKOS_NOTE, 2025), share_source='regulator',
         launch=V(2022, AKOS_MT, "AKOS, analysis of relevant market 2 (2025), p.11: 'Od jeseni 2022 je T-2 v Kranju in lokalno v Ljubljani prisoten tudi s svojim 5G omrežjem (z radijskimi frekvencami v pasu 2300 MHz)' = from autumn 2022 T-2 is present in Kranj and locally in Ljubljana with its own 5G network (verified, saved text). The census list's Oct 2020 / Dec 2020 is a 9 Dec 2020 pilot network on temporary 3.6 GHz licences (blog.uporabnastran.si, not cited), not commercial service; Opensignal Apr 2021 said only Telekom Slovenije was live"),
         ran5=[R('Nokia', 'all', NOKIA_T2, "Nokia (18 Oct 2021): 'selected as the sole vendor by Slovenia's T-2 in a five-year deal to supply equipment from its comprehensive AirScale 5G portfolio ... introduce enhanced 5G new radio (NR) services' (verified)")],
         ran4=[R('Nokia', 'not_disclosed', NOKIA_T2, "same release: 'Nokia upgrade T-2's existing Single RAN radio footprint'; 'Nokia is a long-standing provider and key strategic supplier to T-2' (verified); no 4G share wording")],
         gov=[], gov_dropped=[],
         gov_note="No state holder found, but T-2's owners were not stated on any page read (search answers: Garnol / Jurij Krc and Zvon funds of the Maribor Archdiocese, Telemach 24.9% from 2024); gap, not a negative finding",
         core=ND('no page read names the vendor of T-2 core used for 5G'),
         first_contract=V('2021-10-18', NOKIA_T2, "Nokia release (18 Oct 2021): five-year AirScale 5G deal with T-2 as sole vendor (verified; earliest 5G supply contract found; announcement date)"),
         vendor_operates=ND_OP),
    dict(region=CEE, country='Slovenia', operator_name='Telemach',
         name_note='Telemach Slovenija d.o.o. (renamed from Telemach on 9 Feb 2023 per AKOS), United Group',
         network_model='own_network', wholesale_network='not_applicable',
         network_model_note="census row: own_network; AKOS: Telemach uses national roaming on Telekom Slovenije's network in some parts of Slovenia 'to a lesser extent'",
         parent_group=('United Group', 'United Group B.V. (BC Partners ~56%, management 42%) owns it; reused from coded_batch_core7 (Telemach Hrvatska); United Group release names Telemach in Croatia and Slovenia as its mobile operators'),
         share=V(25.55, AKOS_OI26, AKOS_NOTE, 2025), share_source='regulator',
         launch=V(2021, UG_TELEMACH, "United Group release (23 Jun 2021): 'Telemach became the first operator in Slovenia to offer users a full 5G experience ... the network was introduced on 15 June' in central Ljubljana (verified); AKOS (2025 market analysis): Telemach began 5G on 3600 MHz after June 2021"),
         ran5=[], ran5_note='no page read names the 5G RAN vendor for Telemach Slovenija (searches found none)',
         ran4=[], ran4_note='no 4G RAN vendor named',
         gov=[], gov_dropped=[],
         gov_note="privately held (United Group B.V.: BC Partners ~56%, management 42%; EBRD 2% is a multilateral bank, not a state holder), reused from coded_batch_core7; not re-read here",
         core=V('Nokia', NOKIA_UG, "Nokia (11 Aug 2021): chosen by United Group 'to deliver its cloud-native core network products in Bulgaria, Croatia and Slovenia, making Nokia the sole core vendor for the Group in those countries'; core rolled out for 3G/4G first, then 'United Group will then roll out 5G non-standalone and standalone services'; headline 'includes 5G core' (verified); United Group release names Telemach in Slovenia"),
         first_contract=V('2021-08-11', NOKIA_UG, "Nokia release 11 Aug 2021 (core contract that includes 5G core; announcement date; verified); no earlier 5G RAN contract found"),
         vendor_operates=ND_OP),
    # --- end operators
]
