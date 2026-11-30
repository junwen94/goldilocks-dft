# Plan: goldilocks-dft, first version (0.1.0 and 0.2.0)

From: `intent.md`, `spec.md` (same folder). Size: large (v4-process D8). Status: accepted by the owner in plan mode on
2026-11-30 (v4-process D5, gate 3).
- Amended on 2026-11-30 with owner's decision 10 (module boundaries), approved by the owner in plan mode.
- Amended on 2026-11-30 with owner's decision 11 (CI on macOS no longer gates a merge), approved by the owner in plan
  mode.
- It is committed as `changes/2026-11-29-goldilocks-dft/plan.md`, the first commit of the first
  implementation PR.
- It may change until the last implementation PR it governs merges (v4-process D4).
- Work happens in the fork `junwen94/goldilocks-dft`, with PRs inside the fork (D5). How `main` reaches
  `ddmms/goldilocks-dft` is the owner's call.

References.
- A bare "D*n*" is a decision of this change's spec. "v4-process D*n*", "workbench D*n*", "ada D*n*", "the Workbench
  plan", "row *n*" and "A-*n*" are used as in the spec's References.
- "Hook *n*" is item *n* of the Workbench plan's "Hooks checklist". "#24" is junwen94/goldilocks-workbench#24.
- Large changes keep their decisions in the spec, so this plan has no Decisions section. The owner's decisions for
  this plan are listed in Context. Where the spec leaves a choice to the plan, "Spec items resolved here" settles it,
  and Claude's proposals there are marked as such.

## Context

