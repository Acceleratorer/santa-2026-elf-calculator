# Wave271 — 2027-01-02 matched alternate-start search

The exact-valid frontier remains **123,231**, and Kaggle submission **60867296**
is COMPLETE at that score. Matched-seed Triwalk runs on four source-cleared
alternate starts found no shorter row; all 128 runs finished and the merged
portfolio replayed valid across 1,000 puzzles with the frontier hash unchanged.
Cong Lu leads at **117,976**; 5,256 more savings are needed to pass.

The alternates came from the CC0 Alex v1062 dataset; current starts were matched
to its CC0 v1090 version or Apache-attributed Ozertuu rows. See
[`evals/wave271-alternate-seeds.json`](evals/wave271-alternate-seeds.json) and
[`logs/2027-01-02-wave271.md`](logs/2027-01-02-wave271.md).
Top 1 has not been reached.

# Wave270 — 2027-01-02 multiparent search and public refresh

The exact-valid frontier remains **123,231**; submission **60867296** is
COMPLETE. A source-cleared 238-row multiparent value-DAG search, five fresh
public candidate portfolios, and a public cut-and-regrow portfolio found no
strict update. The 238-row candidate is byte-identical to the frontier and
replays valid across all 1,000 puzzles. Cong Lu leads at **117,976**, so 5,256
more savings are needed to pass. Top 1 has not been reached.

Evidence: [`evals/wave270-multiparent.json`](evals/wave270-multiparent.json),
[`evals/wave270-public-refresh.json`](evals/wave270-public-refresh.json),
[`evals/wave270-cut-regrow-audit.json`](evals/wave270-cut-regrow-audit.json),
and [`milestones/2027-01-02-wave270.md`](milestones/2027-01-02-wave270.md).

# Wave267 — 2027-01-02 frontier audit

The exact-valid frontier remains **123,231** across 1,000 puzzles, and Kaggle
submission **60867296** is COMPLETE at that score. Wave267's four public
candidate CSVs and full 1,000-row cut-resynthesis search found no strict row
update. Cong Lu leads at **117,976**, so 5,256 more savings are needed to pass.
Top 1 has not been reached.

The target-only CC0 lengths table flags 73 rows and 91 instructions of
potential separation from our frontier; it contains no programs. Twenty-eight
rows overlap unresolved provenance and are excluded from the next pilot.
See [`evals/wave267-summary.json`](evals/wave267-summary.json) and
[`research/WAVE267-RESULTS.md`](research/WAVE267-RESULTS.md).

# Wave266 — 2027-01-02 one-row improvement and submission

The exact-valid frontier is **123,231**; Kaggle submission **60867296** is
COMPLETE at the same score. Cong Lu leads at **117,976** in the 13:14 UTC
snapshot, so 5,256 savings are needed to pass. Top 1 has not been reached.

Four fresh public CSVs shared one valid row improvement: `scored_0898` went
from 73 to 72 instructions. Its exact program cell matches an Apache-2.0
dataset row with Apache/Kaggle attribution. Evidence:
[Wave266 evaluation](evals/wave266-summary.json),
[source audit](evals/wave266-public-refresh.json),
[submission](evals/submission-60867296.json), and
[leaderboard](evals/leaderboard-refresh-20270102T1314Z.json).

# Wave265 — 2027-01-02 independent search

The exact-valid frontier remains **123,232**; submission **60860475** is still
COMPLETE at the same score. Cong Lu leads at **117,976** in the 12:52 UTC
snapshot, so 5,257 savings are needed to pass. Top 1 has not been reached.

An official-input-only factor-chain search produced no complete row, and a
Triwalk pass over 60 long rows found no strict update. Seven fresh public CSVs
were valid but supplied no shorter row. Kaggle also shows a later COMPLETE
123,232 [submission 60865185](evals/submission-60865185.json); its local
artifact is unavailable here.
Evidence:
[Wave265 evaluation](evals/wave265-summary.json),
[public refresh](evals/wave265-public-refresh.json),
[factor-chain search](evals/wave265-independent-factor-chain.json), and
[native optimizer](evals/wave265-native-optimizer.json),
[leaderboard](evals/leaderboard-refresh-20270102T1252Z.json).

# Wave264 — 2027-01-02 frontier improvement and submission

The exact-valid candidate is **123,232**; Kaggle submission **60860475** is
COMPLETE at the same score. Cong Lu leads at **117,976**; 5,257 savings are
needed to pass. Top 1 has not been reached.

One exact-valid public row shortened `scored_0847` from 159 to 158. Avazaku's
changelog links the matching program to Apache-2.0 source versions. Evidence:
[Wave264 evaluation](evals/wave264-summary.json),
[row and license audit](evals/wave264-public-refresh.json),
[submission](evals/submission-60860475.json), and
[leaderboard](evals/leaderboard-refresh-20270102T0935Z.json).

# Wave263 — 2027-01-02 public refresh and independent search

The exact-valid candidate remains **123,233**, with submission **60855945**
COMPLETE at the same score. Cong Lu leads at **117,976**; 5,258 savings are
needed to pass. Top 1 has not been reached.

Six fresh public portfolios exact-replayed valid and supplied zero strict row
updates. Independent input-only searches on four targets produced no complete
row, including a depth-8 extension that still left 21/31 targets without a
root option. Evidence: [Wave263 evaluation](evals/wave263-summary.json),
[public refresh](evals/wave263-public-refresh.json),
[independent search](evals/wave263-independent-search.json), and
[leaderboard](evals/leaderboard-refresh-20270102T0909Z.json).

# Wave262 — 2027-01-02 public refresh and synthesis

The exact-valid candidate remains **123,233**, and Kaggle submission
**60855945** is still COMPLETE at that score. Cong Lu leads at **117,976**,
so the verified gap is **5,257 instructions** and 5,258 savings are needed to
pass. Top 1 has not been reached.

Four newly run public portfolios exact-replayed valid at 123,233 or 123,907
and supplied zero strict row updates. The latest output from Alex Chilton's
kernel was unavailable. Independent expression-DAG synthesis on the three
largest public improvement targets found partial target decompositions but no
complete valid row program. Evidence:
[Wave262 evaluation](evals/wave262-summary.json),
[public refresh](evals/wave262-public-refresh.json),
[synthesis audit](evals/wave262-independent-synthesis.json), and
[leaderboard](evals/leaderboard-refresh-20270102T0846Z.json).

# Wave261 — 2027-01-02 current frontier and independent search

Kaggle submission **60855945** is COMPLETE at **123,233**. The submitted
candidate exact-replays valid across all 1,000 puzzles; the local artifact hash
is `3a99633ab3cf2733dc9f7a90539eae9b1366623fedce3a03fbaed17c4122304e`.
Cong Lu leads at **117,976**, a **5,257-instruction gap**; 5,258 savings are
needed to pass. Top 1 has not been reached.

Wave261's 97-file public refresh, full-frontier peephole pass, 40-row bounded
3-to-2 rewrite, and independent `scored_0399` search through three helpers
found no strict improvement. The 105 rows that reduced the previous 123,518
frontier by 285 all match Sanpier's output, and the available artifacts do not
establish their row-level licenses. Keep those rows as an unresolved submitted
benchmark and regenerate any future replacement from the official puzzles or
verified licensed sources.

Evidence: [Wave261 evaluation](evals/wave261-summary.json),
[submission](evals/submission-60855945.json),
[leaderboard](evals/leaderboard-refresh-20270102T0753Z.json), and
[independent-search target lengths](evals/wave261-target-lengths.csv).

# Wave258 — 2027-01-01 current-frontier search and public refresh

The exact-valid frontier remains **123,518** across all 1,000 puzzles. Kaggle
submission **60808431** is COMPLETE at 123,518 and matches local exact replay.
Cong Lu leads at **117,976**, leaving a **5,542-instruction gap**; 5,543
savings are needed to pass. Top 1 has not been reached.

Wave254 was rerun against the current frontier and found no strict update.
Wave255 and Wave257 used an earlier equal-score portfolio, so their results do
not claim current-frontier coverage; the Wave255 rerun stopped without a
complete report. Wave258's bounded-state pilot replayed valid with no strict
row wins. A fresh public-kernel audit also found no reusable improvement.

Evidence: [Wave258 state search](evals/wave258-state-search.json),
[public-kernel audit](evals/wave258-public-kernel-audit.json),
[Wave257 evaluation](evals/wave257-summary.json),
[submission](evals/submission-60808431.json), and
[leaderboard](evals/leaderboard-refresh-20270101T0939Z.json).

# Wave253 — 2027-01-01 value selection

The exact-valid frontier remains **123,518**; submission **60804806** is the
last confirmed COMPLETE submission at that score. Cong Lu leads at **117,976**,
a **5,542-instruction gap**; 5,543 savings are needed to pass.

Wave253 found no donor helper with positive net target-DAG savings on its
three-row panel, so the current mixed-radix donor bank is a no-go to scale.
Wave252's full unions were also longer than the incumbent. Evidence:
[`evals/wave253-summary.json`](evals/wave253-summary.json),
[`evals/wave252-summary.json`](evals/wave252-summary.json), and
[`logs/2027-01-01-wave253.md`](logs/2027-01-01-wave253.md). Next, test a search
family outside the current donor pool.

# Wave252 — 2027-01-01 value-bank search

The exact-valid frontier remains **123,518** across all 1,000 puzzles; the last
confirmed best submission, **60804806**, is COMPLETE at that score. Cong Lu
leads at **117,976**, leaving a **5,542-instruction gap**; 5,543 savings are
needed to pass. Top 1 has not been reached.

Wave251's live target relations, shared-GCD insertions, and latest user-kernel
pool supplied zero strict rows. Wave252 generated diverse constructive donors,
but even the best scheduled unions were longer than the incumbent. Evidence:
[`evals/wave251-summary.json`](evals/wave251-summary.json),
[`evals/wave252-summary.json`](evals/wave252-summary.json), and
[`logs/2027-01-01-wave252.md`](logs/2027-01-01-wave252.md). Next, select donor
helpers by target-level savings. Wave253 tested that filter and found no
positive-net helper from this bank; see
[`evals/wave253-summary.json`](evals/wave253-summary.json).

