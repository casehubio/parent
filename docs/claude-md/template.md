<!-- GENERATED FILE — do not edit directly.
     Edit claude-md.yaml in this repo + platform.yaml in parent,
     then run: python3 ../parent/docs/claude-md/generate.py
     Source: docs/claude-md/template.md + platform.yaml + claude-md.yaml -->

# CLAUDE.md

**Name:** {{ name }}
{% if is_parent %}

## Platform Aggregation Repo

This is the parent repo for the CaseHub platform — a {{ platform.repo_count }}-repo Quarkus/Java
infrastructure stack for {{ platform.short_description }}. This repo owns:
- The parent BOM (dependency versions for all {{ platform.repo_count }} repos)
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
{% else %}

## CaseHub Platform Context

**This repo:** {{ description }}

**CaseHub** is a {{ platform.repo_count }}-repo Quarkus/Java platform for {{ platform.short_description }}.
Four tiers:
{% for tier_name, tier_repos in tiers.items() %}
- **{{ tier_name | capitalize }}:** {{ tier_repos | join(', ') }}
{% endfor %}

This repo sits in the **{{ tier }}** tier.

**Pre-release discipline:**
- Best design is paramount — APIs can change across repos. No backward compatibility constraints.
- Right work in the right repo. Check platform docs first: does this already exist? Is this the right owner?
- Check decisions against the platform for coherence. Don't reinvent what another repo provides.

**Documentation — read via parent, write locally:**

Read all docs — including this repo's — through parent:
- `../parent/docs/INDEX.md` — start here, links to every repo and topic
- `../parent/docs/brief/PLATFORM-BRIEF.md` — full capability catalog
- `../parent/docs/repos/<name>/` — any repo's guides via submodule
- GitHub fallback: `https://raw.githubusercontent.com/casehubio/parent/main/docs/`

Parent aggregates all {{ platform.repo_count }} repos as submodules under `docs/repos/<name>/`.
That includes this repo — don't follow links back into your own repo
through parent; you're already here.

Parent is READ-ONLY. Never commit or write to parent.

Write guide updates to this repo's local copies:
- `docs/guides/consumer-guide.md`
- `docs/guides/contributor-guide.md`

CI syncs local guides into parent's copies automatically.
{% endif %}

---

## Project Type

**Type:** {{ project_type }}
{% if stack %}
**Stack:** {{ stack }}
{% endif %}
{% if role %}

{{ role }}
{% endif %}

---
{% if work_tracking %}

## Work Tracking

**Issue tracking:** enabled
**Repository:** {{ github }}

All commits reference an issue — `Refs #N` or `Closes #N`. Before implementation,
check for an active issue. If none, run issue-workflow Phase 1 first.

---
{% endif %}
{% if routing %}

## Routing

| Artifact | Destination | Notes |
|----------|-------------|-------|
{% for r in routing %}
| {{ r.artifact }} | {{ r.destination }} | {{ r.get('notes', '') }} |
{% endfor %}

---
{% endif %}
{% if documentation_index %}

## Documentation Index

| Topic | Document | Section |
|-------|----------|---------|
{% for d in documentation_index %}
| {{ d.topic }} | `{{ d.document }}` | {{ d.section }} |
{% endfor %}

---
{% endif %}

## Build & Test

```bash
{% for cmd in build.commands %}
{{ cmd }}
{% endfor %}
```

{% if build.notes %}
{% for note in build.notes %}
{{ note }}

{% endfor %}
{% endif %}
{% if shared.quarkus_version and project_type == 'java' %}
**Versions:** Quarkus `{{ shared.quarkus_version }}`, casehub `{{ shared.casehub_version }}`. Bump together across all repos.
{% endif %}

---
{% for section in repo_sections %}

## {{ section.title }}

{{ section.content }}

---
{% endfor %}
{% if critical_gotchas %}

## Critical Gotchas

These cause silent failures — read before making changes in the relevant area.

{% for gotcha in critical_gotchas %}
- {{ gotcha }}
{% endfor %}

---
{% endif %}

## IntelliJ MCP Tools

{{ shared.intellij_mcp }}

---

## Writing Style Guide

{{ shared.writing_style }}
