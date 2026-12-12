<!-- GENERATED FILE — do not edit directly.
     Edit claude-md.yaml in this repo + platform.yaml in parent,
     then run: python3 ../parent/docs/claude-md/generate.py
     Source: docs/claude-md/template.md + platform.yaml + claude-md.yaml -->

# CLAUDE.md

**Name:** casehub-parent

## Platform Aggregation Repo

This is the parent repo for the CaseHub platform — a 31-repo Quarkus/Java
infrastructure stack for accountable multi-agent AI systems. This repo owns:
- The parent BOM (dependency versions for all 31 repos)
- Platform documentation (`docs/INDEX.md`, topic chunks, guides)
- Per-repo guide aggregation (`docs/repos/<name>/` via submodules)
- Build infrastructure (`build/` — module ordering, artifact maps)

**Pre-release discipline:**
- Best design is paramount — APIs can change across repos. No backward compatibility constraints.
- Documentation here is the platform's shared knowledge base. Keep it current.

**Key entry points:**
- `docs/INDEX.md` — discovery index for the entire platform
- `docs/brief/PLATFORM-BRIEF.md` — full capability catalog
- `docs/guides/building-apps.md` | `docs/guides/building-platform.md`
- `docs/repos/<name>/` — per-repo guides (submodules, read-only aggregation)

---

## Project Type

**Type:** java

---

## Work Tracking

**Issue tracking:** enabled
**Repository:** casehubio/parent

All commits reference an issue — `Refs #N` or `Closes #N`. Before implementation,
check for an active issue. If none, run issue-workflow Phase 1 first.

---

## Routing

| Artifact | Destination | Notes |
|----------|-------------|-------|
| adr | project | `docs/adr/` |
| specs | project | `docs/specs/` |
| blog | project | `docs/blog/` — promoted at work end |
| design | project | JOURNAL.md in workspace; DESIGN.md merge target is `docs/DESIGN.md` |
| plans | workspace | stay permanently |
| snapshots | workspace | stay permanently |
| handover | workspace |  |

---

## Documentation Index

| Topic | Document | Section |
|-------|----------|---------|
| Platform discovery | `docs/INDEX.md` | — |
| Capability catalog | `docs/brief/PLATFORM-BRIEF.md` | — |
| App builder guide | `docs/guides/building-apps.md` | — |
| Platform builder guide | `docs/guides/building-platform.md` | — |
| Documentation alignment | `docs/guides/documentation-alignment.md` | — |
| Brief framework | `docs/brief/FRAMEWORK.md` | — |
| Application inventory | `docs/APPLICATIONS.md` | — |
| Architecture | `docs/ARCHITECTURE.md` | — |
| DSL conventions | `docs/DSL-STYLE-GUIDE.md` | — |
| Lifecycle state machines | `docs/LIFECYCLE.md` | — |
| Topic chunks | `docs/platform/*.md` | Per-topic (auth, persistence, routing, etc.) |
| Per-repo deep-dives | `docs/repos/<name>/` | Submodule aggregation |
| Config architecture | `docs/config-architecture.md` | — |
| Cross-repo protocols | `../garden/docs/protocols/INDEX.md` | In casehub garden, not here |

---

## Build & Test

```bash
mvn --batch-mode install                 # install parent POM
mvn --batch-mode deploy -DskipTests      # publish (CI only, requires GITHUB_TOKEN)
```

**Module:** `casehub-platform-bootstrap` — ClasspathYamlRegistrar SPI, ClasspathBootstrap scanner, AppManifest model.

**Surefire:** `rerunFailingTestsCount=2` — flaky tests retried twice before failure.

**Cross-repo dispatch:** requires `GH_TOKEN: ${{ secrets.GH_PAT }}` (classic PAT). `GITHUB_TOKEN` is repo-scoped only.

**Versions:** Quarkus `3.39.3`, casehub `0.4-SNAPSHOT`. Bump together across all repos.

---

## Critical Rules

- **Never commit to peer repos.** Each has its own session. Create GitHub issues instead.
- **Protocols live in the garden** (`../garden/docs/protocols/`), not here. They must always land on main regardless of parent's branch.
- **Living docs — check after significant changes:** INDEX.md, building-apps.md, building-platform.md, topic chunks, APPLICATIONS.md, per-repo deep-dives.


---

## IntelliJ MCP Tools

Two servers available: `mcp__intellij__*` and `mcp__intellij-index__*`. Prefer IntelliJ over Bash for all code navigation. Check availability at session start.


---

## Writing Style Guide

Blog and diary entries: load `~/claude-workspace/writing-styles/blog-technical.md` before drafting.