# Wave251 — 2027-01-01 targeted synthesis checks

Wave251's relation and shared-GCD pilots plus the latest user-owned candidate
pool found zero strict updates. The frontier stayed exact-valid at 123,518.
See [`evals/wave251-summary.json`](evals/wave251-summary.json) and
[`logs/2027-01-01-wave251.md`](logs/2027-01-01-wave251.md).

# Wave250 — 2027-01-01 public refresh

The exact-valid frontier remains **123,518** across all 1,000 puzzles.
Submission **60804806** is COMPLETE at 123,518 and matches local exact replay.
Cong Lu leads at **117,976**, leaving a **5,542-instruction gap**; 5,543
savings are needed to pass. Top 1 has not been reached.

Wave250's public refresh, top-team source check, and bounded incumbent factoring
pass found zero strict row updates. No new submission was made. Evidence:
[`evals/wave250-summary.json`](evals/wave250-summary.json),
[`evals/leaderboard-refresh-20270101T0730Z.json`](evals/leaderboard-refresh-20270101T0730Z.json),
and [`logs/2027-01-01-wave250.md`](logs/2027-01-01-wave250.md). Next, search a
value-diverse bank from independent target-construction trajectories with full
coverage and 48-register scheduling in the acceptance loop.

# Wave249 — 2027-01-01 search update

The exact-valid frontier remains **123,518 instructions** across all 1,000
puzzles. Submission **60800884** remains COMPLETE at that score. Cong Lu leads
at **117,976**, a **5,542-instruction gap**; 5,543 savings are needed to pass.
Top 1 has not been reached.

Wave248 and Wave249 expanded public refresh, joint-helper synthesis, and
register-aware scheduling searches without finding a strict row update. Fresh
public candidates tied or scored worse; three newly run kernels still had no
fresh outputs at the last check. The frontier replay is valid and no duplicate
submission was made. Evidence:
[`evals/wave248-summary.json`](evals/wave248-summary.json),
[`evals/wave249-summary.json`](evals/wave249-summary.json), and
[`logs/2027-01-01-wave248-249.md`](logs/2027-01-01-wave248-249.md).
Next: recheck the three running public kernels after they publish fresh output,
then pursue a new arithmetic value-generation basin.

# Wave240 — 2027-01-01 search and submission update

The exact-valid frontier remains **123,519 instructions** across all 1,000
puzzles. Submission **60794581** is COMPLETE at 123,519 and matches the exact
replay hash. Cong Lu leads at **118,087**, leaving a **5,432-instruction gap**;
5,433 savings are needed to pass. Top 1 has not been reached.

Rajan-seeded LNS, one-operation and two-operation early-cut shared-hub pilots,
and the latest Alex refresh found zero strict row updates. Nozomu's new kernel
contains only a practice-puzzle radix comparison. Tony Meta-Port was still
RUNNING without an output CSV at 01:42 UTC. All tested merged portfolios replayed
valid at 123,519. Evidence: [`evals/wave240-summary.json`](evals/wave240-summary.json),
[`logs/2027-01-01-wave240.md`](logs/2027-01-01-wave240.md), and
[`milestones/2027-01-01-wave240.md`](milestones/2027-01-01-wave240.md). Research:
[`research/WAVE240-STRUCTURAL-SEARCH.md`](research/WAVE240-STRUCTURAL-SEARCH.md).
The Rajan DAG-distance audit is in
[`evals/wave240-rajan-structural-diversity.json`](evals/wave240-rajan-structural-diversity.json).

# Wave239 — 2027-01-01 public refresh update

The exact-valid frontier remains **123,519**. The completed Lucifer X-Ray V73
output and a sweep of its X-Ray Programs dataset (76 unique CSVs, 35,062 rows)
found zero strict row updates. A targeted compaction pass over 224 Ghazaros
near-frontier candidates also found zero wins. Tony Meta-Port remained RUNNING
at 00:20 UTC; submission **60788802** remains COMPLETE at 123,519. Cong Lu leads
at **118,087**, a **5,432-instruction gap**; 5,433 savings are needed to pass.

Evidence: [`evals/wave239-xray-public-audit.json`](evals/wave239-xray-public-audit.json),
[`evals/wave239-target-pool-compaction.json`](evals/wave239-target-pool-compaction.json),
[`evals/wave239-pending-kernels.json`](evals/wave239-pending-kernels.json),
[`evals/leaderboard-refresh-20270101T0020Z.json`](evals/leaderboard-refresh-20270101T0020Z.json),
and [`logs/2027-01-01-wave239.md`](logs/2027-01-01-wave239.md).

# Wave238 — 2026-12-31 public refresh update

The exact-valid frontier remains **123,519 instructions** across all 1,000
puzzles. Submission **60788802** is COMPLETE at the same score and artifact
hash. Ghazaros Best Public and Error-Chunk both replayed validly, supplied zero
strict row updates, and emitted the same candidate CSV. Tony Meta-Port was
still RUNNING at 00:04 UTC. A separate 200-trial final-pair reassociation pilot
also found zero strict wins. Ghazaros's 10,519-program pool had no raw row
candidate shorter than the frontier; its slower compaction follow-up was
interrupted before producing a report. Cong Lu leads at **118,087**, a
**5,432-instruction gap**; 5,433 further savings are needed to pass.

Evidence: [`evals/wave238-ghazaros-refresh.json`](evals/wave238-ghazaros-refresh.json),
[`evals/wave238-pending-kernels.json`](evals/wave238-pending-kernels.json),
[`evals/wave238-ghazaros-error-chunk.json`](evals/wave238-ghazaros-error-chunk.json),
[`evals/wave238-finalpair-reassociation.json`](evals/wave238-finalpair-reassociation.json),
[`evals/wave238-ghazaros-pool-scan.json`](evals/wave238-ghazaros-pool-scan.json),
[`evals/leaderboard-refresh-20270101T0004Z.json`](evals/leaderboard-refresh-20270101T0004Z.json),
and [`logs/2026-12-31-wave238.md`](logs/2026-12-31-wave238.md). Next: recheck
Tony after it completes and exact-audit its public output.

# Wave237 — 2026-12-31 search and submission update

The exact-valid frontier remains **123,519 instructions** across all 1,000
puzzles. Kaggle submission **60788802** is COMPLETE at 123,519 and matches the
frontier SHA-256 `476e53917a8cf8b7a6f173b7bae40ed772b121da7762a05bfc773f1326c2d358`.
Cong Lu leads at **118,087**, a **5,432-instruction gap**; 5,433 further savings
are needed to pass. Top 1 has not been reached.

Wave237 tested 160 commuting DAG schedule moves across the 10 longest rows;
all were exact-valid and none shortened a row. A refresh of 14 public CSV
paths (12 unique contents) found zero strict row updates. No attributable public
kernel or discussion writeup surfaced for the current top three. Tony
Meta-Port and two Ghazaros kernels remained RUNNING at 23:18 UTC; Alex's latest
output completed and replayed with no improvement.

Evidence: [`evals/wave237-schedule-bubble.json`](evals/wave237-schedule-bubble.json),
[`evals/wave237-public-refresh-summary.json`](evals/wave237-public-refresh-summary.json),
[`evals/wave237-top3-source-audit.json`](evals/wave237-top3-source-audit.json),
[`evals/wave237-public-refresh-audit.json`](evals/wave237-public-refresh-audit.json),
[`evals/submission-60788802.json`](evals/submission-60788802.json), and
[`logs/2026-12-31-wave237.md`](logs/2026-12-31-wave237.md). Next: recheck the
three pending kernels after completion and keep pursuing a distinct synthesis
route.

# Wave236 — 2026-12-31 search update

The exact-valid frontier remains **123,519 instructions** across all 1,000
puzzles. Submission **60785657** is COMPLETE at 123,519. Cong Lu leads at
**118,087**, leaving a **5,432-instruction gap**; 5,433 more savings are
needed to pass. Top 1 has not been reached.

Wave236's single-target prefix-resynthesis pilot scanned 459 cut opportunities
on the 10 longest rows, but generated no candidate expression within its
three-instruction and positive-saving gates. There were no exact trials or
strict wins. Public searches for ranks 4–10 found no attributable source or
CSV. Tony Meta-Port remained RUNNING at 22:49 UTC.

Evidence: [`evals/wave236-single-target-resynthesis.json`](evals/wave236-single-target-resynthesis.json),
[`evals/wave236-public-source-audit.json`](evals/wave236-public-source-audit.json),
[`evals/wave236-public-refresh-audit.json`](evals/wave236-public-refresh-audit.json),
[`evals/leaderboard-refresh-20261231T2250Z.json`](evals/leaderboard-refresh-20261231T2250Z.json),
[`evals/submission-60785657.json`](evals/submission-60785657.json), and
[`logs/2026-12-31-wave236.md`](logs/2026-12-31-wave236.md). Next: recheck
Tony's public output after completion and continue testing distinct synthesis routes.

## Previous snapshot — Wave226

The exact-valid frontier remains **123,521 instructions** over all 1,000
puzzles. Submission **60784564** is COMPLETE at 123,521. Cong Lu leads at
**118,087**, leaving a **5,434-instruction gap**; top 1 has not been reached.

The public refresh and local probes found no strict row updates. Wave226
audited 16,830 late public rows, a new Alex Rudolph portfolio, Ghazaros's
Error-Chunk output, and a new Zikuanqi portfolio. It also checked 77,493
target-directed forms, 980 backward-beam jobs, and value-diverse seeds across
all 1,000 rows. Every accepted candidate replayed validly and the frontier hash
stayed `dd92205e307ac095e2b88e9955733d9513c4bb6b0e89157cb54b9ebc332cb2ea`.

