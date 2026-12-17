# CaseHub Ecosystem

31 repos across four tiers — accountable multi-agent AI systems.

All repos use [overunity](https://github.com/mdproctor/overunity) CI.
Pipeline build: [casehub-all](https://github.com/casehubio/casehub-all) •
Dashboard: [casehub.org/casehub-all](https://casehub.org/casehub-all/)

<!-- Generated from build/ecosystem.csv — do not edit directly.
     Regenerate: python3 build/generate-ecosystem.py -->

## Foundation

Zero-dep or platform-only libraries. These define the core abstractions
that everything else builds on.

| Repo | Description | Remote | Deps |
|------|-------------|--------|------|
| `casehub-parent` | Org-level parent POM and BOM | [casehubio/parent](https://github.com/casehubio/parent) | — |
| `casehub-platform` | Zero-dep foundational SPIs types and agent infrastructure | [casehubio/platform](https://github.com/casehubio/platform) | eidos, neocortex, pages |
| `casehub-worker` | Worker API and SPI — execution model for agent tasks | [casehubio/casehub-worker](https://github.com/casehubio/casehub-worker) | platform |
| `casehub-ledger` | Immutable audit ledger | [casehubio/ledger](https://github.com/casehubio/ledger) | platform |
| `casehub-eidos` | Agent descriptor registry and health | [casehubio/eidos](https://github.com/casehubio/eidos) | ledger, parent, platform |
| `casehub-connectors` | External service connectors (Twilio WhatsApp Signal) | [casehubio/connectors](https://github.com/casehubio/connectors) | platform |
| `casehub-work` | Work item management SLA routing | [casehubio/work](https://github.com/casehubio/work) | ledger, platform, qhorus |
| `casehub-qhorus` | Agent communication mesh speech acts commitments | [casehubio/qhorus](https://github.com/casehubio/qhorus) | connectors, eidos, ledger, pages +1 |
| `casehub-neocortex` | Neural inference RAG CBR agent memory cognition | [casehubio/neocortex](https://github.com/casehubio/neocortex) | connectors, eidos, platform |
| `casehub-ras` | Reactive Assessment System — real-time situation detection | [casehubio/casehub-ras](https://github.com/casehubio/casehub-ras) | engine, parent, platform |
| `casehub-desiredstate` | Desired state management and drift detection | [casehubio/casehub-desiredstate](https://github.com/casehubio/casehub-desiredstate) | eidos, engine, neocortex, platform +3 |
| `casehub-iot` | IoT device coordination and monitoring | [casehubio/iot](https://github.com/casehubio/iot) | casehub-mosaic, connectors, desiredstate, engine +7 |
| `casehub-pages` | Web component framework data pipelines layouts (TypeScript/Yarn) | [casehubio/casehub-pages](https://github.com/casehubio/casehub-pages) | platform |
| `casehub-mosaic` | UI component library (TypeScript/Yarn) | [casehubio/casehub-mosaic](https://github.com/casehubio/casehub-mosaic) | agency, connectors, eidos, neocortex +2 |

## Orchestration

The case management and execution engine.

| Repo | Description | Remote | Deps |
|------|-------------|--------|------|
| `casehub-engine` | Hybrid choreography + blackboard case management YAML DSL | [casehubio/engine](https://github.com/casehubio/engine) | connectors, desiredstate, eidos, ledger +7 |

## Integration

Wire foundation libraries into runtimes and bridge external systems.

| Repo | Description | Remote | Deps |
|------|-------------|--------|------|
| `casehub-agency` | Agentic orchestration patterns routing oversight | [casehubio/agency](https://github.com/casehubio/agency) | connectors, eidos, engine, ledger +5 |
| `casehub-claudony` | AI session management fleet orchestration | [casehubio/claudony](https://github.com/casehubio/claudony) | eidos, engine, ledger, platform +3 |
| `casehub-workers` | Worker implementations (scenario backend adapters) | [casehubio/workers](https://github.com/casehubio/workers) | engine, platform, worker |
| `casehub-ops` | Operations and deployment automation | [casehubio/casehub-ops](https://github.com/casehubio/casehub-ops) | agency, desiredstate, eidos, engine +6 |
| `casehub-openclaw` | Open-ended conversational law application | [casehubio/openclaw](https://github.com/casehubio/openclaw) | casehub-mosaic, engine, ledger, pages +2 |
| `casehub-chat-app` | Messaging interface for agent interaction | [casehubio/chat-app](https://github.com/casehubio/chat-app) | casehub-mosaic, pages, platform, qhorus |
| `casehub-langchain4j` | LangChain4j bridge for casehub platform | [casehubio/casehub-langchain4j](https://github.com/casehubio/casehub-langchain4j) | engine, ledger, neocortex, platform +2 |

## Applications

End-user applications built on the platform.

| Repo | Description | Remote | Deps |
|------|-------------|--------|------|
| `casehub-aml` | Anti-Money Laundering investigation SAR filing | [casehubio/aml](https://github.com/casehubio/aml) | agency, casehub-mosaic, eidos, engine +6 |
| `casehub-clinical` | Clinical trial safety and adverse event management | [casehubio/clinical](https://github.com/casehubio/clinical) | agency, casehub-mosaic, connectors, eidos +8 |
| `casehub-devtown` | Software development governance PR review | [casehubio/devtown](https://github.com/casehubio/devtown) | agency, casehub-mosaic, connectors, eidos +8 |
| `casehub-life` | Home/life management — IoT health finance | [casehubio/life](https://github.com/casehubio/life) | connectors, engine, ledger, neocortex +3 |
| `casehub-drafthouse` | Document drafting and review workflows | [casehubio/drafthouse](https://github.com/casehubio/drafthouse) | agency, eidos, pages, platform +2 |
| `casehub-quarkmind` | Game AI — SC2 Minecraft Godot Evennia | [casehubio/quarkmind](https://github.com/casehubio/quarkmind) | agency, casehub-mosaic, connectors, eidos +6 |
| `casehub-soc` | Security Operations Center incident response | [casehubio/soc](https://github.com/casehubio/soc) | casehub-mosaic, desiredstate, eidos, engine +8 |
| `casehub-fsitrading` | Financial trading with oversight gates | [casehubio/fsitrading](https://github.com/casehubio/fsitrading) | agency, casehub-mosaic, desiredstate, eidos +10 |
| `casehub-scaffold` | Project scaffolding and templates | [casehubio/scaffold](https://github.com/casehubio/scaffold) | casehub-mosaic, engine, ops, pages +2 |

## CI Architecture

Each repo runs overunity CI in two modes:

**Pipeline mode** (`casehub-all`): all repos built from source in
dependency order. One workflow run, one repo. Compile-first with
per-level async testing.

**Individual mode** (each repo): single-repo build triggered by push
or cascade dispatch. Uses `cache-source: casehubio/casehub-all` to
download the pipeline's warm cache on cache miss — this provides
parent POMs, platform libraries, and all third-party deps without
needing a registry publish.

See [overunity docs](https://github.com/mdproctor/overunity/tree/main/docs)
for full CI architecture documentation.
