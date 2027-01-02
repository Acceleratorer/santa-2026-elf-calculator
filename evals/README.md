## Current status — 2027-01-02 (Wave267)

The exact-valid candidate remains **123,231** across 1,000 puzzles; Kaggle
submission [60867296](submission-60867296.json) is COMPLETE at the same score.
Cong Lu leads at **117,976** in the 13:51 UTC snapshot, so 5,255 instructions
remain and 5,256 additional savings are needed to pass. Top 1 has not been
reached.

Wave267's four public CSVs and full 1,000-row exact cut-resynthesis pass found
zero strict updates. A CC0 lengths-only table marks 73 rows shorter by 91
instructions total; after excluding 28 IDs with unresolved baseline
provenance, 45 target IDs remain. The table contains no programs. See
[wave267-summary.json](wave267-summary.json),
[wave267-public-refresh.json](wave267-public-refresh.json),
[wave267-native-cut-resynthesis.json](wave267-native-cut-resynthesis.json),
[wave267-target-cohort.json](wave267-target-cohort.json), and
[leaderboard-refresh-20270102T1351Z.json](leaderboard-refresh-20270102T1351Z.json).

## Previous status — 2027-01-02 (Wave266)

The exact-valid candidate is **123,231**; Kaggle submission
[60867296](submission-60867296.json) is COMPLETE at that score. Cong Lu leads
at **117,976** in the 13:14 UTC snapshot, so 5,256 savings are needed to pass.
Top 1 has not been reached.

Four fresh public CSVs replayed valid at 123,231 and shared a strict update on
`scored_0898` (73→72). The exact program cell matches the Apache-2.0 dataset
row, and `credits.json` records Apache 2.0 / Kaggle Public attribution. See
[wave266-summary.json](wave266-summary.json),
[wave266-public-refresh.json](wave266-public-refresh.json), and
[leaderboard-refresh-20270102T1314Z.json](leaderboard-refresh-20270102T1314Z.json).

## Previous status — 2027-01-02 (Wave265)

The exact-valid candidate remains **123,232**; Kaggle submission
[60860475](submission-60860475.json) is COMPLETE at that score. The account
also shows submission [60865185](submission-60865185.json) COMPLETE at 123,232,
though its artifact is not available locally. Cong Lu leads at **117,976** in
the 12:52 UTC snapshot, so 5,257 savings are needed to pass.
Top 1 has not been reached.

The independent factor-chain search produced no complete row. A native
Triwalk pass over 60 long rows found no strict update. Seven fresh public CSVs
replayed valid but supplied no shorter row. See
[wave265-summary.json](wave265-summary.json),
[wave265-independent-factor-chain.json](wave265-independent-factor-chain.json),
[wave265-native-optimizer.json](wave265-native-optimizer.json),
[wave265-public-refresh.json](wave265-public-refresh.json), and
[leaderboard-refresh-20270102T1252Z.json](leaderboard-refresh-20270102T1252Z.json).

## Previous status — 2027-01-02 (Wave264)

The exact-valid candidate is **123,232**; Kaggle submission
[60860475](submission-60860475.json) is COMPLETE at that score. Cong Lu leads
at **117,976** in the 09:35 UTC snapshot, so 5,257 savings are needed to pass.
Top 1 has not been reached.

Wave264 exact-replayed ten unique public portfolios and found one strict row
update (`scored_0847`, 159→158). The matching program is tied in the source
changelog to Apache-2.0 versions; the remaining 105-row provenance limitation
is still open. See [wave264-summary.json](wave264-summary.json),
[wave264-public-refresh.json](wave264-public-refresh.json),
[wave264-independent-search.json](wave264-independent-search.json), and
[submission record](submission-60860475.json).

## Previous status — 2027-01-02 (Wave263)

The exact-valid local candidate remains **123,233**; Kaggle submission
[60855945](submission-60855945.json) is COMPLETE. Cong Lu leads at **117,976**
in the 09:09 UTC snapshot, so 5,258 savings are needed to pass. Top 1 has not
been reached.

Wave263 exact-replayed six fresh public portfolios and found zero strict row
updates. Independent target-cover searches, including a depth-8 extension,
produced no complete row program. See [wave263-summary.json](wave263-summary.json),
[wave263-public-refresh.json](wave263-public-refresh.json),
[wave263-independent-search.json](wave263-independent-search.json), and
[leaderboard snapshot](leaderboard-refresh-20270102T0909Z.json).

## Previous status — 2027-01-02 (Wave262)

The exact-valid local candidate remains **123,233**; Kaggle submission
[60855945](submission-60855945.json) is COMPLETE at that score. Cong Lu is
still first at **117,976**, a **5,257-instruction gap**; 5,258 savings are
needed to pass. Gnomes Alone moved to 118,833. Top 1 has not been reached.

Wave262 exact-replayed four fresh public portfolios and found zero strict row
updates. A separate official-input-only expression-DAG search found partial
target decompositions for three high-savings IDs but no full row program.
See [wave262-summary.json](wave262-summary.json),
[wave262-public-refresh.json](wave262-public-refresh.json),
[wave262-independent-synthesis.json](wave262-independent-synthesis.json), and
[leaderboard snapshot](leaderboard-refresh-20270102T0846Z.json).

## Current status — 2027-01-02 (Wave261)

Kaggle submission [60855945](submission-60855945.json) is COMPLETE at **123,233**;
the local candidate exact-replays valid on 1,000 puzzles. Cong Lu leads at
**117,976**, leaving a **5,257-instruction gap**; 5,258 savings are needed to
pass. Top 1 has not been reached.

Wave261 found no strict update. A 97-file public audit, exact local peepholes,
bounded 3-to-2 rewrites, and an exact suffix search through three helpers for
`scored_0399` all replayed or searched completely within their stated bounds.
All 105 rows that improved the prior 123,518 candidate match a public Sanpier
output, but the available artifacts do not establish row-level licenses. The
105 puzzle IDs and lengths are kept as independent synthesis targets; do not
reuse those row programs without a license trail. See
[wave261-summary.json](wave261-summary.json),
[submission record](submission-60855945.json), and
[leaderboard snapshot](leaderboard-refresh-20270102T0753Z.json).

## Current status — 2027-01-01 (Wave259)

The exact-valid frontier remains **123,518** across 1,000 puzzles; submission
[60812628](submission-60812628.json) is COMPLETE at that score and matches
local replay. Cong Lu leads at **117,976**, a **5,542-instruction gap**;
5,543 savings are needed to pass. Top 1 has not been reached.

Wave259 found no strict row update. The only cut-four candidate with at most
16 live registers, `scored_0892`, had no one-, two-, or three-instruction
completion for its remaining target. Two nonlinear SMT probes were stopped
before returning a solver result and are not counted as proofs. The exact-valid
frontier was resubmitted as 60812628 under the user's best-submission policy.
See [wave259-summary.json](wave259-summary.json),
[submission record](submission-60812628.json), and
[leaderboard snapshot](leaderboard-refresh-20270101T1054Z.json).

Wave254 was rerun on the current frontier (`ae36d598…`) and found no strict
update. Wave255's recorded retained-tail search and Wave257's 997-row beam
used an earlier equal-score portfolio (`53a1d3d…`); those results do not claim
current-frontier coverage. A Wave255 rerun against the current frontier was
stopped before a complete report and is not counted as evidence. Wave258's
bounded-state pilot exact-replayed the current frontier at 123,518 with zero
strict updates; three rows hit their time caps. Its fresh public-kernel audit
also found no eligible improvement. See
[wave258-state-search.json](wave258-state-search.json),
[wave258-public-kernel-audit.json](wave258-public-kernel-audit.json),
[wave257-summary.json](wave257-summary.json),
[submission record](submission-60808431.json), and
[leaderboard snapshot](leaderboard-refresh-20270101T0939Z.json).

Wave256's exact-source checks are in
[wave256-public-delta.json](wave256-public-delta.json). Wave254 and Wave255
records are in [wave254-summary.json](wave254-summary.json) and
[wave255-summary.json](wave255-summary.json).

## Previous status — 2027-01-01 (Wave252)

The frontier remains **123,518** exact-valid instructions across all 1,000
puzzles; submission [60804806](submission-60804806.json) is the last confirmed
COMPLETE submission at that score. Cong Lu leads at **117,976**, a
**5,542-instruction gap**; 5,543 savings are needed to pass.

Wave251's relation/GCD and user-kernel pool audits found no shorter row.
Wave252's diverse donor bank replayed valid, but all best unions were longer
than the incumbent. No submission was made. See [wave251-summary.json](wave251-summary.json),
[wave252-summary.json](wave252-summary.json), and
[leaderboard snapshot](leaderboard-refresh-20270101T0800Z.json).

## Previous status — 2027-01-01 (Wave251)

The frontier stayed at **123,518**. Live target relations, shared-GCD
insertions, and the latest 358-program user-kernel pool produced zero strict
updates. See [wave251-summary.json](wave251-summary.json).

## Previous status — 2027-01-01 (Wave250)

The exact-valid frontier remains **123,518** across all 1,000 puzzles.
Submission [60804806](submission-60804806.json) is COMPLETE at 123,518 and
matches exact replay. Cong Lu leads at **117,976**, leaving a **5,542-instruction
gap**; 5,543 savings are needed to pass. Top 1 has not been reached.

Wave250's public refresh audited seven recent candidate portfolios with zero
strict row updates. Nevska replayed at 132,380 and Diimppul at 313,281; neither
had a shorter row. The incumbent algebraic factoring pilot also found zero
updates. No new submission was made. See [wave250-summary.json](wave250-summary.json),
[leaderboard snapshot](leaderboard-refresh-20270101T0730Z.json), and
[submission record](submission-60804806.json).

## Previous status — 2027-01-01 (Wave249)

The exact-valid frontier remains **123,518** across all 1,000 puzzles.
Submission [60800884](submission-60800884.json) is COMPLETE at 123,518. Cong Lu
leads at **117,976**, leaving a **5,542-instruction gap**; 5,543 more savings
are needed to pass. Top 1 has not been reached.

Wave248's public, factor-search, model-priority, and register-scheduled probes
found zero strict updates. Wave249's wider joint-helper expansion, three prefix
cuts, pressure-aware helper scheduling, 40-row incumbent-DAG scheduling, and
fresh public audit also found zero. The verified frontier replay remains valid;
no duplicate submission was made. Three public kernels still had no fresh
output at 06:48 UTC.
Next: recheck those kernels after completion, then pursue a new arithmetic
value-generation basin.

Evidence: [wave248-summary.json](wave248-summary.json),
[wave249-summary.json](wave249-summary.json), and
[leaderboard-refresh-20270101T0647Z.json](leaderboard-refresh-20270101T0647Z.json).
See [logs/2027-01-01-wave248-249.md](../logs/2027-01-01-wave248-249.md) and
[milestones/2027-01-01-wave248-249.md](../milestones/2027-01-01-wave248-249.md).

## Previous status — 2027-01-01 (Wave248)

Wave248's public refresh, Atakan factor-search modes, model-outlier review,
joint-helper closure pilot, and register scheduler supplied zero strict row
updates. The frontier and COMPLETE submission 60800884 remained at 123,518.
Details are in [wave248-summary.json](wave248-summary.json).

## Previous status — 2027-01-01 (Wave247)

The exact-valid frontier is **123,518** across all 1,000 puzzles. Submission
[60800884](submission-60800884.json) remains COMPLETE at 123,518. Cong Lu leads
at **117,976**, leaving a **5,542-instruction gap**; 5,543 savings are needed
to pass. Top 1 has not been reached.

Wave247's public refresh, Sefa Hyperwalk reheat, and completed neutral-walk
pilot found zero strict row updates. No duplicate submission was made.
The fresh Hyperwalk sweep summary and worker logs are stored under the Wave247
workspace path referenced by [its evaluation record](wave247-hyperwalk-reheat.json).

Evidence: [wave247-summary.json](wave247-summary.json),
[wave247-public-refresh.json](wave247-public-refresh.json),
[wave247-hyperwalk-reheat.json](wave247-hyperwalk-reheat.json),
[wave247-neutral-walk.json](wave247-neutral-walk.json), and
[leaderboard-refresh-20270101T0539Z.json](leaderboard-refresh-20270101T0539Z.json).

## Previous status — 2027-01-01 (Wave245)

The exact-valid frontier is **123,518** across all 1,000 puzzles. Submission
[60800884](submission-60800884.json) is COMPLETE at 123,518 and matches local
replay. Cong Lu leads at **117,976**, leaving a **5,542-instruction gap**;
5,543 savings are needed to pass. Top 1 has not been reached.

Wave245 exact-audited seven recent valid public candidates at 123,518; all
shortened only scored_0853 (162→161). The selected Sefa Hyperwalk dataset
declares Apache-2.0. Local target-prefix construction, full-frontier
recompaction, and seven independent local synthesis configurations supplied no
second strict row.

Evidence: [wave245-summary.json](wave245-summary.json),
[wave245-public-audit.json](wave245-public-audit.json),
[wave245-public-refresh.json](wave245-public-refresh.json),
[submission-60800884.json](submission-60800884.json), and
[leaderboard-refresh-20270101T0510Z.json](leaderboard-refresh-20270101T0510Z.json).

## Previous status — 2027-01-01 (Wave244)

The exact-valid frontier remains **123,519** across 1,000 puzzles. Submission
[`60798415`](submission-60798415.json) is COMPLETE at 123,519 and matches local
replay. Cong Lu leads at **118,087**, leaving a **5,432-instruction gap**;
5,433 savings are needed to pass. Top 1 has not been reached.

Wave243 exact-audited six completed public outputs, including a fresh
byte-identical Ghazaros rerun; none supplied a strict row reduction. Navneet
Beam+Dictionary remained RUNNING at 04:43 UTC. Wave244's bounded chain and
target-order pilot made 80 attempts on the 20 longest rows and emitted no
complete program.

