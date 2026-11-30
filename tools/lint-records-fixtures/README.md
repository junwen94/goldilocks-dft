# lint-records fixtures

Used by `tools/check.sh` to prove that `tools/lint-records.sh` catches each kind of problem.
`good/` must pass; every other folder must fail.

Ported from junwen94/goldilocks-workbench `tools/lint-records-fixtures/` @ 1abe961 (same holder), unchanged.
There they were ported from ddmms/goldilocks `tools/lint-records-fixtures/` @ f0f4681, with `heading-in-fence`,
`heading-level`, `medium-no-decisions` and `size-in-body` added for the changes to `tools/lint-records.sh`.
