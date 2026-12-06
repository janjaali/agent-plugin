# CR-0002 — Adopt Change Records In This Repository

## Status

Implemented

## Summary

This repository ships the `spec-driven-development` skill but did not follow it. Every change to a skill or its references now goes through a Change Record in `docs/changes/`, and each record names its version bump. The skill's own filename convention for Change Records contradicted CODE-0001 (uppercase markdown basenames), so it is corrected in the same change. Released as plugin version 1.1.1.

## Spec Changes

### [`skills/spec-driven-development/SKILL.md`](../../skills/spec-driven-development/SKILL.md)

#### Modified — Change Record location

**Before:** `/docs/changes/CR-NNNN-<kebab-case-title>.md`

**After:** `/docs/changes/CR-NNNN-<UPPER-KEBAB-TITLE>.md`, consistent with CODE-0001 and the existing ADR filenames (for example `GIT-0001-COMMIT-AND-PUSH.md`).

### [`README.md`](../../README.md)

#### Modified — Adding or changing a skill

**Before:** Steps 1–5, ending with the version bump requirement.

**After:** A new step 5 requires a Change Record in `docs/changes/` before changing a skill or its references. The version bump is step 6 and requires the record to name the new version.

## Major Technical Decisions

**Decision** — Reuse the skill's Change Record template unchanged, treating `SKILL.md` and its references as the contract being changed.

**Rationale** — The repository demonstrates the workflow it ships, and any friction found while using the template feeds back into the skill.

**Alternatives considered** — A repository-specific template (rejected: it would drift from the skill), and a CHANGELOG file (rejected: no room for exact before/after changes).

## Impact

Plugin version moves from 1.1.0 to 1.1.1 in `plugin.json` and both version fields of `.github/plugin/marketplace.json`. [CR-0001](./CR-0001-CHANGE-RECORDS-IN-SPEC-DRIVEN-DEVELOPMENT.md) is not edited, since implemented records are immutable.

## Related

- [CR-0001](./CR-0001-CHANGE-RECORDS-IN-SPEC-DRIVEN-DEVELOPMENT.md)
