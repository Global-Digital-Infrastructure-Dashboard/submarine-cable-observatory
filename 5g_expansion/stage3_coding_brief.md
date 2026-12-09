# Stage 3 coding brief (second-half census), for parallel coders

You code a batch of census operators into the 5G expansion panel, in the same format and under the same rules as the
first half. Several coders work at once, each on its own batch, so **touch only your own files**. The exception is a shared
parent whose government figure you find has changed: report it, don't edit other batches; the coordinator retrofits.

## Your files (BATCH is given in your task, e.g. `census01`)
- `5g_expansion/coded_batch_BATCH.py`: an `OPERATORS` list, `CODED_AT = '2026-12-DD'`, and a module docstring with batch
  notes (decisions, conflicts, anything a reviewer should know). New publisher domains and vendor names are registered in
  this file with `register(...)` from `schema.py`. **Never edit `schema.py`, `build_panel.py` or another batch.**
- `5g_expansion/verify_2026-12-DD_BATCH.csv`: the coding-time verification log, columns
  `operator_id,field,claim,url,result,quote_or_reason`, with result `confirmed`, `unverifiable` or `wrong`.
- `data/5g_direct/BATCH/`: copies of pages you read directly. They are gitignored and kept local.

## Read first
1. `5g_expansion/schema.py`: the constructors V/ND/R/G/S, holder types, the pension rule, owner bodies and source types.
2. `5g_expansion/coded_batch7.py` and `coded_batch5.py`: the format and level of detail to copy, including their docstrings.
3. `5g_expansion/build_panel.py`: what is validated, especially that every cited URL must be in the cached evidence or
   logged `confirmed` in a verify CSV.

## Evidence
- Search answers: `python3 5g_expansion/show.py COUNTRY` prints every cached answer and its URLs for that country. Stage 3
  keys are `cen|share|…`, `cen|ran|…`, `cen|core|…` and `cen|gov|…`. Some countries also have older `exp|…` keys for the
  first-half operators in that country, which you may use as evidence.
- Verification at coding time (required): for every value you code, read the primary page yourself (WebFetch, or a
  PDF, which you save to `data/5g_direct/BATCH/` and extract). Log one verify row per fact. Code a value only if the page
  supports it; otherwise use `ND(...)` and say why in the note. A search answer is a pointer, never a source.
- You may use WebSearch and WebFetch to find a better primary source, such as the regulator's market statistics or an
  annual report. **Do not run Perplexity or any other paid API.** If a targeted follow-up search would fill a gap, list
  it in your report and the coordinator will run it under the spend cap.
- **Never read a whole document** (researcher, 2026-12-09). For a PDF, save it to `data/5g_direct/BATCH/` and use
  `python3 5g_expansion/pdf_pages.py find FILE.pdf 'OPERATOR' 'FIELD_REGEX'` to list the matching pages. It extracts the
  text once into `FILE.pages.txt`. Then run `pdf_pages.py show FILE.pdf N [N…]` for those pages only. Don't open a
  PDF or its full text with Read or cat. For a saved HTML or text page, grep it for the operator and field
  (`grep -n -i -C3`) instead of reading it whole. Earlier batches' extractions in `data/5g_direct/census*/` can be
  searched the same way before you download again.
- **Helpers run on Haiku.** If you spawn a helper agent for mechanical work (downloading a file, extracting text,
  finding which page or URL holds a figure), set `model: "haiku"` and ask for the page numbers, URL and verbatim
  quote only. You do the judging and coding yourself, and you check every quote you use against the saved page.
- Hosts that refuse our fetches: bnamericas, datacenterdynamics, ookla, opensignal, lorientlejour, analysysmason,
  acma.gov.au PDFs. Don't retry them. If they are the only source, the fact is unverifiable.
- Never cite Wikipedia, personal LinkedIn profiles, Scribd, eSIM/travel-SIM sites, or aggregators and directories.
  Never fill a value from background knowledge.

