# goldilocks-dft

goldilocks-dft is the successor of goldilocks-core. It is the Goldilocks engine that recommends DFT parameters, each
with its source, and writes the inputs for Quantum ESPRESSO, and later VASP, CP2K and CASTEP. Clients reach it over
HTTP, among them goldilocks-workbench.

## Status

Under construction; there is no release yet. The design and the order of work are in
`changes/2026-11-29-goldilocks-dft/`:

- [`intent.md`](changes/2026-11-29-goldilocks-dft/intent.md): what is wanted and why;
- [`spec.md`](changes/2026-11-29-goldilocks-dft/spec.md): the decisions, D1 to D19;
- [`plan.md`](changes/2026-11-29-goldilocks-dft/plan.md): files, order of work, risks and proof.

The first release, 0.1.0, is aimed at goldilocks-workbench's milestone M9 (D9). goldilocks-core 0.3.3 stays published,
frozen (D1).

## Working here

Read [`AGENTS.md`](AGENTS.md) first: it has the check command, the record rules and the PR template.
[`REVIEW.md`](REVIEW.md) is what the review checks. Work happens in the fork `junwen94/goldilocks-dft` (D5).

Run the check with:

```
bash tools/check.sh
```

Its Python steps need [uv](https://docs.astral.sh/uv/), 0.12.9 or later and below 0.14. The check creates the
environment from `uv.lock`; `uv run goldilocks-dft --version` then runs the command.

## Licence

BSD 3-Clause; see [`LICENSE`](LICENSE).
