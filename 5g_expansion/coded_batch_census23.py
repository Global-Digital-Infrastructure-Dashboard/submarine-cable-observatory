"""Coder coding of second-half census batch census23 (Albania: One Albania, Vodafone Albania; Cyprus: Cytamobile-Vodafone, Cablenet; Andorra: Andorra Telecom; 5 operators),
coded on 2026-12-11 under Prof. Shen's schema (schema.py) and the Stage 3 brief. Values come only from pages read at coding time.
Per-fact log: 5g_expansion/verify_2026-12-11_census23.csv.

Batch notes:
- Albania shares: AKEP Statistical Data 2025 p.5 (One 50.2%, Vodafone 49.8% of active users; p.10: active SIM cards 52/48). One Albania merged with Albtelecom (AKEP). Vodafone's e& 17.005026% reused
  from the Vodafone rows (census01/10); One Albania's Corvinus 37.9% reused from core7/batch4 with the 4iG Q4 2025 report; Albanian state holders (Ministry 2.55%, Albanian Post 0.46%) are below 5%.
- Cyprus: shares from the OCECPR Q4 2025 mobile bulletin (chart 7, Dec 2025), read directly. Cyta is a semi-government body (Connect Europe), coded as the Republic of Cyprus with no percentage.
  BIRN's anonymous Huawei figure carries no generation, so ran4 only; core ND. Cablenet runs 5G via RAN sharing on Cyta's network; owned 70.61% by GO plc (Tunisie Telecom chain reused from batch2).
  Epic / Primetel are not in this batch.
- Andorra: sole mobile operator by law (Law 33/2014 exclusivity) but no published share, so share ND (new question); national mobile subscriptions 134,878 (Dec 2025) in subs.
"""
from schema import G, ND, R, V, register

CODED_AT = '2026-12-11'

register(domains={
    'company': ['4ig.hu', 'ericsson.com', 'reports.investors.vodafone.com', 'cablenet.com.cy'],
    'government': ['akep.al', 'ama.gov.al', 'ocecpr.ee.cy', 'portaljuridicandorra.ad'],
    'news': ['developingtelecoms.com', 'geekroom.al', 'lightreading.com', 'cyprus-mail.com', 'bird.tools', 'connecteurope.org',
             'diariandorra.ad', 'alto.ad', 'rizzofarrugia.com'],
})

CEE = 'Central Asia & Eastern Europe'
WE = 'Western Europe'
AKEP25 = 'https://akep.al/wp-content/uploads/2026/07/Raporti-vjetor-2025-i-DRrMT.pdf'
FOUR_IG_5G = 'https://www.4ig.hu/4ig-group-partners-with-ericsson-to-develop-future-5g-network-in-albania'
DEVTEL = 'https://developingtelecoms.com/telecom-technology/wireless-networks/17847-4ig-and-ericsson-join-forces-for-albanian-5g-rollout.html'
ERI_UMLAUT = 'https://www.ericsson.com/en/news/3/2021/one-albania-receives-best-mobile-network-certification-from-umlaut'
FOURIG_Q4 = 'https://www.4ig.hu/sw/static/file/4iG_consolidated_report_2025Q4_EN.pdf'
AMA_ONE = 'https://ama.gov.al/ownership-structure-of-one-albania-sh-a-company-beneficial-owners-according-to-nbc/?lang=en'
AMA_VF = 'https://ama.gov.al/ownership-structure-of-vodafone-albania-sh-a-beneficial-owners-according-to-nbc/?lang=en'
VF_AR25 = 'https://reports.investors.vodafone.com/view/897876789/233/'
GEEK = 'https://geekroom.al/en/tech/vodafone-albania-turns-on-the-network-with-5g/'
LR_SPRING6 = 'https://www.lightreading.com/open-ran/vodafone-spring-6-lands-with-a-whimper-for-ericsson-and-samsung'
VODAFONE_AR = 'https://reports.investors.vodafone.com/view/500231330/239/'
E_AND_AR = 'https://www.eand.com/content/dam/eand/assets/docs/annual-report/2025/eand-integrated-annualreporten.pdf'
E_AND_NOTE = ("the Vodafone filing names e& but does not call it state-owned; e&'s 2025 integrated annual report gives the "
              "Emirates Investment Authority 60% and says the EIA is ultimately controlled by the UAE Federal Government")
