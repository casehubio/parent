---
capability: planning
repo: casehub-engine
audience: consumer
status: production
in-progress: engine-planning module extraction (engine#1432, NoosProto)
---

# Planning Strategies

## What It Does

Provides pluggable planning strategies that determine how compound plan items decompose work into ordered steps. Four strategies ship out of the box, ranging from identity (no decomposition) through backward-chaining goal planning to full hierarchical task networks.

Planning is not a fixed pipeline — strategies can be mixed within a single case. A top-level compound might use HTN decomposition while a nested compound uses sequential ordering.

## Key Types

| Type | What it is |
|------|-----------|
| `PlanningStrategy` | SPI — determines child ordering and activation within a `Compound` |
| `Compound` | Container plan item with children, strategy, `CompletionSemantics`, `DispatchMode` |
| `CompletionSemantics` | Sealed: `All`, `MofN(m, n)`, `FirstWins` |
| `DispatchMode` | `ORCHESTRATED` (imperative control loop) or `CHOREOGRAPHED` (event-reactive) |
| `GOAPPlanner` | Backward-chaining goal-oriented action planning |
| `HTNDecompositionStrategy` | Hierarchical Task Network — recursive decomposition with DAG cycle validation |

## Available Strategies

| Strategy | When to use |
|----------|------------|
| **Identity** | No decomposition — children execute as-is |
| **Sequential** | Fixed ordering — children execute one after another |
| **GOAP** | Backward-chaining from goal state — when the action sequence isn't known in advance |
| **HTN** | Hierarchical decomposition — when tasks break down into sub-tasks recursively |
| **DAG** | Dependency-aware parallel execution |

## How It Fits

- **Compounds** are the container that planning strategies operate on — each compound declares its strategy
- **Case lifecycle** uses planning to structure how bindings activate within compound scopes
- **Agency** decomposition strategies (GOAP, HTN) in the agentic orchestration layer delegate to these same planning primitives
- **DesiredState** `TransitionPlanner` uses a related BFS planning approach for reconciliation

## Coming Next

- **engine-planning module extraction** (engine#1432) — the planning module is being extracted from engine-api into a standalone `casehub-engine-planning` artifact. This enables agency and desiredstate to depend on planning without pulling in the full engine. Part of the NoosProto initiative (slot 235).
- **Agency switch** (agency#603) — agency will switch its dependency from engine-api to engine-planning

*Source: [engine consumer guide](../consumer-guide.md) §Compound PlanItemDefinition Hierarchy*
