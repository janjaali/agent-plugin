# Mermaid Rendering Test

Temporary page for [CR-0007](./changes/CR-0007-DIAGRAM-DESIGN-LANGUAGE.md). View it on GitHub, in both the light and the dark theme. Delete it once CODE-0005 is written.

## GitHub's Mermaid Version

```mermaid
info
```

## Shapes And Colors

Expected: a dashed container holding a pill, a hexagon, a page, a stack of pages, a cylinder and a rounded box, each in its own color.

```mermaid
flowchart TD
  subgraph box[Container]
    trigger(["Trigger"]):::trigger --> workflow{{"Workflow"}}:::workflow
    workflow --> one@{ shape: doc, label: "File" }
    workflow --> many@{ shape: docs, label: "Files" }
    workflow --> store[("Data store")]:::store
    workflow --> tool("Tool"):::tool
  end
  class one,many file
  class box container
  classDef trigger fill:#27224A,stroke:#E36BEF,stroke-width:2px,color:#FFFFFF
  classDef workflow fill:#27224A,stroke:#F59A45,stroke-width:2px,color:#FFFFFF
  classDef file fill:#27224A,stroke:#3FD4BE,stroke-width:2px,color:#FFFFFF
  classDef store fill:#27224A,stroke:#4CC9F0,stroke-width:2px,color:#FFFFFF
  classDef tool fill:#27224A,stroke:#A78BFA,stroke-width:2px,color:#FFFFFF,rx:6,ry:6
  classDef container fill:none,stroke:#878787,stroke-dasharray:5 4,rx:12,ry:12
```
