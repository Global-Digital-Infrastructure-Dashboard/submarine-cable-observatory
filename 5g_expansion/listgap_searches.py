"""List-gap sweep (Part B, researcher decision 2026-12-08): close the gap between our operator list and GSA's
count (360 operators in 147 countries and territories with commercial public 5G, Aug 2026) with one Perplexity
search per unit, before any Stage 3 research.

Three kinds of search, all cached in data/5g_expansion_searches.jsonl under 'exp|gap|...' keys:
  place    one per ISO 3166 place we do not cover (5g_expansion/listgap_places.csv, built with pycountry 26.2.16:
           249 entries minus our places minus 6 uninhabited ones). Does any operator sell commercial 5G?
  country  one per place we cover (panel + census). Every operator selling commercial 5G there, including those the
           first half's four-operator limit skipped and those running on another operator's network.
  op       one per row Wikipedia marks pre-commercial or we hold as pilot_only/check: commercial launch since?
Nothing found here enters the list without a source that dates the commercial launch (not a trial, pilot, soft
launch or 5G SA upgrade); each new find is read at its source before it is coded.

The cap covers Part B only: the sum of every billed 'exp|gap|' line on disk (a repeated key still counts).

  python3 5g_expansion/listgap_searches.py --cap 3.25 [--followups] [--only KEY,KEY] [--dry]
"""
import argparse, csv, os, sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.join(os.getcwd(), '5g_expansion')); sys.path.insert(0, os.getcwd())
from research_searches import CACHE, EST, SYSTEM
from enrich_5g_operators import SearchCache
from pipeline_common import env_key, perplexity_search

PREFIX = 'exp|gap|'
FORMAT = ("Answer with one line per operator, in this form:\n"
          "OPERATOR | STATUS | FIRST COMMERCIAL 5G LAUNCH DATE | SERVICE | NETWORK | SOURCE URL\n"
          "STATUS is one of: commercial (generally available to paying customers), soft-launch (announced but restricted "
          "to a few customers or devices), pilot/trial, planned, none. The launch date is the first commercial 5G "
          "launch (month and year), never a trial, pilot, soft-launch or 5G standalone (SA) upgrade date; if a source "
          "gives only an SA date, say so. SERVICE is mobile, fixed-wireless only, or both. NETWORK is own (it runs its "
          "own radio network) or leased (it mainly uses another operator's or a wholesale network: name that network). "
          "Give the source URL for each line. Exclude MVNOs/resellers without their own network and private or "
          "enterprise-only networks, but list leased-network operators with NETWORK=leased.")
PLACE = ("Is commercial 5G available in {place} as of 2026? List every mobile network operator in {place} and whether "
         "it sells commercial 5G to paying customers. If no operator has launched 5G, say 'no commercial 5G found' and "
         "list any trials, licences or plans with dates.\n" + FORMAT)
COUNTRY = ("List EVERY mobile network operator in {place} that sells commercial 5G to paying customers as of 2026, "
           "including smaller, regional and new-entrant operators, fixed-wireless-only 5G providers and operators that "
           "run on another operator's or a wholesale network.{extra} Then list any operators in {place} with only a 5G "
           "soft launch, pilot or trial.\n" + FORMAT)
OP = ("Has {op} in {place} launched commercial 5G to paying customers? Wikipedia lists it as pre-commercial or pilot "
      "only. Give the date of its first commercial 5G launch with a source that dates it, or say 'not launched' and "
      "give its latest 5G status (soft launch, pilot, trial) with a date.\n" + FORMAT)
EXTRA = {'South Africa': " Say explicitly whether Cell C runs its own radio network or mainly uses MTN's/Vodacom's.",
         'Tunisia': " Check Tunisie Telecom, Ooredoo Tunisie and Orange Tunisie by name (GSA says three Tunisian operators "
                    "launched 5G in 2025)."}


