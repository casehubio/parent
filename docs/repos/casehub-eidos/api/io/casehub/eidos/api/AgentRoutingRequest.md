# io.casehub.eidos.api.AgentRoutingRequest

**Package:** `io.casehub.eidos.api`

**Kind:** `record`

## Fields

### `capabilityName` (`java.lang.String`)

### `dispositionPreferences` (`java.util.Map<io.casehub.eidos.api.DispositionAxis,java.lang.String>`)

### `goalName` (`java.lang.String`)

### `interactionType` (`java.lang.String`)

### `maxDepth` (`java.lang.Integer`)

### `slot` (`java.lang.String`)

### `taskDomain` (`java.lang.String`)

### `tenancyId` (`java.lang.String`)

## Record Components

### `capabilityName` (`java.lang.String`)

### `dispositionPreferences` (`java.util.Map<io.casehub.eidos.api.DispositionAxis,java.lang.String>`)

### `goalName` (`java.lang.String`)

### `interactionType` (`java.lang.String`)

### `maxDepth` (`java.lang.Integer`)

### `slot` (`java.lang.String`)

### `taskDomain` (`java.lang.String`)

### `tenancyId` (`java.lang.String`)

## Constructors

### `public AgentRoutingRequest(java.lang.String tenancyId, java.lang.String slot, java.lang.String capabilityName, java.lang.String interactionType, java.lang.String taskDomain, java.lang.String goalName, java.lang.Integer maxDepth, java.util.Map<io.casehub.eidos.api.DispositionAxis,java.lang.String> dispositionPreferences)`

#### Parameters

- `tenancyId` (`java.lang.String`)
- `slot` (`java.lang.String`)
- `capabilityName` (`java.lang.String`)
- `interactionType` (`java.lang.String`)
- `taskDomain` (`java.lang.String`)
- `goalName` (`java.lang.String`)
- `maxDepth` (`java.lang.Integer`)
- `dispositionPreferences` (`java.util.Map<io.casehub.eidos.api.DispositionAxis,java.lang.String>`)

## Methods

### `public static io.casehub.eidos.api.AgentRoutingRequest.Builder builder()`

### `public java.lang.String capabilityName()`

### `public java.util.Map<io.casehub.eidos.api.DispositionAxis,java.lang.String> dispositionPreferences()`

### `public final boolean equals(java.lang.Object o)`

#### Parameters

- `o` (`java.lang.Object`)

### `public java.lang.String goalName()`

### `public final int hashCode()`

### `public java.lang.String interactionType()`

### `public java.lang.Integer maxDepth()`

### `public java.lang.String slot()`

### `public java.lang.String taskDomain()`

### `public java.lang.String tenancyId()`

### `public final java.lang.String toString()`
