# CR-0001 — Change Records In Spec-Driven Development

## Status

Implemented

## Summary

The `spec-driven-development` skill required SPEC.md to be drafted directly, so the reasoning behind a change to a specification or to code had no defined home. Every change to code and/or SPEC now goes through a Change Record that defines the SPEC changes and captures major technical decisions. Released as plugin version 1.1.0, together with a documented versioning rule. This record was written retroactively.

## Spec Changes

### [`skills/spec-driven-development/SKILL.md`](../../skills/spec-driven-development/SKILL.md)

#### Added — Change Records

A rule that no change to code or SPEC/companion documents is made without a Change Record, with an exception only for typo and formatting-only edits. The section defines location (`/docs/changes/`), sequential numbering, the status lifecycle (`Draft`, `Approved`, `Implemented`, `Rejected`, `Superseded`), immutability once implemented, exact before/after SPEC changes, and a Change Record template.

#### Modified — Workflow

**Before:** Interview, Draft, Review, Plan/Execute.

**After:** Interview (now also covering SPEC impact and technical decisions), Change Record, Apply SPEC changes, Plan/Execute, Close.

#### Modified — Formatting & Section Discipline

The rule that SPEC.md states current behavior as fact now also states that the change narrative belongs in the Change Record.

### [`README.md`](../../README.md)

#### Added — Versioning

A Versioning section describing the semver rules and the three places that must carry the same version, plus a step in "Adding or changing a skill" requiring a version bump.

## Major Technical Decisions

**Decision** — Store Change Records as one markdown file per change under `/docs/changes/`.

**Rationale** — It mirrors the existing `/docs/adr` convention, keeps history reviewable in pull requests, and keeps SPEC.md free of change narrative.

**Alternatives considered** — A single CHANGELOG file (no room for exact before/after SPEC changes), and recording changes only in commit messages (not reviewable before the change is made).

## Impact

Plugin version moves from 1.0.0 to 1.1.0 in `plugin.json` and both version fields of `.github/plugin/marketplace.json`. Existing specs are unaffected; the new workflow applies to changes made after installing 1.1.0.

## Related

- Commits `74e10b5` and `00115e8`.
- [CR-0002](./CR-0002-ADOPT-CHANGE-RECORDS-IN-THIS-REPOSITORY.md)
