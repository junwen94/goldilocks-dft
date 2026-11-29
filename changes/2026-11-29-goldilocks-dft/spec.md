# Spec: goldilocks-dft, the successor of goldilocks-core

From: `intent.md` (same folder). Status: in progress; accepted when its PR merges. Decisions are made one at a time
with the owner, from 2026-11-29.

Only large changes (v4-process D8) have a spec. Each decision uses the five parts below. Where the owner gave no
reason, say so; do not supply one.

Supersedes: changes/2026-11-29-goldilocks-dft/intent.md

This spec overturns or corrects these parts of the accepted intent, each by the decision named:
- **Proposed outcome:**
  - "GUI. It keeps its own browser GUI, shipped in its package": overturned by D13.
  - "It delivers what they list (rows 1 to 21, A-1 to A-3)": row 1 now describes goldilocks-core 0.3.3, and
    goldilocks-dft meets its purpose with its new API (D8). A-1 likewise, which is Claude's reading of D8.
  - "ML. goldilocks-ml's code lives in it": its ML lives in goldilocks-dft, written anew, not as goldilocks-ml's code
    (D4).
- **Constraints:**
  - "The GUI stays in its package": overturned by D13.
  - "Every new repository turns on secret scanning and push protection": D3 departs from it for
    ddmms/goldilocks-dft.
  - "Plain data ... runs nothing. Every AiiDA plugin and every execution lives in the Workbench": overturned in part
    by D10, for a ranking given only as advice.
- **Affected:**
  - goldilocks-dft as the home of "the GUI": none (D13);
  - goldilocks-core's "code, tests, GUI and documentation are the starting point": a design reference only (D4);
  - goldilocks-ml "carried in": written anew (D4);
  - goldilocks-core's open issues and PRs "carried, redesigned or dropped": no file is carried; D17 sorts them.
- **"Where these records live", what still holds:**
  - "goldilocks-ml's code is carried in rather than moved" no longer describes how the code comes (D4);
  - workbench D18.2 no longer holds (D13);
  - the workbench D18.3 line ("can be dropped in goldilocks-dft") and the Name clash line have nothing left to act
    on, since goldilocks-dft has no `web/` (D13).

References. In this spec a bare "D*n*" is a decision of this spec.
- **Other records:**
  - "v4-process D*n*" is a decision of ddmms/goldilocks `changes/2026-11-24-v4-process/spec.md`.
  - "Workbench D*n*" is a decision of junwen94/goldilocks-workbench `changes/2026-11-25-workbench/spec.md`, and
    "ada D*n*" one of its `changes/2026-11-26-ada/spec.md`.
  - "The Workbench plan" is its `changes/2026-11-25-workbench/plan.md`. "Row *n*" is a row of that plan's section
    "goldilocks-dft dependencies", and "A-*n*" a row of the ada plan's.
