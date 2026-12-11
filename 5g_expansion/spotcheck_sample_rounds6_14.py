"""10-fact spot-check sample over Sonnet batches census17-34 (rounds 6-14): 4 shares, 4 gov stakes, 2 RAN share categories
(coded, non-ND values only), at most one fact per batch, seeded."""
import sys, random
sys.path.insert(0, '5g_expansion')
from spotcheck_sample import facts
SEED = 20261211
batches = [f'census{n}' for n in range(17, 35)]
pool = {'share': [], 'gov': [], 'ran': []}
for b in batches:
    F = facts(b)
    for g in pool:
        for f in F[g]:
            if 'not_disclosed' in f[2] or ' None ' in f[2] or f[2].startswith('None'):
                continue
            pool[g].append((b,) + f)
rng = random.Random(SEED)
used, out = set(), []
for g, n in (('share', 4), ('gov', 4), ('ran', 2)):
    cand = sorted(pool[g]); rng.shuffle(cand)
    k = 0
    for c in cand:
        if c[0] in used: continue
        used.add(c[0]); out.append((g,) + c); k += 1
        if k == n: break
for o in out:
    print(' | '.join(str(x) for x in o[:6])[:330])
