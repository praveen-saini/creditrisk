# credit risk prediction platform

Data driven platform for credit risk analysis and prediction

* [GitHub](https://github.com/praveen-saini/creditrisk/) |  [Documentation](https://praveen-saini.github.io/creditrisk/)

* MIT License

## Features

* TODO

## Documentation

Documentation is built with [Zensical](https://zensical.org/) and deployed to GitHub Pages.

* **Live site:** https://praveen-saini.github.io/creditrisk/
* **Preview locally:** `just docs-serve` (serves at http://localhost:8000)
* **Build:** `just docs-build`

API documentation is auto-generated from docstrings using [mkdocstrings](https://mkdocstrings.github.io/).

Docs deploy automatically on push to `main` via GitHub Actions. To enable this, go to your repo's Settings > Pages and set the source to **GitHub Actions**.

## Development

To set up for local development:

```bash
# Clone your fork
git clone git@github.com:your_username/creditrisk.git
cd creditrisk

# Setup development environment (installs deps + pre-commit hooks)
just setup
```

Run tests:

```bash
just test
```

Run quality checks (format, lint, type check, test):

```bash
just qa
```

See all available commands:

```bash
just list
```

## Author

credit risk prediction platform was created in 2026 .

# Run Django app
python manage.py runserver

