"""Coder coding of second-half census batch census17 (Malaysia: U Mobile; Cambodia: Smart, Cellcard; British Virgin Islands: CCT; 4 operators),
coded on 2026-12-10 under Prof. Shen's schema (schema.py) and the Stage 3 brief (stage3_coding_brief.md). Values come only from the cited
page, read at coding time; anything a page didn't state is not_disclosed. The per-fact log is 5g_expansion/verify_2026-12-10_census17.csv
(copies of pages and PDFs read are in data/5g_direct/census17/). Not cited: Wikipedia, LinkedIn, Scribd, aggregators, eSIM sites.

Batch notes:
- U Mobile network_model: own_network (census row kept), with a CHECK answered. U Mobile first sold 5G on 3 Nov 2022 as a retailer on DNB's
  wholesale network (U Mobile release 31 Oct 2022: '5G Access Agreement (AA) with Digital Nasional Berhad'). It began its own second 5G network
  in 2025 (MCMC IPR 2025: 'U Mobile subsequently commenced 5G services in July 2025'; U Mobile 18 Aug 2025 'start of U Mobile's 5G next gen
  network going live'; 67.8% CoPA at 31 Dec 2025, 90% CoPA announced 6 Oct 2026) and 'will continue to maintain a 5G wholesale Access Agreement
  with DNB' (release 14 May 2025). So the 2022-2025 sales were retail_on_wholesale on DNB and the network now sold is its own plus DNB access.
  Coded own_network because the vendor rows (Huawei, ZTE) are those of its own network; DNB's vendors are not copied. Launch year is 2022
  (first paying customers could use 5G, via DNB). Raised as a question.
- U Mobile share 17.0% = MCMC Industry Performance Report 2025 (published Dec 2026), Figure 3.13 text, mobile cellular subscription share 2025
  (Maxis 31.4, Digi 22.3, Celcom 18.0, U Mobile 17.0, others/MVNOs 11.3). The 2024 report (16.8%) is superseded. The report gives no U Mobile
  subscriber count, so subs is not coded.
- U Mobile government: no state body found at 5% or more except Temasek's ST Telemedia (STT), coded as state_owned_company 20% direct (via
  Straits Mobile Investments Pte Ltd, STT's wholly-owned subsidiary, STT release 11 Dec 2024). STT's stake was 49% (STT, Dec 2024) before the
  sale to Mawar Setia; Developing Telecoms (6 Dec 2024) says the deal 'will reduce its stake to 20%'. U Mobile's 17 Mar 2026 announcement says the
  sale completed and Mawar Setia holds over 50%, but no page read restates STT's remaining percentage, so 20% is the agreed post-sale figure
  (question). 'Owned by Temasek' is Light Reading's wording (11 Nov 2024); no percentage of STT held by Temasek was read. Sultan Ibrahim
  Iskandar (King of Malaysia, 22.30%, The Edge 17 Mar 2026) is an individual, not a government body, so not coded (question).
  parent_group independent: Mawar Setia (private, Vincent Tan and Tunku Tun Aminah) over 50%, not a telecom group.
- U Mobile RAN: Huawei and ZTE named 15 Apr 2025 as 'technology partners' for the Next Gen 5G network; no share wording read (regional split
  Huawei Peninsular / ZTE Sabah and Sarawak appears only in a blog and Perplexity, not coded). Core: the release quotes ZTE's '5G CommonCore'
  only as marketing; no core vendor stated. 'Signing ceremony' on 15 Apr 2025 is not a stated supply contract, so first_contract is ND.
- Cambodia: no regulator (TRC/MPTC) operator split could be read (trc.gov.kh returns 403; the only TRC split found is June 2016, too old).
  Smart: shares ND, with its own 'over 8 million subscribers' (Jan 2026) in subs. Cellcard: share ND; its AR 2024/2025 (investor.cellcard.com.kh)
  was unreachable (DNS failure) so its 'approximately 19%' and RMC ownership were not verified.
- Smart: Axiata Group holds 72.48% of Smart Axiata Co., Ltd via Axiata Investments (Cambodia) Ltd and Axiata (Cambodia) Holdings Ltd (Axiata
  GAFS 2025, PDF p.195, 31 Dec 2025); Khazanah 36.69% and EPF 19.36% of Axiata are reused from coded_batch3 (Dialog, 31 Mar 2026), chain adjusted
  to Smart. GSA lists a 2026 commercial launch (shen_2026_12_09.GSA_LAUNCH), same as the rule's year.
- Smart launch 2026: own release dated 1 Jan 2026, 'official launch of the nation's 5G network'; 283 sites on 1 Jan, 600+ by 27 Jan 2026.
  Cellcard launch 2026: Developing Telecoms (three operators 'launched their respective networks at the start of the new year'; MPTC);
  Cellcard's own page confirms 5G live in Phnom Penh, Takhmao and Siem Reap (Apr 2026). The pre-launch of 5 Dec 2025 (AR, not read) is not used.
- CCT: only the launch is verified (BVI News, 2 Oct 2025, from CCT's release). The TRC Draft Industry Review (Sep 2025) shows subscriber shares
  only as a chart (Figure 17) with no figures in the text, so share is ND. Ownership: TRC 2022 report: TGM Holdings Limited holds 50% of SCBF
  Holdings Limited, which holds 100% of CCT; no government holder found; parent_group independent (locally owned). No BVI-government stake found
  (it would be level 'territory').
"""
from schema import G, ND, R, V, register