Evidence: [`wave244-summary.json`](wave244-summary.json),
[`wave243-public-delta.json`](wave243-public-delta.json),
[`wave244-chain-target-order.json`](wave244-chain-target-order.json),
[`submission-60798415.json`](submission-60798415.json), and
[`leaderboard-refresh-20270101T0431Z.json`](leaderboard-refresh-20270101T0431Z.json).

## Previous status — 2027-01-01 (Wave240)

The exact-valid frontier remained **123,519** across 1,000 puzzles. Submission
**60794581** was COMPLETE at 123,519 and matched local replay. Cong Lu led at
**118,087**, leaving a **5,432-instruction gap**; 5,433 savings were needed to
pass. Wave240's Rajan-seeded LNS, early-cut shared-hub pilots, and public
refresh supplied zero strict row updates. Tony Meta-Port later completed and
was audited in Wave243.

Evidence: [`wave240-summary.json`](wave240-summary.json),
[`wave240-rajan-lns.json`](wave240-rajan-lns.json),
[`wave240-earlycut-sharedhub-1op.json`](wave240-earlycut-sharedhub-1op.json),
[`wave240-earlycut-sharedhub-2op.json`](wave240-earlycut-sharedhub-2op.json),
[`submission-60794581.json`](submission-60794581.json), and
[`leaderboard-refresh-20270101T0134Z.json`](leaderboard-refresh-20270101T0134Z.json).

## Previous status — 2027-01-01 (Wave239)

The exact-valid frontier remains **123,519** across 1,000 puzzles. Lucifer
X-Ray V73 and a sweep of its public program dataset (76 unique CSVs, 35,062
candidate rows) found zero strict updates. A targeted Ghazaros pool compaction
pass scanned 224 candidates and found zero strict updates. Tony Meta-Port
remained RUNNING at 00:20 UTC; submission **60788802** is COMPLETE at 123,519.
Cong Lu leads at **118,087**, leaving a **5,432-instruction gap**; top 1 has
not been reached.

Evidence: [`wave239-xray-public-audit.json`](wave239-xray-public-audit.json),
[`wave239-target-pool-compaction.json`](wave239-target-pool-compaction.json),
[`wave239-pending-kernels.json`](wave239-pending-kernels.json), and
[`leaderboard-refresh-20270101T0020Z.json`](leaderboard-refresh-20270101T0020Z.json).

## Previous status — 2026-12-31 (Wave238)

The exact-valid frontier remains **123,519** across 1,000 puzzles. Submission
**60788802** is COMPLETE at the same score. Ghazaros Best Public and
Error-Chunk both replayed validly and supplied zero strict updates; their
candidate CSVs have the same SHA-256. Tony Meta-Port remained RUNNING at
00:04 UTC. A separate final-pair reassociation pilot exact-validated 199 of
200 trials and found zero strict row updates. The Ghazaros diverse pool had
10,519 programs and no raw candidate shorter than the frontier; its compaction
follow-up was interrupted before a report was produced. Cong Lu leads at **118,087**,
leaving a **5,432-instruction gap**; top 1 has not been reached.

Evidence: [`wave238-ghazaros-refresh.json`](wave238-ghazaros-refresh.json),
[`wave238-ghazaros-error-chunk.json`](wave238-ghazaros-error-chunk.json),
[`wave238-finalpair-reassociation.json`](wave238-finalpair-reassociation.json),
[`wave238-ghazaros-pool-scan.json`](wave238-ghazaros-pool-scan.json),
[`wave238-pending-kernels.json`](wave238-pending-kernels.json), and
[`leaderboard-refresh-20270101T0004Z.json`](leaderboard-refresh-20270101T0004Z.json).

## Previous status — 2026-12-31 (Wave237)

The exact-valid frontier is **123,519** across all 1,000 puzzles. Submission
**60788802** is COMPLETE at the same score. Cong Lu leads at **118,087**, leaving
a **5,432-instruction gap**; 5,433 savings are needed to pass. Top 1 has not
been reached.

Wave237 exact-replayed 12 unique public candidate CSVs and found zero strict
updates. The fixed-DAG scheduling pilot exact-validated 160 candidates across
the 10 longest rows and found zero wins. Searches of the surfaced public
results found no attributable source for the top three. Tony Meta-Port and two
Ghazaros kernels remained RUNNING at 23:18 UTC.

Evidence: [`wave237-public-refresh-summary.json`](wave237-public-refresh-summary.json),
[`wave237-public-frontier-audit.json`](wave237-public-frontier-audit.json),
[`wave237-recent-kernel-audit.json`](wave237-recent-kernel-audit.json),
[`wave237-schedule-bubble.json`](wave237-schedule-bubble.json),
[`wave237-top3-source-audit.json`](wave237-top3-source-audit.json),
[`wave237-public-refresh-audit.json`](wave237-public-refresh-audit.json),
[`submission-60788802.json`](submission-60788802.json), and
[`leaderboard-refresh-20261231T2318Z.json`](leaderboard-refresh-20261231T2318Z.json).

## Latest verified frontier — 2026-12-31 (Wave228)

The exact-valid frontier is **123,519** across all 1,000 puzzles. Submission
**60785657** is COMPLETE at 123,519. Cong Lu leads at **118,087**; the gap is
**5,432**, and **5,433** further savings are needed to pass. Top 1 has not been
reached.

Wave228 accepted two exact-valid public rows from Goodpjw's recent output:
`scored_0441` (156→155) and `scored_0621` (155→154). The merged portfolio
passed full replay. Wave227's shared binary-basis pilot found no updates and
was stopped. Tony Meta-Port remained RUNNING at the 20:52 UTC check.
Earlier same-score submission 60781595 is recorded with its 1,000-puzzle
replay in [`submission-60781595.json`](submission-60781595.json).

Evidence: [`wave227-constructive-pilot.json`](wave227-constructive-pilot.json),
[`wave228-public-refresh-audit.json`](wave228-public-refresh-audit.json),
[`submission-60785657.json`](submission-60785657.json), and
[`leaderboard-refresh-20261231T2052Z.json`](leaderboard-refresh-20261231T2052Z.json).

## Latest search — 2026-12-31 (Wave229)

Wave229's held-out shared-helper gate checked three hard rows. Pair/triple
relations generated thousands of possible values per row, but none was both
buildable from the final live registers in one operation and useful to two
missing targets. The run stopped before candidate compilation: zero trials,
zero savings, 0.387 seconds. The exact-valid frontier and submitted score
remain 123,519; the next pass audits newly run public kernels.

Evidence: [`wave229-multioutput-pilot.json`](wave229-multioutput-pilot.json),
[`submission-60785657.json`](submission-60785657.json), and
[`leaderboard-refresh-20261231T2052Z.json`](leaderboard-refresh-20261231T2052Z.json).

## Latest search — 2026-12-31 (Wave230)

Four recent public portfolios were valid and supplied zero strict updates.
The two-operation helper pilot enumerated 317,744 distinct helper values and
1,406,765 helper forms over three held-out rows, but none could serve two
missing targets while meeting the register and savings gates. There were zero
candidate trials. The exact-valid frontier and latest submitted score remain
123,519. Tony Meta-Port was still RUNNING at the 21:27 UTC check.

Evidence: [`wave230-public-refresh-audit.json`](wave230-public-refresh-audit.json),
[`wave230-multiop-pilot.json`](wave230-multiop-pilot.json),
[`submission-60785657.json`](submission-60785657.json), and
[`leaderboard-refresh-20261231T2128Z.json`](leaderboard-refresh-20261231T2128Z.json).

## Latest search — 2026-12-31 (Wave232)

Wave232 scanned nine earlier DAG boundaries across three held-out rows. It
found four helpers that could serve two targets and two two-operation
constructions, but both predicted nonpositive savings. No candidate trials
ran; the frontier remains 123,519. Wave231's Alex, Ghazaros, and Tony kernels
were all RUNNING at the 21:44 UTC check, so their current CSV outputs were not
available yet.

Evidence: [`wave231-pending-kernels.json`](wave231-pending-kernels.json),
[`wave232-early-liveness-pilot.json`](wave232-early-liveness-pilot.json),
and [`leaderboard-refresh-20261231T2145Z.json`](leaderboard-refresh-20261231T2145Z.json).

## Latest public refresh — 2026-12-31 (Wave233)

Alex Rudolph's fresh completed output replayed validly at 123,519 and supplied
zero strict row updates. The frontier remains unchanged. Ghazaros and Tony
Meta-Port were still RUNNING at the 21:50 UTC check.

Evidence: [`wave233-public-refresh-audit.json`](wave233-public-refresh-audit.json),
[`submission-60785657.json`](submission-60785657.json), and
[`leaderboard-refresh-20261231T2151Z.json`](leaderboard-refresh-20261231T2151Z.json).

## Latest refresh and search — 2026-12-31 (Wave234)

Ghazaros's completed public output replayed validly at 123,519 with zero strict
row updates. A same-value DAG rewrite pilot checked 20 long rows: 3,382
alternatives produced 24 smaller-cone exact-valid trials and no wins. An exact
root-cover search checked the same panel in 513 nodes, validated all 20 rows,
and found no wins. A lifetime-extension pilot found one overwritten duplicate
value but no feasible dead register, so it ran zero trials. Public CLI
discovery checked 400 competition kernels plus search/owner lookups and found
no exact Cong Lu artifact; that result is limited to surfaced public results.
Tony Meta-Port remained RUNNING at the latest kernel status check. The 22:06
UTC leaderboard query still had Cong Lu first at 118,087.

Evidence: [`wave234-public-refresh-audit.json`](wave234-public-refresh-audit.json),
[`wave234-same-value-dag-rewrite.json`](wave234-same-value-dag-rewrite.json),
[`wave234-root-cover-search.json`](wave234-root-cover-search.json),
[`wave234-lifetime-reuse.json`](wave234-lifetime-reuse.json),
[`wave234-leader-public-discovery.json`](wave234-leader-public-discovery.json),
[`submission-60785657.json`](submission-60785657.json), and
[`leaderboard-refresh-20261231T2206Z.json`](leaderboard-refresh-20261231T2206Z.json).

## Latest search and public source check — 2026-12-31 (Wave235)

The expanded pair-specific cut/regrow audit checked all 16 eligible plans
across the 20 longest rows. Ten candidates exact-validated, six failed, and
every valid candidate was one instruction longer than its 259-instruction
baseline. The remaining ten rows had no eligible plans. Public source searches
found no attributable artifact for Isaiah @ Tufa Labs or Gnomes Alone within
the queried Kaggle results. Tony Meta-Port was still RUNNING at 22:35:39 UTC;
no new public CSV was available. The latest leaderboard query had Cong Lu at
118,087.

Evidence: [`wave235-cut-regrow-expanded.json`](wave235-cut-regrow-expanded.json),
[`wave235-cut-regrow.json`](wave235-cut-regrow.json),
[`wave235-public-source-audit.json`](wave235-public-source-audit.json),
[`wave235-public-refresh-audit.json`](wave235-public-refresh-audit.json), and
[`leaderboard-refresh-20261231T2235Z.json`](leaderboard-refresh-20261231T2235Z.json).

## Latest synthesis and public source search — 2026-12-31 (Wave236)

Single-target prefix resynthesis scanned 459 cut opportunities on the 10
longest rows. No expression passed the three-instruction positive-saving gate,
so the pilot produced zero candidate specs, exact trials, or strict wins.
Exact-name public kernel, dataset, and model searches for ranks 4–10 found no
attributable source or CSV. Tony Meta-Port remained RUNNING at 22:49:21 UTC.
The 22:50 leaderboard query still had Cong Lu at 118,087.

Evidence: [`wave236-single-target-resynthesis.json`](wave236-single-target-resynthesis.json),
[`wave236-public-source-audit.json`](wave236-public-source-audit.json),
[`wave236-public-refresh-audit.json`](wave236-public-refresh-audit.json), and
[`leaderboard-refresh-20261231T2250Z.json`](leaderboard-refresh-20261231T2250Z.json).

Wave229 also audited six new public output CSVs. Every candidate was valid and
none improved 123,519. Two additional kernels had no submission CSV; one
failed an obsolete score assertion. Tony Meta-Port remained RUNNING at the
21:09 UTC leaderboard refresh. Evidence:
[`wave229-public-refresh-audit.json`](wave229-public-refresh-audit.json) and
[`leaderboard-refresh-20261231T2109Z.json`](leaderboard-refresh-20261231T2109Z.json).

## Previous verified frontier — 2026-12-31 (Wave226)

The exact-valid frontier was **123,521** across all 1,000 puzzles, with
SHA-256 `dd92205e307ac095e2b88e9955733d9513c4bb6b0e89157cb54b9ebc332cb2ea`.
Submission **60784564** completed at 123,521. Cong Lu led at **118,087**; the
gap was **5,434**, and **5,435** further savings were needed to pass.

Wave226 found zero strict updates across the early and late public refreshes,
top-score artifact sweep, target-directed two-step scan, backward-beam search,
and value-diverse Triwalk probes. Cong Lu's public submission 60665089
returned 403 on download; no access workaround was attempted. Tony Meta-Port
was still RUNNING at the 20:24 UTC check.

