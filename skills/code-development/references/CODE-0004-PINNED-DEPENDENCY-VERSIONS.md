# CODE-0004: Dependencies Use Pinned Versions

- Status: Approved
- Date: 2026-12-19

## Context

A dependency declared with a range, a wildcard, a major-only tag or `latest` can resolve to a different version from one build to the next. A build then changes or breaks without any change in the repository, and the difference is hard to trace or reproduce. An exact tag is not enough either: Git tags and container image tags are mutable, so whoever controls them can point the same version at different code.

## Decision

Every dependency is declared with an exact version. This covers libraries, build and compiler plugins, language runtimes and tools, infrastructure providers and modules, CI actions and tasks, runner images and container images.

### Required design rules

1. Write the full version, not a range, wildcard, major-only tag or `latest`.
2. Where a version is referenced by a mutable tag, reference the immutable identifier instead: the full commit SHA for Git-based references, or the digest for container images. Name the version in a comment behind it. GitHub workflows always do this for actions and reusable workflows from other repositories:

   ```yaml
   - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
   ```

3. Commit the lock file where the ecosystem has one. A lock file does not replace an exact version in the declaration.
4. Update versions through reviewed changes, preferably proposed by a tool such as Renovate.

### Exceptions

1. **The platform offers nothing more exact.** For example, Azure Pipelines tasks are referenced by major version only, and hosted runner images only by a label such as `ubuntu-26.04`. Use the most exact form available.
2. **A published library.** Where its consumers need a version range to resolve dependencies, follow the ecosystem's convention.
3. **A repository configures otherwise.** An established project convention wins.

## Consequences

Positive:

- Builds are reproducible, and every version change is visible in history.

Trade-offs:

- Commit SHAs and digests are unreadable on their own, so the version comment has to be kept in step with them.
- Fixes, including security fixes, arrive only when the version is updated, so updates need to be automated or done regularly.

## Implementation checklist

1. Check every new or changed dependency declaration for an exact version.
2. For mutable tags, use the commit SHA or digest with the version as a comment.
3. Look up the current version and its SHA or digest instead of guessing them.
4. Do not change unrelated existing declarations unless asked.
