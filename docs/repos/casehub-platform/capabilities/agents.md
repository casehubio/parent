---
capability: Agent Infrastructure
repo: casehub-platform
audience: consumer
status: production
anchors:
  - class: io.casehub.platform.agent.AgentProvider
  - class: io.casehub.platform.agent.AgentBackend
  - class: io.casehub.platform.agent.AgentEvent
---

# Agent Infrastructure

## What It Does

Pluggable agent infrastructure with a two-SPI design: `AgentProvider` (caller-facing) and `AgentBackend` (implementor-facing). `RoutingAgentProvider` bridges them with model resolution via `ModelRegistry`. Supports single-shot invocation and multi-turn sessions. Five backend implementations ship: Claude CLI, OpenAI-compatible, Codex CLI, Gemini (API + CLI), and LangChain4j (bidirectional bridge). MCP server activation and subscription are first-class — agents declare MCP servers in their session config.

## Key Types

| Type | Module | Description |
|------|--------|-------------|
| `AgentProvider` | agent-api | Caller-facing SPI — invoke or open session |
| `AgentBackend` | agent-api | Implementor-facing SPI — provider-specific execution |
| `AgentEvent` | agent-api | Sealed interface: TextDelta, ToolCallDelta, InvocationComplete, etc. |
| `AgentSessionConfig` | agent-api | Single-shot config: system prompt, user prompt, MCP servers, timeout |
| `AgentSession` | agent-api | Multi-turn session (IDLE/ACTIVE/CLOSED state machine) |
| `AgentMcpServer` | agent-api | Sealed transport variants: Stdio, SSE, StreamableHttp |
| `ModelRegistry` | agent-api | Maps model IDs to backends with API model ID rewriting |

## Backends

| Backend | Module | Transport |
|---------|--------|-----------|
| Claude CLI | agent-claude | Subprocess (claude CLI) |
| OpenAI-compatible | agent-openai | HTTP (OpenAI API) |
| Codex CLI | agent-codex | Subprocess (codex CLI) |
| Gemini API | agent-gemini | HTTP (Gemini API) |
| Gemini CLI | agent-gemini-cli | Subprocess (gemini CLI) |
| LangChain4j | agent-langchain4j | Bidirectional bridge (any ChatModel ↔ AgentProvider) |

## Quick Start

```java
@Inject AgentProvider agent;

Multi<AgentEvent> events = agent.invoke(AgentSessionConfig.builder()
    .systemPrompt("You are a compliance reviewer.")
    .userPrompt("Review this transaction for AML flags.")
    .build());
```

## How It Fits

- **Engine** dispatches workers via AgentProvider when worker type is AGENT
- **Claudony** implements AgentBackend for fleet-managed Claude sessions
- **Eidos** provides agent descriptors that AgentProvider can reference
- **IntentNormaliser** (in-progress) will use AgentProvider for LLM-backed intent resolution

## Coming Next

**IntentNormaliser / NLP reflex integration** (platform#1076-1090, slot 236) — the NLP compositional layer gives the platform natural language understanding for intent resolution, with reflex dispatch for real-time reactions. See [intent-normaliser.md](intent-normaliser.md) for the in-progress capability.

## Source

*Detail: [platform consumer guide](../consumer-guide.md) §Agent Infrastructure*
