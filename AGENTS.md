# AGENTS.md: ljki-releases

Local release index and tooling for LJKI Suite. Follow the root `AGENTS.md` or `CLAUDE.md`.

Every installed copy of LJKI Suite can read a published `index.json`. A broken index breaks updates. Do not edit it by hand unless the owner asks.

## Contents

| Path | What it is |
|---|---|
| `index.json` | Newest stable (and optional beta) entry for the base and each module |
| `tools/ljki_release.py` | Package, sign, and record a release |
| `.github/workflows/release.yml` | Shared release workflow, used only when a release is requested |

## Rules

- Do not publish, push, or replace 1.0.0 unless the owner asks.
- Never commit a secret. Never put a secret in markdown.
- A change to `release.yml` would affect every later release. Leave it alone unless assigned.
- Work stays in `D:\LJKI-Tech`.
