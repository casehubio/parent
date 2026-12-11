---
capability: subject-views-labels
repo: casehub-platform
audience: consumer
status: production
---

# Subject Views & Labels

## What It Does

Label-path view evaluation with hierarchical pattern matching and membership tracking. Labels organize domain entities into hierarchical taxonomies. Views declare label patterns that dynamically include/exclude subjects. Membership changes fire events (ADDED/REMOVED/CHANGED). TTL-based view caching.

## Key Types

| Type | Description |
|------|-------------|
| `LabelRegistry` | SPI: register/deregister/resolve/children/subtree labels |
| `LabelDescriptor` | Record: tenancyId, path, displayName, sortOrder, metadata |
| `SubjectViewSpec` | Record: view definition with label pattern, scope, sort |
| `SubjectViewStore` | SPI: save/find/delete view specifications |
| `ViewMembershipTracker` | SPI: track which subjects belong to which views |
| `LabelPatternMatcher` | Static: matches(pattern, path) with exact, /*, /** wildcards |

## Quick Start

```xml
<!-- In-memory -->
<dependency>
  <groupId>io.casehub</groupId>
  <artifactId>casehub-platform-view-inmem</artifactId>
</dependency>
```

## How It Fits

- Domain repos define label taxonomies for their entities
- Views provide filtered, sorted projections across label hierarchies
- Label rules evaluate conditions and apply label mutations automatically

*Source: [consumer-guide.md](../consumer-guide.md) §Subject Views & Labels*
