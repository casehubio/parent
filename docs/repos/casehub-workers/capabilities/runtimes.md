---
capability: worker-runtimes
repo: casehub-workers
audience: consumer
status: production
---

# Worker Transport Runtimes

## What It Does

Seven transport backends for dispatching case steps to external execution environments. Each module translates a CaseHub worker dispatch into the target runtime's protocol and fires completion when done. Unified fault pipeline with transport-specific classification ensures consistent retry behaviour across all backends.

## Key Types

| Type | Package | Purpose |
|------|---------|---------|
| `WorkerRuntime` | `io.casehub.workers.common` | Lifecycle SPI: initialize, shutdown, capabilities, status (PENDING/RUNNING/FAULTED/STOPPED) |
| `WorkerExecutionManager` | `io.casehub.engine.common` | Engine integration SPI: submit dispatches, supports() routing, active work count |
| `AsyncWorkerCompletionRegistry` | `io.casehub.workers.common` | In-memory pending completion store with stale expiry |
| `WorkerFaultHandler` | `io.casehub.workers.common` | Shared fault pipeline: persist, classify, count, retry-or-exhaust |
| `WorkerCapabilityResolver<T>` | `io.casehub.workers.common` | Tenancy-aware endpoint resolution SPI with 3-tier fallback |

## Transport Backends

| Module | Worker Type | Transport | Completion Model |
|--------|-----------|-----------|-----------------|
| `workers-http` | `http` | Vert.x WebClient, sync/async, 3-tier endpoint resolution | Sync response or REST callback |
| `workers-camel` | `camel` | Apache Camel custom `casehub:` URI, 300+ connectors | Camel exchange completion |
| `workers-mcp` | `mcp` | Streamable HTTP, `tools/list` discovery, session management | JSON + SSE dual parsing |
| `workers-github-actions` | `github-actions` | `workflow_dispatch` + `repository_dispatch` REST APIs | Fire-and-forget on 204 |
| `workers-script` | `script` | ProcessBuilder subprocess, stdin JSON delivery | Exit code + stdout parsing |
| `workers-k8s` | `k8s` | fabric8 client, Job creation, SharedIndexInformer watch | Watch-based with label recovery |
| `workers-scenario` | `scenario` | GraphQL dispatch to casehub-pages scenario executor | REST callback |

## Quick Start

```xml
<!-- Add any worker module to activate it -->
<dependency>
    <groupId>io.casehub</groupId>
    <artifactId>casehub-workers-http</artifactId>
</dependency>
```

All modules activate by classpath presence. `CompositeWorkerExecutionManager` in engine-runtime auto-discovers backends via the `@WorkerBackend` CDI qualifier.

## How It Fits

- **Engine** dispatches work via `WorkerExecutionManager.submit()` — the composite manager routes to the right backend
- **Worker** (casehub-worker) defines the primitives: Worker, Capability, WorkerFunction
- **Platform** EndpointRegistry provides Tier 3 endpoint resolution for HTTP, MCP, and Scenario backends

*Source: [workers consumer guide](../consumer-guide.md) §Module Structure*
