# Scripts Directory

This directory contains utility scripts for building, deploying, and managing the Trackster application.

## Available Scripts

### build-and-push.sh

Builds and pushes Docker images to Docker Hub.

**Usage:**
```bash
./scripts/build-and-push.sh
```

**What it does:**
1. Builds multi-platform Docker images (linux/amd64, linux/arm64)
2. Tags images with version and latest
3. Pushes to Docker Hub

**Prerequisites:**
- Docker with buildx support
- Docker Hub account configured
- Logged in to Docker Hub (`docker login`)

## Adding New Scripts

When adding new scripts:
1. Make them executable: `chmod +x scripts/script-name.sh`
2. Add shebang at the top: `#!/bin/bash`
3. Add usage documentation in this README
4. Consider adding error handling and logging

## Common Scripts to Add

Consider adding these scripts as the project grows:

- `setup.sh`: Initial project setup
- `test.sh`: Run all tests
- `lint.sh`: Run linters and formatters
- `deploy.sh`: Deployment automation
- `backup-db.sh`: Database backup
- `restore-db.sh`: Database restore