Evidence: [`evals/submission-60784564.json`](evals/submission-60784564.json),
[`logs/2026-12-31-wave226.md`](logs/2026-12-31-wave226.md),
[`milestones/2026-12-31-wave226.md`](milestones/2026-12-31-wave226.md), and the
Wave226 audits under [`evals/`](evals/README.md). The next search needs new
intermediate-value construction.

# Wave225 — 2026-12-31 public refresh and targeted reheat

The exact-valid frontier remains **123,521 instructions** over all 1,000
puzzles. Submission **60779159** is COMPLETE at 123,521. Cong Lu leads at
**118,087**, a **5,434-instruction gap**; top 1 has not been reached.

Four newly updated datasets (4,000 rows) and 11 available kernel outputs (eight
unique CSVs; 8,000 rows) produced zero strict row updates. Triwalk v8 searched
the 32 longest rows and also found no strict update. Exact replay remained
valid at 123,521 with the baseline SHA-256. Evidence:
[`evals/wave225-public-refresh-audit.json`](evals/wave225-public-refresh-audit.json),
[`evals/wave225-triwalk-v8-audit.json`](evals/wave225-triwalk-v8-audit.json),
[`evals/wave225-cross-window-audit.json`](evals/wave225-cross-window-audit.json),
[`evals/wave225-staggered-schedule-audit.json`](evals/wave225-staggered-schedule-audit.json),
and [`logs/2026-12-31-wave225.md`](logs/2026-12-31-wave225.md). The staggered
schedule lowered register pressure on six rows without changing their lengths;
the schedule-seeded 60-second Triwalk reheat also found no shorter rows. The
next gate is new intermediate-value construction. See
[`evals/wave225-staggered-reheat-audit.json`](evals/wave225-staggered-reheat-audit.json).

# Wave224 — 2026-12-31 whole-DAG LNS and resubmission

The verified exact-valid frontier remains **123,521 instructions** across 1,000
puzzles. Kaggle submission **60779159** is COMPLETE at 123,521. Cong Lu remains
first at **118,087**, a **5,434-instruction gap**; top 1 has not been reached.

The public whole-DAG LNS searched all 1,000 rows with flag 16 and the 250
longest rows with flag 20. All candidates validated and exact-replayed, with
zero strict row updates. See [evals/wave224-lns-audit.json](evals/wave224-lns-audit.json),
[evals/submission-60779159.json](evals/submission-60779159.json), and
[logs/2026-12-31-wave224.md](logs/2026-12-31-wave224.md).

# Wave223 — 2026-12-31 seeded and public search (completed)

The verified exact-valid frontier is **123,521 instructions** across all
1,000 puzzles. Submission **60776534** is COMPLETE at that score; the current
leader is **Cong Lu — 118,087**, a **5,434-instruction gap**. Top 1 has not
been reached.

A fresh audit of public artifacts found three strict row updates: `scored_0622`
(149→148), `scored_0836` (169→167), and `scored_0587` (137→136). The merged
portfolio passed exact replay across all 1,000 puzzles. V19–V22, the StructSolver
probe, local Triwalk, and completed V23 found no further strict updates. Kaggle
rejected the V24 push after the account's weekly GPU quota was exhausted; V25
remains prepared locally. A later sweep of ten additional public datasets
audited 14 portfolio CSVs and found no further improvements.

Evidence: `evals/wave223-public-refresh-audit.json`,
`evals/wave223-public-refresh-latest-audit.json`,
`evals/wave223-public-next-audit.json`, `evals/wave223-v23-run.json`,
`evals/wave223-v23-audit.json`, `evals/submission-60776534.json`, and the
Wave223 records under `evals/`.
See `logs/2026-12-31-wave223.md` and `milestones/2026-12-31-wave223.md` for
the active run and next steps.

# Wave222 — 2026-12-31 public refresh and submission

The verified exact-valid frontier is now **123,525 instructions** across all
1,000 puzzles. A public refresh shortened `scored_0508` from 172 to 171.
Kaggle submission **60766292** is COMPLETE at 123,525, matching exact replay.
Portfolio SHA-256:
`aeb5bb0013bfa5c3662f26496deef03adf65f73a012421134ce6a3d14ecf58e3`.

The latest public leaderboard has **Cong Lu — 118,087** first, a
**5,438-instruction gap**; 5,439 further savings are needed to pass. Top 1
has not been reached. Three public candidates exact-replayed at 123,525; two
shared the same one-step improvement. GPU v7 completed a 734.58-second search
on `scored_0183` and found no strict update. Kaggle staff welcomes open-source
material in submissions; exact treatment of every reused public sequence is
not specifically adjudicated, so source provenance is recorded.

Evidence:
- [evals/wave222-summary.json](evals/wave222-summary.json)
- [evals/wave222-public-refresh-audit.json](evals/wave222-public-refresh-audit.json)
- [evals/submission-60766292.json](evals/submission-60766292.json)
- [evals/leaderboard-refresh-20261231T1034Z.json](evals/leaderboard-refresh-20261231T1034Z.json)
- [evals/wave221-gpu-v7-run.json](evals/wave221-gpu-v7-run.json)
- [evals/wave221-gpu-v7-report.json](evals/wave221-gpu-v7-report.json)
- [evals/wave221-summary.json](evals/wave221-summary.json)
- [milestones/2026-12-31-wave222.md](milestones/2026-12-31-wave222.md)
- [logs/2026-12-31-wave221.md](logs/2026-12-31-wave221.md)
- [logs/2026-12-31-wave222.md](logs/2026-12-31-wave222.md)

# Wave221 — 2026-12-31 frontier checkpoint

The prior frontier was **123,526** at Kaggle submission **60762213**. The
Wave222 update below shortens one additional row.

# Wave220 — 2026-12-31 targeted reheats and resubmission

Wave220 ran a 15-second triwalk pass over 212 rows in the 150–199 instruction
band, then 300-second reheats on the three Wave216 movers (`scored_0204`,
`scored_0381`, `scored_0708`) and the repeatedly improved rows `scored_0040`
and `scored_0468`. Every result replayed validly and all passes found **0
strict updates**. The exact-valid frontier remains **123,534 instructions**
with SHA-256
`f01d2794545a052b9ae9250dc5e886f2c6fb229da3fcb249edd346ff640f3cf4`.

The best portfolio was resubmitted as Kaggle **60731465**, which is COMPLETE at
**123,534**. The public leader is still **Cong Lu — 118,087**, leaving a
5,447-instruction gap; top 1 has not been reached.

The GPU runner now points at the public input dataset after fixing a stale
private-slug glob. Version 2 is queued and has no output to audit yet.

Evidence: `evals/wave220-summary.json`, `evals/wave220-audit.json`,
`evals/submission-60731465.json`, `evals/wave220-gpu.json`, and
`logs/2026-12-31-wave220.md`.

# Wave218 — 2026-12-31 late refresh and solver probes

Wave218 audited the latest public datasets and kernels, including a late refresh
of seven candidate portfolios plus the decompressed Prvsiyan program bank. The
audit covered more than 7,000 candidate rows and found **0 strict exact-valid
updates** over Wave217. An independent SOL arithmetic pass ran 72 bounded
searches across 24 register-pressure and lineage-diversity puzzles; all outputs
replayed validly and found **0 strict updates**. The verified portfolio remains
**123,534 instructions** across 1,000 puzzles, with SHA-256
`f01d2794545a052b9ae9250dc5e886f2c6fb229da3fcb249edd346ff640f3cf4`.

The best authorized submission is Kaggle **60726268**, COMPLETE at **123,534**.
The fresh public leaderboard still shows **Cong Lu — 118,087** in first place,
so top 1 has not been reached. A Hansen 40-row run is still active (30/40
completed, 0 strict wins), and the private GPU search kernel remains queued; the
GPU result is not trusted until its output is downloaded and exact-audited.

Evidence: `evals/late-refresh-audit.json`,
`evals/late-prvsiyan-json-audit.json`, `evals/late-hazard-audit.json`,
`evals/wave218-sol-pass.json`, and `logs/2026-12-31-wave218.md`.

# Wave217 — 2026-12-30 public refresh and resubmission

Wave217 refreshed ten Kaggle dataset families and ran Ross value-set, seeded anneal, and slack anneal searches over the 120 longest rows. All exact audits found **0 strict updates** over Wave216. The verified portfolio remains **123,534 instructions** across 1,000 puzzles, with SHA-256 `f01d2794545a052b9ae9250dc5e886f2c6fb229da3fcb249edd346ff640f3cf4`. Kaggle submission **60726268** is COMPLETE at **123,534**. The current public leader is **118,087**, leaving a **5,447-instruction gap**; top 1 has not been reached.

Evidence: `evals/wave217-summary.json`, `evals/replay-20261230-wave217.json`, `evals/submission-60726268.json`, `evals/wave217-all-public-audit.json`, `evals/wave217-anneal-audit.json`, and `logs/2026-12-30-wave217.md`.

# Santa 2026 — The Elf Calculator

A small Python toolkit for checking arithmetic programs, comparing public
portfolios, and rebuilding the shortest valid program for each puzzle.

## Previous verified frontier — 2026-12-30 (Wave216)

Wave216 audited fresh public dataset and kernel refreshes. Gamerd's Triwalk output and Alex's Rudolph dataset supplied three strict exact-valid row reductions: `scored_0204` (188 to 187), `scored_0381` (188 to 184), and `scored_0708` (133 to 132), saving six instructions. The best exact-valid portfolio is now **123,534 instructions** across all 1,000 scored puzzles. Kaggle submission **60723606** is COMPLETE at **123,534**, matching exact replay.

- Portfolio: `work/wave216-kernel-merge-v2.csv`
- SHA-256: `f01d2794545a052b9ae9250dc5e886f2c6fb229da3fcb249edd346ff640f3cf4`
- Replay: `evals/replay-20261230-wave216-v2.json`
- Dataset audit: `evals/wave216-dataset-audit.json`
- Kernel audit: `evals/wave216-kernel-audit-v2.json`
- Summary: `evals/wave216-summary.json`
- Submission: `evals/submission-60723606.json`
- Log: `logs/2026-12-30-wave216.md`

