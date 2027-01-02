# Wave267 — frontier audit and crossover target selection

## Verified frontier

The best exact-valid portfolio remains **123,231** across 1,000 puzzles.
Submission **60867296** is COMPLETE at that score. The 13:51 UTC CLI snapshot
has Cong Lu first at **117,976**, a 5,255-point gap; 5,256 further savings
are needed to pass.

Four fresh public CSVs replayed valid with no strict row updates. Exact
4–8-instruction cut resynthesis across all 1,000 rows also found no update;
the output is byte-identical to the input frontier.

## Target-only signal

The public dataset
[`taruki/santa-2026-lengths-123199`](https://www.kaggle.com/datasets/taruki/santa-2026-lengths-123199)
is marked CC0-1.0 and contains only per-puzzle instruction counts. Its
downloaded `lengths.csv` sums to **123,140**, despite the older 123,199 claim in
the dataset title and metadata. Compared with the 123,231 frontier, 73 rows
are shorter by 91 instructions in total; 927 tie and none are longer. The
table was used only to choose search IDs, never as candidate programs.

Twenty-eight of the 73 IDs overlap the 105 rows whose row-level provenance is
still unresolved. Those IDs are excluded from the crossover cohort. The
remaining 45 rows represent a 54-instruction target signal. Any candidate
still needs exact replay and a row-level source review before submission.

## Next search

Kaggle discussion [775844](https://www.kaggle.com/competitions/santa-2026/discussion/775844)
describes a separate multi-graph crossover and parallel-tempering search.
That team’s candidate programs are not public in the discussion, so no private
artifact was used. The next pilot will combine only independently available
program graphs with verified source records on the provenance-cleared cohort.

Evidence: [`evals/wave267-summary.json`](../evals/wave267-summary.json),
[`evals/wave267-public-refresh.json`](../evals/wave267-public-refresh.json),
[`evals/wave267-native-cut-resynthesis.json`](../evals/wave267-native-cut-resynthesis.json),
and [`evals/wave267-target-cohort.json`](../evals/wave267-target-cohort.json).
