# CaseHub Capability Index

> What can I do with CaseHub? Find the capability, follow the link.
> Each chunk is self-contained with YAML frontmatter for RAG retrieval.
>
> For repo-level overviews, see [consumer-index.md](consumer-index.md).
> For exact type signatures, see [API Reference](api/INDEX.md).
> For the complete platform overview, see [Platform Brief](brief/PLATFORM-BRIEF.md).

---

## Identity & Access

| Capability | What it does | Consumer chunk | Repo |
|------------|-------------|----------------|------|
| Identity & tenancy | CurrentPrincipal, groups, actor types, OIDC | [identity.md](repos/casehub-platform/capabilities/identity.md) | platform |
| Access control | Resource ACL with hierarchy, deny entries, bulk ops | [acl.md](repos/casehub-platform/capabilities/acl.md) | platform |
| Credentials | Outbound endpoint credential resolution | [credentials.md](repos/casehub-platform/capabilities/credentials.md) | platform |

## Orchestration

| Capability | What it does | Consumer chunk | Repo |
|------------|-------------|----------------|------|
| Case lifecycle | Define and execute multi-step case plans | [case-lifecycle.md](repos/casehub-engine/capabilities/case-lifecycle.md) | engine |
| Planning strategies | GOAP, HTN, DAG planning for case execution | [planning.md](repos/casehub-engine/capabilities/planning.md) | engine |
| Work items | Human task inbox with SLA and delegation | [work-items.md](repos/casehub-work/capabilities/work-items.md) | work |
| Worker dispatch | Automated task execution and routing | [worker-api.md](repos/casehub-worker/capabilities/worker-api.md) | worker |
| Desired state | Domain-agnostic reconciliation with human-in-the-loop | [reconciliation.md](repos/casehub-desiredstate/capabilities/reconciliation.md) | desiredstate |
| Three-surface graph declaration | Annotations, YAML, TypeScript with cross-surface rules | — | desiredstate |
| YAML plugins | Complete resource lifecycle in YAML, zero Java knowledge required | — | desiredstate |
| CBR fault learning | Retrieve-adapt-apply-revise on reconciliation outcomes (CloudEvents) | — | desiredstate |

## Communication

| Capability | What it does | Consumer chunk | Repo |
|------------|-------------|----------------|------|
| Notifications | Delivery pipeline (digest/suppress/immediate), subscriptions, SSE | [notifications.md](repos/casehub-platform/capabilities/notifications.md) | platform |
| Speech acts | 11-type taxonomy, commitments, channels, message dispatch, topic projections | [speech-acts.md](repos/casehub-qhorus/capabilities/speech-acts.md) | qhorus |
| EU AI Act compliance | Compliance evidence generation with digital signing (Art.12) | — | qhorus |
| A2A protocol bridge | Google A2A protocol with governance layer | — | qhorus |
| Communication watchdogs | 11 watchdog types detecting coordination pathologies | — | qhorus |

## AI & Knowledge

| Capability | What it does | Consumer chunk | Repo |
|------------|-------------|----------------|------|
| Expressions | JQ + MVEL3 + JEXL3 engines, config/secret injection | [expressions.md](repos/casehub-platform/capabilities/expressions.md) | platform |
| RAG retrieval | Hybrid search (dense + sparse + reranking), corpus ingestion | [rag.md](repos/casehub-neocortex/capabilities/rag.md) | neocortex |
| CBR | Case-based reasoning with typed features, trend detection | [cbr.md](repos/casehub-neocortex/capabilities/cbr.md) | neocortex |
| Agent identity | Structured agent descriptors, capability health, system prompts | [agent-identity.md](repos/casehub-eidos/capabilities/agent-identity.md) | eidos |
| Agent infrastructure | AgentProvider SPI, Claude + LangChain4j, MCP activate/subscribe | [agents.md](repos/casehub-platform/capabilities/agents.md) | platform |
| PDF generation | HTML-to-PDF with PDF/A-2b conformance | [pdf.md](repos/casehub-platform/capabilities/pdf.md) | platform |
| YAML processing | Truthiness, VariableResolver, CsvParser, ForEachExpander | [yaml-core.md](repos/casehub-platform/capabilities/yaml-core.md) | platform |
| TypeScript execution | TsExecutor SPI, JVM-hosted TS evaluation | [ts-core.md](repos/casehub-platform/capabilities/ts-core.md) | platform |
| Signing | Cryptographic signing and verification | [signing.md](repos/casehub-platform/capabilities/signing.md) | platform |
| Simulation framework | Generated CDI decorators, corpus strategies, temporal events, verification | [simulation.md](repos/casehub-platform/capabilities/simulation.md) | platform |
| MCP hierarchical model | Auto-discovered tool registration, landscape aggregation | [mcp.md](repos/casehub-platform/capabilities/mcp.md) | platform |
| Cognitive architecture | Goal cognition (5 phases), OCC emotions, progressive attention, personality calibration | [cognitive-architecture.md](repos/casehub-neocortex/capabilities/cognitive-architecture.md) | neocortex |
| Agent memory | 7 backends, salience ordering, GDPR erasure | — | neocortex |
| Knowledge graph | Thing model, dynamic types, confidence, PAD | — | neocortex |

