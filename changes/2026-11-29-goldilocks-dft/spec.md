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

## Concerns

- **goldilocks-core can no longer be released** (intent, Problem). Its release workflow runs only in
  `stfc/goldilocks-core`, which is retired and not edited. Until the Workbench pins a goldilocks-dft release, rows 2
  to 20 take their "If late" column (the Workbench plan, owner's decision 23). Row 2's fallback cannot carry
  phonons, DOS, band paths or +U (spike S3), so M9's phonon and +U parts wait on a goldilocks-dft release.
- **D3 departs from v4-process D21** for ddmms/goldilocks-dft.

## Open

The intent's open questions, taken one at a time:

- moving the code: carried files, an import of git history, or re-implementation; from which commit; how carried
  code is reviewed;
- where the work happens, and how `main` reaches ddmms/goldilocks-dft;
- names and versions, and compatibility with the 0.3.x HTTP API;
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
