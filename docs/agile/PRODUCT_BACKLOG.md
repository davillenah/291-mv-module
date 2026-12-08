# Product backlog

Macro backlog: one line per epic. Each epic has its PRD with the stories; the stories enter the sprint backlog only when
the epic is started. `CHG` is a change left open by an earlier modification. Priority: 1 highest. Status: open,
in progress, blocked, done. No project data here.

Scope: medium-voltage (above 1 kV and up to 33 kV) electrical engineering harness. One discipline is finished before the next starts.

## Epics
| ID | Epic | Goal | PRD | Priority | Status |
|---|---|---|---|---|---|
| EP-001 | Foundation | Engine ready and the shared facts of every medium-voltage study in one design basis, fed by standards data. | `docs/specs/epics/EP-001-foundation.md` | 1 | in progress |
| EP-002 | Network and fault levels | Know the fault level at every point of the MV network. | `docs/specs/epics/EP-002-network-and-fault-levels.md` | 1 | open |
| EP-003 | MV cables and lines | Size cables and lines for current, short circuit and screen. | `docs/specs/epics/EP-003-mv-cables-and-lines.md` | 2 | open |
| EP-004 | Protection and switchgear | Select and set the devices that break MV faults. | `docs/specs/epics/EP-004-protection-and-switchgear.md` | 2 | open |
| EP-005 | Substations and transformers | Size the MV/LV transformers and describe the substation. | `docs/specs/epics/EP-005-substations-and-transformers.md` | 2 | open |
| EP-006 | Deliverables | Issue the documents of the discipline in Spanish and English, rebuilt from templates on every run. | `docs/specs/epics/EP-006-deliverables.md` | 3 | open |
| EP-007 | Contracts and integration | Exchange data with the other harnesses only through the versioned communication contract. | `docs/specs/epics/EP-007-contracts-and-integration.md` | 2 | open |
