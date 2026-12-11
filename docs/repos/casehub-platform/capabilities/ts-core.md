---
capability: typescript-execution
repo: casehub-platform
audience: consumer
status: production
---

# TypeScript Execution

## What It Does

JVM-hosted TypeScript evaluation via `npx tsx`. Provides the `TsExecutor` SPI for repos that consume TypeScript-defined configurations (e.g. desiredstate TypeScript DSL). Evaluates TS expressions or files and returns typed results.

## Key Types

| Type | Description |
|------|-------------|
| `TsExecutor` | SPI: evaluate(String) and evaluate(Path) -> TsEvalResult |
| `NodeTsExecutor` | Implementation: Node.js subprocess via npx tsx |
| `TsEvalResult` | Execution result with stdout, stderr, exit code |

## Quick Start

```xml
<dependency>
  <groupId>io.casehub</groupId>
  <artifactId>casehub-platform-ts-core</artifactId>
</dependency>
```

## How It Fits

- **DesiredState** TypeScript DSL uses TsExecutor for TS-defined graph declarations
- Repos consuming TS configs depend on ts-core for the executor SPI

*Source: [consumer-guide.md](../consumer-guide.md) §YAML Declaration Primitives*
