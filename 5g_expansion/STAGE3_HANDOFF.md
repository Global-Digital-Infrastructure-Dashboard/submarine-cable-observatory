# Stage 3 handoff (census coding): read this first in a fresh session

Updated 2026-12-09. The previous session stopped because the usage limit was close.

## Done
- census01–06 are coded and committed (8511d16). `build_panel.py --check` passes with 237 operators, 244 stakes and
  453 RAN rows.
- The Perplexity searches for all 204 census main operators are cached, plus 20 round-1 follow-ups. Stage 3 spend is
  $5.29 of the $8 cap.
- The batches are re-split (`stage3_batches.py`): census11–31 hold up to 5 operators each and run 2 coders per round
  (rounds 3–13).
- New rules are in the brief: helpers run on Haiku, and coders read only matching pages using `5g_expansion/pdf_pages.py`.

## In progress (2026-12-09)
- Round 2 (census07–10) committed 3f89703: 282 operators, 278 stakes. Round-1 retrofit committed 4bc645d.
- PIFSS and FNPF added to schema.PENSION_FUNDS.
- Round-2 follow-ups FU[2]: 31 searches, run and cached ($0.18; Stage 3 total $5.46 of $8). **Not applied yet.** Apply
  them to census07–10 with a retrofit agent after round 3, keeping 2 agents at a time.
- **Round 3 running:** census11 on Sonnet, census12 on Opus. When both finish: `--check`, commit, then the spot-check
  described under Next step 2.

## Next
1. Finish round 2. Run `--check`, then commit and push to main.
2. Round 3: census11 runs on **Sonnet** and census12 on **Opus**. Then spot-check about **10 facts per batch** against
   the saved pages: about 3 RAN share categories (all/most/some/small), 3 market shares, 3 gov stakes and 1 launch year.
   Pick them with a fixed seed. Log them to `spotcheck_2026-12-DD_round3.csv` and report the results side by side. Keep
   Sonnet for coding only if its error rate holds; otherwise go back to Opus.
3. Rounds 4–13: 2 coders each. After each round, run `--check`, commit, and update this note.
4. For each round, send the user one batched list of genuinely new questions, kept separate from "precedent applied".
   Coordinator follow-up searches go in `stage3_followups.py` FU[round] and run with
   `research_searches.py --census --fu N --stage-cap 8`.

## Coder launch prompt (per batch)
General-purpose agent (model as decided above). Give it the batch name and today's date for CODED_AT and the verify-file
name. It must follow `5g_expansion/stage3_coding_brief.md` exactly, look at census01–06 for precedents, grep the coded
batches for shared parents, and touch only its own files. No paid API calls, `--check` only, and no commits. On a usage
or rate-limit error it stops immediately. Its report keeps "precedent applied" separate from "new questions" and lists
follow-up searches.

## Open questions
- From the retrofit (new, for the user): Bahrain SIO 20.31% of Beyon, where the pension rule is unsettled (its 1976 law
  excludes established government employees; the PM's order gives 8 of 15 board seats to the government). Vodafone
  Oman: unnamed Omani pension funds hold 55% between them, and none can be coded without a name. Still open: Orange
  Tunisie/Investec, Qatar Foundation.
- Round 1's coder reports (with their new questions) were in the session before last. It's unclear whether the user
  received them. The retrofit agent is meant to re-list anything still open for census03–06.
- Still held for Shen: Next-Gen Infraco, YTL Yes/DNB and the leased-network rule, the Al-Madar launch year, UCOM.

## Round 2 reports (committed 3f89703; questions sent to user 2026-12-09)
- **census08 done** (11 ops; verify: 43 confirmed / 6 unverifiable / 1 wrong; check passed at 248 ops). Telefónica sold
  the Argentina, Peru, Colombia and Chile units; Mexico's sale to OXIO was pending as of Apr 2026. Millicom bought out
  EPM's stake in UNE (Jan 2026).
  New questions:
  (1) Does ANSES-FGS (Argentina, created by Decreto 897/2007, run by ANSES) count as a government-linked fund? It is
      coded gov_appoints_board, 11.42% of Telecom Argentina. If yes, add it to PENSION_FUNDS; Argentina|Personal needs
      the same row.
  (2) Telefónica SEPI/PIF rows could become stated_in_source with board_seat yes; the governance report is unconfirmed.
  (3) FLOW Cayman vendor_operates is True (Ericsson 2016 North Caribbean managed services), but FLOW Jamaica in batch2
      is ND, so the two disagree.
  (4) The Argentina Movistar 2024 launch is flagged.
  It proposes 8 follow-up searches: Movistar AR/PE launch, Tigo GT/SV share and subs, Tigo CO RAN, FLOW managed
  services, and whether Movistar MX's sale has closed.
- **census09 done** (12 ops; verify: 64 confirmed / 12 unverifiable / 0 wrong). New questions:
  (1) Vini/OPT: government_level is national (French Polynesia is the country unit); local is arguable.
  (2) Togocom core: Nokia's PCF/SMF/SDM is in the 5G deal but never called a "5G core", so it's ND for now. Code Nokia?
  (3) The Tigo TZ 2023 launch is flagged ("launched", but no paid offer found).
  (4) Zeop launch is ND: only an unidentified local site has a date, and Arcep's Oct 2025 list omits Zeop.
  (5) SRR 5G RAN is Huawei not_disclosed, from the Conseil d'État authorisation only.
  (6) The SRR 2022 launch was read from a rendered PDF image.
  It proposes 8 follow-ups (Zeop launch, Free SN share, CE 460203, Togo state %, Telco OI and PMT shareholders,
  Yas Comores RAN, Tigo TZ launch).
- **census10 done** (12 ops; verify: 65 confirmed / 15 unverifiable / 2 wrong; check passed at 272 ops, 264 stakes).
  FNPF is coded law_coverage, so add it to PENSION_FUNDS. New questions:
  (1) Australia shares: ACMA/ACCC can't be fetched. Use the operator's own share (Optus 31.1%)? Currently ND plus subs.
  (2) Digicel Samoa launch: 2024 (Digicel release) or 2026 (GSA)? Al-Madar-type conflict.
  (3) The Digicel Bermuda 2025 launch is inferred.
  (4) The Vodafone AU 2020 launch: sites "available for customers", but no paid service stated.
  (5) TCC Tonga: the gov row has pct n/d (the Act requires a government majority). Acceptable?
  (6) Vodafone Fiji: FNPF has two rows (49% direct + 72.71% of ATH), not summed. Is that intended?
  Samoa NPF 20% is uncoded (pension rule unchecked). It proposes 10 follow-ups (Samoa NPF, Neotel owner and RAN,
  TCC %, Digicel Tonga RAN, Bermuda launch, ACMA shares, Vodafone AU core, Fiji RANs).
- **census07 done** (10 ops; verify: 77 confirmed / 5 unverifiable / 1 wrong). New questions:
  (1) Add the Temasek→Singtel→Bharti chain (Singtel 49.4% of Bharti Telecom, which holds 40.5% of Airtel) to the
      Airtel Africa opcos too? Those notes say OPEN, so a retrofit would be needed.
  (2) Seychelles Airtel 49% is a 2018 Delta Partners estimate. Keep it or ND?
  (3) The Vodacom Lesotho 2018 launch was fixed wireless for 2 enterprise customers. Accept, or find a mobile date?
  (4) The Seychelles first_contract is a 2021 Ericsson modernisation "to prepare for VoLTE and 5G". Accept?
  (5) LIC's total holding in Airtel may reach 5% (one fund shows 4.14%). Check it?