- **Commits.** The Workbench is cited at `f8e0edc` unless `2d3d827` (with owner's decision 23) is named.
  junwen94/goldilocks-workbench#35 (merged 2026-11-29, `1abe961`) holds its owner's decisions 26 and 27, which
  record this spec's consequences there. Its follow-up, junwen94/goldilocks-workbench#36 (open), records D10's
  partial overturn and #24's items (owner's decisions 28 and 29).

## D1. These records live in goldilocks-dft, and goldilocks-core and goldilocks-ml are frozen (2026-11-29)

**Decision.**
1. This change's intent, spec and plan live in this repository, in `changes/2026-11-29-goldilocks-dft/`, not in
   ddmms/goldilocks.
2. goldilocks-core (stfc/goldilocks-core and the fork junwen94/goldilocks-core) and goldilocks-ml
   (stfc/goldilocks-ml) are frozen: they are read as sources and not edited.
3. The edits this causes in other repositories are separate changes, each made under its own repository's rules:
   - the Workbench plan's owner's decision 23 (junwen94/goldilocks-workbench#33), made by the Workbench's own
     session, as the owner chose;
   - `ROADMAP.md` in ddmms/goldilocks (ddmms/goldilocks#14), and later `ops/rollback.md`;
   - the Workbench's goldilocks-dft client, pin and fixtures, under the Workbench plan.

**Reason.** Owner's calls (2026-11-29), from options that Claude laid out; the owner gave no reason of their own.
- **Parts 1 and 2.** Claude proposed and recommended them as one option. Claude's reasons, given with the option:
  - v4-process D1's own reason: AI review checks a PR against its spec and plan, and that is simplest when the
    records and the code share a repository.
  - goldilocks-dft is public, so the reasons behind its physics rules can be public too.
  - With goldilocks-core and goldilocks-ml frozen, only goldilocks-dft's code changes. The Workbench, which succeeds
    stfc/goldilocks-agent, keeps its records in its own repository in the same way.
- **The second round.** After reviewers pointed out that workbench D22 also places goldilocks-dft's work in
  ddmms/goldilocks, Claude proposed overturning workbench D22's placement clause too, and the owner chose it.
  Claude's reason: otherwise two accepted decisions would contradict each other. The owner also chose that the
  Workbench's own session records the overturning; no reason recorded.
- **Part 3's framing.** That the other edits are separate changes, so that this change touches one repository, is
  Claude's reading of v4-process D1. It is written in the intent ("Where these records live").

**Rejected.**
- *ddmms/goldilocks, as workbench D18.5 says.* No accepted decision would have needed overturning. Claude's points
  against it, given with the options:
  - code in a public repository would implement records kept in a private one;
  - the review skill reads records only from the PR's own repository;
  - the plan could not be the first commit of the implementation PR;
  - in ddmms/goldilocks, `check` is a signal, not a merge block.

  The owner did not choose it; no reason recorded.
- *A cross-repository record in ddmms/goldilocks, with goldilocks-dft's own records beside it.* It fits ROADMAP.md's
  wording without overturning anything. But it makes two sets of records, and the cross-repository one would itself
  be large under v4-process D8. The owner did not choose it; no reason recorded.

**Revisit if** a change has to edit goldilocks-core or goldilocks-ml after all (for example a fix to a release that
users still run), or most of goldilocks-dft's changes turn out to need edits in other repositories. v4-process D1
then sends those records to ddmms/goldilocks.

**Overturns** workbench D18.5's placement ("they get their own record in `ddmms/goldilocks`") and workbench D22's
placement clause ("This goes into the cross-repository record that D18 calls for, in `ddmms/goldilocks`").
- **Where it is recorded.** The Workbench plan records this as owner's decision 23, with its premises checked there.
  A `Supersedes:` line cannot point across repositories, so none is written here.
- **Checks that later decisions changed.** Some of decision 23's premise checks rested on facts that later
  decisions of this spec changed:
  - "goldilocks-ml's code is carried in" (D4);
  - workbench D18.2 and risk 12 holding on goldilocks-dft's GUI (D13).

  junwen94/goldilocks-workbench#35 records those changes.

## D2. The `LICENSE` names UKRI Science and Technology Facilities Council (2026-11-29)

**Decision.** goldilocks-dft's `LICENSE` stays BSD-3-Clause, with the copyright holder "UKRI Science and Technology
Facilities Council". The first implementation PR makes the change.

**Reason.** Owner's call (2026-11-29), from two options that Claude laid out; Claude recommended this one. No reason
recorded.
- **Claude's reason, given with the option.** The files carried from goldilocks-core and goldilocks-ml would keep the
  same holder, so `NOTICE` would not have to list hundreds of carried files.
- **That reason has gone.** Since D4 no file is carried, so it no longer applies. D2 holds on the owner's call alone.

**Facts** (checked 2026-11-29):
- The `LICENSE` committed when the repository was created names "data-driven materials and molecular science", the
  display name of the `ddmms` organisation.
- goldilocks-core, goldilocks-ml and the Workbench name "UKRI Science and Technology Facilities Council". The
  Workbench's holder is its plan's owner's decision 3.

**Rejected.** *Keep the ddmms holder,* with each carried file keeping STFC's notice and being listed in `NOTICE`, with
a check, as the Workbench does for the files carried from stfc/goldilocks-agent. The owner did not choose it; no
reason recorded.

**Revisit if** STFC or the ddmms group asks for another holder, or goldilocks-dft takes in code that another holder
owns.

**Overturns** no recorded decision. The `LICENSE` committed when the repository was created named the ddmms
organisation.

## D3. Secret scanning and push protection stay off on ddmms/goldilocks-dft (2026-11-29)

**Decision.** GitHub secret scanning and push protection stay off on ddmms/goldilocks-dft. On the fork
junwen94/goldilocks-dft both are on (checked 2026-11-29).

**Reason.** Owner's call (2026-11-29). Claude had noted that both were off on ddmms/goldilocks-dft and that only the
owner could turn them on (v4-process D21). The owner answered to leave them off. No reason recorded.

**Facts** (checked 2026-11-29):
- v4-process D21 has the owner gate scan with gitleaks before every commit and push, and every command that writes
  to GitHub. It adds GitHub's secret scanning and push protection "as a server-side backstop".
- The gitleaks scans still run on the owner's machine. Only that server-side backstop is off, and only on
  ddmms/goldilocks-dft.

**Rejected.** *Turn both on,* as v4-process D21 asks of every new repository and as Claude's note suggested. The
owner did not choose it; no reason recorded.

**Revisit if** work is pushed to ddmms/goldilocks-dft directly rather than through the fork, or a secret reaches
either repository.

**Overturns**, in part, v4-process D21 (ddmms/goldilocks, `changes/2026-11-24-v4-process/spec.md`): "Every new
repository also turns on GitHub secret scanning and push protection", for ddmms/goldilocks-dft only.
- That record is frozen and lives in another repository, so the departure is recorded here.
- It also departs from the intent's constraint that repeats v4-process D21 (see Supersedes, above).

## D4. goldilocks-dft is written anew from the design; goldilocks-core and goldilocks-ml are references (2026-11-29)

**Decision.**
1. **Written anew.** goldilocks-dft's code is written anew from the design: the engine, the server, the ML inference
   and the tests. There is no GUI (D13). No file is carried from goldilocks-core or goldilocks-ml, and their git
   history is not imported.
2. **A design reference.** goldilocks-core main `a6d4c19` (0.3.3 plus five commits) is a design reference only.
   goldilocks-dft's outputs may differ from it, and each physics value is derived again from its own source.
3. **Data rebuilt from its sources.** Data is rebuilt from its original sources too, not taken from core's files:
   - pseudopotential manifests and their checksums, from the SSSP and PseudoDojo releases;
   - the ML model registry, from the PSDI records;
   - the SCARF profile, from SCARF's documentation and from dated queries of the cluster (partitions, limits,
     modules), as goldilocks-core's was verified;
   - Hubbard U tables, from their publications (D15);
   - example structures, from their databases.

   The cluster queries are Claude's reading of "original sources", added after review.
4. **Golden predictions, on canonical inputs.** The published ML models that D12 names are kept. goldilocks-dft first
   brings each structure to a canonical form, with a fixed site order and frame, and then computes its features. Its
   new inference must reproduce goldilocks-ml 0.4.0's predictions on a fixed set of structures, each given in that
   canonical form to both, within a stated floating-point tolerance. A mismatch blocks the merge.
5. **Review.** New code comes in small PRs, and the owner reads the high-risk diffs (v4-process D16, D17). CI
   compares outputs with recorded baselines.
   - Claude's reading of parts 2 and 5 together: the only baseline taken from the predecessors is part 4's golden
     predictions. Once goldilocks-dft has a release, its own recorded outputs become baselines too, so that a later
     change shows its differences. Other tests are written from the design and the sources.
   - The owner confirms this reading at gate 2.

Whether goldilocks-dft keeps goldilocks-core's 0.3.x HTTP API (row 1) is decided in D8.

**Reason.** Owner's calls (2026-11-29), from options that Claude laid out. No reason recorded.
- **Round 1.** The owner chose to write the code anew, against Claude's recommendation to carry files by script.
  The same round asked which commit to carry and how to review carried files. There the owner chose Claude's
  recommendations: core main `a6d4c19`, and "review the script, with CI re-running it".
- **Round 2.** Claude pointed out that a rewrite carries no files and has no script, and asked four more questions.
  The owner's answers are parts 2 to 5:
  - part 2: the commit as in round 1, but as a design reference only, against Claude's recommended behavioural
    baseline;
  - part 3: against Claude's recommendation to carry the data files with their provenance;
  - parts 4 and 5: Claude's recommendations.
- **Claude's reasons for parts 4 and 5,** given with those options:
  - part 4: the published models were trained on goldilocks-ml's features. Features computed by new code must match
    them, or the predictions change silently.
  - part 5: v4-process D16 and D17 make the owner read high-risk diffs.
- **The canonical form** in part 4 was the owner's choice after review (2026-11-29), Claude's recommendation.
  Claude's reason: otherwise the golden tests would force the new code to reproduce stfc/goldilocks-ml#114.

**Facts** (checked 2026-11-29):
- **Size.** goldilocks-core main `a6d4c19` has about 107,500 lines in these folders:
  - `src/`: 31,462;
  - `tests/`: 47,886;
  - `web/`: 24,127, of which 7,165 are `package-lock.json`;
  - `docs/`: 4,021.
- **History and tests.** It has 596 commits. Its CI on that commit passed 3,422 Python tests, with 69 skipped, and
  222 front-end tests.
- **After 0.3.3.** Five commits come after 0.3.3:
  - `fb6896f6`, a QE fix that writes `tstress` and `tprnfor` only in scf, relax and vc-relax;
  - user documentation;
  - three GUI changes, one of which serves embedding only.
- **Data.** core's package has four data locations:
  - `assets/pseudopotentials/registry.toml`;
  - `ml/registry.toml`;
  - `inputs/profiles/scarf.toml`, verified against live cluster queries on 2026-09-14;
  - `examples/structures/`, with three CIF files.

  Other tables, such as the Hubbard U values, sit in Python modules (`advisors/hubbard_u.py`).
- **stfc/goldilocks-ml#114** (open, not fixed in 0.4.0). QRF95's k-distance and is_metal change with site order,
  1e-16 rounding and translation. For SrTiO3, reversing the sites flips is_metal. is_metal decides between smearing
  and fixed occupations.

**Rejected.** The owner did not choose any of these; no reason recorded.
- **Carry files by script** (Claude's recommendation). A committed script would have carried files with a citation
  line and applied the rename. The carried tests would have shown that behaviour was unchanged, and review would
  have read the script while CI re-ran it.
- **Import git history.** It keeps blame. Its costs:
  - one first PR of about 120,000 lines, across every high-risk category;
  - CJK text added in four commits;
  - rewritten commits.
- **For part 2, a behavioural baseline** (Claude's recommendation). a6d4c19's outputs would have been recorded and
  reproduced, with each intended difference listed.
- **For part 3, carrying the data files with their provenance** (Claude's recommendation).
- **For part 4:**
  - carrying the inference and feature code as an exception;
  - retraining the models with the new code, which would change the predictions and need new PSDI deposits;
  - reproducing goldilocks-ml 0.4.0 on inputs as given, order dependence included, and fixing #114 later in a
    change of its own.
- **For part 5, review by CI comparison alone,** reading only the differences. It would conflict with v4-process
  D16 and D17.

**Known costs** (Claude's):
- **A later release.** The first goldilocks-dft release comes later than carrying would have allowed. Until the
  Workbench pins it, the Workbench stays on goldilocks-core 0.3.3. Rows 2 to 20 take their "If late" column, and
  M9's phonon and +U parts wait (see Concerns).
- **No continuity of outputs.** The switch from goldilocks-core 0.3.3 to goldilocks-dft is not continuous in its
  outputs. A physics value may differ, and each difference is a category-1 change. The Workbench records its
  fixtures against goldilocks-dft.
- **Canonical inputs.** For a structure that goldilocks-ml 0.4.0 received in another site order or frame,
  goldilocks-dft's prediction may differ from 0.4.0's. That is a category-1 change, and it is the point of part 4's
  canonical form.
- **Rebuilt data.** Rebuilt data may disagree with core's values; each disagreement is settled by the source.
- **New tests.** core's tests do not come along, so goldilocks-dft writes its own.
- **Tied to goldilocks-ml 0.4.0.** The golden tests tie goldilocks-dft's feature code to goldilocks-ml 0.4.0's
  behaviour on canonical inputs, for as long as the published models are used.

**Revisit if** the rewrite delays goldilocks-dft so long that the Workbench's M6 or M9 waits on it, the golden
predictions cannot be reproduced on canonical inputs, or rebuilt data cannot be reconciled with its sources.

**Overturns** no recorded decision.
- **Workbench D18.4,** in full: "goldilocks-ml is no longer a separate dependency. Its ML code moves into goldilocks-dft
  (owner, 2026-11-25). ... The MLIP module (D10) takes its ML from goldilocks-dft."
  - Its first sentence still holds, on the owner's call (no reason recorded).
  - "Its ML code moves" now holds as goldilocks-ml's ML function moving, written anew. That is Claude's reading.
  - Its last sentence, which is about the Workbench's MLIP module, is unchanged.
- **Readings that no longer hold.** Three places say goldilocks-ml's code is carried in:
  - the intent ("What still holds");
  - the Workbench plan's owner's decision 23;
  - row 21 at `2d3d827`.

  Those were Claude's readings, and they no longer describe how the code comes. junwen94/goldilocks-workbench#35
  corrected decision 23's reading (in decision 27) and row 21 ("a new package written anew").

## D5. The work happens in the fork, junwen94/goldilocks-dft (2026-11-29)

**Decision.** Branches, PRs and issues live in the fork junwen94/goldilocks-dft. How `main` reaches
ddmms/goldilocks-dft is the owner's call, as for the Workbench.

**Reason.** Proposed by Claude, chosen by the owner (2026-11-29). No reason recorded. Claude's reasons, given with
the option:
- It is how the Workbench works (the Workbench plan's header).
- Pushes go to the fork, where secret scanning and push protection are on, which fits D3.

**Rejected.** *Branches and PRs directly on ddmms/goldilocks-dft.* That would meet D3's revisit condition, since
ddmms/goldilocks-dft has no server-side scanning. The owner did not choose it; no reason recorded.

**Revisit if** others contribute to goldilocks-dft and need to open PRs against ddmms/goldilocks-dft, or the fork and
ddmms/goldilocks-dft drift apart.

**Overturns** no recorded decision.

## D6. The package is goldilocks-dft, imported as goldilocks_dft, with the command goldilocks-dft (2026-11-29)

**Decision.** The distribution is `goldilocks-dft` on PyPI, the import name is `goldilocks_dft`, and the
command-line program is `goldilocks-dft`.

**Reason.** Proposed by Claude, chosen by the owner (2026-11-29). No reason recorded. Claude's reasons, given with
the option:
- The Workbench's import check already names `goldilocks_dft`.
- A command of its own does not clash with goldilocks-core's `goldilocks`. goldilocks-core stays published, and the
  live website's image still runs it.

**Facts** (checked 2026-11-29):
- `goldilocks-dft` is not on PyPI: `https://pypi.org/pypi/goldilocks-dft/json` returns 404.
- goldilocks-core installs the command `goldilocks` (`pyproject.toml:55-56` at `a6d4c19`).
- The Workbench forbids importing `goldilocks_dft` and `goldilocks_core`, since it reaches goldilocks-dft over HTTP
  only (`tools/checks/import_boundary.py:33-36`).
- The PyPI name `goldilocks` belongs to an unrelated genomics package (samstudio8/goldilocks).

**Rejected.** *Keep the command `goldilocks`,* for goldilocks-core users' habit (`goldilocks serve http`). Two
packages installed together would then claim the same command. The owner did not choose it; no reason recorded.

**Revisit if** the PyPI name is taken before the first release, or users ask for the old command.

**Overturns** no recorded decision. The Workbench's carried starter will start `goldilocks-dft`, not `goldilocks`.

## D7. The first release is 0.1.0 (2026-11-29)

**Decision.** goldilocks-dft's first release is 0.1.0. While the version is 0.x, the API may still change; 1.0.0
comes when it is stable.

**Reason.** Proposed by Claude, chosen by the owner (2026-11-29). No reason recorded. Claude's reasons, given with
the option:
- goldilocks-dft is a new package, written anew, and its outputs do not continue goldilocks-core's (D4).
- The Workbench pins exact versions anyway.

**Rejected.** The owner did not choose these; no reason recorded.
- *0.4.0,* continuing goldilocks-core's numbers. It would suggest a continuity that D4 does not give.
- *1.0.0.* It would promise a stable API from the first release.

**Revisit if** the Workbench or other users need a promise of stability before the API has settled.

**Overturns** no recorded decision.

## D8. goldilocks-dft's HTTP API is designed anew around the Workbench's needs (2026-11-29)

**Decision.**
1. **Designed anew.** goldilocks-dft's HTTP API is designed anew for the four codes and for what the Workbench and
   Ada list (rows 1 to 21, A-1 to A-3). For example:
   - every value carries its source and reason;
   - parameter tables come shaped for each code's AiiDA plugin;
   - results carry a method signature;
   - there is an LLM channel.
2. **Published.** The API is published as an OpenAPI document, with typed errors.
3. **0.3.x not kept.** goldilocks-core's 0.3.x HTTP API is not kept.
   - The Workbench writes its goldilocks-dft client against the new API once, when it moves its pin from
     goldilocks-core 0.3.3.
   - Until then, row 1 ("keep the 0.3.x HTTP API") describes goldilocks-core 0.3.3, which is frozen and so stays as
     it is.
   - Claude's reading, not put to the owner: the bundle is part of that API (a ZIP from `/run`), so A-1 ("keep the
     bundle layout ... `goldilocks.json` schema 3") likewise describes goldilocks-core 0.3.3. goldilocks-dft's
     bundle is designed with its new API (D11). The owner confirms or corrects this at gate 2.
4. **The Workbench's side.** The Workbench's own session edits its records to match: row 1, its carried client and
   the ada plan's A-1. junwen94/goldilocks-workbench#35 does this, in its owner's decision 27.
   - Row 1 there now lists, as needs for the new API, every goldilocks-core 0.3.3 capability the Workbench uses:
     capabilities listing every known setting; human values validated and recorded with the below-recommendation
     note; QE pseudopotential manifests with a sha256 per file; a resource estimate per job; all input errors at
     once, with closest keys; orderings from the enumeration; the mMACE ranking as advice; the bundle.
   - Ada moves with the pin.

**Reason.** Proposed by Claude, chosen by the owner (2026-11-29). No reason recorded. Claude's reasons, given with
the option:
- goldilocks-core's 0.3.x API was designed for Quantum ESPRESSO and returns its native input text.
- Under D4, outputs no longer continue goldilocks-core's, so keeping 0.3.x's shapes would constrain the four codes'
  design for little gain.

**Facts** (checked 2026-11-29):
- **The endpoints.** goldilocks-core 0.3.3's endpoints are:
  - `/capabilities`, `/inspect`, `/explain`, `/run`, `/health` and `/ready`;
  - `/magnetic-orderings`, with its ranking jobs at `/magnetic-orderings/rank` (POST) and
    `/magnetic-orderings/rank/{job_id}` (GET, DELETE).

  Sources: Workbench plan:193-198; core `server/http.py:205-214` at `a6d4c19`.
- **Row 1** asks to keep the 0.3.x HTTP API, for M3 and M9 (Workbench plan:827).
- **The client.** M3 carries the predecessor's goldilocks-core client with its version gate. The carry-over list
  has it "with changes", as a "dft_client with version gate" (Workbench plan:481-482, 786).

**Rejected.** *Keep 0.3.x's endpoints and fields, and only add to them.* The Workbench's client would have kept
working at the switch, but 0.3.x's QE-centred shapes would bind the four codes' design. The owner did not choose it;
no reason recorded.

**Known costs** (Claude's):
- At the switch, the Workbench writes a new client and records its fixtures again. The switch is one step.
- Before 1.0.0, every API change is made together with the Workbench's pin (D7).

**Revisit if** the Workbench needs goldilocks-dft before the new API is ready, or the new design stalls on something
that 0.3.x already solved.

**Overturns:**
- **Here,** the intent's "Proposed outcome" for row 1, and for A-1 as Claude's reading (see Supersedes, above).
- **In the Workbench's records,** row 1's and A-1's "keep" now applies to goldilocks-core 0.3.3 only.
  junwen94/goldilocks-workbench#35 records that.

## D9. The first release, 0.1.0, is aimed at the Workbench's M9 (2026-11-29)

**Decision.**
1. **What 0.1.0 covers.** goldilocks-dft 0.1.0 is aimed at the Workbench's M9. It covers Quantum ESPRESSO through
   the new API (D8), with:
   - row 2, the parameter tables shaped for aiida-quantumespresso;
   - the other rows that M6 to M9 wait on: rows 4, 5 to 9, 11 (its warning) and 15;
   - the two items of junwen94/goldilocks-workbench#24, which the Workbench's owner's decision 23 sends to
     goldilocks-dft's records:
     - per-step wall time, so that each pw.x step's `max_seconds` fits the wall time of its own AiiDA job (spike S3);
     - QE's `report` left at its default or set above 0, so that workbench D52 can read per-site moments from
       `atomic_magnetic_moments` (spike S6a).
2. **The pin.** As the option said, the Workbench moves its pin from goldilocks-core 0.3.3 to goldilocks-dft before
   M9. When exactly is for its plan. junwen94/goldilocks-workbench#35 reads it as a PR of its own, as soon as 0.1.0
   is released. If 0.1.0 is late, the owner decides whether M9 starts on the interim route.
3. **Until then,** the Workbench's rows 2 to 20 take their "If late" column. At M6 that means:
   - row 5: the model sets no values, and the user edits values as human values;
   - row 6: the card shows `source` and `source_note`.

   Ada keeps its fallbacks until the pin moves:
   - A-1: goldilocks-core 0.3.3's bundle;
   - A-2: step names mapped to programs from `/capabilities`' task table;
   - A-3: Ada's site file, where the stricter limit wins.

   Ada moves with the Workbench's pin, since the Workbench has one pin and one client (its owner's decision 27, in
   junwen94/goldilocks-workbench#35).

**Reason.** Proposed by Claude, chosen by the owner (2026-11-29). No reason recorded.
- **Claude's reasons, given with the option:**
  - With the rewrite (D4), M9 is a realistic target.
  - Row 2 is the first hard blocker: its fallback cannot carry phonons, DOS, band paths or +U (spike S3).
  - Rows 5 and 6 have fallbacks that work.
- **#24's items** joined 0.1.0 by the owner's choice after review (2026-11-29), Claude's recommendation. Claude's
  reason: decision 23 already sends them to goldilocks-dft's records, and M9 needs both.

**Rejected.** The owner did not choose these; no reason recorded.
- *Aim at M6.* 0.1.0 would cover the engine, the API, LLM values and rule IDs by M6, and 0.2.0 would add row 2 before
  M9. It is the fastest for the Workbench and the tightest for a rewrite.
- *Keep the Workbench plan's M20.* M9's phonon and +U parts would wait until M20.
- *Wait for the Workbench to add rows for #24,* rather than taking its items into 0.1.0 now.

**Known costs** (Claude's):
- M6 to M8 run on their fallbacks: no values set by the model, plain source notes, and repairs that stop at the
  plugins' handlers.
- Until the pin moves, Ada submits goldilocks-core 0.3.3 bundles.

**Revisit if** M9 arrives before 0.1.0 is ready, or the Workbench's M6 needs values set by the model that the
fallback cannot give.

**Overturns** no recorded decision here. In the Workbench plan, row 21 now reads "M20, or earlier: open (owner's
decision 23)" (at `2d3d827`). D9 settles it: before M9. junwen94/goldilocks-workbench#35 records that.

## D10. The mMACE ranking of magnetic orderings stays in goldilocks-dft, as advice (2026-11-29)

**Decision.**
1. **It stays.** goldilocks-dft keeps ranking magnetic orderings by relaxing their magnetic moments on mMACE, written
   anew (D4).
2. **Advice only.** The ranking is advice on which orderings to compute first. It is not a calculation in a plan,
   and it enters neither AiiDA's record nor a result.
3. **Recorded as a partial overturn.** It overturns, in part, two accepted decisions, for a ranking given only as
   advice (see Overturns).
4. **Claude's reading with workbench D43 and D7.** When a Workbench plan ranks orderings as a step (workbench D7's
   step 4), that step is an MLIP calculation through aiida-mlip. goldilocks-dft's ranking can inform which orderings
   the plan includes, but it is not the plan's ranking.
   - Not yet checked: magnetic MACE has never been run through aiida-mlip.
   - The Workbench's M11 proof checks it (junwen94/goldilocks-workbench#35).
5. **Kept or not.** The ranking compares each candidate's relaxed moments with its intended ordering (the sign
   pattern), with a stated tolerance. A candidate that did not keep its ordering is marked "not kept", and it is not
   ranked as that ordering.

**Reason.** Owner's calls (2026-11-29). No reason recorded.
- **Part 1** went against Claude's recommendation (see Rejected). The option's text noted that it runs a
  calculation in goldilocks-dft, against the words of owner's decision 5.
- **Part 3.** After reviewers showed that it also overturns workbench D37 (amended), the owner chose to keep D10 and
  record it as a partial overturn of both, Claude's recommendation.
- **Part 5.** The owner chose it after the Workbench's review of its decision 28, Claude's recommendation. Claude's
  reason: workbench D52's reason, that a run can end in another ordering and its energy then belongs to a different
  one, holds for the ranking's own relaxation too.

**Facts** (checked 2026-11-29):
- **What core does.** goldilocks-core's ranking relaxes "every candidate's magnetic moments on a frozen mMACE
  potential energy surface ... and rank[s] them by energy per atom" (`advisors/magnetic_ordering_ml.py:1-13` at
  `a6d4c19`). "A ranking takes minutes and rankings run one at a time", each on a worker process of its own
  (`server/ranking_jobs.py:1-14`). It keeps each candidate's energy and status, and never compares the relaxed
  moments with the intended ordering (`advisors/magnetic_ordering_ml.py:380-395`).
- **Memory.** On Linux an mMACE worker peaked at 4.3 GB for 128 atoms and 6.3 GB for 200. goldilocks-core refuses
  structures above 200 atoms by default (core `docs/mmace-setup.md:96-100`).
- **What the Workbench's records say:**
  - owner's decision 5: "goldilocks-dft generates parameters; it does not execute ... It imports no AiiDA package
    and runs nothing. Every AiiDA plugin ... and every execution lives in this repository";
  - workbench D37 (amended): "MLIP calculations belong to the Workbench: their settings, such as a relaxation's force
    threshold and step limit, ... do not go through goldilocks-dft", with the owner's words "MLIP settings do not go
    through dft [goldilocks-dft]";
  - workbench D43: MLIP calculations run through aiida-mlip;
  - workbench D7's step 4: "Rank them with an MLIP."

**Rejected.** *Move the ranking to the Workbench* (Claude's recommendation, offered again after review).
goldilocks-dft would only enumerate orderings and give each one's settings and moments, and the ranking would be a
Workbench MLIP step through aiida-mlip. The owner did not choose it; no reason recorded.

For part 5, *rank as goldilocks-core does, without the check.* The owner did not choose it; no reason recorded.

**Known costs** (Claude's):
- **It runs a calculation.** goldilocks-dft runs an MLIP relaxation that takes minutes, with its own relaxation
  settings. Its server needs worker processes and a job queue, as core's does, and its environment needs mMACE and
  torch (D12).
- **Memory.** A ranking needs several GB, which bears on where goldilocks-dft can run (D19).
- **Shared queue.** On a shared instance, one ranking queue serves every user.
- **A new behaviour.** Part 5's check is new against goldilocks-core (category 1). Its tolerance is set in the plan and
  cites its source.

**Revisit if** the Workbench needs the ranking as a recorded step (it then runs through aiida-mlip, workbench D43),
or users take the advice for a result.

**Overturns**, in part, and only for a ranking given as advice:
- **Owner's decision 5** in the Workbench plan: the owner's words "it does not execute", and the plan's "runs
  nothing" and "every execution lives in this repository".
- **Workbench D37 (amended):** its MLIP clause, "MLIP calculations belong to the Workbench: their settings ... do
  not go through goldilocks-dft", and the owner's words "MLIP settings do not go through dft [goldilocks-dft]".
- **The intent's "Plain data" constraint,** here (see Supersedes, above).

Both decisions still hold for everything else, on the owner's calls (no reasons recorded). The Workbench's own session
records the overturning as its owner's decision 28 (junwen94/goldilocks-workbench#36), which lists the same words.

## D11. goldilocks-dft keeps writing the bundle and submit.sh that Ada submits (2026-11-29)

**Decision.**
1. **The bundle.** goldilocks-dft writes the bundle that Ada submits and returns it as data:
   - the input files;
   - `submit.sh`;
   - the manifest, with a sha256 for each file;
   - the `job` record.
2. **The SCARF profile.** It also keeps the SCARF HPC profile current (A-3). That profile is published with its
   capabilities, as goldilocks-core publishes its HPC profiles, not inside each bundle.
3. **Writing, not running.** Writing a script is not running it: Ada submits it (ada D5.5).

**Reason.** Proposed by Claude, chosen by the owner (2026-11-29). No reason recorded. Claude's reasons, given with
the option:
- ada D5.5 and the Workbench's rule 6 (no native input files written there; every DFT setting through goldilocks-dft)
  both assume that goldilocks-dft writes it.
- Writing a script is not running it.

**Rejected.** *Move `submit.sh` to Ada,* built from goldilocks-dft's parameters. It would need new Workbench records
overturning ada D5.5 and the Workbench's rule 6. The owner did not choose it; no reason recorded.

**Revisit if** Ada needs scripts for clusters or schedulers that goldilocks-dft's profiles cannot describe.

**Overturns** no recorded decision. It answers the intent's question of what "runs nothing" covers for the bundle.
- The bundle and its manifest are designed anew with the API (D8).
- Ada's A-1 to A-3, and the ada plan's risk 6 (an unknown manifest `schema_version` is refused), now apply to
  goldilocks-core 0.3.3's bundle until the pin moves. junwen94/goldilocks-workbench#35 records A-1.

## D12. ML inference is in the base install, for three models; training is not in the first version (2026-11-29)

**Decision.**
1. **Base install.** goldilocks-dft's ML inference, written anew (D4), is part of its base install. torch and the
   other ML dependencies are always installed, so a given version always gives the same answer.
2. **Three models.** The first version serves the three models that goldilocks-core serves:
   - QRF95's k-distance;
   - is_metal, with the CGCNN representation it needs;
   - is_magnetic, with the mMACE backbone it needs.

   Two others are not served. The k-index forest was never served by goldilocks-core
   (junwen94/goldilocks-core#90, closed as not planned). The dense-mesh screen has no public record.
3. **Not ready means no answer.** Until the weights are downloaded and verified (D18):
   - `/ready` returns 503 with the progress;
   - a request that needs ML gets a typed "installing" error, never a silent heuristic value.
4. **No training yet.** Training and retraining come later, in a change of their own, for example with workbench
   D16's rule studies.

**Reason.** Owner's calls (2026-11-29). No reason recorded.
- **Parts 1 and 4.** Claude proposed them, and the owner chose them. Claude's reasons, given with the option:
  - With an extra, one version would give ml values or heuristic values depending on what is installed.
  - Serving the published models needs no training code.
- **Parts 2 and 3.** The owner chose these after review, both Claude's recommendations.
  - The option first said "the five published models". Of the five PSDI records, one is a feature extractor, and
    one, the k-index forest, was never served by goldilocks-core.
  - Claude's reasons: part 2 brings in no new physics behaviour. Part 3 keeps part 1's "same version, same answer"
    while weights download, where goldilocks-core falls back silently to its heuristic tier.

**Facts:**
- **Size** (from the scout reports of 2026-11-29, not measured again):
  - the ML stack adds about 184 MB of wheels on macOS arm64, of which torch is about 111 MB;
  - a plain pip install on Linux pulls a CUDA build of torch, about 2.95 GB of wheels;
  - goldilocks-core's default asset profile downloads about 275 MB of model files.
- **The first launch.** Workbench D21 already says the first launch "takes a while (torch and MLIP models are
  large)".
- **The pins** (checked 2026-11-29). goldilocks-ml pins `scikit-learn==1.7.2`, `torch==2.13.0`,
  `mace-torch[magnetic]==0.3.17` and `dscribe==2.1.2` (`pyproject.toml:39-52` at `057748b`).
- **Why scikit-learn stays at 1.7.2.** The published QRF95 and k-index forests are pickles made with scikit-learn
  1.7.2, and "scikit-learn does not support loading a pickle across versions". Moving on "needs a sklearn-quantile
  release that supports it and retrained, republished forests" (stfc/goldilocks-ml#89).
- **dscribe.** QRF95's features use dscribe's SOAP (`models/k_points/k_distance/qrf/features.py:18`). dscribe 2.1.2
  has no linux aarch64 wheel (stfc/goldilocks-core#226).
- **Core's fallback.** goldilocks-core's k-sampling and is_metal fall back to their next tier when a model asset is
  missing or fails verification (core `advisors/k_sampling.py:500-520`).

**Rejected.** The owner did not choose these; no reason recorded.
- *Inference behind an `[ml]` extra.* The install would be lighter, but answers would depend on what is installed.
- *Inference and training both.* The training code would be written anew too, which is much more work for the first
  version.
- *Also serving the k-index forest,* a physics behaviour that goldilocks-core never had.
- *Falling back to heuristic values, marked as such,* while weights are missing.

**Known costs** (Claude's):
- Every install carries torch, Ada's VMs and any shared service included.
- goldilocks-dft has to load the scikit-learn 1.7.2 pickles, so it pins scikit-learn as goldilocks-ml does, until
  the forests are retrained and published again.
- On linux aarch64, dscribe has to be built from source, or replaced, before QRF95 can run there.
- Until its weights are installed, goldilocks-dft answers no request that needs ML.
- Retraining a model needs goldilocks-ml's frozen training code, or the later change.

**Revisit if** the install's size blocks a deployment (Ada's VMs, say), or a model must be retrained before the
training change exists.

**Overturns** no recorded decision. Workbench D21 still holds, on its recorded reasons: its known cost already
covers a large first launch.

## D13. goldilocks-dft has no GUI of its own; the Workbench's DFT GUI is the only one (2026-11-29)

**Decision.**
1. **No GUI.** goldilocks-dft ships no browser GUI. It is an engine reached over HTTP and through its command line.
2. **One GUI.** The Workbench's DFT GUI (workbench D12) is the one GUI for goldilocks-dft.
3. **The old GUI.** goldilocks-core 0.3.3's GUI stays published, frozen with it.

**Reason.** Owner's call (2026-11-29), from three options that Claude laid out. No reason recorded.
- Claude had recommended a GUI after the engine (see Rejected).
- Claude's note, given with the option: it overturns workbench D18.2 and needs new records.
- The owner then chose to send it to the Workbench's session.

**Rejected.** The owner did not choose these; no reason recorded.
- *A GUI after the engine, in a later 0.x release* (Claude's recommendation). It would have been written against the
  new API's capabilities, with v4-process D22's visual check.
- *A GUI in 0.1.0.* It would have delayed 0.1.0, perhaps past M9.

**Known costs** (Claude's):
- Users who install goldilocks-dft alone have no GUI. They use the Workbench, or the HTTP API and the command line.
  Workbench D18 recorded this cost when it rejected "core drops its GUI and becomes an engine only": "users who
  install only core would lose the GUI".
- While this repository has no user interface, v4-process D22's visual check does not apply to it.

**Revisit if** users of goldilocks-dft without the Workbench ask for a GUI, or the Workbench's DFT GUI cannot serve
them.

**Overturns** workbench D18.2: "It keeps its own browser GUI, built from its `web/` sources and shipped inside its
Python package, as release builds already do." It takes up the option that workbench D18 rejected: "core drops its
GUI and becomes an engine only".
- **Here,** it overturns the intent's "GUI" in "Proposed outcome" and its constraint "The GUI stays in its package"
  (see Supersedes, above).
- **In the Workbench's records,** its own session records the overturning. junwen94/goldilocks-workbench#35 does so
  as owner's decision 26.
- **Claude's pointers for that premises check:**
  - workbench D18.3 still holds, on its recorded reason (it answers the owner's question), with nothing left to
    embed;
  - owner's decision 9's settings forms still come from goldilocks-dft's published capabilities, on the owner's call
    (no reason recorded). Its "so both GUIs always show the same settings" has lost its second GUI;
  - these rested on two DFT GUIs, the second being the owner's call in workbench D18.2 (no reason recorded), and
    lose that premise:
    - the workbench spec's Concern "Two DFT GUIs" and the plan's risk 12, "Two DFT GUIs drift";
    - the Concern "Name clash (resolved by D18)";
    - the revisit clauses of workbench D12 ("this repository's DFT GUI and core's own drift apart") and of
      workbench D18 ("the two DFT GUIs drift apart").

## D14. The three new codes come in the Workbench's milestone order, each with its own record (2026-11-29)

**Decision.**
1. **The order.** Quantum ESPRESSO comes in 0.1.0 (D9). VASP, CP2K and CASTEP follow, in that order, each in a 0.x
   release before the Workbench milestone that uses it (M21, M22, M23).
2. **Designed in the QE stage.** The code registry and the parameter tables shaped for each AiiDA plugin are
   designed in the Quantum ESPRESSO stage, so that each new code fits into them.
3. **A record per code.** Each code's rules, its part of rows 10 to 18, are decided in a change record of its own in
   this repository, citing this spec, when that code's stage starts.
4. **Not staging.** In the option's words, this is not staging in workbench D22's sense: all four codes are still in
   the Workbench's first version.

**Reason.** Proposed by Claude, chosen by the owner (2026-11-29). No reason recorded. Claude's reason, given with
the option: each code's rules can then use what M9 taught.

**Rejected.** *Decide all four codes' rules in this spec.* The spec would grow long, and those decisions would come
before the new design had been tried on Quantum ESPRESSO. The owner did not choose it; no reason recorded.

**Revisit if** a code's stage would miss its milestone, or the Workbench reorders M21 to M23.

**Overturns** nothing. Workbench D22 still holds, on the owner's choice: all four codes are in the first version.

## D15. The first rules come from this change, later changes follow workbench D44, #305 is taken over (2026-11-29)

**Decision.**
1. **First rules.** goldilocks-dft's first parameter rules are set by this change and by the per-code records (D14).
   Each value cites its source, and each is reviewed as a category-1 change (v4-process D17).
2. **Later changes.** Workbench D44's "change only through D16's rule studies", meaning workbench D16's, governs
   changes to a rule after it is released.
3. **#305's decisions are taken over.** The owner's decisions in junwen94/goldilocks-core#305 (2026-11-23) are taken
   over as decided, as #308's is. These are decisions, not files.
   - **Gate equals table:** every element that the +U gate flags gets a concrete U.
   - **d block:** AFLOW's standard values replace the whole table (C. E. Calderon et al., Comput. Mater. Sci. 108,
     233 (2015), Table 4).
   - **f block:** the current sources are kept:
     - Ce from Loschen 2007;
     - Pr to Yb from Topsakal and Wentzcovitch 2014;
     - Pa to Pu from OQMD (its qmpy configuration, and S. Kirklin et al., npj Comput. Mater. 1, 15010 (2015));
     - Am and Cm from Suzuki 2013;
     - Bk from Chen 2025;
     - Lu and Th, added from AFLOW's Table 5, as U - J.
   - **No usable U:** an element with no usable U leaves the gate. A structure that holds one with O or F gets a
     visible note.
4. **How the table is built.**
   - The U table is rebuilt from those sources (D4) and keyed by code and projector (row 11).
   - Quantum ESPRESSO's entries come with 0.1.0. The other codes' entries are set in their own records (D14).
   - Where Quantum ESPRESSO uses a value derived with another code or other projectors, the card warns (row 11).

**Reason.** Proposed by Claude, chosen by the owner (2026-11-29). No reason recorded. Claude's reasons, given with
the option:
- #305's decisions are the owner's, like #308's.
- Workbench D16's studies run in the Workbench (task 4), which is not built yet, so the first rules cannot wait for
  them.

**Facts** (checked 2026-11-29):
- **#305.** junwen94/goldilocks-core#305 is open. Its section "Decisions (Junwen, 2026-11-23)" holds the decisions
  above, which "overturn the 2026-09-11 decision". That decision is recorded in goldilocks-core-design.md and
  quoted in the issue.
- **What core's table says.** None of the table's values was derived with Quantum ESPRESSO's ortho-atomic
  projectors, so under them "every table value carries `hubbard.projector_mismatch`" (core
  `advisors/hubbard_u.py`, docstring).
- **Which values came from QE.** Only Pr to Yb were fitted in Quantum ESPRESSO, with atomic projectors. AFLOW's
  values, Ce, and Pa to Pu come from VASP PAW calculations.

**Rejected.** The owner did not choose these; no reason recorded.
- *Set the first rules here, but reconsider #305.* AFLOW's values are VASP PAW values, and Quantum ESPRESSO's
  projectors differ.
- *Back every first rule with a workbench D16 study.* The first rules would wait for the Workbench.

**Known costs** (Claude's):
- Under Quantum ESPRESSO's ortho-atomic projectors, every +U default carries row 11's warning.
- Under atomic projectors, every +U default carries it except Pr to Yb.

**Revisit if** users ask for U values calibrated for Quantum ESPRESSO, or a workbench D16 study shows that a first
rule is wrong.

**Overturns** no recorded decision. It answers the intent's question on changing the rules.

## D16. The first version covers rows 1 to 21 and A-1 to A-3; MCP and ab initio MD come later (2026-11-29)

**Decision.**
1. **In.** goldilocks-dft's first version delivers rows 1 to 21 and A-1 to A-3, by milestone, in 0.1.0 and the 0.x
   releases after it.
   - Row 1 and A-1 are met through their counterparts in the new API (D8).
   - Rows the Workbench needs between M9 and M21 come in releases before their milestones: row 3 at M17, row 10's
     Quantum ESPRESSO part and row 20 at M16, and row 19 at M20.
   - Each new code's rows come in its own release (D14).
2. **Later.** Row 22's MCP (the MCP parts of goldilocks-core's #299 and #302 to #304) and row 23 (ab initio molecular
   dynamics) are not in the first version. #300's typed errors and exit codes, which row 22 also names, are in it,
   through D6's command line and D8's typed errors (D17).
3. **junwen94/goldilocks-workbench#24.** Its two items are in 0.1.0 (D9).

**Reason.** Proposed by Claude, chosen by the owner (2026-11-29). No reason recorded.
- **Claude's reason, given with the option:** the Workbench's first version needs neither MCP nor ab initio
  molecular dynamics. Row 22 is "not needed by the first version", and row 23 is "not in the first version".
- **Part 3** follows the owner's choice after review, recorded in D9. The option had said that #24 would join when
  the Workbench added it to its list.

**Rejected.** *MCP in the first version too,* as goldilocks-core was building with streamable HTTP, for outside
agents. It would be more work, and the Workbench does not use it. The owner did not choose it; no reason recorded.

**Revisit if** an outside agent host needs goldilocks-dft before the first version is complete, or the Workbench
adds rows to its list.

**Overturns** no recorded decision. It answers the intent's question on the first version's scope.

## D17. goldilocks-core's open issues and PRs: design inputs, later, or dropped (2026-11-29)

**Decision.** No file is carried (D4). Each open item of goldilocks-core is one of three things:
1. **An input to the first version's design:**
   - #308 and #310 (spinforge), written anew with the spinforge library;
   - #305 (the U table, D15);
   - #258 (LLM values), widened to every setting goldilocks-dft knows (row 8);
   - #298 (reusing a finished ranking, for D10);
   - #211 (follow-ups from the end-to-end fix round), each item checked again;
   - the HTTP parts of #299, #301 and #302 (typed OpenAPI, an error model, request documents), for D8;
   - #300 (exit codes and JSON errors on the command line), for D6's command line;
   - #297's need: the rules that couple the functional and the pseudopotential table, usable by a second client,
     for D8's capabilities;
   - stfc/goldilocks-core#226's cause: dscribe has no linux aarch64 wheel, and QRF95's features use it. It is an
     input to packaging (D12).
2. **Later:**
   - the MCP parts of #299 and #302 to #304, #301's MCP set-up, and #263: MCP, and documentation for outside agents
     (D16);
   - #220: an ML tier for wall time, which needs training (D12);
   - #311: a C++ MACE evaluator, for speed;
   - stfc/goldilocks-core#149: validating PseudoDojo's ecutrho dual by convergence tests.
3. **Dropped:**
   - #297 as an export for embedders, since nothing embeds a goldilocks-dft GUI (D13);
   - #252: a chore on a retired stfc image;
   - stfc/goldilocks-core#225: the image lacks enumlib, which spinforge replaces;
   - stfc/goldilocks-core#226 as a fix to core's Dockerfile;
   - stfc/goldilocks-core's seven open dependabot PRs (#272, #276, #280, #281, #282, #284, #285).

#309, whether QRF95's median or its calibrated bound sets the k-points, is still open. It is left to the owner,
before 0.1.0's k-point rule is set (see Open).

The items stay as they are in the frozen goldilocks-core (D1). Whether to leave a pointer there, or close them, is
the owner's call (see Open). Unless named otherwise, numbers are junwen94/goldilocks-core's.

**Reason.** Proposed by Claude, chosen by the owner (2026-11-29). No reason recorded. After review, Claude proposed
corrections to the first list, and the owner accepted them (2026-11-29):
- the HTTP parts of #299, #301 and #302;
- #300;
- #297's need;
- stfc#226's cause;
- the dependabot PRs.

**Rejected.** *Go through them one at a time,* and, after review, *keep the first list unchanged.* The owner did not
choose these; no reason recorded.

**Revisit if** an item set aside as "later" or "dropped" turns out to block the first version.

**Overturns** no recorded decision. It answers the intent's question on goldilocks-core's open work.

## D18. The ML weights come from PSDI only, pinned by sha256 (2026-11-29)

**Decision.**
1. **The source.** goldilocks-dft downloads the weights of D12's models from their PSDI records only, on first use or
   through an explicit install command.
2. **The check.** It checks each file against a sha256 that goldilocks-dft records, taken from the PSDI records
   (D4).
3. **Progress.** `/ready` reports the download's progress (row 3). Until the weights are verified, D12's part 3
   applies.

**Reason.** Proposed by Claude, chosen by the owner (2026-11-29). No reason recorded.

**Facts:**
- **From the scout reports** of 2026-11-29, not checked again:
  - five public PSDI records hold goldilocks-ml's published artefacts, under CC BY 4.0;
  - PSDI publishes md5 sums and gives no DOI.
- **PyPI** limits a single file to 100 MB by default.

**Rejected.** The owner did not choose these; no reason recorded.
- *A second host* (a GitHub release or Zenodo), used when PSDI is down. It is one more place to keep in step.
- *Weights inside the package.* It would work offline, but it is beyond PyPI's default file limit, and every update
  would download all of it again.

**Known costs** (Claude's):
- A first install depends on PSDI being reachable.
- The records' CC BY 4.0 licence asks for attribution wherever the models are used.

**Revisit if** PSDI is unavailable to users, or a record moves.

**Overturns** no recorded decision.

## D19. The first version runs locally for one user, and every free-text field in submit.sh is checked (2026-11-29)

**Decision.**
1. **Local, one user.** The first version runs as a local, single-user server. By default it listens on localhost
   and requires a token generated at each launch, as workbench D21.6 does for the Workbench's local server.
2. **Checked text.** Wherever goldilocks-dft runs, it checks every free-text field it writes into `submit.sh`, such
   as `account`, against a list of allowed characters, and refuses anything else.
3. **A shared service later.** Authentication for a shared, multi-user service is added if the ada plan chooses a
   service after spike S10 (ada plan:317).
4. **Claude's reading for the shared website.** On the shared chat instance, the Workbench runs goldilocks-dft inside
   chat's container, behind chat's server, which is its one client and holds the token. So it is not a shared
   service in part 3's sense.
   - junwen94/goldilocks-workbench#35 reads it the same way, and the Workbench's M18 checks it.
   - D10's ranking queue is then shared by every chat user.

**Reason.** Proposed by Claude, chosen by the owner (2026-11-29). No reason recorded. Claude's reasons, given with
the option:
- Ada runs one instance per user VM (ada D2), and where goldilocks-dft runs for Ada is decided after S10.
- Free text written into `submit.sh` ends up in a script that runs on SCARF.

**Facts** (checked 2026-11-29, goldilocks-core at `a6d4c19`):
- goldilocks-core's HTTP server has no authentication. `goldilocks serve http` listens on 127.0.0.1 by default
  (`server/http.py:268-278`), and the published image binds 0.0.0.0 inside its container (`Dockerfile:94`).
- A free-text `account` is written unchecked into `#SBATCH --account=` (`advisors/job_resources.py:232`;
  `submission/slurm.py:359-360`).

**Rejected.** *A shared service from the first version,* with authentication and the same checks. It would be more
work, and wasted if Ada runs goldilocks-dft in each VM. The owner did not choose it; no reason recorded.

**Revisit if** the ada plan chooses a service, the Workbench's M18 finds goldilocks-dft shared on the chat instance,
or another deployment shares one goldilocks-dft among users.

**Overturns** no recorded decision. It answers the intent's questions on Ada and on the free text in `submit.sh`.

## Concerns

- **goldilocks-core can no longer be released** (intent, Problem). Its release workflow runs only in
  `stfc/goldilocks-core`, which is retired and not edited. Until the Workbench pins a goldilocks-dft release, rows 2
  to 20 take their "If late" column (the Workbench plan, owner's decision 23). Row 2's fallback cannot carry
  phonons, DOS, band paths or +U (spike S3), so M9's phonon and +U parts wait on a goldilocks-dft release.
- **D3 departs from v4-process D21** for ddmms/goldilocks-dft.
- **D10 overturns, in part,** owner's decision 5 and workbench D37 (amended), for a ranking given as advice.
- **The rewrite and the Workbench's timeline (D4).** Writing goldilocks-dft anew pushes its first release back, while
  the Workbench needs rows 5 and 6 at M6 and row 2 at M9. The plan has to order the work by those needs.
- **#309 before 0.1.0.** QRF95's operating point is a category-1 default that is still open. It must be decided
  before 0.1.0's k-point rule is set, since after release a rule changes only through workbench D16's studies (D15).
- **The PyPI name (D6).** Registering goldilocks-dft's PyPI publisher is the owner's (v4-process D5, D6). Until it
  is registered, someone else can take the name.
- **The Workbench's records.**
  - **Recorded.** junwen94/goldilocks-workbench#35 (merged) records D13 (owner's decision 26), and D4's reading,
    D6, D8 and D9 (owner's decision 27), with row 21 corrected.
  - **In the follow-up,** junwen94/goldilocks-workbench#36 (open):
    - D10's partial overturn of decision 5 and workbench D37 (amended), as owner's decision 28; it replaces
      decision 27's narrower reading of decision 5;
    - #24's two items in 0.1.0 (D9), as owner's decision 29, closing #24.
  - **Sent for information:** D11 (A-2, A-3 and risk 6 tied to goldilocks-core 0.3.3's bundle until the pin
    moves), D12 (three models, and the "installing" error), D17 and D19.
- **A shared service (D19).** The first version runs for one user. A shared deployment, for Ada or anyone else,
  needs authentication that the first version does not have. One ranking queue would serve every user (D10).

## Open

Every open question of the intent is answered above, except #309, which is left to the owner (below).
- **Contract changes.** The changes that the Workbench's list implies are built into the new API (D8). They arrive
  with the release that delivers each row (D9, D16). Examples: A-2's manifest, moments in µB (row 10), and refusing
  a total charge (row 19).
- **No migration.** There is no separate migration.

Left to the plan:
- the API's design (D8), checked against row 1's list of needs (junwen94/goldilocks-workbench#35);
- the contents of 0.1.0 and of each later release (D9, D14, D16), and the order of work;
- the canonical form and the fixed structure set for the golden predictions (D4), and the tests written from the
  design and the sources;
- how each data table is rebuilt from its source (D4, D15, D18);
- the per-code records for VASP, CP2K and CASTEP (D14), when their stages start.

Left to the owner:
- #309: QRF95's median, its calibrated bound, or a policy setting, before 0.1.0's k-point rule is set;
- registering goldilocks-dft's PyPI publisher (D6);
- how `main` reaches ddmms/goldilocks-dft (D5);
- whether goldilocks-core's open items get a pointer to goldilocks-dft, or are closed (D17).
