# Phase 1 of the sidequests: report

Run on 2026-12-09 over the pack `bombom-0.0.3` (Minecraft 1.20.1, Forge
47.4.28). Phase 1 of the plan in `docs/sidequests.md`: wiring Bountiful and Realm
RPG to FTB Quests with a new chapter and seven quests. Nothing was run in game,
no world was opened and nothing was synced with the instance.

## Files created

| File (inside `bombom-0.0.3\`, the layout before the restructure; paths below are relative to it) | Bytes | What it is |
|---|---|---|
| `overrides\mods\realmrpg_quests-0.1.1-forge-1.20.1.jar` | 981 055 | copy of `.backups\jars-manuais\`, same SHA1 (`72aee7d0…`) |
| `overrides\config\ftbquests\chapters\sidequests.snbt` | 1 143 | new chapter |
| `overrides\config\ftbquests\quests\side_1.snbt` | 744 | quest 1 |
| `overrides\config\ftbquests\quests\side_2.snbt` | 836 | quest 2 |
| `overrides\config\ftbquests\quests\side_3.snbt` | 595 | quest 3 |
| `overrides\config\ftbquests\quests\side_4.snbt` | 580 | quest 4 |
| `overrides\config\ftbquests\quests\side_5.snbt` | 601 | quest 5 |
| `overrides\config\ftbquests\quests\side_6.snbt` | 622 | quest 6 |
| `overrides\config\ftbquests\quests\side_7.snbt` | 546 | quest 7 |

## File modified

| File | What changed |
|---|---|
| `overrides\config\ftbquests\lang\pt_br.snbt` | added the entries of the chapter (`chapter.C1D2E3F405162738.title` and `.chapter_subtitle`), of the 7 quests (`title`, `quest_subtitle`, `quest_desc`) and of the 7 tasks (`task.<id>.title`). The rest of the file did not change: 136 lines before, 148 entries now. |

## Chapter

`sidequests.snbt`, id `C1D2E3F405162738`, title "Sidequests - Contratos e
Encontros", icon `minecraft:writable_book`, `order_index: 5` (right after the five
tiers), `group: ""`, no `dependencies`. Two columns: A (Bountiful) at `x = 0`
and B (Realm RPG) at `x = 6`. The first quest of each column depends on nothing,
so no tier is required and no tier depends on this.

## Contents of the seven quests

Column A, Bountiful, icons `bountiful:*`:

| File | Id | Title (pt-BR, translated) | Task | Reward |
|---|---|---|---|---|
| `side_1` | `5D0E1F2A3B4C5D60` | The contract board | `checkmark` (the player confirms they found the board) | 8 emeralds + 1 `bountiful:decree` |
| `side_2` | `5D0E1F2A3B4C5D61` | First contract | `item` `bountiful:bounty` ×1, `consume_items: false` | 8 `farmersdelight:cooked_bacon` + 2 `farmersdelight:hamburger` + 4 emeralds |
| `side_3` | `5D0E1F2A3B4C5D62` | Contracts for real | `stat` `minecraft:talked_to_villager`, `value: 10` | XP 200 |

Column B, Realm RPG:

| File | Id | Title (pt-BR, translated) | Task | Reward |
|---|---|---|---|---|
| `side_4` | `6E1F2A3B4C5D6E70` | An NPC around the world | `item` `realmrpg_quests:quest_book` ×1, `consume_items: false` | XP 100 |
| `side_5` | `6E1F2A3B4C5D6E71` | First quest completed | `advancement` `realmrpg_quests:complete_quest`, `criterion: ""` | 16 emeralds |
| `side_6` | `6E1F2A3B4C5D6E72` | Ten quests | `advancement` `realmrpg_quests:complete_10_quests` | 2 `cataclysm:ancient_metal_ingot` (**suggestion**, see below) |
| `side_7` | `6E1F2A3B4C5D6E73` | One hundred quests | `advancement` `realmrpg_quests:complete_100_quests` | XP 1000 |

Chain: `side_1 → side_2 → side_3` and `side_4 → side_5 → side_6 → side_7`. No
cross dependencies between the two columns.

Task ids `5D0E1F2A3B4C5E01…E03` and `6E1F2A3B4C5E70…E73`, reward ids
`5D0E1F2A3B4C5F01…F06` and `6E1F2A3B4C5F70…F73`. Checked by script: no 16-digit hex
id repeats outside the expected pairs (the id of the quest in the chapter and
in the quest file).

## Proof made outside the game

- All 43 `.snbt` files of `quests\` and the 6 of `chapters\` pass an SNBT
  parser written for this: duplicate keys, missing `:`, closed lists and
  compounds, no garbage at the end. Output: `failures: 0`.
- The `lang\pt_br.snbt` reads as key/value pairs: 148 entries, no repeated
  keys, and the 7 quests have `title`, `quest_subtitle` and `quest_desc`.
- The fields used in each task were read from the jar `ftb-quests-forge-2001.4.22.jar`
  with `javap`: `CheckmarkTask` has no fields, `ItemTask` uses `item`/`count`/
  `consume_items`, `StatTask` uses `stat`/`value`, `AdvancementTask` uses
  `advancement`/`criterion`, `XPReward` uses `xp`.
- The advancement ids exist in the Realm RPG jar: `complete_quest`,
  `complete_10_quests`, `complete_100_quests`.
- The items exist in the pack's jars: `bountiful:bounty`, `bountiful:decree`,
  `bountiful:bountyboard`, `realmrpg_quests:quest_book`,
  `farmersdelight:cooked_bacon`, `farmersdelight:hamburger`,
  `cataclysm:ancient_metal_ingot`.

## Things for the owner to decide

1. **Reward of `side_6`.** The plan left it open. It stayed
   `cataclysm:ancient_metal_ingot` ×2, which is a genuinely rare material of the pack
   (L_Ender's Cataclysm) and not a progression item. Changing it is one line in
   `side_6.snbt`.
2. **`side_3`.** The plan gave two options for the task. It stayed
   `minecraft:talked_to_villager` with `value: 10` (ten villagers talked to, cumulative
   count). The alternative was to count contracts delivered, but Bountiful does not
   expose a statistic of its own and it would have to go through an advancement of its own.
3. **Text of the chapter.** FTB Quests for 1.20.1 (`2001.4.22`) keeps the text
   inside the SNBT files themselves and does not read `config\ftbquests\lang\*.snbt` — that only
   came in 1.21 (`2100.1.0`, commit `8cd3f90` of FTBTeam). That is why the 7 quests
   have `title`, `subtitle` and `description` written in the file itself, and the
   `lang\pt_br.snbt` stays as a mirror for whoever wants to port the pack. If the owner
   prefers only one of the two sources, it is a matter of deleting one of them; keeping both
   breaks nothing.

## What was not touched

- `bombom-0.0.3\manifest.json` (the old layout; now `pack\manifest.json`) — modification date 2026-12-08 00:32, before
  this session. Realm RPG enters as a local jar, like Advancement Portals and
  Aether, and not as an entry in the manifest.
- `.backups\gerar-datapack-olho.py`, `.backups\gerar-trancas.py`,
  `.backups\sincronizar-instancia.py`, `.backups\gerar-zip.py` — the `.backups\`
  layout of the time (all but `gerar-trancas.py` are now in `tools\`) —
  modification dates 2026-12-07/08, all before this session.
- `config\paxi\datapacks\bombom-gates\`, `config\advancement_portals-common.toml`,
  `options.txt`, `modlist.html`.
- Nothing was copied to the OffPrism instance and no zip was generated: they are left
  to the orchestrator, after the review.
