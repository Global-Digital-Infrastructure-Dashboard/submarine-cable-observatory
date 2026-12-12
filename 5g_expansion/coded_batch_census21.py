"""Coder coding of second-half census batch census21 (Kazakhstan: Tele2; Armenia: UCOM; Georgia: Cellfie, MagtiCom, Silknet; 5 operators),
coded on 2026-12-11 under Prof. Shen's schema (schema.py) and the Stage 3 brief. Per-fact log: 5g_expansion/verify_2026-12-11_census21.csv.

Batch notes:
- Georgia shares: ComCom Annual Report 2025 p.23 (Q4 2025 subscriber shares: Magticom 41%, Silknet 36%, Cellfie 23%, Hallo 0.4%), regulator. Saved in data/5g_direct/census21/.
- Georgia launches: Cellfie 2023 (release 20.12.2023; pilot mode 21 Nov with 5,000+ users), Silknet 2023 (15 Dec 2023, central Tbilisi; ComCom said Silknet lacked suitable
  spectrum, and it bought 5G spectrum only in June 2025: flagged), Magticom 2024 (company history 23 Oct 2024). No Georgian operator has a state holder in the pages read.
- Georgia vendors: Cellfie Nokia (1 Aug 2023 deal, sole RAN supplier in the deal); Silknet 4G Ericsson ~60% of sites / Huawei West (2022 listing particulars); no 5G core named anywhere.
- Kazakhstan Tele2: owned 100% by Power International Holding (Qatar) since Jan 2025; Kazakhtelecom/Samruk-Kazyna no longer a parent, so no reuse of the Kcell chain. Launch DISPUTED (2021 vs 2023).
- Armenia UCOM: commercial 5G from 1 Nov 2024 (UCOM release); 4Q25 SA launch is an upgrade. Core Nokia (13 Jun 2025 release). Share ND (PSRC total and UCOM count are separate reports).
"""
from schema import G, ND, R, V, register

CODED_AT = '2026-12-11'
RETROFIT_AT = '2026-12-11'   # fuA: Tele2 KZ launch 2023, Silknet spectrum note; vendV2 (MagtiCom Mavenir small cells)

register(domains={
    'company': ['cellfie.ge', 'magticom.ge', 'silknet.com', 'nokia.com', 'tele2.kz', 'ucom.am'],
    'government': ['comcom.ge'],
    'news': ['digitalbusiness.kz', 'thefastmode.com', 'tengrinews.kz', 'telecompaper.com', 'sttinfo.fi'],
})

COMCOM25 = 'https://comcom.ge/uploads/other/17/17662.pdf'
COMCOM_ALL3 = 'https://comcom.ge/en/yvela-siaxle/all-three-major-operators-will-supply-5g-services.page'
COMCOM_2024 = 'https://comcom.ge/en/yvela-siaxle/comcom-magticom-and-cellfie-mobile-have-implemented-5g-internet-in-2024.page'
CF_FIRST = 'https://cellfie.ge/en/about-us/media/pirvelad-sakartveloshi-srulqofili-5g-selfi-mobailis-tsarmatebuli-gashveba-tbilisshi-gudaursa-da-bakurianshi'
CF_5G = 'https://cellfie.ge/en/5-g'
CF_FS25 = 'https://cellfie.ge/files/Bottom%20Manu/docs/financial-reports/2025/Cellfie%20Mobile%20_%20IFRS%20FS_2025_ENG.pdf'
NOKIA_CF = 'https://nokia.com/about-us/news/releases/2023/08/01/nokia-takes-cellfie-mobile-forward-to-5g-ready-future'
MAGTI_ABOUT = 'https://www.magticom.ge/en/about-company'
DB_TELE2_2023 = 'https://digitalbusiness.kz/2023-06-19/v-astane-vyrosla-skorost-mobilnogo-interneta-blagodarya-5g/'
SILK_FM = 'https://www.thefastmode.com/technology-solutions/34290-silknet-launches-georgias-first-5g-network'
SILK_LP = 'https://silknet.com/static/file/202202220612-silknet-listing-particulars.pdf'
SILK_OV = 'https://silknet.com/static/file/202604061725-silk-road-group-company-overview.pdf'
GE_SHARE_NOTE = ("ComCom Annual Report 2025 (p.23): 'The market shares of mobile operators, measured by subscriber numbers, remained virtually unchanged "
                 "compared with the previous year and were distributed as follows: Magticom - 41%, Silknet - 36%, and Cellfie Mobile - 23%' (verified); "
                 "virtual operator Hallo 0.4%; Q4 2025")
