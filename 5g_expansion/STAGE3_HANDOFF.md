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

## Interrupted (rerun)
- **Round 2 (census07–10)**: 4 Opus coders were running and had written no batch files when the session stopped. Check
  for `coded_batch_census07..10.py`. Whatever is missing must be recoded. Any pages saved in `data/5g_direct/census07..10/`
  can be reused. Under the new rules, rerun as 2 coders at a time (07+08, then 09+10).
- **Round-1 follow-up retrofit: DONE**, committed 4bc645d (stakes 244 -> 249). Coordinator to-do: add PIFSS (Kuwait,
  pension_rule both) to schema.PENSION_FUNDS, but only when no coder is running.

## Next
1. Finish round 2 and the retrofit. Run `--check`, then commit and push to main.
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