## Field rules (Prof. Shen's decisions; see also the docstrings of coded_batch5-7)
- **share**: the regulator's published statistics first (name the report and the period); only if the regulator
  publishes nothing by operator, the operator's own report, then other sources. `year` = the period the share refers
  to. **Never compute a share by combining separate company reports** (Shen, 2026-12-08): if no single source publishes
  the share, code `share=ND(...)` and record the operator's own count in `subs`. A share computed within one regulator
  table (all operators' counts and the total from the same table) is allowed; give the counts, total and date in the note.
- **subs** (`mobile_subscribers`): `V(count_as_integer, url, note, 'YYYY-MM-DD' or 'YYYY-Qn')`, the operator's mobile
  subscriber count with its date, from the same source as the share where possible. Fill it whenever the share is ND
  for lack of a published share, and whenever you computed the share from a regulator table, so Shen can check it.
  Say in the note what the count covers (e.g. active in 90 days, IoT excluded). Otherwise optional.
- **launch** (`fiveg_launch_year`): the year paying customers could first use commercial 5G, including DSS over 4G
  spectrum. Not a trial, pilot, licence, deployment-start or 5G SA date. SA launches go in notes only, never in the
  launch year. `dedicated_launch` is optional: fill it only where a source gives it easily.
- **ran5 / ran4**: every supplier, with share `all / most / some / small / not_disclosed` taken from the source's own
  wording (quote it). A whole-network vendor share with no generation is coded to 4G only. Canonical vendor names
  (schema.VENDORS); a predecessor or counterparty (Alcatel-Lucent, NSN) is coded as the group, with the name found in
  the note.
- **core**: the vendor of the 5G core (5GC, or the NSA EPC used for 5G). **first_contract**: the date of the first 5G
  contract or agreement with any network vendor. **vendor_operates**: whether an equipment vendor runs or manages the
  network (managed services).
- **gov**: one `G(...)` row per government holder of 5% or more of the operator or of any parent in the chain, or with
  a board seat. Never sum across holders or governments, and never multiply down the chain: give each link's percentage
  in `chain`. The five holder types and the pension rule are in schema.py. `owner_body` applies to state_owned_company
  rows. `government_level` is local for a municipality or province. List holders below 5% in `gov_dropped`, or `[]`.
  State link: `stated_in_source` with its URL, or `reference_list` (data/state_holders.csv) only.
- **state_owned_company** is only for a company the state controls. A listed company in which a government holds a
  minority stake (Japan Post at 36.43%, Deutsche Telekom) is not one: code the government itself as the holder,
  `via_parent`, with each link's percentage in `chain` (precedents: Germany via DT; Japan via Japan Post → Rakuten,
  coded_batch_census02.py).
- **Pension funds**: approved funds and their rule are in schema.PENSION_FUNDS (G() fills them). For a fund not on
  the list, check the first criterion first: was it established by its own law as the fund for state employees? If yes,
  `law_coverage`, whatever the board split (precedent: LSR, Iceland, census02). If not and the government appoints only
  part of the board, `partial` (precedent: Botswana's BPOPF). Anything else is a decision for the researcher.
- **Shared parents** (Vodafone, Orange, Telefónica, América Movil, Millicom, Digicel, e&, Ooredoo, Zain, stc, MTN,
  Airtel Africa, Viettel, Liberty Latin America, VEON and others): grep `5g_expansion/coded_batch*.py` first. If the
  parent's government holders are already coded, reuse the same figures, date and source, so the panel stays
  consistent. If you find newer figures, say so in your report instead of silently diverging.
- **switches**: record a vendor switch only when a source states one. Don't search for them.
- Operator identity: `country` and `operator_name` must match the census row exactly
  (`data/5g_census_operators.csv`, columns country and operator). Use `region` from the census row and put the legal
  name in `name_note`. `sample_status='main'`, plus `sample_status_note='fixed-wireless only'` when the census row says so.
- Anything that needs a researcher decision: first check whether a rule or precedent above (or in the batch
  docstrings) already settles it; if so, apply it and list it under "precedent applied" with the precedent named.
  Only a case no rule covers goes under "new questions for the researcher": code it conservatively (ND, or the stated
  value with a DISPUTED note).
- New publisher domains: register them in your own file with `register(...)`. If a domain must also be known to an
  earlier batch (because you retrofit a shared parent there), don't edit that batch: report it and the coordinator adds
  it to schema.py.
- **Usage limits**: if a tool call fails with a Claude usage-limit or rate-limit error, stop at once. Don't wait or
  retry. Make sure your file still imports, and report what is done and what isn't.

## Finish
1. `python3 5g_expansion/build_panel.py --check` must pass. **Never run it without `--check`**, and never commit.
2. Report:
   - per operator: share, launch year, core, number of RAN rows, government rows, and which key fields are ND;
   - verify-log counts by result;
   - precedent applied (case → precedent), and new questions for the researcher;
   - follow-up searches you would run (one line each);
   - time spent.
