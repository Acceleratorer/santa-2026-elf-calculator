# Wave234 — register-lifetime extension

The pilot looked for a repeated intermediate whose first register copy had
been overwritten, then checked whether a suffix-dead register could preserve
that value until its later uses. Among the 20 longest frontier rows, only one
such duplicate pair appeared, and no register stayed dead across the required
lifetime. The feasibility gate rejected all candidates before exact trials.

See `evals/wave234-lifetime-reuse.json` and
`work/wave234-next-solver/lifetime-reuse-report.json`.
