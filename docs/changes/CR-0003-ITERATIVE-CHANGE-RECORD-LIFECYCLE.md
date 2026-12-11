# CR-0003 — Iterative Change Record Lifecycle

## Status

Implemented

## Summary

The change-record workflow required approval before implementation and did not support iterative refinement during code review. Replace the status lifecycle with `Draft`, `In Progress`, and `Implemented`; allow the code and CR to evolve together during review; require consistency between the SPEC, code, and CR before implementation is complete. The version for this incompatible status-contract change is 2.0.0.

## Spec Changes

### [`skills/spec-driven-development/SKILL.md`](../../skills/spec-driven-development/SKILL.md)

#### Modified — Change Record status lifecycle

**Before:** `Draft` → `Approved` → `Implemented`, with `Rejected` and `Superseded` alternatives. Code generation starts only from an `Approved` CR. An `Implemented` CR is immutable.

**After:** `Draft` → `In Progress` → `Implemented`. A `Draft` CR is suggested before initial code changes. Set `In Progress` when code changes are in review; the code and CR may be refined over multiple iterations. Set `Implemented` when the work is done; the CR is immutable. `Rejected` and `Superseded` are removed.

#### Modified — Change Record workflow

**Before:** Define all SPEC changes in a Draft CR, review and revise until approval, then apply SPEC changes exactly as approved. Close by verifying code and SPEC against the CR and setting it to `Implemented`.

**After:** Define SPEC changes in a Draft CR before changing SPEC or code. Refine the CR as implementation progresses and set it to `In Progress` when code changes are in review. Before setting it to `Implemented`, cross-check each modified or created SPEC against the code changes and CR. Resolve discrepancies through code, CR, or SPEC changes and repeat the check. Set the CR to `Implemented` only after consistency is confirmed.

## Major Technical Decisions

**Decision** — Keep the CR editable throughout implementation review and make consistency a prerequisite for `Implemented`.

**Rationale** — Multiple review iterations can refine both the implementation and its change narrative without weakening the final consistency check or the immutability of completed records.

**Alternatives considered** — Requiring approval before implementation and creating a new CR for every implementation refinement (rejected: this prevents adapting one coherent change record during review).

## Impact

Plugin version moves from 1.1.1 to 2.0.0 in `plugin.json` and both version fields of `.github/plugin/marketplace.json`. The change-record status contract is incompatible with the previous `Approved`, `Rejected`, and `Superseded` statuses.

## Related

- [CR-0001](./CR-0001-CHANGE-RECORDS-IN-SPEC-DRIVEN-DEVELOPMENT.md)
- [CR-0002](./CR-0002-ADOPT-CHANGE-RECORDS-IN-THIS-REPOSITORY.md)
