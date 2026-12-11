---
capability: worker-api
repo: casehub-worker
audience: consumer
status: production
---

# Worker Primitives

## What It Does

Defines the identity, function, and capability vocabulary for automated workers. This is the peer of `casehub-work` — while work owns human task lifecycle, worker owns the primitives for automated task execution. Extracted from engine-api so that Workers are a shareable foundation primitive — desiredstate and other consumers can depend on worker-api without pulling in the full engine.

## Key Types

| Type | What it is |
|------|-----------|
| `Worker` | Named automated task — function + capabilities + execution policy |
| `WorkerFunction<T, R>` | Typed function interface — `Sync`, `Async` (returns `Uni<R>`), `Exchange` variants |
| `Capability` | Named capability that workers declare support for |
| `WorkerResult<R>` | Execution result with `reasoning` field for decision accountability |
| `WorkerOutcome` | Sealed: `Success(PlannedAction)`, `Declined(reason)`, `Failed(reason)`, `Expired(reason)` |
| `ExecutionPolicy` | Retry and timeout configuration (default: 3 retries) |
| `WorkerScope` | Runtime context passed to worker functions — cast to `WorkerRuntime` for engine methods |

## Quick Start

```java
Worker worker = Worker.builder("auto-triage")
    .capabilityName("triage")
    .function((input, scope) -> {
        String severity = classifySeverity(input);
        return WorkerResult.success(Map.of("severity", severity))
            .withReasoning("Classified based on keyword analysis");
    })
    .build();
```

## How It Fits

- **Engine** dispatches workers via bindings — workers declare capabilities, engine matches them
- **DesiredState** uses worker primitives for reconciliation node provisioning
- **Workers** (casehub-workers) provides 7 transport backends for remote worker execution
- **DefaultWorkerExecutor** in the runtime module adds capability-aware execution with JSON Schema validation, fault tolerance, and OTel instrumentation

*Source: [worker consumer guide](../consumer-guide.md) §Key Types*
