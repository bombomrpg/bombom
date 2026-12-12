# Repo layout rework — 2026-12-12

Branch: `chore/repo-layout` → PR against `main`.
Scope: layout, documentation and tooling only. **No pack content changed**: no
mod, config, quest, datapack, `options.txt` or `manifest.json` value was touched.

## 1. Moves (all with `git mv`, history follows)

| From | To |
|---|---|
| `bombom-0.0.3/manifest.json` | `pack/manifest.json` |
| `bombom-0.0.3/modlist.html` | `pack/modlist.html` |
| `bombom-0.0.3/overrides/` | `pack/overrides/` (folder name kept for CurseForge) |
| `.backups/gerar-zip.py` | `tools/gerar-zip.py` |
| `.backups/sincronizar-instancia.py` | `tools/sincronizar-instancia.py` |
| `.backups/gerar-datapack-olho.py` | `tools/gerar-datapack-olho.py` |
| `.backups/corrigir-manifest.py` | `tools/corrigir-manifest.py` |
| `.backups/dependencias.py` | `tools/dependencias.py` |

`docs/` was already at the repo root and did not move. `bombom-0.0.1/` and
`.backups/` (dated copies, caches, scratch) stay where they are; the empty
`bombom-0.0.3/` folder is gone once git finishes the rename. 706 paths moved,
R100 in every case except the five scripts, which changed as described below.

## 2. Scripts made portable

The repo root is now derived from each script's own location
(`os.path.dirname(os.path.dirname(os.path.abspath(__file__)))`), the pack is
`<root>/pack`, docs/cache/outputs are `<root>/docs`, `<root>/.backups`,
`<root>/bombom-<version>.zip`. Nothing reads a path outside the repo except the
launcher instance and the CurseForge key, and both come from the environment.

| Script | Hardcoded before | Now |
|---|---|---|
| `tools/gerar-zip.py` | `E:\Workspace\Projects\ModpackBombom`, source `bombom-0.0.3` | root from script, source `pack/`, zip still written at repo root; the "no pack folder inside the zip" check now looks for `pack/` |
| `tools/sincronizar-instancia.py` | `E:\Workspace\Projects\ModpackBombom`, `E:\Jogos\OffPrism\data\instances\bombom-0.0.3\minecraft`, `E:\Workspace\Dev\secrets\curseforge.env` | root from script, pack `pack/`, instance from `BOMBOM_INSTANCE` (fallback: the OffPrism path above), API key file from `BOMBOM_CURSEFORGE_ENV` (fallback `.backups/curseforge.env`); missing key file now returns "no key" instead of a traceback |
| `tools/gerar-datapack-olho.py` | `E:\...\bombom-0.0.2`, `E:\Jogos\OffPrism\...\bombom-0.0.3\minecraft\mods` | root from script, pack `pack/`, mods from `BOMBOM_INSTANCE` (fallback as above) |
| `tools/corrigir-manifest.py` | `E:\...\bombom-0.0.1\manifest.json`, `E:\...\.backups\...` | root from script; exits non-zero with a clear message when `bombom-0.0.1/manifest.json` is absent (it is git-ignored, so a fresh clone has nothing to fix) |
| `tools/dependencias.py` | `E:\...\bombom-0.0.2`, `E:\...\docs`, `E:\...\.backups` | root from script, reads `pack/manifest.json`, writes `docs/dependencies.md`; version label now read from that manifest instead of a hardcoded `bombom-0.0.2` string; key file from `BOMBOM_CURSEFORGE_ENV` |

What the scripts *do* is unchanged: same files read, same outputs written, same
`PARAGEM:`/`EM SINCRONIA` verdicts. The only behaviour additions are the two
fail-fast guards (missing instance folder, missing `bombom-0.0.1` manifest), which
make them say why instead of crashing with a wrong path.

## 3. `.gitignore`

- Moved the two game-rewritten paths to `pack/overrides/config/...`
  (`juxtui/panoramas/`, `collections_of_optimizations/warm-classes.txt`).
- Kept `*.zip`, `*.jar`, `.sync/`, `.freebuff/`, `bombom-0.0.1/`, `Thumbs.db`,
  `desktop.ini`.
- Added `.backups/*-antes-*`, `.backups/*.bak-*`, `.backups/curseforge.env`,
  `__pycache__/`, `*.pyc`.
- `reports/` is **not** ignored: the report you are reading is tracked, as the
  task requires. If reports ever become scratch output, ignore the scratch, not
  the folder.

## 4. `AGENTS.md` corrections (Portuguese, same structure and voice)

