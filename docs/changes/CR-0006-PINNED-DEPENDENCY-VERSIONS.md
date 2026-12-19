# CR-0006 — Pin Dependency Versions

## Status

In Progress

## Summary

No convention requires exact dependency versions. Add CODE-0004 to the `code-development` skill and apply it to this repository's workflow. Released as plugin version 2.1.0.

## Spec Changes

### [`skills/code-development/SKILL.md`](../../skills/code-development/SKILL.md)

#### Added — CODE-0004 — Pinned Dependency Versions

Every dependency is declared with an exact version, including build plugins, tools, CI actions, runner images and container images. No ranges, wildcards or `latest`. A mutable tag is replaced by the commit SHA or image digest, with the version as a comment. The full record is [CODE-0004](../../skills/code-development/references/CODE-0004-PINNED-DEPENDENCY-VERSIONS.md).

## Companion Document Changes

- `README.md` — mention pinned dependency versions in the skill's summary.

## Impact

Plugin version moves from 2.0.0 to 2.1.0 in `plugin.json` and both version fields of `.github/plugin/marketplace.json`. The `Verify versions` workflow pins `actions/checkout` to the commit SHA of v7.0.1 and runs on `ubuntu-26.04` instead of using `v7` on `ubuntu-latest`.

## Related

- [CR-0005](./CR-0005-VERIFY-PLUGIN-VERSIONS.md)
