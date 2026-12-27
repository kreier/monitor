# ADR 0005: Containerization and Dual-Registry Distribution

- **Status**: Proposed
- **Date**: 2026-12-27

## Context

The project must be downloadable as a Docker image from **both**:

- GitHub Container Registry: `ghcr.io/kreier/monitor`
- Docker Hub: `kreier/monitor`

It must run smoothly on x86_64 servers and ARM64 hosts (such as modern NAS devices or Raspberry Pi).

## Decision

1. **Multi-stage `Dockerfile`**:
   - Based on `python:3.12-slim`.
   - Installs dependencies in a builder stage, copies only the app and installed packages into the runtime stage.
   - Runs as a non-root user (`monitor`) with `/data` as the declared volume.
   - Exposes port `8080` with a container `HEALTHCHECK` against `/health`.
2. **Multi-arch builds**:
   - Build for `linux/amd64` and `linux/arm64` using Docker Buildx in GitHub Actions.
3. **Dual-registry CI workflow** (`.github/workflows/docker-publish.yml`):
   - Triggered on version tags (`v*`) and pushes to `main` (and manual dispatch).
   - Authenticates to GHCR using `GITHUB_TOKEN`.
   - Authenticates to Docker Hub using repository secrets `DOCKERHUB_USERNAME` and `DOCKERHUB_TOKEN` (skipped gracefully if secrets are not yet configured).
4. **Deployment template**:
   - Provide `compose.yaml` tailored for local testing and Synology Container Manager (explicit restart policy, timezone `TZ`, port mapping, `/data` bind mount).

## Consequences

- **Pros**: Users can pull from whichever registry they prefer; automated builds prevent drift between registries.
- **Cons**: Requires setting `DOCKERHUB_USERNAME` and `DOCKERHUB_TOKEN` in GitHub repository secrets before Docker Hub publishing activates.
