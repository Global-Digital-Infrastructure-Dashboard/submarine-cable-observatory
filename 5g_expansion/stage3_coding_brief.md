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
- Never cite Wikipedia, personal LinkedIn profiles, Scribd, eSIM/travel-SIM sales sites, brand directories, blogs
  (company blogs of the operator itself excepted), aggregators and directories (TAdviser, TelcoBrief, stock-summary
  sites, PowerTec and the like) (Prof. Shen, 2026-12-09: use operator, regulator or trade-press sources). Never fill a
  value from background knowledge.

## New keys in every operator dict (Prof. Shen, 2026-12-09)
- `network_model`: `own_network` / `wholesale` / `retail_on_wholesale`, as in the census row's network_model column;
  `wholesale_network`: the network's name for `retail_on_wholesale`, else `'not_applicable'`; `network_model_note`: the
  source wording. A retail_on_wholesale row's 5G RAN and core are the network's vendor rows, copied with the note
  `'via <network>'` (code the network first; census32-34 put each network in the same batch as its retailers).
- `share_source`: `'regulator'` (the regulator's figure, whoever republishes it) or `'company_reported'` (the operator's
  or its parent's own stated share), whenever `share` is a value. Omit it for a not_disclosed share.
- `parent_group`: `('Group name', 'basis note')`: the top-level TELECOM group that controls the operator (majority owner,
  or consolidates it in its accounts), e.g. Orange, Vodafone, MTN; the group's own home operator gets the group name.
  `'independent'` if there is none or the controller is not a telecom group (a state, fund, family holding, or a
  conglomerate with operators in only one country: Rakuten, SoftBank Group, SK Inc., Reliance). A conglomerate that runs
  operators in more than one country is a telecom group (`'CK Hutchison'` for Three/WindTre/Drei, `'NJJ'` for Salt, eir,
  lifecell, Movistar Chile). A joint venture with two controlling owners gets both names, `'A / B (joint venture)'`
  (`'Telefónica / Liberty Global (joint venture)'`, `'Ooredoo / CK Hutchison (joint venture)'`). (Shen 2026-12-10.)
  Never a financial owner alone (Temasek, a pension fund). Brand-only partners (Vodafone partner markets) are
  not members: give the real controller and say 'brand licensed from Vodafone'. `'not_yet_collected'` if the sources read
  don't settle it. Reuse the spelling in `5g_expansion/parent_groups.py`.
- `gsa_launch_year` is filled centrally (`shen_2026_12_09.GSA_LAUNCH`); report any GSA year you find instead of coding it.

## Field rules (Prof. Shen's decisions; see also the docstrings of coded_batch5-7)
- **share**: the regulator's published statistics first (name the report and the period); only if no regulator
  figure can be found or read, the operator's own stated share (`share_source='company_reported'`; Prof. Shen,
  2026-12-09). A regulator figure always wins. No third-party share (analyst, NGO, academic, another operator's
  estimate): code ND and record the count in `subs`. (The 20 first-half `third_party` rows keep that label until the
  share-gap sweep replaces each with a regulator or company_reported figure, or ND + subs; never code a new one.) A range is ND. `year` = the period the share refers
  to. **Never compute a share by combining separate company reports** (Shen, 2026-12-08): if no single source publishes
  the share, code `share=ND(...)` and record the operator's own count in `subs`. A share computed within one regulator
  table (all operators' counts and the total from the same table) is allowed; give the counts, total and date in the note.
- **subs** (`mobile_subscribers`): `V(count_as_integer, url, note, 'YYYY-MM-DD' or 'YYYY-Qn')`, the operator's mobile
  subscriber count with its date, from the same source as the share where possible. Fill it whenever the share is ND
  for lack of a published share, and whenever you computed the share from a regulator table, so Shen can check it.
  Say in the note what the count covers (e.g. active in 90 days, IoT excluded). Otherwise optional.
- **launch** (`fiveg_launch_year`, Prof. Shen 2026-12-09): the year paying customers, business customers included
  (B2B, enterprise or FWA-first launches count), could first use the 5G service, from the operator's own announcement
  where possible, then the regulator, then trade press. DSS over 4G spectrum counts. Not a trial, pilot, licence,
  deployment-start, named test customers or a 5G SA date. Keep the exact date in the note when the source gives it.
  Where GSA gives another year, keep the rule's year and say so; GSA's goes in gsa_launch_year centrally. SA launches go in notes only, never in the
  launch year. `dedicated_launch` is optional: fill it only where a source gives it easily.
- **ran5 / ran4**: every supplier, with share `all / most / some / small / not_disclosed` taken from the source's own
  wording (quote it). A whole-network vendor share with no generation is coded to 4G only. Canonical vendor names
  (schema.VENDORS); a predecessor or counterparty (Alcatel-Lucent, NSN) is coded as the group, with the name found in
  the note.
- **core**: the vendor of the 5G core (5GC, or the NSA EPC used for 5G). A source naming 5G-only core functions (SMF,
  PCF) is enough: code the vendor and name exactly which functions the source lists (census09 Togocom). Multi-vendor
  cores: one vendor in the field, the others in the note; if sources conflict, the higher attribution tier wins
  (company over news). Log a core switch (`S('core', ...)`) only where a source says one vendor replaced another.
  **first_contract**: the date of the first 5G supply contract with any network vendor; an MoU is not a supply
  contract (note it; census11 au). A '5G-ready' upgrade of the existing network is 4G equipment: code it in ran4 (with
  its share wording), not ran5, and it is not the first 5G contract (census20 MTS, T2). **vendor_operates**: True only where a source shows the managed-services deal covers
  the current network; a deal that predates 5G and isn't shown to continue is not_disclosed (census08 FLOW Cayman,
  batch2 FLOW Jamaica).
