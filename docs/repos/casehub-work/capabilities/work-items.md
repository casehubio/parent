---
capability: work-items
repo: casehub-work
audience: consumer
status: production
---

# Human Task Lifecycle (WorkItems)

## What It Does

Provides a human task inbox with an 11-status lifecycle, SLA breach policies, delegation with accept/decline, M-of-N parallel group completion, conflict-of-interest exclusion, conditional named outcomes, hierarchical progress tracking, and audit trail. Usable standalone or integrated with CaseHub engine, Quarkus-Flow, and Qhorus.

A WorkItem is deliberately NOT called "Task" — CNCF Serverless Workflow and CaseHub both have Task concepts with different semantics. WorkItems manage work that waits for a person.

## Key Types

| Type | What it is |
|------|-----------|
| `WorkItemStatus` | 11-status lifecycle: PENDING → ASSIGNED → IN_PROGRESS → terminal. `isTerminal()` / `isActive()` |
| `WorkItemCreateRequest` | Builder for creating work items — scope, types, priority, candidate groups/users, outcomes |
| `WorkerSelectionStrategy` | SPI — pluggable routing: LeastLoaded, ClaimFirst, RoundRobin, SemanticSkillMatch |
| `SlaBreachPolicy` | SPI — 4 claim SLA policies for deadline enforcement |
| `WorkItemRef` | Lightweight reference for cross-module integration |
| `ProgressInstance` | Hierarchical progress tracking with rollup strategies |
| `SpawnPort` | M-of-N group completion with configurable completion semantics |
| `WorkItemTemplate` | Reusable templates for common work item patterns |

## WorkItem Lifecycle

```
PENDING → ASSIGNED → IN_PROGRESS → COMPLETED
                  ↘ DELEGATED ↗        ↘ REJECTED
                  ↘ SUSPENDED ↗        ↘ FAULTED
                                        ↘ CANCELLED
                                        ↘ EXPIRED → ESCALATED
                                        ↘ OBSOLETE
```

Always use `status.isTerminal()` / `status.isActive()` — never enumerate statuses.

## Quick Start

```java
// Create a work item
WorkItemCreateRequest request = WorkItemCreateRequest.builder("review-document")
    .scope("legal/contracts")
    .candidateGroups(List.of("senior-reviewers"))
    .expiresIn(Duration.ofHours(4))
    .outcomes(List.of("approved", "rejected", "needs-revision"))
    .build();

WorkItem item = workItemService.create(request);
```

## How It Fits

- **Engine** delegates human task bindings to work via `casehub-engine-work-adapter`
- **Qhorus** bridges work items to agent channels via `casehub-work-qhorus`
- **Ledger** provides tamper-evident audit via `casehub-work-ledger`
- **Annotations** enable declarative human-in-the-loop: `@HumanApproval`, `@RequiresQuorum`, `@Escalate`, `@SkillMatch`
- **Flow** integrates with Quarkus-Flow workflows via `casehub-work-flow`

*Source: [work consumer guide](../consumer-guide.md) §WorkItem Lifecycle*