The current public leader snapshot is **118,087** (lower is better), leaving a **5,447-instruction** gap. Top 1 has not been reached.

## Previous verified frontier — 2026-12-30 (Wave212)

Fresh Jinusun register-wall and Omralinovtllama kernel outputs supplied two strict exact-valid row reductions over the Wave210 portfolio. Wave213 retained this frontier after fresh negative audits and native search. See `evals/wave212-summary.json`, `evals/replay-20261230-wave212.json`, and `logs/2026-12-30-wave212.md`.

## Previous verified frontier — 2026-12-30 (Wave211)

Wave211 retained the 123,542 frontier after negative audits and resubmitted it as Kaggle submission 60713844. See `evals/wave211-negative-audit.json` and `logs/2026-12-30-wave211.md`.

## Previous verified frontier - 2026-12-29 (Wave192)

Alex's completed Rudolph kernel supplied two strict exact-valid row reductions: `scored_0468` (138 to 135) and `scored_0827` (164 to 163), saving four instructions. The best exact-valid portfolio is **123,568 instructions** across all 1,000 scored puzzles. Kaggle submission **60655867** is COMPLETE at **123,568**, matching local replay. Output SHA-256: `e75ab0d5caf0ee11460fcc5231407290df7a5a4d235c1539baa212cc25128e65`.

Evidence: `evals/wave192-alex17-audit.json`, `evals/submission-60655867.json`, and `logs/2026-12-29-wave192.md`.

## Previous verified frontier - 2026-12-28 (Wave186)

The refreshed Helloromiro graph merge supplied one strict exact-valid row reduction on `scored_0900`, improving 145 to 144 instructions. The best exact-valid portfolio is **123,572 instructions** across all 1,000 scored puzzles. Kaggle submission **60622428** is COMPLETE at **123,572**, matching local replay. Output SHA-256: `ff3d2f95ea4244c045e5df5e26066927bb4797b388658d21fb164515a7baec24`.

Evidence: `evals/wave186-helloromiro-audit.json`, `evals/submission-60622428.json`, and `logs/2026-12-28-wave186.md`.

The current public leader is **118,117**; the gap is **5,455 instructions**.

## Previous verified frontier - 2026-12-28 (Wave177)

Fresh Kaggle artifacts supplied one strict exact-valid row reduction on `scored_0293`, improving 171 to 170 instructions and saving one instruction. The best exact-valid portfolio is **123,573 instructions** across all 1,000 scored puzzles. Kaggle submission **60619223** is COMPLETE at **123,573**, matching local replay. Output SHA-256: `81eabe29219da71ae6fb164e58a3bc803daf382f796478a81ce7b392a1f40cee`.

Evidence: `evals/wave177-public-audit.json`, `evals/submission-60619223.json`, and `logs/2026-12-28-wave177.md`.

The current public leader is **118,117**. The gap is **5,456 instructions**; top 1 is not reached.

## Previous verified frontier - 2026-12-28 (Wave176)

External Kaggle state exposed a new `best_now40.csv` public refresh. It supplied
one strict exact-valid row reduction on `scored_0150`, improving 153 to 150
instructions and saving three instructions. The best exact-valid portfolio is
**123,574 instructions** across all 1,000 scored puzzles. Kaggle submission
**60610649** is COMPLETE at **123,574**, matching local replay. Output SHA-256:
`7ab08c10f0c0f99d506afbdbb045bee82820c5d9210e03496440612d1604ddb7`.

Evidence: `evals/wave176-public-audit.json`,
`evals/submission-60610649.json`, and `logs/2026-12-28-wave176.md`.

The current public leader is `Cong Lu` at **118,117**. The gap is **5,457
instructions**; top 1 is not reached.
## Previous verified frontier — 2026-12-22 (Wave140)

The best exact-valid portfolio is **124,111 instructions** across all 1,000 scored puzzles. Wave140's fresh public-kernel audit shortened 12 rows by 14 instructions, all from Dennis6886's public merge. Full exact replay passed at SHA-256 `4d6e11e3c20bf58ca21671bcc85f2033714294755ecd2740d79b257473478054`. Kaggle submission **60286676** is COMPLETE at **124,111**, matching the replay.

The 17:03 UTC leaderboard snapshot has `Isaiah @ Tufa Labs` first at **119,119**: the gap is **4,992**, and **4,993** savings are needed to pass. Top 1 is not reached. Follow-up audits of 11 recent kernel outputs and seven fresh dataset artifacts found no more strict updates. Register ordering and target-DAG construction pilots also found no improvements. Prize eligibility for reused public instruction sequences remains unresolved.

Evidence: `evals/wave140-summary.json`, `evals/wave140-public-kernel-audit.json`, `evals/wave140-public-kernel-audit2.json`, `evals/wave140-public-dataset-audit.json`, `evals/wave140-register-order-search.json`, `evals/replay-20261222-wave140.json`, `evals/submission-60286676.json`, `evals/leaderboard-refresh-20261222T1703Z.json`, and `evals/current-baseline.json`.

## Previous verified frontier — 2026-12-21 (Wave129)

Wave129 reached **124,156** after one strict row reduction. Kaggle submission **60226030** completed at the replayed score. Wave130 later lowered it by one instruction.

Evidence: `evals/wave129-summary.json`, `evals/replay-20261221-wave129.json`, and `evals/submission-60226030.json`.

## Earlier verified frontier — 2026-12-21 (Wave127)

Wave127 reached **124,160**. Wave128 and Wave129 later lowered that frontier by four instructions. See `evals/wave127-summary.json` and `evals/submission-60221630.json`.

## Previous verified frontier — 2026-12-21 (Wave123)

Wave123 audited four refreshed public portfolios and three native outputs without further strict row updates. The exact-valid frontier remained **124,165**; submission **60207840** completed at that score. Wave127 later improved it by five instructions.

Evidence: `evals/wave123-audit.json`, `evals/wave123-native-audit.json`, and `evals/submission-60207840.json`.

## Previous verified frontier — 2026-12-21 (Wave121)

Wave121 completed the full local search without a strict update and submitted the 124,175 frontier as Kaggle **60204828**. Its record is retained in `logs/2026-12-21-wave121.md` and the corresponding Wave121 evaluation files.

## Previous verified frontier — 2026-12-20 (Waves108–112)

The best exact-valid portfolio is **124,175 instructions** across all 1,000 scored puzzles. Wave108 shortened scored_0154 from 143 to 141 and scored_0826 from 186 to 185, saving three instructions. Waves109–112 found no further row updates. Wave111 audited 22 unique complete CSVs and 34 Lucifer partial patch files covering 2,826 rows. Wave112 checked the refreshed Ishank dataset and Alex Chilton's completed register allocator output: two unique complete candidates, zero invalid rows, and zero strict updates. Kaggle submission **60171795** is COMPLETE at **124,175**, matching exact replay and SHA-256 5aec2d9945234264d90935afb7ac759aaa5b031aa2e0a03def46814245d4ab0f. The 15:07 UTC CLI leader wata is at **119,366**, leaving a **4,809-instruction** gap; at least 4,810 more instructions must be removed to pass. Top 1 is not reached.

Evidence: evals/live-refresh-20261220-wave108.json through evals/live-refresh-20261220-wave112.json, evals/lucifer-partial-audit-20261220-wave111.json, evals/replay-20261220-wave112.json, evals/submission-60171795.json, evals/leaderboard-refresh-20261220T1507Z.json, and evals/current-baseline.json.

## Previous verified frontier — 2026-12-20 (Waves100–107)

The best exact-valid portfolio remains **124,178 instructions** across all 1,000 scored puzzles. Wave101 shortened `scored_0038` from 136 to 134. Waves100 and 102–107 found no further row updates. Wave107 audited 14 unique complete candidate CSVs from eight refreshed public datasets and kernel outputs; Leo's 100 register variants also replayed valid with no strict update. Kaggle submission **60160738** is COMPLETE at **124,178**, matching exact replay and SHA-256 `22e367975d261c096b89e45652a310561642984b1b79ed7873d798aece8a5590`. The current CLI leader `wata` is at **119,366**, leaving a **4,812-instruction** gap. Top 1 is not reached.

Evidence: `evals/live-refresh-20261220-wave107.json`, `evals/replay-20261220-wave107.json`, `evals/submission-60160738.json`, `evals/leaderboard-refresh-20261220T1217Z.json`, and `evals/current-baseline.json`.

## Previous verified checkpoints

- **Wave83:** Submission **60112477** completed at 124,207; the bounded native
  search produced no complete candidate. See
  [`evals/native-optimizer-20261219-wave83.json`](evals/native-optimizer-20261219-wave83.json)
  and [`evals/submission-60112477.json`](evals/submission-60112477.json).
- **Wave82:** One strict reduction on `scored_0934` (133→132) produced a
  124,207 frontier. Submission **60111108** is recorded in
  [`evals/current-baseline.json`](evals/current-baseline.json), and the later
  Wave83 submission matches that frontier. See
  [`evals/live-refresh-20261219-wave82-final.json`](evals/live-refresh-20261219-wave82-final.json)
  and [`evals/submission-60112477.json`](evals/submission-60112477.json).
- **Wave81:** No strict updates; submission **60109844** completed at 124,208.
  See [`evals/live-refresh-20261219-wave81-summary.json`](evals/live-refresh-20261219-wave81-summary.json)
  and [`evals/submission-60109844.json`](evals/submission-60109844.json).
- **Wave80:** One strict reduction on `scored_0206` (140→139) produced 124,208;
  submission **60108126** completed at that score. See
  [`evals/replay-20261219-wave80.json`](evals/replay-20261219-wave80.json)
  and [`evals/submission-60108126.json`](evals/submission-60108126.json).

## 2026-12-18 21:17 UTC — verified best resubmission 60079412

