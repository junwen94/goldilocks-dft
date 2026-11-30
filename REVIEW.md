# Review instructions

How the AI review checks a pull request in this repository. Source: ddmms/goldilocks, `templates/REVIEW.md`
(v4-process D18), with this repository's high-risk paths, two Compliance checks, a fuller Provenance pass and one Tests
check added.

## Passes

Run six passes. Tag each finding with its pass.

1. **Bugs**: logic errors, broken edge cases, regressions.
2. **Security**: secrets in the diff, injection, authentication gaps, personal data in logs or error
   messages.
3. **Compliance**:
   - Medium and large changes: the diff does what `plan.md` (and `spec.md`) say, and nothing else.
   - Every change: the PR description matches the diff (v4-process D11), and the declared size is right
     (v4-process D8).
   - Nothing copied from goldilocks-core, goldilocks-ml or other projects (D4.1). Process tooling ported from
     junwen94/goldilocks-workbench or ddmms/goldilocks cites its source repository, path and commit in its first
     comment line, or, for a folder of fixtures, in the folder's README. No file is ported from goldilocks-core or
     goldilocks-ml, with or without a citation.
   - Nothing private, and no VASP, CASTEP or POTCAR file (`AGENTS.md`, rule 4).
4. **High-risk**: the declared "High-risk: yes (category N) / no" matches what the diff touches
   (v4-process D17). Use the paths below as hints, not as the whole rule.
5. **Provenance of physics values**: every new or changed physics value states where it comes from. That covers a
   default parameter, a constant, a value in a table, a threshold in a check and a tolerance in a test. The source is
   a registered rule with an ID and a version (D15.1), citing a paper or DOI, a data table, a calculation, or the
   owner's dated value. A value with no source is Important.
6. **Tests**: a bug fix that deletes or weakens an existing test is Important. New behaviour without a
   test is Important. A golden case given its own tolerance, or excluded, in `tools/reference/golden/EXCEPTIONS.md`
   without the owner's dated approval is Important (plan, owner's decision 5 and E6).

## What Important means here

Important is reserved for findings that would:
- make the program behave wrongly;
- give users wrong physics numbers;
- leak data;
- break a rule of this repository (`AGENTS.md`); or
- leave the size or high-risk declaration wrong.

Everything else is a nit.

## Cap the nits

Report at most five nits per review, and summarise the rest as a count.

## Do not report

Generated files, lock files, and anything CI already enforces (formatting, lint).

## When a finding repeats

If a review flags the same kind of mistake for the second time, add the correction to `AGENTS.md` in
the same PR, so the mistake is not repeated.

## High-risk paths

Paths that do not exist yet are listed so that the rule holds when they arrive (plan, "Files that change").

1. **Physics**:
   - `src/goldilocks_dft/{decisions,rules,settings,structure,analysis,advisors,magnetism,ml,resources}/**`;
   - every code's folder, `src/goldilocks_dft/codes/<code>/**` (not `codes/registry.py`);
   - `src/goldilocks_dft/data/**` (except `data/hpc/`);
   - `tools/reference/golden/**`, `tools/reference/data/**`, `tools/scarf/**`;
   - `tests/golden/**`, `tests/physics/**`, `tests/baselines/**`.
2. **External contracts**:
   - `openapi/**`;
   - `src/goldilocks_dft/api/**` (except `security.py` and `workers.py`), `src/goldilocks_dft/cli/**`;
   - `src/goldilocks_dft/{bundle,service,resources}/**`, `src/goldilocks_dft/signature.py`,
     `src/goldilocks_dft/settings/**`;
   - `src/goldilocks_dft/codes/registry.py`, `src/goldilocks_dft/codes/*/tables.py`,
     `src/goldilocks_dft/codes/*/render.py`;
   - `src/goldilocks_dft/submission/slurm.py`, `src/goldilocks_dft/data/hpc/**`;
   - `tools/reference/plugin_specs/**`, `tests/fixtures/plugin_specs/**`, `tests/contract/**`,
     `tests/plugin_shapes/**`, `tests/determinism/**`.
3. **Security and deployment**:
   - `src/goldilocks_dft/api/security.py`, `src/goldilocks_dft/api/workers.py`;
   - `src/goldilocks_dft/assets/**`, `src/goldilocks_dft/submission/safe_text.py`;
   - the model loaders in `src/goldilocks_dft/ml/**`;
   - `.github/workflows/**`, `tests/security/**`;
   - dependency declarations (`pyproject.toml`, `uv.lock`, `tools/reference/**/pyproject.toml`,
     `tools/reference/**/uv.lock`).
4. **Process guardrails**: `AGENTS.md`, `REVIEW.md`, `README.md`, `NOTICE`, `LICENSE`, `.gitignore`, `.python-version`,
   `tools/check.sh`,
   `tools/lint-records.sh`, `tools/lint-records-fixtures/**`, `tools/checks/**`, `changes/**`, and the
   `[tool.importlinter]` table in `pyproject.toml` (the module contract; plan, owner's decision 10).
5. **User data**: none today. goldilocks-dft keeps no requests, and its ranking jobs live in memory. A change that
   starts storing requests or results is category 5.