VOD_DROPPED = "Norges Bank 3.0004% of Vodafone Group Plc (2026-03-31; board seat not checked)"
ND_OP = ND('no source read states that an equipment vendor operates or manages the mobile network')
AKEP_SHARE_NOTE = ("AKEP, Electronic Communications Market Statistical Data 2025, p.5: 'Vodafone Albania zotëron rreth 49.8% të përdoruesve aktivë, ndërsa One Albania rreth 50.2%' "
                    "(Vodafone holds about 49.8% of active users, One Albania about 50.2%; verified in saved PDF, data/5g_direct/census23/akep2025.pdf). The paragraph concerns mobile broadband "
                    "active users after the One Albania / Albtelecom merger; p.10 table: active SIM cards One 52% / Vodafone 48%, active mobile-service users 50% / 50%")

OCECPR_Q425 = 'https://ocecpr.ee.cy/images/files_uploads/katanalotes/paratiritirio-agoras/EC_Report_MobileTelecomBulletin_GR_Q4.25_-_may_version.pdf'
OCECPR_NOTE = ("OCECPR Mobile Telecom Bulletin Q4 2025 (H2 2025), chart 7 'Μερίδια Αγοράς Κινητής Τηλεφωνίας' (overall mobile market shares of providers), Dec 2025 column: Cyta 52.1%, "
               "Epic 26.6%, Primetel 10.6%, Cablenet 10.6% (sum 99.9, rounding; Dec 2024 column 51.1 / 27.7 / 10.8 / 10.4 matches earlier reporting). Chart text read from the saved PDF "
               "(data/5g_direct/census23/ocecpr_mobile_q425.pdf); total mobile users 1,599,444 at Dec 2025 (chart 1). Cablenet's FAS Update 2026 p.9 quotes the same figures")
GO_AR25 = 'https://rizzofarrugia.com/wp-content/uploads/GO-2025-Annual-Report.pdf'
CABLENET_FAS26 = 'https://cablenet.com.cy/wp-content/uploads/Cablenet-Communication-Systems-FAS-2026.pdf'
CYMAIL_5G = 'https://cyprus-mail.com/2021/01/31/cyta-launches-first-5g-network-in-cyprus'
BIRN_CY = 'https://bird.tools/data-dominance-in-cyprus-a-chinese-outpost-inside-the-eu/'
CONNECT_CYTA = 'https://connecteurope.org/CYTA'
DIARI_5G = 'https://www.diariandorra.ad/noticies/nacional/2021/12/16/andorra_telecom_activa_manera_progressiva_192175_1125.html'
AD_LAW = 'https://www.portaljuridicandorra.ad/L2014033'
AD_STATS = 'https://www.alto.ad/business/2026/01/andorra-mobile-subscriptions-surge-5-7-to-1'

