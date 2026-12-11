"""Second-half operator list: FULL CENSUS (Prof. Shen, 2026-11-26), built from Wikipedia's 'List of 5G NR networks'
before any research spend. No random draw: every country on the list that the panel does not already cover, and every
operator listed for it (no cap of 4).

Inclusion rule: a company that runs its OWN mobile network and sells 5G to paying customers by 31 Dec 2026. Resellers
(MVNOs) and private/enterprise-only networks are excluded. Fixed-wireless-only 5G is included with sample_status_note
'fixed-wireless only'. Pre-commercial networks are pilot_only (as Ukraine/Tmcel). At list stage these are provisional:
Wikipedia's legend (commercial vs pre-commercial colours) and Notes column ('FWA' = fixed-wireless only; 'Also FWA' =
mobile and FWA) are the only basis; Stage 3 research confirms each launch from primary sources and can move an
operator between main and pilot_only, or out.

list_source records where each operator came from, for later reconciliation against GSA's list (~360 operators,
147 countries). network_model / wholesale_network (Prof. Shen, 2026-12-09): for the GSA count a wholesale network counts
once as an operator, and retail_on_wholesale rows are reported beside the count, not in it (DATA_DICTIONARY.md). The
reconciliation only counts; it never removes a row or a country.

  python3 5g_expansion/census_list.py WIKI_JSON OUT_CSV
WIKI_JSON: the MediaWiki parse API output (formatversion=2) for List_of_5G_NR_networks; its revid goes in list_source.
"""
import csv, json, os, re, sys
import bs4
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from census_sweep import (SWEEP, SWEEP_MAIN, SWEEP_CHECK, SWEEP_RENAME, SWEEP_ADD, SWEEP_IN_COVERED, SWEEP_FWA_ONLY, SWEEP_HELD, SWEEP_FLAGS, R as SWEEP_REGION,
                          BACKFILL, BACKFILL_MAIN)

COM = ('#9eff9e', '#bfd')
PRE = ('#ffb', '#fdf2d5')
SECTIONS = ('Africa', 'Americas', 'Asia', 'Europe', 'Oceania')   # 'Non-Terrestrial Networks' (satellite) is left out
# Same region scheme as draw.py (first half), extended to the countries that were not on the 2026-11-15 commercial list.
REGIONS = {
    'Middle East': ['Bahrain', 'Iran', 'Israel', 'Jordan', 'Kuwait', 'Oman', 'Qatar', 'Saudi Arabia', 'United Arab Emirates',
                    'Turkey', 'Lebanon'],
    'Central Asia & Eastern Europe': ['Armenia', 'Georgia', 'Kazakhstan', 'Tajikistan', 'Uzbekistan', 'Russia', 'Ukraine',
                                      'Poland', 'Czechia', 'Slovakia', 'Hungary', 'Romania', 'Bulgaria', 'Estonia', 'Latvia',
                                      'Lithuania', 'Croatia', 'Slovenia', 'Serbia', 'Montenegro', 'North Macedonia',
                                      'Azerbaijan', 'Kyrgyzstan', 'Turkmenistan', 'Belarus', 'Bosnia and Herzegovina'],
    'Western Europe': ['Andorra', 'Austria', 'Belgium', 'Cyprus', 'Denmark', 'Finland', 'France', 'Germany', 'Greece',
                       'Iceland', 'Ireland', 'Italy', 'Luxembourg', 'Malta', 'Monaco', 'Netherlands', 'Norway', 'Portugal',
                       'San Marino', 'Spain', 'Sweden', 'Switzerland', 'United Kingdom'],
    'North America': ['United States', 'Canada'],
}
SECTION_DEFAULT = {'Africa': 'Africa', 'Americas': 'Latin America & Caribbean', 'Asia': 'Asia-Pacific', 'Oceania': 'Asia-Pacific',
                   'Europe': 'Western Europe'}   # Europe default only reaches the Faroe Islands (a territory)
