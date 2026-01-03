# Project Structure Migration Guide

This guide helps you migrate to the new improved project structure.

## What Changed

### New Directory Structure

```
trackster/
├── backend/              # ✨ NEW: Backend code organization
├── frontend/             # ✨ NEW: Frontend code organization
├── config/               # ✨ NEW: Centralized configuration
├── tests/                # ✨ NEW: Testing infrastructure
├── alembic/              # ✨ NEW: Database migrations
├── data/                 # ✨ NEW: Runtime data directory
├── docs/                 # ✨ NEW: Organized documentation
├── scripts/              # ✨ NEW: Build scripts (moved from root)
├── .github/              # ✨ NEW: CI/CD workflows
└── [existing files remain in root for now]
```

### New Files Added

**Configuration:**
- `config/settings.py` - Centralized settings management
- `config/__init__.py` - Config package initialization
- `.env.example` - Environment variable template

**Testing:**
- `tests/conftest.py` - Pytest fixtures
- `tests/backend/test_*.py` - Backend test stubs
- `tests/frontend/test_*.py` - Frontend test stubs
- `requirements-dev.txt` - Development dependencies

**Dependency Management:**
- `requirements.in` - Direct production dependencies
- `requirements-dev.in` - Direct dev dependencies
- `Makefile` - Common development commands

**Database:**
- `alembic/` - Database migration framework
- `alembic.ini` - Alembic configuration
- `data/` - Database storage directory

**Documentation:**
- `docs/README.md` - Main documentation
- `docs/setup/` - Setup guides (local, docker, AI)
- `docs/api.md` - API documentation
- `docs/architecture.md` - Architecture overview

**CI/CD:**
- `.github/workflows/test.yml` - Automated testing
- `.github/workflows/lint.yml` - Code quality checks
- `.github/workflows/docker.yml` - Docker build/push
- `.github/dependabot.yml` - Dependency updates

**Other:**
- `scripts/build-and-push.sh` - Moved from root
- Updated `.gitignore` - Better organization

## Migration Steps

### 1. Environment Setup

```bash
# Create your .env file from the template
cp .env.example .env

# Edit .env and add your actual API keys
nano .env  # or use your preferred editor
```

### 2. Install Development Dependencies

```bash
# Install all dependencies including dev tools
pip install -r requirements-dev.txt
```

### 3. Database Migration (Optional)

If you want to use the new database location:

```bash
# Move existing database to data directory
mv notes.db data/notes.db

# Initialize Alembic (creates version tracking)
alembic upgrade head
```

**Note:** Your existing `database.py`, `main.py`, and `ai_service.py` still reference the old database location. You can:
- Keep using `notes.db` in root (works as-is)
- OR update the code to use `data/notes.db` (requires code changes)

### 4. Verify Everything Works

```bash
# Run tests to ensure everything is working
make test

# Or manually:
pytest
```

### 5. Update Docker Build Script Path

If you use the build script, note it's now in `scripts/`:

```bash
# Old
./build-and-push.sh

# New
./scripts/build-and-push.sh
```

## What You DON'T Need to Do Yet

The following directories are prepared but **do not require immediate action**:

- `backend/` - Structure ready for when you refactor code
- `frontend/` - Structure ready for component decomposition
- Tests can be filled in gradually

## Using the New Tools

### Makefile Commands

```bash
make help              # See all available commands
make install           # Install production dependencies
make install-dev       # Install dev dependencies
make test              # Run tests
make lint              # Check code quality
make format            # Format code with black/isort
make docker-build      # Build Docker image
make migration-create msg="your message"  # Create migration
```

### Dependency Management

```bash
# Add a new dependency
echo "requests" >> requirements.in
make compile-deps
make install-dev

# Update all dependencies
make upgrade-deps
```

### Running the Application

**No changes to how you run the app:**

```bash
# Backend (unchanged)
python main.py

# Frontend (unchanged)
cd app_reflex && reflex run
```

## Next Steps (Optional)

When you're ready to refactor the code:

1. **Move backend code:**
   - `database.py` → `backend/models/database.py`
   - `ai_service.py` → `backend/services/ai_service.py`
   - Split `main.py` into routes in `backend/api/routes/`

2. **Move frontend code:**
   - Extract components from `app_reflex.py`
   - Separate state management
   - Create API client service

3. **Implement tests:**
   - Fill in test stubs in `tests/`
   - Add integration tests
   - Set up test coverage goals

4. **Configure CI/CD secrets:**
   - Add `DOCKER_USERNAME` to GitHub secrets
   - Add `DOCKER_PASSWORD` to GitHub secrets

## Compatibility Notes

- All existing functionality works unchanged
- Database file can stay in root or be moved to `data/`
- Original files (`main.py`, `database.py`, etc.) are untouched
- Your existing workflows continue to work

## Rollback

If you need to rollback:

```bash
# Remove new files
git clean -fd
git checkout .

# Your original code is unchanged
```

## Questions?

See the documentation in `docs/` for detailed guides on:
- Local development setup
- Docker deployment
- API usage
- Architecture overview
- Dependency management

## Summary

✅ Project structure is now more scalable
✅ Testing infrastructure is ready
✅ CI/CD pipelines configured
✅ Documentation organized
✅ Database migrations prepared
✅ Development tools configured

🚀 You can continue developing as before, with better organization for future growth!
