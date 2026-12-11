---
capability: agentic-orchestration
repo: casehub-agency
audience: consumer
status: production
upcoming: intentnormaliser-capability (agency#610), nlp-pattern-migration (agency#602)
---

# Agentic Orchestration

## What It Does

Composable multi-agent orchestration framework with five independently swappable SPIs — routing, decomposition, activation, aggregation, and termination. Eight topology patterns ship out of the box. All expressible in Java DSL, YAML, or annotations. Deterministic enterprise infrastructure where LLMs are one strategy these engines can invoke, not the decision-maker that holds them together.

## Key Types

| Type | Package | Purpose |
|------|---------|---------|
| `Patterns` | `io.casehub.agency.core.orchestration.pattern` | Entry point DSL: `Patterns.supervisor()`, `.sequence()`, `.loop()`, `.parallel()`, `.voting()`, `.debate()`, `.conditional()`, `.htn()` |
| `RoutingStrategy<T>` | `io.casehub.agency.core.orchestration.routing` | Who does the work — FirstMatch, RoundRobin, Sequential, LlmSelected |
| `DecompositionStrategy<T>` | `io.casehub.agency.core.orchestration.decomposition` | How to break work apart — Identity, Static, ForwardReasoning (SHOP), LLM, Hybrid, GOAP, Heuristic |
| `AggregationStrategy<T>` | `io.casehub.agency.core.orchestration.aggregation` | How to combine results — PassThrough, CollectAll, MajorityVote, Auction |
| `TerminationCondition<T>` | `io.casehub.agency.core.orchestration.termination` | When to stop — GoalReached, MaxIterations, JudgeConvergence, composable via `or()`/`and()` |
| `ExecutionModel<T>` | `io.casehub.agency.core.orchestration.execution` | Compiled topology: carries pattern type, all SPIs, listeners, failure policy, backend |
| `PatternModel` | `io.casehub.agency.orchestration.model` | Canonical model: 9 per-topology sealed variants, `PatternModelCompiler` → `ExecutionModel` |

## Topology Patterns

| Pattern | Use When |
|---------|----------|
| **Supervisor** | One agent coordinates, delegates to specialists |
| **Sequence** | Ordered pipeline — output of one feeds the next |
| **Loop** | Iterative refinement with exit conditions |
| **Parallel** | Independent tasks executed concurrently |
| **Voting** | Multiple agents vote, majority wins |
| **Debate** | Structured deliberation with convergence detection |
| **Conditional** | Branch selection based on predicate evaluation |
| **HTN** | Hierarchical task network decomposition |

## Quick Start (Java DSL)

```java
var model = Patterns.supervisor()
    .coordinator(AgentRef.worker("coordinator"))
    .workers(AgentRef.worker("analyst"), AgentRef.worker("reviewer"))
    .routing(new LlmSelectedRouting<>(agentProvider))
    .termination(new MaxIterationsTermination<>(10))
    .build();
```

## Quick Start (YAML)

```yaml
pattern:
  type: debate
  agents:
    - name: analyst
    - name: critic
  termination:
    type: convergence
    threshold: 0.8
  aggregation:
    type: majority-vote
```

## How It Fits

- **Engine** runs patterns inside the `WorkerFunctionHandler` pipeline via `PatternWorkerFunction`
- **Qhorus** channels carry agent communication with speech-act semantics
- **Eidos** provides agent identity descriptors for routing decisions
- **Ledger** records execution audit via `LedgerExecutionListener`
- **Neocortex** CBR provides historical plan traces for routing strategies

## Upcoming

- **IntentNormaliser capability** (agency#610) — namespace bindings and TurnExecutor hook for NLP intent resolution
- **NLP pattern migration** (agency#602) — audit and migrate NLP-adjacent patterns to platform normalisation SPIs

*Source: [agency consumer guide](../consumer-guide.md) §Composable Orchestration Patterns*
