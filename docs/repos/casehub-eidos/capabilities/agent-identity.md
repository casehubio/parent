---
capability: Agent Identity
repo: casehub-eidos
audience: consumer
status: production
anchors:
  - class: io.casehub.eidos.api.AgentDescriptor
  - class: io.casehub.eidos.api.AgentRegistry
  - class: io.casehub.eidos.api.CapabilityHealth
  - class: io.casehub.eidos.api.SystemPromptRenderer
---

# Agent Identity

## What It Does

Structured 4-layer agent descriptors that give every agent a formal identity: who it is (name, provider, model), what it can do (capabilities with epistemic domains), how it behaves (disposition axes, personality profiles, MBTI/enneagram derivation), and what it wants (standing goals, constraints). Capability health probing checks whether an agent can actually perform what it claims. System prompt rendering generates context-aware prompts from descriptors using template variables.

## Key Types

| Type | Module | Description |
|------|--------|-------------|
| `AgentDescriptor` | eidos-api | Full agent identity record with 15+ fields |
| `AgentRegistry` | eidos-api | Discovery and lookup by ID, capability, or tenancy |
| `AgentCapability` | eidos-api | What an agent can do, with epistemic domain scoping |
| `CapabilityHealth` | eidos-api | Runtime health probe for agent capabilities |
| `SystemPromptRenderer` | eidos-api | Template-driven prompt generation from descriptors |
| `AgentDescriptorRegistrar` | eidos-api | SPI for registering descriptors at startup (CDI or YAML) |
| `AgentDisposition` | eidos-api | Multi-axis behavioural profile with weighted values |

## Quick Start

```yaml
# META-INF/eidos/descriptors.yaml
- agentId: compliance-analyst
  name: Compliance Analyst
  slot: analyst
  capabilities:
    - name: regulatory-review
      description: Reviews documents against regulatory frameworks
      epistemicDomains: [compliance, legal]
  disposition:
    mbtiType: ISTJ
  goals:
    - name: thoroughness
      description: Identify all applicable regulations
```

```java
@Inject AgentRegistry registry;

AgentDescriptor agent = registry.findById("compliance-analyst", tenancyId);
String prompt = renderer.render(agent, RenderFormat.MARKDOWN);
```

## How It Fits

- **Engine** uses eidos for capability-based worker routing and health probing
- **Qhorus** uses eidos for A2A Agent Cards and routing bridge resolution
- **Agency** uses eidos descriptors for personality-aware orchestration
- **Mosaic** provides agent personality UI components (catalog → avatar → manifest → profile)

## Coming Next

- **A2A protocol evolution** (eidos#292-296) — Agent Card hosting, JCS canonicalization signing, CDI wiring for card emission
- **Identity drift detection** (eidos#292) — runtime coherence monitoring comparing actual behaviour against declared identity

## Source

*Detail: [eidos consumer guide](../consumer-guide.md) §AgentDescriptor*
