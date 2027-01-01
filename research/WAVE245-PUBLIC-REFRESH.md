# Wave245 public refresh and exact replay

Wave245 refreshed recent Kaggle outputs that claimed 123,518. Seven available
candidate portfolios exact-replayed across all 1,000 puzzles at 123,518. Every
valid candidate shortened only scored_0853, from 162 instructions to 161.
Several outputs were byte-identical; no candidate supplied a second strict row.
Sefa Beam-Dictionary reported ERROR and had no output CSV available.

The selected row came from Sefa Cicek's [Hyperwalk programs dataset](https://www.kaggle.com/datasets/sefacicek46/santa-2026-hyperwalk-programs-127988),
whose Kaggle metadata declares Apache-2.0 and credits its community frontier
sources. The output hash was
779ac9788f0a863bec66b2c924737fd37f49e13e0b6f521a6c05c3e707598af4. The
rebuilt full portfolio exact-replayed at 123,518 with SHA-256
ae36d59894019de095e3f9a33828fbbd7227f44f83605c2365607850a7b93158.
Submission 60800884 is COMPLETE at the same score.

The local Wave245 probes found no additional reduction: direct target-prefix
construction covered eight rows and shortened none; full-frontier local
recompaction shortened none; seven independent local synthesis configurations
on scored_0853 produced valid rows from 206 to 231 instructions, all above its
162-step incumbent.

Kaggle's [public-sequence eligibility discussion](https://www.kaggle.com/competitions/santa-2026/discussion/766518)
still had no comments, and the [related licensing thread](https://www.kaggle.com/competitions/santa-2026/discussion/760527)
had no host clarification when checked. This record preserves the selected
dataset license and attribution; it does not claim an organizer ruling on
prize eligibility for reused instruction sequences.

Evidence: [public candidate replay](../evals/wave245-public-audit.json),
[final merge audit](../evals/wave245-public-refresh.json),
[submission](../evals/submission-60800884.json), and
[leaderboard snapshot](../evals/leaderboard-refresh-20270101T0510Z.json).
