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
- **Linting**: ruff
- **Type Checking**: pyright
- **Documentation**: Zensical + mkdocstrings
- **Build**: hatchling
- **CI/CD**: GitHub Actions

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
    ├── sample_customers.csv
    └── sample_portfolio.csv
```

### 6. Root-Level Improvements
```
/
├── .env.example           # Environment template
├── docker/               # Docker configuration
│   ├── Dockerfile
│   └── docker-compose.yml
├── scripts/
│   ├── release.py
│   ├── setup-dev.sh      # Dev environment setup
│   └── benchmark.py      # Performance testing
└── notebooks/            # Jupyter notebooks for analysis
    └── exploratory.ipynb
```

---

## Quick Start for Development

### Setup Development Environment
```bash
# Clone repository
git clone git@github.com:praveen-saini/creditrisk.git
cd creditrisk

# Install with dev dependencies (recommended)
uv sync --group dev --group docs

# Run tests
uv run pytest

# Run quality checks
just qa

# Build documentation locally
just docs-serve
```

### Available Commands
```bash
# Setup development environment
just setup

# Run code quality checks
just qa

# View all available commands
just list

# Other common commands
just fmt           # Format code (via black/ruff)
just lint          # Lint code (via ruff)
just test          # Run tests
just testall       # Test on Python 3.12, 3.13, 3.14
just type-check    # Type checking
just coverage      # Generate coverage report

# Documentation
just docs-build    # Build docs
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
- **Private functions**: `_leading_underscore`

---

## GitHub Workflow

The project uses GitHub Actions for:
- **CI**: Test on Python 3.12+
- **Code Quality**: Linting and type checking
- **CodeQL**: Security scanning
- **Docs**: Auto-deploy to GitHub Pages
- **Dependabot**: Dependency updates

---

## Notes for AI Assistance

When asking Claude/AI for help on this project:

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
