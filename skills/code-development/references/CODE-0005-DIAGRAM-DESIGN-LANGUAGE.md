# CODE-0005: Diagrams Use One Design Language

- Status: Approved
- Date: 2026-12-19

## Context

Without a shared visual language, shapes and colors are chosen anew for every diagram, so the same kind of thing looks different from one document to the next and readers cannot rely on what they see. Mermaid renders in markdown on GitHub without any installation, but it cannot import styles from another file.

## Decision

Diagrams in markdown are written in Mermaid. In flowcharts, each kind of node has one shape and one color.

| Kind | Meaning | Shape | Mermaid syntax | Color |
|---|---|---|---|---|
| Container | Something that holds other nodes, for example a repository | Dashed box with rounded corners | `subgraph` with class `container` | No fill, gray border |
| Trigger | What starts a flow: a schedule, an event or a person's action | Pill | `id(["Label"]):::trigger` | Magenta border |
| Workflow | Automation that runs: a pipeline, workflow or job | Hexagon | `id{{"Label"}}:::workflow` | Orange border |
| File | A file, or several files with shape `docs` | Page with a wavy edge | `id@{ shape: doc, label: "Label" }` with class `file` | Teal border |
| Data store | A database or other place that keeps data | Cylinder | `id[("Label")]:::store` | Cyan border |
| Tool | A tool, app, service or what one produces | Rounded box | `id("Label"):::tool` | Purple border |

### Required design rules

1. Declare the classes a flowchart uses, copied from this block:

   ```text
   classDef trigger fill:#27224A,stroke:#E36BEF,stroke-width:2px,color:#FFFFFF
   classDef workflow fill:#27224A,stroke:#F59A45,stroke-width:2px,color:#FFFFFF
   classDef file fill:#27224A,stroke:#3FD4BE,stroke-width:2px,color:#FFFFFF
   classDef store fill:#27224A,stroke:#4CC9F0,stroke-width:2px,color:#FFFFFF
   classDef tool fill:#27224A,stroke:#A78BFA,stroke-width:2px,color:#FFFFFF,rx:6,ry:6
   classDef container fill:none,stroke:#878787,stroke-dasharray:5 4,rx:12,ry:12
   ```

2. Keep fill and text color together, so a node stays readable in light and dark themes. The border color marks the kind.
3. Use the shape of the kind along with its color, so a diagram still reads without color.
4. Draw a node that fits no kind as a plain rounded box without a class. Add a new kind to this record before using it.
5. Keep Mermaid's default style for other diagram types, such as `sequenceDiagram` or `classDiagram`.

### Exceptions

1. **A repository configures otherwise.** Its own diagram convention wins.

## Example

```mermaid
flowchart TD
  schedule(["Schedule"]):::trigger --> run{{"Update workflow"}}:::workflow
  subgraph repo[Repository]
    config@{ shape: doc, label: "config.yml" }
  end
  config --> run
  run --> database[("Database")]:::store
  run --> requests("Pull requests"):::tool
  class config file
  class repo container
  classDef trigger fill:#27224A,stroke:#E36BEF,stroke-width:2px,color:#FFFFFF
  classDef workflow fill:#27224A,stroke:#F59A45,stroke-width:2px,color:#FFFFFF
  classDef file fill:#27224A,stroke:#3FD4BE,stroke-width:2px,color:#FFFFFF
  classDef store fill:#27224A,stroke:#4CC9F0,stroke-width:2px,color:#FFFFFF
  classDef tool fill:#27224A,stroke:#A78BFA,stroke-width:2px,color:#FFFFFF,rx:6,ry:6
  classDef container fill:none,stroke:#878787,stroke-dasharray:5 4,rx:12,ry:12
```

## Consequences

Positive:

- A shape or color means the same in every diagram.

Trade-offs:

- Every diagram repeats the class definitions, and a changed color has to be applied to existing diagrams by hand.
- The page shapes need a recent Mermaid version. GitHub renders them, other viewers may not.

## Implementation checklist

1. Check that every flowchart node has the shape and class of its kind.
2. Check that the class definitions match the block above.
3. Do not restyle unrelated existing diagrams unless asked.