The exact-valid 124,309 frontier was replayed again across all 1,000 scored
puzzles and resubmitted as Kaggle **60079412**. Kaggle returned **COMPLETE**
with public score **124,309**, matching the local replay. This is an authorized
resubmission of **60077980**; output SHA-256 remains
`7eea050f072034af11e39696434bfb3fca389d784864bd3034803e74f2f64b1b`.

Evidence: `evals/submission-60079412.json` and `evals/current-baseline.json`.

## 2026-12-18 wave64 negative control

The new Akib register-analysis output and the built-in `prune_redundant_target_branches` optimizer were exact-validated across the 1,000-puzzle frontier. Both supplied **0 strict updates**, so the valid output stayed byte-identical at **124,312**. One Ghazaros worker kernel remains pending. Evidence: `evals/live-refresh-20261219-wave64.json` and `evals/current-baseline.json`.

## 2026-12-18 wave63 negative control

Ten fresh outputs from the Sharad v167 forks, Akib double-deletion search, Jinusun register-wall atlas, and related refreshes were exact-audited against the **124,312** frontier. All accepted rows were valid; there were **0 strict updates**, so the rebuilt output stayed byte-identical and no duplicate submission was made. One Ghazaros worker kernel was still running at audit time. Evidence: `evals/live-refresh-20261219-wave63.json` and `evals/current-baseline.json`.

## 2026-12-18 wave62 negative control

Eight fresh public candidate outputs and a native `elfopt-goodpjw16.exe` probe over the 250 longest rows were exact-audited against the **124,312** frontier. All accepted rows were valid; both paths supplied **0 strict updates**, so the output stayed byte-identical and no duplicate submission was made. Evidence: `evals/live-refresh-20261219-wave62.json` and `evals/current-baseline.json`.

## 2026-12-18 wave61 negative control

Twenty fresh candidate files from the completed kernel refresh were exact-audited against the **124,312** wave60 frontier. All accepted rows were valid; there were **0 strict updates**, so the rebuilt output stayed byte-identical at **124,312** and no duplicate submission was made. Evidence: `evals/live-refresh-20261219-wave61.json` and `evals/current-baseline.json`.

## 2026-12-18 wave60 frontier and submission

The wave60 refresh supplied two strict exact-valid reductions: `scored_0576` (152→151) and `scored_0760` (97→96), lowering the verified frontier from **124,314** to **124,312 instructions** across all 1,000 scored puzzles. Kaggle submission **60074289** is COMPLETE at public score **124,312**, matching exact replay. Output SHA-256: `9118d94c50cb67d78855c9185206f6a2fdefe861bd0fd877c258c1334cd2419f`.

The 18:19 UTC Kaggle CLI snapshot places `wata` first at **119,490**, `67` second at **119,500**, and `KaizaburoChubachi` third at **120,300**; the verified local gap is **4,822 instructions** and top 1 remains unreached. Evidence: `evals/live-refresh-20261219-wave60.json`, `evals/submission-60074289.json`, `evals/leaderboard-refresh-20261218T1819Z.json`, and `evals/current-baseline.json`.

## 2026-12-18 wave59 frontier and submission

Dennis's public program portfolio supplied one strict exact-valid reduction: `scored_0105` (139→138), lowering the verified frontier from **124,315** to **124,314 instructions** across all 1,000 scored puzzles. Kaggle submission **60072352** is COMPLETE at public score **124,314**, matching exact replay. Output SHA-256: `810959d5b769e50ccfd517aeea314de30990e8b878341e43fbceff079adfdfb7`.

The 17:25 UTC Kaggle CLI snapshot places `wata` first at **119,490**, `67` second at **119,500**, and `KaizaburoChubachi` third at **120,300**; the verified local gap is **4,824 instructions** and top 1 remains unreached. Evidence: `evals/live-refresh-20261218-wave59.json`, `evals/leaderboard-refresh-20261218T1725Z.json`, and `evals/current-baseline.json`.

## 2026-12-18 authorized best-frontier resubmission

The verified wave56 frontier was replayed at **124,315 instructions** across all 1,000 scored puzzles and submitted as Kaggle **60068894**. Kaggle marked it **COMPLETE** at public score **124,315**, matching the local replay; it is an authorized resubmission of **60065840**. Output SHA-256: `79ea79dfb3de0ad9d2c00d00fdd945427fd2b208c30a1d962e132cf5aae4251d`.

The 15:51 UTC Kaggle CLI snapshot places `wata` first at **119,490** and `67` second at **119,500**; the verified local gap is **4,825 instructions** and top 1 remains unreached. Evidence: `evals/submission-60068894.json`, `evals/leaderboard-refresh-20261218T1551Z.json`, and `evals/current-baseline.json`.

## 2026-12-18 wave58 negative control

The new `lucifer19/santa-2026-the-elf-calculator-x-ray` kernel was audited across 27 exact candidate files. All accepted rows were valid, but there were **0 strict updates**; the rebuilt output stayed byte-identical at **124,315**. Evidence: `evals/live-refresh-20261218-wave58.json` and `evals/current-baseline.json`.

## 2026-12-18 wave57 negative control

Five fresh public outputs were exact-audited against the **124,315** frontier. All selected rows were valid and supplied **0 strict updates**; the rebuilt output stayed byte-identical to wave56. Evidence: `evals/live-refresh-20261218-wave57.json` and `evals/current-baseline.json`.

## 2026-12-18 wave56 frontier and submission

Goodpjw's refreshed deep-rebuild portfolio supplied one strict exact-valid reduction: `scored_0359` (102→101), lowering the verified frontier from **124,316** to **124,315 instructions** across all 1,000 scored puzzles. Kaggle submission **60065840** is COMPLETE at **124,315**, matching exact replay. Output SHA-256: `79ea79dfb3de0ad9d2c00d00fdd945427fd2b208c30a1d962e132cf5aae4251d`.

The 14:21 UTC Kaggle CLI snapshot places `wata` first at **119,490**; the verified local gap is **4,825 instructions** and top 1 remains unreached. Evidence: `evals/live-refresh-20261218-wave56.json`, `evals/leaderboard-refresh-20261218T1421Z.json`, and `evals/current-baseline.json`.

## 2026-12-18 waves52–54 negative controls

Wave52 and wave53 exact-audited twelve fresh public portfolios and fork outputs; all selected rows were valid with **0 strict updates** over 124,316. A wave54 native `elfopt-latest.exe` run over the 200 longest rows also found **0 strict updates** and remained byte-identical. Evidence: `evals/live-refresh-20261218-wave52.json`, `evals/live-refresh-20261218-wave53.json`, `evals/live-refresh-20261218-wave54.json`.

## 2026-12-18 wave51 frontier and submission

Boruikang's refreshed live-intel portfolio supplied one strict exact-valid reduction: `scored_0765` (170→169), lowering the verified frontier from **124,317** to **124,316 instructions** across all 1,000 scored puzzles. Kaggle submission **60063052** is COMPLETE at **124,316**, matching exact replay. Output SHA-256: `393b2a15d50a88ddb428fd6867af35498afab9236e8e73e2c24a03803f715844`.

The 13:11 UTC Kaggle CLI snapshot places `wata` first at **119,490**; the verified local gap is **4,826 instructions** and top 1 remains unreached. Evidence: `evals/live-refresh-20261218-wave51.json`, `evals/leaderboard-refresh-20261218T1311Z.json`, and `evals/current-baseline.json`.

## 2026-12-18 wave50 frontier and submission

Helloromiro's graph rewrite supplied three strict exact-valid reductions: `scored_0040` (163→162), `scored_0279` (244→243), and `scored_0708` (138→136), lowering the verified frontier from **124,321** to **124,317 instructions** across all 1,000 scored puzzles. Kaggle submission **60062207** is COMPLETE at **124,317**, matching exact replay. Output SHA-256: `ebbec146c7a44564070acd712cb6fac555d77c3324f8aed7f6bf5c1f1d244269`.

The 12:49 UTC Kaggle CLI snapshot places `wata` first at **119,490**; the verified local gap is **4,827 instructions** and top 1 remains unreached. Evidence: `evals/live-refresh-20261218-wave50.json`, `evals/leaderboard-refresh-20261218T1249Z.json`, and `evals/current-baseline.json`.

## 2026-12-18 wave49 frontier and submission

Sefa's HYPERWALK Pollard-Rho output supplied one strict exact-valid reduction: `scored_0476` (188→187), lowering the verified frontier from **124,322** to **124,321 instructions** across all 1,000 scored puzzles. Kaggle submission **60045878** is COMPLETE at **124,321**, matching exact replay. Output SHA-256: `ebfea193cd0a34186854c176b801e92c49a4bd6215abd3b007bece6bb2ae155e`.

The 06:09 UTC Kaggle CLI snapshot places `wata` first at **119,533**; the verified local gap is **4,788 instructions** and top 1 remains unreached. Evidence: `evals/live-refresh-20261218-wave49.json`, `evals/leaderboard-refresh-20261218T0610Z.json`, and `evals/current-baseline.json`.

## 2026-12-18 wave44 frontier and submission

Ozertuu's fresh public kernel supplied one strict exact-valid reduction: `scored_0215` (151→150), lowering the verified frontier from **124,323** to **124,322 instructions** across all 1,000 puzzles. Banany's concurrent portfolio was valid but supplied no additional row. Kaggle submission **60043374** is COMPLETE at **124,322**.

The fresh Kaggle CLI snapshot still places `wata` first at **119,533**; the verified local gap is **4,789 instructions** and top 1 remains unreached. Evidence: `evals/live-refresh-20261218-wave44.json`, `evals/leaderboard-refresh-20261218T0455Z.json`, `evals/current-baseline.json`, and ignored raw artifacts under `work/refresh-20261218-live/wave44/`.

## 2026-12-18 wave43 audit and resubmission

The Cosmorin public notebook was decoded and replayed against the official puzzle file. Its embedded portfolio is exact-valid on all 1,000 puzzles, but totals **124,424 instructions**, so it supplies no strict reduction over the **124,323** wave38 frontier. The merged output stayed byte-identical and was resubmitted as Kaggle submission **60042238**, which is COMPLETE at **124,323**.

