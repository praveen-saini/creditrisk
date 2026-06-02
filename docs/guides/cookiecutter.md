# 🍪 Cookiecutter + GitHub Templates — Complete Guide
> Using Git Bash / Linux to pull GitHub project templates via Cookiecutter

---

## Table of Contents

1. [What is Cookiecutter?](#1-what-is-cookiecutter)
2. [Prerequisites](#2-prerequisites)
3. [Install Python & pip](#3-install-python--pip)
4. [Install Cookiecutter](#4-install-cookiecutter)
5. [Using a GitHub Template (Basic)](#5-using-a-github-template-basic)
6. [Using a Specific Branch / Tag / Directory](#6-using-a-specific-branch--tag--directory)
7. [Using a Cookie (Replay / Config)](#7-using-a-cookie-replay--config)
8. [Passing Variables via CLI (No Prompt)](#8-passing-variables-via-cli-no-prompt)
9. [Using a Private GitHub Template with a Token](#9-using-a-private-github-template-with-a-token)
10. [Using Cookiecutter with a Local Template](#10-using-cookiecutter-with-a-local-template)
11. [Common Flags & Options Reference](#11-common-flags--options-reference)
12. [Troubleshooting](#12-troubleshooting)
13. [Example End-to-End Workflow](#13-example-end-to-end-workflow)

---

## 1. What is Cookiecutter?

**Cookiecutter** is a command-line tool that generates project structures from templates hosted on:
- GitHub / GitLab / Bitbucket
- Local directories
- Zip files / URLs

It reads a `cookiecutter.json` file from the template repo and prompts you to fill in variables, then renders a complete project scaffold.

---

## 2. Prerequisites

Make sure the following are available on your system:

```bash
# Check Git
git --version

# Check Python
python3 --version
# or on some systems:
python --version

# Check pip
pip3 --version
# or:
pip --version
```

If any of the above are missing, follow Section 3.

---

## 3. Install Python & pip

### On Debian / Ubuntu / WSL (Git Bash on Windows uses WSL or MinGW)

```bash
sudo apt update
sudo apt install -y python3 python3-pip
```

### On Fedora / RHEL / CentOS

```bash
sudo dnf install -y python3 python3-pip
```

### On macOS (Homebrew)

```bash
brew install python
```

### On Windows Git Bash (via Winget)

```bash
winget install Python.Python.3
```

### Verify install

```bash
python3 --version
pip3 --version
```

---

## 4. Install Cookiecutter

### Recommended — install via pip (user scope, no sudo)

```bash
pip3 install --user cookiecutter
```

### Or system-wide (requires sudo on Linux)

```bash
sudo pip3 install cookiecutter
```

### Or via pipx (cleanest — isolated environment)

```bash
# Install pipx first if needed
pip3 install --user pipx
pipx ensurepath

# Then install cookiecutter
pipx install cookiecutter
```

### Verify installation

```bash
cookiecutter --version
```

Expected output:
```
Cookiecutter 2.x.x from /home/youruser/...
```

> **Tip (Git Bash on Windows):** If `cookiecutter` is not found after install, add Python scripts to PATH:
> ```bash
> export PATH="$HOME/AppData/Roaming/Python/Python3x/Scripts:$PATH"
> ```
> Add this line to your `~/.bashrc` to make it permanent.

---

## 5. Using a GitHub Template (Basic)

The simplest form — point Cookiecutter directly at a GitHub repo URL:

```bash
cookiecutter https://github.com/username/template-repo
```

### Example — popular templates

```bash
# Python package template
cookiecutter https://github.com/audreyfeldroy/cookiecutter-pypackage

# Django project template
cookiecutter https://github.com/cookiecutter/cookiecutter-django

# FastAPI template
cookiecutter https://github.com/tiangolo/full-stack-fastapi-template

# Data science template
cookiecutter https://github.com/drivendataorg/cookiecutter-data-science
```

Cookiecutter will interactively prompt you for variables defined in `cookiecutter.json`:

```
project_name [My Project]: Awesome App
project_slug [awesome_app]:
author_name [Your Name]: Jane Doe
...
```

Press `Enter` to accept defaults, or type your value.

---

## 6. Using a Specific Branch / Tag / Directory

### Checkout a specific branch

```bash
cookiecutter https://github.com/username/template-repo --checkout main
cookiecutter https://github.com/username/template-repo --checkout develop
```

### Checkout a specific tag or commit

```bash
cookiecutter https://github.com/username/template-repo --checkout v1.0.0
cookiecutter https://github.com/username/template-repo --checkout a1b2c3d
```

### Use a subdirectory inside the repo as the template

```bash
cookiecutter https://github.com/username/monorepo --directory="templates/mytemplate"
```

---

## 7. Using a Cookie (Replay / Config)

A **"cookie"** in Cookiecutter context refers to the saved replay file (`.cookiecutter_replay/`) that stores your previous answers, letting you re-generate a project with the same inputs.

### Enable replay recording

```bash
cookiecutter https://github.com/username/template-repo --record-as myproject
```

This saves your inputs to:
```
~/.cookiecutter_replay/myproject.json
```

### Replay a saved cookie (no prompts)

```bash
cookiecutter --replay https://github.com/username/template-repo
```

### Replay with a specific saved config file

```bash
cookiecutter --replay-file ~/.cookiecutter_replay/myproject.json https://github.com/username/template-repo
```

### View the saved replay file

```bash
cat ~/.cookiecutter_replay/myproject.json
```

---

## 8. Passing Variables via CLI (No Prompt)

Skip interactive prompts by passing key=value pairs directly:

```bash
cookiecutter https://github.com/username/template-repo \
  --no-input \
  project_name="My App" \
  author_name="Jane Doe" \
  python_version="3.11"
```

### `--no-input` flag
Suppresses all prompts. Any variable not provided on the CLI will fall back to its default from `cookiecutter.json`.

```bash
cookiecutter https://github.com/username/template-repo --no-input
```

### Using an external config file

Create a YAML config:

```bash
cat > my_config.yaml <<EOF
default_context:
  project_name: "My App"
  author_name: "Jane Doe"
  python_version: "3.11"
EOF
```

Then run:

```bash
cookiecutter --config-file my_config.yaml https://github.com/username/template-repo
```

---

## 9. Using a Private GitHub Template with a Token

For private repositories, you need to authenticate. The cleanest method uses a **GitHub Personal Access Token (PAT)**.

### Step 1 — Generate a GitHub PAT

1. Go to: `https://github.com/settings/tokens`
2. Click **"Generate new token (classic)"**
3. Select scope: `repo` (full repo access)
4. Copy the token

### Step 2 — Embed token in the URL

```bash
cookiecutter https://YOUR_TOKEN@github.com/username/private-template-repo
```

### Step 3 (Safer) — Use Git credential helper

Configure Git to store credentials:

```bash
git config --global credential.helper store
```

Then run:

```bash
cookiecutter https://github.com/username/private-template-repo
```

Git will prompt once for username + token, then cache it.

### Step 4 (Best practice) — Use SSH

```bash
# Make sure your SSH key is set up with GitHub first
cookiecutter git+ssh://git@github.com/username/private-template-repo.git
```

### Using `.netrc` for token-based auth (Linux/Git Bash)

```bash
cat >> ~/.netrc <<EOF
machine github.com
  login YOUR_GITHUB_USERNAME
  password YOUR_GITHUB_TOKEN
EOF

chmod 600 ~/.netrc
```

Then use the HTTPS URL as normal:

```bash
cookiecutter https://github.com/username/private-template-repo
```

---

## 10. Using Cookiecutter with a Local Template

If you've already cloned a template locally:

```bash
git clone https://github.com/username/template-repo ~/templates/mytemplate

cookiecutter ~/templates/mytemplate
```

Or from the current directory (if it's a template):

```bash
cookiecutter .
```

### Forcing re-clone / skip cache

By default, Cookiecutter caches cloned repos in `~/.cookiecutters/`. To force a fresh clone:

```bash
cookiecutter https://github.com/username/template-repo --overwrite-if-exists
```

Or clear the cache manually:

```bash
rm -rf ~/.cookiecutters/template-repo
```

### Output directory — specify where to generate the project

```bash
cookiecutter https://github.com/username/template-repo --output-dir ~/projects/
```

---

## 11. Common Flags & Options Reference

| Flag | Short | Description |
|------|-------|-------------|
| `--no-input` | `-n` | Skip all prompts, use defaults |
| `--checkout BRANCH` | `-c` | Branch, tag, or commit to use |
| `--directory DIR` | | Subdirectory inside repo to use as template |
| `--output-dir DIR` | `-o` | Where to generate the project |
| `--config-file FILE` | | Path to a YAML user config file |
| `--replay` | | Re-use inputs from last run |
| `--replay-file FILE` | | Re-use inputs from a specific replay file |
| `--record-as NAME` | | Save inputs under a named replay file |
| `--overwrite-if-exists` | `-f` | Overwrite output if it already exists |
| `--skip-if-file-exists` | `-s` | Skip existing files (don't overwrite) |
| `--verbose` | `-v` | Print debug/verbose output |
| `--version` | | Show Cookiecutter version |
| `--help` | | Show help message |

---

## 12. Troubleshooting

### `cookiecutter: command not found`

```bash
# Add Python user scripts to PATH
export PATH="$HOME/.local/bin:$PATH"
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

### SSL / Certificate errors

```bash
pip3 install --upgrade certifi
# or bypass (not recommended for production)
cookiecutter https://github.com/username/template-repo --no-ssl-verify
```

### `Repository not found` for private repos

```bash
# Test if git can access it first
git ls-remote https://github.com/username/private-repo

# If that fails, your credentials need to be set up (see Section 9)
```

### Cookiecutter hangs on prompt in CI/CD

```bash
# Always use --no-input in automated environments
cookiecutter https://github.com/username/template-repo --no-input
```

### Template variables not rendering

Make sure the template repo has a valid `cookiecutter.json` at its root. Check it with:

```bash
curl https://raw.githubusercontent.com/username/template-repo/main/cookiecutter.json
```

---

## 13. Example End-to-End Workflow

Full walkthrough: install Cookiecutter, pull a Python package template from GitHub, and generate a new project.

```bash
# 1. Install Cookiecutter
pip3 install --user cookiecutter

# 2. Confirm install
cookiecutter --version

# 3. Generate a new Python package project from GitHub template
cookiecutter https://github.com/audreyfeldroy/cookiecutter-pypackage \
  --output-dir ~/projects/

# 4. (Cookiecutter prompts you — fill in values)
# project_name [Python Boilerplate]: My Awesome Package
# project_slug [my_awesome_package]:
# author_name [Audrey Feldroy]: Jane Doe
# author_email [...]: jane@example.com
# ...

# 5. Navigate into generated project
cd ~/projects/my_awesome_package

# 6. List the generated structure
ls -la

# 7. Initialize a git repo for your new project
git init
git add .
git commit -m "Initial project scaffold from cookiecutter"

# 8. (Optional) Push to your own GitHub repo
git remote add origin https://github.com/yourusername/my_awesome_package.git
git push -u origin main
```

---

## Quick Reference Card

```bash
# Install
pip3 install --user cookiecutter

# Basic use
cookiecutter https://github.com/user/template

# No prompts (use defaults)
cookiecutter https://github.com/user/template --no-input

# Specific branch
cookiecutter https://github.com/user/template --checkout develop

# With token (private repo)
cookiecutter https://TOKEN@github.com/user/private-template

# Custom output dir
cookiecutter https://github.com/user/template --output-dir ~/myprojects/

# Replay last inputs
cookiecutter --replay https://github.com/user/template

# From local clone
cookiecutter ~/path/to/local/template
```

---