## Audit & Trust

| Capability | What it does | Consumer chunk | Repo |
|------------|-------------|----------------|------|
| Tamper-evident audit | Merkle MMR ledger, peer attestation, EigenTrust, Bayesian trust scoring | [audit.md](repos/casehub-ledger/capabilities/audit.md) | ledger |
| Document signing | EU DSS 6.2, per-tenant keystores, 4 cloud KMS providers | [signing.md](repos/casehub-platform/capabilities/signing.md) | platform |
| Situational awareness | 5 ganglion types (incl. meta-situations), composable signal architecture | [situational-awareness.md](repos/casehub-ras/capabilities/situational-awareness.md) | ras |
| Meta-situation detection | Situations watching situations with cycle detection and deadlines | — | ras |
| Missed detection | Per-ganglion recall measurement, drift classification | — | ras |
| Situation replay | Deterministic replay using production pipeline for validation | — | ras |

## Data & Preferences

| Capability | What it does | Consumer chunk | Repo |
|------------|-------------|----------------|------|
| Preferences | Scope-hierarchical business config, schema validation | [preferences.md](repos/casehub-platform/capabilities/preferences.md) | platform |
| DataSource alpha network | Rete-style event routing, tenant-scoped registries | [datasource.md](repos/casehub-platform/capabilities/datasource.md) | platform |
| Subject views & labels | Label-path view evaluation, pattern matching, caching | [views.md](repos/casehub-platform/capabilities/views.md) | platform |
| Event streams | Kafka, AMQP, Webhook, Poll, Camel connectors | [streams.md](repos/casehub-platform/capabilities/streams.md) | platform |
| Registration | User store, password credentials, invitation, email verification | [registration.md](repos/casehub-platform/capabilities/registration.md) | platform |

## Shared Patterns

| Capability | What it does | Consumer chunk | Repo |
|------------|-------------|----------------|------|
| Agentic orchestration | 5 SPIs, 8 topologies (supervisor, sequence, loop, parallel, voting, debate, HTN), YAML surface | [orchestration.md](repos/casehub-agency/capabilities/orchestration.md) | agency |
| Conversation protocol | Epistemic common ground, convergence detection, structured deliberation | [conversation.md](repos/casehub-agency/capabilities/conversation.md) | agency |
| Social cognition | 90+ types — mood, drives, narrative identity, goals, emergence, all rendering as PromptSections | — | agency |
| BDI agent intelligence | Beliefs, intentions, coalitions, judgment framework | — | agency |
| Prompt optimisation | Variant generation, few-shot injection, runtime customisation | — | agency |
| Agent memory hygiene | Confidence scoring, integrity checks, retention policies | — | agency |
| Decision narratives | Raw platform signals → human-readable accountability explanations | — | agency |

## Integration & Connectors

