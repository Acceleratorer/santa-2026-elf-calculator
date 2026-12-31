# Milestone — Wave224 whole-DAG LNS negative result

Date: 2026-12-31 16:39 UTC

The public Rust whole-DAG LNS was compiled and run against the 123,521 frontier. Flag 16 covered
all 1,000 puzzles; flag 20 also searched the 250 longest programs. All outputs validated, no row
improved, and exact replay remained byte-identical at SHA-256
dd92205e307ac095e2b88e9955733d9513c4bb6b0e89157cb54b9ebc332cb2ea.

The exact-valid best was resubmitted as Kaggle 60779159, COMPLETE at 123,521. Cong Lu remains
first at 118,087, a 5,434-instruction gap. Top 1 was not reached.

Evidence: evals/wave224-lns-audit.json, evals/submission-60779159.json, and
research/WAVE224-WHOLE-DAG-LNS-SOURCE.md.
