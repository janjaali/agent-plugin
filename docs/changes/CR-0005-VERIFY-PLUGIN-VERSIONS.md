# CR-0005 — Verify Plugin Versions In CI

## Status

Implemented

## Summary

The README requires the same version in several places, but nothing checks it. Add a GitHub Actions workflow that fails when they differ.

## Spec Changes

None. No skill or reference changes, so the plugin's behavior and version stay the same.

## Companion Document Changes

- `README.md` — mention the check in "Versioning".

## Impact

The workflow runs on pull requests targeting `main`, on pushes to `main` and on `v*` tags. It blocks a merge only if branch protection requires it, which this change does not set up.

## Related

- [CR-0004](./CR-0004-CLAUDE-CODE-MARKETPLACE.md)
