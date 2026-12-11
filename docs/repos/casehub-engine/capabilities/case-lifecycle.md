---
capability: case-lifecycle
repo: casehub-engine
audience: consumer
status: production
---

# Case Lifecycle

## What It Does

Defines and executes multi-step adaptive case plans using a Blackboard Architecture (Hayes-Roth, 1985) with CMMN terminology. Cases are declared in YAML or Java — the engine coordinates workers (AI agents, humans) via bindings, goals, milestones, and completion conditions. All handlers run on virtual threads (Java 21).

Unlike fixed DAG workflows, cases adapt to changing conditions. Plan items activate reactively based on blackboard state, not on predecessor completion. This makes CaseHub suitable for domains where the execution path isn't known in advance.

## Key Types

| Type | What it is |
|------|-----------|
| `CaseDefinition` | Declarative case model — namespace, name, workers, bindings, goals, milestones, completion |
| `CasePlanModel` | Runtime plan state tracked by `BlackboardRegistry` — active plan items and their status |
| `PlanItem` | Individual work unit within a case — transitions through PENDING → RUNNING → terminal |
| `PlanItemStatus` | 9-status lifecycle with `isTerminal()` / `isActive()` |
| `CaseStatus` | 7-status case lifecycle: STARTING, RUNNING, WAITING, SUSPENDED, COMPLETED, FAULTED, CANCELLED |
| `Binding` | Maps a capability to a worker, sub-case, human task, or signal — with context writes and trigger conditions |
| `GoalExpression` | Composed goal trees for case completion — `allOf(Goal...)`, `anyOf(Goal...)`, `goal(String)` |
| `Compound` | Container plan item with children, planning strategy, and completion semantics (All, MofN, FirstWins) |

## Quick Start

```yaml
# META-INF/casehub/cases/my-case.yaml
namespace: myapp
name: incident-response
version: 1
capabilities:
  - triage
  - investigate
  - resolve
workers:
  - name: auto-triage
    capabilities: [triage]
bindings:
  - capability: triage
    trigger: { contextChange: {} }
  - capability: investigate
    trigger: { contextChange: { filter: ".triageComplete == true" } }
  - capability: resolve
    trigger: { contextChange: { filter: ".investigationComplete == true" } }
completion:
  success:
    allOf:
      - goal: triaged
      - goal: investigated
      - goal: resolved
goals:
  - name: triaged
    expression: ".triageComplete == true"
  - name: investigated
    expression: ".investigationComplete == true"
  - name: resolved
    expression: ".resolutionComplete == true"
```

## How It Fits

- **Workers** execute case bindings — either automated (`casehub-worker`) or human (`casehub-work`)
- **Ledger** captures case lifecycle events as tamper-evident audit entries
- **Qhorus** provides agent communication channels within case execution
- **Agency** provides orchestration topologies (supervisor, debate, voting) that compose with case plans
- **RAS** detects situations that trigger new case creation

## Coming Next

- **engine-planning module extraction** (engine#1432, NoosProto) — extracting planning into a standalone module for reuse by agency and desiredstate

*Source: [engine consumer guide](../consumer-guide.md) §CaseDefinition, §CasePlanModel*
