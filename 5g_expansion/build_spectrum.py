"""Fifth file of the 5G expansion dataset (Prof. Shen): data/5g_expansion_spectrum_restrictions.csv, one row per panel
operator (every country in the expansion panel), with the core panel's spectrum and vendor-restriction columns
(data/5g_operator_panel.csv; definitions in enrich_5g_operators.py and 5g_expansion/spectrum_brief.md).

Sources of each row:
- Operators migrated from the core panel (core_operator_id set): the core panel's own values, copied unchanged
  (origin core_panel; its *_source columns are text, as in the core panel). A row that merges several core ids gives
  each id's value, 'id: value | id: value', when they differ.
- Every other operator: a coded_spectrum_NN.py module (origin = module name). COUNTRIES holds the national regime
  (vendor restriction fields, and spectrum_award_mechanism when it is the same for every operator); OPERATORS holds each
  operator's spectrum holdings and licences, and may override any country field. *_source is the URL; the tier comes
  from the URL's source type (company 1, government 2, anything else 3), as the core panel's attribution tiers.

Every cited URL must be in the cached evidence or logged 'confirmed' in a verify_*.csv (same rule as build_panel.py).

  python3 5g_expansion/build_spectrum.py --check     # validate and print a summary; writes nothing
  python3 5g_expansion/build_spectrum.py             # validate and write the CSV
  add --strict to fail when a panel operator or country is not yet coded
"""
import csv, glob, importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_panel
from schema import source_type

OUT = 'data/5g_expansion_spectrum_restrictions.csv'
BANDS = ('spectrum_low', 'spectrum_mid', 'spectrum_high')
RESTRICTION = ('vendor_restriction_exists', 'restriction_instrument_type', 'restriction_bindingness', 'restriction_scope',
               'rip_and_replace_deadline')
COUNTRY_FIELDS = RESTRICTION + ('spectrum_award_mechanism',)
ELEMENTS = ('core', 'ran', 'transport', 'management_system')
ENUMS = dict(vendor_restriction_exists=('yes', 'no'),
             restriction_instrument_type=('statute', 'contract', 'licence_condition', 'administrative_designation'),
             restriction_bindingness=('binding', 'voluntary', 'proposed'),
             restriction_scope=ELEMENTS,
             spectrum_award_mechanism=('auction', 'comparative_selection', 'administrative_allocation', 'direct_award'))
LIST_FIELDS = ('restriction_instrument_type', 'restriction_scope', 'spectrum_award_mechanism')
TIER = dict(company='1', government='2')
# Output columns: the core panel's, in its order.
COLS = []
for b in BANDS:
    COLS += [f'{b}_mhz', f'{b}_label', f'{b}_tier', f'{b}_source']
COLS += ['license_award_date', 'license_expiry_date', 'license_renewal_condition', 'licenses_tier', 'licenses_source']
for f in RESTRICTION + ('spectrum_award_mechanism',):
    COLS += [f, f'{f}_tier', f'{f}_source']


def modules():
    for path in sorted(glob.glob('5g_expansion/coded_spectrum_*.py')):
        yield importlib.import_module(os.path.basename(path)[:-3])


