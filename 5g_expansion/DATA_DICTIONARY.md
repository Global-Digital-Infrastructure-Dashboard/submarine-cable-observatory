# 5G expansion dataset: data dictionary

Four files, written by `5g_expansion/build_panel.py` from the `coded_batch*.py` modules (rules in `schema.py`; coder
rules in `stage3_coding_brief.md`). Created 2026-12-09 with Prof. Shen's answers of that date; earlier rules are in the
`schema.py` and `build_panel.py` docstrings. The census list (`data/5g_census_operators.csv`, built by
`census_list.py`) is the list of second-half operators still to code.

**No country is ever dropped.** Every coded operator is written to all four files, China and the United States
included. Sample status and the GSA-comparable filters below only change what is counted, never what is written.

## Field pattern
Most scalar fields come as a group: `X` (the value, empty when not disclosed), `X_status` (`value` / `not_disclosed`),
`X_source_url`, `X_source_type` (`company` / `government` / `research_industry_group` / `news` / `other`, derived from
the URL's domain) and `X_note` (the verbatim quote relied on, and any flag).

## data/5g_expansion_panel.csv (one row per operator)
| column | meaning |
|---|---|
| operator_id, region, country, operator_name | `Country|Operator`; names match the census row |
| name_note | legal name and ownership line |
| core_operator_id | the core-panel id(s) migrated into this row (first half) |
| sample_status, sample_status_note | `main` / `pilot_only` / `check` (**new 2026-12-11**: a coded row moved to the census check list, kept in every file, outside the main sample: Aeronet); note `fixed-wireless only` where the 5G service is FWA only; `merged into <operator>, <Mon YYYY>` for an operator that has since merged; `network transferred to <operator>, <Mon YYYY>` where the network went to another operator (OpNet: WindTre, Aug 2024; treated as merged); `regional licence` for an operator selling 5G to the public on a regional/local licence (Veloso NET); `no retailer connected yet` for a wholesale network nobody retails on yet |
| network_model | **new 2026-12-09.** `own_network` / `wholesale` (sells 5G capacity to retailers: DNB, UNN, beCloud, Next-Gen Infraco, Comsol, NBN Co) / `retail_on_wholesale` (sells 5G to paying customers on a wholesale network) |
| wholesale_network | **new.** The network a `retail_on_wholesale` row sells on; `not_applicable` otherwise. Its 5G RAN/core rows are the network's, noted `via <network>` |
| network_model_note | source wording |
| parent_group, parent_group_note | **new.** Top-level telecom group controlling the operator (majority owner or consolidates it), e.g. Orange, Vodafone, MTN; `independent` if none or the controller is not a telecom group (state, fund, family holding, or a conglomerate with operators in one country only); a conglomerate running operators in more than one country is a group (CK Hutchison, NJJ); a joint venture with two controlling owners is `A / B (joint venture)` (Shen 2026-12-10); `not_yet_collected` if the sources read don't settle it. Brand-only partners (Vodafone partner markets) are not members; the note names the brand. Rows coded before 2026-12-09 are filled from ownership already cited (`parent_groups.py`) |
| mobile_customer_share_pct (+ _status, _year, _source_url, _source_type, _note) | share of mobile customers; `_year` = the period it refers to |
| mobile_customer_share_source | **new.** `regulator` (the regulator's figure, whoever republishes it; always wins) / `company_reported` (the operator's or its parent's own stated share, only where no regulator figure exists) / `third_party` (first-half rows coded before the rule: analyst, NGO, academic or another operator's figure; flagged for the share-gap sweep) / `not_applicable` when the share is not disclosed. Never a share computed from separate company reports |
| mobile_subscribers (+ _as_of, ...) | operator's own count with its date, where the share is ND or was computed from one regulator table |
| fiveg_launch_year (+ ...) | **rule of 2026-12-09:** the year paying customers, business customers included, could first use the 5G service, from the operator's own announcement where possible (then regulator, then trade press). Trials, pilots, licences and named test customers don't count; DSS does. Exact date in the note when given |
| gsa_launch_year, gsa_launch_year_note | **new.** The year a GSA report we hold gives for the commercial launch (`shen_2026_12_09.GSA_LAUNCH`, with the quote); `not_disclosed` otherwise. An SA launch date is never a launch year |
| dedicated_spectrum_launch_year (+ ...) | optional; filled only where a source gives it easily |
| 5g_core_vendor (+ ...) | vendor of the 5G core (5GC or the NSA EPC used for 5G); one vendor, others in the note |
| first_5g_contract_date (+ ...) | first 5G supply contract with a network vendor (an MoU is not one) |
| vendor_also_operates_network (+ ...) | a vendor runs/manages the current network (managed services) |
| 5g_ran_vendors, 4g_ran_vendors (+ _status, _note) | `Vendor (share)` list; detail in the RAN file |
| government_stakes (+ _status, _note, _below_threshold) | counted government holders (summary of the stakes file); holders below 5% without a board seat listed separately |
| vendor_switches | summary of the switches file |
| coded_at, retrofit_at, added_at, batch, spot_check | provenance |

## data/5g_expansion_gov_stakes.csv (one row per government holder; never summed, never multiplied down the chain)
Columns as in the `schema.py` docstring. `government_level` is `national` / `territory` / `local`: **territory (new
2026-12-09)** = the government of a non-sovereign territory or dependency that is its own census place (French
Polynesia for Vini/OPT; Greenland, the Faroes, Jersey, Guernsey, the Isle of Man, Guam, Puerto Rico); Hong Kong and
Macau SAR government stakes are territory and flagged. Provincial and state governments stay `local`.
`pension_rule`: `law_coverage` / `gov_appoints_board` / `both` / `partial` (partial rows are kept with
`government_linked = no` and not counted). Approved funds: `schema.PENSION_FUNDS`.

## data/5g_expansion_ran_vendors.csv, data/5g_expansion_vendor_switches.csv
One row per operator x generation x vendor (`share_category` all / most / some / small / not_disclosed, from the
source's wording), and one row per stated vendor switch (RAN or core).

## GSA reconciliation (counting only)
GSA's free reports count operators that have launched a commercial 5G service (~360 in 147 countries; Aug 2026 summary,
data to 18 Aug 2026). Our comparable count (`gsa_comparable.py`, printed by `build_panel.py --check`) starts from the
main-sample rows with `network_model` `own_network` or `wholesale` (a wholesale network counts once; `retail_on_wholesale`
rows are reported beside the count) and applies the four filters of the 2026-12-08 reconciliation: (1) mobile only
(`fixed-wireless only` rows out); (2) launched by 18 Aug 2026 (`gsa_comparable.LAUNCH_2026` dates every 2026 launch;
launch-not-disclosed rows stay in, as in 2026-12-08); (3) separate operator (`merged into`, `network transferred to`,
`no retailer connected`, and UScellular); (4) full launch (`SOFT_LAUNCH`). 2026-12-08: 357 in 147. 2026-12-11: 361 in 147
(+6 four-operator backfill: Brisanet, Unifique, Veloso NET, C Spire, Cellcom, GCI; +1 wholesale rule: beCloud; -3 Russia
MTS, MegaFon, T2, whose coded launch is 11 Sep 2026). The filters were missing from build_panel.py between 2026-12-09 and
2026-12-11, which printed 390 in 154. pilot_only and check rows are outside every count. None of this removes a row from
any file.

## data/5g_expansion_spectrum_restrictions.csv (fifth file, 2026-12-11)
One row per panel operator (all countries), built by `build_spectrum.py`. Columns are the core panel's spectrum,
licence, award-mechanism and vendor-restriction columns (definitions: enrich_5g_operators.py; coder rules:
spectrum_brief.md). `origin` is `core_panel` (93 rows copied unchanged from data/5g_operator_panel.csv; text sources)
or the `coded_spectrum_NN` module (URL sources; tier 1 company, 2 government, 3 other). Spectrum MHz is given only for
a complete holding in the class; otherwise `not_disclosed` with the known bands in the label, marked '(partial)'.
`vendor_restriction_exists` `no` makes the other restriction fields `not_applicable`. data_localization and
telecom_fdi_screening are not included.
