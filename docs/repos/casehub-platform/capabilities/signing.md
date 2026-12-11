---
capability: document-signing
repo: casehub-platform
audience: consumer
status: production
---

# Document Signing & Verification

## What It Does

EU DSS 6.2-backed cryptographic signing for PDF (PAdES embedded) and arbitrary content (CAdES detached .p7s). Per-tenant keystores with PKCS#12 and PKCS#11/HSM support. Certificate lifecycle monitoring with expiry alerts. Trusted list integration (EU LOTL) for signature verification.

## Key Types

| Type | Description |
|------|-------------|
| `DocumentSigningService` | SPI: signPdf(bytes, identity), signDetached(bytes, identity) |
| `DocumentVerificationService` | SPI: verifyPdf(bytes), verifyDetached(content, signature) |
| `SignatureTokenProvider` | SPI: pluggable token source (PKCS#12, PKCS#11/HSM) |
| `SigningProfile` | Enum: B_B, B_T, B_LT, B_LTA (B_T+ requires TSA) |
| `SigningIdentity` | Record: actorId + tenancyId for per-tenant key resolution |

## Quick Start

```xml
<!-- PKCS#12 keystore signing -->
<dependency>
  <groupId>io.casehub</groupId>
  <artifactId>casehub-platform-signing</artifactId>
</dependency>

<!-- HSM signing (optional) -->
<dependency>
  <groupId>io.casehub</groupId>
  <artifactId>casehub-platform-signing-pkcs11</artifactId>
</dependency>
```

Configure: `casehub.signing.keystore-path`, `casehub.signing.keystore-password`, `casehub.signing.pades-profile=B_T`.

## How It Fits

- **Qhorus compliance reports** use signing for EU AI Act evidence (PAdES PDF, CAdES detached)
- **Agent card signing** uses JWS Ed25519 (separate from document signing)
- **Certificate expiry** fires `CertificateExpiryEvent` for notification pipeline

*Source: [consumer-guide.md](../consumer-guide.md) §Signing*
