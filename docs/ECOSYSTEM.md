# CaseHub Ecosystem

31 repos across four tiers — accountable multi-agent AI systems.

All repos use [overunity](https://github.com/mdproctor/overunity) CI.
Pipeline build: [casehub-all](https://github.com/casehubio/casehub-all) •
Dashboard: [casehub.org/casehub-all](https://casehub.org/casehub-all/)

## Foundation

Zero-dep or platform-only libraries. These define the core abstractions
that everything else builds on.

| Repo | Description | Remote | Deps |
|------|-------------|--------|------|
| `casehub-parent` | Org-level parent POM and BOM | [casehubio/parent](https://github.com/casehubio/parent) | — |
| `casehub-platform` | Zero-dep foundational SPIs, types, agent infrastructure | [casehubio/platform](https://github.com/casehubio/platform) | — |
| `casehub-worker` | Worker API and SPI — execution model for agent tasks | [casehubio/casehub-worker](https://github.com/casehubio/casehub-worker) | platform |
| `casehub-ledger` | Immutable audit ledger | [casehubio/ledger](https://github.com/casehubio/ledger) | platform |
| `casehub-eidos` | Agent descriptor registry and health | [casehubio/eidos](https://github.com/casehubio/eidos) | ledger |
| `casehub-connectors` | External service connectors (Twilio, WhatsApp, Signal) | [casehubio/connectors](https://github.com/casehubio/connectors) | platform |
| `casehub-work` | Work item management, SLA, routing | [casehubio/work](https://github.com/casehubio/work) | ledger, connectors |
| `casehub-qhorus` | Agent communication mesh, speech acts, commitments | [casehubio/qhorus](https://github.com/casehubio/qhorus) | ledger, work |
| `casehub-neocortex` | Neural inference, RAG, CBR, agent memory, cognition | [casehubio/neocortex](https://github.com/casehubio/neocortex) | platform |
| `casehub-ras` | Reactive Assessment System — real-time situation detection | [casehubio/casehub-ras](https://github.com/casehubio/casehub-ras) | platform |
| `casehub-desiredstate` | Desired state management and drift detection | [casehubio/casehub-desiredstate](https://github.com/casehubio/casehub-desiredstate) | platform |
| `casehub-iot` | IoT device coordination and monitoring | [casehubio/iot](https://github.com/casehubio/iot) | platform |
| `casehub-pages` | Web component framework, data pipelines, layouts (TypeScript/Yarn) | [casehubio/casehub-pages](https://github.com/casehubio/casehub-pages) | — |
| `casehub-mosaic` | UI component library (TypeScript/Yarn) | [casehubio/casehub-mosaic](https://github.com/casehubio/casehub-mosaic) | pages |

## Orchestration

The case management and execution engine.

| Repo | Description | Remote | Deps |
|------|-------------|--------|------|
| `casehub-engine` | Hybrid choreography + blackboard case management, YAML DSL | [casehubio/engine](https://github.com/casehubio/engine) | ledger, work |

## Integration

Wire foundation libraries into runtimes and bridge external systems.

| Repo | Description | Remote | Deps |
|------|-------------|--------|------|
| `casehub-agency` | Agentic orchestration patterns, routing, oversight | [casehubio/agency](https://github.com/casehubio/agency) | platform, engine |
| `casehub-claudony` | AI session management, fleet orchestration | [casehubio/claudony](https://github.com/casehubio/claudony) | ledger, work, qhorus |
| `casehub-workers` | Worker implementations (scenario, backend adapters) | [casehubio/workers](https://github.com/casehubio/workers) | platform, engine |
| `casehub-ops` | Operations and deployment automation | [casehubio/casehub-ops](https://github.com/casehubio/casehub-ops) | platform, desiredstate |
| `casehub-openclaw` | Open-ended conversational law application | [casehubio/openclaw](https://github.com/casehubio/openclaw) | platform, ledger, qhorus, engine |
| `casehub-chat-app` | Messaging interface for agent interaction | [casehubio/chat-app](https://github.com/casehubio/chat-app) | qhorus, engine |
| `casehub-langchain4j` | LangChain4j bridge for casehub platform | [casehubio/casehub-langchain4j](https://github.com/casehubio/casehub-langchain4j) | platform |

## Applications

End-user applications built on the platform.

| Repo | Description | Remote | Deps |
|------|-------------|--------|------|
| `casehub-aml` | Anti-Money Laundering investigation, SAR filing | [casehubio/aml](https://github.com/casehubio/aml) | ledger, work, qhorus, engine |
| `casehub-clinical` | Clinical trial safety and adverse event management | [casehubio/clinical](https://github.com/casehubio/clinical) | ledger, work, qhorus, engine |
| `casehub-devtown` | Software development governance, PR review | [casehubio/devtown](https://github.com/casehubio/devtown) | ledger, work, qhorus, engine |
| `casehub-life` | Home/life management — IoT, health, finance | [casehubio/life](https://github.com/casehubio/life) | ledger, work, qhorus, engine, openclaw |
| `casehub-drafthouse` | Document drafting and review workflows | [casehubio/drafthouse](https://github.com/casehubio/drafthouse) | qhorus |
| `casehub-quarkmind` | Game AI — SC2, Minecraft, Godot, Evennia | [casehubio/quarkmind](https://github.com/casehubio/quarkmind) | — |
| `casehub-soc` | Security Operations Center, incident response | [casehubio/soc](https://github.com/casehubio/soc) | engine, ras |
| `casehub-fsitrading` | Financial trading with oversight gates | [casehubio/fsitrading](https://github.com/casehubio/fsitrading) | ledger, work, engine |
| `casehub-scaffold` | Project scaffolding and templates | [casehubio/scaffold](https://github.com/casehubio/scaffold) | engine |

## Build Order

The pipeline build order in [casehub-all](https://github.com/casehubio/casehub-all):

```
L0: parent, platform (base modules — built in Prepare)
L1: worker, ledger, eidos, connectors, pages
L2: work, qhorus, neocortex
L3: engine
L4: agency, ras, desiredstate, claudony, casehub-langchain4j, workers
L5: ops, casehub-mosaic, drafthouse
L6: life, iot, quarkmind, devtown, aml, soc, chat-app, clinical,
    openclaw, scaffold, fsitrading
```

Repos at the same level build in parallel.

## CI Architecture

Each repo runs overunity CI in two modes:

**Pipeline mode** (`casehub-all`): all 31 repos built from source in
dependency order. One workflow run, one repo. Compile-first with
per-level async testing.

**Individual mode** (each repo): single-repo build triggered by push
or cascade dispatch. Uses `cache-source: casehubio/casehub-all` to
download the pipeline's warm cache on cache miss — this provides
parent POMs, platform libraries, and all third-party deps without
needing a registry publish.

See [overunity docs](https://github.com/mdproctor/overunity/tree/main/docs)
for full CI architecture documentation.
