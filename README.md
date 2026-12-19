# Agent Plugin

A single, agent-agnostic [Agent Plugin](https://agent-plugins.org/) — an open, vendor-neutral package format for reusable AI agent components. This plugin bundles a set of [Agent Skills](https://agentskills.io/specification), each covering one convention or workflow, so any Agent Plugins-compatible client (GitHub Copilot, or others) can discover and load them consistently.

## Installing

```mermaid
flowchart TD
  claude("Claude Code"):::tool
  copilot("Copilot CLI"):::tool
  subgraph repo[agent-plugin]
    claudeMarket@{ shape: doc, label: ".claude-plugin/marketplace.json" }
    copilotMarket@{ shape: doc, label: ".github/plugin/marketplace.json" }
    plugin@{ shape: docs, label: "plugin.json and skills/" }
  end
  claude --> claudeMarket --> plugin
  copilot --> copilotMarket --> plugin
  class claudeMarket,copilotMarket,plugin file
  class repo container
  classDef file fill:#27224A,stroke:#3FD4BE,stroke-width:2px,color:#FFFFFF
  classDef tool fill:#27224A,stroke:#A78BFA,stroke-width:2px,color:#FFFFFF,rx:6,ry:6
  classDef container fill:none,stroke:#878787,stroke-dasharray:5 4,rx:12,ry:12
```

### GitHub Copilot CLI

Copilot CLI is deprecating direct repo/URL/path plugin installs in favor of marketplace-based installs, so register this repository as a marketplace first, then install the plugin from it:

```sh
copilot plugin marketplace add janjaali/agent-plugin
copilot plugin install janjaali-agent-plugin@janjaali-agent-plugin
```

`.github/plugin/marketplace.json` is what makes `marketplace add` work — it's a Copilot CLI-specific discovery file, not part of the Agent Plugins specification (see [Why `marketplace.json`?](#why-marketplacejson) below). Its single entry points at `.` (the repository root), since this repository is one plugin, not a catalog of several.

### Claude Code

Register this repository as a marketplace, then install the plugin from it:

```sh
claude plugin marketplace add janjaali/agent-plugin
claude plugin install janjaali-agent-plugin@janjaali-agent-plugin
```

`.claude-plugin/marketplace.json` is Claude Code's discovery file. Like the Copilot CLI one, it points at the repository root. It sets no version, as Claude Code takes it from `plugin.json`.

### Other Agent Plugins-compatible clients

Any client that implements the Agent Plugins specification can load this repository directly as a plugin — point it at the repository root, where `plugin.json` lives.

## Skills

- `skills/code-development` — general conventions for markdown and code (`skills/code-development/references/`): uppercase markdown filenames, no hard-wrapped prose, structure, doc comments, why-comments, ~80-column line widths, no trailing commas, pinned dependency versions, and a shared design language for Mermaid diagrams.
- `skills/git-development` — git conventions for agents (`skills/git-development/references/`): the agent commits and pushes only when asked (staging only the files it modified), and commit messages have a period-terminated subject plus a detailed body.
- `skills/scala-development` — Scala conventions (`skills/scala-development/references/`) for test structure, file hygiene, sequence literal style, exhaustive pattern matching, HOCON comment syntax, and validation object return types.
- `skills/spec-driven-development` — a spec-driven development workflow producing SPEC.md and companion documents (DESIGN.md, DOMAIN.md, DATABASE.md, KAFKA.md, CONVENTIONS.md).

## Repository structure

```text
plugin.json                       # Agent Plugins manifest ($schema: https://agent-plugins.org/schemas/1.0.0/plugin.schema.json)
skills/<skill-name>/SKILL.md      # Skill definition (YAML frontmatter: name, description)
skills/<skill-name>/...           # Optional supporting files (for example, references/ with ADRs for code-development, git-development and scala-development)
.github/plugin/marketplace.json   # Copilot CLI marketplace wrapper, not part of the Agent Plugins spec
.claude-plugin/marketplace.json   # Claude Code marketplace wrapper, not part of the Agent Plugins spec
docs/changes/CR-NNNN-*.md         # Change Records for every change to a skill or its references
renovate.json5                    # Opts in to dependency updates by janjaali/renovate-github-actions
```

This repository is a single plugin, not a marketplace of plugins — `plugin.json` sits at the repository root and every skill is a subdirectory of `skills/`.

## Adding or changing a skill

1. Add a subdirectory under `skills/<skill-name>/` with a `SKILL.md` file (YAML frontmatter with `name` and `description`, followed by the skill's instructions).
2. Keep the `description` specific enough that a client can determine when the skill applies.
3. Put supporting files in a `references/` subfolder next to the skill's `SKILL.md`, and link each from `SKILL.md` with a one-line summary. Write every reference as an ADR named with a skill-specific prefix and number (for example `CODE-0001-...`, `SCALA-0001-...`, `GIT-0001-...`).
4. Follow the `code-development` skill's conventions in this repository too — for example, avoid hard-wrapping markdown prose.
5. Before changing a skill or its references, write a Change Record in `docs/changes/` as defined by the `spec-driven-development` skill (`CR-NNNN-<UPPER-KEBAB-TITLE>.md`) and get it approved. Mark it `Implemented` in the commit that makes the change.
6. Bump the plugin version for every change to a skill or its references, and name the new version in the Change Record (see [Versioning](#versioning)).

## Versioning

Clients may detect plugin updates by comparing version numbers, so a change to a skill or its references that keeps the old version may not reach existing installations. Follow [Semantic Versioning](https://semver.org/):

- **Major** — breaking changes, such as removing or renaming a skill or changing a convention in a way that invalidates existing work.
- **Minor** — new skills or new backward-compatible capabilities in an existing skill.
- **Patch** — wording fixes and clarifications that do not change behavior.

Keep the version identical in all three places in the same commit as the change:

- `version` in `plugin.json`.
- `metadata.version` in `.github/plugin/marketplace.json`.
- `plugins[0].version` in `.github/plugin/marketplace.json`.

The `Verify versions` GitHub Actions workflow fails when these differ, or when a `v*` tag does not name the version.

## Releasing

After the version-bump commit is pushed to `main`, publish a release for it:

1. Tag the commit with the version prefixed by `v` and push the tag: `git tag -a v<version> -m "Release <version>"`, then `git push origin v<version>`.
2. Create the GitHub release from that tag with `gh release create v<version> --title "v<version>" --notes "<notes>" --verify-tag --latest`. Summarize the changes in the notes and link the Change Records in `docs/changes/` that went into the release.

## Why `marketplace.json`?

The [Agent Plugins specification](https://agent-plugins.org/specification) defines only the portable plugin package itself (`plugin.json`, `skills/`, `mcp.json`); it explicitly leaves distribution, installation, and discovery to each client. A marketplace index format isn't standardized yet — it's an open, unresolved proposal in the spec's own discussion tracker. The two `marketplace.json` files here exist solely so that GitHub Copilot CLI (`.github/plugin/`) and Claude Code (`.claude-plugin/`) can register and browse this repository as a marketplace; they have no bearing on the plugin's portability or spec conformance.