Evidence: [`submission-60784564.json`](submission-60784564.json),
[`wave226-leaderboard-snapshot-20261231T2018Z.json`](wave226-leaderboard-snapshot-20261231T2018Z.json),
[`wave226-pending-kernel-20261231T2024Z.json`](wave226-pending-kernel-20261231T2024Z.json),
[`wave226-baseline-equivalence.json`](wave226-baseline-equivalence.json),
[`wave226-public-refresh-early.json`](wave226-public-refresh-early.json),
[`wave226-public-refresh-late-completed.json`](wave226-public-refresh-late-completed.json),
[`wave226-alex-rudolph-late-audit.json`](wave226-alex-rudolph-late-audit.json),
[`wave226-ghazaros-error-chunk-audit.json`](wave226-ghazaros-error-chunk-audit.json),
[`wave226-topscore-artifact-sweep.json`](wave226-topscore-artifact-sweep.json),
[`wave226-two-step-target-scan.json`](wave226-two-step-target-scan.json),
[`wave226-backward-beam.json`](wave226-backward-beam.json),
[`wave226-value-fusion.json`](wave226-value-fusion.json),
[`wave226-value-fusion-wide.json`](wave226-value-fusion-wide.json), and
[`wave226-fresh-movers.json`](wave226-fresh-movers.json).

## Previous verified frontier — 2026-12-31 (Wave223 active)

The exact-valid frontier is **123,521** across all 1,000 puzzles. Submission
**60776534** is COMPLETE at the same score; the submitted file replayed
exactly. Cong Lu remains first at **118,087**, a **5,434-instruction** gap;
5,435 more savings are needed to pass. Top 1 has not been reached.

The latest public refresh accepted three strict rows (`scored_0622` 149→148,
`scored_0836` 169→167, and `scored_0587` 137→136). A StructSolver V24/V25
probe found no further strict row. V19–V22 and local Triwalk also found none.
An additional sweep of ten public datasets audited 14 unique portfolio CSVs
and supplied no further strict row.
V23 completed all five targets. Its candidate exact-replayed at 123,526, then
merged against `work/best_now55.csv` with zero strict updates. Kaggle rejected
the V24 push after the weekly GPU quota was exhausted, and V25 remains local.
Submission 60776534 remains the best submitted file.

Evidence: [`wave223-public-refresh-audit.json`](wave223-public-refresh-audit.json),
[`wave223-public-refresh-latest-audit.json`](wave223-public-refresh-latest-audit.json),
[`wave223-public-next-audit.json`](wave223-public-next-audit.json),
[`wave223-v23-run.json`](wave223-v23-run.json),
[`wave223-v23-audit.json`](wave223-v23-audit.json),
[`submission-60776534.json`](submission-60776534.json),
[`wave223-structsolver-v24-v25-audit.json`](wave223-structsolver-v24-v25-audit.json),
[`wave223-v19-audit.json`](wave223-v19-audit.json),
[`wave223-v20-run.json`](wave223-v20-run.json),
[`wave223-v20-audit.json`](wave223-v20-audit.json),
[`wave223-v21-run.json`](wave223-v21-run.json),
[`wave223-v21-audit.json`](wave223-v21-audit.json),
[`wave223-v22-run.json`](wave223-v22-run.json),
[`wave223-v22-audit.json`](wave223-v22-audit.json),
[`wave223-alex-register-allocator-audit.json`](wave223-alex-register-allocator-audit.json),
[`wave223-structsolver-probe.json`](wave223-structsolver-probe.json),
[`wave223-triwalk-hard-audit.json`](wave223-triwalk-hard-audit.json),
[`wave223-submitted-best54-audit.json`](wave223-submitted-best54-audit.json),
and [`submission-60771741.json`](submission-60771741.json).

## Previous verified frontier — 2026-12-31 (Wave222)

The current portfolio exact-replays at **123,525** across all 1,000 puzzles.
One public row update shortened `scored_0508` from 172 to 171. Submission
**60766292** is COMPLETE at the replayed score. The current leader is **Cong
Lu — 118,087**, leaving a 5,438-instruction gap; top 1 has not been reached.
Kaggle staff welcomes open-source material in submissions; the exact treatment
of all reused public sequences is not specifically adjudicated.

Evidence: [`wave222-summary.json`](wave222-summary.json),
[`wave222-public-refresh-audit.json`](wave222-public-refresh-audit.json),
[`submission-60766292.json`](submission-60766292.json),
[`leaderboard-refresh-20261231T1034Z.json`](leaderboard-refresh-20261231T1034Z.json),
and [`wave221-gpu-v7-run.json`](wave221-gpu-v7-run.json).
The GPU v7 report is [`wave221-gpu-v7-report.json`](wave221-gpu-v7-report.json).

## Historical verified submission — 2026-12-22 (Wave138)

Wave138 exact-audited 21 unique Kaggle portfolios against 124,134: 18 new
candidate outputs and three prior controls. It accepted nine strict
one-instruction reductions from Alex Chilton's register allocator
output: `scored_0081`, `0176`, `0224`, `0299`, `0502`, `0504`, `0660`, `0839`,
and `0861`. Exact replay passed all 1,000 puzzles at **124,125**; SHA-256 is
`3c1536c3eb885be1e23107c31462d62a515b7c05e68b06d07faca230caeb11c2`.
Submission **60284027** is COMPLETE at the same score.

At the 16:06 UTC Kaggle CLI snapshot, `Isaiah @ Tufa Labs` remains first at
**119,119**, a 5,006-instruction gap; 5,007 additional savings are needed to
pass. Top 1 is not reached. The Sidhaarth seedbank/LNS pilot exact-checked all
15 hard-panel rows in 1,067.9 seconds with no strict update.

Evidence: [`wave138-summary.json`](wave138-summary.json),
[`wave138-public-kernel-audit.json`](wave138-public-kernel-audit.json),
[`wave138-seedbank-lns-pilot.json`](wave138-seedbank-lns-pilot.json),
[`replay-20261222-wave138.json`](replay-20261222-wave138.json),
[`submission-60284027.json`](submission-60284027.json), and
[`leaderboard-refresh-20261222T1603Z.json`](leaderboard-refresh-20261222T1603Z.json).

## Latest search — 2026-12-22 (Wave139)

Wave139 exact-audited two newly completed public portfolios and 15 standalone
register-polish candidates against 124,125. All candidates were valid; none
strictly improved the frontier. The register-polish run took 302.976 seconds
and replayed byte-identically at 124,125. The leader's public submission CSV
was inaccessible (403), and no reproducible solver artifact was found. The
current best submission remains **60284027**; no duplicate was made.

Evidence: [`wave139-summary.json`](wave139-summary.json),
[`wave139-public-kernel-audit.json`](wave139-public-kernel-audit.json),
[`wave139-register-polish-pilot.json`](wave139-register-polish-pilot.json),
[`wave139-leader-trace.json`](wave139-leader-trace.json), and
[`leaderboard-refresh-20261222T1623Z.json`](leaderboard-refresh-20261222T1623Z.json).

## Previous verified submission — 2026-12-22 (Wave137)

Wave137 lowered the exact-valid frontier from 124,135 to **124,134** on
`scored_0900` (146→145). Fourteen fresh public portfolio CSVs were audited
across the early and late refreshes; the late five-file audit found one strict
row update, and all accepted rows replayed valid. Full replay passed all 1,000
puzzles at 124,134; SHA-256 is
`9c4cc4e297998cddd8590b399969dafcc5eeae4769106555168f41a36420451e`.
Submission **60258732** is COMPLETE at the same score.

At the 05:48 UTC Kaggle CLI snapshot, `Isaiah @ Tufa Labs` remains first at
**119,119**, a 5,015-instruction gap; 5,016 additional savings are needed to
pass. Top 1 is not reached. The later Wave138 seedbank/LNS continuation
completed with no strict update; see
[`wave138-seedbank-lns-pilot.json`](wave138-seedbank-lns-pilot.json).

Evidence: [`wave137-summary.json`](wave137-summary.json),
[`wave137-public-refresh.json`](wave137-public-refresh.json),
[`wave137-late-kernel-audit.json`](wave137-late-kernel-audit.json),
[`replay-20261222-wave137.json`](replay-20261222-wave137.json),
[`submission-60258732.json`](submission-60258732.json), and
[`leaderboard-refresh-20261222T0547Z.json`](leaderboard-refresh-20261222T0547Z.json).

## Previous verified submission — 2026-12-22 (Wave136)

Wave136 exact-audited six fresh candidate files and 6,000 rows, finding one
strict reduction on `scored_0989` (75→74). Full replay passed all 1,000 puzzles
at **124,135**; SHA-256 is
`b7d98668b1f752ec5fae34993ba210c304ae56ebc9b63482057cec591ce19e1c`.
Submission **60256174** is COMPLETE at 124,135. At the 04:40 UTC CLI snapshot,
`Isaiah @ Tufa Labs` is first at 119,119, a 5,016-instruction gap; 5,017 further
savings are needed to pass. Top 1 is not reached. The full 1,000-row native
pass and the completed 15-row, 600-second-per-row search found no further
updates. See [`wave136-targeted-lns-15x600s.json`](wave136-targeted-lns-15x600s.json).

Evidence: [`wave136-summary.json`](wave136-summary.json),
[`wave135-followup-audit.json`](wave135-followup-audit.json),
[`wave134-public-kernel-124135.json`](wave134-public-kernel-124135.json),
[`replay-20261222-wave136.json`](replay-20261222-wave136.json),
[`submission-60256174.json`](submission-60256174.json), and
[`leaderboard-refresh-20261222T0440Z.json`](leaderboard-refresh-20261222T0440Z.json).

## Previous verified submission — 2026-12-22 (Wave135)

Wave135 audited 64 unique public program CSVs and 31,843 rows against the
124,139 frontier, finding two strict improvements: `scored_0257` (170→168) and
`scored_0860` (128→127). An independent 16-file/16,000-row kernel refresh
reproduced those rows. Full replay passed all 1,000 puzzles at **124,136**;
SHA-256 is
`3d8f28781bed4540457b2f0ec549fdfab6c4d8de6fbf2c31792f46db96e45634`.
Submission **60255258** is COMPLETE at 124,136. At the 04:19 UTC CLI snapshot,
`Isaiah @ Tufa Labs` is first at 119,119, a 5,017-instruction gap; 5,018 further
savings are needed to pass. Top 1 is not reached.

Evidence: [`wave135-summary.json`](wave135-summary.json),
[`wave134-public-refresh-0414.json`](wave134-public-refresh-0414.json),
[`wave135-initial-public-audit.json`](wave135-initial-public-audit.json),
[`replay-20261222-wave135.json`](replay-20261222-wave135.json),
[`submission-60255258.json`](submission-60255258.json), and
[`leaderboard-refresh-20261222T0419Z.json`](leaderboard-refresh-20261222T0419Z.json).

## Previous verified submission — 2026-12-22 (Wave134)

Wave134 merged six strict exact-valid row improvements from refreshed Alex
Rudolph and Goodpjw DAG-LNS portfolios, saving 6 instructions from 124,145 to
**124,139**. Full replay passed all 1,000 puzzles, and submission **60254003**
is COMPLETE at 124,139. At the 04:11 UTC CLI snapshot, the verified gap to the
119,119 leader was 5,020 instructions.

Evidence: [`wave134-summary.json`](wave134-summary.json),
[`wave134-public-audit.json`](wave134-public-audit.json),
[`replay-20261222-wave134.json`](replay-20261222-wave134.json),
[`submission-60254003.json`](submission-60254003.json), and
[`leaderboard-refresh-20261222T0411Z.json`](leaderboard-refresh-20261222T0411Z.json).

## Previous verified submission — 2026-12-22 (Wave133)

## Previous verified submission — 2026-12-21 (Wave127)

Wave127 reduced the 124,165 frontier by five instructions across five rows.
The improvements came from three public artifacts: Cosmorin's kernel supplied
three rows, Ozertuu's open-frontier kernel supplied one, and Ozertuu's SOTA
portfolio dataset supplied one. A later sweep of 14 unique candidate CSVs
found no more strict updates. Exact replay passed all 1,000 puzzles at
**124,160**; SHA-256 is
`1ba0f9b0174f4f25f2ea27edaa8c54a339cfcbc61afea43da303957f125a2394`.
Submission **60221630** is COMPLETE at 124,160. At the 13:43 UTC CLI snapshot,
`wata` remains first at 119,366, a 4,794-instruction gap; top 1 is not reached.
The candidate uses public competition artifacts, and prize eligibility for
reused sequences remains unresolved.

Evidence: [`wave127-summary.json`](wave127-summary.json),
[`wave127-public-data-audit.json`](wave127-public-data-audit.json),
[`replay-20261221-wave127.json`](replay-20261221-wave127.json),
[`submission-60221630.json`](submission-60221630.json), and
[`leaderboard-refresh-20261221T1343Z.json`](leaderboard-refresh-20261221T1343Z.json).

## Previous verified submission — 2026-12-21 (Wave123)

Wave123 found no strict update and submitted the best exact-valid 124,165
portfolio as Kaggle **60207840**. Waves124–126 tested refreshed public
outputs, shared-value synthesis, and a native LNS optimizer without improving
that frontier. See the Wave124–126 records and
[`submission-60207840.json`](submission-60207840.json).

## Previous verified submission — 2026-12-21 (Wave121)

The 1,000-row native search (30 seconds per puzzle, 24 workers) found no
strict update. The from-scratch `hcub_synth` pilot on `scored_0183` emitted a
14,045-instruction program, above the 4,096 limit. Wave121 submitted the
124,175 frontier as Kaggle **60204828**, marked COMPLETE. The public Goodpjw
124,174 output was not incorporated in Wave121; Wave122 later used a separate
public candidate portfolio that independently passed exact replay at 124,165.

Evidence: [`live-refresh-20261221-wave121.json`](live-refresh-20261221-wave121.json),
[`replay-20261221-wave121.json`](replay-20261221-wave121.json),
[`submission-60204828.json`](submission-60204828.json),
[`leaderboard-refresh-20261221T0644Z.json`](leaderboard-refresh-20261221T0644Z.json),
and [`current-baseline.json`](current-baseline.json).

## Previous verified submission — 2026-12-20 (Waves108–112)

