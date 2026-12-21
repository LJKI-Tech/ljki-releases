# ljki-releases

Local copy of LJKI Suite's built, signed package index and release tooling. No product source lives here.

- `index.json` lists the newest stable and beta version of the base and of every module, with download link, SHA-256, and signature. Installed copies of LJKI Suite read a published index to find updates.
- `tools/ljki_release.py` packages, signs, and records a release.
- `.github/workflows/release.yml` is the shared release workflow used when a release is actually published.

Current published modules in the local index: Budget, Case Admin, Team, Team Admin. Team Admin's description includes Doc Center.

Packages still require an LJK Google sign-in that the Staff Directory allows, and a signature that matches the key built into the suite.

## Local rule

Do not edit `index.json`, publish packages, or push this folder unless the owner asks. Never commit or document signing keys, bot tokens, or the Google client secret. Those stay in `LJKI-SECRETS` or the build environment.
