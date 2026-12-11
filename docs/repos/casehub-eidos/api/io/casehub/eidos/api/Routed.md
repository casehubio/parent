# io.casehub.eidos.api.AgentRoutingResult.Routed

**Package:** `io.casehub.eidos.api`

**Kind:** `record`

## Fields

### `agent` (`io.casehub.eidos.api.AgentDescriptor`)

### `diversityBonus` (`double`)

### `metadata` (`io.casehub.eidos.api.AgentRoutingMetadata`)

### `reason` (`java.lang.String`)

### `resolvedCapability` (`io.casehub.eidos.api.ResolvedCapability`)

### `trustScore` (`double`)

## Record Components

### `agent` (`io.casehub.eidos.api.AgentDescriptor`)

### `diversityBonus` (`double`)

### `metadata` (`io.casehub.eidos.api.AgentRoutingMetadata`)

### `reason` (`java.lang.String`)

### `resolvedCapability` (`io.casehub.eidos.api.ResolvedCapability`)

### `trustScore` (`double`)

## Constructors

### `public Routed(io.casehub.eidos.api.AgentDescriptor agent, io.casehub.eidos.api.ResolvedCapability resolvedCapability, double trustScore, double diversityBonus, io.casehub.eidos.api.AgentRoutingMetadata metadata, java.lang.String reason)`

#### Parameters

- `agent` (`io.casehub.eidos.api.AgentDescriptor`)
- `resolvedCapability` (`io.casehub.eidos.api.ResolvedCapability`)
- `trustScore` (`double`)
- `diversityBonus` (`double`)
- `metadata` (`io.casehub.eidos.api.AgentRoutingMetadata`)
- `reason` (`java.lang.String`)

## Methods

### `public io.casehub.eidos.api.AgentDescriptor agent()`

### `public double diversityBonus()`

### `public final boolean equals(java.lang.Object o)`

#### Parameters

- `o` (`java.lang.Object`)

### `public final int hashCode()`

### `public io.casehub.eidos.api.AgentRoutingMetadata metadata()`

### `public java.lang.String reason()`

### `public io.casehub.eidos.api.ResolvedCapability resolvedCapability()`

### `public final java.lang.String toString()`

### `public double trustScore()`