Wave108 shortened scored_0154 from 143 to 141 and scored_0826 from 186 to 185, lowering the exact-valid frontier from **124,178** to **124,175**. Waves109–112 found no further strict updates. Wave111 audited 22 unique complete CSVs and a separate 34-file Lucifer partial set; Wave112 audited the refreshed Ishank portfolio and Alex Chilton's newly completed register allocator output. All accepted rows were valid, with no shorter rows. Exact replay passed all 1,000 puzzles. Kaggle submission **60171795** is COMPLETE at **124,175**, matching replay and SHA-256 5aec2d9945234264d90935afb7ac759aaa5b031aa2e0a03def46814245d4ab0f. The 15:07 UTC CLI leader wata is at **119,366**, leaving a **4,809** gap; 4,810 savings are needed to pass, so top 1 is not reached.

Evidence: live-refresh-20261220-wave108.json, live-refresh-20261220-wave109.json, live-refresh-20261220-wave110.json, live-refresh-20261220-wave111.json, live-refresh-20261220-wave112.json, lucifer-partial-audit-20261220-wave111.json, replay-20261220-wave112.json, submission-60171795.json, leaderboard-refresh-20261220T1507Z.json, and current-baseline.json.

## Previous verified submission — 2026-12-20 (Waves100–107)

Wave101 shortened `scored_0038` from 136 to 134, lowering the exact-valid frontier from **124,180** to **124,178**. Waves100 and 102–107 found no further strict updates. Wave107 audited 14 unique complete CSVs from eight refreshed public datasets and kernel outputs; Leo's 100 byte-identical variants also replayed valid with no strict update. Exact replay passed all 1,000 puzzles. Kaggle submission **60160738** is COMPLETE at **124,178**, matching replay and SHA-256 `22e367975d261c096b89e45652a310561642984b1b79ed7873d798aece8a5590`. The current leader `wata` is at **119,366**, leaving a **4,812** gap; top 1 is not reached.

Evidence: [`live-refresh-20261220-wave107.json`](live-refresh-20261220-wave107.json), [`replay-20261220-wave107.json`](replay-20261220-wave107.json), [`submission-60160738.json`](submission-60160738.json), [`leaderboard-refresh-20261220T1217Z.json`](leaderboard-refresh-20261220T1217Z.json), and [`current-baseline.json`](current-baseline.json).

## Previous verified improvement — 2026-12-19 (Wave91)

Wave90 reduced the exact-valid frontier from **124,203** to **124,200** with
two Ghazaros rows. A later refresh of the Ghazaros and Ishan public datasets
found no more strict updates. Wave91 downloaded Goodpjw's new gap-guided
kernel and shortened `scored_0658` from 158 to 157, producing **124,199**.
The staged file passed exact replay on all 1,000 puzzles, and Kaggle submission
**60125259** is COMPLETE at the same public score. Its SHA-256 is
`0e0a39c780c469288363c73372529a2a5f141476337c5efe9694790d3af7afc8`.
`wata` remains first at **119,490**, leaving a **4,709-point** gap. Top 1 is
not reached.

Evidence: [`live-refresh-20261219-wave90.json`](live-refresh-20261219-wave90.json),
[`live-refresh-20261219-wave90-late.json`](live-refresh-20261219-wave90-late.json),
[`live-refresh-20261219-wave91.json`](live-refresh-20261219-wave91.json),
[`replay-20261219-wave91.json`](replay-20261219-wave91.json),
[`submission-60124820.json`](submission-60124820.json),
[`submission-60125259.json`](submission-60125259.json),
[`leaderboard-refresh-20261219T1736Z.json`](leaderboard-refresh-20261219T1736Z.json),
and [`current-baseline.json`](current-baseline.json).

## Previous verified submission — 2026-12-19 (Wave88)

Wave88 audited 23 unique candidate CSVs against the **124,204** frontier and
accepted one strict exact-valid reduction: `scored_0694` (140→139), lowering
the verified score to **124,203** instructions. The Georgy bank's duplicate-ID
CSV was excluded from the standard merge and separately row-audited; it
supplied no shorter row. No invalid shorter rows were accepted. Exact local
evaluation passed all 1,000 scored puzzles. Kaggle submission **60117862** is
COMPLETE at **124,203**, matching the replay and artifact hash. The latest CLI
leaderboard keeps `wata` first at **119,490**, leaving a **4,713-instruction**
gap; top 1 is not reached.

Evidence: [`live-refresh-20261219-wave88.json`](live-refresh-20261219-wave88.json),
[`live-refresh-20261219-wave88-all.json`](live-refresh-20261219-wave88-all.json),
[`georgy-bank-row-audit-20261219-wave88.json`](georgy-bank-row-audit-20261219-wave88.json),
[`submission-60117862.json`](submission-60117862.json),
[`leaderboard-refresh-20261219T1444Z.json`](leaderboard-refresh-20261219T1444Z.json),
and [`current-baseline.json`](current-baseline.json).

## Previous verified submission — 2026-12-19 (Wave87)

Wave87 lowered the verified score from **124,206** to **124,204** by
shortening `scored_0350` (50→48). Kaggle submission **60115948** completed at
the replayed score. The public leader `wata` was at **119,490**, a
**4,714-instruction** gap. See `live-refresh-20261219-wave87.json`,
`submission-60115948.json`, and `leaderboard-refresh-20261219T1346Z.json`.

## Previous verified submission — 2026-12-19 (Wave83)

Kaggle submission **60112477** completed at **124,207**, matching exact replay
across all 1,000 scored puzzles. It resubmits the Wave82 frontier after the
bounded native search did not finish and produced no candidate file. The
public leader `wata` remains at **119,490**, leaving a **4,717-instruction**
gap; top 1 is not reached. See `native-optimizer-20261219-wave83.json`,
`submission-60112477.json`, and `live-refresh-20261219-wave82-final.json`.

Wave82's public refresh supplied one strict exact-valid reduction on
`scored_0934` (133→132), lowering the frontier from 124,208 to **124,207**.
Submission **60111108** is COMPLETE at that score. See
`live-refresh-20261219-wave82.json`, `live-refresh-20261219-wave82-final.json`,
`ghazaros-pool-audit-20261219-wave82.json`, and the Wave83 frontier report.

## Prior verified frontier — 2026-12-19 (Wave81)

Submission **60109844** completed at **124,208**, matching exact replay across
all 1,000 puzzles. Wave81's three-pass audit covered six unique portfolios,
including completed Ghazaros and Viktor kernels; it found no strict row
improvements, invalid rows, or skipped files. The submitted file is byte-
identical to the wave80 frontier. The public leader `wata` remains at
**119,490**, leaving a **4,718-instruction** gap. Top 1 is not reached. See
`submission-60109844.json`, `live-refresh-20261219-wave81-summary.json`,
`live-refresh-20261219-wave81-final.json`, and
`leaderboard-refresh-20261219T1119Z.json`.

The prior best-frontier submission **60108126** also completed at 124,208.
Wave80 found one strict improvement on `scored_0206`; wave81 added no shorter
rows and resubmitted the same exact-valid frontier by request. See
`submission-60108126.json`, `replay-20261219-wave80.json`,
`live-refresh-20261219-wave80-summary.json`, and `current-baseline.json`.

Wave80's original audit evidence is in `live-refresh-20261219-wave80.json`,
`live-refresh-20261219-wave80-final.json`, and
`leaderboard-refresh-20261219T1033Z.json`.

## 2026-12-18 22:34 UTC — best-frontier resubmission 60081036

Wave71 audited 17 unique complete portfolios and found **0 strict updates**.
The exact-valid frontier stayed at **124,309** instructions, and the replayed
file was resubmitted as Kaggle **60081036**. Kaggle returned **COMPLETE** with
public score **124,309**, matching local replay; this is an authorized duplicate
of **60080091**.

Evidence: `submission-60081036.json`, `live-refresh-20261219-wave71-all.json`,
`leaderboard-refresh-20261218T2234Z.json`, and `current-baseline.json`.

## 2026-12-18 21:48 UTC — final best-frontier resubmission 60080091

After wave70 completed, the exact-valid **124,309** frontier was replayed
again across all 1,000 scored puzzles and submitted as Kaggle **60080091**.
Kaggle returned **COMPLETE** with public score **124,309**, matching the local
replay. This is an authorized duplicate of **60079412**.

The current CLI leaderboard still has `wata` first at **119,490**, leaving a
verified gap of **4,819** instructions; top 1 remains unreached.

Evidence: `submission-60080091.json`,
`leaderboard-refresh-20261218T2148Z.json`, and `current-baseline.json`.

## 2026-12-18 21:44 UTC — wave70 worker negative control

The completed Ghazaros worker ran two 21-puzzle search shards for 1,800
seconds per puzzle. It produced no improved programs. Its empty candidate CSV
was skipped because it did not contain the full puzzle ID set; the audit then
exact-replayed the unchanged merged frontier, which remained valid and
byte-identical at **124,309**. No duplicate submission was made.

Evidence: `live-refresh-20261219-wave70.json` and the downloaded worker
`results.jsonl`.

## 2026-12-18 21:26 UTC — wave69 negative control

Two newly refreshed public portfolios were exact-audited against the
**124,309** frontier. Both candidate files were valid; they supplied **0
strict row updates**, so the merged output stayed byte-identical and no
duplicate submission was made.

Evidence: `live-refresh-20261219-wave69.json` and `current-baseline.json`.

## 2026-12-18 21:17 UTC — verified best resubmission 60079412

The exact-valid 124,309 frontier was replayed again across all 1,000 scored
puzzles and resubmitted as Kaggle **60079412**. Kaggle returned **COMPLETE**
with public score **124,309**, matching the local replay. This is an authorized
resubmission of **60077980**; output SHA-256 remains
`7eea050f072034af11e39696434bfb3fca389d784864bd3034803e74f2f64b1b`.

Evidence: `evals/submission-60079412.json` and `evals/current-baseline.json`.

## 2026-12-18 21:08 UTC — wave68 negative control

Seven newly updated public kernels and five newly updated datasets were
exact-audited against the **124,309** frontier. Nine SHA-256-unique complete
portfolios were valid and supplied **0 strict row updates**; no duplicate
submission was made. The pending Ghazaros worker still has no downloadable
output.

Evidence: `live-refresh-20261219-wave68.json` and `current-baseline.json`.

## 2026-12-18 20:55 UTC — native worker-shard negative control

The local native `elfopt-goodpjw16.exe` pass ran for 300 seconds on each of
the 21 IDs assigned to the pending Ghazaros `tw_cycles` worker shard, using
eight workers. Exact replay stayed valid across all 1,000 rows and supplied
**0 strict updates**; the output was byte-identical at 124,309.

Evidence: `native-elfopt-20261219-wave67-worker-slot1.json`.

## 2026-12-18 20:35 UTC — wave67 negative control

Three newly updated public kernels and one newly updated dataset were
exact-audited against the **124,309** frontier. Four SHA-256-unique complete
portfolios were valid and supplied **0 strict row updates**, so the submitted
frontier was retained and no duplicate submission was made.

Evidence: `live-refresh-20261219-wave67.json` and `current-baseline.json`.

## 2026-12-18 20:26 UTC — wave66 frontier and submission 60077980

The fresh wave66 public refresh supplied two strict exact-valid reductions:
`scored_0045` (145→144) and `scored_0055` (71→69). Exact replay passed all
1,000 rows at **124,309**. Kaggle submission **60077980** completed with
public score **124,309**, matching local replay; the output SHA-256 is
`7eea050f072034af11e39696434bfb3fca389d784864bd3034803e74f2f64b1b`.

The 20:26 UTC leaderboard snapshot still puts `wata` first at **119,490**,
leaving a verified gap of **4,819** instructions. Top 1 remains unreached.

Evidence: `live-refresh-20261219-wave66.json`, `submission-60077980.json`,
`leaderboard-refresh-20261218T2026Z.json`, and `current-baseline.json`.

## 2026-12-18 20:24 UTC — native elfopt wave65 negative control

The native `elfopt-goodpjw16.exe` pass ran for 30 seconds on each of the 250
longest frontier programs with eight workers. Exact replay remained valid for
all 1,000 scored puzzles and supplied **0 strict updates**; the output was
byte-identical to the 124,312 frontier. No submission was made.

Evidence: `native-elfopt-20261219-wave65.json`.

## 2026-12-18 19:48 UTC — wave65 pool refresh negative control

The two newly updated public kernels and two newly updated datasets were
exact-audited against the **124,312** frontier. Four SHA-256-unique complete
portfolios were accepted, and Ghazaros's `pool.json` was additionally scanned
for all 1,000 puzzle candidate lists. Every checked row was valid; neither
path supplied a strict row update, so the frontier output stayed byte-identical.
No duplicate submission was made.

Evidence: `live-refresh-20261219-wave65.json` and
`leaderboard-refresh-20261218T2000Z.json`.

## 2026-12-18 19:35 UTC — wave64 negative control

The new Akib register-analysis output and the built-in
`prune_redundant_target_branches` optimizer were exact-validated across the
1,000-puzzle frontier. Both supplied **0 strict row updates** and preserved
the output byte-for-byte at **124,312**. One Ghazaros worker kernel remains
pending. No duplicate submission was made.

Evidence: `live-refresh-20261219-wave64.json` and `current-baseline.json`.

## 2026-12-18 19:22 UTC — wave63 negative control

Ten fresh outputs from the Sharad v167 forks, Akib double-deletion search,
Jinusun register-wall atlas, and related refreshes were exact-audited against
the **124,312** frontier. Every accepted row was valid; the audit supplied
**0 strict row updates** and preserved the output byte-for-byte. One Ghazaros
worker kernel was still running and remains pending. No duplicate submission
was made.

Evidence: `live-refresh-20261219-wave63.json` and `current-baseline.json`.

## 2026-12-18 19:04 UTC — wave62 negative control