# Excluded from the first half as territories (draw.py); Greenland is new to the list and is a territory too.
TERRITORIES = ['Reunion', 'Saint-Martin', 'Puerto Rico US Virgin Islands', 'Bermuda', 'Cayman Islands', 'Faroe Islands',
               'Hong Kong', 'Macau', 'Guam N. Mariana Islands', 'French Polynesia', 'Greenland',
               'Jersey',   # Jersey: GSA-only candidate (GSA_ADD), a Crown dependency
               # places added by the list-gap sweep (census_sweep.SWEEP_ADD)
               'Åland Islands', 'American Samoa', 'Guernsey', 'Guadeloupe', 'Martinique', 'French Guiana', 'Mayotte',
               'British Virgin Islands', 'Saint Barthélemy']
# Known list-stage questions for the inclusion rule (no research: these are what the Wikipedia row itself shows).
FLAGS = {
    'Malaysia|DNB': 'wholesale 5G network (Prof. Shen, 2026-12-09); its retailers are rows of their own (WHOLESALE_ADD)',
    'Malaysia|U Mobile': 'CHECK network_model: U Mobile sold 5G on DNB before building its own network (2026); coded own_network unless the coder finds otherwise',
    'Taiwan|Asia Pacific Telecom': 'CHECK still a separate operator in 2026 (Wikipedia notes RAN-sharing with FET)',
    'Taiwan|Taiwan Star': 'CHECK still a separate operator in 2026',
    'Nepal|Nepal Telecom': 'CHECK no status colour or date on the list',
}
# GSA free summary reports (researcher decisions 2026-12-03). GSA_APR = GSA 'State of the Market', Apr 2026
# (GSA_SotM_Report_April_2026_V3.1.pdf, data correct to end Mar 2026 per p.3), p.4, which names all six 2026 commercial
# launches; checked against the PDF 2026-12-08 (it was first coded from a researcher's summary). GSA_AUG = GSA 'Public
# Networks and Operators' summary, Aug 2026 (data to 18 Aug 2026), p.5, which names the 5G SA launches since the previous
# report. Held, NOT added: Next-Gen Infraco (Ghana), a wholesale shared network, is with Prof. Shen. OPT (New Caledonia) is
# only planned: GSA_APR p.4, 'OPT in New Caledonia is planning to introduce a 5G commercial service in the near future.'
# The other two p.4 names are first-half countries (data/5g_expansion_panel.csv), not census rows: Al Madar (Libya) and
# Babilon Mobile (Tajikistan).
GSA_APR = ("GSA, State of the Market, Apr 2026 (data to end Mar 2026), p.4: 'In 2026, 6 operators have launched a 5G "
           "commercial service, including Djezzy (OptimumTelecom) in Algeria, Smart Axiata in Cambodia, Next-Gen Infraco "
           "in Ghana, Al Madar in Libya, Digicel in Samoa and Babilon Mobile in Tajikistan.'")
GSA_AUG = "GSA, Public Networks and Operators summary, Aug 2026 (data to 18 Aug 2026), p.5: 5G SA launched since the previous report"
# A GSA-confirmed commercial launch moves a Wikipedia pre-commercial row to main.
GSA_MAIN = {'Algeria|Djezzy': 'Djezzy (GSA: Djezzy (OptimumTelecom))', 'Cambodia|Smart': 'Smart Axiata'}
GSA_SA = {'Armenia|MTS': 'Vivacell-MTS', 'India|Airtel': 'Bharti Airtel', 'Slovenia|Telekom': 'Telekom Slovenije'}
# Operators not on the Wikipedia revision, with GSA as the only list source.
GSA_ADD = [dict(region='Asia-Pacific', country='Samoa', operator='Digicel', wiki_section='', territory=False,
                provisional_sample_status='main', sample_status_note='',
                qualification_basis='not on the Wikipedia list; GSA names it as a 2026 commercial launch',
                wiki_status='not_listed', wiki_launch_dates='', wiki_notes='', list_flag='', gsa_note=GSA_APR,
                list_source=GSA_APR + ' (sole source)'),
           # Researcher decision 2026-12-08: same treatment as Digicel Samoa. Tajikistan is a first-half country (Tcell and
           # MegaFon are in data/5g_expansion_panel.csv), so this is the one census row in a covered country; it is researched
           # in Stage 3 with the rest of the census and then joins the panel.
           dict(region='Central Asia & Eastern Europe', country='Tajikistan', operator='Babilon Mobile', wiki_section='',
                territory=False, provisional_sample_status='main', sample_status_note='',
                qualification_basis='not on the Wikipedia list; GSA names it as a 2026 commercial launch (launch year 2026 '
                                    'per GSA); Tajikistan is a first-half country, the other operators are in the panel',
                wiki_status='not_listed', wiki_launch_dates='', wiki_notes='', list_flag='', gsa_note=GSA_APR,
                list_source=GSA_APR + ' (sole source)')]
