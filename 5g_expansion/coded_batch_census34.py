"""Coder coding of second-half census batch census34 (wholesale networks: Ghana Next-Gen Infraco, South Africa Comsol, Australia NBN Co),
coded on 2026-12-11 under Prof. Shen's schema (schema.py) and the Stage 3 brief (stage3_coding_brief.md).
The per-fact log is 5g_expansion/verify_2026-12-11_census34.csv (copies of pages read are in data/5g_direct/census34/).

Batch notes:
- Ghana|Next-Gen Infraco (NGIC): wholesale; share ND (no retail base), launch 2026 (3 Mar 2026 wholesale commercial start; DISPUTED: no MNO named as selling 5G
  over it yet, Ecofin/Developing Telecoms), Nokia RAN + NSA 5G core, Government of Ghana 10% (Light Reading 2024 'media reports'; TechLabari 'just under 10%').
  No retailers coded (no source names one). AT Ghana / Telecel are named JV members but no percentages: not cascaded.
- South Africa|Comsol: wholesale, FWA only; share ND (wholesale); launch 2026 (ITWeb 20 Aug 2026: first consumer services 'in September'; Afrihost listed three Comsol
  products the week of 20 Aug 2026; exact first-paying-customer date unconfirmed); ZTE turnkey core + radio; owners private (Convergence Partners, Platform Investment
  Partners, Wimsey, Solcon, Mactavish), no government holder found. Afrihost is a retailer named by billionaires.africa: NOT added (Part A: none added); reported.
- Australia|NBN Co: wholesale, FWA only (Part A); share ND (wholesale; ACCC/ACMA do not give nbn a mobile share); launch ND (nbn says ~10,000 premises 'actively using
  5G mmWave' by Mar 2025 but no source read dates the first 5G customer; Nov 2023 first-upgrade release does not mention 5G); Ericsson sole 4G+5G radio supplier
  (iTnews 1 Dec 2022), core ND; Commonwealth of Australia 100% direct (NBN Co AR FY26). No retail ISPs added (Part A settled).
"""
from schema import G, ND, R, S, V, register

CODED_AT = '2026-12-11'

register(
    domains={
        'company': ['ngicgh.com', 'nbnco.com.au', 'nokia.com'],
        'news': ['itnews.com.au', 'developingtelecoms.com', 'lightreading.com', 'ecofinagency.com', 'telecomreviewafrica.com', 'techlabari.com',
                 'zawya.com', 'billionaires.africa', 'itweb.co.za'],
    },
)

NGIC_PR = 'https://www.ngicgh.com/media/press-release/next-gen-infraco-ngic-limited-switches-on-ghanas-5g-backbone-platform-live-and-scaling-nationwide'
DT_NGIC = 'https://developingtelecoms.com/telecom-technology/wireless-networks/19902-ghanas-ngic-launches-long-delayed-wholesale-4g-5g-network.html'
ECOFIN_NGIC = 'https://www.ecofinagency.com/news-digital/0403-53461-ghana-launches-shared-5g-network-as-government-shifts-to-hybrid-model'
TRA_NOKIA = 'https://www.telecomreviewafrica.com/articles/telecom-vendor/4420-nokia-to-build-5g-neutral-host-network-for-ngic-in-ghana/'
LR_NGIC = 'https://www.lightreading.com/5g/ghana-awards-exclusive-5g-license-to-reliance-backed-consortium'
ITW_COMSOL = 'https://www.itweb.co.za/article/comsol-launches-5g-assault-on-sas-home-broadband-market/LPwQ5MlbejdvNgkj'
BA_COMSOL = 'https://www.billionaires.africa/2026/08/20/two-south-african-billionaires-are-backing-a-new-5g-network/'
ZAWYA_COMSOL = 'https://www.zawya.com/en/press-release/africa-press-releases/comsol-enters-wholesale-5g-home-broadband-market-with-backing-from-new-shareholders-462340'
NBN_GIGA = 'https://www.nbnco.com.au/corporate-information/media-centre/media-statements/nbn-ericsson-achieve-gigabit-speeds-in-long-range-fixed-wireless-trials'
NBN_UPG = 'https://www.nbnco.com.au/corporate-information/media-centre/media-statements/fixed-wireless-upgrades-to-deliver-improvements-for-thousands'
NBN_AR26 = 'https://www.nbnco.com.au/content/dam/nbn/documents/about-nbn/reports/financial-reports/nbn-co-annual-report-2026.pdf.coredownload.pdf'
ITNEWS_NBN = 'https://www.itnews.com.au/news/nbn-co-sets-ericsson-up-as-sole-radio-backhaul-supplier-588542'
NOKIA_NBN = 'https://www.nokia.com/about-us/news/releases/2022/10/18/nokia-5g-mmwave-fwa-technology-selected-for-nbn-fixed-wireless-broadband/'
TL_NGIC = 'https://techlabari.com/next-gen-infraco-to-provide-5g-broadband-services-in-ghana-by-end-of-2024/'