Eight fresh public candidate outputs and a native `elfopt-goodpjw16.exe` probe
over the 250 longest rows were exact-audited against the **124,312** frontier.
All accepted rows were valid; both paths supplied **0 strict row updates** and
preserved the frontier output byte-for-byte. No duplicate submission was made.

Evidence: `live-refresh-20261219-wave62.json` and `current-baseline.json`.

## 2026-12-18 18:33 UTC — wave61 negative control

Twenty fresh candidate files from the completed kernel refresh were exact-
audited against the **124,312** wave60 frontier. Every accepted row was valid;
the audit supplied **0 strict row updates** and preserved the wave60 output
byte-for-byte. No duplicate submission was made.

Evidence: `live-refresh-20261219-wave61.json` and `current-baseline.json`.

## 2026-12-18 18:19 UTC — wave60 frontier and submission 60074289

The wave60 refresh supplied two strict exact-valid reductions, `scored_0576`
(152→151) and `scored_0760` (97→96), lowering the frontier from **124,314**
to **124,312**. Exact replay passed all 1,000 rows. Kaggle submission
**60074289** completed with public score **124,312**, matching local replay.
The merged output SHA-256 is
`9118d94c50cb67d78855c9185206f6a2fdefe861bd0fd877c258c1334cd2419f`.

The 18:19 UTC leaderboard snapshot puts `wata` first at **119,490** and `67`
second at **119,500**, leaving a verified gap of **4,822** instructions. Top 1
remains unreached.

Evidence: `live-refresh-20261219-wave60.json`, `submission-60074289.json`,
`leaderboard-refresh-20261218T1819Z.json`, and `current-baseline.json`.

## 2026-12-18 17:25 UTC — wave59 frontier and submission 60072352

Dennis's public program portfolio supplied one strict exact-valid reduction,
`scored_0105` (139→138), lowering the frontier from **124,315** to
**124,314**. Exact replay passed all 1,000 rows. Kaggle submission
**60072352** completed with public score **124,314**, matching local replay.
The merged output SHA-256 is
`810959d5b769e50ccfd517aeea314de30990e8b878341e43fbceff079adfdfb7`.

The 17:25 UTC leaderboard snapshot puts `wata` first at **119,490** and `67`
second at **119,500**, leaving a verified gap of **4,824** instructions. Top 1
remains unreached.

Evidence: `live-refresh-20261218-wave59.json`,
`leaderboard-refresh-20261218T1725Z.json`, and `current-baseline.json`.

## 2026-12-18 15:16 UTC — wave57 negative control

Five complete outputs from Boruikang, Ghazaros, Prvsiyan, and Dennis were
exact-audited against the **124,315** frontier. Every selected row was valid;
the audit supplied **0 strict row updates** and preserved the wave56 output
byte-for-byte. No duplicate submission was made.

Evidence: `live-refresh-20261218-wave57.json` and `current-baseline.json`.

## 2026-12-18 14:21 UTC — wave56 frontier and submission 60065840

Goodpjw's refreshed deep-rebuild portfolio supplied one strict exact-valid
reduction, `scored_0359` (102→101), lowering the frontier from **124,316** to
**124,315**. Exact replay passed all 1,000 rows. Kaggle submission
**60065840** completed with public score **124,315**, matching local replay.
The merged output SHA-256 is
`79ea79dfb3de0ad9d2c00d00fdd945427fd2b208c30a1d962e132cf5aae4251d`.

The 14:21 UTC leaderboard snapshot puts `wata` first at **119,490**, leaving
a verified gap of **4,825** instructions. Top 1 remains unreached.

Evidence: `live-refresh-20261218-wave56.json`,
`leaderboard-refresh-20261218T1421Z.json`, and `current-baseline.json`.

## 2026-12-18 13:53 UTC — waves52–54 negative controls

Wave52 audited six complete portfolios from Avazaku, Dariush, Hazard, Prvsiyan,
and Yummyummy; wave53 audited six Sharad v161 fork outputs. Every selected row
was valid, and both waves supplied **0 strict row updates**. Wave54 then ran
`elfopt-latest.exe` on the 200 longest rows for 10 seconds per puzzle with eight
workers; it also supplied **0 strict updates**. All outputs stayed byte-identical
to wave51 at **124,316**. No duplicate submission was made.

Evidence: `live-refresh-20261218-wave52.json`,
`live-refresh-20261218-wave53.json`, and `live-refresh-20261218-wave54.json`.

## 2026-12-18 13:11 UTC — wave51 frontier and submission 60063052

Boruikang's refreshed live-intel portfolio supplied one strict exact-valid
reduction, `scored_0765` (170→169), lowering the frontier from **124,317** to
**124,316**. Exact replay passed all 1,000 rows. Kaggle submission
**60063052** completed with public score **124,316**, matching local replay.
The merged output SHA-256 is
`393b2a15d50a88ddb428fd6867af35498afab9236e8e73e2c24a03803f715844`.

The 13:11 UTC leaderboard snapshot puts `wata` first at **119,490**, leaving
a verified gap of **4,826** instructions. Top 1 remains unreached.

Evidence: `live-refresh-20261218-wave51.json`,
`leaderboard-refresh-20261218T1311Z.json`, and `current-baseline.json`.

## 2026-12-18 12:49 UTC — wave50 frontier and submission 60062207

Helloromiro's graph rewrite output supplied three strict exact-valid reductions:
`scored_0040` (163→162), `scored_0279` (244→243), and `scored_0708`
(138→136). The frontier fell from **124,321** to **124,317**. Exact replay
passed all 1,000 rows. Kaggle submission **60062207** completed with public
score **124,317**, matching local replay. The merged output SHA-256 is
`ebbec146c7a44564070acd712cb6fac555d77c3324f8aed7f6bf5c1f1d244269`.

The 12:49 UTC leaderboard snapshot puts `wata` first at **119,490**, leaving
a verified gap of **4,827** instructions. Top 1 remains unreached.

Evidence: `live-refresh-20261218-wave50.json`,
`leaderboard-refresh-20261218T1249Z.json`, and `current-baseline.json`.

## 2026-12-18 06:10 UTC — wave49 frontier and submission 60045878

Sefa's HYPERWALK Pollard-Rho output supplied one strict exact-valid reduction,
`scored_0476` (188→187), lowering the frontier from **124,322** to
**124,321**. Exact replay passed all 1,000 rows. Kaggle submission
**60045878** completed with public score **124,321**, matching local replay.
The merged output SHA-256 is
`ebfea193cd0a34186854c176b801e92c49a4bd6215abd3b007bece6bb2ae155e`.

The 06:09 UTC leaderboard snapshot puts `wata` first at **119,533**, leaving
a verified gap of **4,788** instructions. Top 1 remains unreached.

Evidence: `live-refresh-20261218-wave49.json`,
`leaderboard-refresh-20261218T0610Z.json`, and `current-baseline.json`.

## 2026-12-18 05:37 UTC — frontier resubmission 60044813

The verified wave44 frontier was submitted again at the user's request after
waves47–48 produced no strict row updates. Kaggle accepted submission
**60044813** for `merged-wave44.csv`; it completed with public score
**124,322**, matching the local exact-valid score. The output SHA-256 is
`a016730bb67582dcec2b6a4a962ad0e7c93b6d1f7bd22459c5df7de6398afe1c`.

Evidence: `current-baseline.json`, `logs/experiment-log.md`, and Kaggle
submission ref `60044813`.

## 2026-12-18 05:32 UTC — wave47–48 negative controls

Boruikang, Ghazaros, Ishan, and Viktor artifacts were exact-audited against
the 124,322 frontier. All selected rows were valid on 1,000 puzzles; the
audits supplied **0 strict row updates** and preserved the wave44 output
byte-for-byte. Evidence: `live-refresh-20261218-wave47.json`,
`live-refresh-20261218-wave47-ghazaros.json`, and
`live-refresh-20261218-wave48.json`.

## 2026-12-18 05:17 UTC — wave45–46 negative controls

Six fresh public portfolios were exact-audited in two passes: Sefa, Jinusun, and Omralinov in wave45, followed by ELDLABL0, Dariush, and Ramprasad in wave46. All candidates were valid on 1,000 puzzles; both audits supplied **0 strict row updates** and preserved the 124,322 frontier byte-for-byte. No duplicate submission was made. Evidence: [`live-refresh-20261218-wave45.json`](live-refresh-20261218-wave45.json), [`live-refresh-20261218-wave46.json`](live-refresh-20261218-wave46.json), and [`current-baseline.json`](current-baseline.json).

## 2026-12-18 04:55 UTC — wave44 frontier and submission

The fresh kernel refresh supplied two complete portfolios for audit. Ozertuu supplied one strict exact-valid reduction, `scored_0215` (151→150), lowering the frontier from **124,323** to **124,322**; Banany's portfolio was valid but supplied no additional row. Exact replay passed all 1,000 rows, and Kaggle submission **60043374** returned **124,322** with status COMPLETE. The fresh CLI snapshot reports `wata` at **119,533**, leaving a **4,789-instruction** gap. Evidence: [`live-refresh-20261218-wave44.json`](live-refresh-20261218-wave44.json), [`leaderboard-refresh-20261218T0455Z.json`](leaderboard-refresh-20261218T0455Z.json), [`current-baseline.json`](current-baseline.json), and raw artifacts under ignored `work/refresh-20261218-live/wave44/`.

## 2026-12-18 04:20 UTC — wave43 negative audit and resubmission

Wave42's Jtheyogi HyperWalk 100×60-second control was valid and byte-identical at **124,323**, with zero strict updates; its compact record is [`live-refresh-20261218-wave42.json`](live-refresh-20261218-wave42.json). The Cosmorin notebook `how-to-hit-124-319-public-exact-lab-x-carbon` was then pulled from Kaggle and its embedded gzip/base64 portfolio was decoded locally. The committed wave43 record includes the candidate hash, puzzle hash, replay score **124,424**, and `valid: true`; it supplied **0 strict row updates** over the 124,323 frontier. The merged output remained byte-identical and valid. Per the authorized submission policy, the verified frontier was resubmitted as Kaggle submission **60042238**, which returned **124,323** with status COMPLETE. The fresh CLI snapshot reports `wata` at **119,533**, leaving a **4,790-instruction** gap. Evidence: [`live-refresh-20261218-wave43.json`](live-refresh-20261218-wave43.json), [`leaderboard-refresh-20261218T0420Z.json`](leaderboard-refresh-20261218T0420Z.json), [`current-baseline.json`](current-baseline.json), and raw artifacts under ignored `work/refresh-20261218-live/wave43/`.

## 2026-12-16 12:03 UTC — wave31 retry frontier and submission

The wave31 retry completed all 10 previously timed-out sources. Twelve SHA-256-unique complete candidate files were exact-audited; two partial or incomplete files were skipped, no invalid candidate rows were accepted, and Leoprovorov supplied two strict rows lowering the frontier from 124,448 to **124,444**. Exact replay passed all 1,000 rows, and Kaggle submission `59959563` returned **124,444**. The downloaded leaderboard snapshot reports `wata` at **119,786**, leaving a verified gap of **4,658 instructions**. Evidence: [`live-refresh-20261216-wave31.json`](live-refresh-20261216-wave31.json), [`leaderboard-refresh-20261216T1203Z.json`](leaderboard-refresh-20261216T1203Z.json), and [`current-baseline.json`](current-baseline.json).

## 2026-12-16 02:46 UTC — wave30 frontier and submission

The wave30 refresh changed 89 kernel listings and 19 dataset listings. The audit scanned 45 SHA-256-unique complete candidate files in the new staging roots; 17 partial, duplicate-ID, or incomplete files were skipped, no invalid candidate rows were accepted, and nine strict rows lowered the frontier from 124,461 to **124,448**. Alex Chilton's refreshed Rudolph dataset supplied eight rows and Ozertuu supplied one. Exact replay passed all 1,000 rows, and Kaggle submission `59945483` returned **124,448**. The downloaded leaderboard snapshot reports `67` at **119,800**, leaving a verified gap of **4,648 instructions**. Evidence: [`live-refresh-20261216-wave30.json`](live-refresh-20261216-wave30.json), [`leaderboard-refresh-20261216T0246Z.json`](leaderboard-refresh-20261216T0246Z.json), and [`current-baseline.json`](current-baseline.json).

## 2026-12-15 12:43 UTC — wave29 frontier and submission

The wave29 refresh changed 16 kernel listings and 14 dataset listings. The audit scanned 40 SHA-256-unique complete candidate files in the new staging roots; refreshed packages can include historical CSVs. All selected rows were valid. Alex Chilton's refreshed Rudolph dataset supplied five strict rows (`scored_0344`, `scored_0408`, `scored_0460`, `scored_0502`, and `scored_0977`), lowering the frontier from 124,466 to **124,461**. Exact replay passed all 1,000 rows, and Kaggle submission `59912960` returned **124,461**. The downloaded leaderboard snapshot reports `67` at **119,800**, leaving a verified gap of **4,661 instructions**. Evidence: [`live-refresh-20261215-wave29.json`](live-refresh-20261215-wave29.json), [`leaderboard-refresh-20261215T1243Z.json`](leaderboard-refresh-20261215T1243Z.json), and [`current-baseline.json`](current-baseline.json).

## 2026-12-14 17:24 UTC — wave28 frontier and submission

The wave28 Kaggle refresh supplied 13 changed kernels and 9 changed datasets. Eighteen SHA-256-unique complete portfolios were exact-audited; all selected rows were valid. Alex Chilton's refreshed Rudolph dataset supplied `scored_0096` (161→160), lowering the frontier from 124,467 to **124,466**. Exact replay passed all 1,000 rows, and Kaggle submission `59879492` returned **124,466**. The downloaded leaderboard snapshot reports `67` at **120,200**, leaving a verified gap of **4,266 instructions**. Evidence: [`live-refresh-20261214-wave28.json`](live-refresh-20261214-wave28.json), [`leaderboard-refresh-20261214T1724Z.json`](leaderboard-refresh-20261214T1724Z.json), and [`current-baseline.json`](current-baseline.json).

