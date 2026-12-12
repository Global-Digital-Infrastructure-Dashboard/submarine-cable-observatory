"""Coder coding of second-half census batch census18 (Canada: Bell, Rogers, Telus, SaskTel, Eastlink; 5 operators), coded on 2026-12-10
under Prof. Shen's schema (schema.py) and the Stage 3 brief. Values come only from pages read at coding time; anything a page did not
state is not_disclosed. Per-fact log: 5g_expansion/verify_2026-12-10_census18.csv; copies of pages in data/5g_direct/census18/.

Batch notes:
- Shares: the CRTC's Communications Market Report publishes only the combined share of the three largest groups (86.9% in 2023, 89.4% in
  2024, from the cached answers); crtc.gc.ca and publications.gc.ca refuse our fetches (403 / challenge page), so no per-operator regulator
  figure could be read. Rogers' own filing states 'approximately one-third subscriber and revenue share of the Canadian wireless market'
  (AIF, 31 Dec 2025): coded 33.3 company_reported with the approximation in the note (flagged as a question). Bell, Telus, SaskTel, Eastlink
  publish no share: ND, with own counts in subs where the operator states one (Bell 10,451,584; Rogers ~12.2 M; Telus ~10.3 M mobile phone).
- Bell and Telus share RAN (MOCN): Inside Towers (trade press): 'both companies share their radio access network but operate their own
  network cores'; 'TELUS and Bell are building 5G on that same footprint with Ericsson, Nokia and Samsung supplying the same equipment to
  both networks'. Noted in network_model_note of both rows; each keeps its own row (own cores, own subscribers).
- Bell: launch 2020 (Global News 11 Jun 2020: 'now available for customers in Montreal, the GTA, Calgary, Edmonton and Vancouver'). 5G RAN:
  Ericsson (Bell release 2 Jun 2020) and Nokia (AIF 2025: 'multiple equipment suppliers ... including Nokia and Ericsson'), shares not
  stated. First contract Nokia 2020-02-06 (CP/CTV). Core: no vendor named in any page read.
- Rogers: launch 2020 (Rogers release 6 Mar 2020: 'Starting today ... can access 5G services'; the 15 Jan 2020 release is a rollout start).
  Ericsson: 'the sole supplier for the 5G RAN and 5G core (5GC)' (Ericsson 25 Jun 2020, WebFetch extraction, page refuses curl).
- Telus: launch 2020 (18 Jun 2020: MobileSyrup, Light Reading; Telus's own release refuses fetches). RAN Ericsson, Nokia, Samsung, no shares.
  Core: AIF 2025 'Leveraging Ericsson's 5G core technologies, our 5G stand-alone network' (Jan 2024 partnership); the NSA EPC is not named.
- SaskTel: Samsung 'sole vendor to supply SaskTel with its 4G/5G RAN and Core' (15 Mar 2021 release): 5G RAN all; 4G coded not_disclosed
  (the release does not say legacy LTE sites were replaced). Launch 2021 (AR 2021-22 p.8: 'beginning of our Samsung powered 5G wireless
  network in December 2021'). Government: Saskatchewan Telecommunications and its Holding Corporation are '100% owned and controlled' by the
  Province (ISED ownership chart); AR 2021-22 note 30: 'indirectly controlled by the Government of Saskatchewan through its ownership of the
  Corporation's parent, CIC'. Two rows (CIC direct, Province via CIC), government_level local, as the Bhutan DHI/MoF precedent (census16).
  The current AR 2025-26 download was truncated by the host; AR 2021-22 is the filing read.
- Eastlink: launch 2022 (MobileSyrup 16 Mar 2022: 5G 'now live in Halifax', 18 sites, Ericsson). Nokia multi-year RAN deal Aug 2023 (Inside
  Towers). Core: Nokia 5G Standalone core upgrade completed (MobileSyrup 14 Oct 2026); the earlier NSA EPC is not named. Eastlink's own
  release pages refuse fetches (Cloudflare), so Ericsson/Nokia shares are not_disclosed. Owner: Bragg Communications Inc. owned through
  Oxford Communications Inc. and Tidnish Holdings (John Bragg private holdings; ISED chart Dec 2025): no state holder.
- Government stakes, Bell/Rogers/Telus: none. BCE AIF/circular, Rogers AIF/circular and Telus AIF name no holder at 5%+ other than the Rogers
  Control Trust (family trust, not state). No Canadian public pension fund (CPP Investments, PSP, OTPP, La Caisse) is named as a holder of
  BCE, Rogers or Telus shares. PSP (Network FiberCo) and La Caisse (49.9% of BCE's and Telus's tower companies, per search answer) hold
  stakes in subsidiaries, not in the operator or a parent, so they are not coded.
"""
from schema import G, ND, R, V, register

