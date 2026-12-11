---
capability: chat-platforms
repo: casehub-connectors
audience: consumer
status: production
upcoming: quarkus-4-migration (connectors#422), bank-consent-automation (connectors#421)
---

# Chat Platforms & External Connectors

## What It Does

Canonical notification and messaging infrastructure for the platform. Provides CDI SPIs for outbound message delivery, inbound message reception, structured chat-system interaction, calendar integration, voice processing, banking, e-commerce, travel, project management, healthcare, and document management. Pure delivery infrastructure — no domain logic, no routing decisions. 78 modules across 13 platform SPIs.

## Key Types

| Type | Package | Purpose |
|------|---------|---------|
| `ChatPlatform` | `io.casehub.connectors.chat` | Structured chat SPI — 9 capability interfaces (Messaging, Threading, Discovery, Presence, Members, Reactions, ChannelManagement, MemberManagement, MessageHistory) |
| `Connector` | `io.casehub.connectors` | Outbound message delivery SPI |
| `InboundConnector` | `io.casehub.connectors` | Inbound message reception SPI |
| `CalendarPlatform` | `io.casehub.connectors.calendar` | Calendar integration SPI with incremental sync |
| `BankPlatform` | `io.casehub.connectors.bank` | Financial integration SPI (AISP + PISP) |
| `VoicePlatform` | `io.casehub.connectors.voice` | Speech-to-text + text-to-speech SPI |
| `MobilePlatform` | `io.casehub.connectors.mobile` | Phone-number-based communication (SMS, voice call, WhatsApp) |
| `DocumentPlatform` | `io.casehub.connectors.document` | Document management (files, folders, search, sharing, sync) |
| `CommercePlatform` | `io.casehub.connectors.commerce` | Product catalogue and purchasing |
| `LocationPlatform` | `io.casehub.connectors.location` | Place discovery, navigation, device tracking |

## Platform Coverage

| SPI | Implementations |
|-----|----------------|
| ChatPlatform | Slack (10 caps), Teams (9), Discord (9), Telegram (7), Signal (6), IRC (3), Reference (in-mem) |
| CalendarPlatform | Google Calendar, Microsoft Outlook, Reference |
| BankPlatform | TrueLayer (Open Banking PSD2), Reference |
| EmailPlatform | Gmail, Microsoft Outlook, Reference |
| DocumentPlatform | Google Drive, Microsoft OneDrive/SharePoint, Reference |
| VoicePlatform | Reference (sherpa-onnx impl in voice-sherpa module) |
| MobilePlatform | Twilio, Dial, Numbrrs, Reference |
| CommercePlatform | Amazon PA-API, Shopify Storefront, Reference |
| TravelPlatform | Amadeus, Google Transit, Reference |
| ProjectPlatform | GitHub, Reference |
| HealthPlatform | Reference |
| LocationPlatform | Google Maps, Reference |

## Quick Start

```xml
<dependency>
    <groupId>io.casehub</groupId>
    <artifactId>casehub-connectors-chat-slack</artifactId>
</dependency>
```

Modules activate by classpath presence — no configuration needed beyond adding the dependency and providing credentials via `StaticCredentialStore`.

## How It Fits

- **Qhorus** bridges connectors into agent channels via `ChannelBackend` SPI
- **Platform** notification delivery delegates to connectors for Slack/Teams/SMS/email
- **Agency** speech pipeline uses `VoicePlatform` SPI for STT/TTS
- **Engine** scenario execution uses connectors for demo SPI injection endpoints

## Upcoming

- **Quarkus 4 migration** (connectors#422) — post pre-alpha1
- **TrueLayer consent refresh** (connectors#421) — PSD2 consent automation
- **Bank SPI** in active development — transaction feeds, credential lifecycle

*Source: [connectors consumer guide](../consumer-guide.md) §Module Structure*
