---
capability: user-registration
repo: casehub-platform
audience: consumer
status: production
---

# User Registration

## What It Does

User lifecycle management: email/password registration with email verification, invitation-based onboarding, approval workflows, social login account linking. Pluggable authentication providers (WebAuthn, social OAuth with Google/GitHub/Apple), session management with JWT access + refresh tokens, and static credential management (API keys with rotation, grace periods, revocation).

## Key Types

| Type | Description |
|------|-------------|
| `RegistrationService` | Core: register, verify email, approve/reject |
| `UserStore` | SPI: user CRUD with status lifecycle |
| `PasswordCredentialStore` | SPI: password hash storage (Argon2) |
| `InvitationStore` | SPI: invitation lifecycle (create, revoke, redeem) |
| `StaticCredentialStore` | SPI: API key management (issue, rotate, revoke, grace period) |
| `AuthenticationRouter` | Routes authentication attempts to the right provider |

## Quick Start

```xml
<!-- Core registration logic -->
<dependency>
  <groupId>io.casehub</groupId>
  <artifactId>casehub-platform-registration</artifactId>
</dependency>

<!-- JPA storage -->
<dependency>
  <groupId>io.casehub</groupId>
  <artifactId>casehub-platform-user-jpa</artifactId>
</dependency>
<dependency>
  <groupId>io.casehub</groupId>
  <artifactId>casehub-platform-authn-social-jpa</artifactId>
</dependency>
```

REST endpoints generated via `@McpDomain("registration")` and `@McpDomain("invitations")`.

## How It Fits

- **Qhorus mesh auth** uses `StaticCredentialStore` for API key validation
- **OAuth providers** auto-discovered from config for social login
- **Credential rotation** supports grace periods for zero-downtime key rollover
- **CDI events** fired: UserRegistered, UserActivated, RegistrationApproved

*Source: [consumer-guide.md](../consumer-guide.md) §Registration*