CODED_AT = '2026-12-10'
RETROFIT_AT = '2026-12-11'   # govC: SaskTel CIC 100% from CIC AR 2025-26; vendV1: Bell launch re-sourced to its own 11 Jun 2020 release; core still ND

BELL_LAUNCH = 'https://newswire.ca/news-releases/bell-launches-canada-s-largest-5g-wireless-network-882269605.html'

register(overrides={BELL_LAUNCH: 'company'}, domains={
    'company': ['sec.gov', 'bce.ca', 'samsung.com', 'about.rogers.com', 'ericsson.com'],
    'government': ['saskatchewan.ca', 'ised-isde.canada.ca'],
    'news': ['globalnews.ca', 'mobilesyrup.com', 'ctvnews.ca', 'rcrwireless.com', 'insidetowers.com', 'lightreading.com'],
})

BCE_AIF = 'https://www.sec.gov/Archives/edgar/data/718940/000119312526095004/d86374dex991.htm'
BCE_CIRC = 'https://www.sec.gov/Archives/edgar/data/718940/000119312526125269/d19152dex991.htm'
BELL_ERI = 'https://www.bce.ca/news-and-media/newsroom?article=Bell-Canada-selects-Ericsson-as-5G-network-equipment-supplier-1'
GN_BELL = 'https://globalnews.ca/news/7054757/bell-5g-network-launch/'
CTV_BELL = 'https://www.ctvnews.ca/business/bce-picks-nokia-as-first-5g-network-supplier-1.4800011'
IT_SHARE = 'https://insidetowers.com/?p=41263'
ROG_AIF = 'https://www.sec.gov/Archives/edgar/data/733099/000073309926000009/rci-12312025xaif.htm'
ROG_CIRC = 'https://www.sec.gov/Archives/edgar/data/733099/000119312526116756/d71973dex991.htm'
ROG_MAR6 = 'https://about.rogers.com/news-ideas/rogers-only-carrier-to-offer-5g-service-on-canadas-first-5g-smartphone/'
ROG_ERI = 'https://www.ericsson.com/en/news/2020/6/rogers-canada-selects-ericsson-5g'
TEL_AIF = 'https://www.sec.gov/Archives/edgar/data/868675/000110465926013854/tu-20251231xex99d3.htm'
TEL_MS = 'https://mobilesyrup.com/2020/06/18/telus-launches-its-initial-5g-network-in-toronto-montreal-calgary-edmonton-and-vancouver/'
TEL_LR = 'https://www.lightreading.com/5g/telus-launches-5g-and-picks-samsung-as-third-vendor/d/d-id/761825'
TEL_SAM = 'https://news.samsung.com/ca/samsung-electronics-selected-as-5g-provider-for-canadian-operator-telus'
TEL_RCR = 'https://rcrwireless.com/20200603/5g/telus-selects-ericsson-nokia-deploy-5g'
SASK_PR = 'https://www.samsung.com/global/business/networks/insights/press-release/0315-sasktel-selects-samsung-for-5g-network-deployment/'
SASK_AR = 'https://www.saskatchewan.ca/-/media/news-release-backgrounders/2022/jul/sasktel-annual-report-2021-22.pdf'
CIC_AR = 'https://www.saskatchewan.ca/-/media/news-release-backgrounders/2026/jun/2025-26-cic---annual-report.pdf'
SASK_AR26 = 'https://www.sasktel.com/wps/wcm/connect/f2fba447-b33e-4302-bdb3-25b401b087d6/2025-2026-Annual-Report.pdf'
SASK_ISED = 'https://ised-isde.canada.ca/site/spectrum-management-telecommunications/sites/default/files/attachments/2023/3800mhz-saskatchewantelecommunications.pdf'
EAST_MS = 'https://mobilesyrup.com/2022/03/16/eastlink-launches-its-5g-network-in-nova-scotia/'
EAST_IT = 'https://insidetowers.com/eastlink-selects-nokia-in-multi-year-5g-network-deal-in-canada/'
EAST_MS26 = 'https://mobilesyrup.com/2026/10/14/eastlink-nokia-5g-standalone-core/'
BRAGG = ('https://ised-isde.canada.ca/site/spectrum-management-telecommunications/sites/default/files/documents/'
         'residual-auction-encheresrestantes-2026-Bragg%20Communications%20Inc.pdf')