| Capability | What it does | Consumer chunk | Repo |
|------------|-------------|----------------|------|
| Chat platforms | Slack, Discord, Teams, SMS, WhatsApp, Signal, email, Calendar | [chat-platforms.md](repos/casehub-connectors/capabilities/chat-platforms.md) | connectors |
| Worker runtimes | 7 transport backends (HTTP, Camel, MCP Streamable HTTP, K8s Job, GitHub Actions, Script, Scenario) | [runtimes.md](repos/casehub-workers/capabilities/runtimes.md) | workers |
| Multi-transport fault pipeline | Transport-specific fault classification converging into unified retry pipeline | — | workers |
| Async completion | Callback security, tenant-aware capability resolution | — | workers |
| K8s restart recovery | Reconstruct dispatch state from Job labels after application restart | — | workers |
| IoT devices | Device abstraction (Matter-aligned), HA + OpenHAB | [devices.md](repos/casehub-iot/capabilities/devices.md) | iot |
| LLM Fleet Management | Declarative pools with auto-scaling, eviction SPI, Micrometer metrics, real-time SSE | — | claudony |
| Remote terminal orchestration | tmux-based fleet federation, circuit breaker, crash recovery | — | claudony |
| @McpDomain tri-channel | Single-source API generation for REST + GraphQL + MCP | — | openclaw |
| Structural completion signaling | Tool-call-first agent completion (ADR-0004), no text classification | — | openclaw |
| Container lifecycle | Podman SPI quad — provisioner, adapter, fault policy, event source | — | ops |
| Self-managing platform | Engine case model operating against own infrastructure | — | ops |
| Adaptive topology | RAS situation-driven recompilation of deployment topology with hysteresis | — | ops |

## UI & Frontend

| Capability | What it does | Consumer chunk | Repo |
|------------|-------------|----------------|------|
| Web components | Data pipelines, push protocol (JDBC + Redis), OKLCH design tokens | [web-components.md](repos/casehub-pages/capabilities/web-components.md) | pages |
| Scenario automation | ARIA-based UI + domain automation with hierarchical composition, MCP domain, virtual clock | — | pages |
| Visual builder | Dashboard authoring workbench with document model and component catalog (pre-alpha) | — | pages |
| Step orchestration | Barrier, signal, quorum, correlation primitives; 13-layer DecoratorChain pipeline | — | pages |
| Data visualisation | 15 chart types (heatmap, density, treemap, etc.), timeline, statistic components | — | pages |
| Domain components | 60 shared components across 10 packages (work items, trust, SLA, channel, agent personality, evolution) | [domain-components.md](repos/casehub-mosaic/capabilities/domain-components.md) | mosaic |
| Agent personality UI | Visual agent identity configuration: catalog → avatar → manifest → profile | — | mosaic |
| Evolution conductor | Operational dashboard for gated agent improvement streams | — | mosaic |

---

## In-Progress Capabilities

Capabilities actively being developed across slots. Chunk files marked `status: in-progress`.

| Capability | What it does | Consumer chunk | Repo | Slot/Issue |
|------------|-------------|----------------|------|------------|
| Intent normaliser / NLP reflex | Natural language intent resolution with mechanical + LLM + NLI backends, reflex dispatch, composition detection | [intent-normaliser.md](repos/casehub-platform/capabilities/intent-normaliser.md) | platform | Slot 236 / platform#1052 |
| Cognitive architecture (CARMA) | Goal cognition (5 phases), OCC emotions, progressive attention, personality calibration — extracting to standalone repo | [cognitive-architecture.md](repos/casehub-neocortex/capabilities/cognitive-architecture.md) | neocortex | neocortex#1347 |
| NoosProto engine-planning | Extract engine-planning module for standalone orchestration | — | engine | Slot 235 / engine#1432 |
| Goal-playbook unification | Unify goal compilation with playbook execution in desiredstate | — | desiredstate | Slot 234 |
| Governance → IntentNormaliser migration | Migrate governance corpus patterns to IntentNormaliser intents | — | qhorus | qhorus#564-567 |
| A2A protocol evolution | Card hosting, signing, drift detection | — | eidos | eidos#292-296 |
| Gestation pipeline | Import quality gates, re-import, session consolidation | — | neocortex | neocortex#1349-1353 |
| Engine hardening | Tenancy, routing, ledger, watchdog, A2A, annotation robustness | — | engine | engine#1400-1409 |
| Bank SPI (TrueLayer PSD2) | Transaction feed polling, consent refresh, deduplication | — | connectors | connectors#419-421 |

---

*Capability chunks without links describe capabilities that exist in the consumer guide
but don't yet have a dedicated RAG-optimised chunk file. The capability is real and
usable — the chunk is a documentation gap, not a feature gap.*
