# ljki-releases

Public home of LJKI Suite's **built, signed packages**. No source code lives here.

- `index.json` lists the newest stable and beta version of the LJKI Suite base and of every module, with each
  file's download link, SHA-256 and Ed25519 signature. Every installed LJKI Suite reads it to find updates.
- The files themselves are assets of this repo's GitHub releases (tags like `base-v1.0.0`, `budget-v1.0.0`).
- `.github/workflows/release.yml` is the shared release workflow every LJKI repo calls when a version tag is pushed.
- `tools/ljki_release.py` packages, signs and records a release (the workflow uses it; it also works by hand).

Packages are useless on their own: LJKI Suite only runs after an LJK Google sign-in that the LJK Staff Directory
allows, and it refuses any package whose signature doesn't match the key built into it.

## Secrets (repository secrets in each calling repo; the GitHub plan doesn't pass organization secrets to private repos)

| Secret | What it is |
|---|---|
| `LJKI_SIGNING_KEY` | base64 Ed25519 private key that signs packages. Its public half is `assets/release-public-key.txt` in ljki-suite |
| `LJKI_BOT_TOKEN` | a token that can read `ljki-sdk` and write to `ljki-releases` |
| `LJK_GOOGLE_CLIENT_SECRET` | the Google OAuth client secret baked into the base (`ljki-suite` only). Never committed anywhere |

## Publishing by hand

```
export LJKI_SIGNING_KEY=...
python3 tools/ljki_release.py package ../ljki-module-budget module.exe budget-2.0.1.zip
# upload the file as a release asset, then:
python3 tools/ljki_release.py add --index index.json --id budget --version 2.0.1 \
  --url https://github.com/LJKI-Tech/ljki-releases/releases/download/budget-v2.0.1/budget-2.0.1.zip --file budget-2.0.1.zip
```
