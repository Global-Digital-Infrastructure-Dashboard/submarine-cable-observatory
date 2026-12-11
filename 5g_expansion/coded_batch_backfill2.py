"""Coder coding of the four-operator-limit backfill (batch backfill2): Belgium DIGI; United States C Spire, Cellcom, GCI, Nex-Tech;
Bangladesh Teletalk; Sri Lanka Hutch (7 'check' rows), coded 2026-12-11 under Prof. Shen's schema and the Stage 3 brief. Values come only
from pages read at coding time (WebFetch extractions; not all pages were saved, see the verify rows). Log: verify_2026-12-11_backfill2.csv.

Inclusion rule applied to each: own radio network + paid 5G (business/FWA counts) sold by 31 Dec 2026, with a dated source for the first
paid offer. Coded (4): DIGI Belgium, C Spire, Cellcom, GCI. Not added (3, CHECKED_NOT_ADDED): Nex-Tech, Teletalk, Hutch.

Batch notes:
- DIGI Belgium qualifies on FWA only: 'DIGI's own 4G/5G network' carries '5G Home Internet' (EUR 7/month, FWA, 100/10 Mbps), announced
  21 Jan 2026 (DIGI release; ITdaily and Telecompaper the same day): 'only possible at addresses where there is sufficient 5G coverage'. BIPT
  (Brussels Times, 11 May 2026) puts DIGI's own 5G coverage at 34.4% of the population (Jan 2026). Outside its own sites DIGI customers
  roam on Proximus (own sites with national roaming for the rest = own_network, U Mobile precedent, coded_batch_census17). Whether DIGI's
  mobile plans carry 5G on its own sites is not stated on any page read, so launch = 2026 from the FWA offer and the note says
  fixed-wireless only (conservative; if a source shows a mobile 5G offer earlier, the year may move to 2025). Brussels Times (11 Dec 2024)
  says the first 5G antennas were expected in early 2025, a plan, not a launch. Share ND: no regulator figure read (the Citymesh Mobile row
  records BIPT's '0-5% of active SIMs' for DIGI, which is a range). subs 62,000 = Brussels Times (14 Aug 2025) citing the parent: 'approximately
  62,000 customers at the end of June', mobile only. Vendors/core ND: Citymesh's Nokia core is the Citymesh row's evidence, not read here.
  Ownership: Digi Romania 51% / Citymesh 49% (core4 name_note); parent_group 'Digi' as the Citymesh Mobile row. No state holder found.
- GCI (Alaska): first 5G cells turned up in Anchorage on 17 Apr 2020 'in partnership with industry leader Ericsson' (GCI release 20 Apr
  2020, Light Reading same day: the article names no equipment supplied, so Ericsson is coded not_disclosed). Share ND: the Florida PSC
  table used for the five core US rows lists none of the small carriers and no other regulator share was found. subs 207,000 = consumer
  wireless lines in service at 30 Jun 2025 (GCI Liberty Q2 2025 release; consumer only, so not the whole base). GCI Liberty, Inc. was
  spun off from Liberty Broadband on 14 Jul 2025 (same release) and is a listed company: parent_group independent. Not read: its holders.
- Cellcom (Nsight, Wisconsin): 5G launched in parts of Brown, Shawano and Langlade counties, RCR Wireless 9 Feb 2022; Light Reading
  16 Feb 2022: 'Cellcom is currently using Ericsson's 5G radios and control software, and Cisco's non-standalone packet core' (core Cisco, NSA
  EPC used for 5G; RAN Ericsson, share not stated). 'The Riordan family has held a majority interest in Nsight since 1923': independent.
- C Spire (Mississippi): release 23 Oct 2020 'today began rolling out' 5G (Brookhaven, Columbus; compatible smartphone). Light Reading 11 Nov
  2020: 'using Nokia equipment to deploy 5G across its PCS, 700MHz and 600MHz spectrum bands', NSA; no core vendor named. C Spire claimed a
  proprietary-equipment '5G' FWA service in 2018 (search pointer only, not read; not 3GPP 5G, not used for the launch year).
  parent_group not_yet_collected (no page read states who controls the private company).
- US share method: the five core rows take shares from the Florida PSC 2025 report; it has no row for these four, so share ND and subs
  where a source gave one.
- Nex-Tech: not added (see CHECKED_NOT_ADDED).
"""
from schema import G, ND, R, S, V, register