def units():
    panel = list(csv.DictReader(open('data/5g_expansion_panel.csv')))
    census = list(csv.DictReader(open('data/5g_census_operators.csv')))
    wiki = list(csv.DictReader(open('data/5g_direct/stage2/wiki_ops.csv')))
    out = {}
    for r in csv.DictReader(open('5g_expansion/listgap_places.csv')):
        out[f"{PREFIX}place|{r['place']}"] = PLACE.format(place=r['place'])
    for c in sorted({r['country'] for r in panel} | {r['country'] for r in census}):
        out[f'{PREFIX}country|{c}'] = COUNTRY.format(place=c, extra=EXTRA.get(c, ''))
    ops = {(r['country'], r['operator']) for r in census
           if r['wiki_status'] == 'pre_commercial' and r['provisional_sample_status'] != 'main'
           or r['provisional_sample_status'] == 'pilot_only'
           or (r['provisional_sample_status'] == 'check' and r['wiki_status'] != 'not_listed')}
    ops |= {(r['country'], r['operator_name']) for r in panel if r['sample_status'] != 'main'}
    covered = {(r['country'], r['operator_name'].lower()) for r in panel}
    ops |= {(r['country'], r['operator']) for r in wiki if r['country'] in {p['country'] for p in panel}
            and r['status'] != 'commercial' and (r['country'], r['operator'].lower()) not in covered
            and not (r['country'] == 'Vietnam' and r['operator'] == 'MobiFone')}   # MobiFone is coded main in the panel
    for c, o in sorted(ops):
        out[f'{PREFIX}op|{c}|{o}'] = OP.format(op=o, place=c)
    return out


# Follow-ups (2026-12-08): finds whose source failed to load, was secondary (eSIM sites, blogs, directories) or gave
# no date. One search each for a primary dated source of the first commercial launch.
FU = ("{target}: when did it first launch commercial 5G that paying customers can use? Give the exact date and quote the "
      "sentence that says so from the operator's own press release, the regulator, or a dated news report, with the URL. "
      "Do not give trial, pilot, spectrum-award, deployment-start or 5G SA upgrade dates. If it has no commercial 5G "
      "launch, say 'not launched' and give its latest 5G status with a date.\n" + FORMAT)
FU_TARGETS = [
    'UCOM (Armenia)', 'Team Telecom Armenia (formerly Beeline Armenia)', 'Claro Costa Rica', 'RACSA / Grupo ICE (Costa Rica)',
    'A1 Makedonija (North Macedonia)', 'Ooredoo Algeria (Wataniya Telecom Algerie)', 'Mobilis (Algeria)',
    'Moov Africa Benin', 'Cellcard (Cambodia)', 'Beeline Uzbekistan', 'Airtel Congo (Congo-Brazzaville)', 'Claro Ecuador',
    'CNT (Ecuador)', 'Eswatini Mobile (is it the former Swazi Mobile?)', 'IT&E (Guam / Northern Mariana Islands)',
    "Moov Africa Côte d'Ivoire", "MTN Côte d'Ivoire", "Orange Côte d'Ivoire", 'Unitel (Laos)', 'Alfa (Lebanon)',
    'touch (Lebanon)', 'Rimatel (Mauritania)', 'Airtel Malawi', 'Bitel (Peru)', 'Digicel Trinidad and Tobago',
    'Digicel Samoa', 'JT (Jersey)', 'JT (Guernsey)', 'Lumitel (Burundi)', 'Comores Telecom (Comoros)', 'Yas Comores',
    'Moldtelecom (Moldova)', 'Moldcell (Moldova)', 'each mobile operator in Martinique (Orange, SFR Caraibe, Digicel, Free)',
    'each mobile operator in Guadeloupe (Orange, SFR Caraibe, Digicel, Free)', 'Orange and SFR Caraibe in French Guiana',
    'Orange Caraibe in Saint Barthelemy', 'Telco OI (Free Mobile) in Mayotte', 'each mobile operator in Paraguay (Claro, Tigo, Personal)',
    'each mobile operator in El Salvador (Tigo, Claro, Movistar, Digicel)', 'Telemor (Timor-Leste)', 'Movistar Venezuela',
    'Digitel (Venezuela)', 'Dauphin Telecom (Saint-Martin)', 'ZET-Mobile / Beeline Tajikistan',
    'each mobile operator in Cyprus (Epic, Cablenet, PrimeTel)', 'Altyn Asyr / TM Cell (Turkmenistan)',
    # round 2: strict re-match gaps in covered countries
    'Airtel Gabon and Moov Africa Gabon Telecom (Gabon)', 'Umniah (Jordan)', 'm:tel Montenegro']


