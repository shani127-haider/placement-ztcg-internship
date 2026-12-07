# placement-ztcg-internship

An isolated Cloud Security & DevSecOps internship lab demonstrating repository hygiene, secret scanning, vulnerability disclosure practices, and deterministic synthetic security logs.

## Project Contents

- `.gitignore` - Excludes common secret files and local development artifacts.
- `.gitleaks.toml` - Gitleaks configuration using its default rules.
- `.pre-commit-config.yaml` - Scans staged changes before commits.
- `.github/workflows/secret-scan.yml` - Runs automated secret scanning through GitHub Actions.
- `SECURITY.md` - Defines project scope, vulnerability reporting, and coordinated disclosure.
- `scripts/generate_logs.py` - Generates deterministic JSON Lines authentication and API security events.
- `logs/synthetic_auth_api.jsonl` - Contains example synthetic security events.

## Requirements

- Python 3.9 or newer.
- Git.
- Gitleaks for local secret scanning.
- Optional: pre-commit.

Gitleaks installation: https://github.com/gitleaks/gitleaks

Install pre-commit:

```bash
python -m pip install pre-commit
```

## Generate Synthetic Logs

Run from the repository root:

```bash
python scripts/generate_logs.py
```

The generator creates `logs/synthetic_auth_api.jsonl`.

Default settings:

- Event count: 50
- Random seed: 42
- Fixed UTC starting timestamp.
- 37-second interval between events.

The generator uses a fixed random seed, so the same seed and event count produce identical output.

### Customize the output

```bash
python scripts/generate_logs.py --output logs/demo.jsonl --count 100 --seed 42
```

### Inspect generated records

```bash
python -c "from pathlib import Path; print(''.join(Path('logs/synthetic_auth_api.jsonl').read_text().splitlines(keepends=True)[:5]))"
```

### Verify reproducibility

Generate two files using the same settings:

```powershell
python scripts/generate_logs.py --count 10 --seed 42 --output logs/test_run.jsonl
python scripts/generate_logs.py --count 10 --seed 42 --output logs/test_run_second.jsonl
```

Compare their SHA256 hashes:

```powershell
(Get-FileHash logs\test_run.jsonl -Algorithm SHA256).Hash
(Get-FileHash logs\test_run_second.jsonl -Algorithm SHA256).Hash
```

Matching hashes confirm identical file contents.

## Secret Scanning

Run Gitleaks locally from the repository root:

```bash
gitleaks git --config .gitleaks.toml --verbose .
```

### Install the pre-commit hook

```powershell
python -m pre_commit install
python -m pre_commit run --all-files
```

The hook checks staged changes before commits and helps prevent accidental secret exposure.

The GitHub Actions workflow runs secret scanning on pushes and pull requests.

A `.gitignore` rule prevents common untracked secret files from being added through normal `git add .` operations. However, it does not remove files that are already tracked and is not a replacement for secret scanning.

## Git Workflow

```bash
git status
git add .
git status
git commit -m "Update project documentation"
git push
```

Always review `git status` before committing.

Never commit real API keys, passwords, `.env` files, private keys, access tokens, or personal data.

If a secret is exposed, revoke or rotate it immediately. Deleting the file in a later commit does not remove the secret from Git history.

## GitHub Branch Protection Recommendations

On GitHub, open Settings and configure branch protection or repository rulesets for `main`.

Recommended settings:

1. Require a pull request before merging.
2. Require at least one approval where a second reviewer is available.
3. Require the Gitleaks secret-scan workflow to pass before merging.
4. Require conversation resolution.
5. Block force pushes and branch deletion.
6. Restrict direct pushes where repository settings allow it.

For a solo educational repository, use pull requests and passing checks even if an independent reviewer is unavailable.

## Safety Note

All generated events, usernames, object identifiers, and IP addresses are fictional.

The generator does not send network traffic or contact external services.

This repository is an isolated educational security lab.