CODED_AT = '2026-12-11'
RETROFIT_AT = '2026-12-11'   # parent_group resolution (parentA)

register(
    domains={
        'company': ['digi-belgium.be', 'gci.com', 'cspire.com', 'nex-techwireless.com', 'cloudfront.net'],
        'news': ['fierce-network.com', 'rcrwireless.com', 'brusselstimes.com', 'itdaily.com', 'thefinancialexpress.com.bd'],
    },
)

US_REGION = 'North America (outside six regions)'

CHECKED_NOT_ADDED = {
    'United States|Nex-Tech': (
        "own network (Ericsson RAN/5G core) and the operator's own page nex-techwireless.com/5g says 'Nex-Tech Wireless offers 5G in some areas' "
        "('5G service only available in certain markets, with capable devices, and eligible plans'), but no dated source shows when paying "
        "customers first got 5G: Ericsson 7 Dec 2021 is a partnership 'to commercially launch' (future tense, not confirmed live), Light Reading "
        "10 Sep 2019 and 5GRadar (May 2020) are plans, Ericsson 14 Sep 2026 gives no launch date. Follow-up: Nex-Tech's own news or a "
        "Kansas trade-press item for the first 5G towns"),
    'Bangladesh|Teletalk': (
        "no paid 5G offer shown: Financial Express (12 Dec 2021): Teletalk 'launched the service at six sites on a trial basis' (Secretariat, "
        "PM's Office, etc.; no pricing or paying users); TheFastMode (3 Jan 2022) calls it 'the first commercial 5G network in Bangladesh' but "
        "describes the same six government sites with no pricing or customers. A BSS News special story (Jun 2026, 403 to our fetch, "
        "seen only as a search snippet) quotes the minister: 'pilot 5G services at four sites for a limited number of users'. Dhaka Tribune "
        "(403) was reported to say the 2021 launch was a demonstration with no commercial rollout. Treated as trial/pilot"),
    'Sri Lanka|Hutch': (
        "no source shows a 5G launch: Hutch's only 5G items are a March 2021 trial with ZTE (Sunday Times / Daily FT, 21 Mar 2021, not read) and a "
        "Jun 2026 industry blog (Operator Watch, not cited as a source) saying it 'has yet to move to large-scale commercial 5G deployment'; "
        "Developing Telecoms (19 Dec 2025, cited on the SLT-Mobitel row) names only Dialog Axiata and SLT-Mobitel as launching 5G. No December "
        "2026 launch found by search. Follow-up: hutch.lk or TRCSL notice if one appears before 31 Dec 2026"),
}

FP = {}
DIGI_REL = 'https://www.digi-belgium.be/en/news/digi-will-not-increase-the-prices-in-2026'
ITD = 'https://itdaily.com/news/network/digi-5g-home-internet/'
BT_BIPT = 'https://www.brusselstimes.com/belgium/2118372/5g-covers-over-90-of-households-in-belgium-but-quality-is-still-lacking-in-certain-places'
BT_SUBS = 'https://www.brusselstimes.com/1703070/digi-adds-only-9000-customers-in-three-months'
GCI_REL = 'https://news.gci.com/news-releases/gci-launches-alaskas-1st-5g'
GCI_LR = 'https://www.lightreading.com/5g/gci-cuts-ribbon-on-alaska-s-first-5g-service'
GCI_Q2 = 'https://d1io3yog0oux5.cloudfront.net/_9635d31729e32f5aceeee260652d3615/libertybroadband/news/2025-08-07_GCI_Liberty_Reports_Second_Quarter_2025_Financial__339.pdf'
CELL_RCR = 'https://www.rcrwireless.com/20220209/featured/cellcom-launches-5g-network-in-northeastern-wisconsin'
CELL_LR = 'https://www.lightreading.com/5g/from-the-invention-of-the-telephone-to-5g-nsight-perseveres'
CS_PR = 'https://www.prnewswire.com/news-releases/c-spire-begins-rollout-of-next-generation-5g-service-in-mississippi-301158950.html'
CS_LR = 'https://www.lightreading.com/optical-networking/c-spire-opens-up-about-its-5g-rollout'

