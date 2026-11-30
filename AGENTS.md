# AGENTS.md: goldilocks-dft

goldilocks-dft, the successor of goldilocks-core: the engine that recommends DFT parameters and writes inputs, reached
over HTTP. The change being built is `changes/2026-11-29-goldilocks-dft/`: the intent, the spec with decisions D1 to
D19, and the plan. The spec supersedes parts of the intent, and its header lists them.

How decisions are cited:
- a bare "D*n*" is a decision of this repository's spec;
- "v4-process D*n*" is a decision of the shared process (ddmms/goldilocks, `changes/2026-11-24-v4-process/spec.md`);
- "workbench D*n*" is a decision of junwen94/goldilocks-workbench's `changes/2026-11-25-workbench/spec.md`.

## Check (v4-process D22)

```
bash tools/check.sh
```

A healthy run ends with `check: all passed`:

```
== change records (tools/lint-records.sh)
lint-records: ok
fixture good: passes, as it should
fixture bad-folder: fails, as it should
...                                    (one line per failing fixture)

== tests of the checks below (tools/checks/test.sh)
check tests: ok (20 cases)

== English only (tools/checks/english_only.sh)
english-only: ok

== Markdown links (tools/checks/md_links.sh)
md-links: ok

== Python: locks, environment, ruff, mypy, pytest (uv)
uv lock --check: ok
uv lock --check (golden reference): ok
uv sync --locked: ok
ruff check: ok
ruff format --check: ok
mypy (strict): ok
pytest: ok (50 passed, 1 skipped)      (on macOS; the CPU-torch test runs on Linux only)

== import boundary (tools/checks/import_boundary.py)
import-boundary: ok (9 files)

== module contract (lint-imports; AGENTS.md, rule 10)
lint-imports: ok (3 contracts kept)

== processes (tools/checks/no_shell.py)
no-shell: ok (9 files)

check: all passed
```