ND_OP = ND('no source read states that an equipment vendor operates or manages the mobile network')
TENGRI_T2 = 'https://tengrinews.kz/internet/tele2-zapustil-eru-5g-v-kazahstane-447458/'
TELECOMPAPER_T2 = 'https://www.telecompaper.com/news/tele2-kazakhstan-launches-first-5g-services-in-almaty--1396083'
PIH_PR = 'https://www.sttinfo.fi/tiedote/70819900/power-international-holding-pih-completes-the-acquisition-of-mobile-telecom-service-llp-mts-from-kazakhtelecom-jsc?publisherId=69817830'
UC_LAUNCH = 'https://old.ucom.am/en/news/2024/11/01/ucom-launches-5g-network-across-nine-armenian-cities/646'
UC_YVN = 'https://www.ucom.am/index.php/en/news/ucom-launches-5g-network-in-yerevan-introducing-armenia-s-largest-5g-coverage'
UC_NOKIA = 'https://www.telecomtv.com/content/5g/nokia-to-modernise-ucoms-mobile-network-in-armenia-for-future-transition-to-5g-49614/'
UC_FS = 'https://www.ucom.am/storage/files/ucom-2025-fs-final-pdf.pdf'
UC_MOB = 'https://www.ucom.am/storage/files/mobile-25-4-eng.pdf'
MAGTI_MAV = 'https://www.developingtelecoms.com/telecom-technology/wireless-networks/20238-georgian-operator-to-roll-out-small-cells-with-mavenir.html'