# GSA_ADD rows allowed in a country the first-half panel already covers.
GSA_ADD_IN_COVERED = {'Tajikistan|Babilon Mobile'}

# More GSA free reports (researcher decisions 2026-12-08), checked against the PDFs in ~/Downloads/gsa_reports/ and
# ~/Downloads. An SA launch is not necessarily the first 5G launch, so SA dates go in gsa_note only and never set a
# launch year or a sample status.
GSA_SA_NOV = "GSA, 5G Standalone summary, Nov 2025 (data to mid-Nov 2025), p.2"
GSA_AFR = "GSA, Region Spotlight: Africa summary, Nov 2025 (data to end Sep 2025), p.2"
GSA_EXP = "GSA, 5G Experience, Jun 2026 (Opensignal data), p.6"
GSA_FWA = "GSA 4G-5G FWA Forum, Trends in FWA e-book, Dec 2025 (V3.3), p.21"
SA_FIRSTS = ("'Sunrise Communications in Switzerland, Elisa in Estonia, LMT in Latvia, Ucom in Armenia, U Mobile in Malaysia "
             "and JT in Jersey have also launched networks, becoming the first to launch the service in their respective "
             "countries.'")
AFR_2025 = ("'Operators that have launched 5G in 2025 include MTC in Namibia, Swazi Mobile in Eswatini and three operators in "
            "Tunisia.'")
GSA_SA_MORE = {
    'Malaysia|U Mobile': f'5G SA launch (notes only): {GSA_SA_NOV}: {SA_FIRSTS}',
    'Australia|Telstra': (f"5G SA network (notes only, no date): {GSA_FWA}: 'The highlight of Telstra's presentation was its "
                          "Dynamic 5G Slicing capability, launched commercially on its 5G standalone (SA) network.'"),
    # Pointer only: GSA names no Tunisian operator, so no status change and no added rows (the list-gap sweep checks each).
    'Tunisia|Tunisie Telecom': f'pointer, not a status change: {GSA_AFR}: {AFR_2025} (operators not named)',
}
CANDIDATE_FLAG = 'CANDIDATE: commercial launch and launch year to be confirmed by the list-gap sweep'


def candidate(region, country, operator, basis, source, territory=False):
    return dict(region=region, country=country, operator=operator, wiki_section='', territory=territory,
                provisional_sample_status='check', sample_status_note='', qualification_basis=basis,
                wiki_status='not_listed', wiki_launch_dates='', wiki_notes='', list_flag=CANDIDATE_FLAG,
                gsa_note=source, list_source=source + ' (sole source)')


GSA_ADD += [
    candidate('Africa', 'Namibia', 'MTC', 'not on the Wikipedia list; GSA names it among the 2025 5G launches',
              f'{GSA_AFR}: {AFR_2025}'),
    candidate('Africa', 'Eswatini', 'Swazi Mobile', 'not on the Wikipedia list; GSA names it among the 2025 5G launches',
              f'{GSA_AFR}: {AFR_2025}'),
    candidate('Latin America & Caribbean', 'Costa Rica', 'Liberty Latin America',
              'not on the Wikipedia list; GSA names a 5G SA launch only (Jul 2025), which is not necessarily the first 5G launch',
              f"{GSA_SA_NOV}: 'Liberty Latin America in Costa Rica launched its 5G SA network in July 2025.'"),
    candidate('Latin America & Caribbean', 'Costa Rica', 'Claro',
              'not on the Wikipedia list; named only in an Opensignal speed ranking, a pointer and not proof of a commercial launch',
              f"{GSA_EXP}: 'Claro from Costa Rica has speeds of 52.6 Mbps.' (5G upload speed; also in Figure 4 as 'Claro (Costa Rica)')"),
    # Researcher decision 2026-12-08: GSA is an allowed list source, so UCOM is a candidate like the others (was held).
    candidate('Central Asia & Eastern Europe', 'Armenia', 'UCOM',
              'not on the Wikipedia revision; GSA names its 5G SA launch, and Ucom dates commercial 5G (NSA era) from 1 Nov 2024 '
              '(old.ucom.am/en/news/2024/11/01/ucom-launches-5g-network-across-nine-armenian-cities/646, read 2026-12-08); '
              'the SA launch is an upgrade, not the first 5G launch',
              "GSA, State of the Market, Apr 2026 (data to end Mar 2026), p.8: 'Similarly, UCOM in Armenia, Altice (SFR) in "
              "France and YTL Communications (Yes) in Malaysia have also launched a 5G SA service during the quarter.'; "
              f'{GSA_SA_NOV}: {SA_FIRSTS}'),
    candidate('Western Europe', 'Jersey', 'JT',
              'not on the Wikipedia list; GSA names a 5G SA launch only (2025), which is not necessarily the first 5G launch',
              f'{GSA_SA_NOV}: {SA_FIRSTS}', territory=True),
]

