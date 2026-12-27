# Architecture Decision Records (ADRs)

This directory records the key architectural decisions made for **monitor** as it evolves iteratively.

## Index

| ADR | Title | Status |
| --- | --- | --- |
| [0001](./0001-technology-stack.md) | Technology Stack | Proposed |
| [0002](./0002-storage-and-secrets-management.md) | Host-Mounted Storage and Secrets Management | Proposed |
| [0003](./0003-email-monitoring-and-delivery.md) | Email Monitoring (IMAP) and Delivery (SMTP) | Proposed |
| [0004](./0004-plugin-based-api-checkers.md) | Extensible Plugin-Based API Checkers | Proposed |
| [0005](./0005-containerization-and-distribution.md) | Containerization and Dual-Registry Distribution | Proposed |
| [0006](./0006-monthly-pdf-report-generation.md) | Monthly PDF Report Generation and Dispatch | Proposed |
| [0007](./0007-documentation-and-status-api.md) | Public Documentation (MkDocs Material) and `status-api` Endpoint | Proposed |

## Format

Each ADR follows a concise structure:

- **Status**: Proposed | Accepted | Superseded | Deprecated
- **Context**: Why a decision is needed
- **Decision**: What we chose
- **Consequences**: Trade-offs, benefits, and follow-up work
