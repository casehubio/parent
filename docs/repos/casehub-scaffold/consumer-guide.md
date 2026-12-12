# casehub-scaffold -- Consumer Guide

> Reference deployment template for CaseHub applications.

**GitHub:** [casehubio/scaffold](https://github.com/casehubio/scaffold)
**Tier:** Application

---

## What It Is

Scaffold is a reference deployment template that demonstrates the standard patterns for building a CaseHub application. It provides a minimal working Quarkus app with the platform foundation wired in, serving as the starting point for new domain applications.

## Module Structure

Single Maven module:

| Module | Responsibility |
|--------|----------------|
| `scaffold-backend` | Quarkus app with platform foundation dependencies, standard CDI wiring, REST endpoints, and configuration templates |

## Quick Start

```bash
mvn clean install -f scaffold-backend/pom.xml
java -jar scaffold-backend/target/quarkus-app/quarkus-run.jar
```

## Platform Dependencies

Depends on the full foundation stack: engine, ledger, work, qhorus, platform, worker.
