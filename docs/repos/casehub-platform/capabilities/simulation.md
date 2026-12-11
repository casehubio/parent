---
capability: simulation-framework
repo: casehub-platform
audience: consumer
status: production
---

# Simulation Framework

## What It Does

Complete SPI testing and demonstration framework. Generates CDI @Decorator wrappers for any `@SimulationEligible` SPI, intercepts calls, and routes them through configurable strategies (sequential, key-lookup, random, nearest-match, recorded-replay). Corpus-driven test data, temporal event simulation with speed control, and a fluent verification API.

## Key Types

| Type | Description |
|------|-------------|
| `SimulationStrategy<I,O>` | Core SPI: strategy for producing simulated responses |
| `SimulationCorpus<I,O>` | SPI: storage for input-output training pairs |
| `@SimulationEligible` | Annotation: marks SPIs for decorator generation |
| `SimulationRuntime` | Strategy factory, overlay stack, profile activation |
| `SimulationVerifier` | Fluent assertion API for simulated interactions |
| `TemporalSimulationDriver<E>` | Lifecycle-managed event replay with speed control |

## Quick Start

```xml
<dependency>
  <groupId>io.casehub</groupId>
  <artifactId>casehub-platform-simulation-starter</artifactId>
</dependency>
```

```yaml
# simulation.yaml
strategies:
  "io.casehub.platform.api.memory.CaseMemoryStore#store":
    type: sequential
    corpus:
      - input: { text: "incident report" }
        output: { id: "mem-1" }
```

## How It Fits

- **11 platform SPIs** have pre-generated simulation decorators
- **Agent simulation** provides Path B simulated agent backends
- **Event simulation** drives temporal profiles for scripted demos
- **MCP tools** expose temporal driver control (start/stop/pause/resume/setSpeed)

*Source: [simulation-guide.md](../simulation-guide.md)*
