"""Coder coding of second-half census batch census32 (Malaysia: DNB wholesale network and its retailers CelcomDigi, Maxis, unifi Mobile,
YTL Yes; 5 operators), coded on 2026-12-11 under Prof. Shen's schema (schema.py) and the Stage 3 brief (stage3_coding_brief.md).
The per-fact log is 5g_expansion/verify_2026-12-11_census32.csv (copies of pages read are in data/5g_direct/census32/).

Batch notes:
- DNB wholesale: share ND (no retail base); Ericsson 'all' (Ericsson: 'DNB's exclusive partnership', end-to-end 5G incl. core), core Ericsson, vendor_operates True.
  DNB gov: MOF Inc held 41.67% from May 2025 and has 'completely divested its 31.18% shareholding' (Light Reading 23 Oct 2026): no 5% holder now;
  the government 'special share' and the co-owners' state holders (Khazanah, EPF, Norway via CelcomDigi; EPF via YTL; PIF via Maxis) are not cascaded
  to DNB because no source gives per-owner percentages beyond 'equal'. parent_group independent (three equal owners).
- Retailers copy DNB's Ericsson RAN/core 'via DNB' (wholesale rule); first_contract/vendor_operates ND on retail rows.
- CelcomDigi share 40.3 = Digi 22.3 + Celcom 18.0, one MCMC IPR 2025 table (brief: computed within one regulator table). Maxis 31.4. unifi Mobile and
  Yes sit inside the 11.3% 'others/MVNOs': share ND, no subscriber count found.
- Launch years: CelcomDigi 2022 (Celcom 1 Nov 2022), Maxis 2023 (Aug), unifi Mobile 2022 (1 Nov, TM release), Yes 2021 (YTL AR: 'in 2021 became the first
  telco ... to offer 5G'; DISPUTED vs paid retail 26 May 2022).
- Not coded: KWAP (9.00% + 1.23% of TM; not in PENSION_FUNDS, source read states no founding law): question. ASB/PNB unit trusts as coded_batch3.
- Many pages were read through WebFetch extractions (Ericsson, TM, RCR, DNA, Light Reading block curl); PDFs of CelcomDigi, Maxis, YTL Power were read directly.
"""
from schema import G, ND, R, S, V, register

CODED_AT = '2026-12-11'
RETROFIT_AT = '2026-12-11'
MAXIS_5G_REL = 'https://www.maxis.com.my/en/about-maxis/newsroom/2023/august/maxis-launches-5g-plans-with-attractive-value-for-all/'

register(
    domains={
        'government': ['mcmc.gov.my'],
        'company': ['ytl.com', 'stc.com', 'celcomdigi.listedcompany.com', 'newsfile.moomoo.com', 'ericsson.com', 'axiata.com', 'telenor.com', 'maxis.com.my', 'celcomdigi.com', 'ytlcommunity.com', 'tm.com.my'],
        'news': ['rcrwireless.com', 'digitalnewsasia.com', 'lightreading.com', 'developingtelecoms.com', 'malaymail.com', 'thestar.com.my', 'theedgemalaysia.com'],
    },
)

ER_SEP21 = 'https://www.ericsson.com/en/press-releases/2021/9/ericsson-to-support-malaysias-digital-transformation-through-nationwide-5g-deployment'
ER_DEC21 = 'https://www.ericsson.com/en/press-releases/2/2021/12/digital-nasional-berhad-commences-5g-services-on-ericsson-network-in-malaysia'
ER_CASE24 = 'https://www.ericsson.com/en/cases/2024/digital-nasional-berhad-intent-based-operations'
DNA_JUL21 = 'https://digitalnewsasia.com/digital-economy/malaysias-digital-nasional-chooses-ericsson-nationwide-5g-deal'
LR_DNB_PRIVATE = 'https://www.lightreading.com/finance/dnb-goes-fully-private-as-malaysia-s-mof-divests-majority-stake'
DT_DNB_PRIV = 'https://developingtelecoms.com/telecom-business/operator-news/19910-dnb-heads-to-private-status-after-celcomdigi-and-maxis-buy-mof-shares.html'
CDB_AR25 = 'https://celcomdigi.listedcompany.com/newsroom/CelcomDigi_AR25_Bursa_Part2.pdf'
MAXIS_IAR = 'https://newsfile.moomoo.com/public/NN-PersistNoticeAttachment/7781/20260416/MYX/MYX_3655363_250289.pdf'
TM_STRUCT = 'https://www.tm.com.my/corporate/structure'
YTL_AR25 = 'https://www.ytl.com/wp-content/uploads/ytles/sites/2/files/annual-report/YTL_Power_AR_2025.pdf'
AXIATA_GAFS25 = 'https://www.axiata.com/2025IAR/documents/Axiata-Governance-and-Audited-Financial-Statements-2025.pdf'
AXIATA_OV25 = 'https://www.axiata.com/2025IAR/documents/Axiata-Integrated-Annual-Report-2025-Overview.pdf'
TELENOR_SHARE = 'https://www.telenor.com/who-we-are/corporate-governance/telenors-share-and-shareholders/'
CDB_AXIATA_CHAIN = ('Axiata Group Berhad holds 33.10% of CelcomDigi Berhad (Axiata GAFS 2025 PDF p.200; CelcomDigi IAR 2025: 33.100% at 13 Mar 2026); '
                    'Khazanah 36.69% and EPF 19.36% of Axiata at 31 Mar 2026, as coded_batch3')
