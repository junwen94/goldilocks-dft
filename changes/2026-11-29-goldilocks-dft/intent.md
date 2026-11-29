# Intent: goldilocks-dft, the successor of goldilocks-core
Superseded by changes/2026-11-29-goldilocks-dft/spec.md

Author: Junwen Yin (owner), written down with Claude. Size: large (D8). Status: draft.
Date: 2026-11-29.
Source: none (D13).

References. The header's D8 and D13, and every "v4-process D*n*", are decisions of the V4 process (ddmms/goldilocks,
`changes/2026-11-24-v4-process/spec.md`). "Workbench D*n*" is a decision of junwen94/goldilocks-workbench
`changes/2026-11-25-workbench/spec.md`, "ada D*n*" one of its `changes/2026-11-26-ada/spec.md`, and "the Workbench
plan" is its `changes/2026-11-25-workbench/plan.md`. "Row *n*" is a row of that plan's section "goldilocks-dft
dependencies", and "A-*n*" a row of the ada plan's. Files are cited at junwen94/goldilocks-workbench main `f8e0edc`,
junwen94/goldilocks-core main `a6d4c19`, stfc/goldilocks-ml main `057748b` and ddmms/goldilocks main `c76f5e0`,
unless another commit is named.

## In the owner's words

> "We are starting goldilocks-dft. First look at the plan documents of
> https://github.com/junwen94/goldilocks-workbench, then we begin."

(Translated from Chinese by Claude. 2026-11-29.)

Claude summarised those documents, then asked three questions, each with options that Claude laid out. The owner
answered (2026-11-29):

- **Where this change's records live:** in this repository, under `changes/`, with goldilocks-core and
  goldilocks-ml frozen: read as sources, not edited.
  - Claude recommended this option, and its text carried Claude's reasons (see "Where these records live").
  - The other options were ddmms/goldilocks, as workbench D18.5 says, or a cross-repository record there with this
    repository's own records beside it.
  - The owner gave no further reason.
- **Size:** large. No reason recorded.
- **The copyright holder in `LICENSE`:** UKRI Science and Technology Facilities Council. No reason recorded.

After reviewers pointed out that workbench D22 places goldilocks-dft's part of the four codes in ddmms/goldilocks
too, Claude asked two more questions. The owner answered (2026-11-29):

- **D22's placement clause is overturned too,** as Claude recommended. Claude's reason, given with the option:
  otherwise D22 would still send that work to ddmms/goldilocks, and two accepted decisions would contradict each
  other.
- **The Workbench's own session records the overturning in the Workbench plan,** under the Workbench's process.
  Claude opens only the `ROADMAP.md` change in ddmms/goldilocks. No reason recorded.

The owner has already said more about goldilocks-dft. The Workbench's accepted records hold it (the quotes are
translated from Chinese by Claude there):