CODED_AT = '2026-12-10'
RETROFIT_AT = '2026-12-11'   # vendV1: core vendors re-searched for U Mobile, Smart, Cellcard; all still ND (notes only)

register(
    domains={
        'government': ['mcmc.gov.my', 'trc.vg'],
        'company': ['u.com.my', 'sttelemedia.com', 'smart.com.kh', 'cellcard.com.kh', 'axiata.com'],
        'news': ['developingtelecoms.com', 'lightreading.com', 'bvinews.com', 'cambodianess.com', 'b2b-cambodia.com',
                 'theedgemalaysia.com'],
    },
)

UM = 'https://www.u.com.my/en/about-us/newsroom/press-releases/'
UM_DNB = UM + 'u-mobile-signs-access-agreement-with-dnb--5g-available-commercia'
UM_PARTNERS = UM + 'u-mobile-selects-huawei-malaysia-zte-malaysia-as-technology-partners'
UM_EXIT = UM + 'u-mobile-confirms-that-it-will-exit-from-dnb-sha--in-line-with-t0'
UM_LIVE = UM + 'u-mobile-ultra5g-leads-the-way-to-deliver-the-most-powerful-5g-e'
UM_90 = UM + 'u-mobile-delivers-90-percent-nationwide-5g-coverage-over-nine-months-ahead-of-schedule'
UM_CORP = UM + 'corporate-announcement'
MCMC25 = 'https://www.mcmc.gov.my/skmmgovmy/media/General/pdf2/IPR-031226.pdf'
STT_REL = 'https://www.sttelemedia.com/about-us/news/printer/st-telemedia-statement-u-mobile-shareholding'
DT_STT = 'https://developingtelecoms.com/telecom-business/operator-news/17719-st-telemedia-sells-partial-u-mobile-stake-to-firm-with-royal-family-ties.html'
LR_STT = 'https://www.lightreading.com/5g/malaysia-s-u-mobile-reduces-foreign-ownership-as-it-looks-to-local-partnerships'
EDGE = 'https://theedgemalaysia.com/node/796582'
SMART_5G = 'https://www.smart.com.kh/articles/310/smart-axiata-introduces-5g-opening-new-possibilities-for-cambodias-next-chapter-of-digital-growth'
SMART_600 = 'https://www.smart.com.kh/articles/326/smart-drives-rapid-5g-expansion-across-cambodia-deploying-over-600-sites-in-the-first-month-reaching-to-21-cities-and-provinces'
SMART_HW = 'https://www.smart.com.kh/articles/349/smart-axiata-and-huawei-cambodia-join-forces-to-advance-5g-fwa-business'
CAMBODIANESS = 'https://www.cambodianess.com/article/cambodias-leading-telco-operator-partners-with-chinas-huawei-to-bring-5g-to-country'
LR_SMART = 'https://www.lightreading.com/2g-3g-4g/smart-axiata-deploys-4-5g-with-huawei'
AXIATA_GAFS25 = 'https://www.axiata.com/2025IAR/documents/Axiata-Governance-and-Audited-Financial-Statements-2025.pdf'
AXIATA_OV25 = 'https://www.axiata.com/2025IAR/documents/Axiata-Integrated-Annual-Report-2025-Overview.pdf'
DT_KH = 'https://developingtelecoms.com/telecom-business/operator-news/19572-cambodia-launches-5g-as-all-three-mobile-operators-switch-on-networks.html'
LR_CELL = 'https://www.lightreading.com/5g/cambodia-s-cellcard-accelerates-5g-rollout-with-over-500-basestations'
CELL_HW = 'https://www.cellcard.com.kh/en/news/cellcard-signs-mou-with-huawei-for-300-million-dollars-taking-the-total-investment-to-around-5-billion-dollars-in-30-years'
CELL_30 = 'https://www.cellcard.com.kh/en/news/cellcard-invests-close-to-us5-5-billion-in-nations-ict-infrastructure'
B2B_ZTE = 'https://b2b-cambodia.com/news/cellcard-sign-major-framework-agreement-with-zte-for-5g-adoption/'
BVI_NEWS = 'https://bvinews.com/cct-launches-5g-network-in-the-bvi/'
TRC_REVIEW = 'https://www.trc.vg/wp-content/uploads/2025/09/Consultation-Draft-BVI-Telecoms-Industry-Review.pdf'
TRC_LIC = 'https://www.trc.vg/wp-content/uploads/2022/05/Report-Opinion-on-the-Terms-of-Renewed-Unitary-Licences-1-May-2022-Copy.pdf'