- `pack/overrides/mods` holds **3** local jars, not 2: Advancement Portals, The
  Aether and `realmrpg_quests-0.1.1-forge-1.20.1.jar`.
- The "missing from the export" rule is now "missing **5 of 6**": Realm RPG:
  Quests & Rewards ships as a local jar, so Structory, H's bosses, Box of
  Structures: Aquamirae, Essence of the Wild and Better Weaponry are the ones a
  fresh import lacks.
- Manifest entries only carry `projectID`, `fileID`, `required`, `isLocked`
  (verified: no `fileName` key anywhere in the 264 entries), so the old claim
  that local jars are "also in the manifest with the same file name" is no
  longer checkable that way. The rule now says to check by `projectID`/`fileID`
  through the API or the `cf-deps.json` cache, and explains why the sync script
  needs that cache.
- Every `E:\Workspace\...` / `E:\Jogos\OffPrism\...` path is gone or repo-relative
  (`docs/`, `tools/`, `pack/`). The instance is described as a per-machine
  setting read from `BOMBOM_INSTANCE`, with the OffPrism path kept only as the
  documented fallback.
- Version rule rewritten for the new layout: the version is the `"version"` in
  `pack/manifest.json` plus the release tag; the folder is always `pack/`.
- New section "Onde isto vive": GitHub org/repo, `git clone`, no direct work on
  `main`, and jars/zips as release assets (`bombom-<version>.zip` and
  `jars-<version>.zip`) rather than tracked files.
- The "Sincronizar a instância" rule (mandatory proof, content comparison,
  never touch `.disabled`, mapping table) and the ender-eye datapack rule are
  kept word for word in substance, with the paths moved to `pack/` and `tools/`.

## 5. New `README.md`

English, with: what the pack is (1.20.1, Forge 47.4.28, 264 manifest entries,
1243 configs), the layout, how to import (`pack/manifest.json`, Java 17, 8 GB),
where the jars and the zip live (release assets; 3 local jars + the manual ones
in `jars-<version>.zip`), how to build the zip, how to sync the instance, the
other tools, and that `AGENTS.md` is the binding rule file.

## 6. Verification

Done on this machine:

- `python -m py_compile` passes for all five scripts in `tools/`.
  Note: this machine has **no Python installed** (only the Microsoft Store stub,
  which refuses to run). Verification used a standalone embeddable CPython
  3.12.7 unpacked outside the repo (`~/.cache/pycheck/py/python.exe`); nothing
  was installed system-wide and nothing was added to the repo.
- `tools/sincronizar-instancia.py` fails fast and clearly with no instance
  (`PARAGEM: pasta da instancia ausente`, exit 1, names `BOMBOM_INSTANCE`).
- `tools/sincronizar-instancia.py` was then run against a throwaway empty folder
  via `BOMBOM_INSTANCE`: it resolved `pack/`, read the 264-entry manifest, and
  counted `config=1243, mods=3, resourcepacks=2, shaderpacks=4` from `pack/`. That
  proves the path plumbing; it is not a sync against the real instance.
- `tools/gerar-datapack-olho.py` fails fast and clearly with no instance jar
  folder (exit 1).
- `git ls-files | grep -E '\.(jar|zip)$'` is empty, no `.sync/` file is tracked,
  and `git status --short` is clean on the branch head.

**Not verified here, and why:**

- **The real sync run against the OffPrism instance.** This machine has no `E:`
  drive, so the instance does not exist. `.backups/sincronizar-instancia.py` has
  never been executed successfully in this clone. The owner has to run
  `python tools/sincronizar-instancia.py` on the machine that holds the instance
  and confirm `EM SINCRONIA`.
- **`tools/gerar-zip.py` end to end.** It would rewrite the 271 MB release zip and
  delete the other root zips; run on the machine that publishes the release.
- **`tools/corrigir-manifest.py`.** Running it here would rewrite
  `bombom-0.0.1/manifest.json` in place, i.e. change a pack artefact outside the
  scope of this PR.
- **`tools/dependencias.py`.** Needs a live CurseForge key and would regenerate
  `docs/dependencies.md`; no key is configured in this clone.

## 7. Follow-ups (not in this PR)

- Decide whether the 3 local jars stay in `pack/overrides/mods` (AGENTS.md still
  lists this as pending).
- Publish the `jars-<version>.zip` release asset so a clone can actually run.
- The vendored `.backups/bot-bombom-orchestrator/` snapshot is still tracked; if
  it is dead weight it belongs in a separate cleanup PR.