# Round 3 (2026-12-08): the sweep named a launch for these, but every source it gave was unreadable to us (403, paywall,
# PDF, JS-only, or Wikipedia only). Ask for a different, readable source.
FU2 = ("{target}: did it launch commercial 5G that paying customers can use, and when? Give the exact date and quote the "
       "sentence that says so. Use a source that is publicly readable without login: the operator's own press release or "
       "website, the regulator, a government press release, or a dated news article. Do NOT cite bnamericas, "
       "datacenterdynamics, ookla, opensignal, lorientlejour, analysysmason, acma.gov.au PDFs, Wikipedia, eSIM or "
       "travel-SIM sites, or market-research report pages. Do not give trial, pilot, spectrum-award or deployment-start "
       "dates. If none exists, say 'no readable source'.\n" + FORMAT)
FU2_TARGETS = ['BSNL (India) 5G', 'Beeline Uzbekistan', 'Claro Ecuador (Conecel)', 'Alfa (Lebanon)', 'Airtel Malawi',
               'IT&E (Guam / Northern Mariana Islands)', 'Telemor (Timor-Leste)', 'Digitel (Venezuela)', 'Telecom Fiji',
               'Dauphin Telecom (Saint-Martin)', 'Moldtelecom (Moldova)', 'Telco OI / Free Mobile in Mayotte',
               'RACSA / Grupo ICE kölbi (Costa Rica)', 'Internet Rakyat (PT Telemedia Komunikasi Pratama; Indonesia) 5G FWA',
               'Pentanet (Australia) 5G fixed wireless', 'Nex-Tech Wireless (Kansas; United States)', 'Mobilis (Algeria)']


def followups():
    out = {f'{PREFIX}fu|{t}': FU.format(target=t) for t in FU_TARGETS}
    out.update({f'{PREFIX}fu2|{t}': FU2.format(target=t) for t in FU2_TARGETS})
    return out


def spent_gap():
    import json
    if not os.path.exists(CACHE):
        return 0.0
    return sum(e['search']['cost'] for e in map(json.loads, open(CACHE)) if e['key'].startswith(PREFIX))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--cap', type=float, required=True)
    ap.add_argument('--only', default='')
    ap.add_argument('--dry', action='store_true')
    ap.add_argument('--followups', action='store_true', help='also run the FU_TARGETS follow-ups')
    a = ap.parse_args()
    ap_fu = '--followups' in sys.argv
    cache, all_units = SearchCache(CACHE), units()
    if ap_fu:
        all_units.update(followups())
    kinds = {k: sum(1 for x in all_units if x.startswith(PREFIX + k + '|')) for k in ('place', 'country', 'op', 'fu', 'fu2')}
    todo = {k: p for k, p in all_units.items() if cache.get(k) is None}
    if a.only:
        want = [PREFIX + k for k in a.only.split(',')]
        missing = [k for k in want if k not in all_units]
        if missing: sys.exit(f'unknown keys: {missing}')
        todo = {k: todo[k] for k in want if k in todo}
    spent = spent_gap()
    print(f'units {kinds} = {len(all_units)}; to search now {len(todo)}; Part B spent so far ${spent:.4f}; cap ${a.cap:.2f}')
    if a.dry:
        sys.exit(0)
    if spent + len(todo) * EST > a.cap:
        sys.exit(f'would exceed cap at the ${EST} estimate')
    key = env_key('PERPLEXITY_API_KEY')

    def run(item):
        k, p = item
        if spent_gap() + EST > a.cap:
            return k, 'skipped: cap'
        try:
            cache.put(k, perplexity_search(SYSTEM, p, key), p)
            return k, 'ok'
        except Exception as e:   # logged, not retried here: perplexity_search already retries 429/5xx
            return k, f'error: {e}'
    with ThreadPoolExecutor(4) as ex:
        for k, s in ex.map(run, todo.items()):
            if s != 'ok':
                print(k, s)
    print(f'done; Part B spent from the cache file ${spent_gap():.4f}')
