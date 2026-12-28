# Releasing

formlit's own repository builds no release; its GitHub Actions only run the checks. Releases are built by formcompiler (nodemode-dev/formcompiler), the release pipeline for every form* app, from its registry entry for formlit (apps/formlit.json there): macOS (Apple silicon and Intel), Linux (AppImage, deb, rpm) and Windows (MSI, NSIS), plus the experimental Android extra. formcompiler collects the bundles into a draft release `vX.Y.Z` on formlit's own Releases page (the README's Download table links the formai.tools downloads and formcompiler's release list). Publishing the draft makes it the one the updater feed (`https://dl.formai.studio/formlit/updates/latest.json`) points at.

## The release flow

1. **The work** lands on main through pull requests, each merged with a merge commit, never squashed ([[Development-Workflow]]).
2. **The release commit** is the last of a series: `chore(release): X.Y.Z`. It changes every version site (below) and adds the release's section to `CHANGELOG.md`.
3. **The pull request.** The owner's `fpush` signs nodemode-ai's own commits, opens the pull request and merges it with a merge commit once CI passes. A contributor, and any chat or agent working for one, commits under the contributor's own name and GitHub email, and nobody else's commits are re-authored, re-signed, squashed or rebased.
4. **The build.** The owner runs `formai-build` in formcompiler. It offers formlit at the version it finds on main, then creates (or fast-forwards) the branch `compile_vX.Y.Z` at main's head and starts the release. Nobody creates or pushes a `compile_v*` branch by hand any more. `ci.yml` also runs on `compile_v*`.
5. **The gate.** formcompiler checks that the branch's version matches `src-tauri/tauri.conf.json` and that `ci.yml` passed on that exact commit.
6. **The desktop builds.** formcompiler's entry is in `commands` mode: `./formlit install --lite`, `./formlit install-desktop`, then `setup/desktop_build` on macOS and Linux, and `formlit.bat install --lite`, `formlit.bat install-desktop`, `formlit.bat desktop build` on Windows. It freezes the engine on each platform, signs and notarizes the macOS app when its Apple secrets are set, and writes the updater's latest.json from the updater signatures.
7. **The Android extra** (experimental) runs `setup/build_android "$FORMCOMPILER_VERSION"` on Ubuntu 24.04 with Python 3.13, Java 17 and the `aarch64-linux-android` Rust target, and attaches the APK. Its failure does not block the desktop release. See [[Android]].
8. **Publish.** The owner checks the draft's assets and publishes it.

## Version sites

The v0.61.1 release commit (`git show --stat 61b5e86`) changed these, and every release changes the same set by hand:

| File | What changes |
| --- | --- |
| `frontend/package.json`, `frontend/package-lock.json` | `version` (the lockfile in two places) |
| `frontend/src/version.ts` | `VERSION` |
| `backend/app/__init__.py` | the engine version |
| `src-tauri/Cargo.toml`, `src-tauri/Cargo.lock` | the shell crate's version |
| `src-tauri/tauri.conf.json` | `version` (formcompiler reads it here) |
| `README.md` | the version badge and the `Live - vX.Y.Z` status badge |
| `CHANGELOG.md` | the release's section |

`setup/build_android` reads its default version from `frontend/package.json`, so the APK follows the same bump.

## The CHANGELOG

Newest first. Each section is headed `## vX.Y.Z · YYYY-MM-DD` (the date in US Eastern), then lists what was added, changed and fixed in words for the person using the app, what was checked and on which system, and what is not verified yet.

## One-time setup: signing secrets in formcompiler

These are set in formcompiler's repository (Settings, Secrets and variables, Actions), never in formlit's. Builds work without them (unsigned, no updater artifacts); each group switches on its feature when present.

| Secret | What it is |
| --- | --- |
| `APPLE_CERTIFICATE` | Your Developer ID Application certificate exported as `.p12`, then base64-encoded |
| `APPLE_CERTIFICATE_PASSWORD` | The password chosen when exporting the `.p12` |
| `APPLE_SIGNING_IDENTITY` | The certificate's name, for example `Developer ID Application: Your Name (TEAMID)` |
| `APPLE_ID` | The Apple ID email used for notarization |
| `APPLE_PASSWORD` | An app-specific password for that Apple ID |
| `APPLE_TEAM_ID` | Your ten-character team ID |
| `TAURI_SIGNING_PRIVATE_KEY` | The updater private key (below) |
| `TAURI_SIGNING_PRIVATE_KEY_PASSWORD` | Its password, if you set one |

## One-time setup: the updater key pair

Generate it on your own machine and keep the private key out of the repository:

```bash
cd frontend && npx tauri signer generate -w ~/.tauri/formlit.key
```

Put the private key file's contents in formcompiler's `TAURI_SIGNING_PRIVATE_KEY` secret and paste the printed public key into `plugins.updater.pubkey` in `src-tauri/tauri.conf.json`. Until the public key is there, the app skips update checks.

## Cutting a release, short form

1. Bump every version site above in one `chore(release): X.Y.Z` commit, the last of the series, and merge it to main through `fpush`.
2. Run `formai-build` and pick formlit. It makes `compile_vX.Y.Z` at main's head; the name must match the version in `src-tauri/tauri.conf.json`, or formcompiler refuses it and says why. formcompiler's hourly watch also finds a new compile branch.
3. Check the draft release's assets on formlit's own Releases page, then publish it there.

## Notes

- The macOS bundle runs with the hardened runtime; `src-tauri/entitlements.plist` lets the PyInstaller sidecar load the libraries it unpacks at launch.
- Windows builds are unsigned until formcompiler holds a code-signing identity, so SmartScreen warns on first run.
- No version bump on a documentation-only change: a wiki pull request makes no release.

## Related

[[Development-Workflow]] · [[Desktop]] · [[Android]]