The fresh Kaggle CLI snapshot still places `wata` first at **119,533**; the verified local gap is **4,790 instructions** and top 1 remains unreached. Evidence: `evals/live-refresh-20261218-wave43.json`, `evals/leaderboard-refresh-20261218T0420Z.json`, `evals/current-baseline.json`, and the ignored raw artifacts under `work/refresh-20261218-live/wave43/`.

## Historical checkpoint — 2026-12-18 23:43 UTC

The latest verified local portfolio is **124,309 instructions** across all 1,000 scored puzzles. Waves72–74 checked 38 per-wave candidate files (31 distinct SHA-256s) and supplied no strict update, so the frontier remains byte-identical to wave66. Kaggle submission `60082414` is COMPLETE at **124,309**, matching exact replay and duplicating `60081036` under the user's authorized submit policy. The latest CLI snapshot shows `wata` at **119,490**, `67` at **119,500**, and `KaizaburoChubachi` at **120,300**; the verified gap is **4,819 instructions** and top 1 remains unreached. Provenance is recorded in `evals/live-refresh-20261219-wave72-final.json`, `evals/live-refresh-20261219-wave73.json`, `evals/live-refresh-20261219-wave74.json`, `evals/replay-20261219-best.json`, `evals/submission-60082414.json`, `evals/leaderboard-refresh-20261218T2342Z.json`, and `evals/current-baseline.json`.

## 2026-12-18 wave38 public-kernel frontier

- The refreshed public kernels supplied one strict exact-valid reduction: `scored_0911` (75→74), lowering the frontier from **124,324** to **124,323**.
- The audit checked seven unique complete portfolios; all selected rows were valid, with zero invalid shorter rows. Exact replay passed all 1,000 rows. Output SHA-256: `2FEFD5424542CE68ECC219294C7BDB0FD3674DBE8BFDE4E0BBC1F64249B607BD`.
- Kaggle submission **60039181** is COMPLETE at **124,323**. The latest CLI leaderboard shows `wata` at **119,533**, leaving a **4,790-instruction** gap. Top 1 remains unreached.
- Evidence: `evals/live-refresh-20261218-wave38.json`, `evals/leaderboard-refresh-20261218T0246Z.json`, and raw artifacts under ignored `work/refresh-20261218-live/wave38/`.

## 2026-12-18 wave36 Ishan frontier

- The refreshed Ishan frontier dataset supplied **63 strict exact-valid reductions**, including `scored_0045` (151→145), `scored_0055` (73→71), `scored_0059` (127→124), and other rows across the scored set. The frontier fell from 124,423 to **124,324**.
- The expanded kernel audit checked 14 unique complete portfolios after the merge and found no additional strict row or invalid candidate. Exact replay passed all 1,000 rows. Output SHA-256: `D1149F3018C77509728C0E1FB601B3D42674BB0BE979FDDEAAC9CE793112DD0E`.
- Kaggle submission **60036942** is COMPLETE at **124,324**. The downloaded leaderboard snapshot has `wata` at **119,533**, leaving a **4,791-instruction** gap. Evidence: `evals/live-refresh-20261218-wave36.json` and `evals/leaderboard-refresh-20261218T0142Z.json`.

## 2026-12-17 wave35 refreshed frontier

- The refreshed Ghazaros pool first supplied one strict exact-valid reduction (`scored_0680`, 177→176), lowering 124,428 to 124,427. The later Ghazaros state and Ozertuu refresh supplied `scored_0040` (164→163), `scored_0206` (145→143), and `scored_0773` (39→38), lowering the frontier to **124,423**.
- The expanded kernel audit checked 23 unique complete portfolios and found no additional strict row or invalid candidate. Exact replay passed all 1,000 rows at **124,423**. Output SHA-256: `25A66C73592DAE11E280CD1D6A40443EE2CAD75F2F54C8930A3DAAFD2D444B1D`.
- Kaggle submission **60017898** is COMPLETE at **124,423**. The downloaded leaderboard snapshot has `wata` at **119,579**, leaving a **4,844-instruction** gap. Evidence: `evals/live-refresh-20261217-wave35.json` and `evals/leaderboard-refresh-20261217T1546Z.json`.

## 2026-12-17 wave34 refreshed frontier

- Refreshed public datasets and kernels were audited with exact row validation. The initial merge checked 20 unique complete portfolios and accepted six strict rows: `scored_0744`, `scored_0745`, `scored_0803`, `scored_0936`, `scored_0234`, and `scored_0606`.
- The expanded audit covered 66 unique complete portfolios; the row-wise bank sweep scanned 66,853 rows and found no additional strict update or invalid shorter row.
- Exact replay passed all 1,000 rows at **124,428**. Output SHA-256: `10C73D6B535B0E3A3EB34D5EFD9B5B97E41C5CC9983DFDE4AC33E8F0EAAE472C`.
- Kaggle submission **59997096** is COMPLETE at **124,428**. The downloaded leaderboard snapshot has `wata` at **119,639**, leaving a **4,789-instruction** gap. Evidence: `evals/live-refresh-20261217-wave34.json` and `evals/leaderboard-refresh-20261217T0616Z.json`.

## 2026-12-16 wave32 retry frontier

- Fifteen selected public Kaggle kernels were retried; all downloads succeeded and the audit accepted 15 unique complete candidate files.
- Dennis's public program portfolio supplied nine strict exact-valid reductions: `scored_0235`, `scored_0269`, `scored_0324`, `scored_0337`, `scored_0452`, `scored_0592`, `scored_0670`, `scored_0677`, and `scored_0796`.
- Exact replay passed all 1,000 rows at **124,434**. Output SHA-256: `E64804251D5D54C31AA797858B90A76274A9FF8567A74E8A1D59BB3520AA121A`.
- Kaggle submission **59971422** is COMPLETE at **124,434**. The fresh downloaded leaderboard snapshot has `67` at **119,700**, leaving a **4,734-instruction** gap. Evidence: `evals/live-refresh-20261216-wave32.json` and `evals/leaderboard-refresh-20261216T1534Z.json`.

## 2026-12-16 wave31 retry frontier

- Ten previously timed-out Kaggle sources were retried; the audit scanned 12 SHA-256-unique complete candidate files in the retry staging roots. Leoprovorov supplied `scored_0248` (161→160) and `scored_0413` (142→139), lowering the frontier from 124,448 to **124,444**; all selected rows were valid.
- Exact replay passed all 1,000 rows at **124,444**. Output SHA-256: `3E29427EADF1EBB57F71979748A965F4C1F9610F32708778B36D5918A291F238`.
- Kaggle submission **59959563** is COMPLETE at **124,444**. The fresh downloaded leaderboard snapshot has `wata` at **119,786**, leaving a **4,658-instruction** gap. Evidence: `evals/live-refresh-20261216-wave31.json` and `evals/leaderboard-refresh-20261216T1203Z.json`.

## 2026-12-16 wave30 frontier

- The audit scanned 45 SHA-256-unique complete candidate files in the new staging roots; refreshed packages can include historical CSVs. Nine strict rows were valid, with eight from Alex Chilton's refreshed Rudolph dataset (`scored_0144`, `scored_0150`, `scored_0155`, `scored_0238`, `scored_0433`, `scored_0551`, `scored_0606`, `scored_0740`) and one from Ozertuu (`scored_0248`), lowering the frontier from 124,461 to **124,448**.
- Exact replay passed all 1,000 rows at **124,448**. Output SHA-256: `6A0C0C5F1FF5A90AF126B164903BD029BBDC870ADC79076179A4BB4E1B75259E`.
- Kaggle submission **59945483** is COMPLETE at **124,448**. The fresh downloaded leaderboard snapshot has top 1 `67` at **119,800**, leaving a **4,648-instruction** gap. Evidence: `evals/live-refresh-20261216-wave30.json` and `evals/leaderboard-refresh-20261216T0246Z.json`.

## 2026-12-15 wave29 frontier

- The wave29 audit scanned 40 SHA-256-unique complete candidate files in the new staging roots; refreshed packages can include historical CSVs. All selected rows were valid. Alex Chilton's refreshed Rudolph dataset supplied `scored_0344` (149→148), `scored_0408` (144→143), `scored_0460` (152→151), `scored_0502` (151→150), and `scored_0977` (153→152), lowering the frontier from 124,466 to **124,461**.
- Exact replay passed all 1,000 rows at **124,461**. Output SHA-256: `9355020F0A40E66D9DB8943C78B295ED8ECA25E614451D2F687AF12C7CF359CD`.
- Kaggle submission **59912960** is COMPLETE at **124,461**. The fresh downloaded leaderboard snapshot has top 1 `67` at **119,800**, leaving a **4,661-instruction** gap. Evidence: `evals/live-refresh-20261215-wave29.json` and `evals/leaderboard-refresh-20261215T1243Z.json`.

## 2026-12-14 wave28 frontier

- Thirteen changed kernels and nine changed datasets produced 18 unique complete candidate files. All selected rows were valid; Alex Chilton's refreshed Rudolph dataset supplied `scored_0096` (161→160), lowering the frontier from 124,467 to **124,466**.
- Exact replay passed all 1,000 rows at **124,466**. Output SHA-256: `15B1D30F4EA693D10DD4453454794ADB6986B17F8AEF444A71E5079B938A1686`.
- Kaggle submission **59879492** is COMPLETE at **124,466**. The fresh downloaded leaderboard snapshot has top 1 `67` at **120,200**, leaving a **4,266-instruction** gap. Evidence: `evals/live-refresh-20261214-wave28.json` and `evals/leaderboard-refresh-20261214T1724Z.json`.

## 2026-12-14 wave27 negative control

- Two changed kernels and two changed datasets produced 2 unique complete candidate files. All selected rows were valid and no strict row update beat the 124,467 frontier.
- The rebuilt wave27 output was valid across all 1,000 rows and byte-identical to wave25 (SHA-256 `16D32CF1C8DC1EA07FDEED23A559122B18B6BA5FA1FFB25B532F609477A38D92`). The existing submission `59869457` already contains this exact score, so no duplicate submission was made.
- Evidence: `evals/live-refresh-20261214-wave27-negative.json` and raw wave27 artifacts under ignored `work/refresh-20261208-live/`.

