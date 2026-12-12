# Spectrum and restrictions brief (fifth file), for parallel coders

Prof. Shen asked for `data/5g_expansion_spectrum_restrictions.csv`: every country in the expansion panel, with the
same spectrum and vendor-restriction columns as the core panel (`data/5g_operator_panel.csv`). The 93 core-panel rows
are copied by `build_spectrum.py`; you code the others for the countries in your batch (`spectrum_batches.py`).

## Your files (BATCH given in your task, e.g. `spectrum01`)
- `5g_expansion/coded_spectrum_BATCHNUM.py` (e.g. `coded_spectrum_01.py`): `CODED_AT`, a docstring with batch notes,
  `COUNTRIES` and `OPERATORS` (format below). Register new publisher domains with `register(...)` from schema.py.
- `5g_expansion/verify_2026-12-DD_BATCH.csv`: columns `operator_id,field,claim,url,result,quote_or_reason`
  (`operator_id` is the country name for a country-level fact). Every cited URL must be logged `confirmed` here. `quote_or_reason` is the page's VERBATIM text (in the original language), never a paraphrase (coordinator, 2026-12-11).
- `data/5g_direct/BATCH/`: saved pages (gitignored).
Touch nothing else. Never run `build_panel.py` or `build_spectrum.py` without `--check`; never commit.

## Format
```python
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schema import V, ND, register
CODED_AT = '2026-12-DD'
COUNTRIES = {
    'Kenya': dict(
        vendor_restriction_exists=V('no', URL, "quote showing the national regime and that no high-risk-vendor restriction applies"),
        # when 'yes': restriction_instrument_type=V(['statute'], URL, note), restriction_bindingness=V('binding', URL, note),
        # restriction_scope=V(['core', 'ran'], URL, note),
        # rip_and_replace_deadline=V([dict(element='core', deadline='2026-12-31', funding='none stated')], URL, note) or ND(reason)
        spectrum_award_mechanism=V(['auction'], URL, 'how the 5G spectrum was assigned'),   # omit if it differs by operator
    ),
}
OPERATORS = {
    'Kenya|Safaricom': dict(
        spectrum_low=ND('no source gives its sub-1 GHz holding'),
        spectrum_mid=V(dict(mhz=None, label='3.5 GHz: 60 (partial)'), URL, 'CA award notice, Jun 2024'),
        spectrum_high=V(dict(mhz=0, label='none held'), URL, 'no mmWave assigned in Kenya (regulator page)'),
        licenses=V([dict(band='3.5 GHz', award='2024-06', expiry='2039', renewal='not stated')], URL, note),
        # any COUNTRIES field may be overridden here (e.g. spectrum_award_mechanism for one operator)
    ),
}
```
Operator keys are `country|operator_name` exactly as in `data/5g_expansion_panel.csv`. Every panel operator in your
countries needs an entry, retail_on_wholesale rows included (spectrum: the wholesale network holds it, so
`V(dict(mhz=0, label='none held'), URL, 'retails on X, which holds the spectrum')` only if a source says so, else ND).

## Field rules (core panel definitions, enrich_5g_operators.py)
- **spectrum_low / mid / high**: MHz the operator holds below 1 GHz, 1-6 GHz, above 24 GHz. `label` lists the
  regulator's band names with MHz each ("700 MHz: 2x10; 800 MHz: 2x10"). `mhz` (the sum, counting 2x10 as 20) only when a
  source gives the operator's COMPLETE holding in that class; otherwise `mhz=None` and the label ends "(partial)". A sum
  of known bands is never a total. 6-24 GHz bands: mention in the note. `dict(mhz=0, label='none held')` only when a
  source says so (e.g. no mmWave was ever assigned in the country, regulator page).
  Best source: the regulator's spectrum assignment table or 5G award decision, which covers every operator at once; then
  the operator's annual report; then trade press. One country document usually fills every operator: use it.
- **licenses**: one entry per 5G spectrum licence (band, award date, expiry, renewal condition as stated), dates
  YYYY-MM-DD, or YYYY-MM / YYYY when only that is stated.
- **vendor_restriction_exists**: `yes` if a restriction on designated high-risk suppliers (Huawei, ZTE) applies to the
  operator (statute, licence condition, contract with the state, administrative designation; EU 5G Toolbox measures
  that are adopted). `no` when a source says none applies, or the source describing the national regime shows its
  instruments don't reach this operator. ND only when no source describes the national regime. When `no`, leave the
  other four restriction fields out (the builder sets them not_applicable). A proposal only: `yes` with bindingness
  `proposed` if formally proposed by government; press speculation is not a proposal.
  Good sources: the government's or regulator's own act/decision; EU Commission toolbox progress reports; trade press
  that names the instrument. For most countries without measures, a recent source on the regime is needed (e.g. a
  regulator or ministry statement, or trade press reporting the government declined to restrict Huawei). If you find
  nothing either way, ND('no source on the national regime found').
- **restriction_instrument_type** statute / contract / licence_condition / administrative_designation; **bindingness**
  binding / voluntary / proposed; **scope** core / ran / transport / management_system; **rip_and_replace_deadline** per
  element ("end of 2026" is 2026-12-31; month only = its last day), funding "none stated" if no public money.
- **spectrum_award_mechanism**: auction / comparative_selection / administrative_allocation / direct_award, for the 5G
  spectrum.

## Evidence rules (as stage3_coding_brief.md)
Read every page you cite (WebFetch, or curl to `data/5g_direct/BATCH/`); a search answer is a pointer, never a source.
Never read a whole PDF: `python3 5g_expansion/pdf_pages.py find FILE.pdf 'OPERATOR' 'MHz|GHz'` then `show` the pages.
Grep saved HTML. Earlier extractions in `data/5g_direct/*/` may already hold regulator documents: grep them first.
Banned: Wikipedia, LinkedIn, Scribd, eSIM sites, directories, blogs, aggregators (TAdviser, TelcoBrief, stock sites,
PowerTec), spectrummonitoring-type aggregators. Allowed: operator, regulator/government, trade press, GSMA/ITU/CEPT.
Hosts that refuse fetches: bnamericas, datacenterdynamics, ookla, opensignal, lorientlejour, analysysmason, acma.gov.au
PDFs: don't retry. No paid APIs. Keep it lean: ND with a reason beats a long hunt; aim for the country regime +
the regulator's 5G assignment table per country.
Helpers (if any) run on model haiku and return URL + page + verbatim quote only.
On a usage or rate-limit error: stop at once, make sure your file imports, report.

## Finish
`python3 5g_expansion/build_spectrum.py --check` must pass for your rows (other batches may still be missing; that's
fine without --strict). Report (under 300 words): per country restriction value and mechanism; how many operators have
a mid-band value / ND; verify counts; questions; follow-ups.

## Follow-up override modules (2026-12-11, user's step 5)
Follow-up batches write `coded_spectrum_fuN.py` with `OVERRIDES = True`: the same `COUNTRIES` / `OPERATORS` format, but
each entry lists only the fields it replaces (field-level merge over the earlier batch; never a new operator or country).
- Changing a country from `yes` to `no`: also set the four other restriction fields to the string `'not_applicable'`.
- Changing `yes` to ND: also set the four other restriction fields to `ND(reason)`.
- Changing ND to `yes`: give all five restriction fields (deadline may be ND).
- **'no' only where a source says no restriction applies** (user, 2026-12-11); a page that is silent, or says the country
  welcomes Chinese vendors, is ND.
- Search budget: the whole session shares 200 WebSearch calls; each coder gets the cap stated in its task. Prefer WebFetch
  of known government/operator pages over searching.
