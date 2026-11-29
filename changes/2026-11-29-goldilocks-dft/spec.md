# Spec: goldilocks-dft, the successor of goldilocks-core

From: `intent.md` (same folder). Status: in progress; accepted when its PR merges. Decisions are made one at a time
with the owner, from 2026-11-29.

Only large changes (D8) have a spec. Each decision uses the five parts below. Where the owner gave no reason, say
so; do not supply one.

References. In this spec a bare "D*n*" is a decision of this spec, except in the sentence above, where D8 is the V4
process's. "v4-process D*n*" is a decision of ddmms/goldilocks `changes/2026-11-24-v4-process/spec.md`. "Workbench
D*n*" is a decision of junwen94/goldilocks-workbench `changes/2026-11-25-workbench/spec.md`, "ada D*n*" one of its
`changes/2026-11-26-ada/spec.md`, and "the Workbench plan" is its `changes/2026-11-25-workbench/plan.md`. "Row *n*"
is a row of that plan's section "goldilocks-dft dependencies", and "A-*n*" a row of the ada plan's.

## D1. These records live in goldilocks-dft, and goldilocks-core and goldilocks-ml are frozen (2026-11-29)

**Decision.**
1. This change's intent, spec and plan live in this repository, in `changes/2026-11-29-goldilocks-dft/`, not in
   ddmms/goldilocks.
2. goldilocks-core (stfc/goldilocks-core and the fork junwen94/goldilocks-core) and goldilocks-ml
   (stfc/goldilocks-ml) are frozen: they are read as sources and not edited.
