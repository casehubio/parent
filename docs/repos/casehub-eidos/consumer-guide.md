# casehub-eidos -- Consumer Guide

> Structured agent identity for LLM agents on the CaseHub platform.

**GitHub:** [casehubio/eidos](https://github.com/casehubio/eidos)
**Tier:** Extension (API: Tier 1 pure Java; Runtime: Quarkus extension)

---

## Purpose

Any Quarkus app that depends on `casehub-eidos` can register agents with structured descriptors (identity, slot, capabilities, disposition, goals, constraints), discover agents by slot, capability, domain, or goal, probe whether a declared capability is currently operable, render system prompts from descriptors in multiple formats, and track personality alignment via disposition health probing.

---

## Modules to Depend On

| artifactId | When to use | What you get |
|---|---|---|
| `casehub-eidos-api` | Always -- compile dependency | Domain types: `AgentDescriptor`, `AgentCapability`, `AgentDisposition`, `AgentGoal`, `AgentConstraint`, `AgentMatch`, `AgentQuery`, `AgentRegistry`, `AgentSelector`, `SelectionContext`, `CapabilityHealth`, `SystemPromptRenderer`, `PromptAssembler`, `VocabularyRegistry`, `TemplateRegistry`, `DispositionHealth`, `DispositionEvolution`, `AgentStateStore`, `BehavioralSignalStore`, `DispositionSignalStore`. SPIs in `api.spi`: `AgentDescriptorRegistrar`, `VocabularyRegistrar`, `TemplateRegistrar`, `PromptContributor`. Utilities: `CapabilityResolver`, `BehavioralExpectations`, `AgentDescriptorComparator`, `DisplayTermResolver`. Sealed types: `MatchDegree`, `CapabilityStatus`, `AgentSelection`, `DispositionStatus`, `EvolutionResult`. Enums: `EscalationKind`, `NeighborRelation`, `PromptTier`. Records: `Collaborator`, `PromptBlock`, `AssembledPrompt`. SPIs: `RuntimeCollaborationQuery`. Pure Java + `casehub-platform-api` (for `ModelQuery`), no CDI. |
| `casehub-eidos` | Always -- runtime dependency | Quarkus extension: CDI registry, health implementations, renderer, JPA persistence, Flyway migrations. `@DefaultBean` for all SPIs. |
| `casehub-eidos-memory` | Tests and prototyping | `@Alternative @Priority(1)` in-memory implementations: `InMemoryAgentRegistry`, `InMemoryTemplateRegistry`, `InMemoryAgentStateStore`, `InMemoryBehavioralSignalStore` (per-signal TTL via `@ConfigProperty`), `InMemoryDispositionSignalStore` (ConcurrentHashMap, record key, atomic per-entry decay), `InMemoryRenderedPromptCache`. Activate by adding as dependency. |
| `casehub-eidos-vocab` | Optional -- domain vocabularies | Well-known vocabularies: `SvoTerm`, `ConscientiousnessTerm`, `CasehubSlotTerm`, `BelbinTerm` (9 team roles), `DiscTerm` (4 DISC types, `axisExactMatch`), `ThomasKilmannTerm` (5 conflict modes), `CasehubCapabilityTerm` (hierarchical capability taxonomy), `JungianFunctionTerm` (8 cognitive functions with `axisExactMatch`, `shadow()`, `opposite()`, `compatibleAuxiliaries()`), `MbtiTypeTerm` (16 MBTI types with `specializes()` to `JungianFunctionTerm`, `defaultProfile()`), `JungianEvolutionType` (4 JPAF reflection types), `ModelTierTerm` (4 LLM model tiers with linear subsumption FLAGSHIP→STANDARD→FAST, EMBEDDING standalone), `ArchetypeTerm` (48 sub-archetypes in 12 families from Hartwell & Chen, with `family()`, `validAdjectives()`, `invalidAdjectives()`), `ArchetypeFamily` (12 families grouped by 4 motivation quadrants), `ArchetypeCompatibility` (framework-to-archetype mapping), `ArchetypeResolver` (set-intersection archetype derivation). All optional -- consumers define their own vocabularies. |
| `casehub-eidos-annotations` | Optional -- annotation-driven identity | Quarkus extension: `@Identity` (+ `weightsFingerprint`, `modelVersion`), `@Disposition` (+ `@DispositionWeight[]` weighted profiles, `mbtiType`, `enneagramType`, `@AxisVocabulary[]`), `@AgentGoals`, `@AgentConstraints` generate `AgentDescriptorRegistrar` beans at build time. `@AgentCapabilityDef` (repeatable, full capability metadata with `@EpistemicDomain`) — merge semantics with `@Discoverable` (union, name collision → build error). `@AgentTemplateRef` (repeatable, with `@TemplateArg`). `@ExtensionData` (with `@ExtensionEntry` for flat key-value extension data). Build-time validation: NaN guards, range checks, duplicate detection, orphan warnings. Depends on `casehub-eidos`. |
| `casehub-eidos-routing` | Optional -- engine-aware selection | `EngineAwareAgentSelector` `@Alternative @Priority(1)`. Bridges `AgentMatch` → `AgentCandidate` → `AgentRoutingStrategy`. Requires `casehub-engine-api` on classpath. Displaces `SimpleAgentSelector` via CDI priority. Add when deploying with casehub-engine for trust-maturity-model-compliant selection. |
| `casehub-eidos-org-api` | Optional -- org model compile dependency | Organizational model types: `OrganizationalUnit`, `AgentRelationship`, `Membership`, `RelationshipKind`, `RelationshipScope`, `AttestationGrant`, `OrgQuery`, `OrgRegistry` SPI, `OrgRegistrar` SPI, `OrgStructure` DSL. Pure Java + `casehub-platform-api` (for `ModelQuery`), no CDI. |
| `casehub-eidos-org` | Optional -- org model runtime | `OrgBootstrap` (startup registrar discovery), `OrgGoalCompiler` (desiredstate integration), `ClasspathYamlOrgRegistrar` (META-INF/eidos/organization.yaml), YAML Jackson module. Trust relevance: `OrgProximityRelevanceFactor` (attestation relevance via org distance), `OrgDistanceAttestationEnricher` (write-time org distance snapshot). Requires `casehub-ledger-api` on classpath. |
| `casehub-eidos-org-memory` | Tests and prototyping | `@Alternative @Priority(1)` `InMemoryOrgRegistry` with cycle detection. Activate by adding as dependency. |
| `casehub-eidos-org-annotations` | Optional -- annotation-driven org structure | Quarkus extension: `@OrgUnit`, `@OrgMembers`, `@Supervises` (repeatable), `@OrgRelationships` generate `OrgRegistrar` beans at build time. Depends on `casehub-eidos-org`. |
| `casehub-eidos-graph` | Optional -- knowledge graph | Graph SPIs: `AgentGraphStore` (write task/outcome/attestation events), `AgentGraphQuery` (read agent history, rank agents by outcome), `AgentGraphBackfill` (ledger ingestion), `TaskSemanticEnricher` (application-tier enrichment). JPA persistence with Flyway V3. Activates by classpath presence. |

**Maven coordinates:** `groupId: io.casehub`, root package: `io.casehub.eidos`, API package: `io.casehub.eidos.api`, SPI package: `io.casehub.eidos.api.spi`.

---

## Key Abstractions

### AgentDescriptor

Structured agent identity record with these fields:

- **Identity:** `agentId`, `name`, `version`, `provider`, `modelFamily`, `modelVersion`, `weightsFingerprint`
- **Slot:** open `String` -- domain-defined (e.g. `"planner"`, `"reviewer"`). Platform never constrains.
- **Archetype:** optional `String` -- personality identity from the Hartwell & Chen archetype vocabulary (e.g. `"detective"`, `"mentor"`, `"engineer"`). Open string following the slot pattern. Auto-derived from personality framework values at registration time when not set explicitly.
- **Archetype Adjectives:** `List<String>` -- optional personality refinement adjectives (e.g. `["meticulous", "persistent"]`). Must be empty when archetype is null. Max 10 adjectives, 50 chars each.
- **Avatar:** optional `String` -- compact visual identity code (e.g. `"mythic:P1B"`) or external image URL (`"https://..."`). Auto-derived from archetype at registration time when not set explicitly. Collection codes are rendered client-side from SVG part libraries; external URLs are rendered as `<img>`. Max 500 chars. See casehub-mosaic#167.
- **Capabilities:** `List<AgentCapability>` -- what the agent can do. Names must be unique within a descriptor.
- **Disposition:** `AgentDisposition` -- behavioural profile with weighted multi-valued axes.
- **Goals:** `List<AgentGoal>` -- standing, identity-level goals (BDI-inspired). Unique names enforced.
- **Constraints:** `List<AgentConstraint>` -- operational limits with severity (HARD/SOFT). Unique names enforced.
- **Briefing:** free-text field for holistic personality prose (supports newlines).
- **Templates:** `List<TemplateRef>` -- references to reusable prose templates with variable substitution.
- **Provider Configs:** `List<ProviderConfig>` -- optional provider-specific configuration. Each `ProviderConfig` has a `providerName` (String, required) and `config` (Map<String, String>, optional). Provider names must be unique within a descriptor (max 10). Use to bind agents to runtime infrastructure: e.g. Claudony pool bindings (`providerName: claudony`, `config: {pool: my-pool}`). Rendered in A2A_CARD only, suppressed in MARKDOWN/PROSE.
- **Extension Data:** `Map<String, Object>` -- optional, application-owned configuration bag. Supports nested maps, lists, and primitives. Never rendered in prompts. Use reverse-domain key convention (e.g. `io.casehub.manor.socialConfig`). Max estimated size: 64KB. Declare via YAML (full nested structures) or `@ExtensionData` annotation (flat key-value pairs).
- **Tenancy:** `tenancyId` is always required. All operations are tenancy-scoped.

**Vocabulary resolution:** `domainVocabulary` sets the default vocabulary URI for all fields. Per-field overrides: `slotVocabulary`, `dispositionVocabulary`. Per-axis override: `axisVocabularies(Map<DispositionAxis, String>)` -- most specific wins.

**Visibility:** Goals and constraints carry `Visibility.PRIVATE` or `Visibility.PUBLIC`. Private items appear in the owning agent's prompt only -- absent from `A2A_CARD`.

### AgentCapability

Declares a named capability with operational metadata:

- `name` (String, required) -- capability identifier, unique within descriptor
- `description` (String, optional, <=500 chars) -- human- and machine-readable capability semantics
- `capabilityVocabulary` (String, optional) -- grounds the capability name in a registered vocabulary for subsumption matching
- `qualityHint` (Double, 0--1) -- self-declared quality prior
- `latencyHintP50Ms` (Long) -- expected p50 latency in milliseconds
- `costHint` (String) -- free-text cost signal
- `inputTypes` / `outputTypes` (List<String>) -- type schema for capability I/O
- `tags` (List<String>) -- free-form tags
- `epistemicDomains` (Map<String, Double>) -- domain-specific confidence, e.g. `{"java": 0.95, "rust": 0.42}`
- `excludedDomains` (Set<String>) -- domains the agent refuses to handle; validated against `epistemicDomains` at construction (no overlap allowed). Persisted as `@ElementCollection` in JPA, used by `AgentQuery.taskDomain` pre-filter.
- `modelRef` (String, optional) -- string shorthand for model selection: alias name (e.g. `"reasoning-heavy"`), tier ref (e.g. `"tier:FLAGSHIP"`), or model ID. Mutually exclusive with `model`.
- `model` (ModelQuery, optional) -- inline constraint query from `casehub-platform-api`: tier, capabilities, vendor, family, locality, max cost, min context, min output, prefer vendor. Mutually exclusive with `modelRef`. Tier validated against `urn:casehub:vocab:model-tier` when the vocabulary is registered. Platform reads these at dispatch time to resolve a concrete model.

`epistemicDomains` qualifies *how well* the agent handles the declared capability in specific subject domains -- it is not a list of separate capabilities.

### AgentDisposition

Multi-valued behavioural profile with weighted axes:

- `socialOrient`, `ruleFollowing`, `riskAppetite`, `autonomy`, `conflictMode` -- each `List<DispositionValue>` (term + weight 0.0--1.0)
- `delegation` -- boolean, whether the agent may delegate tasks (separate from axes)
- `dispositionProfile` -- holistic cognitive profile as `List<DispositionValue>`, used for Jungian personality modeling

Single-valued convenience: `Builder.socialOrient("collaborative")` creates a single `DispositionValue` with weight 1.0. Multi-valued: `Builder.socialOrient(DispositionValue.of("collaborative"), new DispositionValue("independent", 0.3))`.

`get(DispositionAxis)` maps enum value to the corresponding axis field. `primaryTerm(DispositionAxis)` returns the first term or null.

### AgentGoal

First-class goal record: `name`, `description`, `priority` (PRIMARY/SECONDARY), `visibility` (PUBLIC/PRIVATE), `capabilities` (List<String>, maps to declared `AgentCapability.name()` on the same descriptor). Empty list = cross-cutting goal affected by any capability failure; non-empty = affected only when a listed capability fails. Cross-validated at construction: every name must match a declared capability. BDI-inspired naming: goals are what the agent *wants* (standing, identity-level). `GoalContext` on `AgentPromptContext` is what the agent is doing right now (ephemeral, per-invocation).

### AgentConstraint

Operational constraint record: `name`, `description`, `visibility` (PUBLIC/PRIVATE), `severity` (HARD/SOFT). Severity-discriminated rendering: HARD constraints render with emphasis, SOFT constraints render as preferences.

### AgentRegistry

SPI for register, findById, and find(AgentQuery).

- `register(AgentDescriptor)` -- stores or updates a descriptor
- `findById(agentId, tenancyId)` -- exact lookup, returns `Optional<AgentDescriptor>`
- `find(AgentQuery)` -- returns `List<AgentMatch>`, each carrying the matched `AgentDescriptor` + nullable `ResolvedCapability` (the declared capability that matched and the OWLS-MX `MatchDegree`). Results ordered by match quality (Exact > Plugin > Specialization) when capability is queried.

### Effective (Composed) Identity

`EffectiveAgentResolver` returns the agent descriptor with all registered overlays applied -- lived personality evolution, and any other composition participants.

```java
@Inject EffectiveAgentResolver resolver;

// Composed view -- authored + overlays
Optional<AgentDescriptor> effective = resolver.resolve("agent-id", "tenant-id");

// Authored view -- registry only, no overlays
Optional<AgentDescriptor> authored = agentRegistry.findById("agent-id", "tenant-id");
```

Use `resolve()` when you need the agent's current effective identity (prompt rendering, dispatch decisions). Use `findById()` when you need the authored baseline (re-registration, admin, boot path).

When no overlays are registered, `resolve()` returns the authored descriptor unchanged.

### AgentQuery

Query builder with factory methods:

| Factory | Filters by |
|---|---|
| `bySlot(slot, tenancyId)` | Slot only |
| `byCapability(capabilityName, tenancyId)` | Capability name |
| `bySlotAndCapability(slot, capabilityName, tenancyId)` | Both slot and capability |
| `byCapabilityAndDomain(capabilityName, taskDomain, tenancyId)` | Capability + domain pre-filter (agents whose `excludedDomains` contain the taskDomain are filtered out) |
| `byGoal(goalName, tenancyId)` | Goal name (exact match, no subsumption) |
| `byProximity(capabilityName, maxDepth, tenancyId)` | Capability space neighbors within `maxDepth` hierarchy levels (exact matches excluded) |
| `byProximityAndDomain(capabilityName, maxDepth, taskDomain, tenancyId)` | Proximity + domain pre-filter |
| `all(tenancyId)` | All descriptors in tenancy |

`tenancyId` is always required -- all queries are tenancy-scoped.

**Proximity queries:** `byProximity` finds agents whose vocabulary-grounded capabilities are within `maxDepth` levels in the hierarchy. Exact matches are excluded (proximity means "nearby", not "identical"). Only vocabulary-grounded capabilities participate -- ungrounded capabilities have no proximity concept. Results carry `ResolvedCapability` with `MatchDegree` (Plugin or Specialization with depth). Results ordered by match quality.

### CapabilityHealth

SPI: `probe(AgentDescriptor, capabilityTag, ProbeContext)` returns sealed `CapabilityStatus`.

**ProbeContext:** `taskDomain` is the *subject domain* of the task (e.g. `"rust"` within a `"code-review"` capability). `taskMetadata` carries additional key-value context. Factory: `ProbeContext.of(taskDomain)`.

**CapabilityStatus** sealed hierarchy:

| Status | Meaning |
|---|---|
| `Ready` | Capability is operable |
| `Degraded(reason, detail)` | Agent is in temporary degradation (rate-limited, context-exhausted, overloaded, domain-mismatch) |
| `Overloaded(pressure, threshold)` | Agent above capacity threshold -- live signal from `ActorCapacityView` (platform-api); excluded from selection |
| `Unavailable(reason)` | Capability not declared |
| `EpistemicallyWeak(domain, confidence)` | Confidence below threshold for the task domain |
| `Excluded(domain, source, declineCount)` | Domain excluded -- source is `DECLARED` (from `excludedDomains`) or `LEARNED` (from accumulated DECLINE signals) |
| `BehavioralViolation(violations, kind)` | Compliance violation -- `PER_DIMENSION` (single dimension spike) or `AGGREGATE` (cross-dimensional drift) |

**Probe order:** Degraded -> Overloaded -> Unavailable -> Excluded(DECLARED) -> Excluded(LEARNED) -> EpistemicallyWeak -> BehavioralViolation -> Ready.

**Engine integration:** `WorkOrchestrator` calls `probe()` at dispatch time. Workers without a descriptor skip the probe and are assumed capable.

### DispositionHealth

Disposition-level health probing for personality alignment:

- `probe(AgentDescriptor, ProbeContext)` returns sealed `DispositionStatus`:
  - `Aligned(effectiveWeights)` -- personality is stable
  - `Drifted(effectiveWeights, mostActivated, driftMagnitude)` -- personality has drifted from baseline
  - `EvolutionPending(type, candidateFunction, effectiveWeights)` -- structural personality change detected

### DispositionEvolution

- `evaluate(AgentDescriptor, EvolutionPending)` returns sealed `EvolutionResult`:
  - `Evolved(newProfile, previousTypeLabel, newTypeLabel)` -- profile updated
  - `Dampened(decayFactor)` -- evolution rejected, signals decayed

### SystemPromptRenderer

SPI: `render(AgentDescriptor, AgentPromptContext)` returns `RenderedPrompt(content, format, descriptorHash, contextHash, enriched)`.

**AgentPromptContext:** carries `Optional<GoalContext>`, `List<Resource>`, `situationalContext`, `RenderFormat`. Re-renderable as agent context evolves. Factory: `AgentPromptContext.forFormat(format)`.

**Three output formats:**

| Format | Purpose | Includes |
|---|---|---|
| `MARKDOWN` | Claude and markdown-capable models | Structured markdown with capability names, descriptions, I/O types. Numeric routing signals suppressed. |
| `PROSE` | OpenAI, Gemini, Grok, Qwen, Mistral, Llama | Flowing paragraphs. Numeric routing signals suppressed. |
| `A2A_CARD` | Machine-readable agent card (JSON) | Full routing signals: `qualityHint`, `latencyHintP50Ms`, `costHint`, `epistemicDomains`, `model` (string ref or constraint object), `inputTypes`/`outputTypes`, `excludedDomains`. Slot and disposition with vocabulary context. `frameworks` array of actively-instantiated vocabulary URIs. |

**Semantic enrichment:** Two-step render pipeline -- structural assembly then optional LangChain4j `ChatModel` semantic pass. Falls back to structural output when no `ChatModel` is available. `RenderedPrompt.enriched` is true when LLM enrichment was applied.

**Caching:** `RenderedPromptCache` SPI enables prompt caching. `descriptorHash` and `contextHash` on `RenderedPrompt` enable cache invalidation.

### PromptAssembler

SPI: `assemble(AgentDescriptor, AgentPromptContext)` returns `AssembledPrompt(systemPrompt, userMessage)`. Use instead of `SystemPromptRenderer.render()` when the agent needs tagged blocks (cognitive state, commands, conversation).

**How it works:** Collects blocks from the existing renderer (IDENTITY tier) and all `PromptContributor` SPI implementations. Sorts by `PromptTier` (IDENTITY → COGNITIVE → COMMAND → CONVERSATION), then by salience (descending, default 0.0) within tier. Routes: IDENTITY tier → `systemPrompt`, all others → `userMessage`. Tagged blocks render as `[TAG]\ncontent`; untagged blocks render as bare content. Blocks separated by `\n\n`. Fail-open: if a contributor throws, it is logged and skipped.

**When to use:** Apps with cognitive agents (neocortex integration). Apps without cognitive agents continue using `SystemPromptRenderer.render()`.

### PromptContributor (SPI)

Implement to inject blocks into the tagged prompt assembly. CDI-discovered via `Instance<PromptContributor>`.

```java
@FunctionalInterface
public interface PromptContributor {
    List<PromptBlock> contribute(AgentDescriptor descriptor, AgentPromptContext context);
}
```

Each block carries a `PromptTier` determining its position and destination. Use `PromptBlock` convenience factories: `identity(content)`, `cognitive(tag, content)`, `command(content)`, `conversation(content)`. Contributors needing request-scoped state inject it via CDI `@RequestScoped` beans internally.

### PromptBlock and PromptTier

`PromptBlock(PromptTier tier, String tag, float salience, String content)` -- the universal unit of prompt content. `PromptTier` enum: `IDENTITY` (system prompt), `COGNITIVE` (user message, absorb), `COMMAND` (user message, execute), `CONVERSATION` (user message, respond). `tier.isSystemPrompt()` returns true for IDENTITY only.

### VocabularyRegistry

SPI for term registration, resolution, hierarchy, and cross-vocabulary equivalence.

**Registration:** Vocabularies are Java enums implementing `VocabularyTerm`, annotated with `@VocabularyMetadata(uri, name, version, description)`. `CdiVocabularyRegistry` discovers `VocabularyRegistrar` CDI beans at startup.

**Resolution:** `resolve(vocabUri, value)` resolves primary value or alias. Typed overload: `resolve(Class<T>, value)` returns typed constant.

**Cross-vocabulary equivalence:** `equivalentValues(fromUri, value, toUri)` for axis-unaware mapping. `equivalentValues(fromUri, value, toUri, DispositionAxis)` for axis-aware mapping. Via `VocabularyTerm.exactMatch()` and `VocabularyTerm.axisExactMatch()`.

**Hierarchy:** XKOS-style hierarchy via `VocabularyTerm.specializes()` enables cross-vocabulary subsumption. `match()` returns `MatchDegree` (Exact, Plugin(depth), Specialization(depth), None). `subsumes()`, `ancestors()`, `descendants()`, `expandForMatchingByVocabulary()`.

### DisplayTermResolver

SPI for resolving vocabulary term values to display labels with cross-vocabulary terminology swap.

**Direct resolution:** `resolveLabel(value, vocabUri)` -- looks up value in the vocabulary, returns `term.label()` or raw value if not found.

**Cross-vocabulary swap:** `resolveLabel(value, sourceVocabUri, targetVocabUri)` -- resolves in source vocabulary, finds equivalent in target via `equivalentValues()`, returns target label. Falls back to source label if no cross-vocab match exists.

**Axis-aware swap:** `resolveLabel(value, sourceVocabUri, targetVocabUri, axis)` -- uses `axisExactMatch()` for disposition terms (DISC, Thomas-Kilmann, Belbin) where axis-unaware `exactMatch()` returns empty.

**Auto-discovery:** When `sourceVocabUri` is null, searches all registered vocabularies (best-effort, first match). Prefer explicit `sourceVocabUri` from the domain object (`descriptor.vocabUriForSlot()`, `unit.kindVocabulary()`).

`DefaultDisplayTermResolver` `@DefaultBean` in eidos-runtime delegates to `VocabularyRegistry`. Temporary home -- moves to platform-api (casehubio/platform#283).

### TemplateRegistry / DescriptorTemplate

Reusable prose fragments for agent system prompts:

- `DescriptorTemplate(id, name, parameters, content)` -- template with `${variable}` placeholders
- `TemplateRef(templateId, args)` on `AgentDescriptor.templates()` -- reference with argument binding
- `TemplateRegistry` SPI: `register(template)`, `resolve(id)`, `all()`
- Three-layer validation: compact constructors (structural), registry (placeholder vs declared parameters), collector (ref resolution + arg completeness)
- Rendered after capabilities, before disposition/briefing in MARKDOWN/PROSE; excluded from A2A_CARD

### AgentDescriptorRegistrar SPI

`@FunctionalInterface` SPI in `api.spi`: `List<AgentDescriptor> descriptors()`. CDI beans implementing this interface are discovered at startup and their descriptors bulk-registered. Bootstrap validates no duplicate `(agentId, tenancyId)` pairs.

**ClasspathYamlDescriptorRegistrar** -- `@ApplicationScoped` implementation scanning `META-INF/eidos/descriptors.yaml` from the classpath. Multiple YAML files across JARs are merged. Supports full `AgentDescriptor` fields including `briefing`, `axisVocabularies`, `disposition` (with `mbtiType` and `dispositionProfile`), and `capabilities` (with `excludedDomains`). Supports yaml-core preprocessing: `${var.*}` variables (static, from YAML `variables` section), `${config.*}` variables (from Quarkus MicroProfile Config), `forEach` expansion (named iteration groups, inline lists, CSV data sources via `dataSources` section), and `when` conditional inclusion. Expansion limit: 100 per template. All preprocessing keys (`variables`, `iterations`, `dataSources`, `forEach`, `when`) are optional — existing YAML without them works unchanged.

**Annotation-driven registration** (requires `casehub-eidos-annotations`) -- annotate an interface with `@Identity(slot = "analyst")` and optionally `@Disposition`, `@AgentGoals`, `@AgentConstraints`, `@Discoverable`. The build extension generates `AgentDescriptorRegistrar` beans at build time. `agentId` defaults to kebab-cased class name (acronym-aware: `HTMLParser` → `html-parser`). `tenancyId` from MicroProfile config `casehub.eidos.annotations.default-tenancy-id` (default: `"default"`). When vocabulary modules are on the classpath, disposition terms are validated at build time. Full annotation parity: `@Identity` supports `weightsFingerprint` and `modelVersion`; `@Disposition` supports `@DispositionWeight[]` weighted profiles (replaces `String[]`), `mbtiType`/`enneagramType` convenience derivation (via `PersonalityTypeDeriver` with `VocabularyRegistry` injection), and `@AxisVocabulary[]` per-axis vocabulary overrides. `@AgentCapabilityDef` (repeatable) declares full capability metadata (description, qualityHint, latencyHintP50Ms, costHint, inputTypes, outputTypes, tags, `@EpistemicDomain[]`, excludedDomains) -- merge semantics with `@Discoverable` (union; name collision → build-time error). `@AgentTemplateRef` (repeatable) with `@TemplateArg(key, value)` for template args. Build-time validation: NaN guards on doubles, range checks, duplicate capability/axis detection, orphan annotation warnings.

### AgentDescriptorComparator

Utility for drift detection between desired and actual descriptors. `compare(AgentDescriptor desired, AgentDescriptor actual)` returns `ComparisonResult(List<FieldDrift>)` -- empty list means match. Compares 19 top-level fields, 7 disposition fields, 10 per-capability fields, 3 per-goal fields, and 3 per-constraint fields.

### AgentSelector

SPI for selecting the best agent from `AgentRegistry.find()` results. Inject `AgentSelector` and call `select(List<AgentMatch>, SelectionContext)` -- returns sealed `AgentSelection`:

- `Selected(agent, resolvedCapability, trustScore, diversityBonus, reason)` -- best agent found
- `NoneQualified(reason)` -- no candidates passed health/trust filters
- `Escalated(capabilityName, kind, reason)` -- borderline stalemate or no qualified agent

```java
@Inject AgentSelector selector;

var matches = registry.find(AgentQuery.byCapabilityAndDomain("summarize", "legal", "tenancy-1"));
var selection = selector.select(matches, new SelectionContext("tenancy-1", "summarize", "legal"));
switch (selection) {
    case AgentSelection.Selected s -> log.info("Selected {} (score {}, diversity bonus {})",
            s.agent().agentId(), s.trustScore(), s.diversityBonus());
    case AgentSelection.NoneQualified nq -> log.warn("No agents: {}", nq.reason());
    case AgentSelection.Escalated e -> log.warn("Escalated: {}", e.reason());
}
```

**Default:** `SimpleAgentSelector` -- health filter, trust scoring via `TrustScoreSource` (ledger), diversity bonus from `DiversityAssessmentSource`. Displaced by `EngineAwareAgentSelector` when `casehub-eidos-routing` is on the classpath.

**Diversity bonus** rewards agents whose trust evidence comes from diverse sources. Two components:

1. **Unit diversity** -- evidence from multiple, structurally distant org units
2. **Actor type diversity** -- evidence from different mechanism types (HUMAN, AGENT, SYSTEM) weighted by epistemic independence and scaled by count evenness

The bonus is additive to the trust score and typically small (0.0--0.05 range), acting as a tiebreaker among similarly-trusted agents. The bonus only activates when a `DiversityAssessmentSource` CDI bean is resolvable (e.g. via `casehub-eidos-memory` or a persistent implementation). Without one, the bonus is always 0.0.

---

## Knowledge Graph (casehub-eidos-graph)

Optional module providing agent task and outcome tracking:

- `AgentGraphStore` -- write interface: `recordTask(AgentTask)`, `recordOutcome(AgentTaskId, AgentOutcome)`, `linkAttestation(AgentTaskId, AttestationRef)`
- `AgentGraphQuery` -- read interface: `agentHistory(agentId, tenancyId)`, `historyByCapability(agentId, capabilityTag, tenancyId)`, `topAgentsByOutcome(capabilityTag, taskDomain, tenancyId, limit)` (Wilson lower bound ranking), `attestationsFor(agentId, tenancyId)`, `coActiveAgents(externalRef, tenancyId)` (agents with in-progress tasks sharing the same externalRef)
- `AgentGraphBackfill` -- ledger ingestion: `backfillAgent(agentId, tenancyId)`, `backfillAll(tenancyId)`, `backfillDelta(tenancyId, since)`
- `TaskSemanticEnricher` -- application-tier enrichment: `dispositionAxes(capabilityTag, taskDomain)`, `semanticallyEquivalent(domainA, domainB)`, `significance(capabilityTag, taskDomain)`

Activates by classpath presence. JPA-backed with Flyway V3 migration. Runtime provides `NoOp*` `@DefaultBean` implementations for all four SPIs when the graph module is absent.

---

## Runtime Collaboration (RuntimeCollaborationQuery)

SPI for querying runtime collaboration topology -- which agents are currently cooperating and how.

- `collaborators(agentId, tenancyId)` -- returns `List<Collaborator>`, each carrying the agent ID, collaboration relations, and affinity score

**Collaborator** record: `agentId`, `tenancyId`, `Set<NeighborRelation>`, `double affinity` (0.0--1.0).

**NeighborRelation** enum: `COACTIVE` (working on the same case simultaneously), `SHARED_INTEREST` (attending to the same context keys), `SHARED_SIGNAL` (depositing/reading the same signals), `COMPLEMENTARY` (filling different roles in the same team).

Runtime provides a `NoOp` `@DefaultBean` that returns empty lists. Engine provides the real implementation via stigmergy-based team detection.

---

## Organizational Model (casehub-eidos-org)

Optional module providing agent organizational structure -- units, memberships, and relationships:

- `OrganizationalUnit` -- groups agents into named units with kind, members, capabilities, goals, constraints. `MAX_MEMBERS = 50`. Hierarchy via `parentUnitId`.
- `Membership(agentId, role, roleVocabulary)` -- agent's role within a unit.
- `AgentRelationship` -- directed relationship between agents: `SUPERVISES`, `DELEGATES_TO`, `ESCALATES_TO`, `REPORTS_TO`, `BACKS_UP`, `EXTENDED`. Optional `RelationshipScope` (capability/domain scoping) and `AttestationGrant` (trust dimension delegation).
- `OrgRegistry` SPI -- register/query units and relationships; `supervisors()`, `subordinates()`, `escalationPath()`, `ancestorUnits()`, `childUnits()`.
- `OrgRegistrar` SPI -- declarative `OrgDefinition(units, relationships)` provider. Implement as `@ApplicationScoped` beans or use `META-INF/eidos/organization.yaml`.
- `OrgStructure.define(tenancyId)` -- compositional DSL for programmatic org definition.
- `OrgGoalCompiler` -- maps org POJOs to desiredstate graph for reconciliation.

**Society types on OrganizationalUnit:** `topology` (open string), `topologyVocabulary`, `authorityModel` (`AuthorityModel` enum: CENTRALISED, DISTRIBUTED, HYBRID, HIERARCHICAL, GRADUATED), `selfDetermination` (0.0--1.0), `policy` (`GroupPolicy` with `FormationRules`, `normativePriority`, `NormSpecificity`, `dissolutionDrainTimeoutMinutes`), `roleSpecs` (`List<RoleSpec>` with cardinality, incompatibility, `RolePolicy` per role, `obligations` and `permissions` as norm identifiers), `missions` (`List<MissionSpec>` with `requiredRoles`, `minCommitters`, `maxCommitters`).

**Topology governance:** `TopologyFamily` enum (DISTRIBUTED, CENTRALISED, INDEPENDENT) classifies topology values into families. `TopologyFamilyClassifier` SPI resolves topology strings to families — `WellKnownTopologyFamilyClassifier` is the `@DefaultBean` mapping swarm/mesh → DISTRIBUTED, hive → CENTRALISED, many → INDEPENDENT.

### Trust Relevance (ledger integration)

When `casehub-ledger-api` is on the classpath, two CDI beans activate automatically:

- `OrgProximityRelevanceFactor` -- implements `AttestationRelevanceFactor`. Reads `"org-distance"` from an attestation's relevance snapshot and maps it via a configurable distance-indexed weight table. Same-unit attestors get full weight (1.0); cross-unit attestors get progressively lower weights.
- `OrgDistanceAttestationEnricher` -- implements `LedgerAttestationEnricher`. At attestation write time, calls `OrgAwareDispatch.orgDistance()` to compute the LCA hop distance between attestor and scored actor, and stores it in the attestation's relevance snapshot JSON.

**Config:**
```properties
# Distance-indexed weight table (last entry repeats for all greater distances)
# Index 1 = same/parent-child unit, index 2 = sibling units, etc.
casehub.eidos.trust.relevance.weights=1.0,0.7,0.65,0.6
```

No org structure on classpath → both beans return NEUTRAL / no-op. No configuration needed to disable.

### Dynamic Group Lifecycle

Groups are runtime instances of `OrganizationalUnit` specs. `GroupLifecycleService` manages the lifecycle:

```java
@Inject GroupLifecycleService lifecycle;

// Create a group from an org spec
var group = lifecycle.createGroup("review-team", tenancyId, FormationOrigin.TOP_DOWN);
// State: FORMING

// Add members and assign roles
lifecycle.joinGroup(group.instanceId(), "alice", tenancyId);
lifecycle.adoptRole(group.instanceId(), "alice", "reviewer", tenancyId);

// Activate when role requirements are met
lifecycle.activateGroup(group.instanceId(), tenancyId);
// State: ACTIVE — validates minCardinality on all roleSpecs

// Topology changes go through REORGANISING state
lifecycle.changeTopology(group.instanceId(), "mesh", vocabUri, tenancyId);
// ACTIVE → REORGANISING → ACTIVE (membership frozen during transition)

// Mission commitment with validation
lifecycle.commitToMission(group.instanceId(), "alice", "api-v2", tenancyId);

// Dissolve when done
lifecycle.dissolveGroup(group.instanceId(), tenancyId, "work complete");
```

**State machine:** PROPOSED → FORMING → ACTIVE → REORGANISING → ACTIVE. Terminal: REJECTED, FAILED, DISSOLVED.

**Validation enforced:**
- `adoptRole` checks max cardinality and role incompatibility
- `activateGroup` checks min cardinality across all role specs
- `commitToMission` checks mission exists on spec, agent holds required role, max committers
- `fulfillMission` checks min committers before clearing

**SPIs:** `GroupInstanceStore` (persistence), `GroupLifecycleListener` (event callbacks: formation, dissolution, member join/leave, role adoption/release, topology change, state transition).

**Annotations (casehub-eidos-org-annotations):** `@OrgUnit` on a class declares a unit (ID auto-derived from class name); supports `topology`, `topologyVocabulary`, `authorityModel`, `selfDetermination`, `policy` (`@GroupPolicyDef` with `@FormationRulesDef`), `roleSpecs` (`@RoleSpecDef[]` with `@RolePolicyDef[]` and `@PolicyExpectation`), `missions` (`@MissionSpecDef[]`), plus `capabilities` (`@AgentCapabilityDef[]`), `goals` (`@AgentGoalDef[]`), `constraints` (`@AgentConstraintDef[]`) reused from eidos-annotations. `@OrgMembers` defines membership list. `@Supervises` (repeatable) declares supervision with optional `scopeDomain`/`scopeCondition`. `@OrgRelationships`/`@OrgRelationshipDef` for other relationship types with structured scope and `@AttestationGrantDef` for attestation grants. Build extension produces `OrgRegistrar` CDI beans.

---

## Tenancy

`AgentDescriptor.tenancyId` is always required. All registry queries are tenancy-scoped -- `AgentQuery.tenancyId` is mandatory. The registry never returns descriptors across tenancy boundaries.

---

## Schema Management

JPA/Flyway -- version range V1--V999 in `classpath:db/eidos/migration`. Current migrations:

| Version | Module | Content |
|---|---|---|
| V1 | runtime | Full schema -- agent descriptor, capabilities, degradation state, capability specialization, behavioral signals, goals, constraints, disposition signals, goal signals |
| V3 | graph | Agent graph (task, outcome, attestation tables) |

No existing installations -- no deployed instances in production. All schema changes go directly into base migration files.

---

## Configuration

### Capability Health (casehub-eidos runtime)

| Property | Type | Default | Purpose |
|---|---|---|---|
| `casehub.eidos.epistemic.weak-threshold` | Runtime (`@ConfigProperty`) | `0.3` | Confidence below this triggers `EpistemicallyWeak` |

### Capability Health (PreferenceProvider -- per-tenancy)

| Preference Key | Default | Purpose |
|---|---|---|
| `casehub.eidos / specialization.exclude-threshold` | `3` | DECLINE count triggering `Excluded(LEARNED)` |
| `casehub.eidos / behavioral.compliance-violation-threshold` | `3` | Per-dimension VIOLATED count triggering `BehavioralViolation(PER_DIMENSION)` |
| `casehub.eidos / behavioral.aggregate-violation-threshold` | `5` | Cross-dimensional VIOLATED total triggering `BehavioralViolation(AGGREGATE)` |

### Disposition Health (PreferenceProvider -- per-tenancy)

| Preference Key | Default | Purpose |
|---|---|---|
| `casehub.eidos / disposition.reinforcement-delta` | `0.06` | Per-activation weight increment (JPAF parameter) |
| `casehub.eidos / disposition.over-reinforcement-threshold` | `0.50` | Effective weight ceiling for dominant function |
| `casehub.eidos / disposition.decay-factor` | `0.20` | Retention fraction for activation count decay (0.0 = instant reset, 1.0 = no decay) |

### Agent Selection (casehub-eidos runtime)

| Property | Type | Default | Purpose |
|---|---|---|---|
| `casehub.eidos.selector.trust-threshold` | Runtime (`@ConfigProperty`) | `0.0` | Minimum trust score for selection |
| `casehub.eidos.selector.bootstrap-default-score` | Runtime (`@ConfigProperty`) | `0.5` | Trust score for agents with no history |
| `casehub.eidos.selector.diversity.base-delta` | Runtime (`@ConfigProperty`) | `0.03` | Maximum unit diversity bonus |
| `casehub.eidos.selector.diversity.target-units` | Runtime (`@ConfigProperty`) | `4` | Distinct unit count for full breadth credit |
| `casehub.eidos.selector.diversity.actor-type-delta` | Runtime (`@ConfigProperty`) | `0.02` | Maximum actor type diversity bonus |

### Build-Time

| Property | Type | Default | Purpose |
|---|---|---|---|
| `casehub.eidos.reactive.enabled` | Build-time | `false` | Legacy guard -- JPA implementations activate when this is `false` or absent. Reactive tier has been retired; leave at default. |

---

## A2A Agent Card Bridge

Eidos can emit Google A2A v1.0 Agent Cards from `AgentDescriptor` instances. The `A2ACardEmitter` orchestrates the pipeline: description synthesis (LLM or structural fallback), capability tag derivation, MIME type mapping, and JSON serialization. Cards include slot, vocabulary-grounded disposition, capability routing signals, and framework metadata.

Key types (in `api` and `eidos-core`):
- `A2ACardEmitter` — orchestrator: `emit(AgentDescriptor) → A2ACard`
- `A2ACardSerializer` — JSON serialization for `/.well-known/agent.json`
- `DescriptionSynthesizer` — LLM-enriched or structural capability descriptions
- `TagDeriver` — derives A2A capability tags from eidos capability metadata
- `MimeMapper` — maps `inputTypes`/`outputTypes` to IANA MIME types

The card hosting endpoint (`/.well-known/agent.json`) lives in `casehub-qhorus` — eidos provides the data model and emission, qhorus hosts the HTTP endpoint.

**Coming next:** Card signing (JWS Ed25519, eidos#293), identity drift detection (eidos#292), A2A v1.1+ protocol evolution (eidos#296).

---

## What This Repo Does NOT Do

- Trust scoring -- that is `casehub-ledger`
- Agent-to-agent messaging -- that is `casehub-qhorus`
- Work item or case orchestration -- that is `casehub-engine`
- Constrain slot or disposition vocabulary -- consumers define their own; `casehub-eidos-vocab` is optional
- Put `AgentDescriptor` or vocabulary types in `casehub-platform-api` -- descriptor types are Eidos domain types; repos that need them depend on `casehub-eidos-api` directly
