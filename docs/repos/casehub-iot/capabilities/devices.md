---
capability: iot-devices
repo: casehub-iot
audience: consumer
status: production
---

# IoT Device Abstraction

## What It Does

Unified device model regardless of the underlying home automation platform. 11 typed device classes aligned with the Matter Device Type Library. Application repos consume the `api` module and receive typed device entities, state change events, and command dispatch — without coupling to Home Assistant, OpenHAB, or any specific provider.

## Key Types

| Type | Package | Purpose |
|------|---------|---------|
| `DeviceEntity` | `io.casehub.iot.api` | Abstract root — deviceId, deviceClass, label, available, lastUpdated, tenancyId, providerId, location |
| `DeviceProvider` | `io.casehub.iot.api` | Blocking SPI: getDevices, getDevice, sendCommand, getHistory |
| `DeviceRegistry` | `io.casehub.iot.api` | Aggregating registry across all providers |
| `StateChangeEvent` | `io.casehub.iot.api` | CDI event fired on device state changes with changed capability diff |
| `DeviceCommand` | `io.casehub.iot.api` | Command dispatch: deviceId, command name, parameters |
| `DeviceClass` | `io.casehub.iot.api` | 11 values: SWITCH, LIGHT, THERMOSTAT, SENSOR, PRESENCE_SENSOR, POWER_SENSOR, LOCK, COVER, MEDIA_PLAYER, FAN, CAMERA |

## Device Classes

| Class | Key Fields |
|-------|-----------|
| SwitchDevice | on |
| LightDevice | on, brightness, colorTemp |
| ThermostatDevice | currentTemperature, targetTemperature, mode (HEAT/COOL/AUTO/OFF) |
| SensorDevice | sensorType, numericValue, unit, binaryValue |
| PresenceSensor | present, lastSeen |
| PowerSensor | power, energy, voltage, current |
| LockDevice | locked |
| CoverDevice | position, moving |
| MediaPlayerDevice | playing, volume |
| FanDevice | on, speed |
| CameraDevice | streaming |

## Quick Start

```xml
<dependency>
    <groupId>io.casehub</groupId>
    <artifactId>casehub-iot-api</artifactId>
</dependency>
<!-- Add a provider -->
<dependency>
    <groupId>io.casehub</groupId>
    <artifactId>casehub-iot-homeassistant</artifactId>
</dependency>
```

## How It Fits

- **RAS** uses IoT state changes as CloudEvents for situational awareness (ganglia detection)
- **DesiredState** convergence via `casehub-iot-desiredstate` — YAML goal declarations for device state
- **Life** application uses IoT ganglia and case descriptors from `webapp-api`
- **Ops** manages IoT infrastructure via desired state

*Source: [iot consumer guide](../consumer-guide.md) §Device Class Hierarchy*
