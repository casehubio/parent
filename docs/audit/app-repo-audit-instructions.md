# App Repo Platform Audit — Instructions

> **Purpose:** Guide an app repo session through its own platform adoption audit.
> The platform audit (`2026-12-25-platform-audit.md`) provides orientation but is
> not the answer — each app repo must re-evaluate capabilities through its own
> domain lens.

---

## What You're Doing

You are auditing what platform capabilities your app repo could benefit from.
The platform audit in this directory catalogues what's available across all 31 repos.
Your job is to:

1. **Re-evaluate** each capability through your domain's use cases — not all of them
   matter to you, and some that the platform audit deprioritized may be critical
   for your domain
2. **Discover** things the platform audit missed that are specifically relevant to
   your domain
3. **Produce** two documents and a set of GitHub issues

---

## Step 1: Read the Platform Audit (orientation only)

Read `parent/docs/audit/2026-12-25-platform-audit.md` for an overview of:
- Major platform shifts (Oct–Dec 2026)
- Capabilities ready for adoption
- Capabilities worth evaluating
- Cross-repo activity summary

**Do not treat this as your findings.** It was written from a devtown perspective
and may over- or under-weight capabilities for your domain.

---

## Step 2: Understand Your Own State

Audit your repo's current state:

1. **Dependencies** — read all pom.xml files. What casehub modules do you depend on?
2. **Imports** — what platform packages does your code actually use?
   `grep -r "import io.casehub" src --include="*.java" | grep -oP 'io\.casehub\.[a-z.]+' | sort -u`
3. **SPI implementations** — what platform SPIs do you implement?
4. **Open issues** — `gh issue list -R casehubio/<repo> --limit 30 --state open`
5. **Recent git history** — `git log --oneline -50`
6. **Blogs** — read your recent blog entries for context on what was built and why
7. **Broken code** — does the build pass? Are there stale references to renamed types
   (e.g., `PlanItemStore` → `PlanModelStore`, `AgentProvider` → `ChatModel`)?
8. **Stale docs** — are ARC42STORIES.MD version references current?

---

## Step 3: Re-evaluate Platform Capabilities Through Your Domain

For each capability in the platform audit, ask:

| Question | If yes | If no |
|----------|--------|-------|
| Does this solve a problem we actually have? | Practical — include in roadmap | Park it |
| Do we have a hand-rolled version of this? | Practical — replace with platform | — |
| Would adopting this require research to figure out what works? | Hand-wavy — park with unpark criteria | — |
| Is there a domain-specific use case the platform audit didn't mention? | Add to your findings | — |

**Also look for capabilities the platform audit doesn't mention** that matter for
your domain. The audit focused on the most broadly applicable features — your domain
may need something niche.

Areas to investigate beyond the platform audit:
- **Your domain's regulatory requirements** — which compliance capabilities matter?
- **Your domain's integration points** — which connectors, worker types, or external
  systems do you need?
- **Your domain's orchestration patterns** — which agency topologies fit your workflows?
- **Your domain's AI needs** — which neocortex capabilities (CBR, RAG, memory, inference)
  apply to your problem space?
- **Your domain's UI needs** — which mosaic components and pages capabilities matter?

---

## Step 4: Deep Dive into Key Platform Repos

Don't rely only on the platform audit's summaries. For repos most relevant to your
domain, do your own investigation:

```bash
# Feature commits since Aug 2026
git -C /Users/mdproctor/claude/casehub/<repo> log --oneline --since="2026-08-01" --no-merges | head -80

# Open issues
gh issue list -R casehubio/<repo> --limit 30 --state open

# Recent blogs
find /Users/mdproctor/claude/casehub/<repo> -path "*/docs/blog*" -name "*.md" | sort -r | head -10

# Consumer guide
cat /Users/mdproctor/claude/casehub/<repo>/docs/guides/consumer-guide.md
```

The repos most likely to have domain-relevant capabilities:
- **platform** — shared SPIs, notifications, auth, secrets, ACL, intent normaliser
- **agency** — orchestration patterns, deliberation protocols, routing, summarisation
- **neocortex** — CBR, RAG, memory, cognitive architecture, knowledge graph
- **engine** — case lifecycle, planning, coordination, worker dispatch
- **eidos** — agent identity, capability health, behavioral signals
- **pages** — UI framework, grid layout, editors, push protocol, auth UI
- **mosaic** — 66 domain components

---

## Step 5: Produce Outputs

### Output 1: Revised Platform Audit Findings (in parent)

Write `parent/docs/audit/2026-12-25-<your-repo>-audit.md` with:

1. **Your current state** — modules, SPI implementations, dependencies, open issues
2. **Broken/stale code** — anything that doesn't build or references old APIs
3. **Platform adoption opportunities** — grouped by tier:
   - Tier 1: Direct fit, high value for your domain
   - Tier 2: Strong fit, moderate effort
   - Tier 3: Worth evaluating
4. **Frontend adoption** — mosaic components and pages capabilities for your domain
5. **Unused capabilities** — what's available but not used
6. **Practical vs hand-wavy** — separate clearly, with "unpark criteria" for hand-wavy items
7. **Recommended priority** — sequenced epics

Where your findings differ from the platform audit's characterization (e.g., something
it called "worth evaluating" is actually critical for your domain, or something it
called "ready to adopt" is hand-wavy for your use case), say so explicitly.

### Output 2: Roadmap (in your repo)

Write `<your-repo>/docs/plans/2026-12-25-platform-adoption-roadmap.md` with:
- Concrete epics, practical items only
- Dependencies between epics
- Gates for each epic
- Parked items with explicit unpark criteria

### Output 3: GitHub Issues

File epic issues on GitHub for each roadmap phase. Include:
- Context and audit reference
- Checklist of items in scope
- Gate criteria
- Scale/Complexity estimate
- Dependencies on other epics

---

## Anti-Patterns

| Don't | Do instead |
|-------|-----------|
| Copy devtown's roadmap with find-and-replace | Re-evaluate each item through your domain |
| Include hand-wavy items as epics | Park them with explicit unpark criteria |
| Accept the platform audit's priorities as yours | Your domain has different priorities |
| Skip the git log / issue / blog investigation | The platform audit's summaries are stale — check the source |
| File 20 epics | 4–6 concrete epics with clear gates |
| Mix practical and research items | Separate them clearly |

---

## Example Domain Reframing

The platform audit says `@RequiresConfirmation` is for "merge operations, force-push,
branch deletion." For fsitrading, the reframing might be:

> **`@RequiresConfirmation` for trade execution, position changes, and overnight bot
> configuration changes.** MiFID II requires human oversight for certain trade sizes
> and instrument classes. The confirmation gate mechanism maps directly to regulatory
> best-execution obligations. This is Tier 1 for fsitrading, not Tier 2 as the
> platform audit suggests.

That's the kind of domain-specific re-evaluation this audit should produce.
