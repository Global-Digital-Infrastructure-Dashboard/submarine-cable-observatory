"""Seeded spot-check sample for a coded census batch (round 3 Sonnet vs Opus check, researcher 2026-12-09).

About 10 facts per batch, weighted toward fields where errors were caught before: 3 RAN share categories, 3 market
shares, 3 government stakes, 1 launch year. If a group has too few facts, the shortfall is filled from core and
first_contract. Coded values are preferred over ND, because a coded value is the claim being checked.

  python3 5g_expansion/spotcheck_sample.py census11
"""
import importlib
import random
import sys

SEED = 20261209
QUOTA = [('ran', 3), ('share', 3), ('gov', 3), ('launch', 1)]


def facts(batch):
    mod = importlib.import_module(f'coded_batch_{batch}')
    out = {g: [] for g in ('ran', 'share', 'gov', 'launch', 'fill')}
    for o in mod.OPERATORS:
        op = f"{o['country']}|{o['operator_name']}"
        for gen in ('ran5', 'ran4'):
            for r in o.get(gen) or []:
                out['ran'].append((op, gen, f"{r['vendor']} {r['share_category']}", r.get('source_url'), r.get('note', '')))
        for g, key in (('share', 'share'), ('launch', 'launch'), ('fill', 'core'), ('fill', 'first_contract')):
            v = o.get(key)
            if isinstance(v, dict):
                out[g].append((op, key, f"{v.get('status')} {v.get('value')} ({v.get('year')})", v.get('source_url'),
                               v.get('note', '')))
        for r in o.get('gov') or []:
            out['gov'].append((op, 'gov', f"{r['holder']} {r['pct']} of {r['pct_of']} ({r['basis']}, {r['as_of']})",
                               r.get('source_url'), r.get('note', '')))
    return out


def sample(batch):
    rng, F, picked, short = random.Random(SEED), facts(batch), [], 0
    for g, n in QUOTA:
        pool = sorted(F[g], key=lambda f: (('not_disclosed' in f[2]) or f[2].startswith('not_disclosed'), f[0], f[1], f[2]))
        coded = [f for f in pool if 'not_disclosed' not in f[2]]
        nd = [f for f in pool if 'not_disclosed' in f[2]]
        rng.shuffle(coded), rng.shuffle(nd)
        take = (coded + nd)[:n]
        picked += [(g,) + f for f in take]
        short += n - len(take)
    fill = sorted(F['fill'])
    rng.shuffle(fill)
    picked += [('fill',) + f for f in fill[:short]]
    return picked


if __name__ == '__main__':
    sys.path.insert(0, '5g_expansion')
    for i, (g, op, field, claim, url, note) in enumerate(sample(sys.argv[1]), 1):
        print(f'{i}. [{g}] {op} {field}: {claim}\n   {url}\n   {note[:400]}\n')