- **The rename, the GUI and the ML code** (workbench D18, 2026-11-25; owner's calls):
  - goldilocks-core is renamed goldilocks-dft, in the new repository ddmms/goldilocks-dft (fork
    junwen94/goldilocks-dft).
  - It keeps its own browser GUI inside its package. The owner asked, "can't the frontend be included in
    goldilocks-core?", and D18 answers that it already is.
  - goldilocks-ml is no longer a separate dependency: its ML code moves into goldilocks-dft.
- **Where parameters come from** (workbench D22, 2026-11-25): "The model can recommend parameters to goldilocks-dft,
  and even set them, for example the pseudo or the xc. This is also something we have to deliver in the new
  goldilocks-dft: four sources, ml, heuristic, human, llm."
  - The owner chose VASP, CP2K and CASTEP, besides Quantum ESPRESSO, all for the first version, rather than adding
    them one at a time as Claude had suggested.
  - On a value that a calculation computes for the material: "A computed U is not a fifth source; it counts as
    human."
- **Only settings goldilocks-dft knows** (workbench D37, 2026-11-25): no input setting that goldilocks-dft does not
  know enters an input, and a new setting is added to goldilocks-dft first.
  - On MLIP: "MLIP is managed by the Workbench" and "MLIP settings do not go through dft [goldilocks-dft]."
  - On molecular dynamics: "Molecular dynamics comes in two cases: ab initio molecular dynamics, which belongs to
    dft [goldilocks-dft], and MLIP, which belongs to MLIP." MLIP molecular dynamics belongs to the Workbench's MLIP
    tools.
- **The division of labour** (the Workbench plan, owner's decision 5): "goldilocks-dft generates parameters; it
  does not execute, so it does not need aiida-phonopy; only the agent needs the AiiDA plugins", and "put the
  translation layer into dft".
- **Magnetic orderings** (workbench D15, amended): the owner pointed to the decision already taken for
  goldilocks-core, "Didn't we discuss this in the latest issue? Use spinforge." That decision
  (junwen94/goldilocks-core#308, 2026-11-24) enumerates orderings with spinforge instead of enumlib, in supercells
  up to twice the primitive cell, with ferrimagnetic orderings listed separately. That the enumeration lives in
  goldilocks-dft is Claude's reading of D18, recorded in D15.

## Problem

Checked on 2026-11-29, unless another date is given.

- **goldilocks-dft has no code yet.**
  - ddmms/goldilocks-dft (public, created 2026-11-25) and its fork junwen94/goldilocks-dft hold one commit,
    `54f461b` "Initial commit", with a one-line `README.md` and a BSD-3-Clause `LICENSE`. Neither has a ruleset.
  - The `LICENSE` names "data-driven materials and molecular science", the display name of the `ddmms`
    organisation. goldilocks-core, goldilocks-ml and the Workbench name "UKRI Science and Technology Facilities
    Council".
- **The Workbench waits on it.**
  - The Workbench reaches goldilocks-dft over HTTP only and never imports it (its `AGENTS.md`, rule 7;
    `tools/checks/import_boundary.py:33-36`).
  - Its plan lists what it needs, in the order it needs it, in "goldilocks-dft dependencies": 23 rows. Rows 1 to
    21 name the milestones that wait, and 13 rows say what happens if they are late (Workbench plan:821-852).
  - The ada plan adds A-1 to A-3: keep the bundle layout, name each step's executable and outputs in the manifest,
    and keep a SCARF profile current (`changes/2026-11-26-ada/plan.md:297-303`).
  - The Workbench plan pins goldilocks-core 0.3.3 until goldilocks-dft is released: "0.3.3, then goldilocks-dft"
    (Workbench plan:788). Its goldilocks-dft client, the pin and the recorded fixtures arrive with M3 (Workbench
    plan:479-491).
- **When it is needed.**
  - The Workbench has merged its Phase 0 and spikes S1 to S9. On 2026-11-29 it merged M1's first three PRs
    (junwen94/goldilocks-workbench#28 to #30).
  - M1 to M4 need only that the 0.3.x shapes stay the same (row 1).
  - The first hard blocker is row 2, at M9: Quantum ESPRESSO parameter tables shaped for aiida-quantumespresso.
    Spike S3 found that the interim route, aiida-quantumespresso's own parser reading goldilocks-core's native
    input, loses the Hubbard U and cannot read band paths or any input of ph.x, q2r.x, matdyn.x, dos.x or bands.x
    (`changes/2026-11-25-workbench/spikes/S3-submission-key.md:142-155, 283-291`).
  - Row 4 (magnetic orderings with per-site spins) blocks M16. Rows 9 to 18 block M21 to M23, code by code
    (Workbench plan:830, 835-844).
- **goldilocks-core is the starting point, and it can no longer be released.**
  - It supports Quantum ESPRESSO only and writes native input text only. At `a6d4c19` it has 131 source files with
    30,445 lines of Python, and 47,886 lines of tests.
  - It resolves each setting from four sources, human > ml > llm > heuristic (`src/goldilocks_core/resolution.py`).
    But no request can fill the llm tier (junwen94/goldilocks-core#258, open), its provenance has no rule ID or
    version, and its results carry no method signature.
  - Its release workflow runs only in `stfc/goldilocks-core` (`.github/workflows/release.yml:27,116`). The `stfc`
    repositories will no longer be used, and they are not edited (v4-process, premise change of 2026-11-25, and
    D13). So 0.3.3 is in practice goldilocks-core's last release, and anything the Workbench needs beyond it has to
    ship as goldilocks-dft.
  - Row 21 places "the rename, the ML merge, a PyPI package" at M20, with "keep the goldilocks-core pin" if late.
    Rows 5 and 6 are needed at M6, and row 2 at M9.
  - junwen94/goldilocks-core main (`a6d4c19`) is 0.3.3 plus five unreleased commits.
- **goldilocks-ml.**
  - stfc/goldilocks-ml main (`057748b`) is 0.4.0 plus one fix. Its package has 47 Python files with 9,235 lines,
    and its tests have 19 files with 6,953 lines. The package holds:
    - five predictors: k-point distance, k-point index, a dense-mesh screen, is_metal and is_magnetic;
    - the mMACE moment tools that goldilocks-core uses to rank magnetic orderings;
    - trainers, and a tool that publishes the models.
  - The weights of its five published models are not in the package. They are downloaded from five public PSDI
    records (CC BY 4.0) and pinned by sha256. The dense-mesh screen, which goldilocks-core does not read, has no
    public record yet: its PSDI draft was awaiting review.
  - goldilocks-core pins `goldilocks-ml==0.4.0` and imports it in 3 files, with 7 import statements. Workbench
    D18.4 says 8 of core's source files import it; besides the 3, 6 Python files and
    `src/goldilocks_core/ml/registry.toml` mention it only in comments or docstrings.
  - Its predictors import their trainers when they load
    (`src/goldilocks_ml/models/k_points/k_distance/qrf/predictor.py:18-23`, for example).
- **Open work in goldilocks-core that the Workbench's list names.**
  - #310 (spinforge enumeration, an open PR at `9dd443fd`) publishes neither per-site spins nor a spin space group
    in its ordering records (`src/goldilocks_core/service/_magnetic_orderings.py:86-106` on its branch). On its own
    it meets neither row 4 nor row 20. Its mutation-testing job took 42m44s of a 45-minute limit.
  - #258 (LLM values) is an open issue scoped to the functional and the pseudopotential table. Row 8 asks for every
    setting goldilocks-dft knows.
  - #302 to #304 (MCP) change the 0.3.x request contract: #302 removes `fetch_missing` and limits `code` to
    `"quantum_espresso"`. Row 1 asks to keep the 0.3.x API, and the Workbench does not need MCP in its first version
    (row 22).
- **Behaviour today that the Workbench's list reverses, or that a deployment would expose.**
  - A requested `nelec` is accepted and written as `tot_charge`
    (`src/goldilocks_core/advisors/electron_count.py:18-24`). Row 19 asks for the total charge to be reserved and
    refused.
  - The HTTP server has no authentication. `goldilocks serve http` listens on 127.0.0.1 by default
    (`src/goldilocks_core/server/http.py:268-278`). The published image binds 0.0.0.0 inside its container
    (`Dockerfile:94`), and is local only when published to 127.0.0.1, as its README shows.
  - A free-text `account` is written unchecked into `#SBATCH --account=` in `submit.sh`
    (`src/goldilocks_core/advisors/job_resources.py:232`; `src/goldilocks_core/submission/slurm.py:359-360`). Ada
    submits that script to SCARF with the access Ada gives the logged-in user (ada D2, D5.5).
- **Where these records were to live.**
  - Workbench D18.5 puts "the rename, the merge of goldilocks-ml and the other changes on core's side" in their own
    record in ddmms/goldilocks, under v4-process D1 (workbench spec:815-816).
  - Workbench D22 puts goldilocks-dft's part of the four codes there too (workbench spec:941-942).
  - ddmms/goldilocks `ROADMAP.md` sends goldilocks-dft's items and parts through that record (lines 7, 14, 17 and
    275).
  - That record has not been written.

## Proposed outcome

goldilocks-dft succeeds goldilocks-core in ddmms/goldilocks-dft.

- **What it does.** It is where DFT parameters and inputs come from.
  - For each calculation it recommends every setting. Each value comes from one of four sources (ML, heuristics,
    the human or the LLM) and carries that source and a reason.
  - It validates the values that people and models set.
  - It returns plain data, including parameter tables shaped for each code's AiiDA plugin.
  - It imports no AiiDA package and runs nothing (the Workbench plan, owner's decision 5).
- **Codes.** It covers Quantum ESPRESSO, VASP, CP2K and CASTEP (workbench D22).
- **ML.** goldilocks-ml's code lives in it, and goldilocks-ml is no longer a separate dependency (workbench D18.4).
- **GUI.** It keeps its own browser GUI, shipped in its package (workbench D18.2).
- **For the Workbench and Ada.** It delivers what they list (rows 1 to 21, A-1 to A-3) in the order they need it, as
  releases on PyPI that the Workbench can pin.
- **The predecessors.** goldilocks-core and goldilocks-ml stay as they are: read as sources, not edited (owner,
  2026-11-29).

## Where these records live

The owner chose this repository (2026-11-29). Claude's reasons, which came with the option the owner chose:

- **v4-process D1's own reason.** AI review compares a PR with its spec and plan, and that is simplest when the
  records and the code share a repository.
- **A public repository.** goldilocks-dft is public, so the reasons behind its physics rules can be public too.
- **Only goldilocks-dft's code changes,** since goldilocks-core and goldilocks-ml are frozen. The Workbench, which
  succeeds stfc/goldilocks-agent, keeps its records in its own repository in the same way.

Claude's reading of v4-process D1, added after the choice. D1 asks whether a change touches several repositories.
With goldilocks-core and goldilocks-ml frozen, this change touches only goldilocks-dft. The edits it causes
elsewhere are separate changes, each made in its own repository under that repository's rules:

- the Workbench plan's owner's decision that records the overturning (below);
- `ROADMAP.md` and `ops/rollback.md`, living files in ddmms/goldilocks;
- the Workbench's goldilocks-dft client, pin and fixtures, under the Workbench plan (M3, M20).

The Workbench intent sent any change to goldilocks-core to "its own cross-repository record in `ddmms/goldilocks`
(D1)" (workbench intent.md:103-104). With goldilocks-core frozen, no such change is made.

**What this overturns.**

- Workbench D18.5's placement: the changes "get their own record in `ddmms/goldilocks`" (workbench spec:815-816).
- Workbench D22's clause "This goes into the cross-repository record that D18 calls for, in `ddmms/goldilocks`"
  (workbench spec:941-942). The owner confirmed this on 2026-11-29 (see "In the owner's words").

**What still holds,** and on whose reason:

- D18.1, D18.2 and D18.4 still hold, on the owner's calls (no reason recorded). With goldilocks-core and
  goldilocks-ml frozen and still published, goldilocks-dft is a new package beside goldilocks-core, and
  goldilocks-ml's code is carried in rather than moved.
- D18.3 still holds, on its recorded reason: it answers the owner's question, since core's package already ships
  the GUI. The component-library build can be dropped in goldilocks-dft; goldilocks-core keeps it.
- D22, apart from its placement clause, still holds, on the owner's choice and words.
- D37's known cost still holds, on the owner's call (no reason recorded). Its "D18's cross-repository record" now
  means these records.
- D52's known cost (moment units for each code) and D53's Born-charge settings, both marked "D18's record", still
  hold, on Claude's proposals that the owner chose. They now point here.
- The Concern "Name clash (resolved by D18)" is resolved in goldilocks-dft only: goldilocks-core's
  `web/package.json` keeps the name `goldilocks-workbench`.
- The Concern "What D18's cross-repository record must carry" and the Workbench plan's dependency rows become
  input to these records.
- The Workbench plan's owner's decision 23 (junwen94/goldilocks-workbench#33) gives the full check under the
  Workbench's Premises rule. It also names D15's magnetic-orderings amendment, whose spinforge decision these
  records now carry, and D16 and D44, since the parameter rules that D16's studies improve are now goldilocks-dft's.

**Where the overturning is recorded.** Recording it this way was part of the option the owner chose.

- **The Workbench plan,** as an owner's decision, in the way its owner's decision 13 overturned part of D17.6.
  The Workbench's own session makes this change (owner, 2026-11-29): owner's decision 23, open as
  junwen94/goldilocks-workbench#33.
  - That plan already carries `Supersedes: changes/2026-11-25-workbench/spec.md`, and it may change until its last
    implementation PR merges.
  - The same PR updates the plan's Supersedes paragraph, and the header of the Workbench's `AGENTS.md`.
  - It also updates the plan's lines that send goldilocks-dft's work to D18's record, or that put that record in
    ddmms/goldilocks (lines 206, 208, 704, 821 and 1005 at `f8e0edc`).
  - Claude proposes to merge it before this intent.
- **ddmms/goldilocks `ROADMAP.md`:** lines 7, 14, 17 and 275 at `c76f5e0`. The option named lines 14 and 275;
  lines 7 and 17 say the same. Claude opens this change.

## Affected

- **ddmms/goldilocks-dft and its fork:** the new home of the code, the records, the GUI and the releases.
- **goldilocks-core** (stfc/goldilocks-core and the fork junwen94/goldilocks-core): the predecessor. Its code,
  tests, GUI and documentation are the starting point. It is frozen. Its open issues and PRs are carried,
  redesigned or dropped here.
- **goldilocks-ml** (stfc/goldilocks-ml): carried in, and frozen; it stays published.
- **The PSDI records** that hold goldilocks-ml's published weights.
- **goldilocks-workbench:** the consumer.
  - its goldilocks-dft client, its pin and its recorded fixtures, from M3;
  - its plan's dependency list;
  - workbench D18.5 and D22's placement clause, which its plan overturns, and the header of its `AGENTS.md`.
- **goldilocks-Ada's SCARF jobs,** which run goldilocks-dft's bundle and `submit.sh` (ada D5.5).
- **Users of goldilocks-core today:**
  - the PyPI package goldilocks-core and the image `ghcr.io/stfc/goldilocks-core`;
  - the live website, whose stfc/goldilocks-agent image keeps goldilocks-core until goldilocks-chat replaces it
    (workbench D13).
- **ddmms/goldilocks:**
  - `ROADMAP.md`;
  - `ops/rollback.md`, which gets goldilocks-dft's entry when it first deploys, its first PyPI release included
    (v4-process D24).

## Constraints

- **From the Workbench's accepted records.** These records take them as given. Overturning one needs the owner and
  a new record.
  - **Plain data.** goldilocks-dft returns plain data, imports no AiiDA package and runs nothing. Every AiiDA plugin
    and every execution lives in the Workbench (owner's decision 5).
  - **HTTP only.** The Workbench reaches it over HTTP only (Workbench `AGENTS.md`, rule 7).
  - **Four sources.** There are four sources and no fifth, and a value computed for the material counts as human.
    Statistics of past runs are not a source for physics values, though a job's resource estimate may be calibrated
    on the user's own past runs (workbench D22, amended).
  - **Every setting goes through it.** Every DFT input setting comes through goldilocks-dft's rules, and a setting
    it does not know is added here first (workbench D37). Ab initio molecular dynamics belongs here; MLIP settings
    belong to the Workbench's MLIP tools (D37, amended).
  - **Human values.** They are validated for all four codes. A value below the recommendation gets a warning that
    names the recommendation's source; the warning never blocks, and the user's value stands (workbench D26).
  - **The GUI** stays in its package (workbench D18.2). Its component-library build can be dropped (D18.3).
  - **Licensed files.** Neither the Workbench's container nor its app may ship VASP, CASTEP or VASP's POTCAR files
    (workbench spec, Concerns). Claude's reading: the same holds for goldilocks-dft's package and bundles.
- **From the owner, 2026-11-29:**
  - these records live here, which overturns workbench D18.5's placement and D22's placement clause;
  - goldilocks-core and goldilocks-ml are frozen;
  - the `LICENSE` holder is UKRI Science and Technology Facilities Council;
  - the change is large.
- **The V4 process applies.**
  - English only on GitHub (ddmms/goldilocks `AGENTS.md`).
  - Accepted records are frozen (v4-process D4).
  - Merging, releases and publishing are the owner's (v4-process D5, D6).
  - Physics values (category 1) and the HTTP contract the Workbench pins (category 2) are high-risk (v4-process
    D17).
  - Every new repository turns on secret scanning and push protection (v4-process D21).
- **Public repository.** This repository is public, so nothing private goes here: no deployment details, nothing
  of the unpublished study behind workbench D7, no reference data (v4-process D12).
- **The contract.** The Workbench plan pins goldilocks-core 0.3.3 and replays recorded fixtures from M3 (Workbench
  plan:786-788, 808). Ada's A4 will refuse a manifest `schema_version` it does not know (ada plan, risk 6). So
  contract changes are made together with the Workbench.

## Out of scope

None stated by the owner.

## Open questions

The spec takes these one at a time.

- **Moving the code.**
  - How does code move from goldilocks-core and goldilocks-ml: as carried files that cite their source commit, as
    an import of git history, or by re-implementation?
  - From which commit: PyPI 0.3.3, or goldilocks-core main `a6d4c19`, five commits later?
  - How is carried code reviewed, given that the owner reads every high-risk diff (v4-process D16, D17)?
- **Where the work happens.** Is it done in the fork, with PRs inside it, as for the Workbench? How does `main`
  reach ddmms/goldilocks-dft? This intent's PR follows the Workbench's practice.
- **Names and versions.** What are the package, import, command-line and PyPI names, and the first version number?
  How does the 0.3.x HTTP API stay compatible?
- **A release the Workbench can pin.** Which goldilocks-dft release can the Workbench pin, and from when?
  - The Workbench plan decides when it moves (Workbench plan:788; row 21).
  - goldilocks-core can no longer be released, while rows 2, 5 and 6 are needed at M6 and M9.
- **"Runs nothing".** What does it cover?
  - the mMACE ranking of magnetic orderings, an MLIP relaxation of magnetic moments that takes minutes in worker
    processes (`src/goldilocks_core/advisors/magnetic_ordering_ml.py:1-13`;
    `src/goldilocks_core/server/ranking_jobs.py:1-14`), given that D37 (amended) gives MLIP calculations to the
    Workbench;
  - writing the bundle and the `submit.sh` that Ada submits (A-1 to A-3).
- **The ML merge.**
  - Is it a base dependency or an extra?
  - Does the training code move?
  - How are the weights fetched, pinned and hosted?
  - What about the open ML questions in goldilocks-core (#309, #311)?
- **The GUI.** Does it come in the first release or later? How is it built, and what is its visual check
  (v4-process D22)?
- **The four codes.** What does each need (rows 10 to 18), and in what order inside the first version? The owner
  chose all four for the first version and rejected staging. D22 is revisited, VASP first, only if four codes delay
  the first version.
- **Changing the rules.** Workbench D44 lets goldilocks-dft's parameter rules change only through D16's rule
  studies. What does that mean for #305 (a new Hubbard U table) and for the first rules of the three new codes?
- **The first version's scope.**
  - rows 1 to 21 and A-1 to A-3;
  - rows 22 (MCP) and 23 (ab initio molecular dynamics), which the Workbench does not need in its first version;
  - what the Workbench needs that its list has no row for, such as per-step wall times
    (junwen94/goldilocks-workbench#24).
- **goldilocks-core's open work.**
  - #308 is decided: the owner chose spinforge on 2026-11-24, and workbench D15 rests on it. How is it carried: from
    #310's code, or anew?
  - Which of the other open issues and PRs are carried, redesigned or dropped?
    - junwen94/goldilocks-core: open issues #211, #220, #252, #258, #263, #297 to #301, #305, #309 and #311, and
      open PRs #302 to #304 and #310;
    - stfc/goldilocks-core: open issues #149, #225 and #226.
  - Do goldilocks-core, goldilocks-ml and their packages get a pointer to goldilocks-dft? Such a pointer would be an
    edit outside this change.
- **Ada.** What must goldilocks-dft provide if it runs in each Ada VM, and what if it runs as a service? Where it
  runs is decided in the ada plan, after spike S10 (ada plan:317).
- **Free text in `submit.sh`.** How are the free-text fields written into `submit.sh` (such as `account`) checked,
  wherever goldilocks-dft runs? What authentication would a shared service need?
- **Contract changes.** The Workbench's list implies some: A-2's manifest schema, moments in µB (row 10), and
  refusing a total charge (row 19). How is each released against the Workbench's pin?
