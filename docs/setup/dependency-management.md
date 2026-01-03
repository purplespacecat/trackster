# Dependency Management

This project uses pip-tools for dependency management to ensure reproducible builds.

## Overview

We maintain two types of requirement files:

1. **`.in` files**: Define direct dependencies (what we explicitly need)
2. **`.txt` files**: Lock files with exact versions (including transitive dependencies)

## Files

- `requirements.in`: Direct production dependencies
- `requirements.txt`: Locked production dependencies (generated)
- `requirements-dev.in`: Direct development dependencies
- `requirements-dev.txt`: Locked development dependencies (generated)

## Common Tasks

### Installing Dependencies

**Production:**
```bash
pip install -r requirements.txt
```

**Development:**
```bash
pip install -r requirements-dev.txt
```

**Using Make:**
```bash
make install          # Production only
make install-dev      # Development dependencies
```

### Adding a New Dependency

1. Add the package to the appropriate `.in` file:
   - `requirements.in` for production dependencies
   - `requirements-dev.in` for development dependencies

2. Compile the lock file:
```bash
pip-compile requirements.in
# or
pip-compile requirements-dev.in
```

3. Install the new dependencies:
```bash
pip install -r requirements.txt
# or
pip install -r requirements-dev.txt
```

**Using Make:**
```bash
make compile-deps
make install-dev
```

### Updating Dependencies

**Update all dependencies to latest compatible versions:**
```bash
pip-compile --upgrade requirements.in
pip-compile --upgrade requirements-dev.in
```

**Using Make:**
```bash
make upgrade-deps
make install-dev
```

**Update a specific package:**
```bash
pip-compile --upgrade-package fastapi requirements.in
```

### Syncing Environment

To ensure your environment matches the lock files exactly:
```bash
pip-sync requirements-dev.txt
```

This will:
- Install missing packages
- Upgrade outdated packages
- Remove packages not in the lock file

**Using Make:**
```bash
make sync
```

## Workflow Examples

### Adding a New Production Dependency

```bash
# 1. Add to requirements.in
echo "redis" >> requirements.in

# 2. Compile
make compile-deps

# 3. Install
make install-dev

# 4. Commit both files
git add requirements.in requirements.txt
git commit -m "Add redis dependency"
```

### Adding a New Dev Dependency

```bash
# 1. Add to requirements-dev.in
echo "pytest-mock" >> requirements-dev.in

# 2. Compile
make compile-deps

# 3. Install
make install-dev

# 4. Commit both files
git add requirements-dev.in requirements-dev.txt
git commit -m "Add pytest-mock for testing"
```

### Periodic Dependency Updates

```bash
# 1. Update lock files
make upgrade-deps

# 2. Test everything still works
make test

# 3. Review changes
git diff requirements.txt requirements-dev.txt

# 4. Commit if tests pass
git add requirements*.txt
git commit -m "Update dependencies"
```

## Best Practices

1. **Never edit `.txt` files manually**: Always generate them with pip-compile
2. **Pin versions in `.in` files** only when necessary (e.g., breaking changes)
3. **Keep `.in` files minimal**: Only list direct dependencies
4. **Commit both `.in` and `.txt` files**: Both are needed for reproducibility
5. **Test after updates**: Run tests after upgrading dependencies
6. **Review changes**: Check `git diff` on lock files before committing

## Makefile Commands

The project includes a Makefile with helpful commands:

```bash
make help              # Show all available commands
make install           # Install production dependencies
make install-dev       # Install dev dependencies
make compile-deps      # Compile lock files from .in files
make upgrade-deps      # Upgrade all dependencies
make sync              # Sync environment with lock files
make test              # Run tests
make lint              # Run linters
make format            # Format code
make clean             # Clean build artifacts
```

## Troubleshooting

### Dependency Conflicts

If you encounter conflicts:
```bash
# Try upgrading pip-tools
pip install --upgrade pip-tools

# Clear pip cache
pip cache purge

# Recompile from scratch
rm requirements.txt requirements-dev.txt
make compile-deps
```

### Missing Package

If a package is missing:
```bash
# Check if it's in the lock file
grep package-name requirements-dev.txt

# Sync environment
make sync
```

### Version Pinning

To pin a specific version:
```bash
# In requirements.in
fastapi==0.104.0  # Pin to exact version
fastapi>=0.104.0  # Minimum version
fastapi~=0.104.0  # Compatible version (0.104.x)
```

## CI/CD Integration

In CI/CD pipelines, always use the lock files:
```bash
pip install -r requirements.txt  # Production
pip install -r requirements-dev.txt  # For testing
```

Never compile in CI unless you're specifically updating dependencies.
