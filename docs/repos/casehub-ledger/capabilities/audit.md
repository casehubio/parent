---
capability: Tamper-Evident Audit
repo: casehub-ledger
audience: consumer
status: production
anchors:
  - class: io.casehub.ledger.api.model.LedgerEntry
  - class: io.casehub.ledger.api.LedgerEntryRepository
  - class: io.casehub.ledger.api.TrustGateService
---

# Tamper-Evident Audit

## What It Does

Append-only Merkle MMR (Merkle Mountain Range) ledger that records every consequential action with hash-chain verification. Peer attestation lets agents endorse or challenge each other's outputs, feeding into Bayesian Beta-distribution trust scoring (EigenTrust-inspired). Cloud KMS signing (AWS, GCP, Azure, Vault) provides cryptographic non-repudiation. GDPR Art.17 erasure with cryptographic receipts handles right-to-erasure without breaking the hash chain.

## Key Types

| Type | Module | Description |
|------|--------|-------------|
| `LedgerEntry` | ledger-api | Base entry record — subjectId, actorId, hash chain, metadata |
| `LedgerAttestation` | ledger-api | Peer verdict (ENDORSED/CHALLENGED/SOUND/FLAGGED) with confidence |
| `LedgerEntryRepository` | ledger-api | Store SPI — save, query by subject/actor/time range |
| `TrustGateService` | ledger-api | Bayesian trust scoring — per-actor, per-capability, per-dimension |
| `LedgerAppender` | ledger-api | High-level append interface with automatic hash chaining |
| `ActorIdentityProvider` | ledger-api | Maps internal IDs to DID-format actor identifiers |
| `AttestorCredibilityPolicy` | ledger-api | Pluggable attestor quality assessment (agreement rate, collusion detection) |

## Quick Start

```xml
<dependency>
  <groupId>io.casehub</groupId>
  <artifactId>casehub-ledger</artifactId>
</dependency>
```

```java
@Inject LedgerAppender appender;
@Inject TrustGateService trustGate;

appender.append(LedgerEntry.builder()
    .subjectId(caseId)
    .actorId("agent-1")
    .content("Approved transaction #4521")
    .build());

ActorScore score = trustGate.currentScore("agent-1", "regulatory-review");
```

## How It Fits

- **Qhorus** extends `LedgerEntry` as `MessageLedgerEntry` — every speech act is audited
- **Engine** captures case lifecycle events in the ledger via `CaseLedgerEventCapture`
- **Agency** uses trust scores for routing decisions (trust-weighted agent selection)
- **Platform** provides document signing (EU DSS 6.2) for cryptographic non-repudiation

## Source

*Detail: [ledger consumer guide](../consumer-guide.md) §Ledger Entries*
