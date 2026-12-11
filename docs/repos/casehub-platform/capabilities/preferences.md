---
capability: preferences
repo: casehub-platform
audience: consumer
status: production
---

# Preferences

## What It Does

Scope-hierarchical business configuration with schema validation. Preferences resolve through a scope chain (global -> tenant -> user) with the most specific scope winning. Schema descriptors provide type constraints, allowed values, and defaults. Three storage backends: YAML config, JPA, MongoDB.

## Key Types

| Type | Description |
|------|-------------|
| `PreferenceProvider` | SPI: resolve preferences through scope hierarchy |
| `PreferenceStore` | SPI: set/delete/list by tenancyId + scope + namespace |
| `PreferenceKey<T>` | Typed key with defaultValue and parser |
| `PreferenceSchemaRegistry` | SPI: register/discover preference metadata |
| `SettingsScope` | Scope context: tenancyId + scope name + effectiveAt |

## Quick Start

```xml
<!-- YAML config (dev/test) -->
<dependency>
  <groupId>io.casehub</groupId>
  <artifactId>casehub-platform-config</artifactId>
</dependency>

<!-- JPA (production) -->
<dependency>
  <groupId>io.casehub</groupId>
  <artifactId>casehub-platform-persistence-jpa</artifactId>
</dependency>
```

```java
@Inject PreferenceProvider preferences;
var timeout = preferences.get(MyPreferences.OPERATION_TIMEOUT, scope);
```

## How It Fits

- **Notification pipeline** uses preferences for per-user channel defaults and quiet hours
- **Trust routing** uses preferences for threshold configuration
- **Qhorus** uses preferences for per-channel protocol parameters

*Source: [consumer-guide.md](../consumer-guide.md) §Preferences*