## 2026-12-14 wave26 negative control

- Fifteen changed kernels and eight changed datasets produced 14 unique complete candidate files; one malformed or partial file was skipped and no invalid candidate rows were accepted. No strict row update beat the 124,467 frontier.
- The rebuilt wave26 output was valid across all 1,000 rows and byte-identical to wave25 (SHA-256 `16D32CF1C8DC1EA07FDEED23A559122B18B6BA5FA1FFB25B532F609477A38D92`). The existing submission `59869457` already contains this exact score, so no duplicate submission was made.
- Evidence: `evals/live-refresh-20261214-wave26-negative.json` and raw wave26 artifacts under ignored `work/refresh-20261208-live/`.

## 2026-12-14 wave25 frontier

- Thirty-three changed kernels and twenty changed datasets produced 43 unique complete candidate files; one malformed or partial file was skipped and no invalid candidate rows were accepted. Alex Chilton's refreshed Rudolph dataset supplied `scored_0744` (261→260), lowering the frontier from 124,468 to **124,467**.
- Exact replay passed all 1,000 rows at **124,467**. Output SHA-256: `16D32CF1C8DC1EA07FDEED23A559122B18B6BA5FA1FFB25B532F609477A38D92`.
- Kaggle submission **59869457** is COMPLETE at **124,467**. The fresh downloaded leaderboard snapshot has top 1 `67` at **120,300**, leaving a **4,167-instruction** gap. Evidence: `evals/live-refresh-20261214-wave25.json` and `evals/leaderboard-refresh-20261214T1335Z.json`.

## 2026-12-14 wave24 frontier

- Four changed kernels and four changed datasets produced 7 unique complete candidate files; one malformed or partial file was skipped. All selected rows were valid, and 24 strict updates lowered the frontier from 124,502 to **124,468**.
- Exact replay passed all 1,000 rows at **124,468**. Output SHA-256: `D2DE4F0F2C81FC391FE14956776141B53CC8D729E0A34B46F22AE05BA6769378`.
- Kaggle submission **59865499** is COMPLETE at **124,468**. The fresh downloaded leaderboard snapshot has top 1 `67` at **120,300**, leaving a **4,168-instruction** gap. Evidence: `evals/live-refresh-20261214-wave24.json` and `evals/leaderboard-refresh-20261214T0843Z.json`.

## 2026-12-13 wave23 frontier

- Fresh Kaggle listings supplied 26 changed kernels and 7 changed datasets; 27 unique complete candidate files were exact-audited. Two malformed or partial files were skipped and no invalid candidate rows were accepted.
- Alex Chilton's refreshed Rudolph dataset supplied 35 strict exact-valid rows, including `scored_0094`, `scored_0129`, `scored_0165`, `scored_0480`, `scored_0795`, and `scored_0915`; the full row list is in the eval JSON.
- Exact replay passed all 1,000 rows at **124,502**. Output SHA-256: `00B2DD1F659C14580D25AA3C89CB775C073042BFC0B6966C116BD3B712DFE08`.
- Kaggle submission **59797237** is COMPLETE at **124,502**, matching local replay. The latest public leaderboard top 1 is **121,200**; the verified gap is **3,302**. Evidence: `evals/live-refresh-20261213-wave23.json` and `evals/leaderboard-refresh-20261213T0818Z.json`.

## 2026-12-12 wave22 frontier

- Fresh Kaggle listings supplied 22 changed kernels and 8 changed datasets; 29 unique complete candidate files were exact-audited. Two malformed or partial files were skipped and no invalid candidate rows were accepted.
- Alex Chilton's refreshed Rudolph dataset supplied 154 strict rows across the scored set, including `scored_0001`, `scored_0037`, `scored_0331`, `scored_0480`, `scored_0795`, `scored_0915`, and other exact-valid reductions recorded in the eval JSON.
- Exact replay passed all 1,000 rows at **124,542**. Output SHA-256: `08BCE3F75048A14605D2EA7A88A6D81741B924411E26BFB2536F8C7A4E14DA04`.
- Kaggle submission **59761599** is COMPLETE at **124,542**, matching local replay. The latest public leaderboard top 1 is **122,044**; the verified gap is **2,698**. Evidence: `evals/live-refresh-20261212-wave22.json` and `evals/leaderboard-refresh-20261212T1614Z.json`.

## 2026-12-12 wave21 frontier

- Fresh Kaggle listings supplied 64 changed kernels and 18 changed datasets; 77 unique complete candidate files were exact-audited. Six malformed or partial files were skipped and one invalid candidate row was rejected by validation.
- Alex Chilton's refreshed Rudolph dataset supplied 9 strict rows: `scored_0034`, `scored_0076`, `scored_0080`, `scored_0172`, `scored_0261`, `scored_0513`, `scored_0621`, `scored_0968`, and `scored_0972`.
- Exact replay passed all 1,000 rows at **124,773**. Output SHA-256: `8274C663EF115600DC1FAEF5FA05CDCB451AAF0E62F68F2A9DEE362DC7507FF4`.
- Kaggle submission **59739228** is COMPLETE at **124,773**, matching local replay. The latest public leaderboard top 1 is **122,054**; the verified gap is **2,719**. Evidence: `evals/live-refresh-20261212-wave21.json` and `evals/leaderboard-refresh-20261212T0800Z.json`.

## 2026-12-12 wave20 negative control

- Fresh Kaggle listings supplied 4 changed kernels and 3 changed datasets; 6 unique complete candidate files were exact-audited.
- All candidate rows were valid, but none was shorter than the 124,782 frontier. The wave20 output remained byte-identical to wave19 with SHA-256 `E4FD285DEB400E65AC0DD7C103B7438CE0C6433461BC04EDD058E4438716CA3B`.
- Independent replay passed all 1,000 rows at **124,782**. The already submitted ref `59719192` has the same hash and score, so a duplicate submission was skipped.
- The latest public leaderboard top 1 is **122,062**; the verified gap is **2,720**. Evidence: `evals/live-refresh-20261212-wave20.json` and `evals/leaderboard-refresh-20261212T0620Z.json`.

## 2026-12-11 wave19 frontier

- Fresh Kaggle listings supplied 9 changed kernels and 7 changed datasets; 14 unique complete candidate files were exact-audited.
- Alex Chilton's refreshed Rudolph dataset supplied `scored_0540` (155→154). No invalid candidate rows were accepted.
- Exact replay passed all 1,000 rows at **124,782**. Output SHA-256: `E4FD285DEB400E65AC0DD7C103B7438CE0C6433461BC04EDD058E4438716CA3B`.
- Kaggle submission **59719192** is COMPLETE at **124,782**, matching local replay. The latest public leaderboard top 1 is **122,098**; gap **2,684**. Evidence: `evals/live-refresh-20261211-wave19.json` and `evals/leaderboard-refresh-20261211T2140Z.json`.

## 2026-12-11 wave16 frontier

- Fresh Kaggle listings supplied 11 changed kernels and 8 changed datasets; 16 unique complete candidate files were exact-audited.
- Goodpjw's refreshed DAG-LNS dataset supplied `scored_0344` (150→149). No invalid candidate rows were accepted.
- Exact replay passed all 1,000 rows at **124,783**. Output SHA-256: `6DAC7B60C8DC2177A1653DA78D823E14CCF21672616366727432FDD427931567`.
- Kaggle submission **59716943** is COMPLETE at **124,783**, matching local replay. The latest public leaderboard top 1 is **122,106**; gap **2,677**. Evidence: `evals/live-refresh-20261211-wave16.json` and `evals/leaderboard-refresh-20261211T2017Z.json`.

## 2026-12-11 wave15 frontier

- Fresh Kaggle listings supplied 32 changed kernels and 16 relevant changed datasets; 36 unique complete candidate files were exact-audited.
- Alex Chilton's refreshed Rudolph dataset supplied two strict rows: `scored_0353` (137→135) and `scored_0475` (175→174). No invalid candidate rows were accepted.
- Exact replay passed all 1,000 rows at **124,784**. Output SHA-256: `80253B9C15E5B0DDA12F4DAD375D877C6A1B9423E2B73374E3DAF122D31C870B`.
- Kaggle submission **59716161** is COMPLETE at **124,784**, matching local replay. The latest public leaderboard top 1 is **122,108**; gap **2,676**. Evidence: `evals/live-refresh-20261211-wave15.json` and `evals/leaderboard-refresh-20261211T1944Z.json`.

## 2026-12-11 wave14 frontier

- Fresh Kaggle listings through 09:06 UTC were audited as 32 unique candidate files after sequential retries of high-signal kernel outputs.
- Alex Chilton's refreshed Rudolph dataset supplied 22 strict rows; its retried kernel output supplied 2 additional strict rows. No invalid candidate rows were accepted.
- Exact replay passed all 1,000 rows at **124,787**. Output SHA-256: `FD3BDB49EB10FD35E3E11694943892E70404E524B53DF9F1E693467A611D82BE`.
- Kaggle submission **59702655** is COMPLETE at **124,787**, matching local replay. The latest public leaderboard top 1 is **122,120**; gap **2,667**. Evidence: `evals/live-refresh-20261211-wave14.json` and `evals/leaderboard-refresh-20261211T1649Z.json`.

## 2026-12-09/10 wave13 frontier

- Fresh Kaggle listings through 13:42 UTC were downloaded into ignored `work/refresh-20261208-live/` and audited as 573 unique candidate files.
- Alex Chilton's refreshed Rudolph artifact supplied 68 strict row reductions; no invalid candidate rows were accepted.
- Exact replay passed all 1,000 rows at **124,819**. Output SHA-256: `676F300074D96F6FD5EDB571138531D6BC5EB3E2907FB9EF2FD5AD70ED308CDB`.
- Kaggle submission **59662862** is COMPLETE at **124,819**, matching local replay. The public leaderboard top 1 is **122,284**; gap **2,535**. Evidence: `evals/live-refresh-20261210-wave13.json`.


