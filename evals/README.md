# Evaluations

Use python -m elfcalc evaluate to validate and score candidate CSV files. Use python -m elfcalc build to select the shortest valid program for each puzzle.

Raw Kaggle inputs and generated portfolios belong under data/raw and data/processed; both are ignored by Git. The current exact-replay result and leaderboard snapshot are in current-baseline.json; the latest timestamped refresh is in frontier-refresh-2026-11-30T0052Z.json. The input audit is in public-audit-inputs.json. It records 513 candidate paths, 373 unique input files, and 140 duplicate paths with matching SHA-256 values. The official sample submission and seed portfolios are recorded separately as excluded inputs.

The 2026-11-30 00:10 UTC live probe first checked 13 direct candidate CSVs from the newest public pool plus the Yusuke 15,102-row pool; that negative control stayed at 126,572. The subsequent 00:52 UTC dataset/kernel refresh produced the 126,566 frontier recorded in frontier-refresh-2026-11-30T0052Z.json.

The verified frontier is 126,566 instructions over all 1,000 scored puzzles, with zero invalid programs. The merge uses 373 unique files; 140 byte-identical paths are recorded under duplicate_paths_omitted and are not passed into the build. Per-file source links, retrieval batches, and available kernel run timestamps are in the manifest. The generated portfolio SHA-256 is `7DAB1AE60885BFCAFB04B2F253E152583A4FC16AC865ECAF9517E863B1FF4402`.

Kaggle’s best public leaderboard score was 123,500 at the 2026-11-30 01:10 UTC check. The verified local gap is 3,066 instructions. This is not a top-1 result. Submission `59131504` completed with public score 126,566. The latest refresh record is frontier-refresh-2026-11-30T0052Z.json.

## Replay

All 373 unique merge inputs must exist locally at the paths listed in the manifest. Duplicate paths are listed for provenance but are not required for replay. Verify hashes before building:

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