## 2026-12-14 15:21 UTC — wave27 negative control

The wave27 refresh supplied 2 changed kernels and 2 changed datasets. Two SHA-256-unique complete portfolios were exact-audited; all selected rows were valid and **0 strict updates** beat the 124,467 frontier. The rebuilt output was byte-identical, so the existing Kaggle submission `59869457` was retained and no duplicate submission was made. Evidence: [`live-refresh-20261214-wave27-negative.json`](live-refresh-20261214-wave27-negative.json), [`live-refresh-20261214-wave26-negative.json`](live-refresh-20261214-wave26-negative.json), and [`current-baseline.json`](current-baseline.json).

## 2026-12-14 14:50 UTC — wave26 negative control

The wave26 refresh supplied 15 changed kernels and 8 changed datasets. Fourteen SHA-256-unique complete portfolios were exact-audited; one malformed or partial file was skipped, no invalid candidate rows were accepted, and **0 strict updates** beat the 124,467 frontier. The rebuilt output was byte-identical, so the existing Kaggle submission `59869457` was retained and no duplicate submission was made. Evidence: [`live-refresh-20261214-wave26-negative.json`](live-refresh-20261214-wave26-negative.json), [`live-refresh-20261214-wave25.json`](live-refresh-20261214-wave25.json), and [`current-baseline.json`](current-baseline.json).

## 2026-12-14 13:35 UTC — wave25 frontier and submission

The wave25 Kaggle refresh supplied 33 changed kernels and 20 changed datasets. Forty-three SHA-256-unique complete portfolios were exact-audited; one malformed or partial file was skipped and no invalid candidate rows were accepted. Alex Chilton's refreshed Rudolph dataset supplied `scored_0744` (261→260), lowering the frontier from 124,468 to **124,467**. Exact replay passed all 1,000 rows, and Kaggle submission `59869457` returned **124,467**. The downloaded leaderboard snapshot reports `67` at **120,300**, leaving a verified gap of **4,167 instructions**. Evidence: [`live-refresh-20261214-wave25.json`](live-refresh-20261214-wave25.json), [`leaderboard-refresh-20261214T1335Z.json`](leaderboard-refresh-20261214T1335Z.json), and [`current-baseline.json`](current-baseline.json).

## 2026-12-14 12:02 UTC — wave24 frontier and submission

The wave24 Kaggle refresh supplied 4 changed kernels and 4 changed datasets. Seven SHA-256-unique complete portfolios were exact-audited; one malformed or partial file was skipped. The merged output was valid with 24 strict row updates, lowering the frontier from 124,502 to **124,468**. Exact replay passed all 1,000 rows, and Kaggle submission `59865499` returned **124,468**. The downloaded leaderboard snapshot reports `67` at **120,300**, leaving a verified gap of **4,168 instructions**. Evidence: [`live-refresh-20261214-wave24.json`](live-refresh-20261214-wave24.json), [`leaderboard-refresh-20261214T0843Z.json`](leaderboard-refresh-20261214T0843Z.json), and [`current-baseline.json`](current-baseline.json).

## 2026-12-13 08:18 UTC — frontier 124,502

The wave23 Kaggle refresh supplied 26 changed kernels and 7 changed datasets. Twenty-seven SHA-256-unique complete portfolios were exact-audited; two malformed or partial files were skipped and no invalid candidate rows were accepted. Alex Chilton's refreshed Rudolph dataset supplied **35 strict exact-valid row reductions**, lowering the frontier from 124,542 to **124,502**. Independent replay passed all 1,000 rows; output SHA-256 is `00b2dd1f659c14580d25aa3c89cb775c073042bfc0b6966c116bd3b712dfe08`. Kaggle submission **59797237** returned **124,502**, matching replay. The fresh CLI leader is `67` at **121,200**, leaving a verified gap of **3,302 instructions**. Evidence: [`live-refresh-20261213-wave23.json`](live-refresh-20261213-wave23.json), [`leaderboard-refresh-20261213T0818Z.json`](leaderboard-refresh-20261213T0818Z.json), and [`current-baseline.json`](current-baseline.json).

## 2026-12-12 16:14 UTC — frontier 124,542

The wave22 Kaggle refresh supplied 22 changed kernels and 8 changed datasets. Twenty-nine SHA-256-unique complete portfolios were exact-audited; two malformed or partial files were skipped and no invalid candidate rows were accepted. Alex Chilton's refreshed Rudolph dataset supplied **154 strict exact-valid row reductions**, lowering the frontier from 124,773 to **124,542**. Independent replay passed all 1,000 rows; output SHA-256 is `08bce3f75048a14605d2ea7a88a6d81741b924411e26bfb2536f8c7a4e14da04`. Kaggle submission **59761599** returned **124,542**, matching replay. The fresh CLI leader is `Grinch's Ultimatum` at **122,044**, leaving a verified gap of **2,698 instructions**. Evidence: [`live-refresh-20261212-wave22.json`](live-refresh-20261212-wave22.json), [`leaderboard-refresh-20261212T1614Z.json`](leaderboard-refresh-20261212T1614Z.json), and [`current-baseline.json`](current-baseline.json).

## 2026-12-12 08:00 UTC — frontier 124,773

The wave21 Kaggle refresh supplied 64 changed kernels and 18 changed datasets. Seventy-seven SHA-256-unique complete portfolios were exact-audited; six malformed or partial files were skipped and one invalid candidate row was rejected. Alex Chilton's refreshed Rudolph dataset supplied **9 strict exact-valid row reductions**, lowering the frontier from 124,782 to **124,773**. Independent replay passed all 1,000 rows; output SHA-256 is `8274c663ef115600dc1faef5fa05cdcb451aaf0e62f68f2a9dee362dc7507ff4`. Kaggle submission **59739228** returned **124,773**, matching replay. The fresh CLI leader is `Grinch's Ultimatum` at **122,054**, leaving a verified gap of **2,719 instructions**. Evidence: [`live-refresh-20261212-wave21.json`](live-refresh-20261212-wave21.json), [`leaderboard-refresh-20261212T0800Z.json`](leaderboard-refresh-20261212T0800Z.json), and [`current-baseline.json`](current-baseline.json).

## 2026-12-12 06:20 UTC — wave20 negative control

The wave20 Kaggle refresh supplied 4 changed kernels and 3 changed datasets. Six SHA-256-unique complete portfolios were exact-audited; every selected row was valid and **0 strict row updates** beat the 124,782 frontier. The rebuilt output stayed byte-identical at SHA-256 `e4fd285deb400e65ac0dd7c103b7438ce0c6433461bc04edd058e4438716ca3b`. Independent replay passed all 1,000 rows. The existing Kaggle submission **59719192** already has this hash and score, so no duplicate submission was made. The fresh CLI leader is `Grinch's Ultimatum` at **122,062**, leaving a verified gap of **2,720 instructions**. Evidence: [`live-refresh-20261212-wave20.json`](live-refresh-20261212-wave20.json), [`leaderboard-refresh-20261212T0620Z.json`](leaderboard-refresh-20261212T0620Z.json), and [`current-baseline.json`](current-baseline.json).

## 2026-12-03 register-aware `scored_0129` negative control

A bounded register-aware scheduling probe tested the 255-value DAG for `scored_0129`. The published order reached a 49-register wall (48 registers available); 20,000 randomized exact list-scheduler attempts produced **0 valid 48-register candidates** and **0 strict row updates**. No submission was made. Evidence: [`register-aware-0129-negative-20261203.json`](register-aware-0129-negative-20261203.json).

## 2026-12-03 12:46 UTC — post-125230 artifact negative control

Four newly run complete portfolios from Elias, Mahdi, Ozertuu, and Ishan were exact-audited against the 125,230 frontier. All selected rows were valid; the audit found **0 invalid candidate rows** and **0 strict row updates**, with the rebuilt output byte-identical at SHA-256 `1ba26f27633ff6c34bd059fb754ba06dcc98646f7dbb025b0c1d376b946a4bf7`. Benchmark v5.1 was downloaded for research only and contains no competition submission rows. Evidence: [`harvest-20261203T1245Z.json`](harvest-20261203T1245Z.json).

## Historical checkpoint — 2026-12-03 12:30 UTC

The exact-valid local frontier is **125,230 instructions** across all 1,000 scored puzzles. Goodpjw's Triwalk artifact supplied one strict row reduction (`scored_0558`, 105 → 104). Independent replay passed all 1,000 rows, and Kaggle submission **59301760** returned 125,230. The live Kaggle CLI snapshot reports `Smart Santa 🎅` at **122,651**, `ghostmaxxx` at **122,652**, and `wata` at **123,206**; the verified gap is **2,579 instructions** and top 1 remains unreached. Evidence: [`harvest-20261203T1211Z.json`](harvest-20261203T1211Z.json), [`leaderboard-refresh-20261203T1230Z.json`](leaderboard-refresh-20261203T1230Z.json), and [`current-baseline.json`](current-baseline.json).

## Historical checkpoint — 2026-12-03 12:01 UTC

The exact-valid local frontier is **125,231 instructions** across all 1,000 scored puzzles. Alex Chilton's fresh Rudolph kernel supplied one strict row reduction (`scored_0606`, 148 → 147). Kaggle submission **59296190** returned 125,231 and matched exact replay. The 12:01 UTC Kaggle CLI snapshot still shows `Smart Santa 🎅` at **122,651**, `ghostmaxxx` at **122,652**, and `wata` at **123,206**; the verified gap is **2,580 instructions** and top 1 remains unreached. A replay of 145 complete post-merge portfolios found **0 strict row updates**, **0 invalid rows**, and the same output hash; three partial files were skipped by exact-ID filtering. Evidence: [`harvest-20261204-postmerge-current.json`](harvest-20261204-postmerge-current.json), [`leaderboard-refresh-20261203T1201Z.json`](leaderboard-refresh-20261203T1201Z.json), [`harvest-20261203T1112Z.json`](harvest-20261203T1112Z.json), [`native-elfopt-20261203T1105Z.json`](native-elfopt-20261203T1105Z.json), and [`current-baseline.json`](current-baseline.json).

## 2026-12-02 post-125233 rerun negative control

The latest Rudolph kernel rerun plus refreshed Ishan and Hillside artifacts were audited against the exact-valid **125,233** frontier. Four SHA-256-unique complete portfolios were checked; all selected rows were valid and **0 strict row updates** were found. The rebuilt output remained byte-identical with SHA-256 `588ad434036f951d687fe01cbecd6fa6b293ce026d104584dd902e07c719720d`. No duplicate submission was made. Evidence: [`harvest-20261203-rerun-wave.json`](harvest-20261203-rerun-wave.json).

## 2026-12-02 post-frontier dataset negative control

The refreshed Ishan, Asterios, Goodpjw, Ozertuu, and Mahdi datasets were audited against the exact-valid **125,233** frontier. The audit covered **143 SHA-256-unique complete portfolios** with 0 invalid candidate rows and **0 strict row updates**; the rebuilt output remained byte-identical with SHA-256 `588ad434036f951d687fe01cbecd6fa6b293ce026d104584dd902e07c719720d`. No duplicate submission was made. Evidence: [`harvest-20261203-post-frontier-datasets.json`](harvest-20261203-post-frontier-datasets.json).

## 2026-12-02 frontier refresh — 125,233

The latest Rudolph dataset supplied **12 strict exact-valid row reductions** across `scored_0139`, `scored_0172`, `scored_0269`, `scored_0527`, `scored_0582`, `scored_0688`, `scored_0724`, `scored_0764`, `scored_0817`, `scored_0839`, `scored_0861`, and `scored_0903`. Exact replay passed all 1,000 rows at **125,233 instructions**; output SHA-256 is `588ad434036f951d687fe01cbecd6fa6b293ce026d104584dd902e07c719720d`. Kaggle submission **59269105** returned **125,233**, matching exact replay. The Kaggle CLI leader is `ghostmaxxx` at **123,010**, leaving a verified gap of **2,223**; top 1 remains unreached. Evidence: [`frontier-refresh-20261203T1952Z.json`](frontier-refresh-20261203T1952Z.json).

## 2026-12-03 final-wave artifact audit

The final local Kaggle refresh audited **164 SHA-256-unique complete portfolios** against the exact-valid 125,248 frontier. Every selected row was valid; the audit found **0 strict row updates** and **0 invalid candidate rows**. The rebuilt output stayed byte-identical at 125,248 instructions with SHA-256 `8577ac6f76c14dcc889f4e6d7c90a4b7bda902303719625194801f6c33cb4941`. No duplicate Kaggle submission was made. Evidence: [`harvest-20261203-final-wave.json`](harvest-20261203-final-wave.json).

# Evaluations

## Historical checkpoint — 2026-12-07 09:10 UTC

The exact-valid frontier is **125,095 instructions** across all 1,000 scored puzzles. The late kernel wave audited three unique complete portfolios; the beam-dictionary portfolio supplied one strict row reduction (`scored_0154`, 147 → 146). Exact replay passed every row and produced SHA-256 `ce19a0c88938549599ccf2256215b307a62735c262cb862699be4adbc69ae5cf`. Kaggle submission **59461725** completed at public score **125,095**, matching local replay. The 09:10 UTC CLI snapshot reports `Smart Santa 🎅` at **122,577**, `wata` at **122,578**, and `ghostmaxxx` at **122,586**, leaving a verified gap of **2,518 instructions**; top 1 remains unreached.

Evidence: [`live-refresh-20261207-latest-kernels.json`](live-refresh-20261207-latest-kernels.json), [`leaderboard-refresh-20261207T0910Z.json`](leaderboard-refresh-20261207T0910Z.json), [`current-baseline.json`](current-baseline.json), and [`live-refresh-20261207-latest-datasets.json`](live-refresh-20261207-latest-datasets.json).