# Wholesale networks (Prof. Shen, 2026-12-09): a wholesale 5G network is its own row (network_model 'wholesale'), and an
# operator that sells 5G to paying customers on one is a row too ('retail_on_wholesale', wholesale_network = the network). Retail
# ISPs on NBN Co's fixed-wireless network are not added (the user's instruction to keep NBN's hundreds of ISPs out; not a rule of
# Prof. Shen's: user, 2026-12-11). These replace the old HELD list. Sources were read 2026-12-09
# (copies in data/5g_direct/partA/wholesale/); statuses are provisional, as for every census row, and Stage 3 confirms them.
UNN_SRC = ("https://unn.com.bn/brunei-darussalam-is-5g-ready (22 Jun 2023): 'AITI together with Unified National Networks (UNN), "
           "Datastream Digital (DST), Imagine, and Progresif' ... '5G Mobile Services are now available nationwide'")
DNB_SRC = "Wikipedia, List of 5G NR networks (revision 1379748547): CelcomDigi, Maxis, TM (unifi) and Yes listed as leasing DNB's network"
WHOLESALE_SET = {   # existing census rows: (network_model, wholesale_network)
    'Malaysia|DNB': ('wholesale', 'not_applicable'),
    'Belarus|A1': ('retail_on_wholesale', 'beCloud'),
    'Belarus|MTS': ('retail_on_wholesale', 'beCloud'),
}
# (region, country, operator, network_model, wholesale_network, sample_status_note, basis, source, flag)
WHOLESALE_ADD = [
    ('Asia-Pacific', 'Malaysia', 'CelcomDigi', 'retail_on_wholesale', 'DNB', '', 'retails 5G on DNB', DNB_SRC, ''),
    ('Asia-Pacific', 'Malaysia', 'Maxis', 'retail_on_wholesale', 'DNB', '', 'retails 5G on DNB', DNB_SRC, ''),
    ('Asia-Pacific', 'Malaysia', 'unifi Mobile', 'retail_on_wholesale', 'DNB', '', 'retails 5G on DNB (TM)', DNB_SRC, ''),
    ('Asia-Pacific', 'Malaysia', 'YTL Yes', 'retail_on_wholesale', 'DNB', '', 'retails 5G on DNB',
     DNB_SRC + "; GSA, State of the Market, Apr 2026, p.8 names YTL Communications (Yes) among the quarter's 5G SA launches", ''),
    ('Asia-Pacific', 'Brunei', 'DST', 'retail_on_wholesale', 'UNN', '', 'retails 5G on UNN (UNN is a first-half panel row)', UNN_SRC, ''),
    ('Asia-Pacific', 'Brunei', 'imagine', 'retail_on_wholesale', 'UNN', '', 'retails 5G on UNN', UNN_SRC, ''),
    ('Asia-Pacific', 'Brunei', 'Progresif', 'retail_on_wholesale', 'UNN', '', 'retails 5G on UNN', UNN_SRC, ''),
    ('Central Asia & Eastern Europe', 'Belarus', 'beCloud', 'wholesale', 'not_applicable', '', 'state wholesale 5G network',
     "https://myfin.by/article/belarus/v-grodno-zarabotal-5g-ot-becloud-nazvany-pervye-rajony-s-novoj-setu-48948: 'beCloud запустил "
     "сеть пятого поколения в Беларуси в Минске, Гомеле, Бресте, Витебске и Могилеве в январе 2026 года'", ''),
    ('Central Asia & Eastern Europe', 'Belarus', 'life:)', 'retail_on_wholesale', 'beCloud', '', 'retails 5G on beCloud',
     'list-gap sweep pointer: reform.news/en/life-launches-5g-network/ (not read)',
     'CHECK: a paid 5G offer is not yet confirmed from a source read'),
    ('Africa', 'Ghana', 'Next-Gen Infraco', 'wholesale', 'not_applicable', 'no retailer connected yet', 'shared wholesale 5G network', GSA_APR,
     "CHECK: Graphic.com.gh reports that operators 'have yet to lease capacity'; Developing Telecoms (2026) reports MTN Ghana and "
     "Telecel got their own 5G licences when 'the existing wholesale exclusivity deal' was scrapped; no retailer on NGIC found"),
    ('Africa', 'South Africa', 'Comsol', 'wholesale', 'not_applicable', 'fixed-wireless only', 'wholesale 5G FWA network',
     "https://www.zawya.com/en/press-release/africa-press-releases/comsol-enters-wholesale-5g-home-broadband-market-with-backing-from-"
     "new-shareholders-462340: 'purpose-built 5G-Advanced fixed wireless access (FWA) network. Wholesale model enables established ISPs, "
     "MVNOs, WISPs and new market entrants'", 'CHECK: commercial (paid) service date; the release describes a buildout'),
    # Follow-up pass 2026-12-11 (user instruction): census34 found a named Comsol retailer.
    ('Africa', 'South Africa', 'Afrihost', 'retail_on_wholesale', 'Comsol', 'fixed-wireless only', 'retails 5G FWA on Comsol',
     "https://www.billionaires.africa/2026/08/20/two-south-african-billionaires-are-backing-a-new-5g-network/: 'Afrihost has listed "
     "three Comsol products' (read by census34, verify_2026-12-11_census34.csv)", ''),
    ('Asia-Pacific', 'Australia', 'NBN Co', 'wholesale', 'not_applicable', 'fixed-wireless only', 'wholesale fixed-wireless network using 5G',
     "nbnco.com.au media statement (nbn and Ericsson long-range fixed wireless): 'nbn and Ericsson have deployed 5G mmWave equipment to "
     "approximately 850 of the 2,300 network sites within the nbn Fixed Wireless network'", 'Kept as wholesale (Shen 2026-12-10: the FWA rule and the wholesale rule both apply). CHECK: date paying end users could first use 5G'),
]
# Census rows moved to main in the follow-up pass (2026-12-11): key -> (launch, source).
FOLLOWUP_MAIN = {
    'Belarus|MTS': ('3 Apr 2026 (5G opened to its subscribers on beCloud, ~1,100 base stations in five cities; life:) precedent, '
                    'census33)', 'https://tech.onliner.by/2026/04/03/mts-zapuskaet-5g-set-dlya-svoix-abonentov'),
}
# Census main rows moved to the check list in the follow-up pass (user, 2026-12-11): key -> note. The coded row is kept
# (sample_status 'check'), outside the main sample.
FOLLOWUP_CHECK = {
    'Puerto Rico US Virgin Islands|Aeronet': 'no dated paid 5G offer found (only 2022 2.5 GHz licences and a 2025 Tarana FWA upgrade); coded row kept',
}
WHOLESALE_IN_COVERED = {'Brunei|DST', 'Brunei|imagine', 'Brunei|Progresif'}
# Held cases where the wholesale rule does not clearly fit (Prof. Shen: apply it only where it clearly fits). Not census rows.
NOT_ADDED = {
    'South Africa|Cell C': ("MVNO rule: TechCentral ('Cell C launches 5G'): Cell C 'runs on roaming agreements with both of South Africa's "
                            "largest mobile operators rather than building its own radio network'; MTN and Vodacom are own-network operators, "
                            "not wholesale networks"),
    'Belgium|DIGI': ("not a wholesale network case: Proximus (28 Aug 2023) sells DIGI and Citymesh 'wholesale access on its mobile network' "
                     "while InSky builds DIGI's and Citymesh's own infrastructure; Belgium is a first-half country, so DIGI is for the "
                     "four-operator-limit backfill"),
    'Ghana|MTN, Telecel': "own 5G licences (Developing Telecoms, 2026), launches not yet read: inclusion rule (Shen 2026-12-10): add in the list-gap follow-up if a source shows 5G sold on their own network by 31 Dec 2026, else the check list; not NGIC retailers",
    'Retail ISPs on NBN Co': ('not added (the user\'s instruction, to keep NBN\'s hundreds of ISPs out; settled 2026-12-11 that this was '
                              'never Prof. Shen\'s rule). Comsol is a network Shen named, so its retailers get rows: Afrihost kept (fixed-wireless only)'),
}
# Notes that start with 'FWA' plus a band footnote, or put FWA after a footnote mark, are ambiguous on Wikipedia
# (the footnote may refer to one band); only a bare 'FWA' note is read as fixed-wireless only.
AMBIGUOUS_FWA = re.compile(r'^(FWA\s*†|†\s*FWA)')