OPERATORS = [
    dict(region='Central Asia & Eastern Europe', country='Georgia', operator_name='Cellfie',
         name_note='Cellfie Mobile LLC',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', "Cellfie Mobile LLC is owned 71% Watertrail Industries LLC / 29% Investico Alliance LLC, ultimately controlled by Khvicha Makatsaria via Miren Invest LLC (FS 2025); private, Georgia only"),
         share=V(23, COMCOM25, GE_SHARE_NOTE, 2025), share_source='regulator',
         launch=V(2023, CF_FIRST, "Cellfie release (20.12.2023): 'Full 5G Was Successfully Launched by Cellfie Mobile in Tbilisi, Gudauri and Bakuriani'; 5G 'is already fully available in Gudauri and Bakuriani, as well as in two districts of Tbilisi'; 'activated in pilot mode in Tbilisi on November 21, and more than 5,000 users have already used it' (verified). Coded 2023; the 21 Nov pilot already had public users. SA launch not found"),
         ran5=[R('Nokia', 'all', CF_5G, "Cellfie 5G page: 'Cellfie implements 5G using the advanced technology of Nokia' (verified); no other 5G RAN supplier named. Nokia release (1 Aug 2023): 'Nokia will also introduce 5G (3.5 GHz) new sites' (verified)")],
         ran4=[R('Nokia', 'not_disclosed', NOKIA_CF, "Nokia release (1 Aug 2023): selected 'to modernize the mobile operator's country-wide 4G network'; 'Nokia is the sole RAN supplier in the deal increasing its market share in the country' (verified). Share of the whole 4G network not stated (the deal, not the network)")],
         gov=[], gov_note=("No state holder: Cellfie FS 2025 (31 Dec 2025): 'immediate parent companies are Watertrail Industries LLC with a 71% ownership and Investico Alliance LLC with a 29% ownership. Miren Invest LLC is the ultimate parent company and is ultimately controlled by Mr. Khvicha Makatsaria' (verified)"),
         gov_dropped=[],
         core=ND("no page read names a 5G core or NSA EPC vendor; the Nokia release names RAN (AirScale) and MantaRay management only"),
         first_contract=V('2023-08-01', NOKIA_CF, "Nokia release (1 Aug 2023): Nokia selected in an expansion deal to modernize country-wide 4G and 'prepare the country for a 5G-ready future'; 'Nokia will also introduce 5G (3.5 GHz) new sites' following the August 2023 spectrum auction; signing ceremony in Tbilisi that day (verified). The deal includes 5G sites, so coded as the first 5G contract"),
         vendor_operates=ND_OP),
    dict(region='Central Asia & Eastern Europe', country='Georgia', operator_name='MagtiCom',
         name_note='Magticom LLC',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', "owned by International Telcell Cellular LLC and Telcell Wireless LLC (US-registered) per Magticom's site; private holders, Georgia only"),
         share=V(41, COMCOM25, GE_SHARE_NOTE, 2025), share_source='regulator',
         launch=V(2024, MAGTI_ABOUT, "Magticom company history: 'On October 23, 2024, MagtiCom implemented the 5G network' (verified); ComCom (31 May 2025): Magticom won the 2024 auction and 'Both operators are in the process of implementing 5G' (verified). 5G testing from 13 Aug 2020 not counted. The page does not say 'commercial' explicitly; ComCom Annual Report 2025 p.6: 'all three major operators in Georgia are now providing 5G internet services to their customers'"),
         ran5=[R('Mavenir', 'not_disclosed', MAGTI_MAV, "Developing Telecoms (12 May 2026): MagtiCom 'has selected cloud-native software company Mavenir as its strategic small cell technology partner for a nationwide small cell deployment project. Mavenir says it will be supplying its full range of 4G and 5G small cell technology' (verified in saved page); small cells only, no share wording; macro RAN vendor not named (vendV2)")],
         ran5_note='vendV2: macro 5G RAN vendor not named on any page read; Mavenir is the small-cell partner only',
         ran4=[R('Mavenir', 'not_disclosed', MAGTI_MAV, "same Developing Telecoms article (12 May 2026): Mavenir supplies 'its full range of 4G and 5G small cell technology' (verified); small cells only, no share wording")],
         ran4_note='vendV2: macro 4G RAN vendor not named on any page read',
         gov=[], gov_note=("No state holder: Magticom's site says it 'is owned by the USA companies: International Telcell Cellular LLC and Telcell Wireless LLC' (verified); owners behind them are private individuals per cached answers only, not read. Gap, not a negative finding beyond the two direct holders"),
         gov_dropped=[],
         core=ND('no page read names a 5G core or NSA EPC vendor'),
         first_contract=ND('no page read dates a first 5G supply contract; the Mavenir small-cell deal (EC page, May 2026) is after the Oct 2024 launch and not the first'),
         vendor_operates=ND_OP),
    dict(region='Central Asia & Eastern Europe', country='Georgia', operator_name='Silknet',
         name_note='JSC Silknet (Silk Road Group)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', "JSC Silknet is 100% Silknet Holding LLC, part of Silk Road Group Holding controlled by George Ramishvili (overview 2026); a Georgian conglomerate with telecom in one country"),
         share=V(36, COMCOM25, GE_SHARE_NOTE, 2025), share_source='regulator',
         launch=V(2023, SILK_FM, "The Fast Mode (15 Dec 2023): 'Silknet will be deploying 5G technology throughout the country starting December 15'; 'Subscribers will experience fifth-generation Internet in central Tbilisi, spanning from Freedom Square to Bagebi'; Silknet 'the first company in the Georgian market to provide 5G internet to its subscribers' (verified). FLAG: ComCom said on 15 Dec 2023 that Silknet lacked suitable 5G spectrum (cached search, not read); Silknet bought 5G spectrum in June 2025 (ComCom, 27 Jun 2025, verified). Launch year coded from the company announcement. fuA 2026-12-11: ComCom's 15 Dec 2023 statement says 'The frequency spectrum currently operated by the company is largely used for previous generations of mobile technology', so the launch ran on existing (4G-era) spectrum, bands not named (DSS-type launch counts under the rule)"),
         ran5=[], ran5_note='no page read names a 5G RAN vendor for Silknet',
         ran4=[R('Ericsson', 'most', SILK_LP, "Silknet listing particulars (2022, p.125): 'Ericsson AB equipment is installed in the Group's core and radio access network in Eastern Georgia, which comprises approximately 60 per cent. of the Group's mobile sites' (verified)"),
               R('Huawei', 'some', SILK_LP, "Silknet listing particulars (2022, p.125): 'The Group's radio access network in Western Georgia is supplied with equipment by Huawei' (verified); share not stated, Western Georgia is the remainder of sites; 'Huawei is the Issuer's principal vendor' (all services)")],
         gov=[], gov_note=("No state holder found: Silk Road Group overview (2026): George Ramishvili founder and controlling shareholder; board '3 shareholder representatives'; no government holder in the pages read (verified by grep; full ownership chart not read)"),
         gov_dropped=[],
         core=ND('no page read names a 5G core or NSA EPC vendor; the 2022 listing particulars place Ericsson equipment in the Eastern Georgia core (4G era, not a 5G core)'),
         first_contract=ND('no page read dates a first 5G supply contract'),
         vendor_operates=ND_OP),
    dict(region='Central Asia & Eastern Europe', country='Kazakhstan', operator_name='Tele2',
         name_note='Mobile Telecom-Service LLP (Tele2 and Altel brands), 100% Power International Holding since 14 Jan 2025 (sold by Kazakhtelecom)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network (census notes also FWA)',
         parent_group='not_yet_collected',
         share=ND("no regulator or company-stated share read. Kcell's annual report 2025 (cached answer, page not re-read here) gives Tele2/Altel 25.3% but that is another operator's table: third party, not coded (Kcell precedent census01 coded only Kcell's own 31.7%)"),
         launch=V(2023, DB_TELE2_2023, "FLAG (fuA 2026-12-11). Digital Business (19 Jun 2023): 'Сейчас все абоненты оператора могут пользоваться технологией пятого поколения бесплатно и безлимитно' (all Tele2/Altel subscribers could use 5G at no extra charge by 19 Jun 2023; 5G in Almaty, Shymkent, Turkestan and parts of Astana) (verified). So paying subscribers used 5G no later than Jun 2023; the exact start day is not given (a later article says 'с момента запуска сети 5G в 2023 году', search snippet, not read). The Sep 2021 Almaty sites (Forbes.kz 2 Sep 2021; frequency permit 'в тестовом режиме', no tariff) stay a pilot (Kcell census01 precedent), so 2023, matching the census row. Coordinator's earlier ND replaced; researcher may revert"),
         ran5=[], ran5_note='no page read names a 5G RAN vendor for Tele2 Kazakhstan', ran4=[], ran4_note='the 2025 academic article naming Huawei as main supplier (cached answer) was not read; not coded',
         gov=[], gov_note=("No state holder coded: Business Wire/STT (16 Jan 2025): Power International Holding (PIH), 'a globally recognized Qatari-based conglomerate', completed acquisition of 100% of Mobile Telecom-Service LLP from Kazakhtelecom (verified). PIH's own shareholders are not stated on the page read (gap, not a negative finding). Kazakhtelecom (Samruk-Kazyna 79.24%) is no longer a parent since Jan 2025; the Kcell row's Kazakhtelecom chain is unaffected"),
         gov_dropped=[],
         core=ND('no page read names a 5G core or NSA EPC vendor'), first_contract=ND('no page read dates a first 5G supply contract (cached answer: 2021 pilot, no vendor)'),
         vendor_operates=ND_OP),
    dict(region='Central Asia & Eastern Europe', country='Armenia', operator_name='UCOM',
         name_note='UCom CJSC (Ucom)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', "UCom FS 2025: 'The Group does not have ultimate controlling party'; largest holder IU Telecommunicate LLC 29.09% (owned by the Khachatryan brothers per cached answer); private, Armenia only"),
         share=ND("no regulator operator-share table read and no company-stated share. The PSRC total (4,151,192 mobile subscribers, end 2025; parliament.am page, not read) and UCOM's own 752,890 active subscribers are different measures from separate reports, so not combined (Shen 2026-12-08)"),
         subs=V(752890, UC_MOB, "UCOM 'Report on the main economic and technical indicators of mobile services', 4Q 2025, item 9.1: 'Number of active subscribers (at the end of the reporting period) 752,890' (377,264 prepaid; verified)", '2025-12-31'),
         launch=V(2024, UC_LAUNCH, "Ucom release (1 Nov 2024): 'Ucom launches 5G network across nine Armenian cities'; 'completion of the first phase of its 5G network rollout, now operational in nine Armenian cities'; 'accessible to all subscribers of prepaid, postpaid, and corporate mobile plans ... with 5G-compatible smartphones' (verified). Commercial from 1 Nov 2024; Yerevan launch 12-13 Jun 2025 (UCOM release, verified); the 4Q25 5G SA launch (GSA, census note) is an upgrade, not coded"),
         ran5=[R('Nokia', 'not_disclosed', UC_YVN, "Ucom release (13 Jun 2025): 'Ucom's network is being engineered and built in collaboration with Nokia'; the 5G network 'includes Nokia's latest AirScale radio access equipment, 5G Core and IMS Voice Core, and IP routing solutions' (verified); 'includes' does not state whether Nokia is the only 5G RAN supplier")],
         ran4=[R('Nokia', 'most', UC_NOKIA, "Nokia release (12 Feb 2024, via TelecomTV): selected 'to upgrade its nationwide radio access network (RAN)'; 'Nokia will increase its share in Ucom's network to around 70 percent' (verified); network-wide share, no generation stated, so coded to 4G only (brief RAN rule); 'prepare for the future deployment of 5G' is a 5G-ready upgrade. Ericsson's 2016 4G contract (cached answers, page not read) is not coded")],
         gov=[], gov_note=("No state holder: UCom FS 2025 (31 Dec 2025) ownership: IU Telecommunicate LLC 29.09%, Aram Khachatryan 24.35%, Gurgen Khachatryan 11.91%, Artyom Khachatryan 11.91%, Fora Bank 10.50%, Surik Poghosyan 6.30%, others 2.97% each; 'The Group does not have ultimate controlling party' (verified, p.37 area). Fora Bank (Russia) is not stated to be state-owned in the FS; not coded"),
         gov_dropped=[],
         core=V('Nokia', UC_YVN, "Ucom release (13 Jun 2025): the 5G network 'includes Nokia's latest AirScale radio access equipment, 5G Core and IMS Voice Core' (verified). Feb 2024 Nokia release: 'Cloud Packet Core portfolio ... for the mobile core network' (verified)"),
         first_contract=ND("the 12 Feb 2024 Nokia deal (release read) is framed as a RAN upgrade 'preparing for the future deployment of 5G' with AirScale 5G portfolio: a '5G-ready' upgrade, not coded as a 5G supply contract (census20 MTS/T2 precedent); no explicit 5G contract page read"),
         vendor_operates=ND_OP),
]
