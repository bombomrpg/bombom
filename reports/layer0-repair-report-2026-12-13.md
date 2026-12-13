# Layer 0 repair report - 2026-12-13

Task: Layer 0 of the Bombom improvement plan (owner-approved scope: "Layer 0
only"). Plan of reference: `bombom-improvement-plan-2026-12-13.md`, section
Layer 0. Where plan and task spec differed, the task spec was treated as
binding, per the coordinator.

Work was done in `E:\Workspace\Projects\ModpackBombom`, pack folder
`bombom-0.0.3`, with the `.backups\` scripts, exactly as briefed. The same
changed files travel to the git repo (`bombomrpg/bombom`, branch
`chore/layer0-repairs`, PR against `main`) so the other machine gets them
through GitHub.

## What changed

### 0.1 Generator idempotency (`.backups\gerar-laterais.py`)

Both defects from the plan are fixed:

- **Random ids every run.** The script now loads `ids-laterais.json` at start
  (from the script's own folder, falling back to `BASE\.backups\`) and reuses
  the stored id for every chapter, quest, task and reward key already present.
  It mints a new id only for a key that is absent. A uniqueness check runs
  over every emitted id and aborts on any duplicate.
- **`write_lang` appended on every run.** It now builds each block
  (chapters, quests, tasks), keeps only the keys missing from the file, and
  appends nothing at all when every key is already present. A rerun leaves
  both lang files byte-identical.

Proof below ("Idempotency proof"). No id currently on disk changed: the JSON
diff against the pre-work copy shows zero changed values in `chapters`,
`quests`, `tasks` and `rewards`, only the five new `tier2_*` keys added.

### 0.2 The five missing Nether quests

`chapters/tier2_nether.snbt` already declared quests `8000000000000001`..
`8000000000000005` with no files behind them, and `tier3_1` depends on
`...05`. The five quests now exist as `quests\tier2_1.snbt` .. `tier2_5.snbt`,
emitted by the generator (a new `NETHER_QUESTS` table with fixed ids), not
hand-written. Task and reward ids are fixed derivatives
(`8000000000000101..05` tasks, `80000000000002xx`/`...03xx` rewards), so a
regenerate reproduces them exactly.

| Quest | Task (vanilla only) | Rewards |
|---|---|---|
| tier2_1 `8000000000000001` | dimension `minecraft:the_nether` | iron_ingot x2, 150 xp |
| tier2_2 `8000000000000002` | item `minecraft:netherite_scrap` x1, consume off | 300 xp |
| tier2_3 `8000000000000003` | item `minecraft:netherite_scrap` x4, consume off | 400 xp |
| tier2_4 `8000000000000004` | item `minecraft:netherite_scrap` x4, consume off | 250 xp |
| tier2_5 `8000000000000005` | kill `minecraft:wither` x1 | nether_star x1, command `/advancement grant @p modpackbombom:tier3_twilight` |

Dependencies follow the chapter declarations: 1 depends on `6C7D8E9FA0B1C2D3`
(tier1_12, the tier 1 seal), then 2..5 in a chain. The inline PT text of each
quest file reuses the exact strings already in `lang\pt_br.snbt`; no new
title text was authored, and the lang files were not touched (their keys
already existed, 15 per language).

Id verification: `minecraft:the_nether`, `minecraft:netherite_scrap`,
`minecraft:wither`, `minecraft:nether_star`, `minecraft:iron_ingot` are
vanilla 1.20.1 ids (pack is MC 1.20.1). The task types used (dimension, item
with `consume_items`, kill) are the same types already in the pack
(`opt_3..7` dimension tasks, `post_3` kill task). The advancement
`modpackbombom:tier3_twilight` is defined in
`config\paxi\datapacks\bombom-gates\data\modpackbombom\advancements\tier3_twilight.json`
and is the gate Advancement Portals uses for `twilightforest:twilight_forest`;
the command-reward pattern copies `tier1_12` (`modpackbombom:tier2_nether`).

**Flagged consequence, for the owner to decide later:** the pre-authored lang
titles of quests 2, 3 and 4 are boss-themed ("Ignis, the Nether boss",
"Netherite Monstrosity", "Wither / Defeat the Wither") while the binding
spec's vanilla-only fallback gives them scrap-collection tasks. The plan's own
fallback rationale ("keep the reward, task becomes earned netherite, still
thematic") covers this, but on screen quests 2-4 will show fight titles over
collection tasks. Fixing titles is Layer 4, out of scope here. Also, the five
new task objects have no lang titles, matching the pack's existing tier-quest
convention (the plan counts those in Layer 4's "task objects lack a title").

### 0.3 The two flat boards, opened

Chosen graphs (dependency links live in the generator's quest table, so a
regenerate reproduces them):

**opt_bosses** - one root, six short chains:

```
opt_1 (Naga, gateway)
  opt_2 (Sand Warrior)                          <- opt_1
  opt_3 (Leviathan) <- opt_4 <- opt_5 <- opt_6 <- opt_7   (Nether Cataclysm)
  opt_8 (Scylla)    <- opt_9 <- opt_10 <- opt_11          (Cataclysm extras)
  opt_12 (Atlatitan)<- opt_13 <- opt_14                   (Alex's Caves)
  opt_15 (Maze Mother) <- opt_16                          (Aquamirae)
  opt_17 (Pirate Captain)                                 (Bosses' Rise)
```

17 roots became 1 root and 6 branches. Each branch groups one mod's bosses in
the table's existing order, so nothing new was invented: only the links were
added.

**craft_trades** - one linear chain in trade-progression order:

```
craft_1 (first ore) <- craft_2 (first craft) <- craft_3 (farming)
  <- craft_4 (cooking) <- craft_5 (enchanting) <- craft_6 (structures)
```

6 roots became 1 root. `post_game` was left alone: its three quests already
depend on the tier 5 seal `B000000000000004`.

Cross-check: chapter stub dependencies and quest file dependencies agree on
all 67 quests (scripted comparison, 0 divergences).

### 0.4 The four "empty" sidequests: verified, report and skip

The premise no longer holds. Checked in **both** trees (`bombom-0.0.3`, the
pack tree, and `bombom\pack`, the repo tree); content is identical between
them (only line endings differ). Each of the four has exactly one task and
one reward:

| Quest | Task | Reward |
|---|---|---|
| side_4 | item `realmrpg_quests:quest_book` x1 (consume off) | xp 100 |
| side_5 | advancement `realmrpg_quests:complete_quest` | item `minecraft:emerald` x16 |
| side_6 | advancement `realmrpg_quests:complete_10_quests` | item `cataclysm:ancient_metal_ingot` x2 |
| side_7 | advancement `realmrpg_quests:complete_100_quests` | xp 1000 |

Per the spec ("if that is no longer true, report and skip") and the
coordinator's confirmation, nothing was changed. Note that `side_7` already
pays 1000 xp, which contradicts the plan's claim that it "pays nothing";
disk wins.

### 0.5 Verification gate (`.backups\verificar-quests.py`)

New script, runs with no arguments from the project root, resolves the pack
from its own location (works in both the old layout and the repo's `pack\`
layout), prints PASS/FAIL per check, exits 0 only when nothing fails:

1. every quest id declared in `chapters\*.snbt` has a file in `quests\`
2. every dependency id (chapter stubs and quest files) resolves to an
   existing quest
3. every quest file parseable: top-level id is 16 hex chars, braces balance,
   no duplicate object id anywhere
4. every `quest.<id>.title` and `quest.<id>.quest_desc` key in `en_us.snbt`
   exists in `pt_br.snbt` and vice versa (this pack's description key is
   `quest_desc`)
5. reward item ids against a local item list, if one exists; none was found,
   so it prints SKIP with the searched paths

Result: 5 checks, 0 failures, exit 0 (full output below).

### Proofs, in the briefed order

1. 0.1 first, proven by the two-run hash comparison (below).
2. 0.2, 0.3, 0.4 through the generator.
3. Final two-run idempotency check with the new content in place.
4. `python .backups\verificar-quests.py` - 0 failures.
5. `python .backups\sincronizar-instancia.py` - `FORA DE SINCRONIA: 28
   ficheiro(s) em falta`, then `--aplicar` copied 28 files (0 downloaded,
   since the manifest did not change), and the verification run prints
   `EM SINCRONIA`.
6. `python .backups\gerar-zip.py` - one zip left at the project root.

## Idempotency proof (sha256)

Method: `sha256sum` of every file under
`bombom-0.0.3\overrides\config\ftbquests`, sorted by path, before and after a
generator run. The aggregate hash below is the sha256 of that sorted
per-file manifest; identical manifests mean every file is byte-identical.

- Baseline before any work: 73 files, manifest saved at
  `.backups\layer0-antes-2026-12-13\sha256-antes.txt`.
- Run 1 (applies 0.2 + 0.3): tree went from 73 to 78 files. Changed against
  baseline: `chapters\opt_bosses.snbt`, `chapters\craft_trades.snbt`, the 16
  `opt_2..opt_17` and 5 `craft_2..craft_6` quest files (dependency lines),
  plus the 5 new `tier2_*.snbt`. **Every other file byte-identical**,
  including both lang files.
- Run 2 (idempotency): 78 files, **byte-identical** to run 1.
  - manifest before run 2: `85ca52a2559e104a268b4e2e1b79c4085ae94f88cf19e719791a9aa64aa1a677`
  - manifest after run 2:  `85ca52a2559e104a268b4e2e1b79c4085ae94f88cf19e719791a9aa64aa1a677`

Both per-file manifests are kept at
`.backups\layer0-antes-2026-12-13\sha256-run2-antes.txt` and
`...-depois.txt`.

## Lang files, key counts before and after

| File | Before | After |
|---|---|---|
| `lang\en_us.snbt` | 259 keys | 259 keys |
| `lang\pt_br.snbt` | 259 keys | 259 keys |

Counts are `chapter.*`, `quest.*` and `task.*` key lines. Unchanged because
the Nether lang keys already existed in both files and the laterais keys were
already present from the 2026-12-12 run; the fixed `write_lang` now guarantees
they can never duplicate. Key parity between the two languages: 134 quest
title/description keys on each side, verified by the gate.

## Console output of the three scripts

`python .backups\verificar-quests.py` (exit 0):

```
PASS 1 capitulos->ficheiros (67 declarados, 67 ficheiros)
PASS 2 dependencias (55 distintas)
PASS 3 snbt parseavel (67 ficheiros)
PASS 4 lingua em<->pt (134 chaves en, 134 chaves pt)
SKIP 5 itens de recompensa (24 itens distintos) - nenhuma lista local de itens (procurados: docs/itens.md, docs/items.md, .backups/itens.txt, .backups/items.txt, .backups/itens.json, .backups/items.json)
---
5 verificacoes, 0 falhas
```

`python .backups\sincronizar-instancia.py` after `--aplicar` (exit 0):

```
pack: bombom-0.0.3 | manifest: 264 ficheiros | instancia: E:\Jogos\OffPrism\data\instances\bombom-0.0.3\minecraft
modo: verificar
      (48 ficheiros reescritos pelo jogo, ignorados)
  config         pack=1278  instancia=1318  falta=0   difere=0   sobra=40 (sobra = gerado pelo jogo)
      (1 ficheiros reescritos pelo jogo, ignorados)
  mods           pack=7     instancia=232   falta=0   difere=0   sobra=225 (sobra = gerado pelo jogo)
  resourcepacks  pack=2     instancia=29    falta=0   difere=0   sobra=27 (sobra = gerado pelo jogo)
  shaderpacks    pack=4     instancia=10    falta=0   difere=0   sobra=6 (sobra = gerado pelo jogo)
  manifest       declarados=264 | em falta na instancia=0

EM SINCRONIA: nada falta na instancia.
```

The `--aplicar` run before it ended with: `depois de aplicar: 28 copiados,
0 descarregados, faltam 0`. Both sides were compared by content, not only by
existence (the script's own verdict logic).

`python .backups\gerar-zip.py` (exit 0):

```
zip escrito: E:\Workspace\Projects\ModpackBombom\bombom-0.0.3.zip
  301517.2 KB | 1292 ficheiros em overrides mais o manifest
  substituiu um zip de 301517.2 KB
zips antigos apagados: nenhum
zips na raiz agora: bombom-0.0.3.zip
```

Exactly one zip remains at the project root (`bombom-0.0.3.zip`).

## Save safety (0.6)

No existing quest id, task id or reward id was changed; the id book diff
proves it (zero changed values, five additions). Existing saves keep all
progress and no completed quest is lost. But FTB Quests stores completion per
task: the five Nether quests did not exist before, and Tier 3 was unreachable
because `tier3_1` depended on the missing `8000000000000005`. **A fresh world
is needed to see the fixed progression**: a save made before this repair has
Tier 2's chapter state cached without these quests, and the tier 3 gate only
opens on a world that plays the Nether act with the five quests in place.
This note belongs in the changelog of the next published version.

## What I could not verify

- **The in-game load test (plan 0.5) did not run.** It needs the owner's
  machine and a dev world: 9 chapters + the new quests loading with no red
  quest, and `tier3_1` unlocking after `8000000000000005`. The scripted
  checks all pass; the ids are vanilla or verified against pack files, but
  only the game proves the quests load.
- **The zip was not imported into a launcher** after regeneration; the
  current OffPrism instance is synced by file copy (EM SINCRONIA) and was
  already running from the previous import.
- The repo-side commit was validated by re-running the generator and the
  verifier inside the repo worktree (both clean/PASS), but the repo's
  `tools\sincronizar-instancia.py` was **not** run: it needs
  `.backups\cf-deps.json`, a cache that lives outside git on this machine,
  and instance sync was already proven from the pack folder as briefed.

## File locations (pack tree, repo tree, or both)

| File | Pack tree (`bombom-0.0.3`) | Repo tree (`bombom\pack`) |
|---|---|---|
| `chapters\opt_bosses.snbt`, `craft_trades.snbt` | changed | carried (first time in repo) |
| `chapters\post_game.snbt` | unchanged | carried (first time in repo) |
| `quests\opt_1..17, craft_1..6, post_1..3` (26) | 21 changed (deps), 5 unchanged | carried (first time in repo) |
| `quests\tier2_1..5.snbt` | new | carried (new) |
| `lang\en_us.snbt` | unchanged | carried (first time in repo) |
| `lang\pt_br.snbt` | unchanged | carried (updated with laterais+nether keys) |
| `ids-laterais.json` | updated (nether section) | carried, as `tools\ids-laterais.json` |
| `gerar-laterais.py` | fixed (idempotency, nether, deps) | carried, as `tools\gerar-laterais.py` |
| `verificar-quests.py` | new | carried, as `tools\verificar-quests.py` |

Backups taken before any replace, in `.backups\layer0-antes-2026-12-13\`:
`gerar-laterais.py`, `ids-laterais.json`, both lang files, both changed
chapters, and the baseline hash manifest. Proof outputs are in
`.backups\layer0-provas-2026-12-13\`.