def main():
    evidence, direct = build_panel.evidence_text(), build_panel.direct_sources()
    problems = []

    def tier(url, where):
        if url not in direct and url not in evidence:
            problems.append(f'{where}: URL not in cached evidence or a verify CSV: {url}')
        try:
            return TIER.get(source_type(url), '3')
        except KeyError as e:
            problems.append(f'{where}: {e}')
            return ''

    ops = [op for mod in build_panel.batches() for op in mod.OPERATORS]
    with open('data/5g_operator_panel.csv') as f:
        core = {r['operator_id']: r for r in csv.DictReader(f)}

    countries, operators, origin = {}, {}, {}
    for mod in modules():
        if getattr(mod, 'OVERRIDES', False):
            # Follow-up modules (coded_spectrum_fuN.py, 2026-12-11): field-level replacements of earlier entries. A field
            # given here replaces the earlier one; new operators/countries are not allowed (they belong in a numbered batch).
            for c, d in mod.COUNTRIES.items():
                if c not in countries:
                    problems.append(f'{mod.__name__}: override for uncoded country {c}')
                    continue
                countries[c] = (f'{countries[c][0]}+{mod.__name__}', {**countries[c][1], **d})
            for k, d in mod.OPERATORS.items():
                if k not in operators:
                    problems.append(f'{mod.__name__}: override for uncoded operator {k}')
                    continue
                operators[k], origin[k] = {**operators[k], **d}, f'{origin[k]}+{mod.__name__}'
            continue
        for c, d in mod.COUNTRIES.items():
            if c in countries:
                problems.append(f'{mod.__name__}: country {c} coded twice')
            countries[c] = (mod.__name__, d)
        for k, d in mod.OPERATORS.items():
            if k in operators:
                problems.append(f'{mod.__name__}: operator {k} coded twice')
            operators[k], origin[k] = d, mod.__name__

    def cell(fld, x, where, out, notes):
        """Write one field (V/ND dict, or a string status) into out."""
        if isinstance(x, str):          # 'not_applicable' / 'not_yet_collected'
            vals = (x, x, x)
        elif x['status'] == 'not_disclosed':
            vals = ('not_disclosed', 'not_disclosed', 'not_disclosed')
            if x['note']:
                notes.append(f'{fld}: {x["note"]}')
        else:
            v, t = x['value'], tier(x['source_url'], f'{where} {fld}')
            if fld in LIST_FIELDS:
                v = [v] if isinstance(v, str) else v
                bad = [e for e in v if e not in ENUMS[fld]]
                if bad:
                    problems.append(f'{where} {fld}: {bad} not in {ENUMS[fld]}')
                v = '; '.join(v)
            elif fld in ENUMS and v not in ENUMS[fld]:
                problems.append(f'{where} {fld}: {v!r} not in {ENUMS[fld]}')
            elif fld == 'rip_and_replace_deadline':
                if any(e.get('element') not in ELEMENTS for e in v):
                    problems.append(f'{where} {fld}: element not in {ELEMENTS}')
                v = '; '.join(f"{e['element']}: {e['deadline']} (funding: {e.get('funding', 'none stated')})" for e in v)
            vals = (v, t, x['source_url'])
            if x['note']:
                notes.append(f'{fld}: {x["note"]}')
        out[fld], out[f'{fld}_tier'], out[f'{fld}_source'] = vals

    rows, missing_ops, missing_c = [], [], set()
    for op in ops:
        oid = f"{op['country']}|{op['operator_name']}"
        row = dict(operator_id=oid, country=op['country'], operator_name=op['operator_name'],
                   sample_status=op.get('sample_status', 'main'))
        cids = build_panel.core_ids(op.get('core_operator_id', ''))
        if cids:
            row['origin'] = 'core_panel'
            for col in COLS + ['notes']:
                vals = [(c, core[c][col]) for c in cids]
                row[col] = vals[0][1] if len({v for _, v in vals}) == 1 else ' | '.join(f'{c}: {v}' for c, v in vals)
            row['notes'] = row.pop('notes')
            row['coded_at'] = ''
            rows.append(row)
            continue
        if oid not in operators:
            missing_ops.append(oid)
        if op['country'] not in countries:
            missing_c.add(op['country'])
        if oid not in operators or op['country'] not in countries:
            continue
        cmod, cd = countries[op['country']]
        od, notes = operators[oid], []
        row['origin'] = origin[oid]
        for b in BANDS:
            x = od.get(b)
            if x is None:
                problems.append(f'{oid}: {b} missing (use ND(reason))')
                continue
            if x['status'] == 'value':
                v = x['value']
                if set(v) - {'mhz', 'label'} or not v.get('label'):
                    problems.append(f"{oid} {b}: value must be dict(mhz=number or None, label='...')")
                if v.get('mhz') is None and '(partial)' not in v.get('label', '') and v.get('label') != 'none held':
                    problems.append(f"{oid} {b}: mhz None needs '(partial)' in the label (or label 'none held')")
                t = tier(x['source_url'], f'{oid} {b}')
                row.update({f'{b}_mhz': 'not_disclosed' if v.get('mhz') is None else v['mhz'], f'{b}_label': v['label'],
                            f'{b}_tier': t, f'{b}_source': x['source_url']})
                if x['note']:
                    notes.append(f'{b}: {x["note"]}')
            else:
                row.update({f'{b}_{k}': 'not_disclosed' for k in ('mhz', 'label', 'tier', 'source')})
                if x['note']:
                    notes.append(f'{b}: {x["note"]}')
        lic = od.get('licenses')
        if lic is None:
            problems.append(f'{oid}: licenses missing (use ND(reason))')
        elif lic['status'] == 'value':
            L = lic['value']
            if not L or any(set(e) - {'band', 'award', 'expiry', 'renewal'} or 'band' not in e for e in L):
                problems.append(f"{oid} licenses: list of dict(band, award, expiry, renewal)")
            else:
                row['license_award_date'] = '; '.join(f"{e['band']}: {e.get('award', 'not_disclosed')}" for e in L)
                row['license_expiry_date'] = '; '.join(f"{e['band']}: {e.get('expiry', 'not_disclosed')}" for e in L)
                row['license_renewal_condition'] = '; '.join(f"{e['band']}: {e.get('renewal', 'not stated')}" for e in L)
            row['licenses_tier'], row['licenses_source'] = tier(lic['source_url'], f'{oid} licenses'), lic['source_url']
            if lic['note']:
                notes.append(f'licenses: {lic["note"]}')
        else:
            for k in ('license_award_date', 'license_expiry_date', 'license_renewal_condition', 'licenses_tier', 'licenses_source'):
                row[k] = 'not_disclosed'
            if lic['note']:
                notes.append(f'licenses: {lic["note"]}')
        for fld in COUNTRY_FIELDS:
            x = od.get(fld, cd.get(fld))
            if x is None and fld != 'vendor_restriction_exists' and row.get('vendor_restriction_exists') in ('no', 'not_disclosed'):
                x = 'not_applicable' if row['vendor_restriction_exists'] == 'no' else 'not_disclosed'
                if fld == 'spectrum_award_mechanism':
                    x = None
            if x is None:
                problems.append(f'{oid}: {fld} missing in COUNTRIES[{op["country"]!r}] ({cmod}) and in the operator entry')
                continue
            cell(fld, x, oid, row, notes)
        if row.get('vendor_restriction_exists') == 'no':
            bad = [f for f in RESTRICTION[1:] if row.get(f) != 'not_applicable']
            if bad:
                problems.append(f'{oid}: restriction is no, so {bad} must be not_applicable')
        row['notes'] = ' | '.join(notes)
        row['coded_at'] = getattr(sys.modules[origin[oid].split('+')[-1]], 'CODED_AT', '')
        rows.append(row)

    unknown = sorted(set(operators) - {f"{o['country']}|{o['operator_name']}" for o in ops})
    problems += [f'{origin[k]}: {k} is not a panel operator' for k in unknown]
    problems += [f'{countries[c][0]}: {c} is not a panel country' for c in sorted(set(countries) - {o['country'] for o in ops})]
    if '--strict' in sys.argv:
        problems += [f'not coded: {k}' for k in missing_ops] + [f'country not coded: {c}' for c in sorted(missing_c)]
    if problems:
        print('\n'.join(problems[:40]) + (f'\n... {len(problems) - 40} more' if len(problems) > 40 else ''))
        sys.exit(f'{len(problems)} problem(s); nothing written')
    allc = {o['country'] for o in ops}
    print(f'spectrum_restrictions: {len(rows)} rows of {len(ops)} panel operators '
          f'({sum(1 for r in rows if r["origin"] == "core_panel")} from the core panel); '
          f'{len(allc) - len(missing_c)} of {len(allc)} countries; still to code: {len(missing_ops)} operators, '
          f'{len(missing_c)} countries')
    for fld in ('vendor_restriction_exists', 'spectrum_mid_tier'):
        vals = sorted({r[fld] for r in rows})
        print(f'{fld}: ' + ', '.join(f'{v} {sum(1 for r in rows if r[fld] == v)}' for v in vals))
    if '--check' in sys.argv:
        print('check passed; nothing written')
        return
    cols = ['operator_id', 'country', 'operator_name', 'sample_status', 'origin'] + COLS + ['notes', 'coded_at']
    with open(OUT, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    print(f'{OUT}: {len(rows)} rows')


if __name__ == '__main__':
    main()
