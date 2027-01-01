# Wave238 public refresh — 2026-12-31

The completed outputs from
`ghazarosbarseghyan91/santa-2026-best-public-approach-with-deep-analysis` and
`ghazarosbarseghyan91/santa-2026-error-chunk-merge` contained the same candidate
portfolio (SHA-256
`52b3943bebbe0decba2f51f04463e9e142d06ae738de83c638ea9edab3a561fa`). The
local audit found it valid and found no strict row update against the 123,519
frontier. The rebuilt portfolio remained byte-identical to the incumbent.

The separate final-pair reassociation pilot tried 200 equal-cost candidate
rewrites across the 20 longest rows. It exact-validated 199 and found no strict
row update. Its panel stayed at 5,093 instructions; no full replay was run
because the pilot produced no improvement.

The Ghazaros `pool_diverse.json.gz` contained 10,519 candidate programs across
1,000 puzzles. None was shorter than its matching frontier row, so the selected
portfolio remained byte-identical. A compaction follow-up was interrupted
after exceeding its 90-second cap before it produced a report; no result is
claimed for that pass.

Submission 60788802 remains COMPLETE at 123,519. Cong Lu leads at 118,087,
requiring 5,433 savings to pass. Tony Meta-Port remained RUNNING at 00:04 UTC;
check it again after completion.

Machine-readable evidence: `../evals/wave238-ghazaros-refresh.json`,
`../evals/wave238-ghazaros-error-chunk.json`,
`../evals/wave238-finalpair-reassociation.json`,
`../evals/wave238-ghazaros-pool-scan.json`,
`../evals/wave238-pending-kernels.json`, and
`../evals/leaderboard-refresh-20270101T0004Z.json`.