def parse(path):
    d = json.load(open(path))['parse']
    soup = bs4.BeautifulSoup(d['text'], 'html.parser')
    out = []
    for h3 in soup.find_all('h3'):
        section = h3.get_text(strip=True)
        if section not in SECTIONS:
            continue
        table = h3.find_next('table')
        body = table.find('tbody') or table
        country = None
        for r in body.find_all('tr', recursive=False)[2:]:
            cells = r.find_all(['td', 'th'], recursive=False)
            if not cells:
                continue
            if cells[0].find(class_='flagicon') or (cells[0].get('rowspan') and len(cells) > 2 and not cells[0].find('table')):
                country = cells[0].get_text(' ', strip=True).replace('\xa0', ' ')
                cells = cells[1:]
            op = re.sub(r'\s*\[.*?\]', '', cells[0].get_text(' ', strip=True)).strip()
            styles = ' '.join((x.get('style') or '').lower().replace(' ', '') for c in cells[1:] for x in [c] + c.find_all(True))
            com = any('background:' + k in styles or k in styles for k in COM)
            pre = any(k in styles for k in PRE)
            dates = re.findall(r'\(\s*([A-Z][a-z]{2} \d{4})\s*\)', ' '.join(c.get_text(' ', strip=True) for c in cells[1:]))
            notes = re.sub(r'\s*\[\s*\d+\s*\]', '', cells[-1].get_text(' ', strip=True)).strip() if len(cells) > 2 else ''
            out.append(dict(wiki_section=section, country=country, operator=op,
                            wiki_status='commercial' if com else ('pre_commercial' if pre else 'unknown'),
                            wiki_launch_dates=';'.join(dates), wiki_notes=notes))
    return d['revid'], out