The GPU-IO dataset row-wise audit covered 4,167 parsed rows, including duplicate-ID filtered files, and found **0 strict updates**; CPU bilinear smoke and the 13-engine C++ bounded wave compiled and ran, but produced **0 wins**. The engine compile/smoke inventory is recorded in [`live-refresh-20261207-engine-smoke.json`](live-refresh-20261207-engine-smoke.json). The row-wise evidence is in [`live-refresh-20261207-gpu-io-rowwise.json`](live-refresh-20261207-gpu-io-rowwise.json) and [`live-refresh-20261207-late.json`](live-refresh-20261207-late.json).

## Historical checkpoint — 2026-12-06 22:06 UTC

The exact-valid local frontier is **125,096 instructions** across all 1,000 scored puzzles. Eight SHA-256-unique complete public kernel portfolios were audited against 125,098; all selected rows were valid and Avazaku supplied two strict updates (`scored_0154`, 148→147, and `scored_0531`, 174→173). Exact replay and Kaggle submission **59460550** returned 125,096. The 22:06 UTC CLI snapshot reports `Smart Santa 🎅` at **122,585**, `ghostmaxxx` at **122,586**, and `wata` at **122,680**, leaving a verified gap of **2,511 instructions**. Top 1 remains unreached. Evidence: [`live-refresh-20261207-new-kernels.json`](live-refresh-20261207-new-kernels.json), [`leaderboard-refresh-20261206T2206Z.json`](leaderboard-refresh-20261206T2206Z.json), and [`current-baseline.json`](current-baseline.json).

A post-merge sweep of the 22:06–22:09 UTC kernel outputs found one unique candidate portfolio and **0 strict updates**; a bounded native `elfopt` pass over the 50 longest rows also found **0 strict updates**. These are negative controls, with no duplicate submission. Evidence: [`live-refresh-20261207-new-kernels2.json`](live-refresh-20261207-new-kernels2.json) and [`native-elfopt-20261206T2217Z.json`](native-elfopt-20261206T2217Z.json).

The 22:21–22:24 UTC dataset wave (Ishan, Viktor, and Prvsiyan) supplied four unique CSV portfolios; the refreshed Prvsiyan compressed JSON map was also converted and replayed. All selected rows were valid and **0 strict updates** beat 125,096, so no duplicate submission was made. Evidence: [`live-refresh-20261207-new-datasets.json`](live-refresh-20261207-new-datasets.json) and [`live-refresh-20261207-prvsiyan-json.json`](live-refresh-20261207-prvsiyan-json.json).

## Historical checkpoint — 2026-12-06 20:57 UTC

The exact-valid local frontier is **125,098 instructions** across all 1,000 scored puzzles. A new checkpoint harvest audited 300 SHA-256-unique complete portfolios and supplied 11 strict row updates, lowering 125,113 to 125,099. Seven kernel artifacts from five public sources were then audited and Alex Chilton supplied one more strict row (`scored_0424`, 194→193), lowering the frontier to 125,098. Both replays were valid; Kaggle submissions `59458485` and `59458570` returned 125,099 and 125,098 respectively. The 20:57 UTC CLI snapshot reports `Smart Santa 🎅` at **122,585**, `ghostmaxxx` at **122,586**, and `wata` at **122,680**, leaving a verified gap of **2,513 instructions**. Top 1 remains unreached. Evidence: [`live-refresh-20261206-wave4.json`](live-refresh-20261206-wave4.json), [`live-refresh-20261206-wave5.json`](live-refresh-20261206-wave5.json), [`leaderboard-refresh-20261206T2057Z.json`](leaderboard-refresh-20261206T2057Z.json), and [`current-baseline.json`](current-baseline.json).

## Historical checkpoint — 2026-12-03 03:40 UTC

The exact-valid local frontier is **125,232 instructions**. The fresh `eldlabl0/elf-calculato-structural-analysis` kernel supplied one strict row reduction (`scored_0953`, 171 → 170). Its `submission.csv` artifact is SHA-256 `D3096BD5528ECF529D40ADA969991EB422D74F0415F29EAE5330580D5C270CC8`, from the completed kernel run at 2026-12-03 03:30:38 UTC. Kaggle submission `59283913` returned 125,232 and matched exact replay. The visible CLI leader is `ghostmaxxx` at **122,977**, leaving a **2,255-instruction gap**; top 1 has not been reached. Evidence: [`harvest-20261204-kernels-new.json`](harvest-20261204-kernels-new.json) and [`current-baseline.json`](current-baseline.json).

## Historical checkpoint — 2026-12-03 02:35 UTC

The exact-valid local frontier is **125,233 instructions**. The latest Kaggle
CLI leaderboard check has `ghostmaxxx` at **122,977**, so the verified gap is
2,256 instructions and top 1 has not been reached. The latest submission
`59269105` returned 125,233 and matched exact replay. Evidence:
[`frontier-refresh-20261203T1952Z.json`](frontier-refresh-20261203T1952Z.json) and
[`atakan-v15-practice-scored-20261203.json`](atakan-v15-practice-scored-20261203.json).

Use `python -m elfcalc evaluate` to validate and score candidate CSV files. Use `python -m elfcalc build` to select the shortest valid program for each puzzle. Use `python tools/harvest_audit.py` to deduplicate local candidate files and audit only rows that could strictly improve the current frontier.

Raw Kaggle inputs and generated portfolios belong under data/raw and data/processed; both are ignored by Git. The current exact-replay result and leaderboard snapshot are in current-baseline.json; the latest timestamped refresh is in frontier-refresh-20261202T1814Z.json. The input audit is in public-audit-inputs.json. It records 523 candidate paths, 380 unique input files, and 143 duplicate paths with matching SHA-256 values. The official sample submission and seed portfolios are recorded separately as excluded inputs.

The 2026-11-30 00:10 UTC live probe first checked 13 direct candidate CSVs from the newest public pool plus the Yusuke 15,102-row pool; that negative control stayed at 126,572. The 14:28 UTC public refresh produced the 125,289 frontier; the 14:50 UTC refresh improved it to 125,288 and is recorded in frontier-refresh-2026-11-30T1450Z.json.

The latest verified frontier is 125,285 instructions over all 1,000 scored puzzles, with zero invalid programs. Its latest merge uses the newest Asterios, Goodpjw, Ishan, and Ozertuu public datasets; per-file source hashes and the row-level delta are in `frontier-refresh-2026-12-01T1750Z.json`. The generated portfolio SHA-256 is `75F9C4DC09AB7CB290B89D3E2D42B20486B46F0987D6FC0F0D4112862B1C39CF`. The earlier 125,301 replay used the 380-file historical audit in `public-audit-inputs.json`.

Kaggle’s current public leaderboard leader is 123,393 at the 2026-11-30 18:08 UTC check. The verified local gap is 1,892 instructions. This is not a top-1 result. Submission `59169264` returned 125,285; the refresh record is `frontier-refresh-2026-12-01T1750Z.json`.

The latest verified frontier is **125,264**. Kaggle CLI currently reports `ghostmaxxx` at **123,300**, leaving a **1,964-instruction gap**. Top 1 has not been reached.

The 2026-12-01 whole-workspace harvest checked 450 SHA-256-unique loadable candidate CSVs from `data/raw` and `work/kaggle-refresh`; 12 bank/pool files with duplicate IDs were skipped and recorded. It found zero invalid improving rows and zero strict improvements; the rebuilt output remained valid at 125,269. See `harvest-all-20261201.json`.

The 2026-12-02 workspace-wide audit replayed 509 unique candidate files, including 496 complete valid portfolios and 496,000 rows. It found zero rows shorter than 125,284; the newest public kernel outputs also tied or missed the frontier. See `public-refresh-negative-2026-12-02T0045Z.json`.

The later public refresh found one strict row improvement (`scored_0081`, 113→112), reaching 125,283. Exact replay and Kaggle submission `59174880` agree. Full provenance is in `frontier-refresh-2026-12-02T0045Z.json`.

## Replay

All 380 unique merge inputs must exist locally at the paths listed in the manifest. Duplicate paths are listed for provenance but are not required for replay. Verify hashes before building:

    $manifest = Get-Content evals/public-audit-inputs.json -Raw | ConvertFrom-Json
    if ((Get-FileHash -LiteralPath $manifest.puzzles_path -Algorithm SHA256).Hash -ne $manifest.puzzles_sha256) { throw 'Puzzle hash mismatch' }
    foreach ($entry in $manifest.files) {
        if ((Get-FileHash -LiteralPath $entry.path -Algorithm SHA256).Hash -ne $entry.sha256) { throw ('Input hash mismatch: ' + $entry.path) }
    }
    $files = @($manifest.files | ForEach-Object { $_.path })
    $env:PYTHONPATH = 'src'
    python -m elfcalc build --puzzles $manifest.puzzles_path --output $manifest.output_path $files
    if ((Get-FileHash -LiteralPath $manifest.output_path -Algorithm SHA256).Hash -ne $manifest.output_sha256) { throw 'Output hash mismatch' }

## Optimizer pilots

Each pilot is recorded separately so later work can compare methods without repeating unsuccessful searches:

- value-walk-pilot.json — triwalk, setwalk, and slack annealing on 24 puzzles.
- rudolph-pilot.json and rudolph-sample.json — ruin-and-recreate on a stratified 100-puzzle sample.
- jointcut-pilot.json — joint recipe search on five hard puzzles.
- suffix-rebuild-pilot.json and suffix-rebuild-sample.json — suffix rebuilding on eight puzzles and a stratified 100-puzzle sample.
- target-branch-prune-practice-pilot-2026-11-27T1327Z.json — deterministic target-branch pruning saved one instruction on practice and none on the scored frontier.
- cpsat-practice-pilot-2026-11-27T1327Z.json — a repaired CP-SAT operand lookup produced no scheduleable candidate on five hard practice puzzles.
- block-rebuild-practice-pilot-2026-11-27T1520Z.json — Goodpjw’s block rebuild found no strict savings on the 20 highest-headroom practice puzzles at one second per puzzle.
- shared-synthesis-practice-pilot-2026-11-27T1530Z.json — from-scratch synthesis found no strict savings on the three highest-headroom practice puzzles.

The target-branch and CP-SAT experiments were practice-first. Keep future optimizer changes on practice until they show replay-valid savings, then run a scored-set holdout.

Run the unit suite with:

    $env:PYTHONPATH = 'src'
    python -m unittest discover -s tests -v

Only compact evaluation metadata is committed. Full public portfolios stay in ignored data folders; the manifest pins their exact bytes without redistributing them.


## 2026-11-30 14:28 UTC refresh

An earlier public refresh merged 14 complete sources and reached **125,289 instructions**, saving 12 across 11 puzzles. Every selected program was valid; the output hash is `4944A7175AB6033CB1509722BA0F3FF9CA7D366C364DD3AB2FBFCC38C724D5BE`. The leaderboard check was 123,400, leaving a 1,889-instruction gap.


## 2026-11-30 14:50 UTC refresh

An earlier public refresh merged 10 complete sources and reached **125,288 instructions**, saving one instruction on `scored_0549`. Every selected program was valid; the output hash is `B42543A28997624C137D54BA39CE67BF6E37B96890FF3B66BAE5540109C6EDBC`. Submission `59163024` returned 125,288.

## 2026-11-30 15:44 UTC refresh

The latest kernel refresh merged four complete candidate files and reached **125,287 instructions**, saving one instruction on `scored_0948`. Every selected program is valid; the output hash is `589C56A336677267EABFA1242A8087A3305849FBFAA496C51DE548DBA2A7EBE3`. Submission `59164911` returned 125,287.

## 2026-12-01 18:45 UTC negative control

The post-frontier negative-control wave is recorded in `post-frontier-negative-2026-12-01T1845Z.json`. Fourteen candidate paths were audited: the strongest replay remained 125,285, TKM scored 130,218, Wang's checkpoint scored 133,811, and the Yusuke shortest pool projection scored 125,288. One partial 13-row file was excluded. No submission was made because the exact frontier did not improve.


## 2026-12-01 23:59 UTC optimizer negatives

`optimizer-negative-2026-12-02T0000Z.json` records the SOL independent optimizer focus sweep: 24 puzzles, three engines, 72 runs, exact-valid output, and zero strict improvements over 125,284. `work/pool-audit-2026-12-02.json` records a separate 182,723-row pool/bank/lineage audit with the same result.


## 2026-12-01 13:11 UTC refresh

Fresh public artifacts supplied four strict row savings: `scored_0238` (133→131), `scored_0076` (136→135), `scored_0273` (167→166), and `scored_0316` (101→100). Exact replay and Kaggle submission `59207665` both report **125,264** across all 1,000 scored puzzles. Output SHA-256: `1EE3393AF94D77EFE6DF2999F80AAFDCE27E61D32C808241EB51A490480A789C`. The public leader is `ghostmaxxx` at 123,300; the verified gap is 1,964. Top 1 remains unreached.


## 2026-12-01 13:28 UTC negative control

The fresh post-submission artifact wave replayed 12 candidate files plus the Apex lineage bank alternatives and Prvsiyan's compressed program bank. Every complete portfolio was exact-valid; none supplied a row shorter than 125,264. The merged frontier stayed 125,264 and no duplicate submission was made. Details are in `public-refresh-negative-2026-12-01T1328Z.json`.


## 2026-12-01 13:40 UTC optimizer negative control

HYPERWALK v3 (2 seconds per puzzle) and Triwalk (8 seconds per puzzle) were replayed on 148 saturated scored puzzles. Both were valid at 125,264 with zero strict improvements; no submission was made. See `optimizer-negative-2026-12-01T1340Z.json`.


## 2026-12-01 13:45 UTC workspace harvest

