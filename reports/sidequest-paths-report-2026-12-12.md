# Sidequest docs pointed at `pack/` and `tools/` — 2026-12-12

Branch: `docs/forward-paths` → PR against `main`.
Follow-up from the PR #2 review: `docs/sidequests.md` and
`docs/phase1-sidequests.md` still named the pre-restructure paths. Only those two
files changed; no prose was rewritten, no heading was renamed, and nothing else
in `docs/`, `AGENTS.md`, `README.md` or `CHANGELOG.md` was touched.

Rule used to split the two kinds of mention:

- **Forward-looking** (a command to run, a jar to copy, a file to edit, a path to
  look in now) → current path: `pack\...`, `tools\...`.
- **Record of what was done** ("done on 2026-12-09", "modification date
  2026-12-08", "was not touched") → the old path is kept, with the shortest
  possible marker saying it was the old layout. No new measurement, date or
  result was invented.

## 1. `docs/sidequests.md` — paths changed (forward-looking)

| Line | Before | After |
|---|---|---|
| 18 | `overrides\config\realmrpg\quests\` | `pack\overrides\config\realmrpg\quests\` |
| 49 | `overrides\config\bountiful\bountiful.json` | `pack\overrides\config\bountiful\bountiful.json` |
| 112 | `.backups\gerar-datapack-olho.py` | `tools\gerar-datapack-olho.py` |
| 160 | `overrides/config/paxi/datapacks/bombom-sidequests/` | `pack/overrides/config/paxi/datapacks/bombom-sidequests/` |
| 194 | `overrides\config\realmrpg\quests\{angler,cook,monster_hunter}.json` | `pack\overrides\config\realmrpg\quests\{...}` |
| 219 (heading §4) | `` in `bombom-0.0.3\overrides\` `` | `` in `pack\overrides\` `` |
| 246 | `bombom-0.0.3\manifest.json` | `pack\manifest.json` |
| 252 | `bombom-0.0.3\overrides\config\` | `pack\overrides\config\` |
| 269 | copy the jar to `bombom-0.0.3\overrides\mods\` | copy the jar to `pack\overrides\mods\` |
| 277 | save in `bombom-0.0.3\overrides\mods\` | save in `pack\overrides\mods\` |
| 282 | `bombom-0.0.3\overrides\mods\` | `pack\overrides\mods\` |
| 295 | **Copy the jar to `overrides\mods\`** | **Copy the jar to `pack\overrides\mods\`** |
| 296 | `python .backups\gerar-zip.py` | `python tools\gerar-zip.py` |
| 298 | `python .backups\sincronizar-instancia.py` | `python tools\sincronizar-instancia.py` |
| 316 | `python .backups\gerar-zip.py` | `python tools\gerar-zip.py` |

Notes on the forward-looking set:

- §4's heading carries the pack root, so the `mods\...` / `config\...` rows in
  its two tables stay relative to it and were left alone; the heading now says
  `pack\overrides\`, which makes them correct again.
- Lines 18, 49, 160 and 194 had no `bombom-0.0.3\` prefix, only a bare
  `overrides\...`. They are statements about where files are today (or a datapack
  to create now), so they were given the `pack\` prefix to stay unambiguous
  without the rest of the doc's context.
- Line 296 came out of a two-line block that mixed a history date with an
  instruction, so it was split: the instruction (`tools\gerar-zip.py`) is
  forward-looking, the date and the `CHANGELOG.md` sentence did not change.

## 2. `docs/sidequests.md` — historical mention kept

| Line | Kept | Marker added |
|---|---|---|
| 293 | `.backups\gerar-datapack-olho.py` | `(the old layout; the script is now \`tools\gerar-datapack-olho.py\`)` |

Line 293 is under the step "~~Sweep the Realm RPG jar~~ — done on 2026-12-09",
so the `.backups\` path records what existed on that date. The statement and the
date are unchanged; only the marker was added.

## 3. `docs/sidequests.md` — left exactly as they were

| Line | Text | Why |
|---|---|---|
| 17, 225, 269, 271 | `.backups\jars-manuais\` | That folder did not move in the restructure; the path is still current. |
| 249 | `tools\gerar-datapack-olho.py`, and the old `.backups\gerar-trancas.py` | Already names the current script and marks `gerar-trancas.py` as the old single-use one, which really is still in `.backups/`. |
| 254-258 ("Trap found") | `E:\Workspace\Projects\ModpackBombom\bombom-0.0.2`, `when the pack was not yet \`pack/\`` | A dated finding about a script that points at the *old old* layout; already unambiguous history. |
| 3 | `bombom-0.0.3` (pack *version*, not a folder) | Version string, not a path. |

## 4. `docs/phase1-sidequests.md` — historical mentions kept

This file is a record of a session ("Run on 2026-12-09"), so nothing in it is an
instruction to follow now: every path below is history, kept with a marker.

- **Line 10** — the table header used to say `File (inside 'bombom-0.0.3\')`. It now
  says `File (inside 'bombom-0.0.3\', the layout before the restructure; paths below
  are relative to it)`, with the quotes instead of backticks only in this report.
- **Line 101** — `bombom-0.0.3\manifest.json` kept, with
  `(the old layout; now 'pack\manifest.json')` added after it.
- **Lines 104-106** — the four `.backups\...py` paths kept as they were, with
  `— the '.backups\' layout of the time (all but 'gerar-trancas.py' are now in 'tools\') —`
  inserted between the list and the modification dates.

Notes:

- The table at line 10 lists the files created on 2026-12-09 with their sizes and
  SHA1; those rows (`overrides\mods\...`, `overrides\config\...`) are relative to
  the root in the header, so nothing inside the table had to change once the
  header says which layout it was.
- `docs/phase1-sidequests.md` has no forward-looking path: its "What was not
  touched" section and its closing "left to the orchestrator, after the review"
  are both past tense.

## 5. Proof

```
git grep -n -E 'bombom-0\.0\.3\\|\.backups\\gerar-|\.backups\\sincronizar-|\.backups\\gerar-datapack' \
  -- docs/sidequests.md docs/phase1-sidequests.md
```

Six lines come back, and each one says on the line itself that the path is the
old layout or an old script: `phase1-sidequests.md` 10, 101, 104, 105 (labelled
"the layout before the restructure" / "the old layout" / "the `.backups\` layout
of the time"), and `sidequests.md` 249 ("the old `.backups\gerar-trancas.py`")
and 293 ("the old layout; the script is now `tools\...`").

Also checked, and left alone as out of scope for this task: `docs/pack-26.md`
line 98 still says `bombom-0.0.3\manifest.json`. It records the state of the
abandoned 26.1 measurement, so it is history too, but it is not one of the two
files this task covers.

## 6. Unsure about

- Lines 18, 49, 160 and 194 of `docs/sidequests.md` were bare `overrides\...`
  paths rather than the four listed forms. I gave them the `pack\` prefix because
  they describe where files are now, which is the same fix the task describes;
  a stricter reading would have left them untouched.
- §4's heading kept its wording and only the root path changed, so the section
  title still reads "Files to create / modify in `pack\overrides\`".
