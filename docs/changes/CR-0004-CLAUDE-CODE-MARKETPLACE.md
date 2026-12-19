# CR-0004 — Add Claude Code Marketplace Wrapper

## Status

Implemented

## Summary

Claude Code finds a marketplace through `.claude-plugin/marketplace.json` and does not read the Copilot CLI file in `.github/plugin/`, so `claude plugin marketplace add janjaali/agent-plugin` fails. Add that file so Claude Code can install this plugin directly.

## Spec Changes

None. No skill or reference changes, so the plugin's behavior and version stay the same.

## Companion Document Changes

- `README.md` — add Claude Code installation commands, list the new file in the repository structure, and describe both marketplace files.

## Major Technical Decisions

**Decision** — Leave `version` out of the Claude Code marketplace file.

**Rationale** — Claude Code takes the version from `plugin.json`, so releases need no additional place to keep in sync.

**Alternatives considered** — Repeating the version, as the Copilot CLI file does (rejected: a fourth value that can drift).

## Impact

One new file and README updates. Copilot CLI and other clients are unaffected.

## Related

- [README.md](../../README.md)