## Historical refresh — 2026-12-01 16:57 UTC

A fresh Asterios public kernel artifact supplied one strict row improvement: `scored_0294` (143 → 142). Exact replay passed all 1,000 rows at **125,263 instructions**. Kaggle submission `59215390` returned **125,263**, matching local replay. The public leader is `ghostmaxxx` at 123,288, so the verified gap is 1,975 instructions. Full provenance is in `evals/frontier-refresh-2026-12-01T1657Z.json`.

## Previous verified refresh — 2026-12-01 13:11 UTC

Fresh public Kaggle artifacts supplied four strict row improvements over the 125,269 frontier:

- `scored_0238`: 133 → 131
- `scored_0076`: 136 → 135
- `scored_0273`: 167 → 166
- `scored_0316`: 101 → 100

Exact replay passed all 1,000 rows at **125,264 instructions**. The output SHA-256 is `1EE3393AF94D77EFE6DF2999F80AAFDCE27E61D32C808241EB51A490480A789C`. Kaggle submission `59207665` returned **125,264**, matching local replay. The public leader remains `ghostmaxxx` at 123,300, so top 1 has not been reached. Full provenance is in `evals/frontier-refresh-2026-12-01T1311Z.json`.

## Quick start

Use Python 3.10 or later. The solver and tests use the standard library.

Download the competition files with the Kaggle CLI:

    uvx --python 3.12 --with kaggle --with six kaggle competitions download santa-2026 --path data/raw --unzip

Set the source folder and run the checks:

    $env:PYTHONPATH = 'src'
    python -m unittest discover -s tests -v
    python -m elfcalc evaluate --puzzles data/raw/puzzles.csv data/raw/candidate.csv

Replace `data/raw/candidate.csv` with the candidate file you want to evaluate. Candidate files stay local. Keep Kaggle credentials outside this repository.

## Reproduce the historical 125,303 public pool

The exact public-input manifest is in evals/public-audit-inputs.json. It pins the historical 125,303 public pool (380 unique candidate files across 523 candidate paths); it is a historical reproducibility record, not the current 125,231 frontier. The current frontier's exact replay and 11:12 UTC harvest evidence are recorded in `evals/harvest-20261203-kernels-new.json` and `evals/harvest-20261203T1112Z.json`; the generated CSV and raw Kaggle files stay ignored under `work/` and `data/raw/`.

    $manifest = Get-Content evals/public-audit-inputs.json -Raw | ConvertFrom-Json
    if ((Get-FileHash -LiteralPath $manifest.puzzles_path -Algorithm SHA256).Hash -ne $manifest.puzzles_sha256) { throw 'Puzzle hash mismatch' }
    foreach ($entry in $manifest.files) {
        if ((Get-FileHash -LiteralPath $entry.path -Algorithm SHA256).Hash -ne $entry.sha256) { throw ('Input hash mismatch: ' + $entry.path) }
    }
    $files = @($manifest.files | ForEach-Object { $_.path })
    $env:PYTHONPATH = 'src'
    python -m elfcalc build --puzzles $manifest.puzzles_path --output $manifest.output_path $files
    if ((Get-FileHash -LiteralPath $manifest.output_path -Algorithm SHA256).Hash -ne $manifest.output_sha256) { throw 'Output hash mismatch' }

The baseline record includes the Kaggle leaderboard snapshot, the input and output hashes, and the newest public candidate checks.

## Project layout

- src/elfcalc/ — puzzle model, exact referee, CSV I/O, evaluation, and portfolio selection.
- tests/ — standard-library unit tests for parsing, validation, and portfolio selection.
- evals/ — current baseline, pinned public inputs, timestamped refreshes, and optimizer pilot records.
- logs/ — dated experiment results.
- milestones/ — measurable work plan toward a lower instruction count.
- research/ — Kaggle sources and optimizer references.
- module/ — a short map of the implementation modules under `src/elfcalc/`.
- data/raw/ and data/processed/ — ignored downloads and generated files.

## Validator rules

Programs use 48 registers. They may add, subtract, multiply, or divide exactly. Every written value must stay positive and within the puzzle limit, and every target must occur in an initial register or a later write. The recorded objective is the total instruction count, so lower is better.

Every candidate is replayed by the local validator before selection or submission-file generation. The reusable native runner in `tools/native_optimize.py` avoids shell redirection issues on Windows and keeps only strict validator-confirmed improvements.

## 2026-11-30 14:50 UTC refresh

The prior refresh reached **125,288 instructions**, saving one instruction on `scored_0549` versus 125,289. Output SHA-256: `B42543A28997624C137D54BA39CE67BF6E37B96890FF3B66BAE5540109C6EDBC`. Kaggle submission `59163024` returned 125,288. Full provenance is in `evals/frontier-refresh-2026-11-30T1450Z.json`.

The prior 14:28 UTC frontier was 125,289 (submission `59162701`).


## Historical verified refresh

The 2026-11-30 17:13 UTC refresh reached **125,286 instructions**, saving one instruction on `scored_0142` versus 125,287. All 1,000 rows passed exact replay. Output SHA-256: `0C637C97DAAA217E9E9195519B9EA646BBB6528C796F77A8FD8E764C2985AE74`. Kaggle submission `59167865` returned 125,286. The current public leader is 123,397, so the verified gap is 1,889 instructions. Full provenance is in `evals/frontier-refresh-2026-12-01T1710Z.json`.

The 17:20 UTC refresh replayed seven fresh public dataset/kernel outputs without a strict row improvement. The leader submission `59168041` is publicly scored at 123,397, but Kaggle's submission-download endpoint returned 403, so its row programs could not be inspected or merged. Details are in `evals/frontier-refresh-2026-12-01T1720Z.json` and `evals/public-leader-artifact-2026-12-01T1720Z.json`.

The 17:36 UTC public refresh replayed five complete outputs from the newest OpPrime, Ishan, Goodpjw, and Ozertuu artifacts. All were valid but produced zero strict improvements; the frontier remains 125,286. Details are in `evals/frontier-refresh-2026-12-01T1737Z.json`.

The 17:53 UTC refresh found a shared one-instruction saving on `scored_0948` (115→114), reaching **125,285**. Exact replay and Kaggle submission `59169264` agree; output SHA-256 is `75F9C4DC09AB7CB290B89D3E2D42B20486B46F0987D6FC0F0D4112862B1C39CF`. The public leader was 123,393 at the latest check, so the gap is 1,892. Full provenance is in `evals/frontier-refresh-2026-12-01T1750Z.json`.

## Historical verified refresh

The 2026-11-30 19:05 UTC refresh reached **125,284 instructions**, saving one instruction on `scored_0428` versus 125,285. All 1,000 rows passed exact replay. Output SHA-256: `C81CB38FC50EDA8AE4D83A56635448C72AE80C74D83EEFAE569E45F3E2188B1A`. Kaggle submission `59171547` returned 125,284. The current public leader is 123,390, leaving a 1,894-instruction gap. Full provenance is in `evals/frontier-refresh-2026-12-01T2000Z.json`.

## 2026-12-01 post-frontier audit

The 18:45 UTC post-frontier audit checked 14 newer candidate paths. All complete Elf Calculator files were valid, but none beat 125,285. TKM scored 130,218, Wang's GPU checkpoint 133,811, and the shortest Yusuke pool projection 125,288. Details and hashes are in `evals/post-frontier-negative-2026-12-01T1845Z.json`; no duplicate submission was made.

## 2026-11-30 22:11 UTC — frontier 125,281

The refreshed Asterios portfolio supplied one strict improvement on `scored_0853` (166→165). Exact replay passed all 1,000 rows at **125,281**; Kaggle submission `59177126` returned the same score. The live leader is `ghostmaxxx` at **123,378**, so the verified gap is **1,897**. Full provenance is in `evals/frontier-refresh-2026-12-02T2211Z.json`.

## 2026-11-30 22:29 UTC — frontier 125,277

Jin's `our_programs.csv` supplied two strict improvements: `scored_0081` 111→110 and `scored_0895` 111→108. Exact replay passed all 1,000 rows at **125,277**; Kaggle submission `59177557` returned the same score. The live leader is `ghostmaxxx` at `123,378`, so the verified gap is `1,899`. Full provenance is in `evals/frontier-refresh-2026-12-02T2229Z.json`.

## 2026-11-30 22:34 UTC — frontier 125,276

Ozertuu's refreshed frontier artifact supplied `scored_0895` at 107 instructions (108→107). Exact replay passed all 1,000 rows at **125,276**; Kaggle submission `59177789` returned the same score. The live leader is `ghostmaxxx` at `123,378`, so the verified gap is `1,898`. Full provenance is in `evals/frontier-refresh-2026-12-02T2234Z.json`.

## 2026-12-01 08:42 UTC — frontier 125,269

Fresh Goodpjw/Ozertuu/Zhurunda artifacts supplied four strict improvements: `scored_0206` 149→145, `scored_0488` 122→121, `scored_0632` 172→171, and `scored_0853` 165→164. Exact replay passed all 1,000 rows at **125,269**; Kaggle submission `59197798` returned the same score. The live leader is `ghostmaxxx` at `123,378`, so the verified gap is `1,891`. Full provenance is in `evals/frontier-refresh-2026-12-01T0842Z.json`.

## 2026-12-01 09:18 UTC — whole-workspace harvest audit

- Deduplicated **450 loadable candidate CSVs** from `data/raw` and the fresh Kaggle refresh workspace; 12 bank/pool files with duplicate IDs were recorded and skipped.
- The exact validator found **0 invalid improving rows and 0 strict improvements** over 125,269; the rebuilt output stayed valid at 125,269.
- Re-run the audit with `python tools/harvest_audit.py`; details are in `evals/harvest-all-20261201.json`.
- Kaggle CLI currently reports `ghostmaxxx` at 123,300; top 1 remains unreached.\n\n
