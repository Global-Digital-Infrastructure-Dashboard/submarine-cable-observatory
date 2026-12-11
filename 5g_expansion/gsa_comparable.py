"""GSA-comparable count (counting only; nothing is dropped from any file). DATA_DICTIONARY.md, 'GSA reconciliation'.

GSA's free reports (Aug 2026 summary, data to 18 Aug 2026) count operators with a commercial 5G service: ~360 in 147
countries. The 2026-12-08 reconciliation (commit df427b3) applied four filters to panel + census main rows and got 357 in
147: (1) mobile only (fixed-wireless-only rows out), (2) launched by 18 Aug 2026, (3) a separate operator (merged or
absorbed operators out), (4) a full launch (soft or limited launches out). Those filters were hand lists in a one-off
script and were not carried into build_panel.py, which from 2026-12-09 counted only main / network model / merged
(390 in 154 by 2026-12-11). Restored here (user, 2026-12-11) as rules over the coded panel:

  start    main rows with network_model own_network or wholesale (retail_on_wholesale rows are reported beside the count)
  1 mobile sample_status_note starting 'fixed-wireless only'
  2 launch launch year after 2026, or a 2026 launch dated after 18 Aug 2026 (LAUNCH_2026 must date every 2026 row).
           Launch not_disclosed rows stay in, as on 2026-12-08 (counted and printed)
  3 merged note 'merged into' / 'network transferred to' / 'no retailer connected', or MERGED below
  4 soft   SOFT_LAUNCH below
"""
import datetime

CUTOFF = datetime.date(2026, 8, 18)

# Launch date of every main-sample row coded with fiveg_launch_year 2026, from its launch note (day 1 where only the month is known).
LAUNCH_2026 = {
    'Turkey|Turkcell': ('2026-04-01', 'nationwide launch 1 Apr 2026 (European Commission)'),
    'Turkey|Türk Telekom': ('2026-04-01', 'nationwide launch 1 Apr 2026 (European Commission)'),
    'Turkey|Vodafone': ('2026-04-01', 'nationwide launch 1 Apr 2026 (European Commission)'),
    'Jamaica|FLOW': ('2026-06-11', "Jamaica's first commercial 5G, 11 Jun 2026"),
    'Pakistan|Jazz': ('2026-03-19', 'launch announcement 19 Mar 2026 (Dawn); Profit 20 Mar'),
    'Pakistan|Zong': ('2026-03-19', 'Zong release, 19 Mar 2026'),
    'Indonesia|XLSmart': ('2026-02-02', 'Smartfren-brand 5G in Makassar, 2 Feb 2026'),
    'Brazil|iez!': ('2026-04-18', 'operation began 18 Apr 2026 (Teletime)'),
    'Belgium|DIGI': ('2026-01-21', 'DIGI release 21 Jan 2026 (FWA only)'),
    'Liberia|Orange Liberia': ('2026-11-03', 'Orange Liberia, 3 Nov 2026'),
    'Benin|Moov Africa Benin': ('2026-04-24', 'Ecofin: launched 24 Apr 2026'),
    'Gabon|Gabon Telecom': ('2026-10-26', 'Gabonreview: launched 26 Oct 2026'),
    'Gabon|Airtel Gabon': ('2026-10-26', 'Gabonews: official launch 26 Oct 2026'),
    'Seychelles|Airtel Seychelles': ('2026-07-03', 'press conference 3 Jul 2026 (Seychelles Nation, 4 Jul)'),
    'Costa Rica|Liberty Latin America': ('2026-03-03', 'Ericsson release, 3 Mar 2026'),
    'Cambodia|Metfone': ('2026-01-01', 'MPTC: 5G from 1 Jan 2026'),
    'Cambodia|Smart': ('2026-01-01', 'Smart Axiata release, 1 Jan 2026'),
    'Cambodia|Cellcard': ('2026-01-01', 'MPTC: 5G from 1 Jan 2026'),
    'Russia|MTS': ('2026-09-11', 'Interfax, 11 Sep 2026'),
    'Russia|MegaFon': ('2026-09-11', 'Interfax, 11 Sep 2026'),
    'Russia|Beeline': ('2026-09-11', 'Interfax, 11 Sep 2026'),
    'Russia|T2': ('2026-09-11', 'Interfax, 11 Sep 2026'),
    'Guernsey|JT': ('2026-06-17', 'JT release, 17 Jun 2026'),
    'Algeria|Djezzy': ('2026-03-01', 'TechAfrica 4 Mar 2026; announcement 1 Mar (month certain)'),
    'Mauritania|Mattel': ('2026-11-09', 'Mattel release, 9 Nov 2026'),
    'Mauritania|Chinguitel': ('2026-06-01', 'Sudatel release, 1 Jun 2026'),
    'Mauritania|Rimatel': ('2026-10-27', 'Madar, 27 Oct 2026'),
    'Tajikistan|Babilon Mobile': ('2026-08-17', 'Babilon-Mobile news item, 17 Aug 2026'),
    'Belarus|beCloud': ('2026-01-01', "beCloud CEO: 5G from 1 Jan 2026"),
    'Belarus|life:)': ('2026-04-01', 'Onliner, 1 Apr 2026'),
    'Belarus|MTS': ('2026-04-03', 'Onliner, 3 Apr 2026'),
    'South Africa|Comsol': ('2026-09-01', "first consumer services expected September 2026 (ITWeb 20 Aug); month only"),
    'South Africa|Afrihost': ('2026-09-01', "Comsol 'fully commercial in early September' (billionaires.africa); month only"),
}

