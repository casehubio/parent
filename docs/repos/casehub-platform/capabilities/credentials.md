---
capability: credentials
repo: casehub-platform
audience: consumer
status: production
---

# Credential Resolution

## What It Does

Outbound endpoint credential resolution with pluggable backends. Resolves credential references (`ref:vault/key`, `env:VAR`, `file:/path`) to key-value maps usable by connectors, workers, and agent backends. Bridges to Quarkus CredentialsProvider for Vault/AWS/GCP secret stores.

## Key Types

| Type | Description |
|------|-------------|
| `CredentialResolver` | Core SPI: resolve(credentialRef) -> Map<String, String> |
| `LlmCredentialStore` | SPI for tenant-scoped LLM credential storage (store/resolve/delete) |
| `ProviderCredentialFacade` | Cascading resolution: LlmCredentialStore -> CredentialResolver |
| `CredentialPropertyKeys` | Reserved keys: USER, PASSWORD, BEARER_TOKEN, API_KEY, SIGNING_SECRET |

## Quick Start

```xml
<!-- Bridge to Quarkus Vault/AWS/GCP -->
<dependency>
  <groupId>io.casehub</groupId>
  <artifactId>casehub-platform-credentials-quarkus</artifactId>
</dependency>
```

Inject `CredentialResolver` or `ProviderCredentialFacade` depending on whether you need tenant-scoped cascading.

## How It Fits

- **Connectors** resolve endpoint credentials for Slack/Teams/email delivery
- **Workers** resolve authentication for outbound HTTP/MCP dispatch
- **Agent backends** resolve API keys for LLM providers
- **Webhook observer** resolves signing secrets for HMAC verification
- **A2A outbound** resolves auth for external agent endpoints

*Source: [consumer-guide.md](../consumer-guide.md) §Credentials*