ND_OPERATES = ND('no source read states that an equipment vendor operates or manages the mobile network')
ND_SHARE_US = ("no regulator share: the Florida PSC 2025 table used for the core US rows lists only Verizon, AT&T, T-Mobile, DISH and "
               "UScellular, and no other regulator figure was found")


def own_network(note):
    return dict(network_model='own_network', wholesale_network='not_applicable', network_model_note=note)


OPERATORS = [
    dict(region='Western Europe', country='Belgium', operator_name='DIGI',
         name_note='DIGI Belgium (Digi Communications Belgium: Digi Romania 51%, Citymesh 49%, per the Citymesh Mobile row, coded_batch_core4)',
         sample_status_note='fixed-wireless only',
         **own_network("DIGI release (21 Jan 2026): '5G Home Internet' runs over 'DIGI's own 4G/5G network'; national roaming on Proximus outside its "
                       "own sites (own_network, U Mobile precedent, coded_batch_census17)"),
         parent_group=('Digi', 'Digi Communications N.V. group (Digi Romania 51% / Citymesh 49% of DIGI Belgium, as the Citymesh Mobile row)'),
         share=ND('no regulator share read; BIPT gives DIGI only a 0-5% range of active SIMs (Citymesh Mobile row, a range is ND)'),
         subs=V(62000, BT_SUBS, "Brussels Times (14 Aug 2025): the parent says DIGI Belgium 'had approximately 62,000 customers at the end of June' "
                                "(2025); counts mobile customers only (company-reported)", '2025-06'),
         launch=V(2026, DIGI_REL,
                  "DIGI release (21 Jan 2026): the new '5G Home Internet' service 'runs over DIGI's own 4G/5G network'; ITdaily (21 Jan 2026): "
                  "'Digi is launching a 5G home internet subscription' at EUR 7/month plus EUR 40 installation, FWA, 'only possible at addresses "
                  "where there is sufficient 5G coverage'. Mobile 5G on DIGI's own sites is not stated on any page read, so fixed-wireless only"),
         ran5=[], ran5_note='no 5G RAN vendor named on any page read for DIGI Belgium',
         ran4=[], ran4_note='no 4G RAN vendor named on any page read',
         gov=[], gov_dropped=[], gov_note='Digi Communications N.V. and Citymesh are private; no state holder found (not searched in depth)',
         core=ND('no 5G core vendor named on any page read for DIGI (the Citymesh Mobile row codes Nokia Core SaaS; not re-read here)'),
         first_contract=ND('no vendor contract date found'), vendor_operates=ND_OPERATES),
    dict(region='North America (outside six regions)', country='United States', operator_name='C Spire',
         name_note='Cellular South Inc. (C Spire), Mississippi',
         **own_network('census row: own_network'),
         parent_group=('independent', "C Spire press release (Suzy Hays appointment): 'C Spire is a privately held national advanced technology company'; Telapex, Inc. is the holding company; no telecom group owns it (parentA 2026-12-11)"),
         share=ND(ND_SHARE_US), subs=ND('no C Spire subscriber count read'),
         launch=V(2020, CS_PR, "C Spire release (23 Oct 2020, Ridgeland): 'today began rolling out' 5G service in the first Mississippi markets, "
                               "Brookhaven and Columbus; 'requires a compatible smartphone'. Mobile 5G; the 2018 proprietary FWA claim is not coded"),
         ran5=[R('Nokia', 'not_disclosed', CS_LR, "Light Reading (11 Nov 2020): C Spire 'is using Nokia equipment to deploy 5G across its PCS, "
                                                  "700MHz and 600MHz spectrum bands'; no share wording")],
         ran4=[], ran4_note='no 4G RAN vendor named on any page read',
         gov=[], gov_dropped=[], gov_note='no state holder found (ownership not read)',
         core=ND('Light Reading (11 Nov 2020) says initial 5G is NSA and names no core vendor'),
         first_contract=ND('no vendor contract date found'), vendor_operates=ND_OPERATES),
    dict(region='North America (outside six regions)', country='United States', operator_name='Cellcom',
         name_note='Cellcom, wireless brand of Nsight (Wisconsin)',
         **own_network('census row: own_network'),
         parent_group=('independent', "Light Reading (16 Feb 2022): 'The Riordan family has held a majority interest in Nsight since 1923'; family-controlled, not a telecom group"),
         share=ND(ND_SHARE_US), subs=ND('no Cellcom subscriber count read'),
         launch=V(2022, CELL_RCR, "RCR Wireless (9 Feb 2022): Cellcom 'launches 5G network' covering customers in parts of Brown, Shawano and Langlade "
                                  "counties, Wisconsin; Light Reading (16 Feb 2022): 'Last week Riordan brought Cellcom into the 5G era'"),
         ran5=[R('Ericsson', 'not_disclosed', CELL_LR, "Light Reading (16 Feb 2022): 'Cellcom is currently using Ericsson's 5G radios and control "
                                                       "software, and Cisco's non-standalone packet core'; no share wording")],
         ran4=[], ran4_note='no 4G RAN vendor named on any page read',
         gov=[], gov_dropped=[], gov_note='privately held (Riordan family majority); no state holder found',
         core=V('Cisco', CELL_LR, "Light Reading (16 Feb 2022): 'Cisco's non-standalone packet core' (NSA EPC used for 5G)"),
         first_contract=ND('no vendor contract date found'), vendor_operates=ND_OPERATES),
    dict(region='North America (outside six regions)', country='United States', operator_name='GCI',
         name_note='GCI, LLC (Alaska), subsidiary of GCI Liberty, Inc.',
         **own_network('census row: own_network'),
         parent_group=('independent', 'GCI Liberty, Inc. is a listed company spun off from Liberty Broadband on 14 Jul 2025 (GCI Liberty Q2 2025 release); not a telecom group'),
         share=ND(ND_SHARE_US),
         subs=V(207000, GCI_Q2, "GCI Liberty Q2 2025 release (7 Aug 2025): 'consumer wireless lines in service grew 1% to 207,000' (consumer lines only, "
                                "so not the whole base)", '2025-06-30'),
         launch=V(2020, GCI_REL, "GCI release (20 Apr 2020): 'In partnership with industry leader Ericsson, GCI turned up its first 5G cell sites in "
                                 "Anchorage on April 17' (2020); Light Reading same day"),
         ran5=[R('Ericsson', 'not_disclosed', GCI_LR, "Light Reading (20 Apr 2020): 'In partnership with industry leader Ericsson, GCI turned up its "
                                                      "first 5G cell sites'; the article does not say which equipment Ericsson supplied")],
         ran4=[], ran4_note='no 4G RAN vendor named on any page read',
         gov=[], gov_dropped=[], gov_note='no state holder found (GCI Liberty holders not read)',
         core=ND('Light Reading (20 Apr 2020): GCI says it upgraded its wireless core; no vendor named'),
         first_contract=ND('no vendor contract date found'), vendor_operates=ND_OPERATES),
]