3. The edits this causes in other repositories are separate changes, each made under its own repository's rules:
   - the Workbench plan's owner's decision 23 (junwen94/goldilocks-workbench#33);
   - `ROADMAP.md` in ddmms/goldilocks (ddmms/goldilocks#14), and later `ops/rollback.md`;
   - the Workbench's goldilocks-dft client, pin and fixtures, under the Workbench plan.

**Reason.** Proposed by Claude, chosen by the owner (2026-11-29) from three options that Claude laid out. The owner
gave no further reason. Claude's reasons, given with the option:
- v4-process D1's own reason: AI review checks a PR against its spec and plan, and that is simplest when the records
  and the code share a repository.
- goldilocks-dft is public, so the reasons behind its physics rules can be public too.
- With goldilocks-core and goldilocks-ml frozen, only goldilocks-dft's code changes. The Workbench, which succeeds
  stfc/goldilocks-agent, keeps its records in its own repository in the same way.

Part 3 is Claude's reading of v4-process D1, written in the intent ("Where these records live") and repeated in the
Workbench plan's owner's decision 23.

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

**Overturns** workbench D18.5's placement ("they get their own record in `ddmms/goldilocks`") and D22's placement
clause ("This goes into the cross-repository record that D18 calls for, in `ddmms/goldilocks`"). The owner confirmed
D22's clause separately (2026-11-29). The Workbench plan records the overturning as owner's decision 23, with its
premises checked there. A `Supersedes:` line cannot point across repositories, so none is written here.

## D2. The `LICENSE` names UKRI Science and Technology Facilities Council (2026-11-29)

**Decision.** goldilocks-dft's `LICENSE` stays BSD-3-Clause, with the copyright holder "UKRI Science and Technology
Facilities Council". The first implementation PR makes the change.

**Reason.** Owner's call (2026-11-29), from two options that Claude laid out; Claude recommended this one. No reason
recorded. Claude's reason, given with the option: the files carried from goldilocks-core and goldilocks-ml keep the
same holder, so `NOTICE` need not list hundreds of carried files.

**Facts** (checked 2026-11-29):
- The `LICENSE` committed when the repository was created names "data-driven materials and molecular science", the
  display name of the `ddmms` organisation.
- goldilocks-core, goldilocks-ml and the Workbench name "UKRI Science and Technology Facilities Council". The
  Workbench's holder is its plan's owner's decision 3.

**Rejected.** *Keep the ddmms holder.* Each carried file would keep STFC's notice and be listed in `NOTICE`, with a
check, as the Workbench does for the files carried from stfc/goldilocks-agent. The owner did not choose it; no reason
recorded.

**Revisit if** STFC or the ddmms group asks for another holder, or goldilocks-dft takes in code that another holder
owns.

**Overturns** no recorded decision. The `LICENSE` committed when the repository was created named the ddmms
organisation.

## D3. Secret scanning and push protection stay off on ddmms/goldilocks-dft (2026-11-29)

**Decision.** GitHub secret scanning and push protection stay off on ddmms/goldilocks-dft. On the fork
junwen94/goldilocks-dft both are on (checked 2026-11-29).

**Reason.** Owner's call (2026-11-29), answering Claude's note that both were off on ddmms/goldilocks-dft. No reason
recorded.

**Facts** (checked 2026-11-29):
- v4-process D21 has the owner gate scan with gitleaks before every commit and push, and every command that writes
  to GitHub. It adds GitHub's secret scanning and push protection "as a server-side backstop".
- The gitleaks scans still run on the owner's machine. Only that server-side backstop is off, and only on
  ddmms/goldilocks-dft.

**Rejected.** *Turn both on,* as v4-process D21 asks of every new repository. The owner did not choose it; no reason
recorded.

**Revisit if** work is pushed to ddmms/goldilocks-dft directly rather than through the fork, or a secret reaches
either repository.

**Overturns**, in part, v4-process D21 (ddmms/goldilocks, `changes/2026-11-24-v4-process/spec.md`): "Every new
repository also turns on GitHub secret scanning and push protection", for ddmms/goldilocks-dft only. That record is
frozen and lives in another repository, so the departure is recorded here.

## D4. goldilocks-dft is written anew from the design; goldilocks-core and goldilocks-ml are references (2026-11-29)

**Decision.**
1. **Written anew.** goldilocks-dft's code is written anew from the design. No file is carried from goldilocks-core
   or goldilocks-ml, and their git history is not imported. This covers the engine, the server, the ML inference,
   the GUI and the tests.
2. **A design reference.** goldilocks-core main `a6d4c19` (0.3.3 plus five commits) is a design reference only.
   goldilocks-dft's outputs may differ from it, and each physics value is derived again from its own source.
3. **Data rebuilt from its sources.** Data is rebuilt from its original sources too, not taken from core's files:
   - pseudopotential manifests and their checksums, from the SSSP and PseudoDojo releases;
   - the ML model registry, from the PSDI records;
   - the SCARF profile, from SCARF's documentation;
   - Hubbard U tables, from their publications;
   - example structures, from their databases.
4. **Golden predictions.** The published ML models are kept. goldilocks-dft's new inference code must reproduce
   goldilocks-ml 0.4.0's predictions on a fixed set of structures, within a stated floating-point tolerance. A
   mismatch blocks the merge.
5. **Review.** New code comes in small PRs, and the owner reads the high-risk diffs (v4-process D16, D17). CI
   compares outputs with the recorded baselines. As Claude reads parts 2 and 5 together, the only baseline taken
   from the predecessors is part 4's golden predictions; other tests are written from the design and the sources.

Whether goldilocks-dft keeps goldilocks-core's 0.3.x HTTP API (row 1) is decided separately (see Open).

**Reason.** Owner's calls (2026-11-29), from options that Claude laid out. No reason recorded.
- **Parts 1 to 3:** the owner chose against Claude's recommendations (see Rejected).
- **Parts 4 and 5:** the owner chose Claude's recommendations. Claude's reasons, given with those options:
  - part 4: the published models were trained on goldilocks-ml's features. Features computed by new code must match
    them, or the predictions change silently.
  - part 5: v4-process D16 and D17 make the owner read high-risk diffs.

**Facts** (checked 2026-11-29):
- **Size.** goldilocks-core main `a6d4c19` has about 108,000 lines in these folders:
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
  - `inputs/profiles/scarf.toml`;
  - `examples/structures/`, with three CIF files.

  Other tables, such as the Hubbard U values, sit in Python modules (`advisors/hubbard_u.py`).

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
  - retraining the models with the new code, which would change the predictions and need new PSDI deposits.
- **For part 5, review by CI comparison alone,** reading only the differences. It would conflict with v4-process
  D16 and D17.

**Known costs** (Claude's):
- **A later release.** The first goldilocks-dft release comes later than carrying would have allowed. Until the
  Workbench pins it, the Workbench stays on goldilocks-core 0.3.3. Rows 2 to 20 take their "If late" column, and
  M9's phonon and +U parts wait (see Concerns).
- **No continuity of outputs.** The switch from goldilocks-core 0.3.3 to goldilocks-dft is not continuous in its
  outputs. A physics value may differ, and each difference is a category-1 change. The Workbench records its
  fixtures against goldilocks-dft.
- **Rebuilt data.** Rebuilt data may disagree with core's values; each disagreement is settled by the source.
- **New tests.** core's tests do not come along, so goldilocks-dft writes its own.
- **Tied to goldilocks-ml 0.4.0.** The golden tests tie goldilocks-dft's feature code to goldilocks-ml 0.4.0's
  behaviour exactly, for as long as the published models are used.

**Revisit if** the rewrite delays goldilocks-dft so long that the Workbench's M6 or M9 waits on it, the golden
predictions cannot be reproduced, or rebuilt data cannot be reconciled with its sources.

**Overturns** no recorded decision.
- **A reading that no longer holds.** The intent ("What still holds") and the Workbench plan's owner's decision 23
  say that goldilocks-ml's code "is carried in rather than moved". That was Claude's reading, and it no longer
  describes how the code comes.
- **Workbench D18.4 still holds,** on the owner's call (no reason recorded). goldilocks-ml is no longer a separate
  dependency, and its ML lives in goldilocks-dft, now written anew.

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
  only (`tools/checks/import_boundary.py:33-36` at `f8e0edc`).
- The PyPI name `goldilocks` belongs to an unrelated genomics package (samstudio8/goldilocks).

**Rejected.** *Keep the command `goldilocks`,* for goldilocks-core users' habit (`goldilocks serve http`). Two
packages installed together would then claim the same command. The owner did not choose it; no reason recorded.

**Revisit if** the PyPI name is taken before the first release, or users ask for the old command.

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
4. **The Workbench's side.** The Workbench's own session edits its plan to match: row 1, and its carried client.

**Reason.** Proposed by Claude, chosen by the owner (2026-11-29). No reason recorded. Claude's reasons, given with
the option:
- goldilocks-core's 0.3.x API was designed for Quantum ESPRESSO and returns its native input text.
- Under D4, outputs no longer continue goldilocks-core's, so keeping 0.3.x's shapes would constrain the four codes'
  design for little gain.

**Facts** (checked 2026-11-29, in the Workbench plan at `f8e0edc`):
- goldilocks-core 0.3.3's endpoints are `/capabilities`, `/inspect`, `/explain`, `/run`, `/magnetic-orderings`,
  `/health` and `/ready` (Workbench plan:193-198).
- Row 1 asks to keep the 0.3.x HTTP API, for M3 and M9 (Workbench plan:827).
- M3 carries the predecessor's goldilocks-core client "with changes", as a "dft_client with version gate"
  (Workbench plan:786).

**Rejected.** *Keep 0.3.x's endpoints and fields, and only add to them.* The Workbench's client would have kept
working at the switch, but 0.3.x's QE-centred shapes would bind the four codes' design. The owner did not choose it;
no reason recorded.

**Known costs** (Claude's):
- At the switch, the Workbench writes a new client and records its fixtures again. The switch is one step.
- Before 1.0.0, every API change is made together with the Workbench's pin (D7).

**Revisit if** the Workbench needs goldilocks-dft before the new API is ready, or the new design stalls on something
that 0.3.x already solved.

**Overturns** nothing in this repository. In the Workbench plan, row 1's "keep the 0.3.x HTTP API" now applies to
goldilocks-core 0.3.3 only; the Workbench's own session records that in its plan.

## Concerns

- **goldilocks-core can no longer be released** (intent, Problem). Its release workflow runs only in
  `stfc/goldilocks-core`, which is retired and not edited. Until the Workbench pins a goldilocks-dft release, rows 2
  to 20 take their "If late" column (the Workbench plan, owner's decision 23). Row 2's fallback cannot carry
  phonons, DOS, band paths or +U (spike S3), so M9's phonon and +U parts wait on a goldilocks-dft release.
- **D3 departs from v4-process D21** for ddmms/goldilocks-dft.
- **The rewrite and the Workbench's timeline (D4).** Writing goldilocks-dft anew pushes its first release back, while
  the Workbench needs rows 5 and 6 at M6 and row 2 at M9. The plan has to order the work by those needs.
- **The PyPI name (D6).** Registering goldilocks-dft's PyPI publisher is the owner's (v4-process D5, D6). Until it
  is registered, someone else can take the name.
- **Edits waiting in the Workbench plan.** Two need its own session:
  - D4: its owner's decision 23 reads goldilocks-ml's code as "carried in rather than moved".
  - D8: its row 1 and its carried client.

## Open

The intent's open questions, taken one at a time:

- a release the Workbench can pin, and from when;
- what "runs nothing" covers: the mMACE ranking of magnetic orderings, and the bundle and `submit.sh` for Ada;
- the ML merge: a base dependency or an extra, the training code, and how weights are fetched, pinned and hosted;
- the GUI: when it comes, how it is built, and its visual check;
- the four codes: what each needs (rows 10 to 18), and in what order inside the first version;
- changing the rules under workbench D44, for #305 and for the three new codes' first rules;
- the first version's scope;
- goldilocks-core's open work: how #308 (decided: spinforge) is carried, and which other issues and PRs are carried,
  redesigned or dropped;
- what goldilocks-dft must provide for Ada, in each VM or as a service;
- checks on the free-text fields written into `submit.sh`, and authentication for a shared service;
- the contract changes the Workbench's list implies, and how each is released against its pin.
