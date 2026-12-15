# EP-002 Network and fault levels
Harness: `291-mv-module` · Priority: 1 · Status: in progress

## Goal
Know the fault level at every point of the MV network.

## Scope
- Network model and supply points.
- Short-circuit levels (symmetrical components).
- Voltage regulation along the network.

## Out of scope
What belongs to another harness: it is reached only through the communication contract (rule 9).

## Stories
- [ ] Research of the discipline and choice of norms.
- [ ] `network-model` module.
- [x] `mv-short-circuit` module: radial network, faults far from generators (CHG-001 keeps what is open).

## Source in EPC-291
none: written for this harness. Ported once, as in `docs/adr/0006-port-from-epc-291.md`.

## Acceptance
- Every story is done with tests; both languages are generated; no design value is hard-coded.
- Norm values are read from `knowledge/standards` and stay `pending review` until a person approves them.
- The example in `examples/` runs the whole pipeline for what this epic covers (rule 19).
