# CODE-0004: Dependencies Use Pinned Versions

- Status: Approved
- Date: 2026-12-19

## Context

A dependency declared with a range, a wildcard, a major-only tag or `latest` can resolve to a different version from one build to the next. A build then changes or breaks without any change in the repository, and the difference is hard to trace or reproduce.

## Decision

Every dependency is declared with an exact version. This covers libraries, build and compiler plugins, language runtimes and tools, infrastructure providers and modules, CI actions and tasks, runner images and container images.

### Required design rules

1. Write the full version, not a range, wildcard, major-only tag or `latest`.
2. Commit the lock file where the ecosystem has one. A lock file does not replace an exact version in the declaration.
3. Update versions through reviewed changes, preferably proposed by a tool such as Renovate.

### Exceptions

1. **The platform offers nothing more exact.** For example, Azure Pipelines tasks are referenced by major version only. Use the most exact form available.
2. **A published library.** Where its consumers need a version range to resolve dependencies, follow the ecosystem's convention.
3. **A repository configures otherwise.** An established project convention wins.

## Consequences

Positive:

- Builds are reproducible, and every version change is visible in history.

Trade-offs:

- Fixes, including security fixes, arrive only when the version is updated, so updates need to be automated or done regularly.

## Implementation checklist

1. Check every new or changed dependency declaration for an exact version.
2. Look up the current version instead of guessing one.
3. Do not change unrelated existing declarations unless asked.
