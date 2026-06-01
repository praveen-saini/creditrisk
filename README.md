# credit risk prediction platform

![PyPI version](https://img.shields.io/pypi/v/credit_risk.svg)

Data driven platform for credit risk analysis and prediction

* [GitHub](https://github.com/praveen-saini/credit_risk/) | [PyPI](https://pypi.org/project/credit_risk/) | [Documentation](https://praveen-saini.github.io/credit_risk/)
* Created by [Lakshay Saini](https://audrey.feldroy.com/) | GitHub [@iamLaZe](https://github.com/iamLaZe) | PyPI [@iamLaZe](https://pypi.org/user/iamLaZe/)
* MIT License

## Features

* TODO

## Documentation

Documentation is built with [Zensical](https://zensical.org/) and deployed to GitHub Pages.

* **Live site:** https://praveen-saini.github.io/credit_risk/
* **Preview locally:** `just docs-serve` (serves at http://localhost:8000)
* **Build:** `just docs-build`

API documentation is auto-generated from docstrings using [mkdocstrings](https://mkdocstrings.github.io/).

Docs deploy automatically on push to `main` via GitHub Actions. To enable this, go to your repo's Settings > Pages and set the source to **GitHub Actions**.

## Development

To set up for local development:

```bash
# Clone your fork
git clone git@github.com:your_username/credit_risk.git
cd credit_risk

# Install in editable mode with live updates
uv tool install --editable .
```

This installs the CLI globally but with live updates - any changes you make to the source code are immediately available when you run `credit_risk`.

Run tests:

```bash
uv run pytest
```

Run quality checks (format, lint, type check, test):

```bash
just qa
```

## Author

credit risk prediction platform was created in 2026 by Lakshay Saini.

Built with [Cookiecutter](https://github.com/cookiecutter/cookiecutter) and the [audreyfeldroy/cookiecutter-pypackage](https://github.com/audreyfeldroy/cookiecutter-pypackage) project template.
