---
capability: reconciliation
repo: casehub-desiredstate
audience: consumer
status: production
in-progress: goal-playbook unification (desiredstate#249, slot 234)
---

# Desired State Reconciliation

## What It Does

Follows the Kubernetes controller pattern — desired state is declarative, actual state is observed, the runtime closes the gap continuously. But unlike Kubernetes, nodes can require human approval or human provisioning, and transition plans can delegate to casehub-engine as CaseDefinitions with Serverless Workflow phases.

The framework is domain-agnostic. It provides graph management, topological transition planning, fault policy, drift policy, CBR-driven self-healing, and reconciliation orchestration. Domain-specific concerns — what a "node" means, how to provision it, how to observe state — are injected via SPIs.

Three declaration surfaces: annotations (`@DesiredState`, `@Node`, `@DependsOn`), YAML (`META-INF/desiredstate/*.yaml`), and TypeScript (`@casehub/desiredstate` SDK). All three produce the same `GoalCompiler` CDI beans at build time.

## Key Types

| Type | What it is |
|------|-----------|
| `DesiredStateGraph` | Immutable DAG of `DesiredNode` instances — versioned, composable, overlayable |
| `GoalCompiler<G>` | SPI — translates domain goals into graph representation. Returns `SingleGraph` or `Lifecycle(List<Phase>)` |
| `NodeProvisioner` | SPI — provision/deprovision/suspend/resume per node type |
| `ActualStateAdapter` | SPI — reads current reality from domain sources |
| `ReconciliationLoop` | Event-driven per-tenant loop — detects drift, plans transitions, executes, retries |
| `TransitionPlanner` | Topological BFS planner — removals (leaves first) then additions (roots first) |
| `FaultPolicy` | SPI — mutate graph in response to faults (escalation tiers, review nodes) |
| `DriftPolicy` | SPI — pre-planning drift filter with exemption support |
| `LifecycleManager` | Multi-phase orchestration with CAS — start, stop, updateDesired |

## Quick Start

```yaml
# META-INF/desiredstate/my-infrastructure.yaml
namespace: myapp
name: web-stack
nodes:
  database:
    type: postgres
    spec: { version: "16", storage: "100Gi" }
  api-server:
    type: container
    spec: { image: "myapp/api:latest", replicas: 3 }
    dependsOn: [database]
  load-balancer:
    type: dns-record
    spec: { target: "api-server", healthCheck: true }
    dependsOn: [api-server]
```

## How It Fits

- **Engine** provides case-backed execution for complex transitions via `CaseTransitionExecutor`
- **Work** provides human approval lifecycle for gated nodes via `WorkItemPendingApprovalHandler`
- **RAS** receives drift and fault events via `casehub-desiredstate-ras` adapter
- **Ops** implements CaseHub-specific SPIs (deployment, container, compliance node types)
- **Plugins** enable zero-Java resource types — complete lifecycle in YAML with step primitives
- **Bridges** connect to external infrastructure: Terraform/OpenTofu (gRPC v5/v6), Ansible (CLI)
- **CBR** provides self-healing — retrieve past successful configurations, adapt, apply

## Coming Next

- **Goal-playbook unification** (desiredstate#249, slot 234) — consolidating GOAP planner with playbook step execution for unified goal achievement
- **Resolution candidates API** (desiredstate#277) — `GoalRegistry.resolutionCandidates()` for all providers with availability status
- **NoosProto connector** (connectors#424) — minimal MCP server bridging NoosProto goals to desiredstate

*Source: [desiredstate consumer guide](../consumer-guide.md) §Key Abstractions*
