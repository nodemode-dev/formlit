# Development Workflow

How changes to formlit are made, checked and merged. The branch model, tags and the pull request flow are in `.docs/BRANCHING.md`; this page does not repeat them.

## Conventions

- **Read the living logs first.** `backend/HASHOUT_LOG.md`, `frontend/HASHOUT_LOG.md` and `android/HASHOUT_LOG.md` record why the code is the way it is, anchored by file and symbol. Add an entry to the right log in the same change. Planning documents (DEV_PLAN, BUILD_NOTES, TEST_PLAN and the root HASHOUT_LOG) travel in the planning sidecar zip, not in this tree.
- **No comments in code.** Reasons go in the HASHOUT logs, not in the source. (Older files still carry some; do not add more.)
- **Surgical edits.** Change one region at a time by hand. No sed, patch, git apply or scripted rewriting of source files.
- **Zero flash.** The shell mounts once, lists are patched by key, and every interface change is checked under throttling ([[Verification]]).
- **Versions** are written vX.Y.Z with dots everywhere: tags, the CHANGELOG, zip names.
- **Commits** follow Conventional Commits with the version in the summary, for example `fix(develop): keep the crop overlay inside the frame (0.1.1)`, with a body that says why. nodemode-ai's own work is committed as `nodemode-ai <mackin@nodemode.ai>`, and the owner signs it when pushing with `fpush`. A contributor, and any chat or agent working for one, commits under the contributor's own name and GitHub email, and nobody else's commits are re-authored, re-signed, squashed or rebased.
- **Characters.** No emoji anywhere and no em dash in markdown. CI checks both.
- **Names.** "Grok Build", never "Grok CLI". Other vendors' names only to name a file format or compatibility (see `CLAUDE.md`, Trademarks).
- **Licences.** Every new dependency, binary, model, font or data file gets a row in `NOTICE.md` first; `python setup/notices.py --check` fails CI when `THIRD-PARTY-NOTICES.txt` does not cover what ships.
- **Tests** live in `backend/tests/` and `frontend/tests/window/`. Write only the tests the family test plan names.

## Skills for agents working on the code

Route code changes through `.claude/skills/formlit-harness/SKILL.md`: its director sends engine work to engine-builder, the pipeline to pipeline-builder, the window to ui-builder and releases to release-keeper. After changing `backend/app/routers/mcp.py` or the built-in presets, run `./formlit agents sync` so the driving skill's references and `agents/manifest.json` match; `./formlit agents sync --check` exits 1 when they drift.

## What CI runs

`.github/workflows/ci.yml` runs on pushes to main and `compile_v*` and on every pull request. formcompiler releases a commit only when this workflow passed on it.

| Job | What it checks |
| --- | --- |
| frontend | `npm ci`, `npm audit --audit-level=low`, `npm run build` (type check and Vite build) in `frontend/` |
| backend | `pip install -r requirements.txt`, `compileall` of the engine, `python formlit_engine.py --selfcheck`, then boots the engine and checks that `/api/health` answers, that `/api/capabilities` refuses a call without a key (403) and that the agent key works |
| test | the engine tests in `backend/tests/` with `NUMBA_THREADING_LAYER=workqueue` (the Mac's layer), and `python setup/notices.py --check` |
| window | builds the window, installs Playwright and Chromium, runs the window smoke tests in `frontend/tests/window/` |
| scripts | `bash -n` on every shell script, and a scan for em dashes in tracked markdown and emoji in tracked text |

`.github/workflows/wiki.yml` publishes `.docs/wiki/` to the GitHub wiki on pushes to main that touch it.

## Local checks before a pull request

```bash
cd frontend && npm run build          # the type check and the window build
./formlit doctor                      # toolchain, installs and ports
./formlit agents sync --check         # the skill references and the manifest
python setup/notices.py --check       # third-party notices
```

Run the engine tests as CI does: `pip install -r backend/requirements.txt -r backend/requirements-test.txt`, then `python -m pytest tests -q` from `backend/`.

## Related

[[Getting-Started]] · [[Verification]] · [[Releasing]] · [[Troubleshooting]]
