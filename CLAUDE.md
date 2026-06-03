# Claude.md - Project Structure & Development Guide

## Project Overview
**creditrisk** is a data-driven platform for credit risk analysis and prediction, built with Python 3.12+.

- **Repository**: [GitHub](https://github.com/praveen-saini/creditrisk/)
- **Documentation**: [Live Docs](https://praveen-saini.github.io/creditrisk/)
- **License**: MIT
- **Status**: Early Stage (v0.0.1)

---

## Current Stack
- **Framework**: Python 3.12+
- **CLI**: Typer with Rich formatting
- **Testing**: pytest with coverage
- **Linting**: ruff + black formatter
- **Type Checking**: ty
- **Pre-commit**: Automated code formatting on commits
- **Documentation**: Zensical + mkdocstrings
- **Build**: hatchling with dynamic dependencies from requirements.txt
- **CI/CD**: GitHub Actions

## Current Dependencies

### Production (in requirements.txt)
- `numpy>=2.1.0` - Numerical computing
- `pandas>=2.2.3` - Data manipulation
- `scikit-learn>=1.6.0` - Machine learning models
- `matplotlib>=3.10.0` - Plotting & visualization
- `seaborn>=0.13.2` - Statistical data visualization
- `plotly>=5.24.0` - Interactive visualizations
- `typer` - CLI framework
- `rich` - Rich terminal formatting

### Development Dependencies
- `ruff` - Fast Python linter
- `black` - Code formatter
- `pre-commit` - Git hooks for automated checks
- `coverage` - Test coverage
- `pytest` - Testing framework
- `ty` - Type checker
- `zensical` - Documentation builder
- `mkdocstrings-python` - Auto-generate API docs

---

## Recommended Project Structure Improvements

### 1. Enhanced Source Code Organization
```
src/creditrisk/
├── __init__.py              # Package initialization
├── __main__.py              # Entry point
├── cli.py                   # CLI commands
├── py.typed                 # PEP 561 marker
├── utils.py                 # Utility functions
├── config.py                # Configuration management
├── models/                  # ML/statistical models
│   ├── __init__.py
│   ├── base.py             # Base model class
│   ├── credit_scorer.py    # Credit risk scoring
│   └── predictors.py       # Prediction models
├── data/                    # Data processing & loading
│   ├── __init__.py
│   ├── loader.py           # Data loading utilities
│   ├── processor.py        # Data preprocessing
│   └── validators.py       # Data validation
├── core/                    # Core business logic
│   ├── __init__.py
│   ├── risk_engine.py      # Main risk calculation
│   └── portfolio.py        # Portfolio management
└── schemas/                 # Data schemas (Pydantic)
    ├── __init__.py
    └── models.py           # Request/response models
```

### 2. Configuration Management
Create `config/` directory:
```
config/
├── __init__.py
├── development.py          # Dev environment config
├── production.py           # Production config
├── testing.py             # Test config
└── settings.py            # Global settings
```

### 3. Enhanced Testing Structure
```
tests/
├── conftest.py            # Shared fixtures
├── test_creditrisk.py
├── unit/
│   ├── test_models.py
│   ├── test_data.py
│   └── test_core.py
├── integration/
│   ├── test_end_to_end.py
│   └── test_api.py
└── fixtures/
    ├── sample_data.py
    └── mock_models.py
```

### 4. Documentation Enhancements
```
docs/
├── api.md
├── index.md
├── installation.md
├── usage.md
├── architecture.md        # NEW: System design
├── contributing.md        # NEW: Dev guidelines
├── guides/
│   ├── cookiecutter.md
│   ├── getting-started.md # NEW
│   ├── advanced-usage.md  # NEW
│   └── deployment.md      # NEW
└── research/
    └── technology-stack-analysis.md
```

### 5. Examples & Samples
```
examples/
├── basic_scoring.py       # Simple usage example
├── batch_processing.py    # Batch risk assessment
├── custom_model.py        # Custom model integration
└── data/
    Initial Setup
```bash
# Clone repository
git clone git@github.com:praveen-saini/creditrisk.git
cd creditrisk

# One-time setup: Install deps + pre-commit hooks (REQUIRED)
just setup

# This automatically:
# - Installs dev dependencies
# - Installs pre-commit hooks
# - Enables automatic code formatting on commits
```

### Daily Development
```bash
# Code as usual
# Pre-commit hooks automatically run on git commit

# Manually run quality checks anytime
just qa

# Build and preview documentation
just docs-serve

# Run specific tests
just test tests/test_file.py

# See all available commands
just list
```

### Pre-commit Hooks
Once `just setup` is run, these hooks automatically run on every `git commit`:
- ✅ **Black** - Auto-formats Python code
- ✅ **Ruff** - Auto-fixes linting issues
- ✅ **File checks** - Trailing whitespace, file endings, YAML validation

If hooks make changes, simply run `git commit` again to proceed.

### Available Commands
```bash
# Setup & Installation
just setup              # One-time setup with pre-commit

# Development
just qa                 # Format, lint, type-check, test (all checks)
just test              # Run tests
just testall           # Test on Python 3.12, 3.13, 3.14
just coverage          # Generate coverage report
just type-check        # Type checking
just pdb               # Run tests with debugger on failure

# Code Formatting
just fmt               # Format code (black + ruff)
just lint              # Lint and auto-fix

# Documentation
just docs-serve        # Serve locally at http://localhost:8000
just docs-build        # Build docs (strict mode)

# Project Management
just build             # Build package
just release           # Create GitHub release
just publish           # Publish to PyPI
just clean             # Remove all build/test artifacts

# Help
just list              # Show all commands
Formatting & Quality
- **Automatic**: Pre-commit hooks format code on every `git commit`
- **Manual**: Run `just qa` anytime for full quality checks
- **Formatter**: Black with 120 character line length
- **Linter**: Ruff for Python linting with auto-fixes
- **Type Checker**: ty for type safety

### Code Organization
- **Models**: Place predictive models in `creditrisk.models`
- **Data**: Handle data operations through `creditrisk.data` module
- **Business Logic**: Core risk calculations in `creditrisk.core`
- **Schemas**: Use Pydantic for request/response validation
- **CLI**: Command-line interface in `creditrisk.cli`
- **Utils**: Shared utilities in `creditrisk.utils`

### Testing Strategy
- **Unit Tests**: Test individual functions and classes
- **Integration Tests**: Test module interactions
- **Fixtures**: Use `conftest.py` for shared test data
- **Target**: Aim for >80% code coverage
- **Coverage Report**: Run `just coverage` to generate HTML report

### Type Hints
- All functions should have type hints
- Use `from __future__ import annotations` for forward references
- Enable strict type checking
- Check types with `just type-check`

### Documentation
- Docstrings follow Google/NumPy style
- API docs auto-generated from docstrings via mkdocstrings
- Examples in code comments for complex logic
- Update docs with each feature addition
- Preview with `just docs-serve`
just docs-serve    # Serve locally at :8000
```

---

## Key Development Practices

### Code Organization
- **Models**: Place predictive models in `creditrisk.models`
- **Data**: Handle data operations through `creditrisk.data` module
- **Business Logic**: Core risk calculations in `creditrisk.core`
- **Schemas**: Use Pydantic for request/response validation

### Testing Strategy
- **Unit Tests**: Test individual functions and classes
- **Integration Tests**: Test module interactions
- **Fixtures**: Use `conftest.py` for shared test data
- **Target**: Aim for >80% code coverage

### Type Hints
- All functions should have type hints
- Use `from __future__ import annotations` for forward references
- Enable strict mypy/pyright checking

### Documentation
- Docstrings follow Google/NumPy style
- API docs auto-generated from docstrings
- Examples in code comments for complex logic
- Update docs with each feature addition

---

## Common Tasks

### Adding a New Feature
1. Create feature branch: `git checkout -b feat/feature-name`
2. Add code to appropriate module in `src/creditrisk/`
3. Add corresponding tests in `tests/`
4. Update docstrings and type hints
5. Run `just qa` before committing
6. Submit PR with description

### Adding Dependencies
1. Update `pyproject.toml` (production) or dependency groups (dev)
2. Update `requirements.txt` if needed
3. Run `uv sync` to update lock file
4. Commit lock file changes

### Running Specific Tests
```bash
# Single test file
uv run pytest tests/test_creditrisk.py

# Specific test function
uv run pytest tests/test_creditrisk.py::test_function_name

# With coverage
uv run pytest --cov=creditrisk tests/
```

---

## Project Roadmap Considerations

- [ ] Implement core credit scoring models
- [ ] Add REST API endpoints (FastAPI)
- [ ] Database integration (SQLAlchemy)
- [ ] Batch processing pipeline
- [ ] Performance benchmarks
- [ ] Docker containerization
- [ ] Deployment automation
- [ ] Extended API documentation

---

## Dependencies to Consider

### For Core Features
- `numpy` / `pandas` - Data manipulation
- `scikit-learn` - ML models
- `pydantic` - Data validation
- `sqlalchemy` - Database ORM

### For API (future)
- `fastapi` - REST framework
- `uvicorn` - ASGI server
- `sqlalchemy` - Database

### For Analysis
- `matplotlib` / `seaborn` - Visualization
- `jupyter` - Interactive notebooks

---

## File Naming Conventions

- **Modules**: `snake_case.py`
- **Classes**: `PascalCase`
- **Functions/Methods**: `snake_case`
- **Constants**: `UPPER_SNAKE_CASE`
- Pre-commit not installing**
```bash
# Reinstall pre-commit
uv pip install pre-commit
pre-commit install
```

**ImpSetup First**: Run `just setup` to configure pre-commit and dev environment
2. **Context**: Refer to this file for project structure and best practices
3. **Code Patterns**: Follow existing code patterns in `cli.py`, `utils.py`, and notebooks
4. **Type Hints**: Always include complete type hints in generated code
5. **Testing**: Include test cases for all new features
6. **Docstrings**: Add comprehensive docstrings to all public functions
7. **Quality**: Ensure code passes `just qa` before committing
8. **Pre-commit**: Don't worry about formatting - pre-commit handles it on commit

### Example Request to Claude
```
"Add a new [feature] to creditrisk that [description].

Requirements:
- Add to creditrisk.models module (or appropriate module)
- Include type hints for all parameters and return values
- Add docstring with Google-style format
- Include pytest tests in tests/
- Ensure it passes: just qa
- Update docs/api.md if adding public APIs"
```

### What AI Should Know
- **Dependencies**: Python 3.12+, managed via `uv` and `pyproject.toml`
- **Formatting**: Black + Ruff, configured with 120 char line length
- **Testing**: pytest with coverage target of >80%
- **Type Checking**: ty (not mypy or pyright)
- **Notebooks**: Educational examples in `src/creditrisk/train/example_notebooks/`
- **CI/CD**: GitHub Actions runs tests on Python 3.12/3.13/3.14
- **No malicious code**: Codebase has been verified for securityun full type check
uv run ty check . --output-format=concise
```

**Documentation not building**
```bash
# Rebuild docs
just docs-build
# Or serve with live reload
just docs-serve
```

**Git commit blocked by pre-commit**
```bash
# Pre-commit made changes - review and retry
git diff
git add .
git commit -m "your message"
```

**Black and ruff conflicts**
```bash
# Run together - they're configured to work together
just qa

1. **Context**: Refer to this file for project structure context
2. **Patterns**: Follow existing code patterns in `cli.py` and `utils.py`
3. **Type Hints**: Always include type hints in generated code
4. **Tests**: Include test cases for new features
5. **Docs**: Add docstrings to all public functions
6. **Quality**: Ensure code passes `just qa` checks

### Example Request Template
```
"Add a new [feature] to creditrisk that [description].
- Should be added to creditrisk.models module
- Include type hints and docstrings
- Add tests in tests/unit/
- Follow existing patterns in [reference_file.py]"
```

---

## Troubleshooting

### Common Issues

**Issue**: Import errors after install
```bash
Solution: uv sync --reinstall
```

**Issue**: Tests fail locally but pass in CI
```bash
Solution: Run with same Python version: uv run pytest
```

**Issue**: Type checking errors
```bash
Solution: Run full type check: uv run pyright
```

**Issue**: Documentation not building
```bash
Solution: Rebuild: just docs-build (check Zensical config)
```

---

## Last Updated
Generated: June 2, 2026

---

**For questions or improvements to this guide, see [CONTRIBUTING.md](CONTRIBUTING.md)**
