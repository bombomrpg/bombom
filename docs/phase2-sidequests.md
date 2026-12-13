# Sidequests Phase 2+: the side_6 reward decision and the link plan

Written on 2026-12-13 for Issue #5, from the jars of the launcher instance
(`L_Enders_Cataclysm-3.31.jar`, `Bountiful-6.0.4+1.20.1-forge.jar`) and from the
pack files on `main` (4b60e36). No pack file was changed by this decision and no
game was launched: the reward already sits in `side_6.snbt`, so approving it
means keeping what Phase 1 merged.

## 1. side_6 reward: approved, 2x `cataclysm:ancient_metal_ingot`

`side_6` ("Dez quests", task: advancement `realmrpg_quests:complete_10_quests`)
rewards 2x `cataclysm:ancient_metal_ingot`
(`pack/overrides/config/ftbquests/quests/side_6.snbt`). Decision: **approve,
keep it as is**. No SNBT, no lang, no zip, no instance sync.

Why it fits, all read from the Cataclysm jar:

- **It comes from the Cataclysm desert content.** The ingot appears in
  `data/cataclysm/loot_tables/chests/desert_treasure.json` (the Ancient Remnant
  desert treasure: 10.9% per roll, 2-4 rolls per chest, 2-3 ingots per hit) and
  also in three entity loot tables of the same jar: `wadjet` (2-4 ingots per
  kill, plus a looting bonus), `kobolediator` (1-3 ingots per kill) and
  `koboleton` (1 ingot at 2.5% plus 1% per looting level, killed by a player
  only). It is not a rare drop inside that content; the reward's fit rests on
  the next two bullets, not on scarcity.
- **It completes nothing on its own.** The recipes that use the ingot are
  `ancient_spear` (4 ingots), `bone_reptile_chestplate` (4 ingots +
  `koboleton_bone`) and `bone_reptile_helmet` (2 ingots +
  `kobolediator_skull`). The only recipe 2 ingots can finish is the helmet, and
  it needs the Kobolediator skull, which requires killing that boss.
- **It crosses no gate.** Kobolediator and Ancient Remnant are the optional
  Cataclysm desert bosses, listed in `docs/progression.md` as secondary, "for
  after tier 1" (OPT-6, OPT-7, gated behind having entered the Nether). No
  attribute point, no tier key, no eye of ender travels with this reward.
- **It sits right in the sidequest curve.** side_5 gives 16 emeralds (tier-1
  currency), side_6 gives post-tier-1 optional material, side_7 gives 1000 XP.

Guardrails that come with the approval:

- The amount stays 2. Do not raise it.
- Ancient metal is already in the Bountiful pools of `bombom-sidequests` from
  PR #11: `bombom_rew_ancient_metal_ingot` (EPIC, 1x, unitWorth 1500,
  weightMult 0.1) in `data/bombom/bounty_pools/pack_rews.json` and
  `bombom_obj_ancient_metal_ingot` (EPIC, 1-2x, unitWorth 2500, weightMult
  0.1) in `data/bombom/bounty_pools/pack_objs.json`. Nothing to add there, and
  do not raise the weight either.
- If the owner later wants zero forward leak, the fallback is a flat XP reward
  (300 XP) and this document records it as the alternative considered.

## 2. Phase 2+: linking the bounty board to FTB Quests

FTB Quests 2001.4.22 has no NPC task and no bounty task type
(`docs/sidequests.md`, section 2). The link is made with what is detectable:
item, advancement, checkmark and stat. Phase 1 (merged, PR #3) already used
checkmark (side_1), item (side_2, the bounty paper, and side_4, the Realm RPG
quest book, an item task with `consume_items: false`), stat (side_3, the
villager-talk proxy) and advancement (side_5 to side_7). This plan adds the
`bountiful:*` stat tasks, the hook Phase 1 did not have yet.

### 2.1 New evidence: Bountiful registers its own stats

Read from `Bountiful-6.0.4+1.20.1-forge.jar` (lang file, so the registry names
are `bountiful:*`):

| Stat | Lang name |
|---|---|
| `bountiful:bounties_taken` | Bounties Taken |
| `bountiful:bounties_done` | Bounties Completed (Total) |
| `bountiful:bounties_done_0` | Bounties Completed (Common) |
| `bountiful:bounties_done_1` | Bounties Completed (Uncommon) |
| `bountiful:bounties_done_2` | Bounties Completed (Rare) |
| `bountiful:bounties_done_3` | Bounties Completed (Epic) |

This is a true contract-completion counter, better than the
`minecraft:talked_to_villager` proxy that side_3 uses today. It turns the
"bounty board link" from an indirect guess into a stat task.

### 2.2 What Phase 2 already has (merged, PR #11)

The pack-owned decree datapack
`pack/overrides/config/paxi/datapacks/bombom-sidequests/` exists with
`pack.mcmeta` (pack_format 15), `data/bombom/bounty_pools/pack_objs.json`,
`pack_rews.json` and `data/bombom/bounty_decrees/pack.json` (objectives:
`pack_objs`; rewards: `pack_rews` + `_all_rews`). Nothing further to write
there until it is proven in game.

### 2.3 The link plan, quest by quest

Chapter `sidequests.snbt` (`order_index: 5`), column A x=0 (Bountiful):

| Quest | Task | Status |
|---|---|---|
| side_1 "O quadro de contratos" | `checkmark` (find a board) | merged, keep |
| side_2 "Primeiro contrato" | item `bountiful:bounty` x1, `consume_items: false` | merged, keep; taking the paper is only detectable as an item |
| side_3 "Contratos a serio" | stat `minecraft:talked_to_villager` 10 | merged, keep; it measures the village, not the board |
| side_8 "Primeiro contrato entregue" | stat `bountiful:bounties_done` value 1 | **new**, the real board link |
| side_9 "Dez contratos entregues" | stat `bountiful:bounties_done` value 10 | **new**; reward from the pack's own economy (emeralds + Farmer's Delight food, mirroring `pack_rews`), never Cataclysm metal again |
| side_10 (optional) "Um contrato epico" | stat `bountiful:bounties_done_3` value 1 | **new**, optional; only if the owner wants an epic-tier chase |

