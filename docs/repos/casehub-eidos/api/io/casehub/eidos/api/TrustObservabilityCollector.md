# io.casehub.eidos.api.TrustObservabilityCollector

**Package:** `io.casehub.eidos.api`

**Kind:** `interface`

## Methods

### `public abstract void record(io.casehub.eidos.api.TrustObservabilitySignal signal)`

#### Parameters

- `signal` (`io.casehub.eidos.api.TrustObservabilitySignal`)

### `public abstract io.casehub.eidos.api.TrustObservabilitySnapshot snapshot(java.lang.String tenancyId)`

#### Parameters

- `tenancyId` (`java.lang.String`)

### `public abstract io.casehub.eidos.api.AgentObservabilitySnapshot snapshot(java.lang.String tenancyId, java.lang.String agentId)`

#### Parameters

- `tenancyId` (`java.lang.String`)
- `agentId` (`java.lang.String`)
