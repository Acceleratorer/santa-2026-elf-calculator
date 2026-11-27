# Evaluations

Use python -m elfcalc evaluate to validate and score candidate CSV files. Use python -m elfcalc build to select the shortest valid program for each puzzle.

Raw Kaggle inputs and generated portfolios belong under data/raw and data/processed; both are ignored by Git. The current exact-replay result and leaderboard snapshot are in current-baseline.json; the latest timestamped refresh is in frontier-refresh-2026-11-27T1147Z.json. The input audit is in public-audit-inputs.json. It records 137 candidate paths, 105 unique input files, and 32 duplicate paths with matching SHA-256 values. The official sample submission is recorded separately as an excluded format template.

The verified frontier is 127,329 instructions over all 1,000 scored puzzles, with zero invalid programs. The merge uses 105 unique files; 32 byte-identical paths are recorded under duplicate_paths_omitted and are not passed into the build. Per-file source links, retrieval batches, and available kernel run timestamps are in the manifest. The generated portfolio SHA-256 is 5167FAFCE4AF9B7B60CD5AE76CE1F75A408304BC6019663829AED413C3DAFBD8.

Kaggle’s best leaderboard score was 124,099 at the 2026-11-27 11:47 UTC check. The verified local gap is 3,230 instructions. This is not a top-1 result, and no Kaggle submission was made.

## Replay

All 105 unique merge inputs must exist locally at the paths listed in the manifest. Duplicate paths are listed for provenance but are not required for replay. Verify hashes before building:

    $manifest = Get-Content evals/public-audit-inputs.json -Raw | ConvertFrom-Json
    if ((Get-FileHash -LiteralPath $manifest.puzzles_path -Algorithm SHA256).Hash -ne $manifest.puzzles_sha256) { throw 'Puzzle hash mismatch' }
    foreach ($entry in $manifest.files) {
        if ((Get-FileHash -LiteralPath $entry.path -Algorithm SHA256).Hash -ne $entry.sha256) { throw ('Input hash mismatch: ' + $entry.path) }
    }
    $files = @($manifest.files | ForEach-Object { $_.path })
    $env:PYTHONPATH = 'src'
    python -m elfcalc build --puzzles $manifest.puzzles_path --output $manifest.output_path @files
    if ((Get-FileHash -LiteralPath $manifest.output_path -Algorithm SHA256).Hash -ne $manifest.output_sha256) { throw 'Output hash mismatch' }

## Optimizer pilots

Each pilot is recorded separately so later work can compare methods without repeating unsuccessful searches:

- value-walk-pilot.json — triwalk, setwalk, and slack annealing on 24 puzzles.
- rudolph-pilot.json and rudolph-sample.json — ruin-and-recreate on a stratified 100-puzzle sample.
- jointcut-pilot.json — joint recipe search on five hard puzzles.
- suffix-rebuild-pilot.json and suffix-rebuild-sample.json — suffix rebuilding on eight puzzles and a stratified 100-puzzle sample.

These are historical scored-set pilots, not practice-first experiments. The next search pass should build and validate a practice-set portfolio before tuning against scored puzzles.

Run the unit suite with:

    $env:PYTHONPATH = 'src'
    python -m unittest discover -s tests -v

Only compact evaluation metadata is committed. Full public portfolios stay in ignored data folders; the manifest pins their exact bytes without redistributing them.
