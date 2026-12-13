# Sidequests: Bountiful and Realm RPG: Quests & Rewards

Plan for the pack `bombom-0.0.3` (Minecraft 1.20.1, Forge 47.4.28, Java 17).
Written on 2026-12-09 from the real state of the pack, from the instance's jars and from the
CurseForge API. **Nothing was changed in the pack nor in the instance**: this document
is only the plan.

The continuation of this plan (the side_6 reward decision, the bounty-board link
by stat and the stale 0.0.2 script flag) lives in `docs/phase2-sidequests.md`.

## Summary in three lines

- **Bountiful is already in the pack and running.** It is in the `manifest.json`
  (`projectID 309516`, `fileID 5937417`, `required: true`), the jar
  `Bountiful-6.0.4+1.20.1-forge.jar` is in the instance and the `latest.log` shows the
  mod registering the contract boards in the villages. There is nothing to install.
  All that is missing is configuring/integrating it.
- **Realm RPG: Quests & Rewards is not in the pack nor in the instance**, but the jar
  `realmrpg_quests-0.1.1-forge-1.20.1.jar` (958 KB, `fileID 5388398`) is in
  `.backups\jars-manuais\`, which is the most recent file that exists for 1.20.1
  Forge. The mod config (`pack\overrides\config\realmrpg\quests\`) already travels in the pack.
- **The owner does not need to download anything from CurseForge.** See section 5.

## 1. What each mod does

### Bountiful — 6.0.4+1.20.1 (Ejektaflex, `projectID 309516`)

Contract boards ("bounty boards") in villages. Each board has a **decree**
that decides what it offers:

- **Objectives** (`bounty_pools/*_objs.json`): deliver X of an item, in a
  range of amounts. Each entry has `type`, `content` (item id),
  `amount {min,max}` and `unitWorth` (how much it is worth in "value" to calculate the
  reward).
- **Rewards** (`bounty_pools/*_rews.json`): items with weights, rarity
  (`COMMON`…`EPIC`) and the same `unitWorth`.
- **Decrees** (`bounty_decrees/<profession>.json`): they only list the names of pools per
  profession — `farmer`, `fisherman`, `toolsmith`, `librarian`, `cleric`,
  `armorer`, `butcher`, `fletcher`, `leatherer`, `shepherd`, `mapper`,
  `inventor`, plus the "generic" pools `_all_objs`, `_all_rews`,
  `_metal_objs`, `_gardening_rews`, `_equip_rews`.
- Content registered in the jar: block **`bountiful:bountyboard`**, items
  **`bountiful:bounty`** (the contract the player takes) and **`bountiful:decree`**
  (applies a decree to a board).
- The boards come into the villages through a jigsaw piece
  (`data/bountiful/structures/village/common/bounty_gazebo.nbt`), registered for
  plains, savanna, snowy, taiga and desert — the log confirms the five.
- **Everything is data-driven and reloadable.** The mod reads pools and decrees from
  `data/bountiful/...` (datapacks) **and** from `config/bountiful/bounty_pools` and
  `config/bountiful/bounty_decrees`, as the log itself says:
  `Trying to load unloaded files from: config\bountiful\bounty_pools`.
- Existing config: `pack\overrides\config\bountiful\bountiful.json` with
  `boardUpdateFrequency: 45`, `boardGenFrequency: 2`,
  `shouldBountiesHaveTimersAndExpire: true`, `maxNumRewards: 2`,
  `objectiveModifier: 0`, `showCompletionToast: true` and `dataPackExclusions`
  (which already excludes `bounty_pools/bountiful/example_pool`,
  `bounty_pools/*/another_example` and `bounty_decrees/other/*`).

### Realm RPG: Quests & Rewards — 0.1.1-forge-1.20.1 (NoCube, `projectID 1021783`)

Repeatable MMORPG-style quest system, made in MCreator:

- New structures in the Overworld with **NPCs** (angler, cook, monster hunter)
  inside; talking to the NPC gives a procedurally generated quest.
- **Quest journal** (key `J`) and **tracking overlay** (key `K`);
  item `realmrpg_quests:quest_book`.
- One quest at a time; it is refused in the journal; the NPC does not repeat the same quest
  in a row; competitive quests in multiplayer (whoever delivers first takes it).
- **Data-driven content**: the definition of the quests is in
  `config/realmrpg/quests/<npc>.json`, with 15 pairs of blocks `_c1..` (common) and
  `_r1..` (rare). Types used in the current file: `deliver`, `kill`, `catch`,
  `tillage`, `craft`, `crit`. Each block points to
  `questTarget = realmrpg_quests:quests/<npc>/<nome>` (a **tag** of items or of
  entities) and `questReward = realmrpg_quests:rewards/<...>` (a **loot
  table**), which means that **both the targets and the rewards can be
  replaced by datapack**, without touching the jar (All Rights Reserved licence).
- Its own advancements, confirmed inside the jar:
  `realmrpg_quests:root`, `complete_quest`, `complete_10_quests`,
  `complete_100_quests`, `refuse_quest`, and the three of the headless boss.
  They are the natural hook for FTB Quests to check activity **without** duplicated
  rewards.
- Structures: 127 `.nbt` (angler houses, the cook's house, etc.) plus 9 recipes,
  22 loot tables and 57 worldgen JSONs.
- Dependencies declared in the `mods.toml`: `loaderVersion="[47,)"`,
  `minecraft [1.20.1]`, and `geckolib` + `curios_api` (both optional in the toml,
  but CurseForge lists them as required). **Both are already in the instance**
  (`geckolib-forge-1.20.1-4.8.4.jar`, `curios-forge-5.14.1+1.20.1.jar`).

## 2. Compatibility with 1.20.1 / Forge 47.4.28

| Check | Bountiful 6.0.4 | Realm RPG 0.1.1 |
|---|---|---|
| File versions on CurseForge | only 1.20.1 Forge | only 1.20.1 Forge |
| Last file for 1.20.1 | **6.0.4 (5937417), 2024-11-25** — it is the one we have | **0.1.1 (5388398), 2024-05-31** — it is the one we have |
| Dependencies | `kotlinforforge 4.12.0` ✓ in the instance, `Kambrik 6.1.1` ✓ in the instance | GeckoLib ✓, Curios ✓ |
| Has it already loaded in this pack | **yes**, proven in the `latest.log` (2026-12-09) | it has never loaded here |
| Known conflict risk | none; it only manages its own village pieces | adds structures and worldgen to the Overworld (it lives with Terralith/lithostitched; expect jigsaw warnings, not errors) |

Compatibility notes that are worth it for the pack:

- Bountiful has **no** integration with FTB Quests at all, and Realm RPG
  neither. There is no "bounty" nor "npc" task in FTB Quests — the link is made
  through the items and the advancements of the two mods (section 3).
- Task types really available in the installed FTB Quests
  (`ftb-quests-forge-2001.4.22.jar`), read from the jar:
  `item`, `fluid`, `forge_energy`, `xp`, `checkmark`, `advancement`, `biome`,
  `dimension`, `kill`, `stat`, `observation`, `stage`, `custom`, `location`,
  `structure`. There **is no** `structure` for jigsaw templates — the
  `StructureTask` looks for structures of the `worldgen/structure` registry, and neither the
  Bountiful board nor the Realm RPG houses are there (they are jigsaw pieces).
  That is why the plan uses item/advancement/checkmark, which are detectable.
- Is Realm RPG going to add **one more** loot table with the eye of ender? **No.**
  The whole jar was swept on 2026-12-09: of the 22 loot tables (including those of
  `loot_tables/rewards/`), **none** mentions `ender_eye`. The gate of
  `bombom-gates` is not affected and `tools\gerar-datapack-olho.py` stays as
  it is.

## 3. Integration plan

Philosophy: **FTB Quests is the index, the two mods are the content.** FTB
Quests does not start controlling Realm RPG quests (it cannot) nor Bountiful
bounties (it cannot). It serves to (a) present the two activities, (b)
mark progress with what is detectable, (c) give pack rewards without duplicating
the mods' ones, and (d) never block the progression of the tiers.

### Phase 1 — Linking the two mods to the progression with a new FTB Quests chapter

Chapter: `sidequests.snbt`, `order_index: 5` (after the five tiers),
`id: "C1D2E3F405162738"`, `title: "Sidequests - Contratos e Encontros"`,
`icon: "minecraft:writable_book"`. With no dependencies coming from tiers 1-5, and
no tier depends on it: it is optional by construction.

Two columns inside the chapter:

**Column A — Contracts (Bountiful), x = 0**

| Quest id | Title (pt-BR, translated) | Task | Reward |
|---|---|---|---|
| `5D0E1F2A3B4C5D60` | The contract board | `checkmark` (the player looks for a village and confirms) | 8 emeralds + `bountiful:decree` |
| `5D0E1F2A3B4C5D61` | First contract | `item` `bountiful:bounty` ×1, `consume_items: false` | 1 loot chest of the pack (`minecraft:loot_table` does not exist as a reward: use items) |
| `5D0E1F2A3B4C5D62` | Contracts for real | `stat` — `minecraft:custom` / `minecraft:talked_to_villager` or a count of contracts delivered, to validate in game | XP 200 |

**Column B — Encounters (Realm RPG), x = 6**

| Quest id | Title (pt-BR, translated) | Task | Reward |
|---|---|---|---|
| `6E1F2A3B4C5D6E70` | An NPC around the world | `item` `realmrpg_quests:quest_book` ×1 | XP 100 |
| `6E1F2A3B4C5D6E71` | First quest completed | `advancement` `realmrpg_quests:complete_quest` | 16 emeralds |
| `6E1F2A3B4C5D6E72` | Ten quests | `advancement` `realmrpg_quests:complete_10_quests` | rare item of the pack (to be decided by the owner) |
| `6E1F2A3B4C5D6E73` | One hundred quests | `advancement` `realmrpg_quests:complete_100_quests` | XP 1000 |

All the tasks above were chosen because they do exist in fact: the three
advancement ids were read from the Realm RPG jar, and the items `bountiful:bounty`,
`bountiful:decree`, `bountiful:bountyboard`, `realmrpg_quests:quest_book` are
registered in the respective `BountifulContent.class` and in the jars' tags.

This phase has no risk: it is only FTB Quests SNBT files.

### Phase 2 — Bounties with the pack's face (own datapack)

Create a new datapack, beside `bombom-gates`, loaded by Paxi:

`pack/overrides/config/paxi/datapacks/bombom-sidequests/`

```
pack.mcmeta                        (pack_format 15, "ModpackBombom: sidequests")
data/bombom/bounty_pools/pack_objs.json
data/bombom/bounty_pools/pack_rews.json
data/bombom/bounty_decrees/pack.json
data/bombom/loot_tables/sidequests/*.json      (FTB Quests rewards, if loot is wanted instead of fixed items)
data/realmrpg_quests/tags/items/quests/...     (only if the Realm RPG targets need to be widened)
```

Planned content:

- `pack_objs.json`: objectives with items that the pack already produces and that today
  interest nobody — Aquaculture fish, Farmer's Delight dishes,
  Aether/Cataclysm ingots, BetterEnd materials, Create ores.
  Low `unitWorth` for the common ones, high for the high tier ones.
- `pack_rews.json`: rewards in emeralds + items of the pack (not in items of
  Realm RPG, so that the two systems do not contaminate each other).
- `pack.json`: decree that lists `pack_objs` in `objectives` and `pack_rews` +
  `_all_rews` in `rewards`. Do **not** use the `other/` folder, which the
  `dataPackExclusions` of `bountiful.json` already tells it to ignore; `bombom/` passes.
- As the datapack comes in through Paxi, it is changed with `/reload` and does not force a restart
  of the game (unlike the configs of Advancement Portals).

Risk to validate in game: the new decree has to show up as an item applicable to a
board. If the mod only accepts decrees from its own pools, we fall back to plan B (Phase 2b):
change `dataPackExclusions` to `[]` in `bountiful.json` and put the pools in
`config/bountiful/bounty_pools/bountiful/` as our own files.

### Phase 3 — Tuning the Realm RPG quests to the pack (optional, more invasive)

Only after the mod runs and is played:

- In the three files `pack\overrides\config\realmrpg\quests\{angler,cook,monster_hunter}.json`,
  swap `questReward_c*`/`questReward_r*` from
  `realmrpg_quests:rewards/...` to `bombom:rewards/...` (our loot tables, in the
  datapack of Phase 2). Control over the rewards is gained without touching the jar nor
  the mod files.
- Widen the targets (tags `realmrpg_quests:quests/<npc>/<nome>`) with items of the pack,
  by tag override in the datapack. Example already made by the mod itself: the tag
  `angler/baits` includes `aquaculture:minnow` and `aquaculture:worm` — that is, the
  author already thought of packs with Aquaculture.
- Touch `timeBeforeNextQuest` (100), `commonQuestCount`/`rareQuestCount` and
  `questExp_*` so that the effort matches that of the tiers.

**Do not do** in this phase: create new NPCs. That would require new
items/structures (impossible without the mod's source code, which is MCreator and All Rights
Reserved).

### What is left out, on purpose

- No tier 1-5 starts depending on the sidequests, and no sidequest gives
  tier progress, eye of ender or gate item. The progression of the pack stays
  as it is (`docs/progression.md`).
- `config/bountiful/bountiful.json` keeps the author's values in Phase 1. It is only
  touched in `boardUpdateFrequency`/`shouldBountiesHaveTimersAndExpire` if the owner
  finds the contracts slow or stressful.

## 4. Files to create / modify in `pack\overrides\`

### Create

| File | Phase | Note |
|---|---|---|
| `mods\realmrpg_quests-0.1.1-forge-1.20.1.jar` | 1 | copy of `.backups\jars-manuais\`; same treatment as Advancement Portals and the Aether |
| `config\ftbquests\chapters\sidequests.snbt` | 1 | new chapter, `order_index: 5` |
| `config\ftbquests\quests\side_1.snbt` … `side_7.snbt` | 1 | one quest per file, as in the tiers |
| `config\paxi\datapacks\bombom-sidequests\pack.mcmeta` | 2 ✅ created | `pack_format: 15` |
| `config\paxi\datapacks\bombom-sidequests\data\bombom\bounty_pools\pack_objs.json` | 2 ✅ created | objectives |
| `config\paxi\datapacks\bombom-sidequests\data\bombom\bounty_pools\pack_rews.json` | 2 ✅ created | rewards |
| `config\paxi\datapacks\bombom-sidequests\data\bombom\bounty_decrees\pack.json` | 2 ✅ created | decree |
| `config\paxi\datapacks\bombom-sidequests\data\bombom\loot_tables\sidequests\*.json` | 2/3 | rewards (left for Phase 3, if loot is wanted instead of fixed items) |

### Modify

| File | Phase | What changes |
|---|---|---|
| `config\ftbquests\lang\pt_br.snbt` | 1 | add `chapter.C1D2E3F405162738.title`, `quest.<id>.title`, `.quest_subtitle`, `.quest_desc` of the 7 quests |
| `config\bountiful\bountiful.json` | 2b | only if Phase 2 fails: `dataPackExclusions: []` |
| `config\realmrpg\quests\angler.json` | 3 | `questReward_*` → `bombom:rewards/...` |
| `config\realmrpg\quests\cook.json` | 3 | idem |
| `config\realmrpg\quests\monster_hunter.json` | 3 | idem |

### Do not touch

- `pack\manifest.json` — Bountiful is already there; Realm RPG comes in as a
  local jar, like Advancement Portals and the Aether.
- `config\paxi\datapacks\bombom-gates\` and the scripts that generate it
  (`tools\gerar-datapack-olho.py`, and the old `.backups\gerar-trancas.py`).
- `config\advancement_portals-common.toml` and the advancements
  `modpackbombom:tier*`.
- `pack\overrides\config\` of other mods, `options.txt`, `modlist.html`.

⚠ **Trap found:** `gerar-trancas.py` still points to the old layout
(`E:\Workspace\Projects\ModpackBombom\bombom-0.0.2`, when the pack was not yet
`pack/`). That script is single-use and lives in `.backups/`, outside the git; if
someone runs it again, it writes to the wrong folder and the eye datapack ends up
out of date. The version in use, `tools\gerar-datapack-olho.py`, already resolves the
repo root from its own location. Whoever works on the datapack uses the one in
`tools/`.

## 5. Manual downloads for the owner

**None.** The real state:

| Mod | What exists today | Left to do |
|---|---|---|
| Bountiful 6.0.4 | in the `manifest.json` (`309516`/`5937417`), jar in the instance, mod running in game | nothing |
| Realm RPG: Quests & Rewards 0.1.1 | only the jar in `.backups\jars-manuais\realmrpg_quests-0.1.1-forge-1.20.1.jar` (958 KB) | copy the jar to `pack\overrides\mods\` and mirror it in the instance |

If the file in `.backups\jars-manuais\` is lost, the owner downloads **this**
one and no other (file page, choose 1.20.1 / Forge):

- Realm RPG: Quests & Rewards — `realmrpg_quests-0.1.1-forge-1.20.1.jar`
  (`fileID 5388398`)
  <https://www.curseforge.com/minecraft/mc-mods/realm-rpg-quests-rewards/files/5388398>
  → save in `pack\overrides\mods\`
- Bountiful (only if the instance is rebuilt from zero):
  `Bountiful-6.0.4+1.20.1-forge.jar` (`fileID 5937417`)
  <https://www.curseforge.com/minecraft/mc-mods/bountiful/files/5937417>
  → the launcher installs it by itself, because it is in the manifest. If it fails, save it in
  `pack\overrides\mods\`.

Automatic download through the API stays blocked (All Rights Reserved on both,
"third-party distribution disabled"), which is why OffPrism is not going to fetch them. It is
exactly the same case as the 6 mods already solved by a local jar.

## 6. Next steps, in order

1. ~~Sweep the Realm RPG jar looking for eye of ender~~ — **done on
   2026-12-09**: none of the 22 loot tables gives `minecraft:ender_eye`. The gate of
   `bombom-gates` is not touched and there is nothing to add to
   `.backups\gerar-datapack-olho.py` (the old layout; the script is now
   `tools\gerar-datapack-olho.py`).
2. **Copy the jar to `pack\overrides\mods\`** and run
   `python tools\gerar-zip.py`. The `CHANGELOG.md` gains a paragraph in 0.0.3 to
   justify the local jar (rule of `AGENTS.md`).
3. **Mirror it in the instance**: `python tools\sincronizar-instancia.py` has to
   say `EM SINCRONIA`, and then `--aplicar` if it is needed.
4. **Start the game and prove it**: the `latest.log` has to list
   `realmrpg_quests 0.1.1` in the mod list, there cannot be any
   `Missing or unsupported mandatory dependencies`, and creative has to show
   the items `realmrpg_quests:quest_book` in JEI. In a village, confirm the Bountiful
   board (already proven) and, in a new world, look for an NPC house of the
   Realm RPG.
5. **Phase 1 of FTB Quests** (chapter + 7 quests + lang pt-br), `/reload` is not
   enough for the FTB Quests configs: validate inside the game with FTB Quests' `J`
   open, and confirm that the 7 quests show up and that the chapter does not
   block anything.
6. **Phase 2** (datapack of bounties of the pack): apply, `/reload` and check in the
   log `Trying to load unloaded files from: config\bountiful\bounty_pools` without
   parse errors beside it; take a contract from a board and confirm that the new
   objectives show up.
7. **Phase 3** only if the owner wants tuned rewards; it is config, and the file
   to touch is the mod's own, therefore it goes into the changelog.
8. **Close it**: `python tools\gerar-zip.py`, `CHANGELOG.md`, vault note
   `02 Projetos\ModpackBombom.md`, and Orca item 238 goes from *planned* to
   *done* (or stays *planned* with Phase 2/3 pending).
