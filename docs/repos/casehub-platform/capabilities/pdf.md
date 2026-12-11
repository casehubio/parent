---
capability: pdf-generation
repo: casehub-platform
audience: consumer
status: production
---

# PDF Generation

## What It Does

HTML-to-PDF conversion with PDF/A-2b conformance for long-term archival. Uses OpenHTMLtoPDF + PDFBox 3.0. Implements the `PdfGenerator` SPI from platform-api, activated by classpath presence.

## Key Types

| Type | Description |
|------|-------------|
| `PdfGenerator` | SPI: generate(html, metadata) -> byte[] |
| `PdfDocumentMetadata` | Title, author, subject, keywords for PDF metadata |

## Quick Start

```xml
<dependency>
  <groupId>io.casehub</groupId>
  <artifactId>casehub-platform-pdf</artifactId>
</dependency>
```

Inject `PdfGenerator` — displaces `NoOpPdfGenerator @DefaultBean` automatically.

## How It Fits

- **Qhorus compliance reports** use `PdfGenerator` for EU AI Act PDF/A-2b output
- **Document signing** chain: HTML -> PDF via PdfGenerator -> PAdES signature via DocumentSigningService

*Source: [consumer-guide.md](../consumer-guide.md) §PDF*
