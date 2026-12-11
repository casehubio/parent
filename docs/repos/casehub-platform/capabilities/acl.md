---
capability: access-control
repo: casehub-platform
audience: consumer
status: production
---

# Access Control (ACL)

## What It Does

Resource-level access control with hierarchical inheritance, deny entries, and bulk operations. Supports instance-level and wildcard type-level grants, action hierarchy (ADMIN satisfies WRITE+READ), and denial cascade. Tenant-scoped with cross-tenant admin override.

## Key Types

| Type | Description |
|------|-------------|
| `AccessControlProvider` | Core SPI: grant, revoke, canAccess, deny, accessibleResources |
| `AclAction` | Enum: READ, WRITE, ADMIN, CLAIM with satisfiedBy() hierarchy |
| `ResourceId` | Structured identifier: type + id (colon-delimited) |
| `AclEntry` | Grant/deny record with actor, resource, action, expiry |
| `WorkerAuthorizationPolicy` | SPI for consent-tier evaluation on worker actions |

## Quick Start

```xml
<!-- In-memory for tests -->
<dependency>
  <groupId>io.casehub</groupId>
  <artifactId>casehub-platform-acl-inmem</artifactId>
  <scope>test</scope>
</dependency>

<!-- JPA for production -->
<dependency>
  <groupId>io.casehub</groupId>
  <artifactId>casehub-platform-acl-jpa</artifactId>
</dependency>
```

Inject `AccessControlProvider` — the CDI system selects the right backend.

## How It Fits

- **Qhorus** uses ACL for channel write access (`allowedWriters`)
- **Engine** uses ACL for case/plan-item/work-item resource access
- **Worker dispatch** uses `WorkerAuthorizationPolicy` for consent-tier gating
- **MCP tools** surface ACL via `@McpDomain("acl")` endpoints

*Source: [consumer-guide.md](../consumer-guide.md) §Access Control*