def main():
    revid, rows = parse(sys.argv[1])
    # First-half countries only: once Stage 3 rows are written to the panel, their countries must not count as covered.
    with open('data/5g_expansion_panel.csv') as f:
        covered = {r['country'] for r in csv.DictReader(f) if not r['batch'].startswith('coded_batch_census')}
    region_of = {c: reg for reg, cs in REGIONS.items() for c in cs}
    source = f'Wikipedia, List of 5G NR networks (revision {revid}, fetched 2026-11-26)'
    out = []
    for r in rows:
        if r['country'] in covered:
            continue
        territory = r['country'] in TERRITORIES
        region = region_of.get(r['country']) or SECTION_DEFAULT.get(r['wiki_section'], 'UNMAPPED')
        fwa_only = r['wiki_notes'].strip().upper() == 'FWA'
        first = r['wiki_launch_dates'].split(';')[0] if r['wiki_launch_dates'] else 'no date'
        if r['wiki_status'] == 'commercial':
            status, basis = 'main', f'listed as a commercial 5G network (first date {first})'
        elif r['wiki_status'] == 'pre_commercial':
            status, basis = 'pilot_only', f'listed as pre-commercial only (first date {first}); no commercial launch on the list'
        else:
            status, basis = 'check', 'no commercial/pre-commercial colour on the list; status to be researched'
        flag = FLAGS.get(f"{r['country']}|{r['operator']}", '')
        if AMBIGUOUS_FWA.match(r['wiki_notes']):
            flag = 'CHECK fixed-wireless only or mobile too: Notes column reads ' + repr(r['wiki_notes'])
        key, gsa_note, src = f"{r['country']}|{r['operator']}", '', source
        if key in GSA_MAIN:
            status, gsa_note, src = 'main', f'{GSA_MAIN[key]}: {GSA_APR}', f'{source}; {GSA_APR}'
            basis += '; moved to main because GSA confirms a 2026 commercial launch'
        if key in GSA_SA:
            gsa_note = f'{GSA_SA[key]}: {GSA_AUG}'
        if key in GSA_SA_MORE:
            gsa_note = '; '.join(x for x in (gsa_note, GSA_SA_MORE[key]) if x)
        if key in SWEEP_MAIN:
            launch, lsrc = SWEEP_MAIN[key]
            status = 'main'
            basis += f'; moved to main by the {SWEEP}: commercial launch {launch} per {lsrc}'
        if key in SWEEP_FLAGS:
            flag = '; '.join(x for x in (flag, SWEEP_FLAGS[key]) if x)
        if key in FOLLOWUP_MAIN:
            launch, lsrc = FOLLOWUP_MAIN[key]
            status, flag = 'main', ''
            basis += f'; moved to main in the follow-up pass (2026-12-11): launch {launch} per {lsrc}'
        if key in FOLLOWUP_CHECK:
            status, flag = 'check', 'CHECK: ' + FOLLOWUP_CHECK[key]
            basis += f'; moved to the check list in the follow-up pass (2026-12-11): {FOLLOWUP_CHECK[key]}'
        out.append(dict(region=region, country=r['country'], operator=r['operator'], wiki_section=r['wiki_section'],
                        territory=territory, provisional_sample_status=status,
                        sample_status_note='fixed-wireless only' if fwa_only else '',
                        qualification_basis=basis + ('; Notes column: ' + r['wiki_notes'] if r['wiki_notes'] else ''),
                        wiki_status=r['wiki_status'], wiki_launch_dates=r['wiki_launch_dates'], wiki_notes=r['wiki_notes'],
                        list_flag=flag, gsa_note=gsa_note, list_source=src))
    seen = {f"{o['country']}|{o['operator']}" for o in out}
    assert set(GSA_MAIN) | set(GSA_SA) | set(GSA_SA_MORE) <= seen, (set(GSA_MAIN) | set(GSA_SA) | set(GSA_SA_MORE)) - seen
    for a in GSA_ADD:
        key = f"{a['country']}|{a['operator']}"
        assert key not in seen, key
        assert (a['country'] in covered) == (key in GSA_ADD_IN_COVERED), key
        if key in SWEEP_MAIN:
            launch, lsrc = SWEEP_MAIN[key]
            a = dict(a, provisional_sample_status='main', list_flag='',
                     qualification_basis=a['qualification_basis'] + f'; confirmed by the {SWEEP}: commercial launch {launch} per {lsrc}')
        if key in SWEEP_CHECK:
            launch, lsrc = SWEEP_CHECK[key]
            a = dict(a, list_flag='CHECK: launch not confirmed as a dated commercial launch',
                     qualification_basis=a['qualification_basis'] + f'; {SWEEP}: {launch} per {lsrc}')
        if key in SWEEP_RENAME:
            a = dict(a, operator=SWEEP_RENAME[key],
                     qualification_basis=a['qualification_basis'] + f"; GSA's name: {a['operator']}")
        out.append(a)
    gsa_keys = {f"{a['country']}|{a['operator']}" for a in GSA_ADD}
    assert set(SWEEP_MAIN) <= seen | gsa_keys, set(SWEEP_MAIN) - seen - gsa_keys
    assert set(SWEEP_CHECK) <= gsa_keys and not set(SWEEP_CHECK) & set(SWEEP_MAIN)
    assert set(SWEEP_RENAME) <= gsa_keys, set(SWEEP_RENAME) - gsa_keys
    assert SWEEP_FWA_ONLY <= {f'{x[1]}|{x[2]}' for x in SWEEP_ADD}
    assert set(SWEEP_FLAGS) <= seen, set(SWEEP_FLAGS) - seen
    have = {f"{o['country']}|{o['operator']}" for o in out}
    for reg, country, op, status, launch, lsrc, terr, note in SWEEP_ADD:
        key = f'{country}|{op}'
        assert key not in have, key
        assert status in ('main', 'check'), key
        assert terr == (country in TERRITORIES), key
        assert (country in covered) == (key in SWEEP_IN_COVERED), key
        basis = ('not on the Wikipedia revision; ' + (f'commercial launch {launch}' if status == 'main' else
                 f'CHECK: 5G live per the source, but {launch}; not counted as a dated commercial launch'))
        out.append(dict(region=SWEEP_REGION[reg], country=country, operator=op, wiki_section='', territory=terr,
                        provisional_sample_status=status,
                        sample_status_note='fixed-wireless only' if key in SWEEP_FWA_ONLY else '',
                        qualification_basis=basis + (f' ({note})' if note else ''),
                        wiki_status='not_listed', wiki_launch_dates='', wiki_notes='',
                        list_flag='' if status == 'main' else 'CHECK: launch not confirmed as a dated commercial launch',
                        gsa_note='', list_source=f'{SWEEP}: {lsrc} (sole source)'))
        have.add(key)
    for reg, country, op, nm, wn, ssn, basis, src, flag in WHOLESALE_ADD:
        key = f'{country}|{op}'
        assert key not in have and (country in covered) == (key in WHOLESALE_IN_COVERED), key
        out.append(dict(region=reg, country=country, operator=op, wiki_section='', territory=country in TERRITORIES,
                        provisional_sample_status='main', sample_status_note=ssn,
                        qualification_basis=f'wholesale rule (Prof. Shen, 2026-12-09): {basis}', wiki_status='not_listed',
                        wiki_launch_dates='', wiki_notes='', list_flag=flag, gsa_note=GSA_APR if 'Infraco' in op else '',
                        list_source=src, network_model=nm, wholesale_network=wn))
        have.add(key)
    for reg, country, op, why in BACKFILL:
        key = f'{country}|{op}'
        assert key not in have and country in covered, key
        main_basis = BACKFILL_MAIN.get(key)
        out.append(dict(region=SWEEP_REGION[reg], country=country, operator=op, wiki_section='', territory=country in TERRITORIES,
                        provisional_sample_status='main' if main_basis else 'check', sample_status_note='',
                        qualification_basis='four-operator-limit backfill (2026-12-11): ' + (main_basis or 'inclusion to be confirmed at coding'),
                        wiki_status='not_listed' if 'Wikipedia' not in why else ('pre_commercial' if 'pre-' in why else 'commercial'),
                        wiki_launch_dates='', wiki_notes='', list_flag='' if main_basis else 'CHECK: inclusion rule not yet confirmed',
                        gsa_note='', list_source=f'four-operator-limit backfill: {why}' + ('' if 'Wikipedia' not in why else ' (revision 1379748547)')))
        have.add(key)
    assert set(BACKFILL_MAIN) <= {f'{b[1]}|{b[2]}' for b in BACKFILL}
    for o in out:
        nm = WHOLESALE_SET.get(f"{o['country']}|{o['operator']}", ('own_network', 'not_applicable'))
        o.setdefault('network_model', nm[0])
        o.setdefault('wholesale_network', nm[1])
    assert set(WHOLESALE_SET) <= have, set(WHOLESALE_SET) - have
    assert set(FOLLOWUP_MAIN) <= have, set(FOLLOWUP_MAIN) - have
    assert set(FOLLOWUP_CHECK) <= have and not set(FOLLOWUP_CHECK) & set(FOLLOWUP_MAIN)
    assert not [o for o in out if o['region'] == 'UNMAPPED'], [o['country'] for o in out if o['region'] == 'UNMAPPED']
    with open(sys.argv[2], 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    allc = {r['country'] for r in rows}
    print(f'Wikipedia revision {revid}: {len(rows)} operator rows in {len(allc)} countries/territories')
    for k, v in NOT_ADDED.items():
        print(f'wholesale rule, not added: {k}: {v[:90]}...')
    counts = {m: sum(1 for o in out if o['network_model'] == m) for m in ('own_network', 'wholesale', 'retail_on_wholesale')}
    print('network_model:', counts)
    print(f'already covered: {len(allc & covered)} countries; remaining: {len({o["country"] for o in out})} '
          f'({sum(1 for o in out if o["territory"])} territory rows)')


if __name__ == '__main__':
    main()