**Why.** goldilocks-core can no longer be released, and the Workbench's M9 waits on Quantum ESPRESSO tables shaped for
aiida-quantumespresso (row 2), which only a goldilocks-dft release can deliver (intent, Problem; D9). The spec
(D1–D19, accepted in junwen94/goldilocks-dft#2) decides what goldilocks-dft is. This plan builds its first version.

**What the first version is** (a summary of the spec)
- **Records and licence.** The records live here. goldilocks-core and goldilocks-ml are frozen (D1). The `LICENSE`
  names UKRI STFC (D2). Secret scanning is off on ddmms/goldilocks-dft and on in the fork (D3). Work happens in the
  fork (D5).
- **Written anew (D4).** No file is carried from goldilocks-core or goldilocks-ml, and core `a6d4c19` is a design
  reference only. Data is rebuilt from its original sources. ML inference must reproduce goldilocks-ml 0.4.0 on
  canonical inputs, within stated tolerances. PRs are small, and the owner reads the high-risk diffs.
- **Names and versions.** The package is `goldilocks-dft`, imported as `goldilocks_dft`, with the command
  `goldilocks-dft` (D6). The first release is 0.1.0, and while the version is 0.x the API may change (D7).
- **A new HTTP API (D8).** It is designed for the four codes and the Workbench's list, published as OpenAPI with typed
  errors. Core's 0.3.x API is not kept.
- **What 0.1.0 covers (D9).** It targets M9: QE through the new API, with rows 2, 4, 5–9, 11 (its warning) and 15, plus
  #24's two items. The Workbench moves its pin, with Ada, in a PR of its own as soon as 0.1.0 is released.
- **The ranking (D10).** The mMACE ranking of magnetic orderings stays, as advice only. It checks every candidate for
  "kept" or "not kept".
- **The bundle (D11).** goldilocks-dft writes it: inputs, `submit.sh`, a manifest with a sha256 per file, and the job
  record. It also keeps the SCARF profile current.
- **ML (D12).** Inference for three models is in the base install. Until the weights are verified, ML requests get a
  typed "installing" error. There is no training.
- **No GUI (D13).**
- **Codes and rules.** VASP, CP2K and CASTEP come later, each with its own record (D14). This change sets the first
  rules, each with a source; after release, workbench D44 governs changes; #305's U decisions are taken over (D15).
- **Scope (D16, D17).** The first version delivers rows 1–21 and A-1 to A-3, by milestone. MCP and ab initio MD come
  later. Core's open items are sorted.
- **Weights and running (D18, D19).** Weights come from PSDI only, pinned by sha256. The server runs locally for one
  user, with a per-launch token. Free text written into `submit.sh` is checked against an allow-list.

**Owner's decisions for this plan.** All were made on 2026-11-30: decisions 1 to 10 from options that Claude laid out,
and decision 11 at the owner's request. No reasons were recorded unless one is given. Quotes are translated from
Chinese by Claude.

1. **#309, QRF95's operating point.** Keep QRF95's median as the k-point default, as goldilocks-core does. Claude had
   recommended running #309's three checks first.
   - The PSDI record's `model.json` has `calibration: null`, so the 0.05 and 0.95 quantiles are uncalibrated.
   - goldilocks-core's −0.0016 correction is loaded and never applied, and it is not carried.
2. **Defaults with no published source** (Claude's recommendation). Look for a source item by item: the
   aiida-quantumespresso protocols, QE's documentation, the SSSP and PseudoDojo papers. Where none is found, the owner
   sets the value, recorded as an owner's decision with its date. The items:
   - the heuristic k-distances 0.15 and 0.30 Å⁻¹;
   - cold smearing at 0.01 Ry;
   - `mixing_beta` 0.4 and `electron_maxstep` 80;
   - PseudoDojo's "high" cutoff hint and its dual of 4.0;
   - and any other default that E8's audit finds without a source.
3. **The canonical form (D4.4)** (Claude's recommendation). Keep the uploaded cell as it is. Fix its orientation, wrap
   the fractional coordinates into [0, 1), and order the sites by (Z, rounded coordinates).
4. **0.1.0's scope** (Claude's recommendation). 0.1.0 also takes row 19 (total charge reserved and refused, and a cost
   class) and row 3 (`/ready` tells installing from failed, with progress). D16 asks only that each come before its
   milestone, so this is earlier, not a change.
5. **The golden reference environment.**
   - The owner first chose goldilocks-core 0.3.3's released environment: the `uv.lock` at tag `v0.3.3`.
   - The plan then found that spinforge 1.0.0, the only release on PyPI, needs `pymatgen-core>=2026.7.16`, while that
     lock has 2026.4.16. Asked again, the owner chose to keep core 0.3.3's environment and accept the difference.
   - So goldilocks-dft pins core 0.3.3's versions of every library on the ML feature path except pymatgen-core.
   - Where the difference moves a golden prediction beyond its tolerance, the merge is blocked until the owner states
     a tolerance for that case, or excludes it with its cause. This stays within D4.4: each tolerance is stated, and a
     mismatch blocks.
6. **SCARF.** Before 0.1.0, a large live validation runs on SCARF, like goldilocks-core's 136-job run of 2026-10-20.
   - Claude runs it, and the SCARF profile's cluster queries, from the owner's machine (`ssh scarf`). The owner: "you
     have SCARF access; this computer can connect to SCARF."
   - SCARF was down on 2026-11-30: "SCARF is down now; it will be back in a while."
   - Each submission of jobs, and each use of allocation, is confirmed with the owner at the time.
7. **"Kept" in the ranking (D10.5)** (Claude's recommendation). Use the same rule as the Workbench plan's D52
   tolerances:
   - a site is collapsed if |m| < max(0.1 µB, 0.1·|m0|);
   - a site is flipped if its sign differs after one allowed global flip;
   - sites with a zero seed are skipped;
   - a candidate that has not converged is "not checked", and is listed but not ranked;
   - only kept, converged candidates are ranked.
8. **QE's polar rule (row 15, workbench D53)** (Claude's recommendation). Every insulator gets ph.x `epsil`, which
   gives the dielectric tensor and Born charges at Γ, and q2r.x and matdyn.x then apply the LO-TO correction.
   - There is no |Z*| threshold for QE.
   - The outcome is "applied" for an insulator, "not applicable" for a metal, and "not applied" where a route cannot.
   - The threshold, with its source, goes to the VASP record.
9. **QE's Hubbard projectors.** Ortho-atomic by default. A phonon task with +U switches automatically to atomic, which
   is the only kind ph.x accepts for DFPT+U (QE `PHonon/PH/phq_readin.f90`). The switch covers every step of the task,
   and the card and the record show it.
   - Claude had recommended atomic for every task. The option's text noted the cost: within one study, a relaxation
     and a phonon task then use different projectors, so the same U means different things.
   - Row 11's warnings follow the projector actually used.
10. **Module boundaries** (Claude's recommendation, from three options: import-linter; this repository's
    `import_boundary.py`, extended; or no rule inside the package).
    - Imports between `goldilocks_dft`'s subpackages follow a contract written in `pyproject.toml`
      (`[tool.importlinter]`) and enforced by import-linter, a development dependency pinned in the lock.
    - Five layers, from the top. A layer may import the layers below it, never those above. `|` joins modules that do
      not import each other; `:` joins modules that may, without a cycle.
      1. `api | cli`;
      2. `service`;
      3. `codes | bundle | submission`, which `service` wires together;
      4. the code-neutral modules, `advisors : magnetism : resources : signature : analysis : ml : structure : assets`;
      5. `settings : decisions : rules : data`.
    - The contract is exhaustive: a subpackage without a layer fails. Modules not yet written are listed as optional.
      The order inside layers 4 and 5 is set as E1 to E7's code arrives; until then, no two subpackages may import
      each other in a cycle.
    - A module whose name starts with `_` is imported only inside its own package.
    - Two modules are protected, each from the PR that writes it: only `codes.registry` imports
      `codes.quantum_espresso` (D14.2), from E8; only the API's rankings entry imports the ranking (D10.2), from E9.
    - `import_boundary.py` keeps the bans on `aiida`, `goldilocks_core` and `goldilocks_ml`, and also fails on any
      dynamic import inside `src/goldilocks_dft/`, which import-linter cannot see.
    - `AGENTS.md` gets rule 10.
    - Claude's reasons, chosen by the owner: import-linter follows relative imports and indirect chains, which D10.2
      needs, while the Workbench's script reads only absolute imports, so extending it would mean writing that graph
      search here; and coarse layers fix only what is known before the modules exist.
11. **CI on macOS no longer gates a merge** (the owner's request, as in the Workbench plan's owner's decision 31,
    junwen94/goldilocks-workbench#39). The owner: "This should be implemented in goldilocks-dft too."
    - The job named `check`, which the ruleset requires, runs the check on `ubuntu-latest` alone. A second job,
      `check on macos-latest (does not gate)`, runs the same check on every pull request and every push to `main`.
      Its result shows on the PR and on the commit, and no merge waits for it. The ruleset does not change.
    - A PR whose proof names macOS (PR 2, E7, the Determinism test in E10 and E11, and R0) shows a passing macOS run
      of its latest commit, which the owner checks before merging, since the ruleset no longer does. This part is
      Claude's proposal, as in the Workbench.
    - Reason: the owner's, given for the Workbench: "The macos-latest CI often gets no machine; can this CI be made an
      optional item that can be skipped?"
    - Facts (2026-11-30): in this repository, the macOS job was cancelled after 15 minutes without a runner in all five
      runs on pull-request branches (#3's two and #4's three). GitHub reported "The job was not acquired by Runner of
      type hosted even after multiple attempts", beside its notice "Due to capacity constraints, jobs targeting macOS
      arm64 runners may experience longer queue times". The run on `main` after #3 merged got a runner after 10
      minutes and passed.
    - Premises: no decision of the spec rests on CI running on macOS. In this plan, PR 1's `check.yml`, which required
      both systems, changes here. The proofs of PR 2, E7, E10, E11 and R0, and risk 13, still name macOS; they are met
      by the macOS run the owner checks. E6's macOS references are generated on the owner's Mac, not in CI.

**Inputs checked** (2026-11-29 and 2026-11-30)
- **This repository.** `main` is `51588eb`: the intent and the spec, a one-line README, and a `LICENSE` that names
  "data-driven materials and molecular science". The fork has issues and secret scanning on.
- **The Workbench.**
  - `main` is `a386556` (#36 merged on 2026-11-29). Its plan was read at `1abe961`: rows 1–23, and the D52 tolerances
    in "Spec items resolved here".
  - Owner's decisions 26 to 29 are as #35 and #36 and the Workbench session's reports give them.
  - In the ada plan: A-1 to A-3, A4, and A4's allowed characters `[A-Za-z0-9_./=:,-]`.
  - Spike S3: the plumbing keys, PwBaseWorkChain's `max_seconds` of 0.95 × the wall time, and the interim route's
    gaps.
  - Spike S6a: QE `report` and `atomic_magnetic_moments`.
- **Design references.** goldilocks-core `a6d4c19` and `v0.3.3`, and goldilocks-ml `057748b`, including its
  inference constants (SOAP, CGCNN, the thresholds, the moment relaxation's settings).
- **The two locks.** They differ on four packages:

  | Package | core `v0.3.3` | goldilocks-ml |
  |---|---|---|
  | pymatgen-core | 2026.4.16 | 2026.8.13 |
  | spglib | 2.8.0 | 2.7.0 |
  | ase | 3.29.0 | 3.28.0 |
  | scipy | 1.17.1 | 1.18.1 |

  They agree on the rest of the feature path: numpy 2.5.4, pymatgen 2026.5.4, dscribe 2.1.2, matminer 0.10.1,
  scikit-learn 1.7.2, sklearn-quantile 0.1.1, torch 2.13.0, torch-geometric 2.8.1, mace-torch 0.3.17, e3nn 0.4.4 and
  sphericart-torch 2.0.4.
- **spinforge 1.0.0** (PyPI, BSD-3-Clause) needs `pymatgen-core>=2026.7.16`, `ase>=3.23`, `scipy>=1.15.2`, `moyopy`,
  `spgrep`, `spinspg` and `hsnf`.
- **import-linter 2.17** (PyPI, 2026-11-18, BSD-2-Clause). It needs click, grimp and rich, and through rich
  markdown-it-py, mdurl and pygments. grimp 3.20 has wheels for macOS arm64 and Linux x86_64.
  - On a toy package (2026-11-30) it found relative imports, indirect chains and standard-library imports. It reported
    a subpackage missing from an exhaustive layers contract. It did not see `importlib.import_module`.
  - The Workbench's `tools/checks/import_boundary.py` (at `94d0dab`) reads only absolute imports.
- **SCARF lessons from goldilocks-core's runs** (2026-10-20 to 2026-10-30):
  - faulty nodes that kill jobs at once;
  - ELPA `-ndiag` hangs;
  - dos.x failing on 64 tasks;
  - `stres_hub` aborting with +U;
  - a non-converged SCF still printing "JOB DONE";
  - memory estimates 7 to 12 times too low;
  - `submit.sh` submitted from a login shell.

**Dependencies on other repositories and people**

| Where | What this plan needs | When |
|---|---|---|
| junwen94/goldilocks-workbench (its own session) | reviews A1's OpenAPI, since it writes the client; runs its dry-run round trip against a 0.1.0 candidate wheel; then moves its pin in a PR of its own (D9.2), with Ada | A1, R0, after R1 |
| Owner: GitHub settings | a ruleset on the fork requiring `check` and `review-comment`, each from GitHub Actions (integration 15368), as on the Workbench's ruleset | after PR 1 |
| Owner: PyPI | registers the pending trusted publisher for `goldilocks-dft`, and decides which repository releases (D5) | before R1 |
| ddmms/goldilocks | an `ops/rollback.md` entry for goldilocks-dft before its first release (v4-process D24), opened by Claude as a change there | before R1 |
| PSDI | the three model records reachable (D18) | E4b, E5, E6, E7, CI |
| SCARF (Claude, from the owner's machine; owner's decision 6) | dated cluster queries (partitions, limits, modules); the large live validation; each submission confirmed with the owner | E4e; R0 |
| SSSP and PseudoDojo release hosts | the SSSP 1.3.0 and PseudoDojo 0.4 archives and their checksums (D4.3) | E4a |

**Not in this plan**
- VASP, CP2K and CASTEP: each gets its own change record and plan (D14.3).
- MCP (row 22) and ab initio MD (row 23).
- Training (D12.4), and #220, #311 and stfc/goldilocks-core#149 (D17).
- The k-index forest and the dense-mesh screen (D12.2).
- A GUI (D13), and authentication for a shared service (D19.3).
- linux aarch64: dscribe 2.1.2 and sklearn-quantile 0.1.1 have no wheels there.

## Files that change

Representative paths in this repository. The bracket gives the high-risk category (v4-process D17) that `REVIEW.md`
lists for the path: 1 physics, 2 external contracts, 3 security and deployment, 4 process guardrails, 5 user data.

```
LICENSE                                 BSD-3-Clause, holder UKRI STFC (D2)                                    [4]
AGENTS.md  REVIEW.md  README.md                                                                                [4]
NOTICE                                  attributions for third-party data and models (CC BY 4.0 records, tables) [4]
.gitignore  .python-version (3.12)                                                                             [4]
changes/2026-11-29-goldilocks-dft/plan.md                                                                      [4]
pyproject.toml  uv.lock                 one lock; exact pins on the ML feature path; CPU torch on Linux        [3]
pyproject.toml [tool.importlinter]      the module contract (owner's decision 10)                              [4]
openapi/goldilocks-dft.openapi.json     generated from the API schemas, committed, checked for drift           [2]
tools/check.sh                          the single check (v4-process D22)                                      [4]
tools/lint-records.sh, tools/lint-records-fixtures/   ported from the Workbench at 1abe961                     [4]
tools/checks/                           english_only.sh, md_links.sh, test.sh, import_boundary.py, no_shell.py,
                                        openapi_sync.py, data_provenance.py, weights.py, tests/                [4]
tools/reference/golden/                 the locked core-0.3.3 environment, structures/, generate.py,
                                        out/macos-arm64/, out/linux-x86_64/, EXCEPTIONS.md (not packaged)      [1]
tools/reference/plugin_specs/           locked aiida-core + aiida-quantumespresso environment, record.py       [2]
tools/reference/data/                   one rebuild script per data table                                      [1]
tools/scarf/                            validation set, bundle staging, submit and collect scripts, checks      [1]
.github/workflows/                      check.yml, review-comment.yml, golden-reference.yml (run by hand),
                                        release.yml (R0)                                                       [3]
src/goldilocks_dft/
  decisions/                            sources, states, provenance (rule ID and version, displaced value)     [1]
  rules/                                rule registry: ID, version, class, source with locator and excerpt     [1]
  settings/                             the settings catalogue, validation, reserved keys                      [1, 2]
  structure/                            intake, validation, canonical.py (versioned canonical form)            [1]
  analysis/  advisors/  magnetism/      facts; code-neutral rules in physical units; spinforge, ranking        [1]
  ml/                                   features, QRF95, is_metal, is_magnetic, mMACE loader              [1; loaders 3]
  data/                                 pseudopotentials/, hubbard/, magnetic_moments/, ml_registry/,
                                        examples/ [1]; hpc/scarf [2]; each with PROVENANCE.json
  assets/                               store, download, verify, install progress across processes             [3]
  codes/registry.py                     closed code registry (quantum_espresso in 0.1.0)                       [2]
  codes/quantum_espresso/               tasks, keywords, checks, symmetry, fft, nbnd, memory, parallel,
                                        magnetization (µB to fraction), hubbard, kpath [1]; tables.py,
                                        render.py [1, 2]
  resources/                            per-step and per-job estimates, computer limits                        [1, 2]
  submission/                           slurm.py [2]; safe_text.py (allow-list) [3]
  bundle/                               manifest schema 1, deterministic ZIP                                   [2]
  signature.py                          method signature                                                       [2]
  service/                              the pipeline; canonical JSON output                                    [2]
  api/                                  app, schemas/, errors.py, ready.py, rankings.py [2]; security.py,
                                        workers.py [3]
  cli/                                  commands, JSON errors, exit codes                                      [2]
tests/  unit/ contract/ physics/ golden/ plugin_shapes/ determinism/ security/ baselines/ (from R0)
        fixtures/plugin_specs/<plugin>-<version>/  fixtures/structures/          [the category of what they test]
```

**Category 5: none.** goldilocks-dft stores no user data. Requests are not kept, and ranking jobs live in memory.
`REVIEW.md` says so, and any change that starts storing requests is category 5.

## Order of work

**How each PR works.**
- There is one heading per step below. A heading may span several PRs, each under about 800 changed lines, not
  counting generated files, recorded fixtures and data tables (D4.5's "small PRs").
- Claude opens each PR with a v4-process D11 description, the high-risk categories and the pasted check output.
- The owner runs `goldilocks-review`, reads every category-1 and category-2 diff, approves and merges.
- A finding that contradicts a spec decision stops the steps that depend on it, and goes to the owner as a new record.

**Gates.**
1. PR 1 is merged and the ruleset is set before PR 2 merges.
2. PR 2's single lock (spinforge, core 0.3.3's feature-path versions except pymatgen-core, CPU torch) comes before
   any engine code.
3. A1, the OpenAPI document, is reviewed by the owner and by the Workbench's session before any endpoint is
   implemented.
4. E6's golden references are merged before any E7 code.
5. The recorded aiida-quantumespresso specs (E10's first PR) come before any table code.
6. The SCARF queries come before E4e, and E4e comes before E11.
7. E8's sources audit, with the owner's values for items without a source, is finished before R0.
8. At R0, the large SCARF validation and the Workbench's dry-run round trip both pass.
9. Before R1, the PyPI publisher and the rollback entry are in place.

If 0.1.0 cannot be ready when M9 is due, D9's Revisit-if applies, and the owner decides.

### Phase 0: foundations

**PR 1: Foundations** (category 4; 3 for the workflows).
- **Commit 1:** this `plan.md`.
- **Commit 2:**
  - **`LICENSE`:** the holder becomes "UKRI Science and Technology Facilities Council" (D2).
  - **`AGENTS.md`:** the check at the top, with a healthy run. Then the shared rules from ddmms/goldilocks: Change
    records, Pull requests, Only the owner, Never. Then this repository's rules, below.
  - **`REVIEW.md`:** from ddmms/goldilocks `templates/REVIEW.md`, with the paths of "Files that change" and two
    compliance checks: nothing copied from goldilocks-core, goldilocks-ml or other projects (D4.1); every new or
    changed physics value names its rule and source (D15.1).
  - **`README.md` and `.gitignore`.**
  - **The minimal `tools/check.sh`:** the records lint with its fixtures, English only (no exemptions), Markdown links,
    and `tools/checks/test.sh`, which tests these checks.
  - **`check.yml`:** runs on Linux and macOS, with actions pinned to commits, `persist-credentials: false`, and an
    aggregate job named `check`.
  - **`review-comment.yml`:** sets a commit status from a `goldilocks-review` review of the latest commit, as the
    Workbench's does after its #7.
  - **Citations:** files ported from the Workbench at `1abe961` (the same holder) cite repository, path and commit in
    their first comment line. Nothing comes from core or ml.
- **This repository's rules in `AGENTS.md`:**
  1. Nothing is copied (D4). Design references are cited as `path@commit` in the PR.
  2. Every physics value is a rule with an ID, a version and a cited source (D15.1). The owner's values count as a
     source, with their date (owner's decision 2).
  3. No AiiDA package is imported (the Workbench plan's owner's decision 5), and nothing from `goldilocks_core` or
     `goldilocks_ml`.
  4. Data comes from its original source, with a provenance record (D4.3). Nothing private, and no VASP, CASTEP or
     POTCAR file anywhere.
  5. The sha256 is checked before every unpickle or model load, and nothing falls back silently (D12.3).
  6. Outputs are deterministic: no timestamps, no unseeded randomness, no dependence on iteration order.
  7. A contract change regenerates the OpenAPI document and is flagged for the Workbench (D8, Known costs).
  8. Every free-text field in `submit.sh` goes through `safe_text` (D19.2).
  9. Counts in prose stay true.
- **Proof.**
  - `check: all passed`, locally and in CI.
  - The review skill cannot run on PR 1, since `main` has no `REVIEW.md`, so the owner posts the review by hand, as in
    the Workbench's #3.
  - After the merge, the owner sets the ruleset, requiring `check` and `review-comment` from GitHub Actions
    (integration 15368). The owner confirms that a `goldilocks-review` review unblocks a merge, and that a
    `review-comment` status set by any other source does not.

**PR 2: Package skeleton, one lock, full check** (categories 3, 4).
- **`pyproject.toml`:**
  - `goldilocks-dft`, with a `[project.scripts]` entry `goldilocks-dft`, version `0.1.0.dev0`;
  - `requires-python ">=3.12,<3.13"`, BSD-3-Clause;
  - uv's `required-version` as the Workbench's, with lock environments for macOS and Linux;
  - torch from PyTorch's CPU index on Linux, through `[tool.uv.sources]`.
- **Exact pins on the ML feature path:** core 0.3.3's versions (owner's decision 5), except `pymatgen-core`. That one
  is pinned at the lowest release that spinforge accepts and that resolves, recorded with the reason.
- **`src/goldilocks_dft/`:** `__init__.py`, and `cli/` with `goldilocks-dft --version`.
- **`tools/reference/golden/{pyproject.toml,uv.lock}`:** the reference environment, which is goldilocks-core 0.3.3's
  locked versions with `goldilocks-ml==0.4.0`.
- **The full check:**
  - `uv lock --check` and `uv sync --locked`;
  - ruff, ruff format and strict mypy;
  - pytest, with markers `live` (run by the owner or on SCARF, never in CI) and `weights` (needs the model files,
    fetched once into `~/.cache/goldilocks-dft`);
  - `import_boundary.py` (no `aiida`, `goldilocks_core` or `goldilocks_ml`, and no dynamic import inside
    `src/goldilocks_dft/`);
  - `lint-imports`: owner's decision 10's contract (five layers, exhaustive; no cycle between subpackages; private
    modules), with imports made only for type checking left out;
  - `no_shell.py` (processes started only in listed files; `shell=True` nowhere);
  - a test that fails if any feature-path library differs from the reference lock, apart from the listed
    pymatgen-core.
- **`AGENTS.md` and `REVIEW.md`.** Rule 10, module boundaries, and the check's new steps and output. `REVIEW.md` lists
  the `[tool.importlinter]` table under category 4.
- **Proof.**
  - Green on Linux and macOS. On Linux, `torch.__version__` ends in `+cpu`.
  - A planted `import aiida` fails the boundary check, and a planted `shell=True` fails the no-shell check.
  - A planted upward import, a planted cycle between two subpackages, a planted import of a private module and a
    planted `importlib.import_module` each fail the check.
  - If spinforge and the pins cannot resolve together, Claude stops and takes it to the owner.

### Phase 1: the contract

**A1: The API contract** (category 2).
- **Schemas.** Pydantic models in `src/goldilocks_dft/api/schemas/` cover every request, response and error. The
  OpenAPI document `openapi/goldilocks-dft.openapi.json` is generated from them and committed; `openapi_sync.py` fails
  if it drifts.
- **Coverage test.** `tests/contract/test_coverage.py` maps each item of rows 1–11, 15 and 19, #24's two items and
  A-1 to A-3 to the JSON pointers that carry it.
- **Endpoints** (Claude's proposal). There is no version prefix, `info.version` is the package version, and every route
  requires the token.
  - `GET /health` and `GET /ready`;
  - `GET /capabilities?view=summary|full&code=&task=`;
  - `POST /structures/inspect`, `POST /recommendations`, `POST /tables` and `POST /bundles`;
  - `POST /magnetic-orderings`; `POST /magnetic-orderings/rankings` (202);
    `GET` and `DELETE /magnetic-orderings/rankings/{id}`;
  - `GET /pseudopotentials/{table}` and `GET /pseudopotentials/{table}/files/{name}`;
  - `GET /examples` and `GET /examples/{id}`;
  - `GET /openapi.json`.
- **What `/capabilities` lists:**
  - the package, rule-set and canonical-form versions;
  - the code registry, and the tasks with their steps and executables;
  - every setting, with its type, unit, range or enum, default, group and layout, class, accuracy direction and the
    sources it accepts;
  - the facts, the pseudopotential tables, the SCARF profile, and the models with licence and readiness;
  - the ranking's settings, tolerance and limits;
  - the plumbing keys of each plugin process, the error kinds and the allowed character set.
- **Requests.** One request shape serves `/recommendations`, `/tables` and `/bundles`:
  - the structure, as text with its format, or as exact JSON;
  - `code`, from the closed registry, and `task`;
  - `values[]`, each with `key`, `value`, `source` (`human` or `llm`), `reason` (required for `llm`) and an optional
    `step`;
  - `computer`: `{profile: "scarf"}` or explicit limits;
  - `view`.
- **Errors.** One envelope: `{"error": {"kind", "message", "details", "errors": [...]}}`.
  - 422 `invalid_input` lists every error, each with `path`, `kind`, `message` and `closest`.
  - When the checks refuse a well-formed request, `/recommendations` returns 200 with `outcome: "blocked"` and the
    findings. `/tables` and `/bundles` cannot produce output, so they refuse with 422 `blocked` and the same findings.
  - 503 for `installing` and `install_failed`.
  - A limit that is hit is named.
- **Review.** The owner reviews A1. Claude asks the Workbench's session to review it, and answers its comments in this
  PR.
- **Later contract changes** come each in its own PR, with the document regenerated and the change flagged for the
  Workbench.

### Phase 2: the engine (Quantum ESPRESSO)

**E1: Decision model, rules, settings catalogue** (categories 1, 2).
- **`decisions/`.**
  - Sources rank human > ml > llm > heuristic.
  - A setting is Resolved, Unavailable or Blocked.
  - Its provenance carries: the rule ID and version; the reason and citations; the model evidence; the reason given
    with a human or LLM value; and the displaced recommendation (value, source, rule).
- **`rules/`.**
  - Each rule has an ID, a version, a class, and a source with a citation, a locator and an excerpt.
  - The rule-set version is a digest of the registry.
- **`settings/`.**
  - A catalogue of every setting the engine reads. Each has its type, unit, range or enum, default rule, group and
    layout.
  - Its class is `physics`, `numerical_stability`, `resources` or `output` (row 7).
  - It also has an accuracy direction, and the sources it accepts. Where `llm` is not accepted, a reason is given
    (rows 5, 8).
- **Reserved keys and cost class (row 19).** `total_charge`, `tot_charge` and `nelec` are refused with
  `reserved_setting`. Method options carry a cost class.
- **Validation** returns every error at once, each with its closest key.
- **The D26 comparison.**
  - A human value on the less accurate side of the recommendation, by the setting's accuracy direction, gets a warning
    that names the recommendation's source and rule.
  - The value stands. The response carries the displaced recommendation and a new estimate.
  - A wrong type is still refused.
- **`/capabilities`:** its settings part.

**E2: Structures and the canonical form** (category 1).
- **Intake.** CIF, POSCAR or exact JSON, as text only. These are refused with typed errors:
  - path-shaped content;
  - partial occupancy (`needs_ordering`);
  - unknown elements;
  - sites closer than a minimum distance, which is cited;
  - size limits.
- **The canonical form `canonical/1`** (owner's decision 3), used for ML features and digests:
  - plain-element species, and the cell as uploaded;
  - the frame from the lattice parameters (a along x, b in the xy plane), with |x| < 1e-12 set to 0;
  - fractional coordinates wrapped into [0, 1) and rounded to a fixed grid;
  - sites ordered by (Z, rounded fractional coordinates);
  - a site map back to the order as given.
- **Tables** keep the structure's site order and cell as given, with that map.

**E3: Server and CLI foundation, security** (categories 2, 3).
- **The app.** FastAPI, from A1's schemas.
- **The token** (D19.1, as workbench D21.6):
  - generated with `secrets` at each launch, or read from `--token-file` (mode 0600, owned by the user) or
    `GOLDILOCKS_DFT_TOKEN`, so the Workbench's starter can pass it or read it;
  - a generated token is written atomically to the token file;
  - it never appears on argv or in logs.
- **Binding.** 127.0.0.1 by default. A non-loopback host needs `--allow-non-local`, and the token is still required.
- **Request checks.** Host and Origin are checked, and body and structure sizes are limited.
- **Endpoints and frames.**
  - the error envelope, `/health`, `/capabilities` (with `view=summary`) and `/structures/inspect`;
  - a worker-process frame, using the spawn context;
  - a CLI frame (`serve`, `capabilities`, `inspect`) with `--json` and exit codes (#300).

**E4: Data rebuilt from sources** (categories 1, 3; one PR per item).
- **Every table** lives under `data/` with a `PROVENANCE.json`: the source, URL or DOI, retrieval date, the source
  file's checksum, the licence, and the rebuild command. `tools/reference/data/` rebuilds it from the original release,
  never from core's files (D4.3).
- **E4a, pseudopotential manifests.** The SSSP 1.3.0 tables (efficiency and precision, PBE and PBEsol) and the
  PseudoDojo 0.4 families that 0.1.0 offers, from their release archives.
  - Per file: element, z_valence, functional, relativistic treatment, cutoff hints with their source, and sha256.
  - The table's licence.
  - Element data, such as masses, from one cited table.
- **E4b, the ML registry.** The three version-specific PSDI records.
  - PSDI's md5 is checked, then the sha256 is computed. It must equal the record's own `model.json` or
    `manifest.json` (D18.2).
  - Thresholds and quantiles are read from the records.
  - The CC BY 4.0 attribution goes in `NOTICE` and `/capabilities`.
- **E4c, Hubbard U** (D15).
  - The d block from AFLOW: Calderon et al., Comput. Mater. Sci. 108, 233 (2015), Table 4.
  - The f block from D15.3's sources, with Lu and Th from AFLOW Table 5, as U − J.
  - Keyed by code and by the projector each value was derived with (row 11). Each value names its table and row.
  - The list of elements with no usable U.
  - The owner reads every transcribed value (category 1).
- **E4d, moment seeds and examples.**
  - Moment seeds per element in µB, from aiida-quantumespresso's protocol file, cited as path@version.
  - Example structures from MC3D, Materials Project and COD, with IDs and licences, and the `/examples` endpoints.
- **E4e, the SCARF profile.** Claude runs `sinfo`, `scontrol show partition` and `sacctmgr show assoc`, and lists the
  QE modules, over `ssh scarf`. The transcript, with its date, is kept under `tools/scarf/`.
  - The profile holds partitions, wall-time limits, cores and memory per node, and the QE module names.
  - Each value cites SCARF's documentation (URL and date) or the query transcript (date).
  - It is published in `/capabilities` (D11.2, A-3).

**E5: Assets and install** (category 3; includes row 3).
- **The store.** Its root comes from a flag or an environment variable. Each install is staged and moved into place
  atomically, under a per-asset lock.
- **Downloads.** Weights come only from PSDI (D18.1); pseudopotentials come from their release archives. Downloads
  resume and retry.
- **Checks.** sha256 at install, and again once per process before any unpickle or load.
- **Progress readable across processes:** bytes done and total per asset; the state `installing`, `failed` or `ready`;
  and a failure's cause.
- **CLI.** `goldilocks-dft assets install|status|verify`. `serve` starts the default install in the background unless
  `--no-install` is given.
- **`/ready`.**
  - 200 when every default asset is verified;
  - otherwise 503, with `installing` and the progress, or with `install_failed` and the cause.
- **Requests that need a missing asset** get the typed `installing` error (D12.3, D18.3).

**E6: Golden harness and references** (category 1; gates E7).
- **Where.** `tools/reference/golden/`, not packaged, with its own locked core-0.3.3 environment from PR 2.
- **The structures.** Public structures as exact float64 JSON in `canonical/1`, each with its database ID and licence.
  No CIF is taken from core.
  - the #114 sentinels: SrTiO3 mc3d-34845, Pb mc3d-48868, CsPbI3, CO2 and MgAl2O4;
  - a Matbench `mp_is_metal` subset and a MatPES test-split subset;
  - metals and insulators, magnetic and not, in cells small enough for CI's memory;
  - synthetic cells built from documented parameters.
- **`generate.py`** calls goldilocks-ml 0.4.0's inference and records:
  - the outputs;
  - the feature blocks (146 composition, 6 symmetry and density, 252 SOAP, 15 lattice, 64 CGCNN representation);
  - the CGCNN edges and the mMACE embeddings;
  - QRF95's 0.05, 0.5 and 0.95 quantiles, the classifier scores, and the ranking relaxation's moments and energies;
  - the platform, Python, torch threads and dtype, and the lock hash.
- **Who generates them.** Claude generates the macOS arm64 references on the owner's Mac. A manual
  `golden-reference.yml` job on a native Linux x86_64 runner generates the Linux ones; it calls no model, and Claude
  commits its artefact.
- **`EXCEPTIONS.md`** lists every case with a tolerance of its own, or excluded, under owner's decision 5. Each entry
  gives the structure, the model, the observed difference, its cause, and the owner's approval with its date.
- **Proof.** Re-running the harness on the same platform reproduces the committed outputs byte for byte.

**E7: ML inference** (category 1; three PRs: features; QRF95 and is_metal; is_magnetic).
- **Features.** Written anew from the canonical form, with the same libraries as 0.4.0: matminer, dscribe,
  pymatgen-core's neighbour search, and spglib.
- **QRF95.**
  - The forest is unpickled only after its sha256 is checked, and cast to float32 as 0.4.0 does.
  - The value is the median (owner's decision 1). The 0.05 and 0.95 quantiles are returned as evidence, marked
    uncalibrated, and no correction is applied.
- **is_metal.** The CGCNN, with the threshold from its record.
- **is_magnetic.** The mMACE backbone and the MLP head run in a long-lived worker process, on CPU only, with `mps`
  refused. The threshold comes from the record.
- **Outside a model's domain,** the next source decides, with a visible warning.
- **Missing weights** give `installing`.
- **Proof.** The golden and invariance tests pass on both platforms, apart from the cases listed in `EXCEPTIONS.md`.

**E8: Quantum ESPRESSO rules and `/recommendations`** (category 1; several PRs, by group).
- **The sources audit comes first** (owner's decision 2).
  - Every default that core used without a source gets a published source, or the owner's value with its date.
  - The audit covers the items of decision 2, the band-path density, the phonon q-distance, `tr2_ph`, and any other
    default without a source.
  - The owner reads the audit.
- **Code-neutral rules,** in physical units, each a registered rule:
  - **functional, and pseudopotential table:** the table's accuracy is a setting, not fixed at efficiency;
  - **cutoffs:** the maximum over the elements. `ecutrho` is never below the table's dual × `ecutwfc`, even when a
    human sets `ecutwfc` alone;
  - **electron count:** with no total charge;
  - **spin and moments;**
  - **Hubbard U:** D15's gate equals the table. Ortho-atomic by default; a phonon task with +U uses atomic in every
    step (owner's decision 9). Values are keyed by code and projector, with row 11's warnings following the projector
    used, and a note for an element with no usable U next to O or F;
  - **occupations:** metals get smearing type and width, insulators get fixed occupations;
  - **k-sampling:** QRF95's median, with the heuristic distances only where the model does not apply;
  - **convergence and mixing, and relaxation;**
  - **band path:** Setyawan–Curtarolo on the cell as given, as explicit labelled points, never re-standardised;
  - **DOS and PDOS;**
  - **phonons:** q mesh and `tr2_ph`. The polar rule gives `epsil` to every insulator, with the outcome "applied",
    "not applicable" or "not applied" (owner's decision 8);
  - **`nbnd`:** from INPUT_PW's documented rule;
  - **parallelisation:** with a cited default instead of ELPA `-ndiag`, which hung on SCARF (Inputs checked).
- **QE checks.** Cross-parameter findings, each with a code, its fields and remedies, all returned at once. Combinations
  that ph.x or pw.x do not support are refused, citing the documentation. One example is `stres_hub` with +U, which
  aborted on SCARF.
- **The method signature** (row 9, hook 1): every field, with spin-orbit off, spin axis none and dispersion none.
- **The registry's contract.** `codes.quantum_espresso` becomes protected: only `codes.registry` imports it (owner's
  decision 10, D14.2).
- **Interfaces:** `/recommendations` and `goldilocks-dft recommend`.

**E9: Magnetism** (categories 1, 2; two PRs).
- **Enumeration with spinforge** (#308's decision, D17):
  - supercells up to twice the primitive cell, with ferrimagnetic orderings listed separately;
  - each symmetry class's member chosen the same way on every platform;
  - a record per ordering: supercell matrix, label, and per site the intended sign and m0 in µB;
  - served at `/magnetic-orderings`.
- **The ranking, as advice** (D10):
  - an mMACE relaxation of m_z, in a fresh worker process per ranking;
  - one ranking at a time, with queue positions;
  - seeds made deterministic: a fixed budget of oxidation-state candidates replaces 0.4.0's 2 s timeout, and the
    record says which path ran;
  - relaxation settings as goldilocks-ml 0.4.0 documents them (step 0.05 µB, gradient tolerance 0.01, 500 steps),
    held by the golden tests;
  - relaxed moments kept, and each candidate marked "kept", "not kept" or "not checked" by owner's decision 7;
  - settings, tolerance and limits (at most 200 atoms, the memory published) in every response and in
    `/capabilities`;
  - a finished or running ranking reused for the same canonical digest, version and settings (#298);
  - its module protected, imported only by the API's rankings entry, so that no table, bundle or signature reaches it
    (owner's decision 10, D10.2);
  - "advice" on every response (D10.2).

**E10: QE tables shaped for aiida-quantumespresso** (categories 1, 2; one PR for the specs, then one per task family).
- **First PR: the recorded specs.** `tools/reference/plugin_specs/` has its own locked environment, with aiida-core and
  aiida-quantumespresso at the versions the Workbench pins.
  - It dumps to `tests/fixtures/plugin_specs/<plugin>-<version>/` the input specs of PwBaseWorkChain,
    PwRelaxWorkChain, PwBandsWorkChain, PdosWorkChain, PhBaseWorkChain, PwCalculation, PhCalculation,
    Q2rCalculation, MatdynCalculation, DosCalculation and ProjwfcCalculation, the schema of HubbardStructureData,
    and each calculation's blocked keywords.
  - goldilocks-dft itself never imports AiiDA.
- **Then one table per executable step,** in run order, each naming its parent.
  - **scf, relax, vc-relax:**
    - the parameter namelists, and the structure with its kinds;
    - pseudopotentials by kind, with family, file and the manifest's sha256;
    - the k-point mesh and offset;
    - `settings`, with the CMDLINE parallelisation;
    - `metadata.options`, from the per-step estimate;
    - `CONTROL.max_seconds = floor(0.95 × max_wallclock_seconds)`, PwBaseWorkChain's own factor (#24, item 1);
    - work-chain inputs that change results, such as the final SCF after a relaxation.
  - **bands:** explicit labelled k-points.
  - **DOS and PDOS:** an nscf step, then dos.x and projwfc.x. The dos.x step gets its own task count, since dos.x
    failed on 64 tasks on SCARF.
  - **phonons:** ph.x (INPUTPH with `epsil` and `tr2_ph`, and the q mesh), q2r.x (`zasr`), and matdyn.x (`asr` and
    the q path).
  - **+U:** data shaped like HubbardStructureData: the projector, the manifold per site, and U in eV.
  - **magnetic orderings:**
    - kinds split by spin;
    - `starting_magnetization = m0 / z_valence` per kind, with the valence used recorded;
    - µB and sign per site, and `nspin` 2;
    - `report` left unset or set above 0 (#24, item 2).
- **Keywords are checked against the QE version.** A request may name it, and a key the version does not know is a
  finding. For example, the HUBBARD card needs QE 7.1 or later.
- **Plumbing keys.** Each process's list is published in `/capabilities`.
- **Endpoints.** `/tables`, the pseudopotential manifest, and the file endpoints. The native QE text for the bundle is
  rendered from the same tables.

**E11: Resources, bundle, `submit.sh`** (categories 2, 3).
- **Resources.**
  - Memory per process, from QE's documented memory estimate, checked against SCARF's measured use (the earlier
    estimates were 7 to 12 times too low).
  - Wall time per step, by the model in "Spec items resolved here".
  - Nodes and tasks per step, on the SCARF profile or on limits given in the request.
  - The job's wall time is the sum of its steps', and a sum above the partition's limit is a finding.
- **The bundle** (D11), as deterministic ZIP bytes:
  - input files rendered from the tables, the pseudopotential files, and `submit.sh`;
  - a manifest with `schema: goldilocks-dft.bundle` and `schema_version: 1`, which records:
    - the package and rule-set versions, and the request and canonical digests;
    - the records and the method signature;
    - for each step: the executable, arguments, inputs and outputs (A-2), `max_seconds` and dependencies;
    - for each file: role, sha256 and size;
    - the job record, with `walltime_basis_s`;
    - citations and licences.
- **`submit.sh`.**
  - `#SBATCH` lines from the job record, and modules from the SCARF profile.
  - One `srun` per step, then a completion check after each step. A step counts as complete only when its own outputs
    show convergence, because a non-converged SCF printed "JOB DONE" on SCARF.
  - Every free-text field (account, job name, module names, file names) is checked against `[A-Za-z0-9_./=:,-]`, Ada's
    set, and refused otherwise (D19.2).
- **Endpoints:** `/bundles` and `goldilocks-dft bundle -o`.

### Phase 3: release 0.1.0

**R0: Release candidate** (categories 1, 2, 3).
- **The "prepare release" PR:**
  - version 0.1.0, a changelog, and usage in the README;
  - `release.yml`: on a `v*` tag pushed by the owner, it checks that the tag matches the version, runs the check,
    builds the wheel and sdist, publishes by PyPI trusted publishing under the `pypi` environment, and attaches the
    release lock as `pylock.toml`;
  - `tests/baselines/0.1.0/`: tables and records for the reference requests, which are goldilocks-dft's own baselines
    from then on (D4.5).
- **The large SCARF validation** (owner's decision 6), before the tag:
  - **The set.** About 80 public structures from MC3D, MC2D and Materials Project, chosen to cover:
    - every task: scf, relax, vc-relax, bands, DOS/PDOS and the phonon chain;
    - metals and insulators, and polar insulators (LO-TO);
    - magnetic orderings (FM, AFM, FiM, with per-site moments printed);
    - +U, including a phonon task with +U on atomic projectors;
    - lanthanides and actinides;
    - 2D systems with vacuum;
    - both pseudopotential families.

    `tools/scarf/` holds the set, with IDs and licences, and its scripts.
  - **How it runs.**
    - Claude stages the bundles under `/work4/scd/scarf1418/goldilocks-dft-<date>/`.
    - Claude asks the owner before submitting.
    - Each `submit.sh` is submitted unchanged from a login shell; faulty nodes found on the way are excluded.
    - Claude collects the outputs and checks each job against what its bundle expects: converged, every step
      complete, ordering kept, LO-TO applied, memory within the estimate, wall time within the basis.
  - **Results** go in the release PR. A failure caused by a rule goes back to E8 to E11 before the tag. The measured
    run times calibrate the wall-time model.
- **The Workbench's dry-run round trip.** Its session runs it against a wheel built from the candidate commit, which
  is not published. Its findings are fixed.
- **Outside this repository.**
  - The owner registers the PyPI publisher, and decides which repository releases (D5).
  - Claude opens the ddmms/goldilocks `ops/rollback.md` entry: yank 0.1.0 on PyPI, and the Workbench pins back to
    goldilocks-core 0.3.3 in its own repository. The owner rehearses it (v4-process D24).

**R1: Release** (owner). The owner tags and publishes 0.1.0 (v4-process D5, D6, D24) and tells the Workbench, whose
pin-move PR follows in its own repository (D9.2). Ada moves with it.

### Phase 4: after 0.1.0

**0.2.0, before M16.**
- Row 20: the spin space group in each ordering record, from spinforge and spinspg.
- The rest of row 4, and hook 2: each ordering's cell and supercell matrix mapped onto the parent, and the same
  settings for every ordering of a material.
- Row 10 as a per-code contract in µB.
- Fixes found by the Workbench's M9. Changing a rule's value or source still needs a workbench D16 study (D15.2).
- 0.2.0's last PR is this plan's last implementation PR.

**VASP (before M21), CP2K (M22), CASTEP (M23).** Each opens with its own change record here (D14.3), with its rows:
VASP 9–15 and 18; CP2K 12, 16 and 18; CASTEP 12, 17 and 18, plus 14 if its phonons are built. Each builds on E1's code
registry and E10's table shapes.

**What 0.1.0 delivers**

| Row or item | Step | Release |
|---|---|---|
| 1 (capabilities; D26 note; QE manifests with sha256; per-job estimate; all errors; orderings; ranking as advice; bundle) | E1, E3, E4a, E9, E11 | 0.1.0 |
| 2 | E10 | 0.1.0 |
| 3 | E5 | 0.1.0 (owner's decision 4) |
| 4 (spinforge, per-site spins) | E9 | 0.1.0; the cell mapping in 0.2.0 |
| 5, 8 | E1 | 0.1.0 |
| 6, 7 | E1, E8 | 0.1.0 |
| 9 | E8 | 0.1.0 |
| 10 (µB per site, QE conversion) | E9, E10 | QE part in 0.1.0; the per-code contract in 0.2.0 |
| 11 (U by code and projector; QE warning) | E4c, E8, E10 | 0.1.0 |
| 15 (QE polar rule) | E8 | 0.1.0 |
| 19 | E1 | 0.1.0 (owner's decision 4) |
| 20 | — | 0.2.0 |
| 21 | R1 | 0.1.0 |
| #24 (per-step `max_seconds`; `report`) | E10, E11 | 0.1.0 |
| A-1, A-2, A-3 | E11, E4e | 0.1.0 |
| 12–14, 16–18 | per-code records | before M21–M23 |
| 22, 23 | — | later (D16) |

## Risks

| # | Risk | Where | Mitigation |
|---|---|---|---|
| 1 | **Golden predictions not reproduced:** library versions, platform floats, CGCNN's 12-neighbour tie-breaks and SOAP noise (stfc/goldilocks-ml#114); and pymatgen-core differs from the reference (owner's decision 5) | E6, E7 | same libraries and versions as the reference apart from pymatgen-core; canonical inputs given to both; intermediates recorded so a difference can be localised; goldens per platform; `EXCEPTIONS.md` entries only with the owner's approval; if it cannot be reproduced, D4's Revisit-if goes to the owner |
| 2 | **spinforge and the reference pins cannot resolve together** | PR 2 | checked in PR 2 before any engine code; stop and ask |
| 3 | **The rewrite misses M9** (D4, Known costs) | all | order by M9's needs; gates; small PRs; D9's Revisit-if goes to the owner, who decides on the interim route |
| 4 | **A wrong first rule gets frozen by D15.2** once 0.1.0 is out | E8, R0 | sources audit with the owner's values; the owner reads category 1; the large SCARF validation; the Workbench's round trip before release; bug fix and rule change told apart ("Spec items resolved here") |
| 5 | **Contract churn with the Workbench** (D8, Known costs) | A1, E3–E11 | A1 reviewed early by the Workbench's session; OpenAPI drift check; coverage test |
| 6 | **Incomplete tables fail the Workbench's round trip** (row 2) | E10 | recorded plugin specs; completeness tests; the plumbing list reviewed; round trip on a candidate wheel |
| 7 | **PSDI unreachable**: first install and CI fail (D18, Known costs) | E5, CI | CI cache keyed by sha256; resumable downloads; `install_failed` with its cause; D18's Revisit-if |
| 8 | **Security**: unpickling, the token, DNS rebinding, injection through `submit.sh` | E3, E5, E7, E11 | sha256 before every unpickle; token never on argv; Host and Origin checks; allow-list; security tests |
| 9 | **Install size and platforms**: plain pip on Linux pulls CUDA torch, about 2.95 GB; aarch64 has no wheels | PR 2, R0 | CPU index in the lock; release lock published; unsupported platforms named in the README |
| 10 | **QE's GPL source behind memory, `nbnd` and FFT logic**: porting it could bring GPL terms in | E8, E11 | write from QE's documentation (INPUT_PW, user guide) and published formulas; anything only known from source goes to the owner first |
| 11 | **Licences**: CC BY 4.0 attribution for models and data; pseudopotential licences | E4, E9 | data provenance check; `NOTICE`; spinforge is BSD-3-Clause on PyPI |
| 12 | **mMACE memory**: 4.3 GB at 128 atoms and 6.3 GB at 200, on users' machines and CI runners | E7, E9, CI | 200-atom limit published; one ranking at a time; worker processes; small golden magnetic structures |
| 13 | **Byte determinism across platforms**: a median near a mesh boundary flips a mesh | E7, E10, E11 | canonical JSON with fixed float formatting; committed digests compared on Linux and macOS; any flip reported |
| 14 | **SCARF unavailable or changed**: down on 2026-11-30; faulty nodes; ELPA and dos.x failures | E4e, R0 | E4e and R0 wait for SCARF, while other steps go on; past failures turned into rules and checks (E8, E10, E11); each submission confirmed with the owner |
| 15 | **Inconsistent projectors within a study** (owner's decision 9) | E8, E10 | the switch to atomic shown on the card and in the record; row 11's warnings follow the projector used |
| 16 | **The module contract is wrong for code not yet written**, or an import escapes it | PR 2, E1–E11 | coarse layers, made finer in this plan as the code arrives; each `ignore_imports` entry states its reason; dynamic imports fail `import_boundary.py` |

The riskiest steps are E7 (reproducing the golden ML predictions, with pymatgen-core differing) and E10 (the hand-over
to aiida-quantumespresso). The security of `submit.sh` in E11 comes next.

## Proof

**The check.** `bash tools/check.sh` ends with `check: all passed` (exit 0) or `check: FAILED` (exit 1). It calls no
model. It runs, in order:
1. the records lint and its fixtures, and the tests of the checks;
2. English only, and Markdown links;
3. `uv lock --check` and `uv sync --locked`;
4. ruff, ruff format, and strict mypy;
5. `weights.py`, which fetches the three records once into `~/.cache/goldilocks-dft`, verified by sha256;
6. `pytest -m "not live"`: unit, contract, physics, golden, plugin shapes, determinism and security;
7. `import_boundary.py`, `lint-imports`, `no_shell.py`, `openapi_sync.py` and `data_provenance.py`.

CI runs it on `ubuntu-latest` and `macos-latest`. Only the Linux run gates a merge; a PR whose proof names macOS shows a
passing macOS run of its latest commit (owner's decision 11). Tests marked `live` never run in CI; the SCARF validation
and the Workbench's round trip are recorded in the release PR. A healthy run ends with `check: all passed` after a line
for each step above, in the format of the Workbench's `AGENTS.md`.

| Test | Decision or row | A pass | Step |
|---|---|---|---|
| Rule provenance | D15.1, D4.2, owner's decision 2 | every rule has an ID, a version, a class and a source with locator, or the owner's dated value; each default equals the value parsed from its recorded excerpt; a rule with no source fails | E1, E8 |
| Catalogue completeness | rows 1, 7 | every setting the engine reads appears once, with type, unit, range or enum, default, layout, class and accuracy direction | E1 |
| All errors at once | row 1 | 3 unknown keys, 2 wrong types and 1 value out of range give one 422 with 6 errors; each unknown key has its closest key | E1, E3 |
| D26 note | row 1, workbench D26 | a human `ecutwfc` below the recommendation: 200, the value stands, the warning names source and rule, and the displaced value and a new estimate come back; a wrong type gives 422 | E1, E8 |
| LLM channel | rows 5, 8 | every setting accepts `llm` or gives the reason why not; an LLM value without a reason is refused; the source order holds | E1 |
| Total charge | row 19 | `total_charge`, `tot_charge` and `nelec` give 422 `reserved_setting`; no table contains `tot_charge` | E1, E10 |
| Method signature | row 9, hook 1 | every output carries every field, including spin-orbit off, spin axis none, dispersion none, the rule-set version and the pseudopotential sha256s | E8 |
| Determinism | approval by digest | the same request twice, in two processes, on Linux and macOS, gives byte-identical tables and bundle ZIPs whose digests match the committed ones | E10, E11 |
| Canonical invariance | D4.4, owner's decision 3 | permutations, translations, rotations and 1e-16 noise give the same canonical form and the same predictions; reversing SrTiO3's sites leaves is_metal unchanged | E2, E7 |
| Golden ML | D4.4, D12.2, owner's decision 5 | within the stated tolerances on each platform, for every structure and model, except the entries in `EXCEPTIONS.md`, each approved by the owner; any other mismatch fails the check | E7, E9 |
| Weights verified | D18 | a corrupted file is refused before unpickling (a planted pickle is never loaded); the registry's sha256 equals the record's own `model.json` | E4b, E5 |
| Installing state | D12.3, D18.3, row 3 | during a download `/ready` gives 503 `installing` with bytes per asset; an ML request gets `installing`, never a heuristic value; a bad checksum gives `install_failed`; once verified, 200 | E5 |
| Plugin-shape completeness | row 2 | every table validates against the recorded aiida-quantumespresso specs without importing AiiDA; every dft value is present; no key falls outside dft's values and the plumbing list; pseudopotentials match the manifest's sha256 | E10 |
| Bands, DOS, PDOS, phonons | row 2 | the ph.x, q2r.x, matdyn.x, dos.x and projwfc.x namelists validate against the specs and the QE version's keywords; the band path is explicit, labelled and in the cell as given, with the site order unchanged | E10 |
| +U | rows 2, 11; D15; owner's decision 9 | HubbardStructureData shape; every U cites its source; ortho-atomic by default; a phonon task with +U uses atomic in every step, and the switch shows; warnings follow the projector used; the note appears for an element with no usable U next to O or F | E4c, E8, E10 |
| Orderings in tables | rows 4, 10; #24 item 2 | kinds split by spin; `starting_magnetization = m0 / z_valence`, with the valence recorded; µB and sign per site; `nspin` 2; `report` unset or above 0, never 0 | E9, E10 |
| Two wall-time shapes | #24 item 1 | in every pw.x and ph.x step `max_seconds = floor(0.95 × max_wallclock_seconds)`; the job's wall time is the sum of its steps'; the bundle records the basis | E10, E11 |
| Polar rule | row 15, owner's decision 8 | an insulator gets `epsil` true and "applied"; a metal gets "not applicable"; a route without NAC gets "not applied" | E8 |
| Bundle | D11, A-1, A-2 | every file's sha256 matches; each step names its executable, arguments, inputs and outputs; the ZIP is deterministic; a step counts as complete only on converged outputs | E11 |
| Allow-list | D19.2 | an account containing `;`, `\|`, `$`, a backtick, a space, a newline, parentheses or quotes is refused before writing; the allowed set equals Ada's | E11 |
| Token and localhost | D19.1 | binds to 127.0.0.1 by default; no token or a wrong one gives 401; a foreign Host or Origin is refused; the token is never in argv or logs; the token file has mode 0600 | E3 |
| Ranking | D10, owner's decision 7 | marked "advice"; an AFM ordering relaxing to FM is "not kept"; a collapsed site makes it "not kept"; a global flip is still "kept"; zero-seed sites are skipped; a non-converged candidate is "not checked" and not ranked; settings and tolerance are in the response; more than 200 atoms is refused, naming the limit; a repeated request returns the same job | E9 |
| OpenAPI | D8.2 | the served and the generated document equal the committed one; the coverage test finds every row item | A1, E3 |
| Data provenance | D4.3 | every table has a `PROVENANCE.json`; each rebuild script reproduces its committed table byte for byte from cached sources | E4 |
| SCARF profile | A-3, D11.2 | every partition, limit and module cites the dated query transcript or a documentation URL | E4e |
| Import boundary | the Workbench plan's owner's decision 5; D4 | no `aiida`, `goldilocks_core` or `goldilocks_ml` import, and no dynamic import in the package; a planted import fails | PR 2 |
| Module contract | owner's decision 10; D10.2; D14.2 | no layer imports one above it; no cycle between subpackages; private modules stay inside their package; only `codes.registry` imports `codes.quantum_espresso`, and only the API's rankings entry imports the ranking; a planted violation of each fails | PR 2, E8, E9 |
| **Live: SCARF validation** | D11, row 2, owner's decision 6 | about 80 structures across every task run from goldilocks-dft bundles: converged; every step complete; orderings kept; LO-TO applied where expected; memory within the estimate; wall time within the basis. Failures traced to rules are fixed before the tag | R0 |
| **Live: the Workbench's round trip** | row 2 | the Workbench's dry run passes in its CI against the candidate wheel | R0 |

## Spec items resolved here

| Item | Resolution | Owner to confirm? |
|---|---|---|
| #309 (D17) | QRF95's median; the quantiles shown as uncalibrated evidence; no correction | decided (owner's decision 1) |
| Defaults with no source | sources audit; the owner's dated values where no source exists | decided (owner's decision 2) |
| Canonical form (D4.4) | `canonical/1` as in E2, for features and digests; tables keep the request's order and cell, with a site map | decided (owner's decision 3); the use for digests and tables is Claude's proposal |
| Rows 3 and 19 | in 0.1.0 | decided (owner's decision 4) |
| Reference environment (D4.4) | goldilocks-core 0.3.3's lock with goldilocks-ml 0.4.0; dft pins the same versions apart from pymatgen-core; exceptions in `EXCEPTIONS.md` | decided (owner's decision 5) |
| Golden tolerances (D4.4) | QRF95 median relative 1e-6, same mesh; is_metal score 1e-5, same label; is_magnetic score 1e-5, no flips; relaxed moments 1e-3 µB, energies 1e-4 eV; Linux references from a native x86_64 runner, run by hand (Claude's proposal) | yes (category 1) |
| SCARF validation and queries | Claude, over `ssh scarf`; about 80 structures; each submission confirmed | decided (owner's decision 6) |
| Ranking tolerance (D10.5) | the Workbench's D52 rule, as in owner's decision 7 | decided |
| QE polar rule (row 15) | `epsil` for every insulator; no \|Z*\| threshold for QE | decided (owner's decision 8) |
| QE Hubbard projectors | ortho-atomic; atomic for phonon tasks with +U | decided (owner's decision 9) |
| Module boundaries | five layers and two protected modules, enforced by import-linter | decided (owner's decision 10) |
| CI on macOS | runs on every PR, does not gate; the owner checks it where a proof names macOS | decided (owner's decision 11) |
| PR size (D4.5) | small PRs of under about 800 changed lines per heading | no (D4.5) |
| API shape (D8) | as in A1; no version prefix; `/recommendations` returns 200 `blocked`, `/tables` and `/bundles` return 422 `blocked`; `view=summary` for the Workbench's 1,200-token cap (Claude's proposal) | yes (with the Workbench) |
| Setting classes (row 7) | `physics`, `numerical_stability`, `resources`, `output` (Claude's proposal) | yes |
| Table completeness | tables carry every input that changes results, apart from the plumbing list and the Workbench's orchestration (monitors, `handler_overrides`, `max_iterations`, caching); the Workbench builds builders without protocol defaults (Claude's proposal) | yes (with the Workbench) |
| Table granularity | one table per executable step, in run order | no |
| Wall time | the same `max_seconds` per step in tables and bundle, at 0.95 × the step's wall time; the job's wall time is the sum; Ada asks for a new bundle when its approved `--time` is below the basis (Claude's proposal; for the Workbench) | yes (with Ada) |
| Wall-time estimate | a per-step cost model calibrated on the SCARF validation's measured runs, recorded in the profile; elsewhere the given limit, marked `not_estimated` (Claude's proposal; resource estimates may be calibrated on past runs, workbench D22 amended) | yes |
| Convergence scans (M9, task 1) | the Workbench sends each scan point as a human value; 0.1.0 adds no scan endpoint (Claude's proposal) | yes (with the Workbench) |
| Where pseudopotentials come from | the original release archives, not core's PSDI mirror (D4.3; D18 covers only model weights) | no |
| Bundle manifest | `goldilocks-dft.bundle`, schema 1, as in E11 | no (Ada reviews it in A1) |
| Allow-list (D19.2) | `[A-Za-z0-9_./=:,-]`, Ada's set | no |
| Token (D19.1) | passed or read, never on argv; required on every route | no |
| CLI exit codes (#300) | 0 ok, 1 internal, 2 invalid input, 3 blocked, 4 installing, 5 install failed | no |
| Release mechanics | exact pins in the wheel; `pylock.toml` attached; candidate tested as an unpublished wheel; which repository releases is the owner's call (D5), before R1 | yes |
| D15.2 after release | a fix that makes code match its recorded rule and source is a bug fix (category 1); a change to a rule's value or source needs a workbench D16 study (Claude's proposal) | yes |
| Mutation testing | not in the first version's check | no |
