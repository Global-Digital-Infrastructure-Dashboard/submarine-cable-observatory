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
147 countries).

  python3 5g_expansion/census_list.py WIKI_JSON OUT_CSV
WIKI_JSON: the MediaWiki parse API output (formatversion=2) for List_of_5G_NR_networks; its revid goes in list_source.
"""
import csv, json, re, sys
import bs4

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
               'Hong Kong', 'Macau', 'Guam N. Mariana Islands', 'French Polynesia', 'Greenland']
# Known list-stage questions for the inclusion rule (no research: these are what the Wikipedia row itself shows).
FLAGS = {
    'Malaysia|DNB': 'CHECK own-network/retail rule: DNB is a wholesale 5G network; Wikipedia lists CelcomDigi, Maxis, TM, '
                    'U Mobile and Yes as leasing it (only U Mobile has its own row, building its own network in 2026); '
                    'whether DNB or its retail users qualify is a researcher decision',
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
    with open('data/5g_expansion_panel.csv') as f:
        covered = {r['country'] for r in csv.DictReader(f)}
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
        out.append(dict(region=region, country=r['country'], operator=r['operator'], wiki_section=r['wiki_section'],
                        territory=territory, provisional_sample_status=status,
                        sample_status_note='fixed-wireless only' if fwa_only else '',
                        qualification_basis=basis + ('; Notes column: ' + r['wiki_notes'] if r['wiki_notes'] else ''),
                        wiki_status=r['wiki_status'], wiki_launch_dates=r['wiki_launch_dates'], wiki_notes=r['wiki_notes'],
                        list_flag=flag, gsa_note=gsa_note, list_source=src))
    seen = {f"{o['country']}|{o['operator']}" for o in out}
    assert set(GSA_MAIN) | set(GSA_SA) <= seen, (set(GSA_MAIN) | set(GSA_SA)) - seen
    for a in GSA_ADD:
        key = f"{a['country']}|{a['operator']}"
        assert key not in seen, key
        assert (a['country'] in covered) == (key in GSA_ADD_IN_COVERED), key
    out += GSA_ADD
    assert not [o for o in out if o['region'] == 'UNMAPPED'], [o['country'] for o in out if o['region'] == 'UNMAPPED']
    with open(sys.argv[2], 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    allc = {r['country'] for r in rows}
    print(f'Wikipedia revision {revid}: {len(rows)} operator rows in {len(allc)} countries/territories')
    print(f'already covered: {len(allc & covered)} countries; remaining: {len({o["country"] for o in out})} '
          f'({sum(1 for o in out if o["territory"])} territory rows)')


if __name__ == '__main__':
    main()