ND_OPERATES = ND('no source read states that an equipment vendor operates or manages the mobile network')
AXIATA_CHAIN = ("Axiata Group Berhad -> Axiata Investments (Cambodia) Limited -> Axiata (Cambodia) Holdings Limited -> Smart Axiata Co., Ltd: "
                "Group interest 72.48% (non-controlling 27.52%, unnamed) at 31 Dec 2025 (Axiata GAFS 2025, PDF p.195). Khazanah 36.69% and EPF "
                "19.36% of Axiata Group Berhad at 31 Mar 2026, as coded_batch3 (Dialog)")


def own_network(note='census row: own_network'):
    return dict(network_model='own_network', wholesale_network='not_applicable', network_model_note=note)


OPERATORS = [
    dict(region='Asia-Pacific', country='Malaysia', operator_name='U Mobile',
         name_note='U Mobile Sdn Bhd (second national 5G network, ULTRA5G)',
         **own_network("census row: own_network (CHECK). 5G first sold from 3 Nov 2022 as a retailer on DNB (U Mobile release 31 Oct 2022: "
                       "'5G Access Agreement (AA) with Digital Nasional Berhad'); own second 5G network live from Jul-Aug 2025 (MCMC IPR 2025 p.62: "
                       "'U Mobile subsequently commenced 5G services in July 2025'); DNB wholesale access kept (release 14 May 2025: 'will continue "
                       "to maintain a 5G wholesale Access Agreement with DNB'). Coded own_network: current vendor rows are its own network's"),
         parent_group=('independent', 'Mawar Setia Sdn Bhd (Vincent Tan and Tunku Tun Aminah, private) holds over 50% since Mar 2026 (U Mobile '
                                      'announcement 17 Mar 2026); ST Telemedia retains about 20%; no telecom group controls it'),
         share=V(17.0, MCMC25,
                 "MCMC Industry Performance Report 2025 (published 3 Dec 2026), printed p.58 (PDF p.64): 'By service provider, Maxis maintained the "
                 "largest subscription market share in 2025 at 31.4%, followed by Digi at 22.3% and Celcom at 18.0%. The remaining market share was "
                 "contributed by U Mobile at 17.0% and other service providers, including MVNOs, ... 11.3%' (verified; mobile cellular subscriptions, "
                 "total 49.79 million, PDF p.49). Supersedes the 2024 report's 16.8%", 2025),
         share_source='regulator',
         launch=V(2022, UM_DNB,
                  "U Mobile release (31 Oct 2022): 'From 3 November 2022 onwards, customers of U Mobile's 5G-ready postpaid and prepaid plans will be "
                  "able to enjoy the benefits of 5G connectivity' on DNB's network (verified). Own-network 5G from July 2025 (MCMC) / 18 Aug 2025 "
                  "(U Mobile 'ULTRA5G' release). 5G SA is a notes-only item (GSA, Nov 2025)"),
         ran5=[R('Huawei', 'not_disclosed', UM_PARTNERS,
                 "U Mobile (15 Apr 2025): 'U Mobile today named Huawei Malaysia and ZTE Malaysia as its technology partners for Malaysia's Next Gen "
                 "5G network' (verified); no share wording"),
               R('ZTE', 'not_disclosed', UM_PARTNERS,
                 "same release (verified); ZTE 'will play a key role' with Huawei; ZTE quote: its '5G CommonCore and Radio Access Network (RAN) "
                 "solutions' (marketing, not a statement of supply); no share wording")],
         ran5_note=("vendors of U Mobile's own 5G network (the 'Next Gen 5G network' it built from 2025), not DNB's: DNB's single "
                    "wholesale network, which U Mobile sold on from Nov 2022, is Ericsson's (row Malaysia|DNB, census32). Checked 2026-12-11"),
         ran4=[], ran4_note='no 4G RAN vendor stated in any page read (a 2019-era Nokia LTE/5G trial release exists in the newsroom index, not read)',
         gov=[G('Singapore', 'ST Telemedia (Straits Mobile Investments Pte. Ltd.)', 'state_owned_company', 20.0, 'U Mobile Sdn Bhd', 'direct',
                '2024-12-06', DT_STT,
                "Developing Telecoms (6 Dec 2024): ST Telemedia 'will retain 20%' / the deal 'will reduce its stake to 20%' (WebFetch extraction). "
                "STT release (11 Dec 2024): 'Through our wholly-owned subsidiary, Straits Mobile Investments Pte. Ltd., STT's current shareholding "
                "... is 49%' (verified, saved). U Mobile (17 Mar 2026): the SPA with Mawar Setia completed, Mawar Setia over 50% (verified); the "
                "remaining STT percentage is not restated, so 20% is the agreed post-sale figure. Light Reading (11 Nov 2024): STT is 'a privately "
                "held company owned by the Singapore government's investment arm Temasek Holdings' (WebFetch extraction). Temasek's percentage of "
                "STT not read",
                link='stated_in_source', link_url=LR_STT, board_seat='not_checked',
                owner_body="Temasek Holdings (Singapore government's investment arm; owns STT, Light Reading 11 Nov 2024)",
                owner_body_url=LR_STT)],
         gov_note=("The King of Malaysia, Sultan Ibrahim Iskandar, 22.30% (The Edge, 17 Mar 2026) is a person, not a government body: not coded "
                   "(question). Mawar Setia over 50% (private); Tan's vehicles 13.66%; Magnum Bhd 7.84% (listed, private). No Malaysian state "
                   "fund (EPF, KWAP, PNB, Khazanah) named as a U Mobile holder in any page read"),
         gov_dropped=[],
         core=ND("no 5G core or NSA EPC vendor stated: the 15 Apr 2025 release names Huawei and ZTE as technology partners without saying who "
                 "supplies the core. vendV1 2026-12-11: U Mobile release 3 Mar 2026 (ZTE AIR Core MoU, read) says only 'evolving our 5G core from a "
                 "cloud-native architecture to an intelligent, AI-native network' and pilots ZTE's AIR Core: it does not say ZTE supplies the existing 5G core"),
         first_contract=ND("15 Apr 2025 'signing ceremony' naming Huawei and ZTE as technology partners; the release does not call it a supply "
                           "contract, and earlier items are trials or MoUs"),
         vendor_operates=ND_OPERATES),
    dict(region='Asia-Pacific', country='Cambodia', operator_name='Smart',
         name_note='Smart Axiata Co., Ltd (Cambodia), 72.48% Axiata Group Berhad',
         **own_network(),
         parent_group=('Axiata', 'Axiata Group subsidiary: Axiata Investments (Cambodia) / Axiata (Cambodia) Holdings, group interest 72.48% (Axiata '
                                 'GAFS 2025 p.195) [census17]'),
         share=ND("no regulator (TRC/MPTC) split read: trc.gov.kh refuses fetches and the only TRC operator split found is June 2016; no company "
                  "share found. Smart's own count is in subs"),
         subs=V(8000000, SMART_5G,
                "Smart Axiata release boilerplate (6 Jan 2026 page): 'boasting over 8 million subscribers' (verified; lower bound, definition "
                "not stated); the 3 Mar 2026 release says 'nearly 8 million'", '2026-01'),
         launch=V(2026, SMART_5G,
                  "Smart Axiata (Phnom Penh, 1 Jan 2026): 'Smart Axiata today marks a major milestone ... with the official launch of the nation's 5G "
                  "network' (verified). 283 sites on 1 Jan, over 600 by 27 Jan 2026 (Smart, verified). GSA also gives 2026 (GSA Apr 2026, "
                  "reported only; filled centrally)"),
         ran5=[R('Huawei', 'not_disclosed', CAMBODIANESS,
                 "Cambodianess (9 Jul 2019): 'Smart Axiata has partnered with China's technology giant Huawei to build the 5G network in Cambodia' "
                 "(verified; announced at a live trial, Smart's CEO: 'without Huawei, we will not be able to showcase on trial the 5G network'). "
                 "Smart's 3 Mar 2026 MoU with Huawei covers the 5G FWA device ecosystem, not RAN supply. No share wording")],
         ran4=[R('Huawei', 'not_disclosed', LR_SMART,
                 "Light Reading (23 Aug 2017): Smart 'has upgraded its LTE network to 4.5G with vendor partner Huawei' (verified); no share wording")],
         gov=[G('Malaysia', 'Khazanah Nasional Berhad', 'sovereign_wealth_fund', 36.69, 'Axiata Group Berhad', 'via_parent', '2026-03-31',
                AXIATA_OV25,
                "Same figure, date and source as coded_batch3 (Dialog) and batch 4 (XLSmart): Axiata calls Khazanah 'the sovereign wealth fund of "
                "the Government of Malaysia' (36.71% direct in the narrative; 36.69% in the 31 Mar 2026 table). Not re-read in this batch",
                link_url=AXIATA_GAFS25, parent_pct=72.48, chain=AXIATA_CHAIN),
              G('Malaysia', 'Employees Provident Fund Board (EPF)', 'pension_fund', 19.36, 'Axiata Group Berhad', 'via_parent', '2026-03-31',
                AXIATA_OV25,
                "Same figure, date and source as coded_batch3 (Dialog): Axiata IAR 2025 shareholding structure at 31 Mar 2026; an EPF "
                "representative director sits on Axiata's board. Pension rule: EPF Act 1991 (Act 452). Not re-read in this batch",
                parent_pct=72.48, chain=AXIATA_CHAIN, board_seat='yes')],
         gov_note=("Axiata's 27.52% non-controlling interest in Smart is not named in the GAFS. Permodalan Nasional Berhad (18.28% of Axiata) not "
                   "coded, as coded_batch3 (unit-trust manager). No Cambodian government holder found"),
         gov_dropped=[],
         core=ND('no 5G core or NSA EPC vendor named in any page read (Huawei is named only as partner for the 5G network and FWA devices); vendV1 2026-12-11: Smart 9 Apr 2026 release (750 sites) re-read, names no vendor or core'),
         first_contract=ND("Huawei 'partnered ... to build the 5G network' was announced at a 8 Jul 2019 live trial (Cambodianess); not a stated "
                           "supply contract"),
         vendor_operates=ND_OPERATES),
    dict(region='Asia-Pacific', country='Cambodia', operator_name='Cellcard',
         name_note='CamGSM PLC (Cellcard), Royal Group of Companies',
         **own_network(),
         parent_group=('independent', "Cellcard calls itself 'Khmer-owned' and speaks of 'other subsidiaries of RGC' (Royal Group of Companies, "
                                      "Cambodian conglomerate with no operators outside Cambodia shown); the ownership chain (Royal Millicom) is in an "
                                      "AR that could not be read"),
         share=ND("no regulator split read (see batch notes); Cellcard's AR 2024 figure ('approximately 19%') comes only from a search answer "
                  "because investor.cellcard.com.kh was unreachable"),
         subs=V(4000000, CELL_HW, "Cellcard release (28 Sep 2026): 'empowers over 4 million subscribers' (verified; lower bound, definition not "
                                  "stated)", '2026-09'),
         launch=V(2026, DT_KH,
                  "Developing Telecoms: 'Cambodian mobile users now have access to 5G services after the country's three main operators, Cellcard, "
                  "Metfone and Smart, launched their respective networks at the start of the new year' (verified; MPTC rollout statement). "
                  "Cellcard's own page confirms 5G live in Siem Reap as 'the third city after Phnom Penh and Takhmao'; Light Reading: 'Since "
                  "January 2026 ... doubled its 5G network footprint'"),
         ran5=[R('Huawei', 'not_disclosed', CELL_HW,
                 "Cellcard release (28 Sep 2026): MoU with Huawei, 'Modernization of radio networks in key provinces using Huawei's advanced 5G "
                 "and 4G technologies, including MetaAAU' (verified); builds on 'a longstanding and successful partnership'; no share wording"),
               R('ZTE', 'not_disclosed', B2B_ZTE,
                 "B2B Cambodia (Nov 2020): Cellcard 'signed a major Framework Agreement with ZTE Corporation for the introduction of 5G and "
                 "increase of 4G coverage and capacity across Cambodia' (verified, signed 11 Nov 2020); whether ZTE equipment carries the 2026 "
                 "network is not stated; no share wording")],
         ran4=[], ran4_note='4G vendor (Huawei/ZTE/Nokia swap-outs) appears only in LinkedIn profiles, not used',
         gov=[], gov_note=("No government holder found: the Cellcard pages read name none; the Royal Millicom / Three Star / Royal Group chain "
                           "in the cached answer comes from the AR that could not be fetched, so it is not coded"),
         gov_dropped=[],
         core=ND('no 5G core or NSA EPC vendor named in any page read (the ZTE framework agreement does not say); vendV1 2026-12-11: Developing Telecoms 29 Sep 2026 (Huawei US$300m MoU, read) says Huawei will expand and upgrade the 5G network in key provinces with its 5G and 4G technology (MetaAAU radio): no core named'),
         first_contract=ND("11 Nov 2020 ZTE 'Framework Agreement' for introducing 5G: a framework deal, not shown to be a supply contract "
                           "(question)"),
         vendor_operates=ND_OPERATES),
    dict(region='Latin America & Caribbean', country='British Virgin Islands', operator_name='CCT',
         name_note='Caribbean Cellular Telephone Limited (CCT Global Communications)',
         **own_network("census row: own_network; TRC Draft Industry Review (Sep 2025) p.63: 'all three mobile service providers in the Virgin "
                       "Islands are vertically integrated (i.e. they are independent network owners)'"),
         parent_group=('independent', "Locally owned: TGM Holdings Limited holds 50% plus a management share of SCBF Holdings Limited, which holds "
                                      "100% of CCT (TRC report, 1 May 2022); no telecom group above"),
         share=ND("the TRC Draft Industry Review (Sep 2025), p.62, shows the mobile subscriber split of Flow, Digicel and CCT only in a chart "
                  "(Figure 17, ITU data) with no figures in the text; no company figure found"),
         launch=V(2025, BVI_NEWS,
                  "BVI News (2 Oct 2025), from CCT's media release: 'CCT has activated the territory's first 5G network ... the service is now "
                  "available in parts of the territory' (verified). The 1 Oct 2025 date is in a TRC consultation not read"),
         ran5=[], ran5_note='no 5G RAN vendor named in any page read (BVI News names none)',
         ran4=[], ran4_note='no 4G RAN vendor named in any page read',
         gov=[], gov_note=("No government holder found. TRC report (1 May 2022, PDF p.48): 'TGM Holdings Limited holds 50% of the shares, as well "
                           "as a \"management share,\" in SCBF Holdings Limited, which in turn holds 100% of the shares in CCT' (verified); TRC "
                           "review p.23 calls CCT 'a locally-owned company'. A BVI-government stake would be level 'territory'; none found"),
         gov_dropped=[],
         core=ND('no 5G core or NSA EPC vendor named in any page read'),
         first_contract=ND('no vendor contract date found'),
         vendor_operates=ND_OPERATES),
]