# Absorbed before 18 Aug 2026 but without a 'merged into' note (core-panel rows kept as built).
MERGED = {
    'United States|UScellular': "wireless operations acquired by T-Mobile on 1 Aug 2025 (coded_batch_core9.py docstring); on the 2026-12-08 list",
}

# Soft or limited launches. The first five are the 2026-12-08 list (GSA did not count them); Stage 3 later read an official
# launch for four of them (notes below), so whether they stay out is shown as a second number.
SOFT_LAUNCH = {
    'Peru|Bitel': '2026-12-08 list; Stage 3: network launched at a gala, 1,000 antennas (Nov 2024)',
    'Comoros|Yas Comores': "2026-12-08 list; Stage 3: 'a lancé officiellement la 5G' (May 2025), Moroni first",
    'American Samoa|Bluesky': "2026-12-08 list; Stage 3: NSA network launch with Ericsson (Feb 2024)",
    'Albania|Vodafone Albania': "2026-12-08 list; Stage 3: 'rolled out the first 5G service in Albania' after the Nov 2024 licence",
    'British Virgin Islands|CCT': "2026-12-08 list; Stage 3: 'service is now available in parts of the territory' (Oct 2025)",
    'Brazil|iez!': 'added 2026-12-11: one town (Itau de Minas) through one partner ISP from 18 Apr 2026 (Teletime: a very small start)',
}
ORIGINAL_SOFT = [k for k in SOFT_LAUNCH if k != 'Brazil|iez!']


def steps(panel):
    """Return (rows, problems, lines): the comparable rows, rule problems, and the step-by-step lines to print."""
    problems = []
    main = [r for r in panel if r['sample_status'] == 'main']
    for r in main:
        if r['fiveg_launch_year'] == '2026' and r['operator_id'] not in LAUNCH_2026:
            problems.append(f"gsa_comparable.LAUNCH_2026: no date for {r['operator_id']} (2026 launch)")
    ids = {r['operator_id'] for r in panel}
    problems += [f'gsa_comparable: {k} is not a coded operator' for k in sorted((set(LAUNCH_2026) | set(MERGED) | set(SOFT_LAUNCH)) - ids)]

    def after(r):
        y = r['fiveg_launch_year']
        if not y:
            return False
        if int(y) != 2026:
            return int(y) > 2026
        return datetime.date.fromisoformat(LAUNCH_2026[r['operator_id']][0]) > CUTOFF if r['operator_id'] in LAUNCH_2026 else False

    def merged(r):
        n = r['sample_status_note']
        return n.startswith(('merged into', 'no retailer connected')) or 'network transferred to' in n or r['operator_id'] in MERGED

    cur = [r for r in main if r['network_model'] in ('own_network', 'wholesale')]
    fmt = lambda rows: f"{len(rows)} in {len({r['country'] for r in rows})}"
    lines = [f'GSA-comparable, start (main, own_network or wholesale): {fmt(cur)}']
    for label, out in (('fixed-wireless only', lambda r: r['sample_status_note'].startswith('fixed-wireless only')),
                       ('launched after 18 Aug 2026', after),
                       ('merged, transferred or no retailer connected', merged),
                       ('soft or limited launch', lambda r: r['operator_id'] in SOFT_LAUNCH)):
        gone = [r for r in cur if out(r)]
        cur = [r for r in cur if not out(r)]
        lines.append(f"  -{len(gone)} {label}: {fmt(cur)}  [{', '.join(r['operator_id'] for r in gone)}]")
    nd = [r for r in cur if not r['fiveg_launch_year']]
    soft_back = [r for r in main if r['operator_id'] in ORIGINAL_SOFT and r['network_model'] in ('own_network', 'wholesale')]
    alt = cur + [r for r in soft_back if r not in cur]
    lines.append(f"GSA-comparable: {fmt(cur)} (launch not_disclosed among them: {len(nd)}; retail_on_wholesale beside it: "
                 f"{sum(1 for r in main if r['network_model'] == 'retail_on_wholesale')}); with the 2026-12-08 soft-launch five "
                 f"counted (Stage 3 read official launches): {fmt(alt)}")
    return cur, problems, lines
