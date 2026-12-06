# placement-ztcg-internship

An isolated Cloud Security & DevSecOps internship lab demonstrating repository hygiene,
secret scanning, vulnerability disclosure practices, and deterministic synthetic security logs.

## Project contents

- `.gitignore` — excludes common secret files and local development artifacts.
- `.gitleaks.toml` — Gitleaks configuration using its default rules.
- `.pre-commit-config.yaml` — scans staged changes before commits when installed.
- `.github/workflows/secret-scan.yml` — scans repository content in GitHub Actions.
- `SECURITY.md` — scope, reporting route, response targets, and coordinated disclosure.
- `scripts/generate_logs.py` — creates deterministic JSON Lines authentication/API telemetry.
- `logs/synthetic_auth_api.jsonl` — generated example output (synthetic data only).

## Requirements

- Python 3.9 or newer.
- Git.
- Gitleaks for local scanning (installation instructions: https://github.com/gitleaks/gitleaks).
- Optional: pre-commit (`python -m pip install pre-commit`).

## Generate synthetic logs

From the repository root:

```bash
python scripts/generate_logs.py
```

The generator writes `logs/synthetic_auth_api.jsonl`. Output is deterministic: the same seed
and event count produce the same file. Timestamps are fixed to make runs reproducible.

Customize the output:

```bash
python scripts/generate_logs.py --output logs/demo.jsonl --count 100 --seed 42
```

Inspect a few records:

```bash
python -c "from pathlib import Path; print(''.join(Path('logs/synthetic_auth_api.jsonl').read_text().splitlines(keepends=True)[:5]))"
```

## Secret scanning

Run Gitleaks locally from the repository root:

```bash
gitleaks git --config .gitleaks.toml --verbose .
```

Install the optional pre-commit hook:

```bash
python -m pip install pre-commit
pre-commit install
pre-commit run --all-files
```

The GitHub Actions workflow runs a scan on pushes and pull requests. A `.gitignore` rule
prevents common untracked secret files from being added by normal `git add .`, but it does
not remove files already tracked and is not a substitute for scanning.

## Git workflow

```bash
git status
git add .
git status
git commit -m "Initialize security lab"
git push -u origin main
```

Review `git status` before committing. Never commit real API keys, passwords, `.env` files,
private keys, access tokens, or personal data. If a secret is exposed, revoke/rotate it first;
deleting the file in a later commit does not remove it from Git history.

## GitHub branch protection recommendations

On GitHub, open **Settings → Branches** (or the repository's rulesets page) and protect `main`:

1. Require a pull request before merging.
2. Require at least one approval where a second reviewer is available.
3. Require the `gitleaks` / secret-scan workflow to pass before merging (select the actual
   check name shown by GitHub after the first workflow run).
4. Require conversation resolution.
5. Block force pushes and branch deletion.
6. Restrict direct pushes to maintainers if the repository plan/settings allow it.

For a solo educational repository, use a pull request and passing checks even if an independent
reviewer is not available. Do not enable a rule that prevents you from submitting your own work.

## Safety note

All generated events, usernames, object identifiers, and IP addresses are fictional. The
generator does not send network traffic or contact any external service.