OPERATORS = [
    dict(region=CEE, country='Albania', operator_name='One Albania',
         name_note='ONE Albania sh.a. (formerly Telekom Albania; merged with Albtelecom, per AKEP 2025), 4iG group; brand ONE',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('4iG', '4iG Plc consolidates ONE Albania sh.a. through Albania Telecom Invest AD (4iG Q4 2025 report, consolidation table, 59.78% at 4iG Plc level); 4iG treated as telecom group as for One Magyarorszag [coded_batch_core7]'),
         share=V(50.2, AKEP25, AKEP_SHARE_NOTE, 2025), share_source='regulator',
         launch=V(2024, FOUR_IG_5G, "4iG: 'One Albania became the first operator in the country to launch commercial 5G services on 25 November 2024' (verified; Developing Telecoms 15 Jan 2025 repeats it)"),
         ran5=[R('Ericsson', 'not_disclosed', FOUR_IG_5G, "4iG/Ericsson partnership for One Albania's 5G network: 'The scope of the deal ... includes mobile radio access and core network investments' for 5G SA (Developing Telecoms 15 Jan 2025, verified); no share wording")],
         ran4=[R('Ericsson', 'all', ERI_UMLAUT, "Ericsson (8 Jul 2021): 'Ericsson had been selected by One Albania as the sole supplier to modernize the service provider's radio and core networks' (verified); whole-network sole-supplier wording with no generation, coded to 4G only (RAN rule); 'making the network 5G-ready' = 4G equipment")],
         gov=[G('Hungary', 'Corvinus Nemzetközi Befektetési Zrt.', 'state_holding_company', 37.9, '4iG Távközlési Holding Zrt.', 'via_parent', '2025-12-31', FOURIG_Q4,
                "4iG Q4 2025 report p.10: 'The Hungarian State retains a 37.9% minority ownership stake through Corvinus Nemzetközi Befektetési Zrt.'; p.36: Corvinus' share in 4iG Távközlési Holding Zrt. 'increased to 37.90%' (verified). Same holder and figure as coded_batch_core7 (One Magyarország) and batch4 (One Crna Gora), newer report",
                chain="4iG Távközlési Holding Zrt. -> 4iG International Telco Holding Zrt. -> Albania Telecom Invest AD -> ONE Albania sh.a. 94.12% (AMA shareholder listing); 4iG consolidation table shows ATI 62.10% and ONE Albania 59.78% at 4iG Plc level; intermediate percentages between the Holding and ATI not stated")],
         gov_dropped=['Ministry of Finance and Economy (Albania) 2.55% of ONE Albania sh.a. (AMA listing, undated page, copyright 2025; below 5%, board seat not checked)',
                      'Albanian Post sh.a. (Posta Shqiptare) 0.46% of ONE Albania sh.a. (same listing; below 5%, board seat not checked)'],
         gov_note='AMA listing: Albania Telecom Invest AD 94.12%, 4iG Albania Kft 2.15%, Ministry of Finance and Economy 2.55%, Albanian Post 0.46%, others 0.74% (page undated; sums to 100.02%)',
         core=V('Ericsson', ERI_UMLAUT, "Ericsson (8 Jul 2021): sole supplier to modernize 'radio and core networks', 'making the network 5G-ready using the latest Ericsson Radio System equipment and Core Network solutions' (verified); 4iG release adds Ericsson 'core network investments' for 5G SA. Core for 5G NSA is the Ericsson EPC; no function-level source"),
         first_contract=V('2025-01-15', DEVTEL, "Developing Telecoms (15 Jan 2025): 4iG-Ericsson 5G partnership 'includes mobile radio access and core network investments' (verified); announcement date, after the 25 Nov 2024 launch, so an earlier 5G supply contract is likely but not found. The 2020 Ericsson modernisation deal is '5G-ready' 4G equipment, not a 5G contract (census20 MTS precedent)"),
         vendor_operates=ND_OP),
    dict(region=CEE, country='Albania', operator_name='Vodafone Albania',
         name_note='Vodafone Albania sh.a., 100% Vodafone Europe B.V. (AMA, NBC register)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('Vodafone', 'Vodafone Europe B.V. holds 100% of Vodafone Albania sh.a. (AMA ownership page); Vodafone Group annual report calls VFAL a group subsidiary'),
         share=V(49.8, AKEP25, AKEP_SHARE_NOTE, 2025), share_source='regulator',
         launch=V(2024, VF_AR25, "Vodafone Group Annual Report 2025: 'VFAL obtained the official licence on 11 November 2024 and has since rolled out the first 5G service in Albania' (verified); Geekroom (updated 26 Nov 2024): 5G introduced first in Tirana and Durres; ITU (Jun 2025) 'launched in December 2024' for both operators; commercial in Nov-Dec 2024, no exact date read"),
         ran5=[], ran5_note="no page read names Vodafone Albania's 5G RAN vendor (Light Reading names Nokia as a RAN supplier without generation)",
         ran4=[R('Nokia', 'not_disclosed', LR_SPRING6, "Light Reading (14 Oct 2025): 'Nokia is known to provide RAN products to Vodafone Albania' (verified); generation and share not stated, so coded to 4G only (RAN rule)")],
         gov=[G('United Arab Emirates', 'e& (Emirates Telecommunications Group)', 'state_owned_company', 17.005026, 'Vodafone Group Plc', 'via_parent', '2026-03-31', VODAFONE_AR,
                E_AND_NOTE, link_url=E_AND_AR, chain="Vodafone Group Plc -> Vodafone Europe B.V. 100% of Vodafone Albania sh.a. (AMA page, undated); the Group's chain to Vodafone Europe B.V. not read")],
         gov_dropped=[VOD_DROPPED], gov_note='Reused from the other Vodafone rows (same figure, date and source)',
         core=ND('no page read names the 5G core or NSA EPC vendor of Vodafone Albania'),
         first_contract=ND('no page read gives a 5G supply contract date for Vodafone Albania'),
         vendor_operates=ND_OP),
    dict(region=WE, country='Cyprus', operator_name='Cytamobile-Vodafone',
         name_note='Cyta (Cyprus Telecommunications Authority), mobile brand Cytamobile-Vodafone / Cyta; Vodafone is a brand-licence partner',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', "Cyta is a semi-government organisation (a state body, not a telecom group); 'Vodafone' in the name is a partner-market brand licensed from Vodafone, not ownership"),
         share=V(52.1, OCECPR_Q425, OCECPR_NOTE, 2025), share_source='regulator',
         launch=V(2021, CYMAIL_5G, "Cyprus Mail (31 Jan 2021): Cyta 'on Sunday announced the operation of the first 5G network in Cyprus by Cytamobile-Vodafone'; 'All Cytamobile-Vodafone subscribers, individuals and companies have access to the 5G network at no extra charge' (verified); 31 Jan 2021 announcement"),
         ran5=[], ran5_note="the only vendor statement read (BIRN, 7 Dec 2021, anonymous senior Cyta manager: '100 per cent of its RAN is covered by Huawei infrastructure') names no generation, so it is coded to 4G only (RAN rule)",
         ran4=[R('Huawei', 'not_disclosed', BIRN_CY, "BIRN (Andreas Vou, 7 Dec 2021), anonymous senior CyTA manager: '80 per cent of the company's Core Network and 100 per cent of its RAN is covered by Huawei infrastructure' (verified); generation not stated, so 4G only; anonymous attribution. Coordinator 2026-12-11: 'all' -> not_disclosed, as a share category needs an attributable source (unnamed manager in a news article)")],
         gov=[G('Cyprus', 'Republic of Cyprus', 'government_ministry', None, 'Cyta (Cyprus Telecommunications Authority)', 'direct', '2026-12-11', CONNECT_CYTA,
                "Connect Europe: 'Cyta is a semi-government organization' (verified, undated page read 2026-12-11). The page gives no percentage; Cyta is a statutory body established by law (Cap. 302) and has no shareholders, so the state link is stated but no share is. Cyprus Mail (30 Jul 2026) calls it 'a strategic partner of the state'. Cytamobile-Vodafone is Cyta\'s own mobile business, so the holding is direct (coordinator 2026-12-11; TCC Tonga precedent)")],
         gov_dropped=[], gov_note='statutory semi-government body, no shares: coded as TCC Tonga (census10), government_ministry, pct not disclosed, direct',
         core=ND("no primary source names the 5G core vendor: BIRN's anonymous manager says 80% of the core network is Huawei and 20% Ericsson without naming a generation; a search answer attributing the core to Ericsson was not found on the page cited, so not used"),
         first_contract=ND('no page read gives a 5G supply contract date for Cyta'),
         vendor_operates=ND_OP),
    dict(region=WE, country='Cyprus', operator_name='Cablenet',
         name_note='Cablenet Communication Systems plc; 70.61% owned by GO plc (Malta), Nicolas Shiacolas 29.39% (FAS Update 2026)',
         network_model='own_network', wholesale_network='not_applicable',
         network_model_note="census row: own_network; Cablenet's own FAS says its mobile service runs through a RAN sharing agreement on Cyta's network (since May 2021) with its own spectrum; full 5G use under the RAN-sharing amendment in 2025. Coded as the census row says; the sharing arrangement is in this note",
         parent_group=('Tunisie Telecom', 'GO plc owns 70.61% of Cablenet (FAS Update 2026); Tunisie Telecom owns 65.42% of GO plc through TT ML Limited [coded_batch2, Malta GO]'),
         share=V(10.6, OCECPR_Q425, OCECPR_NOTE, 2025), share_source='regulator',
         launch=V(2025, CABLENET_FAS26, "Cablenet FAS Update 2026 p.6: 'In 2025 (amendment agreed in 2024), the RAN Sharing agreement made available to Cablenet full use of 5G technology in its own spectrum'; 'competitive parity, albeit from the middle of 2025 onwards'; p.8 'strong demand for unlimited data offerings and the inaugural rollout of 5G services' (verified). The census list's Jan 2026 is the 22 Jan 2026 'launch of 5G Unlimited plans' release (a tariff launch; page says nationwide coverage already existed). Exact 2025 start date not found: follow-up"),
         ran5=[], ran5_note="no vendor named: Cablenet's 5G runs on Cyta's RAN under a sharing agreement (FAS Update 2026 p.6)",
         ran4=[], ran4_note="no vendor named; mobile service via RAN sharing on Cyta's network",
         gov=[G('Tunisia', 'Tunisie Telecom (through its wholly owned TT ML Limited)', 'state_owned_company', 65.42, 'GO p.l.c.', 'via_parent', '2025-12-31', GO_AR25,
                'Reused from coded_batch2 (Malta GO): TT ML Limited is the registered holder and is wholly owned by Tunisie Telecom',
                chain='GO plc 70.61% of Cablenet (Cablenet FAS Update 2026 p.7, p.25) -> Tunisie Telecom via TT ML Limited 65.42% of GO plc'),
              G('Tunisia', 'Tunisian Government', 'government_ministry', 65.0, 'Tunisie Telecom', 'via_parent', '2025-12-31', GO_AR25,
                "Reused from coded_batch2 (Malta GO): GO's report: 'the Tunisian Government holds a 65% shareholding in Tunisie Telecom'",
                chain='Tunisie Telecom 65.42% of GO plc via TT ML Limited -> GO plc 70.61% of Cablenet (FAS Update 2026)')],
         gov_dropped=[], gov_note='Nicolas Shiacolas (29.39%) is a private individual. Emirates International Telecommunications (35% of Tunisie Telecom) not coded, as in coded_batch2',
         core=ND("no source names a Cablenet 5G core; the service is delivered by RAN sharing on Cyta's network"),
         first_contract=ND('no 5G supply contract: 5G via the Cyta RAN-sharing amendment (agreed 2024)'),
         vendor_operates=ND_OP),
    dict(region=WE, country='Andorra', operator_name='Andorra Telecom',
         name_note='Andorra Telecom, SAU (public company created by Law 33/2014 of 27 Nov 2014; successor of STA)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', 'wholly state-owned (Law 33/2014: capital entirely State-owned); a state, not a telecom group'),
         share=ND("no published operator share: Law 33/2014 gives Andorra Telecom exclusive provision of the universal public telecommunications service incl. mobile telephony (art. 1.3.a), so it is the sole mobile operator and its share would be 100%, but no regulator or company page states a share figure; not inferred (researcher decision requested)"),
         subs=V(134878, AD_STATS, "Alto (Andorran outlet) quoting the Statistics Department: 'Mobile phone subscriptions in Andorra rose 5.7% in December to 134,878 users' (Dec 2025; verified). National total mobile subscriptions, not an Andorra Telecom count; with Andorra Telecom the sole operator by law it is the operator's base, but the page does not say so", '2025-12-31'),
         launch=V(2021, DIARI_5G, "Diari d'Andorra (16 Dec 2021): 'Andorra Telecom ha començat a activar el 5G als mòbils compatibles', first terminals Xiaomi, Huawei, Sony 'aquest desembre'; no new antennas, existing ones reconfigured (verified); a search answer dates it 16 Dec 2021 on n78"),
         ran5=[R('Ericsson', 'not_disclosed', DIARI_5G, "Diari d'Andorra: activation 'amb la col·laboració del proveïdor actual de la xarxa mòbil, la multinacional sueca Ericsson' (verified); no share wording")],
         ran4=[R('Ericsson', 'not_disclosed', DIARI_5G, "same sentence: Ericsson is the 'proveïdor actual de la xarxa mòbil' (current mobile-network supplier, verified); no share wording")],
         gov=[G('Andorra', "Govern d'Andorra", 'government_ministry', 100.0, 'Andorra Telecom, SAU', 'direct', '2014-11-27', AD_LAW,
                "Llei 33/2014 art. 3: 'El capital social de la Societat és íntegrament estatal'; art. 1.1 capital 'íntegrament subscrit i desemborsat per l'Estat'; statutes art. 13.2: 'El Govern, constituït en Junta General, exerceix les funcions de Junta General d'Accionistes' (verified in the unofficial consolidated text; no newer ownership filing read)",
                board_seat='not_checked')],
         gov_dropped=[], gov_note='unofficial consolidated text of the law; official BOPA version not read',
         core=ND("no source names the 5G core vendor: the CEO (all-andorra, Aug 2026 page read) says the company is working towards launching its own 5G core 'next year', i.e. 5G runs NSA on the existing EPC (vendor not named)"),
         first_contract=ND('no page read gives a 5G supply contract date'),
         vendor_operates=ND_OP),
    # --- end operators
]