CDB_TELENOR_CHAIN = ('Telenor ASA -> Telenor Mobile Holding AS -> Telenor Asia Holdings AS -> Telenor South East Asia Investment Pte Ltd -> Telenor Malaysia '
                     'Investments Pte Ltd, 33.100% of CelcomDigi (CelcomDigi IAR 2025 p.161); Norwegian state 53.97% of Telenor ASA, as coded_batch_core3')
MAXIS_CHAIN = ('Saudi Telecom Company -> STC Asia Telecom Holding Ltd -> STC Malaysia Holding Ltd, 25% of Binariang GSM Sdn Bhd (BGSM), which holds 62.22% of Maxis '
               'through BGSM Equity Holdings (Maxis IAR 2025 p.211-213, 6 Mar 2026); PIF 62% of Saudi Telecom, as census06')
MCMC25 = 'https://www.mcmc.gov.my/skmmgovmy/media/General/pdf2/IPR-031226.pdf'

DNB = 'Malaysia|DNB'


def retail(network_note):
    return dict(network_model='retail_on_wholesale', wholesale_network='DNB', network_model_note=network_note)


OPERATORS = [
    dict(region='Asia-Pacific', country='Malaysia', operator_name='DNB',
         name_note='Digital Nasional Berhad (single wholesale 5G network; retailers CelcomDigi, Maxis, unifi Mobile/TM, YTL Yes; U Mobile sold on it Nov 2022-2025)',
         network_model='wholesale', wholesale_network='not_applicable',
         network_model_note=("census row: wholesale 5G network (Prof. Shen, 2026-12-09). Ericsson release (28 Sep 2021): DNB's 'exclusive partnership with "
                             "Ericsson'; the Dec 2021 release says Ericsson will run 'the single wholesale network'. The retailers' RAN and core are "
                             "this row's vendor rows"),
         parent_group=('independent', 'Owned equally by CelcomDigi, Maxis and YTL Communications since MOF Inc exited (Light Reading, 23 Oct 2026: they '
                                      '"now hold equal ownership"); no single telecom group controls it'),
         share=ND('not applicable: DNB is a wholesale network with no retail subscribers; MCMC IPR 2025 lists no DNB share'),
         launch=V(2021, ER_DEC21,
                  "Ericsson release (17 Dec 2021): 5G 'will be available in parts of Putrajaya, Cyberjaya and Kuala Lumpur in December 2021' "
                  "(WebFetch extraction). DNB's first retail customers came with the operators' access agreements in 2022; the network's commercial "
                  "launch is the rule's year. GSA/census row also give Dec 2021"),
         ran5=[R('Ericsson', 'all', ER_SEP21,
                 "Ericsson release (28 Sep 2021): 'DNB's exclusive partnership with Ericsson'; Ericsson to 'provide end-to-end 5G, comprising core, "
                 "radio access (RAN) and transport' under a 10-year partnership (WebFetch extraction); no 'sole' wording. Digital News Asia (1 Jul 2021): "
                 "DNB 'has chosen Ericsson (M) Sdn Bhd to deploy Malaysia's nationwide fifth generation (5G) network'. Coded 'all' on 'exclusive' "
                 "for the single national network")],
         ran5_note='single national network built by Ericsson (Ericsson Radio System products, Dec 2021 release)',
         ran4=[], ran4_note='DNB is a 5G-only network; no 4G RAN',
         gov=[],
         gov_note=("MOF Inc (Minister of Finance Incorporated) held 41.67% of DNB from May 2025 (Developing Telecoms, 9 Mar 2026) and has "
                   "'completely divested its 31.18% shareholding' (Light Reading, 23 Oct 2026): CelcomDigi, Maxis and YTL Communications 'now hold "
                   "equal ownership'; 'the government keeps a special share' (Light Reading), whose terms and any board seat are not stated, so "
                   "not coded (question). Latest filing wins: no 5% government holder remains. Khazanah/EPF (via Axiata in CelcomDigi) and "
                   "other state holders in the three owners' chains are not cascaded to DNB: no source states DNB's per-owner percentages "
                   "(question)"),
         gov_dropped=[],
         core=V('Ericsson', ER_DEC21,
                "Ericsson release (17 Dec 2021): 'cloud-native 5G Core' in Ericsson's scope; Ericsson Sep 2021 release: end-to-end 5G 'comprising "
                "core' (WebFetch extractions). Ericsson case (27 Feb 2024): DNB built a 'multi-operator core network' for six service providers"),
         first_contract=V('2021-07-01', DNA_JUL21,
                          "Digital News Asia (1 Jul 2021): DNB 'has chosen Ericsson (M) Sdn Bhd to deploy Malaysia's nationwide fifth generation (5G) "
                          "network', 'design and build ... at a total cost of US$2.6bil (RM11 bil)'. This is the selection announcement; no source read "
                          "gives the contract signing date (Ericsson's Mar 2022 statement refers to DNB's 8 Jul 2021 release, not read)"),
         vendor_operates=V(True, ER_DEC21,
                           "Ericsson release (17 Dec 2021): Ericsson will run 'the single wholesale network' through its Operations Engine managed "
                           "services; Ericsson case (27 Feb 2024) shows the managed-services environment (EOE) in operation at DNB")),

    dict(region='Asia-Pacific', country='Malaysia', operator_name='CelcomDigi',
         name_note='CelcomDigi Berhad (Celcom Axiata + Digi merger, 1 Dec 2022); sells 5G on DNB',
         **retail("census row: retail_on_wholesale on DNB (wholesale rule, Prof. Shen 2026-12-09). Celcom Networks and Digi signed 10-year DNB access "
                  "agreements on 30 Oct 2022 (Malay Mail 31 Oct 2022: Digi 'would subscribe to DNB's 5G wholesale network for a period of 10 years')"),
         parent_group=('Axiata / Telenor (joint venture)', 'Axiata Group Berhad and Telenor Malaysia Investments Pte Ltd each hold 33.100% of CelcomDigi, '
                       'neither a majority (CelcomDigi IAR 2025 register of substantial shareholders, 13 Mar 2026). Shen 2026-12-10 rule (b)'),
         share=V(40.3, MCMC25,
                 "MCMC IPR 2025 Figure 3.13 text (PDF p.64, data/5g_direct/census17): 'Digi at 22.3% and Celcom at 18.0%' of 49.79 million mobile "
                 "cellular subscriptions in 2025; the report still lists the two brands separately ('As the integration between Celcom and Digi approached "
                 "completion'). 40.3% = 22.3 + 18.0 from the one regulator table (computed within one table, brief rule); no count published per brand",
                 2025),
         share_source='regulator',
         launch=V(2022, 'https://www.thestar.com.my/tech/tech-news/2022/11/01/celcom-waiving-5g-access-fee-for-users-until-dec-31',
                  "Celcom (via The Star, 1 Nov 2022 and Malay Mail, 31 Oct 2022): customers with 5G devices on selected postpaid and prepaid plans 'would "
                  "automatically be able to access 5G network services within 5G coverage areas starting November 1, 2022' (WebFetch extractions; "
                  "access fee waived to 31 Dec). Digi's own start date not stated; the merged CelcomDigi dates from 1 Dec 2022. Census row dates the "
                  "access Oct 2022"),
         ran5=[R('Ericsson', 'all', ER_SEP21, 'via DNB (row Malaysia|DNB): the retailer rides DNB\'s single Ericsson network')],
         ran5_note='via DNB; the 5G network is DNB\'s, coded once on the wholesale row',
         ran4=[], ran4_note="CelcomDigi's own 4G RAN vendors not collected in this batch (follow-up)",
         gov=[G('Malaysia', 'Khazanah Nasional Berhad', 'sovereign_wealth_fund', 36.69, 'Axiata Group Berhad', 'via_parent', '2026-03-31', AXIATA_OV25,
                "Same figure, date and source as coded_batch3 (Dialog) and census17 (Smart): Axiata calls Khazanah 'the sovereign wealth fund of the "
                "Government of Malaysia'. CelcomDigi IAR 2025 (p.161) also lists Khazanah with a deemed 33.100% interest 'through its associate, Axiata "
                "Group Berhad' (verified, 13 Mar 2026). Axiata's 33.10% of CelcomDigi: Axiata GAFS 2025 PDF p.200 (verified)",
                link_url=AXIATA_GAFS25, parent_pct=33.1, chain=CDB_AXIATA_CHAIN),
              G('Malaysia', 'Employees Provident Fund Board (EPF)', 'pension_fund', 19.36, 'Axiata Group Berhad', 'via_parent', '2026-03-31', AXIATA_OV25,
                "Same figure, date and source as coded_batch3 (Dialog) and census17 (Smart); an EPF representative director sits on Axiata's board. Not "
                "re-read here", parent_pct=33.1, chain=CDB_AXIATA_CHAIN, board_seat='yes'),
              G('Malaysia', 'Employees Provident Fund Board (EPF)', 'pension_fund', 10.744, 'CelcomDigi Berhad', 'direct', '2026-03-13', CDB_AR25,
                "CelcomDigi IAR 2025 (PDF p.161), register of substantial shareholders at 13 Mar 2026: EPF 1,260,401,290 shares, 10.744% direct (verified). "
                "Pension rule: EPF Act 1991 (Act 452) per schema.PENSION_FUNDS"),
              G('Norway', 'Government of Norway', 'government_ministry', 53.97, 'Telenor ASA', 'via_parent', '2026-02-27', TELENOR_SHARE,
                "Same figure, date and source as coded_batch_core3 (Telenor ASA): the Norwegian state's holding is managed by the Ministry of Trade, "
                "Industry and Fisheries. Telenor's 33.100% of CelcomDigi: CelcomDigi IAR 2025 p.161, Telenor ASA deemed interest through Telenor "
                "Malaysia Investments Pte Ltd (verified)",
                parent_pct=33.1, chain=CDB_TELENOR_CHAIN)],
         gov_note=("Latest register is CelcomDigi's at 13 Mar 2026. AmanahRaya Trustees - Amanah Saham Bumiputera 5.045% (a unit trust run by PNB) is not "
                   "coded, as coded_batch3 (PNB treated as a unit-trust manager). KWAP 3.032% and Lembaga Tabung Haji 0.866% are below 5%. DNB co-ownership "
                   "(one third) is not a holder of CelcomDigi"),
         gov_dropped=['Kumpulan Wang Persaraan (Diperbadankan) (KWAP) 3.032% of CelcomDigi (2026-03-13, largest-30 list)',
                      'Lembaga Tabung Haji 0.866% of CelcomDigi (2026-03-13, largest-30 list)'],
         core=V('Ericsson', ER_DEC21, "via DNB (row Malaysia|DNB): DNB's cloud-native 5G Core"),
         first_contract=ND("the network's vendor contract is DNB's (row Malaysia|DNB), not the retailer's"),
         vendor_operates=ND("network operated for DNB (row Malaysia|DNB); not a retailer fact")),
    dict(region='Asia-Pacific', country='Malaysia', operator_name='Maxis',
         name_note='Maxis Berhad (access agreement held by Maxis Broadband Sdn Bhd); sells 5G on DNB',
         **retail("census row: retail_on_wholesale on DNB. RCR Wireless (17 Aug 2023): Maxis 'launching 5G for end-users via the network operated by' "
                  "Digital Nasional Berhad (WebFetch extraction), prepaid and postpaid; last of the main operators to sign (Aug 2023)"),
         parent_group=('independent', 'Binariang GSM (BGSM) holds 62.22% of Maxis: Usaha Tegas 37%, Harapan Nusantara (trusts) 30%, STC Malaysia Holding 25% '
                       '(Maxis IAR 2025 p.211-213); no single telecom group controls it (stc 25% is a minority)'),
         share=V(31.4, MCMC25,
                 "MCMC IPR 2025 PDF p.64: 'Maxis maintained the largest subscription market share in 2025 at 31.4%' (verified; mobile cellular "
                 "subscriptions 49.79 million)", 2025),
         share_source='regulator',
         launch=V(2023, MAXIS_5G_REL,
                  "Maxis own release (14 Aug 2023, 'Maxis launches 5G plans with attractive value for all'): the new 5G plans 'will go live tomorrow, "
                  "15 August 2023' (WebFetch extraction; follow-up fuB 2026-12-11). Earlier source kept as corroboration: RCR Wireless (17 Aug 2023): "
                  "Maxis 'launching 5G for end-users via the network operated by' DNB, plans for prepaid and postpaid users. Launch date 15 Aug 2023"),
         ran5=[R('Ericsson', 'all', ER_SEP21, "via DNB (row Malaysia|DNB)")],
         ran5_note='via DNB',
         ran4=[], ran4_note="Maxis's own 4G RAN vendors not collected in this batch (follow-up)",
         gov=[G('Saudi Arabia', 'Saudi Telecom Company (stc)', 'state_owned_company', 25.0, 'Binariang GSM Sdn. Bhd.', 'via_parent', '2026-03-06', MAXIS_IAR,
                "Maxis IAR 2025 p.211-213 (register at 6 Mar 2026): STC Malaysia Holding Ltd holds 25% of BGSM (note 10), 100% owned by STC Asia Telecom "
                "Holding, 100% owned by Saudi Telecom; 'PIF's deemed interest ... arises by virtue of PIF's controlling interest in Saudi Telecom' "
                "(note 13) (verified). Treated as the stc state-owned-company rows of census06 (PIF 62% of stc, stc AR 2025)",
                parent_pct=62.22, chain=MAXIS_CHAIN, owner_body="Public Investment Fund (controlling interest in Saudi Telecom; Maxis IAR 2025 note 13)",
                owner_body_url=MAXIS_IAR),
              G('Malaysia', 'Employees Provident Fund Board (EPF)', 'pension_fund', 13.15, 'Maxis Berhad', 'direct', '2026-03-06', MAXIS_IAR,
                "Maxis IAR 2025 p.211: EPF 1,030,549,539 shares, 13.15% direct, plus 0.34% deemed through nominees (verified). Pension rule: EPF Act 1991")],
         gov_note=("AmanahRaya Trustees - Amanah Saham Bumiputera 8.03% (PNB unit trust) not coded, as coded_batch3. Khazanah is not a Maxis holder. "
                   "Harapan Nusantara's 30% of BGSM is held on discretionary trusts for Bumiputera objects (private, not coded). stc's own other holders "
                   "(PIF) are as census06"),
         gov_dropped=['Kumpulan Wang Persaraan (Diperbadankan) (KWAP) 1.13% of Maxis (2026-03-06, largest-30 list)',
                      'Lembaga Tabung Haji 0.75% of Maxis (2026-03-06, largest-30 list)'],
         core=V('Ericsson', ER_DEC21, "via DNB (row Malaysia|DNB)"),
         first_contract=ND("the network's vendor contract is DNB's (row Malaysia|DNB)"),
         vendor_operates=ND("network operated for DNB (row Malaysia|DNB); not a retailer fact")),
    dict(region='Asia-Pacific', country='Malaysia', operator_name='unifi Mobile',
         name_note='Telekom Malaysia Berhad (unifi Mobile brand); sells 5G on DNB',
         **retail("census row: retail_on_wholesale on DNB (TM). TM release (1 Nov 2022): 'TM launched the first phase of its 5G services today' after 'the "
                  "signing of DNB's Access Agreement on 30 October 2022' (WebFetch extraction)"),
         parent_group=('independent', 'Telekom Malaysia Berhad: EPF 23.98%, Khazanah 20.10%, KWAP 9.00% (TM register); no controlling holder or telecom group'),
         share=ND("MCMC IPR 2025 lists Maxis, Digi, Celcom, U Mobile and 'other service providers, including MVNOs' at 11.3% together; unifi Mobile is "
                  "not split out. No company share found"),
         launch=V(2022, 'https://www.tm.com.my/news/tm-5g-launch-mobile-business',
                  "TM release (1 Nov 2022): 'TM launched the first phase of its 5G services today': 'unlimited 5G data to existing Unifi Mobile Postpaid "
                  "customers, as well as new Postpaid and Prepaid customers' (WebFetch extraction). Digital News Asia (15 Dec 2021) names TM/Unifi Mobile "
                  "among the first two operators offered DNB 5G access, but TM's own release dates its customer launch to 1 Nov 2022 (the 2021 access "
                  "was DNB's free wholesale pilot)"),
         ran5=[R('Ericsson', 'all', ER_SEP21, "via DNB (row Malaysia|DNB)")],
         ran5_note='via DNB',
         ran4=[], ran4_note="TM's own 4G RAN vendors not collected in this batch (follow-up)",
         gov=[G('Malaysia', 'Khazanah Nasional Berhad', 'sovereign_wealth_fund', 20.10, 'Telekom Malaysia Berhad', 'direct', '2026-11-30', TM_STRUCT,
                "TM corporate structure page: substantial shareholder Khazanah 771,347,766 shares, 20.10% direct (WebFetch extraction; page dated "
                "'as of 30 November 2026'). Khazanah is 'the sovereign wealth fund of the Government of Malaysia' (Axiata GAFS 2025)",
                link_url=AXIATA_GAFS25),
              G('Malaysia', 'Employees Provident Fund Board (EPF)', 'pension_fund', 23.98, 'Telekom Malaysia Berhad', 'direct', '2026-11-30', TM_STRUCT,
                "TM corporate structure page: EPF 920,252,657 shares, 23.98% direct (WebFetch extraction). Pension rule: EPF Act 1991")],
         gov_note=("KWAP (Kumpulan Wang Persaraan (Diperbadankan)) holds 9.00% direct + 1.23% indirect of TM (same page) but is NOT coded: it is not in "
                   "schema.PENSION_FUNDS and the KWAP page read states no founding law or board rule, so the pension rule needs a decision (question)"),
         gov_dropped=[],
         core=V('Ericsson', ER_DEC21, "via DNB (row Malaysia|DNB)"),
         first_contract=ND("the network's vendor contract is DNB's (row Malaysia|DNB)"),
         vendor_operates=ND("network operated for DNB (row Malaysia|DNB); not a retailer fact")),
    dict(region='Asia-Pacific', country='Malaysia', operator_name='YTL Yes',
         name_note='YTL Communications Sdn Bhd (Yes brand), 60% YTL Power International; sells 5G on DNB',
         **retail("census row: retail_on_wholesale on DNB. DNB's CEO (Developing/Digital News Asia, 15 Dec 2021): TM and YTL Communications were 'our very "
                  "first customers of the 5G network in Malaysia'"),
         parent_group=('independent', 'YTL Power International owns 60% of YTL Communications (YTL Power AR 2025); YTL Corporation controls YTL Power; family '
                       'conglomerate whose telecom business is Malaysia-only, not a telecom group'),
         share=ND("MCMC IPR 2025 lists Yes only inside 'other service providers, including MVNOs' (11.3% together); no company share found"),
         launch=V(2021, YTL_AR25,
                  "YTL Power AR 2025 (PDF p.96): YTL Communications 'in 2021, became the first telco in Malaysia to offer 5G services' (verified). Digital "
                  "News Asia (27 May 2022, Yes statement): 'the nation's first telco to offer 5G five months ago'. DISPUTED: 5G plans were paid retail from "
                  "26 May 2022 ('5G for All'), when DNB's free wholesale access was ending; GSA/census row give May 2022 for the sharing date (question)"),
         ran5=[R('Ericsson', 'all', ER_SEP21, "via DNB (row Malaysia|DNB)")],
         ran5_note='via DNB',
         ran4=[], ran4_note="Yes's own 4G RAN vendors not collected in this batch (follow-up)",
         gov=[G('Malaysia', 'Employees Provident Fund Board (EPF)', 'pension_fund', 10.0, 'YTL Power International Berhad', 'via_parent', '2025-09-22', YTL_AR25,
                "YTL Power AR 2025 (PDF p.132), register of substantial shareholders at 22 Sep 2025: EPF 858,555,980 shares, 10.00% direct (verified). YTL "
                "Power owns 60% of YTL Communications (PDF p.4, p.243: non-controlling 40%). Pension rule: EPF Act 1991",
                parent_pct=60.0, chain='YTL Power International Berhad -> YTL Communications Sdn Bhd 60% (YTL Power AR 2025)')],
         gov_note=("YTL Corporation Berhad (46.33% direct + 6.13% indirect of YTL Power) is the controller; its own state holders (e.g. EPF) were not read "
                   "(follow-up). The 40% non-controlling holder of YTL Communications is not named in the pages read. Via DNB, YTL Power also co-owns DNB"),
         gov_dropped=[],
         core=V('Ericsson', ER_DEC21, "via DNB (row Malaysia|DNB)"),
         first_contract=ND("the network's vendor contract is DNB's (row Malaysia|DNB)"),
         vendor_operates=ND("network operated for DNB (row Malaysia|DNB); not a retailer fact")),
]
