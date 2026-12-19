# CR-0007 — Define A Diagram Design Language

## Status

Draft

## Summary

Diagrams have no shared visual language, so shapes and colors have to be agreed again for every diagram. Add CODE-0005 to the `code-development` skill as the single source for how Mermaid flowcharts mark containers, triggers, workflows, files, data stores and tools, and have both diagram-producing skills point to it. Released as plugin version 2.2.0.

## Spec Changes

### [`skills/code-development/SKILL.md`](../../skills/code-development/SKILL.md)

#### Added — CODE-0005 — Diagram Design Language

Diagrams in markdown are written in Mermaid. In flowcharts, each kind of node has one shape and one color:

| Kind | Meaning | Shape | Mermaid syntax | Color |
|---|---|---|---|---|
| Container | Something that holds other nodes, for example a repository | Dashed box with rounded corners | `subgraph` with class `container` | No fill, gray border |
| Trigger | What starts a flow: a schedule, an event or a person's action | Pill | `id(["Label"]):::trigger` | Magenta border |
| Workflow | Automation that runs: a pipeline, workflow or job | Hexagon | `id{{"Label"}}:::workflow` | Orange border |
| File | A file, or several files with shape `docs` | Page with a wavy edge | `id@{ shape: doc, label: "Label" }` with class `file` | Teal border |
| Data store | A database or other place that keeps data | Cylinder | `id[("Label")]:::store` | Cyan border |
| Tool | A tool, app, service or what one produces | Rounded box | `id("Label"):::tool` | Purple border |

Each flowchart declares the classes it uses, copied from this block:

```text
classDef trigger fill:#27224A,stroke:#E36BEF,stroke-width:2px,color:#FFFFFF
classDef workflow fill:#27224A,stroke:#F59A45,stroke-width:2px,color:#FFFFFF
classDef file fill:#27224A,stroke:#3FD4BE,stroke-width:2px,color:#FFFFFF
classDef store fill:#27224A,stroke:#4CC9F0,stroke-width:2px,color:#FFFFFF
classDef tool fill:#27224A,stroke:#A78BFA,stroke-width:2px,color:#FFFFFF,rx:6,ry:6
classDef container fill:none,stroke:#878787,stroke-dasharray:5 4,rx:12,ry:12
```

Further rules:

- Every node has the same navy fill and white text, so it looks the same in light and dark themes. The border color marks the kind.
- Shape carries the kind as well as color, so a diagram still reads without color.
- A node that fits no kind is a plain rounded box without a class. A new kind is added to CODE-0005 before it is used.
- Other diagram types, such as `sequenceDiagram` or `classDiagram`, keep Mermaid's default style.
- A repository's own diagram convention wins.

The `description` of the skill also names diagrams, so that the skill applies when one is drafted.

### [`skills/spec-driven-development/SKILL.md`](../../skills/spec-driven-development/SKILL.md)

#### Modified — Design Template — Architecture

**Before:** the template names the Mermaid diagram types to use and no style.

**After:** the template also says that flowcharts follow CODE-0005 of the `code-development` skill. Its `[(...)]` shape for persistence nodes is the data store shape of CODE-0005.

## Companion Document Changes

- `skills/code-development/references/CODE-0005-DIAGRAM-DESIGN-LANGUAGE.md` — new record with the table, the class block, the rules, one example and an implementation checklist.
- `README.md` — mention diagrams in the skill's summary.

## Major Technical Decisions

**Decision:** The design language is a record in `code-development`, not a skill of its own.

**Rationale:** That skill already covers markdown and applies whenever markdown is edited, so diagrams get the rules without a second skill to load.

**Alternatives considered:** A `diagram-development` skill, worth splitting out once there is more than one record. A copy in each repository, which would drift.

## Impact

Plugin version moves from 2.1.0 to 2.2.0 in `plugin.json` and both version fields of `.github/plugin/marketplace.json`. Existing diagrams are not restyled by this change.

Mermaid on GitHub cannot import styles, so every diagram repeats the class definitions, and a changed color has to be applied to existing diagrams by hand.

## Open Questions

- The `@{ shape: doc }` syntax needs a recent Mermaid version. [MERMAID-TEST](../MERMAID-TEST.md) checks every shape on GitHub before CODE-0005 is written. If GitHub does not render the page shape, a classic shape for files has to be chosen.

## Related

- [CR-0006](./CR-0006-PINNED-DEPENDENCY-VERSIONS.md)