Column B (Realm RPG) needs no change: the advancement tasks
`realmrpg_quests:complete_quest`, `complete_10_quests`, `complete_100_quests`
already cover the mod's own progressions (ids read from the jar on 2026-12-09).

SNBT rules for the three new quests: follow the Phase 1 pattern (ids derived
from the quest id, lang mirrored inside each SNBT file, one quest per file,
pt-BR text without accents issues), and register them in
`chapters/sidequests.snbt` with dependencies `5D0E1F2A3B4C5D61` (side_2) so
they chain after "Primeiro contrato".

### 2.4 Validation checklist, owner-only (in game)

1. Bountiful stats tick: complete one board contract, open the quest screen on
   side_8 and confirm the counter reads 1. If the FTB Quests stat task refuses
   a modded custom stat, fall back to keeping only side_1..side_3 and record
   the refusal in this document.
2. The Phase 2 decree works: use the `bountiful:decree` item (side_1 reward) on
   a board, take a contract, and confirm pack objectives (Farmer's Delight
   dishes, iron, tomato, rice) show up. The log must show
   `Trying to load unloaded files from: config\bountiful\bounty_pools` with no
   parse errors next to it. If the decree item does not offer the pack decree,
   plan B stands as documented in `docs/sidequests.md` (Phase 2b:
   `dataPackExclusions: []` and pools under `config/bountiful/bounty_pools/`).
3. Realm RPG in the pack: `latest.log` lists `realmrpg_quests 0.1.1`, JEI shows
   `realmrpg_quests:quest_book`, an NPC house spawns in a fresh Overworld.

### 2.5 Phase 3 (optional, unchanged)

Reward retune in `pack/overrides/config/realmrpg/quests/{angler,cook,monster_hunter}.json`
(pointing `questReward_*` at `bombom:rewards/...`) only if the owner wants it
after playing. Never new NPCs: the mod is MCreator and All Rights Reserved.

## 3. Flag: stale 0.0.2 scripts need a follow-up

Measured on 2026-12-13 in `E:\Workspace\Projects\ModpackBombom\.backups`
(outside the git repo, machine-local):

- **The script in use is clean.** `tools/gerar-datapack-olho.py` resolves the
  instance from `BOMBOM_INSTANCE` (default the OffPrism 0.0.3 path) and never
  names `bombom-0.0.2`.
- **The stale copies are the problem.** Inside `.backups/`:
  `gerar-datapack-olho.py` (line 17: `PACK = r"...\bombom-0.0.2"`),
  `gerar-trancas.py` (`PACK = os.path.join(BASE, "bombom-0.0.2")`), and seven
  more 0.0.2-era scripts (`adicionar-mods-0.0.2.py`, `adicionar-paxi.py`,
  `dependencias.py`, `gerar-docs-mods.py`, `marcar-opcionais.py`,
  `passar-jars-para-overrides.py`, `portagem-26.py`). If any of them reruns, it
  writes into a layout that no longer exists and the eye datapack or the gates
  end up out of date. `docs/sidequests.md` already records the
  `gerar-trancas.py` trap; the `gerar-datapack-olho.py` copy in `.backups/` is
  the same trap with a different name.
- **A doc reference points outside the repo.** `docs/progression.md` (line 330)
  says the gates are "generated by `.backups/gerar-trancas.py`", a script no
  cloner has. Follow-up: either commit the gates generator under `tools/` with
  the same `BOMBOM_INSTANCE` pattern as `gerar-datapack-olho.py`, or reword the
  doc to say the `bombom-gates` datapack is pack-owned now.

Suggested follow-up (owner decision, out of this task's scope): move the
0.0.2-era scripts into `.backups/arquivo-0.0.2/` with a dated copy, and give
every kept script a guard that aborts when its `PACK` folder does not exist.