CI runs it on Linux and macOS; only the Linux run gates a merge (plan, owner's decision 11). The Python steps need uv
(0.12.9 or later, below 0.14).

Before you report a task done or open a PR, run it and paste the output. If it fails, fix the cause, never the
check.

## Change records

- **Size first (v4-process D8).** Small: no records. Medium: `intent.md` and `plan.md`. Large: `intent.md`,
  `spec.md` and `plan.md`. State the size on the first line. When in doubt, go up.
- **Where (v4-process D1, D15; D1).** A change that touches only this repository keeps its records here, in
  `changes/<YYYY-MM-DD>-<short-name>/`. A change that spans repositories keeps them in ddmms/goldilocks.
- **Templates (v4-process D14).** Use the `goldilocks-records` skill. The headings are required; extra sections
  are allowed.
- **Frozen once accepted (v4-process D4).**
  - Never edit an accepted record.
  - To overturn one, write a new record that explains what it overturns and why, with a line
    `Supersedes: changes/<old>/<file>.md`. The old record gets exactly one line,
    `Superseded by changes/<new>/<file>.md`.
  - A `plan.md` may change until the last PR that implements it merges.
  - `tools/lint-records.sh` checks the headings and the Supersedes pairs.
- **Living files** (`README.md`, this file, `NOTICE`) state only the current position. History is in git.
- **Issues are the inbox (v4-process D13).** `intent.md` is the record of what is wanted. Issues are opened on
  `junwen94/goldilocks-dft`, where the work happens (D5). Name it in `gh` commands (`-R junwen94/goldilocks-dft`).
- **Reasons.** Never supply a reason the owner did not give; write "no reason recorded". Attribute a reason of
  Claude's as such: "Claude's reason, chosen by the owner: …". Never follow "no reason recorded" with a reason that
  names no one.
- **Premises.** When a decision changes a fact, find the accepted decisions that rest on it. They may rest on it in
  their reason, or in a premise their text states. For each, the new record says whether it still holds, and on whose
  reason. Never carry such a decision over unchecked, and look beyond the decisions the change names.
- **The Workbench's records.** A change here that alters what goldilocks-workbench relies on is recorded in the
  Workbench's records by the Workbench's own session. That is Claude's reading of D1.3, and it is how the owner chose
  to record decisions 23 and 26 to 29 there.

## Pull requests (v4-process D11, D17)

The description has these parts:

```
Size: <small | medium | large>. Implements: <issue or intent>. High-risk: <yes (category N) | no>.
What: <what changed>
Why: <why>

Written by an agent on behalf of the owner.
```

- **Keep the description true to the diff.** When a later commit adds to the PR, update the description so that it
  lists everything the diff changes, and nothing out of date stays.
- **High-risk categories (v4-process D17):** 1 physics, 2 external contracts, 3 security and deployment, 4 the
  process's own guardrails, 5 user data. `REVIEW.md` lists this repository's paths.
- **Paste the check's output** in the PR conversation.
- **Keep PRs small:** under about 800 changed lines each, not counting generated files, recorded fixtures and data
  tables (D4.5; plan, "Order of work").

## Only the owner (v4-process D5, D6, D16)

- **The owner's steps.** Merging, approving, pushing to `main`, tags, releases and publishing. The owner gate blocks
  them. Open the PR and stop.
- **The review.** Before approving, the owner runs `/goldilocks-process:goldilocks-review <PR>` in a new session,
  from a checkout of `main` (v4-process D19, D20).
- **The `review-comment` status.** On each review event, not on pushes, CI sets the required commit status
  `review-comment` on the PR's latest commit. It is success if a `goldilocks-review` review of that commit exists,
  and failure otherwise. A new commit has no status, so the merge stays blocked until that commit is reviewed.
- **Live runs.** Submitting jobs on SCARF, or any other use of the owner's allocation, is confirmed with the owner
  each time (plan, owner's decision 6).

## Never

- Read, edit or write credential files (`~/.ssh`, gcloud credentials, `.env`, …), or print tokens. The gate blocks
  it (v4-process D21).
- Put a secret in a commit, a PR or a comment.
- Edit an accepted change record, except to add its `Superseded by` line.
- Write anything on GitHub in a language other than English: files, PR titles and descriptions, comments, reviews,
  commit messages and branch names. When a record quotes the owner, give only the English translation, marked
  "(Translated from Chinese by Claude.)". The check includes an English-only test.

## Rules for this repository

1. **Nothing copied (D4).** Copy no code, prose or data from goldilocks-core, goldilocks-ml or other projects. Write
   anew from the design, and cite design references as `path@commit` in the PR.
   - Process tooling ported from junwen94/goldilocks-workbench or ddmms/goldilocks, which have the same holder, cites
     its source repository, path and commit in its first comment line. A folder of ported fixtures is cited once, in
     its README.
   - No file is ported from goldilocks-core or goldilocks-ml, with or without a citation (D4.1).
2. **Every physics value is a rule (D15.1).** It has an ID, a version and a cited source: a paper or DOI, a data
   table, a calculation, or the owner's value with its date (plan, owner's decision 2). A value with no source does not
   merge.
3. **Import boundary.** Import no AiiDA package (the Workbench plan's owner's decision 5), and nothing from
   `goldilocks_core` or `goldilocks_ml`. The mMACE ranking is advice only: "not a calculation in a plan, and it enters
   neither AiiDA's record nor a result" (D10.2).
4. **Data from its source (D4.3).** Every data table is rebuilt from its original source, with a provenance record.
   Nothing private goes here: no deployment details, nothing of the unpublished study behind workbench D7, and no
   unpublished reference data (intent, Constraints; v4-process D12). No VASP, CASTEP or POTCAR file goes anywhere in
   the repository.
5. **Checked loads (D12.3, D18).** Check the sha256 before every unpickle or model load. Never fall back silently:
   until the weights are verified, a request that needs ML gets the typed "installing" error.
6. **Deterministic outputs.** The same version and request give byte-identical tables and bundles. That means no
   timestamps, no unseeded randomness, and no dependence on iteration order.
7. **The contract (D8).** A change to the HTTP API regenerates the OpenAPI document, and is flagged for the Workbench
   in the PR.
8. **Free text (D19.2).** Every free-text field written into `submit.sh` goes through `safe_text`, with the allowed
   set `[A-Za-z0-9_./=:,-]`.
9. **Counts in prose.** When a change adds or removes something that prose counts (tests, cases, rules, files), find
   every count of it with `git grep` and correct them in the same commit.
10. **Module boundaries (plan, owner's decision 10).** Imports inside `goldilocks_dft` follow the contract in
    `pyproject.toml` (`[tool.importlinter]`), which the check enforces.
    - Five layers, from the top: `api | cli`; `service`; `codes | bundle | submission`; the code-neutral modules;
      `settings : decisions : rules : data`. A layer never imports one above it, and no two subpackages import each
      other in a cycle.
    - A module named `_name` is used only inside its own package. No dynamic import.
    - A new subpackage gets its layer in the same commit. An exception goes in `ignore_imports`, with its reason.