ND_OP = ND('no source read states that an equipment vendor operates or manages the mobile network')
SHARE_ND = ("the CRTC publishes only the three largest groups' combined share (cached answers: 86.9% in 2023, 89.4% in 2024); crtc.gc.ca and "
            "publications.gc.ca refuse our fetches, so no per-operator regulator figure could be read")
MOCN = ("Bell and Telus share RAN (MOCN): Inside Towers: 'both companies share their radio access network but operate their own network "
        "cores'; 'The two companies share their 3G and 4G RANs in different parts of Canada' and are 'building 5G on that same footprint "
        "with Ericsson, Nokia and Samsung supplying the same equipment to both networks'")

OPERATORS = [
    dict(region='North America', country='Canada', operator_name='Bell',
         name_note='Bell Mobility Inc., 100% Bell Canada, itself 100% BCE Inc.',
         network_model='own_network', wholesale_network='not_applicable',
         network_model_note='census row: own_network; wiki note: also FWA, RAN-sharing with Telus. ' + MOCN,
         parent_group=('BCE', "BCE Inc.: 94.1% of Bell Canada directly, 5.9% via Bell MTS, and all voting securities of Bell Mobility Inc. "
                              "(BCE AIF 2025); BCE is the group's home operator"),
         share=ND('no per-operator share: ' + SHARE_ND + "; BCE's own filing states no share"),
         subs=V(10451584, BCE_AIF, "BCE AIF 2025: 'providing 10,451,584 mobile phone subscribers' at 31 Dec 2025 (excludes 3,359,565 connected devices)",
                '2025-12-31'),
         launch=V(2020, BELL_LAUNCH, "Bell's own release (CNW, Montréal, 11 Jun 2020): 'Bell today announced the launch of Canada\'s largest 5G wireless network', 'Now available in Montréal, the Greater Toronto Area, Calgary, Edmonton and Vancouver' (verified via WebFetch) [vendV1]. Global News (11 Jun 2020) agrees: Bell 'launched its new high-speed 5G wireless network in five cities today. The company says "
                                  "the new service is now available for customers in Montreal, the Greater Toronto Area, Calgary, Edmonton and Vancouver' "
                                  "(verified)"),
         ran5=[R('Ericsson', 'not_disclosed', BELL_ERI, "Bell release (2 Jun 2020): 'Ericsson will provide radio access network (RAN) equipment for "
                                                        "Bell's national 5G wireless network' (verified); no share wording"),
               R('Nokia', 'not_disclosed', BCE_AIF, "BCE AIF 2025: 'Bell is working with multiple equipment suppliers for its 5G rollout, including "
                                                    "Nokia Corporation (Nokia) and ... Ericsson' (verified); no share wording")],
         ran4=[R('Ericsson', 'not_disclosed', BELL_ERI, "Bell release (2 Jun 2020): 'An existing supplier of 4G LTE wireless and other technology "
                                                        "to Bell, Ericsson' (verified); no share wording")],
         gov=[], gov_note=("No state holder: BCE AIF 2025 and the 2026 proxy circular name no holder at 5% or more; no Canadian public pension "
                           "fund named. PSP Investment (Network FiberCo partner) and La Caisse (49.9% of BCE's tower company, search answer) hold "
                           "subsidiary stakes only"),
         gov_dropped=[],
         core=ND('no 5G core or NSA EPC vendor named in any page read (Ericsson and Nokia appear only for RAN; vendV1 re-read Bell\'s 11 Jun 2020 release and 2 Jun 2020 Ericsson release: no core named; IT World Canada says Bell had yet to confirm a core supplier, page not readable)'),
         first_contract=V('2020-02-06', CTV_BELL, "Canadian Press / CTV (6 Feb 2020): 'Bell Canada has signed its first 5G wireless network supplier "
                                                  "agreement with Nokia of Finland' (verified, from the page description)"),
         vendor_operates=ND_OP),
    dict(region='North America', country='Canada', operator_name='Rogers',
         name_note='Rogers Communications Canada Inc., 100% Rogers Communications Inc.',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('Rogers', "Rogers Communications Inc. (home operator): voting control held by the Rogers Control Trust, a family trust "
                                 "(Rogers 2026 circular); no other telecom group above")
         , share=ND("COORDINATOR 2026-12-11: Rogers AIF 2025 says 'approximately one-third subscriber and revenue share of the "
                    "Canadian wireless market' (verified); an approximate share is not a stated figure (range rule), so ND + subs. " + SHARE_ND),
         subs=V(12200000, ROG_AIF, "Rogers AIF 2025: 'approximately 12.2 million wireless mobile phone subscribers' at 31 Dec 2025 (rounded by the "
                                   "company)", '2025-12-31'),
         launch=V(2020, ROG_MAR6, "Rogers release (6 Mar 2020): 'Starting today, Rogers Infinite customers and business customers with unlimited plans "
                                  "can access 5G services, where available' on the Galaxy S20 5G (verified). The 15 Jan 2020 release only 'started to "
                                  "roll out' the network"),
         ran5=[R('Ericsson', 'all', ROG_ERI, "Ericsson (25 Jun 2020, WebFetch extraction; page refuses curl): 'Ericsson is the sole supplier for the 5G "
                                             "radio access network (RAN) and 5G core (5GC) for Rogers' 5G network'")],
         ran4=[], ran4_note='no 4G RAN vendor named in any page read',
         gov=[], gov_note=("No state holder: Rogers 2026 circular 'Outstanding Shares and Main Shareholders' names only the Rogers Control Trust and "
                           "family holding companies (97.53% of Class A, 9.08% of Class B at 20 Feb 2026), a family trust, not state"),
         gov_dropped=[],
         core=V('Ericsson', ROG_ERI, "Ericsson (25 Jun 2020, WebFetch extraction): Ericsson 'sole supplier for the ... 5G core (5GC)'; 'cloud native "
                                     "dual-mode 5G Core SA'; the page does not mention NSA/EPC"),
         first_contract=ND("Ericsson's 2018 partnership date appears only in cached answers (page not read); no day or month"),
         vendor_operates=ND_OP),
    dict(region='North America', country='Canada', operator_name='Telus',
         name_note='TELUS Communications Inc. (TCI), subsidiary of TELUS Corporation',
         network_model='own_network', wholesale_network='not_applicable',
         network_model_note='census row: own_network; wiki note: also FWA, RAN-sharing with Bell. ' + MOCN,
         parent_group=('TELUS', "TELUS Corporation (home operator), widely held; AIF 2025 names no controlling holder; telecom businesses operated "
                                "through TELUS Communications Inc."),
         share=ND('no per-operator share: ' + SHARE_ND + "; TELUS's own filing states no share"),
         subs=V(10300000, TEL_AIF, "TELUS AIF 2025: 'approximately 10.3 million mobile phone subscribers' at 31 Dec 2025 (rounded; connected devices "
                                   "4.4 million excluded)", '2025-12-31'),
         launch=V(2020, TEL_MS, "MobileSyrup (18 Jun 2020): 'Telus has launched its initial 5G network in Toronto, Montreal, Calgary, Edmonton and "
                                "Vancouver'; Light Reading (19 Jun 2020): 'Telus trumpeted the launch of the first wave of its 5G network' (verified); "
                                "Telus's own release refuses fetches"),
         ran5=[R('Ericsson', 'not_disclosed', TEL_RCR, "RCR Wireless (3 Jun 2020): 'Telus announced it has selected European vendors Ericsson and "
                                                       "Nokia to support the deployment of its 5G network' (verified); no share"),
               R('Nokia', 'not_disclosed', TEL_RCR, "same RCR Wireless sentence (verified); no share"),
               R('Samsung', 'not_disclosed', TEL_SAM, "Samsung (18 Jun 2020): 'selected as the 5G networks infrastructure supplier for TELUS'; Light "
                                                     "Reading: 'third 5G infrastructure supplier alongside existing partners Ericsson and Nokia' "
                                                     "(verified); no share")],
         ran4=[], ran4_note='no 4G RAN vendor named in any page read',
         gov=[], gov_note=("No state holder: TELUS AIF 2025 names no holder at 5% or more; no Canadian public pension fund named. La Caisse holds "
                           "49.9% of TELUS's tower company (search answer, not read), a subsidiary stake"),
         gov_dropped=[],
         core=V('Ericsson', TEL_AIF, "TELUS AIF 2025: 'In January 2024, we announced a partnership with Ericsson in the deployment of our 5G stand-alone "
                                     "network ... Leveraging Ericsson's 5G core technologies' (verified); the NSA EPC vendor is not named"),
         first_contract=V('2020-06', TEL_RCR, "RCR Wireless (3 Jun 2020): Telus 'has selected' Ericsson and Nokia (verified); month only, as Telus's own "
                                              "release (2 Jun per cached answer) was not readable"),
         vendor_operates=ND_OP),
    dict(region='North America', country='Canada', operator_name='SaskTel',
         name_note='Saskatchewan Telecommunications (SaskTel), Crown corporation; parent Saskatchewan Telecommunications Holding Corporation',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('independent', "Provincial Crown corporation: 100% owned and controlled by the Province of Saskatchewan (ISED ownership "
                                      "chart); no telecom group above"),
         share=ND('no per-operator share: ' + SHARE_ND + "; SaskTel's pages read state none"),
         launch=V(2021, SASK_AR, "SaskTel Annual Report 2021-22, p.8: 'we were proud to announce the beginning of our Samsung powered 5G wireless "
                                 "network in December 2021. Now serving the communities of Regina and Saskatoon' (verified); p.14: 5G 'has been "
                                 "introduced in portions' of both cities"),
         ran5=[R('Samsung', 'all', SASK_PR, "SaskTel/Samsung release (15 Mar 2021): 'SaskTel has selected Samsung as the sole vendor to supply SaskTel "
                                            "with its 4G/5G Radio Access Network (RAN) and Core' (verified)")],
         ran4=[R('Samsung', 'not_disclosed', SASK_PR, "same release: 'sole vendor ... 4G/5G RAN' (verified), but it does not say legacy LTE sites were "
                                                      "or will be replaced; Huawei's earlier LTE role is in a cached answer only")],
         gov=[G('Canada', 'Crown Investments Corporation of Saskatchewan (CIC)', 'state_holding_company', 100.0,
                'Saskatchewan Telecommunications Holding Corporation', 'direct', '2026-03-31', CIC_AR,
                "CIC Annual Report 2025-26, consolidated statements note (p.63, repeated p.124): 'Wholly-owned subsidiaries domiciled in Canada ... Saskatchewan Telecommunications Holding Corporation and Saskatchewan Telecommunications (collectively SaskTel)' (verified): pct 100. SaskTel AR 2025-26 (p.57): 'By virtue of The Crown Corporations Act, 1993, the Corporation has been designated as a subsidiary of Crown Investments Corporation of Saskatchewan (CIC)'. Earlier source, SaskTel AR 2021-22, note 30: 'The Corporation is indirectly controlled by the Government of Saskatchewan through its ownership of "
                "the Corporation's parent, CIC' (verified). ISED chart: SaskTel 100% and the Holding Corporation 100% owned and controlled by the "
                "Province, CIC shown in the chain (CIC's percentage was not on that AR page, now stated in CIC's 2025-26 report)", level='local', board_seat='not_checked'),
            G('Canada', 'Province of Saskatchewan (His Majesty the King in right of the Province of Saskatchewan)', 'government_ministry', 100.0,
              'Saskatchewan Telecommunications', 'direct', '2023-01-01', SASK_ISED,
              "ISED beneficial ownership chart (3800 MHz application, 2023): 'Saskatchewan Telecommunications, also legally called SaskTel, and "
              "Saskatchewan Telecommunications Holding Corporation, are 100% owned and controlled by His Majesty the King in the Right of the "
              "Province of Saskatchewan as per Section 5 of The Saskatchewan Telecommunications Act' (verified)",
              level='local', board_seat='not_checked')],
         gov_note="No other holder: both ISED chart and AR show a wholly provincial-owned chain", gov_dropped=[],
         core=V('Samsung', SASK_PR, "SaskTel/Samsung release (15 Mar 2021): 'sole vendor to supply ... 4G/5G Radio Access Network (RAN) and Core' "
                                    "(verified); AR 2021-22 p.8: 'the sole vendor to supply SaskTel with the needed equipment for our 5G core network'"),
         first_contract=V('2021-03-15', SASK_PR, "Release dated 15 Mar 2021 announcing the selection of Samsung as sole 5G vendor (verified)"),
         vendor_operates=ND_OP),
    dict(region='North America', country='Canada', operator_name='Eastlink',
         name_note='Bragg Communications Inc. (Eastlink)',
         network_model='own_network', wholesale_network='not_applicable', network_model_note='census row: own_network',
         parent_group=('Eastlink', "Bragg Communications Inc. (home operator; also Eastlink Bermuda affiliates) owned by Oxford Communications Inc., "
                                   "in turn by John Bragg's private holdings (ISED chart Dec 2025)"),
         share=ND('no per-operator share: ' + SHARE_ND + "; Eastlink publishes none"),
         launch=V(2022, EAST_MS, "MobileSyrup (16 Mar 2022): 'Eastlink announced on Wednesday its 5G network powered by Ericsson technology is now live in "
                                 "Halifax ... Currently, 18 sites in Halifax have 5G enabled' (verified); Eastlink's own release refuses fetches"),
         ran5=[R('Ericsson', 'not_disclosed', EAST_MS, "MobileSyrup (16 Mar 2022): 5G network 'powered by Ericsson technology' (verified); no share"),
               R('Nokia', 'not_disclosed', EAST_IT, "Inside Towers (18 Aug 2023): 'Nokia will supply its AirScale 5G portfolio which includes baseband "
                                                    "units, remote radio heads, and massive MIMO antennas' under a multi-year access-network "
                                                    "partnership (verified); no share wording (Nokia's 'sizeable portion' wording is in a page we could not read)")],
         ran4=[], ran4_note='no 4G RAN vendor named in any page read',
         gov=[], gov_note=("No state holder: ISED ownership chart (Bragg Communications, Dec 2025): John Bragg, Tidnish Holdings, BAFX, Aljaben, "
                           "Mattbragg and Colombier holding companies via Oxford Communications Inc. (verified)"),
         gov_dropped=[],
         core=V('Nokia', EAST_MS26, "MobileSyrup (14 Oct 2026): 'Eastlink announced the completion of a core mobile network upgrade using Nokia 5G "
                                    "Standalone technology' (verified); the earlier NSA EPC vendor is not named"),
         first_contract=ND("no first 5G supply-contract date on any page read (Eastlink's release pages refuse fetches; the 2023 Nokia deal is not the first)"),
         vendor_operates=ND_OP),
]