- **gov**: one `G(...)` row per government holder of 5% or more of the operator or of any parent in the chain, or with
  a board seat. Never sum across holders or governments, and never multiply down the chain: give each link's percentage
  in `chain`. The five holder types and the pension rule are in schema.py. `owner_body` applies to state_owned_company
  rows. `government_level` is local for a municipality, province or state, and `territory` for the government of a
  non-sovereign territory or dependency that is its own census place (French Polynesia, Greenland, the Faroes, Jersey,
  Guernsey, the Isle of Man, Guam, Puerto Rico); Hong Kong and Macau SAR government stakes are territory with 'FLAG: SAR
  government' in the note. List holders below 5% in `gov_dropped`, or `[]`.
  State link: `stated_in_source` with its URL, or `reference_list` (data/state_holders.csv) only.
- **state_owned_company** is only for a company the state controls. A listed company in which a government holds a
  minority stake (Japan Post at 36.43%, Deutsche Telekom) is not one: code the government itself as the holder,
  `via_parent`, with each link's percentage in `chain` (precedents: Germany via DT; Japan via Japan Post → Rakuten,
  coded_batch_census02.py).
- **Pension funds**: approved funds and their rule are in schema.PENSION_FUNDS (G() fills them). For a fund not on
  the list, check the first criterion first: was it established by its own law as the fund for state employees? If yes,
  `law_coverage`, whatever the board split (precedent: LSR, Iceland, census02). If not and the government appoints only
  part of the board, `partial` (precedent: Botswana's BPOPF). Anything else is a decision for the researcher. A fund
  that the latest filing doesn't name can't be coded: note it (Oman's Social Protection Fund, Vodafone Oman). Census30
  (Argentina|Personal): code ANSES-FGS 11.42% of Telecom Argentina exactly as census08's Movistar AR row.
- **Latest filing wins** for every percentage; a holder's own older report (NPS 7.45% of SK Inc., Mar 2023) is kept with
  its own date until a newer filing lists it.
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
- **Inclusion of operators not on the census list** (e.g. Ghana's MTN and Telecel, own 5G licences 2026): report them;
  the coordinator adds one in the list-gap follow-up only if a source shows 5G sold on its own network by 31 Dec 2026.
- **Separate rows for merged operators** (Movistar AR / Telecom Argentina): keep the separate row until a source says the
  networks or brands merged; an operational integration goes in the note.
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