OPERATORS = [
    dict(region='Africa', country='Ghana', operator_name='Next-Gen Infraco',
         sample_status_note='no retailer connected yet',
         name_note='Next Gen InfraCo (NGIC) Limited, Ghana wholesale 4G/5G shared network (joint venture formed May 2024)',
         network_model='wholesale', wholesale_network='not_applicable',
         network_model_note=("census row: wholesale 5G network (Prof. Shen, 2026-12-09). NGIC press release (3 Mar 2026): 'NGIC builds and operates the shared "
                             "4G/5G radio and core network infrastructure. Licensed Mobile Network Operators connect to the platform and provide retail "
                             "services directly to consumers and businesses.' No retailer is named by any source read (Ecofin, 4 Mar 2026: 'No Ghanaian "
                             "telecom operator has confirmed connecting to the NGIC network to offer commercial 5G service'), so no retail_on_wholesale "
                             "rows are added (Part A settled)"),
         parent_group=('independent', 'Joint venture of Ascend Digital Solutions and K-NET (55% combined), the Government of Ghana (about 10%) and others '
                                      '(Light Reading, May 2024); no single telecom group controls it'),
         share=ND('not applicable: NGIC is a wholesale network with no retail subscribers; no regulator share'),
         launch=ND("coordinator 2026-12-11: no 5G yet sold over the network (no operator connected, Ecofin 4 Mar 2026), so ND under the "
                  "paid-5G rule; GSA counts 2026 (gsa_launch_year). Evidence: NGIC press release (3 Mar 2026): NCA confirmed NGIC 'satisfied the requirements to commence commercial wholesale 4G/5G operations "
                  "under its license'; 'The backbone is active'. Ecofin (4 Mar 2026): network available in parts of Accra, Kumasi, Tamale; "
                  "'The network's launch does not yet mean consumers can access 5G services. No Ghanaian telecom operator has confirmed connecting.' "
                  "DISPUTED/open: the wholesale commercial start is 3 Mar 2026 but no source shows 5G sold over it yet; coded 2026 as the network's "
                  "commercial launch (as DNB), GSA also lists NGIC as a 2026 commercial launch. Recheck when a retailer connects"),
         ran5=[R('Nokia', 'all', TRA_NOKIA,
                 "Telecom Review Africa (26 Aug 2024, Nokia/NGIC release): agreement includes 'Nokia's 4G and 5G Radio Access Network (RAN) AirScale "
                 "base stations'; NGIC's executive director: 'Nokia's 5G RAN and Core solution is a key part of our network evolution ... as the sole 5G "
                 "network in the country'. NGIC press release (3 Mar 2026): Nokia 'technology partner' for the 'first neutral-host (shared) 4G/5G "
                 "network'. Coded 'all' for the single shared network; no other RAN vendor named")],
         ran5_note='single shared network, Nokia AirScale RAN (Aug 2024 release)',
         ran4=[R('Nokia', 'all', TRA_NOKIA, "Same release: 4G and 5G RAN AirScale base stations on the shared 4G/5G network; no other 4G vendor named")],
         ran4_note='shared 4G/5G network, Nokia AirScale',
         gov=[G('Ghana', 'Government of Ghana', 'government_ministry', None, 'Next Gen InfraCo (NGIC) Limited', 'direct', '2024-05-28', LR_NGIC,
                "Light Reading (28 May 2024): NGIC 'will be 55% owned by Ascent Digital Solutions ... and K-NET ..., with another 10% held by the "
                "government of Ghana, according to media reports'. TechLabari (May 2024): government will own 'just under 10%'. Coordinator 2026-12-11: pct ND (approximate, sources differ; Rogers precedent), about 10%: "
                "sources differ slightly and are 2024 news; no company or registry filing read. The Ministry's own launch page (moc.gov.gh, "
                "3 Jun 2024) returned page-not-found. Holder type government_ministry (the Republic of Ghana itself)")],
         gov_note=("Developing Telecoms (5 Mar 2026): JV members include 'Radisys, Nokia, Tech Mahindra and the Ghanian government, along with mobile "
                   "network operators AT Ghana and Telecel'. No percentages for AT Ghana or Telecel; state holders in their chains are not cascaded "
                   "(no source gives per-owner percentages). Nokia, Radisys and Tech Mahindra hold no state stake of 5%+ in the sources read"),
         gov_dropped=[],
         core=V('Nokia', TRA_NOKIA,
                "Telecom Review Africa (26 Aug 2024): Nokia 'building a 5G mobile core network'; 'The 5G Non-Standalone (NSA) Core ... includes Nokia's "
                "Cloud Mobility Manager (CMM) and Cloud Mobile Gateway (CMG)'. NGIC release (3 Mar 2026): 'our core network partner Nokia'"),
         first_contract=ND("Nokia's RAN agreement was announced before the Aug 2024 core extension ('earlier announced'); the date of the first contract "
                           "was not found in the pages read (Nokia/NGIC agreement signed 27 May 2024 per a minister, allAfrica, not read: follow-up)"),
         vendor_operates=ND("Nokia's MantaRay is a network-management system ('comprehensively managed by Nokia's MantaRay'); no source read shows a "
                            "managed-services deal under which Nokia operates the network")),

    dict(region='Africa', country='South Africa', operator_name='Comsol', sample_status='main', sample_status_note='fixed-wireless only',
         name_note='Comsol (Pty) Ltd, wholesale 5G-Advanced standalone fixed wireless access network (C-band 3.7 GHz, 28 GHz)',
         network_model='wholesale', wholesale_network='not_applicable',
         network_model_note=("census row: wholesale 5G FWA network (Prof. Shen, 2026-12-09). Comsol release (Zawya, 20 Aug 2026): 'Comsol owns and operates the "
                             "network as an end-to-end wholesale product, while its partners control the customer relationship'; 'Comsol operates as a "
                             "wholesaler and does not compete with its consumer-facing partners'. Retailers: the release names none; billionaires.africa "
                             "(20 Aug 2026) says Afrihost 'has listed three Comsol products'. Per Part A (no retailers named by a source: none added) no "
                             "retail_on_wholesale row is added; Afrihost is reported for the coordinator"),
         parent_group=('independent', "Private shareholders (Convergence Partners, Platform Investment Partners, Wimsey Capital, Solcon Capital, founder-CEO via "
                                      "Mactavish Investments); no telecom group controls it; CEO said 'control had not changed' (billionaires.africa)"),
         share=ND('not applicable: Comsol is a wholesale network with no retail subscribers; no regulator share'),
         launch=V(2026, ITW_COMSOL,
                  "ITWeb (20 Aug 2026): 'The company expects its first consumer services to go live in September through internet service providers'; "
                  "billionaires.africa (20 Aug 2026): 'Afrihost has listed three Comsol products'. Network build began about six months earlier. "
                  "DISPUTED/open: the date a paying customer first used 5G is not confirmed (September 2026 expected; the 2022 spectrum licence and the "
                  "2026 build are not launches); year 2026 holds on either source. Census row's CHECK is not fully closed"),
         ran5=[R('ZTE', 'all', BA_COMSOL,
                 "billionaires.africa (20 Aug 2026): 'Comsol selected ZTE after a lengthy request-for-proposal process, on a turnkey basis covering both "
                 "the core and the radio infrastructure.' Coded 'all' on the turnkey wording for the single network; no other vendor named")],
         ran5_note='turnkey ZTE core and radio (billionaires.africa, 20 Aug 2026); standalone 5G-Advanced',
         ran4=[], ran4_note='Comsol runs a standalone 5G core with no 4G anchor (businessbagel/MyBroadband, 21 Aug 2026); no 4G RAN coded',
         gov=[],
         gov_note=("Owners named: Convergence Partners (Andile Ngcaba), Platform Investment Partners, Wimsey Capital (Otto family), Solcon Capital, "
                   "Mactavish Investments (CEO); Nedbank Private Equity exited. No government holder, board seat or state fund named; no percentages "
                   "published (CEO declined a shareholding breakdown). RMB arranged debt only. Nothing coded"),
         gov_dropped=[],
         core=V('ZTE', BA_COMSOL,
                "billionaires.africa (20 Aug 2026): ZTE 'on a turnkey basis covering both the core and the radio infrastructure'; ITWeb (20 Aug 2026): "
                "Comsol 'has built a standalone 5G core'. 5G-Advanced standalone core"),
         first_contract=ND("ZTE chosen 'after a lengthy request-for-proposal process'; no contract date in the pages read"),
         vendor_operates=ND("Comsol 'owns and operates the network'; no source shows ZTE operating it")),

    dict(region='Asia-Pacific', country='Australia', operator_name='NBN Co', sample_status='main', sample_status_note='fixed-wireless only',
         name_note='NBN Co Limited (nbn); wholesale broadband network, 5G only on its Fixed Wireless network (5G mmWave)',
         network_model='wholesale', wholesale_network='not_applicable',
         network_model_note=("census row: wholesale fixed-wireless network using 5G (Prof. Shen, 2026-12-09; kept wholesale with 'fixed-wireless only', Shen "
                             "2026-12-10). nbn (Mar 2025 statement): 'nbn and Ericsson have deployed 5G mmWave equipment to approximately 850 of the 2,300 "
                             "network sites within the nbn Fixed Wireless network'; retail phone and internet providers sell the service. No retail ISP "
                             "is added (Part A settled)"),
         parent_group=('independent', 'Wholly owned by the Commonwealth of Australia (state-owned Government Business Enterprise, NBN Co AR FY26 p.157); '
                                      'not a telecom group'),
         share=ND('not applicable: NBN Co is a wholesale network with no mobile subscribers; the regulators publish no mobile share for it'),
         launch=ND("no source read dates the first paying customer on 5G. nbn (Mar 2025): 'Approximately 10,000 premises across Australia are currently "
                   "actively using 5G mmWave'; the 1 Nov 2023 upgrade release (first 16,000 premises) and the 'Upgrades to nbn Fixed Wireless' page "
                   "(phases completed Jun, Oct, Dec 2024) do not say which premises are on 5G. Ericsson's 4G and mmWave 5G upgrade contract is "
                   "dated Dec 2022 (deployment, not launch). Follow-up search for the first 5G mmWave customer date"),
         ran5=[R('Ericsson', 'all', ITNEWS_NBN,
                 "iTnews (1 Dec 2022): Ericsson 'becomes \"the sole supplier of 4G and 5G radio access and microwave transport solutions\" to NBN Co'; "
                 "nbn (Mar 2025): 'nbn and Ericsson have deployed 5G mmWave equipment' (Nokia supplies the premises antennas, WNTD, not RAN)")],
         ran5_note='sole 4G and 5G radio supplier (Ericsson wording via iTnews, Dec 2022); Nokia supplies customer premises equipment only',
         ran4=[R('Ericsson', 'all', ITNEWS_NBN,
                 "iTnews (1 Dec 2022): 'the sole supplier of 4G and 5G radio access and microwave transport solutions'")],
         ran4_note='sole 4G and 5G radio supplier from the Dec 2022 contract extension; earlier microwave links used other vendors (iTnews)',
         gov=[G('Australia', 'Commonwealth of Australia', 'government_ministry', 100, 'NBN Co Limited', 'direct', '2026-06-30', NBN_AR26,
                "NBN Co Annual Report FY26 (year to 30 Jun 2026) p.157: 'wholly-owned by the Commonwealth of Australia as a Government Business "
                "Enterprise (GBE)'; p.202: 'The Company's ultimate parent entity and ultimate controlling entity is the Commonwealth of Australia'; "
                "p.127: 'All Non-Executive Directors of NBN Co are appointed by the Commonwealth of Australia through the Shareholder Ministers'",
                board_seat='yes')],
         gov_note='100% Commonwealth; Shareholder Ministers are the Ministers for Communications and for Finance (AR FY26 p.4)',
         gov_dropped=[],
         core=ND("no source read names the vendor of nbn's 5G core or NSA EPC for the Fixed Wireless network"),
         first_contract=V('2022-12-01', ITNEWS_NBN,
                          "iTnews (1 Dec 2022): Ericsson 'picked up the contract \"extension\" to make 4G and mmWave 5G upgrades to NBN Co's fixed wireless "
                          "network'. Nokia's 5G mmWave premises-antenna (CPE) selection was 18 Oct 2022 (Nokia release) but CPE is not network equipment; "
                          "the extension is a 5G upgrade of an existing Ericsson relationship (since 2011)"),
         vendor_operates=ND("no source read shows Ericsson operating the network")),
]
