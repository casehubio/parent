# CaseHub API Reference

> Machine-generated API documentation for LLM and RAG consumption.
> Each repo's API reference is generated from source by jmarkdoc
> (Java) or TypeDoc (TypeScript). This index links to all available
> API references.
>
> **CI automation:** Each repo has `generate-api-docs.yml` — regenerates
> on push to main when Java source changes. Synced to parent via
> `guide-sync.yml`.

## Per-Repo API References

### Foundation

| Repo | Types | API Surface | Reference |
|------|-------|------------|-----------|
| **engine** | 247 | CaseDefinition, AgentRoutingStrategy, bindings, goals, planning SPIs, routing, mesh, oversight | [API](../repos/casehub-engine/api/) |
| **work** | 63 | WorkItem lifecycle, WorkerSelectionStrategy, SLA, delegation, queues, progress | [API](../repos/casehub-work/api/) |
| **eidos** | 92 | AgentDescriptor, CapabilityHealth, SystemPromptRenderer, vocabulary, graph | [API](../repos/casehub-eidos/api/) |
| **qhorus** | 142 | ChannelManager, MessageDispatcher, Commitment, projections, OTel tracing | [API](../repos/casehub-qhorus/api/) |
| **ledger** | 20 | LedgerEntry, attestation, EigenTrust, GDPR erasure, KMS signing | [API](../repos/casehub-ledger/api/) |
| **worker** | 20 | Worker, Capability, WorkerFunction, WorkerResult, WorkerScope | [API](../repos/casehub-worker/api/) |
| **neocortex** | 225 | InferenceModel, CaseRetriever, RAG pipelines, CBR, agent memory | [API](../repos/casehub-neocortex/api/) |
| **platform** | 39 | CurrentPrincipal, PreferenceProvider, notifications, expressions, ACL | [API](../repos/casehub-platform/api/) |
| **agency** | 253 | Agentic orchestration, conversation protocol, routing strategies, summarisation | [API](../repos/casehub-agency/api/) |

### Infrastructure

| Repo | Types | API Surface | Reference |
|------|-------|------------|-----------|
| **ras** | 57 | Ganglion, SituationDefinition, event correlation, case triggers | [API](../repos/casehub-ras/api/) |
| **desiredstate** | 84 | DesiredStateGraph, GoalCompiler, NodeProvisioner, FaultPolicy | [API](../repos/casehub-desiredstate/api/) |
| **ops** | 136 | InfraNodeSpec, EvidenceCollector, compliance, deployment goals | [API](../repos/casehub-ops/api/) |
| **iot** | 53 | DeviceRegistry, DeviceProvider, Matter-aligned, SSE streaming | [API](../repos/casehub-iot/api/) |
| **connectors** | 90 | Connector, ChatPlatform, InboundConnector, ConnectorRegistry, lifecycle SPIs | [API](../repos/casehub-connectors/api/) |
| **workers** | 25 | WorkerRuntime, fault pipeline, dispatch SPIs | [API](../repos/casehub-workers/api/) |
| **claudony** | 15 | Fleet management, terminal orchestration, worker runtime | [API](../repos/claudony/api/) |
| **openclaw** | 15 | DirectCallBridge, OversightGateService, McpDomain | [API](../repos/casehub-openclaw/api/) |
| **langchain4j** | 32 | Governance, audit bridge, template system | [API](../repos/casehub-langchain4j/api/) |

### Applications

| Repo | Types | API Surface | Reference |
|------|-------|------------|-----------|
| **devtown** | 101 | PR review, merge queue, trust dimensions, MCP resolvers | [API](../repos/casehub-devtown/api/) |
| **aml** | 64 | Investigation, compliance, risk classification | [API](../repos/casehub-aml/api/) |
| **clinical** | 65 | Clinical decision support, adverse events, CBR | [API](../repos/casehub-clinical/api/) |
| **life** | 54 | Personal automation, household management | [API](../repos/casehub-life/api/) |
| **soc** | 17 | Security operations, alert triage | [API](../repos/casehub-soc/api/) |
| **fsitrading** | 11 | Financial services trading | [API](../repos/casehub-fsitrading/api/) |
| **drafthouse** | 37 | Contract drafting, debate sessions, review pipelines | [API](../repos/casehub-drafthouse/api/) |
| **quarkmind** | 40 | Strategy archetypes, game AI, coaching pipeline | [API](../repos/quarkmind/api/) |
| **chat-app** | 16 | Chat workbench, WebSocket protocol | [API](../repos/casehub-chat-app/api/) |
| **scaffold** | 75 | Reference deployment template | [API](../repos/casehub-scaffold/api/) |

**Total: 2,082 types across 28 repos**

### TypeScript (pending TypeDoc generation)

| Repo | Packages | Surface | Status |
|------|----------|---------|--------|
| **pages** | 37 | Web component framework, data pipelines, design tokens | Needs TypeDoc |
| **mosaic** | 10 | 60 shared domain UI components | Needs TypeDoc |

## Cross-Repo SPI Implementations

[cross-repo-implementations.md](cross-repo-implementations.md) — 94 SPIs with
implementations across multiple repos. Updated when repos are synced.

## Relationship to Other Docs

- **Consumer guides** (`docs/repos/*/consumer-guide.md`) — explain *when* and *why* to use each API
- **This reference** (`docs/repos/*/api/`) — documents *what* the exact signatures and types are
- **Capability chunks** (`docs/repos/*/capabilities/`) — focused RAG chunks per capability
- **Cross-repo implementations** — shows *who else* implements each SPI
- **Business briefs** (`docs/brief/`) — business-readable capability narratives