The expanded harvest audited 461 unique complete CSV candidates, including fresh Kaggle datasets, kernels, and public frontier archives. Twelve duplicate-ID bank/pool files were skipped; zero invalid improving rows and zero strict updates were found. The rebuilt frontier stayed valid at 125,264. See `harvest-current-20261201.json`.


## 2026-12-01 full workspace checkpoint

The final full-workspace harvest scanned 571 unique complete candidate CSVs from `data/raw` and `work/`. It found no strict row below 125,264; the rebuilt output stayed valid and no duplicate submission was made. See `harvest-workspace-20261201.json`.

## 2026-12-02 row-format audit wave

The post-frontier audit covered duplicate-ID banks, partial-row CSVs, JSON program maps, Parquet/JSONL exports, and the latest Kaggle batch. Across 1,200 unique bank files, 783 CSV files, 924 JSON files, 37 latest-batch CSVs, and the listed non-CSV exports, every candidate shorter than the exact frontier was either absent or invalid; **0 strict improvements** beat 125,264. These are negative controls, not new submissions:

- `duplicate-bank-audit-20261202.json` — 732,086 rows scanned; 0 shorter rows.
- `partial-row-audit-20261202.json` — 732,086 rows scanned; 0 shorter rows.
- `json-program-audit-20261202.json` — 2,130 program rows; 0 shorter rows.
- `noncsv-program-audit-20261202.json` — Parquet/JSONL inventory; 0 strict improvements.
- `latest-batch-audit-20261202.json` — 28,286 rows across 37 unique CSVs; 0 strict improvements.

The user-provided leaderboard screenshot is recorded separately in `current-baseline.json` at 123,456 for `ghostmaxxx` (checked 2026-12-02 00:45 UTC). The Kaggle CLI snapshot in the same baseline remains 123,300 from its own check time; the two values are time-stamped observations and are not merged.

## 2026-12-02 synthesis and fresh-kernel checkpoint

Fresh public kernels downloaded after the prior harvest were exact-valid but weaker than or tied with 125,264; none contained a strict row improvement. Three independent configurations of the congruence-generated solver were then run on the 50 longest frontier puzzles (150 exact-valid row replays total): target-order modes 0, 1, and 2 with widths 3, 4, and 5. All returned portfolios stayed at 125,264 with **0 strict improvements**. The 250-row `elfopt-latest` run at 4 seconds per row also stayed at 125,264.

Evidence: `congruence-and-fresh-kernel-audit-20261202.json`.

## 2026-12-02 post-portfolio rewrite checkpoint

Prvsiyan's value-DAG LNS was run against the current 125,264 frontier (30 longest rows, 20 seconds per row, four workers) and returned zero strict improvements. Its `relink.py` + `relink2.py` post-optimizer was then run against the 50 longest current rows; all 50 rewrites were valid, with zero errors and zero strict improvements. No submission was made. Evidence: `lns-relink-audit-20261202.json`.

## 2026-12-02 external lineage and latest kernel audit

The Hansen external research checkout contributed 143 unique CSVs and 5,266 partial/winner rows; none beat the exact-valid 125,264 frontier. Eleven newly listed Kaggle kernels yielded ten complete candidate files and 10,000 rows; none beat the frontier. Both audits are negative controls and produced no submission:

- `hansen-partial-audit-20261202.json` — 0 strict row updates; 125,264 valid output.
- `kaggle-refresh-audit-20261202.json` — 0 strict row updates; 125,264 valid output.

## 2026-12-02 Hansen native search audit

Two native search families from the external Hansen checkout were run against the exact 125,264 frontier:

- `hansen_virtual_search`: 250 longest rows, 250 valid, 0 strict improvements.
- `hansen_matrix_construct_anchored`: 250 confident model rows, 250 valid, 0 strict improvements.

No submission was made. Machine-readable evidence is `hansen-native-search-audit-20261202.json`.

## 2026-12-02 newly listed artifact audit

The refreshed Ishan dataset, Mahdi submission harvest, and Alex latest kernel output were replayed against the exact-valid 125,264 frontier. The audit covered **79 SHA-256-unique complete portfolios and 79,000 rows**; every candidate row was valid and **0 strict row improvements** were found. The merged output stayed byte-identical at 125,264 (`1EE339AF94D77EFE6DF2999F80AAFDCE27E61D32C808241EB51A490480A789C`). No duplicate submission was made. Evidence: `new-artifacts-audit-20261202.json`.

## HyperWalk lineage audit

The latest negative-control audit compiled the newer Jtheyogi HyperWalk source and tested lineage crossover plus `V` seed value sets on the 148 saturated puzzles. All runs remained exact-valid at 125,264 with zero strict savings. See `evals/hyperwalk-lineage-audit-20261201.json` and the dated experiment log.

## 2026-12-01 post-1645 refresh checkpoint

The newest frontier dataset and three newest public kernel outputs were replayed after the previous audit. Four complete portfolios and 4,000 rows supplied zero strict improvements; the exact-valid frontier remains 125,264 with the baseline hash. No duplicate submission was made. Evidence: `evals/refresh-1645-audit-20261201.json` and `evals/refresh-1645-all-audit-20261201.json`.

## 2026-12-01 frontier refresh — 125,263

The newest Asterios public artifact shortened `scored_0294` from 143 to 142 instructions. Exact replay and Kaggle submission 59215390 both returned 125,263. The verified public gap is 1,975 instructions; top 1 remains unreached. Evidence: `evals/frontier-refresh-2026-12-01T1657Z.json`.

## 2026-12-01 frontier refresh — 125,262

Goodpjw's latest Triwalk artifact shortened `scored_0294` from 142 to 141 instructions. Exact replay and Kaggle submission 59215775 both returned 125,262. Evidence: `evals/frontier-refresh-2026-12-01T1707Z.json`.
## 2026-12-03 late refresh

The newest Ishan, Avazaku, and Alex artifacts were exact-audited against the
125,233 frontier. Each complete portfolio was valid and supplied **0 strict
row updates**. Asterios `elf_pair` tied `practice_0018` at 313 instructions;
its wider 20-row run timed out before producing a candidate. The frontier and
leaderboard decision are unchanged; no duplicate submission was made.
Ishan's subsequent 01:00 UTC dataset refresh also supplied 0 strict updates.

Evidence: `harvest-20261204-ishan-audit.json`,
`harvest-20261204-avazaku-audit.json`, `harvest-20261204-alex-final-audit.json`,
`harvest-20261204-ishan-0100-audit.json`, and
`work/asterios-pair-practice-0018.json`.

## 2026-12-03 second public-kernel wave

Five additional public kernel outputs (Elias, Dennis, Fire_Fir, Subrata, and
Jinusun) were exact-audited against 125,233. All five complete portfolios were
valid; the audit found **0 strict row updates** and rebuilt the same frontier.
No duplicate submission was made.

Evidence: `harvest-20261204-wave2-audit.json`.

## 2026-12-03 third public-kernel wave

Mahdi's refreshed public merger and ByteTraveller's 125,233 verified frontier
were exact-audited against 125,233. Both complete portfolios were valid; the
audit found **0 strict row updates** and rebuilt the same frontier.

Evidence: `harvest-20261204-wave3-audit.json`.`r`n## 2026-12-03 live kernel wave

- Downloaded the newest available public kernel outputs: Elf Forge, Fire_Fir, Junmiaotiao, Masakane, and Mahdi.
- Exact-ID harvest accepted **4 complete portfolios**; all selected rows were valid and supplied **0 strict row updates** over the 125,230 frontier.
- The rebuilt output stayed at 125,230; no duplicate submission was made.
- Evidence: `evals/harvest-20261203-live.json`.

## 2026-12-03 14:17 UTC — current frontier and negative controls

The exact-valid local frontier remains **125,230 instructions** across all 1,000 scored puzzles. The fresh Kaggle CLI snapshot shows Smart Santa at **122,651**, ghostmaxxx at **122,652**, and wata at **123,206**; the verified local gap is **2,579 instructions**, so top 1 has not been reached.

Three follow-up audits were negative controls: the live public-kernel wave found 0 strict updates, the 2,114-row register-wall bank found 0 strict updates, and graph rewrites over 160 pressure-48 rows found 0 strict exact-valid updates. No duplicate submission was made. Evidence: `evals/harvest-20261203-live.json`, `evals/partial-bank-audit-20261203.json`, `evals/register-wall-rewrite-20261203.json`, and `evals/leaderboard-refresh-20261203T1415Z.json`.
- `low-jaccard-recombination-20261203.json` records the ten-row sequential shared-trunk CP-SAT negative control.
- `harvest-20261203-wave2.json` records the seven-artifact public-kernel negative control.

## 2026-12-03 15:51 UTC frontier refresh

The Ishan frontier dataset supplied one strict exact-valid reduction on `scored_0953` (170 → 169). The four-dataset audit passed all 1,000 rows and rebuilt **125,229** instructions; Kaggle submission `59308881` returned the same score. Evgeny, Sefa, and Alex artifacts supplied zero additional strict rows.

Evidence: `live-refresh-20261203.json`, `leaderboard-refresh-20261203T1551Z.json`, and `current-baseline.json`.


## 2026-12-03 16:26 UTC post-frontier wave

- `live-refresh-20261203-harvest-wave.json` — Mahdi harvest, 159 SHA-256-unique complete portfolios; 3 incomplete/unknown-ID files skipped; 0 invalid rows and 0 strict updates.
- `live-refresh-20261203-new-kernels.json` — four newest kernel outputs; 0 strict updates.
- `live-refresh-20261203-ozertuu-asterios.json` — refreshed Ozertuu/Asterios artifacts; 0 strict updates.
- `leaderboard-refresh-20261203T1626Z.json` — Kaggle CLI top three and 2,578-instruction verified gap.

All three audits rebuilt the same exact-valid output hash `b46e0d057e71c674bd8e0a0567852964fd56ca5b728f04e8da5f67fd74ec9ad3`; no duplicate submission was made.


## 2026-12-05 frontier 125,176

- `live-refresh-20261205-wave.json` — 20 unique complete portfolios, 0 invalid rows, 24 strict updates, exact-valid score 125,176.
- `leaderboard-refresh-20261205T1542Z.json` — CLI top three and verified 2,569-instruction gap.
- Submission `59399620` is COMPLETE with public score 125,176; exact replay matches.
- Output hash: `7ffcdcfeb00fb71607433942f748f1a0581d57eeb9bc6c94f59a29b1391aab29`.

- `leaderboard-refresh-20261205T1922Z.json` — fresh CLI check; top three unchanged and the verified gap remains 2,569 instructions.


## 2026-12-06 frontier 125,137

- `live-refresh-20261206-wave.json` — 17 unique complete portfolios, 0 invalid rows, 29 strict updates, exact-valid score 125,137.
- `leaderboard-refresh-20261206T0725Z.json` — post-submit CLI top three and verified 2,541-instruction gap.
- Submission `59428717` is COMPLETE with public score 125,137; exact replay matches.
- Output hash: `726369b988ff8879cc6a3c7f507a79585d98e48bb30a09a24abf4cadc1d2b185`.


## 2026-12-06 frontier 125,129

- `live-refresh-20261206-wave2.json` — 26 unique complete portfolios, 0 invalid rows, 5 strict updates, exact-valid score 125,129.
- `leaderboard-refresh-20261206T1118Z.json` — post-submit CLI top three and verified 2,533-instruction gap.
- Submission `59438040` is COMPLETE with public score 125,129; exact replay matches.
- Output hash: `23837a57a0383b5bfee97c67ba298a0d8ecacd14fe90fcaf529bd1628fbf9360`.


## 2026-12-06 frontier 125,113

- `live-refresh-20261206-wave3.json` — 314 SHA-256-unique complete portfolios, 33 incomplete/non-submission files skipped, 0 invalid candidate rows, 1 strict update, exact-valid score 125,113.
- `leaderboard-refresh-20261206T1412Z.json` — post-submit CLI top three and verified 2,517-instruction gap.
- Submission `59444460` is COMPLETE with public score 125,113; exact replay matches.
- Output hash: `2fc62ca1252a0c5d1d72cb71a4b7b9bf58ca6ec7985a9af079590890682e0bd3`.

## 2026-12-18 wave38 frontier 124,323

- `live-refresh-20261218-wave38.json` — seven unique complete portfolios, zero invalid rows, one strict update (`scored_0911`, 75→74), exact-valid score **124,323**.
- `leaderboard-refresh-20261218T0246Z.json` — current CLI top three and verified **4,790-instruction** gap.
- Submission `60039181` is COMPLETE with public score **124,323**; exact replay matches.
- Output hash: `2fefd5424542ce68ecc219294c7bdb0fd3674dbe8bfde4e0bbc1f64249b607bd`.

## 2026-12-18 waves72–74 and authorized submission

Wave72 checked 27 unique candidate files, wave73 checked 6, and wave74 checked 5 newly downloaded kernel outputs: 38 per-wave entries and 31 distinct SHA-256s across the three reports. All accepted rows replayed validly and none beat the exact-valid **124,309** frontier. The final file replayed at **1,000/1,000 valid puzzles** and **124,309 instructions** with SHA-256 `7eea050f072034af11e39696434bfb3fca389d784864bd3034803e74f2f64b1b`.

The user authorized submitting the best file even when it does not reduce the score, so the exact frontier was submitted as Kaggle **60082414**. It completed at public score **124,309**, matching replay and duplicating **60081036**. The CLI leader is `wata` at **119,490**, so the verified gap is **4,819** instructions and top 1 is not reached.

Evidence: `live-refresh-20261219-wave72-final.json`, `live-refresh-20261219-wave73.json`, `live-refresh-20261219-wave74.json`, `replay-20261219-best.json`, `submission-60082414.json`, and `leaderboard-refresh-20261218T2342Z.json`.
