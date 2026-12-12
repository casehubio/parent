# casehub-scaffold -- Contributor Guide

> Reference deployment template internals for platform contributors.

**GitHub:** [casehubio/scaffold](https://github.com/casehubio/scaffold)

---

## Module Structure

| Module | Responsibility |
|--------|----------------|
| `scaffold-backend` | Quarkus app — REST endpoints wrapping `casehub-engine`, CDI wiring for all foundation SPIs, standard deployment configuration |

## Architecture

Scaffold follows the standard CaseHub application pattern:
- Domain logic in the app module
- Foundation SPIs satisfied via CDI (`@ApplicationScoped` implementations)
- Engine case definitions in YAML or Java DSL
- Platform identity, preferences, and notifications wired via standard CDI

## Dependencies

| Dependency | Purpose |
|-----------|---------|
| casehub-engine | Case orchestration |
| casehub-ledger | Tamper-evident audit |
| casehub-work | Human task inbox |
| casehub-qhorus | Agent communication |
| casehub-platform | Shared services (identity, preferences) |
| casehub-worker | Worker primitives |

## Test Conventions

Standard CaseHub test patterns apply — see platform protocols.
