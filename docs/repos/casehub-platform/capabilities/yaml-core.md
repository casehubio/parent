---
capability: yaml-processing
repo: casehub-platform
audience: consumer
status: production
---

# YAML Processing Primitives

## What It Does

Pure-Java YAML processing foundation: variable resolution with pluggable sources, for-each expansion with stamped IDs, boolean truthiness evaluation, typed CSV parsing, module system with parameter validation. Zero dependencies, J2CL-transpilable. Used by engine (case YAML), desiredstate (goal YAML), connectors (config YAML), and the playbook compiler.

## Key Types

| Type | Description |
|------|-------------|
| `VariableResolver` | Pluggable variable source chain with deferred prefix handling |
| `ForEachExpander` | Generic iteration adapter with inline/named groups and when conditions |
| `Truthiness` | Boolean string evaluation (yes/no/true/false/on/off) |
| `CsvParser` | Typed column CSV parser (STRING/INTEGER/BOOLEAN/NUMBER) |
| `YamlModule` | Generic section-based module with parameter validation |
| `ModuleExpander` | Alias prefixing, import merging, typed expansion |

## Quick Start

```xml
<dependency>
  <groupId>io.casehub</groupId>
  <artifactId>casehub-platform-yaml-core</artifactId>
</dependency>
```

Also includes orchestration primitives: Semaphore, Latch, Signal, Channel, StateMachine, EventRouter, SpawnedTask — thread-safe via `java.util.concurrent`.

## How It Fits

- **Engine** uses yaml-core for case definition YAML parsing
- **Playbook compiler** transforms YAML into executable workflows
- **DesiredState** uses yaml-core for goal declaration YAML
- **Simulation** uses yaml-core for temporal profile configuration

*Source: [consumer-guide.md](../consumer-guide.md) §YAML Declaration Primitives*
