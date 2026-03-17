# Build Instructions - Ideation Portal

## Prerequisites
- **Language**: Python 3.12+
- **Package Manager**: uv
- **Containerization**: Docker & Docker Compose
- **Environment**: `.env` file configured (see `.env.example`)

## Build Steps

### 1. Install Dependencies
Using `uv` for fast dependency management:
```bash
uv sync
```

### 2. Configure Environment
Ensure local environment variables are set:
```bash
# Windows (PowerShell)
Copy-Item .env.example .env
# Edit .env with your specific configuration
```

### 3. Build Docker Image (Production)
```bash
docker build -t ideation-portal:latest .
```

### 4. Verify Build Success
- **Expected Output**: Docker image successfully built and tagged.
- **Artifacts**: `ideation-portal:latest` Docker image.

## Troubleshooting

### Dependency Installation Fails
- **Cause**: Missing system libraries (e.g., PostgreSQL dev libraries).
- **Solution**: Install `libpq-dev` (Linux) or PostgreSQL binaries (Windows).

### Docker Build Fails
- **Cause**: Network issues or missing base image.
- **Solution**: Check internet connection and verify `python:3.12-slim` is pullable.
