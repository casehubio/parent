---
capability: mcp-infrastructure
repo: casehub-platform
audience: consumer
status: production
---

# MCP Hierarchical Model

## What It Does

Auto-discovered MCP tool registration from `@McpDomain`-annotated SPIs and classes. Three discovery paths: GraphQL resolvers, concrete classes, and CDI beans implementing annotated interfaces. Named MCP server convention prevents library/application tool collision. Resource registry SPI for dynamic resource and resource-template registration with subscriptions.

Dispatch-mode navigation tools (`casehub_model`, `casehub_search`, `casehub_action`) provide LLM agents with a discoverable, navigable operation catalog across all registered domains.

## Key Types

| Type | Description |
|------|-------------|
| `@McpDomain` | Annotation: groups operations into a named domain |
| `@PlatformQuery` / `@PlatformMutation` | Annotations: mark methods for GraphQL+REST+MCP generation |
| `McpResourceRegistry` | SPI: register static resources and resource templates |
| `ModelEnricher` | Interface: inject live state summaries into domain catalog |
| `DomainReportProvider` | SPI: runtime health reporting per domain |
| `McpCapabilityException` | Capability-gated failure (UNSUPPORTED/UNAVAILABLE/ERROR) |

## Quick Start

```xml
<!-- MCP infrastructure -->
<dependency>
  <groupId>io.casehub</groupId>
  <artifactId>casehub-platform-mcp</artifactId>
</dependency>
<!-- Dispatch-mode navigation tools (optional) -->
<dependency>
  <groupId>io.casehub</groupId>
  <artifactId>casehub-platform-mcp-dispatch</artifactId>
</dependency>
```

```java
@McpDomain("my-domain")
@ApplicationScoped
public class MyDomainService {
    @PlatformQuery public List<Item> listItems() { ... }
    @PlatformMutation public Item createItem(String name) { ... }
}
```

REST + GraphQL + MCP endpoints generated automatically by the `graphql-generator` APT.

## How It Fits

- **Named server convention**: library MCP tools use `@McpServer("<name>")`, app gets the default
- **Qhorus** registers its domains (channels, commitments, instances, governance)
- **IoT** registers device control tools
- **Landscape reports** fan out to all DomainReportProviders for cross-domain health

*Source: [consumer-guide.md](../consumer-guide.md) §MCP*
