# Progression of ModpackBombom

Content plan: levels, attributes, quests and dimension unlocking.
Written on 2026-12-06. This document is the plan, not the state. The state lives in the
vault note, `02 Projetos/ModpackBombom.md`.

## 1. Starting point

Facts measured in the export `bombom-0.0.1`, not assumed:

- 263 items: 230 mods, 6 shaders, 27 texture packs. The list is in
  `docs/mods.md`.
- 26 creature and boss mods, 21 structure mods, 12 class and magic mods.
  There is content to spare to fill a long progression.
- **Zero progression content.** There is no FTB Quests, there is no KubeJS, there is no
  Game Stages. There is not a single quest file.
- `Pufferfish's Skills` is installed but it is only the engine: `overrides/config/puffish_skills`
  has only a `config.json` with `{"version": 3, "show_warnings": true}`. There is no
  skill tree at all. The author says on the mod page that the mod alone does
  nothing.
- **Zero modded dimensions.** Today: Overworld, Nether, End.

## 2. Decisions already made

- Five tiers, all closed by bosses: Overworld, Nether, Twilight Forest,
  Aether, End. The End is the last one, it is the end of the pack.
- Two new dimensions: Twilight Forest and The Aether. Nothing else for now.
- Script in FTB Quests. Levels and attributes in Pufferfish, not in a new levelling
  mod.

## 3. The ladder

Each tier opens when the previous one is closed. What closes a tier are the
required bosses of that tier, not a list of random tasks.

### Tier 1: Overworld

The widest tier, because it is where the pack has the most content. It serves to teach
the systems: Better Combat, the RPG classes, the skills table, the food.

Required bosses (measured in the jars, confirmed):

- Bosses'Rise: infernal_dragon (Ashlord), kraken (Nerakyss), sandworm (Sirok),
  yeti (Skor).
- Mowzie's Mobs: ferrous_wroughtnaut, frostmaw, umvuthi.
- Aquamirae: captain_cornelia (Captain Cornelia).

Secondary minibosses (they open side-quests, they do not close the tier):

- Mowzie's Mobs: naga.
- H's bosses: sand_warrior.

Secondary ones of the Cataclysm (Overworld, for after tier 1): the_leviathan,
the_harbinger, maledictus, ancient_remnant, kobolediator.

The sequence below is the order of increasing difficulty. Each quest has a condition
(and what it unlocks) and a reward (what the player receives). Still without FTB Quests;
this is the plan that turns into quests in the next step.

| # | Quest | Condition (opens when) | Reward |
|---|-------|-------------------------|--------|
| T1-1 | First steps | Open the world for the first time | Pack script book + first attribute point |
| T1-2 | Skills table | Have opened the inventory | Unlocks the skills table (Pufferfish) + 1 attribute point |
| T1-3 | First boss | Kill any monster | 1 attribute point + healing item |
| T1-4 | Desert sandworm | Kill sandworm (sandworm_nest, desert) | 2 attribute points + arena reward |
| T1-5 | Snow yeti | Kill yeti (yeti_hideout, snow) | 2 attribute points + cold equipment |
| T1-6 | Ocean kraken | Kill kraken (kraken_ship, deep ocean) | 2 attribute points + sea reward |
| T1-7 | Infernal Dragon | Kill infernal_dragon (dragon_tower) | 3 attribute points + fire item |
| T1-8 | Ferrous Wroughtnaut | Kill ferrous_wroughtnaut (wrought_chamber) | 3 attribute points + heavy weapon |
| T1-9 | Frostmaw | Kill frostmaw (frostmaw_spawn) | 3 attribute points + ice equipment |
| T1-10 | Umvuthi, the Sunbird | Kill umvuthi (umvuthana_grove) | 3 attribute points + sun item |
| T1-11 | Captain Cornelia | Kill captain_cornelia (pirate_outpost, ocean) | 3 attribute points + pirate reward |
| T1-12 | Closing of tier 1 | Have killed all the required bosses above | Nether key: `/advancement grant @p modpackbombom:tier2_nether` |

Opens: the Nether (tier 2).

### Tier 2: Nether

Required bosses (measured in the jars):

- Cataclysm: ignis (burning_arena, nether_wastes) — to confirm in game.
- Cataclysm: netherite_monstrosity (soul_black_smith, Nether).
- Vanilla: Wither.

Opens: the Twilight Forest (tier 3).

| # | Quest | Condition | Reward |
|---|-------|-----------|--------|
| T2-1 | Enter the Nether | Have the nether key (tier2_nether advancement) | 1 attribute point |
| T2-2 | Igni, the Nether boss | Kill ignis (burning_arena) | 3 attribute points + fire equipment |
| T2-3 | Netherite Monstrosity | Kill netherite_monstrosity (soul_black_smith) | 3 attribute points + netherite armour |
| T2-4 | Wither | Summon and kill the Wither | 4 attribute points + nether star |
| T2-5 | Closing of tier 2 | Have killed the 3 required bosses | Twilight Forest key: `/advancement grant @p modpackbombom:tier3_twilight` |

### Tier 3: Twilight Forest

The progression of the Twilight Forest itself, which is already made by boss order:
Naga, Twilight Lich, Hydra, Ur-Ghast, Alpha Yeti, Snow Queen. Here the quests do not
invent an order, they follow the mod's.

| # | Quest | Condition | Reward |
|---|-------|-----------|--------|
| T3-1 | Enter the Twilight Forest | Have the twilight key (tier3_twilight advancement) | 1 attribute point |
| T3-2 | Naga | Kill Naga | 2 attribute points |
| T3-3 | Twilight Lich | Kill Twilight Lich | 3 attribute points |
| T3-4 | Hydra | Kill Hydra | 3 attribute points |
| T3-5 | Ur-Ghast | Kill Ur-Ghast | 4 attribute points |
| T3-6 | Alpha Yeti | Kill Alpha Yeti | 4 attribute points |
| T3-7 | Snow Queen | Kill Snow Queen | 4 attribute points |
| T3-8 | Closing of tier 3 | Have killed all the bosses of the Twilight Forest | Aether key: `/advancement grant @p modpackbombom:tier4_aether` |

Opens: the Aether (tier 4).

### Tier 4: Aether

Bosses: Slider, Valkyrie Queen, Sun Spirit. The Aether is short and serves as
the antechamber of the closing: it gives the equipment and the level that the End will demand.

| # | Quest | Condition | Reward |
|---|-------|-----------|--------|
| T4-1 | Enter the Aether | Have the aether key (tier4_aether advancement) | 1 attribute point |
| T4-2 | Slider | Kill Slider | 3 attribute points |
| T4-3 | Valkyrie Queen | Kill Valkyrie Queen | 3 attribute points |
| T4-4 | Sun Spirit | Kill Sun Spirit | 4 attribute points |
| T4-5 | Closing of tier 4 | Have killed the 3 bosses of the Aether | End key: `/advancement grant @p modpackbombom:tier5_end` + 20 eyes of ender |

Opens: the End (tier 5).

### Tier 5: End

The last tier, and the end of the modpack. Bosses: the Ender Guardian of the Cataclysm in the
citadel, and the Ender Dragon as the final one, with YUNG's Better End Island
changing the arena. Killing the dragon closes the pack: it is the victory of Minecraft, and after
it there is no other dimension to open.

| # | Quest | Condition | Reward |
|---|-------|-----------|--------|
| T5-1 | Enter the End | Have the end key (tier5_end advancement) | 1 attribute point |
| T5-2 | Ender Guardian | Kill cataclysm:ender_guardian (ruined_citadel, End) | 4 attribute points |
| T5-3 | Ender Dragon | Kill the Ender Dragon | 6 attribute points + pack victory |
| T5-4 | Post-game | Have killed the dragon | Champion title + free attribute points |

Opens: nothing. What is left after the dragon is optional post-game.

## 4. The player

### Level and attributes

Five attributes, one point per level:

| Attribute | What it does |
|---|---|
| Strength | Melee and heavy weapon damage |
| Dexterity | Attack speed, reach and bow damage |
| Constitution | Maximum health and damage resistance |
| Intelligence | Spell damage and spell cooldown |
| Faith | Healing, effect duration and holy damage |

Levels per tier, so the player does not spend tier 1 up to level 40:

| Tier | Levels | Total points |
|---|---|---|
| 1 Overworld | 1 to 15 | 15 |
| 2 Nether | 16 to 25 | 25 |
| 3 Twilight Forest | 26 to 35 | 35 |
| 4 Aether | 36 to 48 | 48 |
| 5 End | 49 to 60 | 60 |

One extra point every five levels, so that there are choices that hurt. The ceiling is 60 and
the ceiling of each attribute is 20.

### Where the experience comes from

The XP has to come from actions of any mod, not only from killing. The sources, by order
of weight:

1. Kill a creature, with a bigger weight on the bosses.
2. Break ore.
3. Craft a new item (first time only, so there is no workbench farm).
4. Complete a quest of FTB Quests.
5. Discover a new structure.
6. Fish and cook, at a low weight.

The detail that makes this work with 263 mods: the sources use tags
(`#forge:ores`, `#minecraft:bosses` does not exist, so entity by entity),
not lists of vanilla IDs.

### Where the attributes live

`Pufferfish's Skills` already brings what is needed: the mod documentation lists, in the
rewards, an `attribute` type that applies attribute modifiers of the game. There is no need
for `Pufferfish's Attributes`, which exists on Modrinth but has no project
on CurseForge (the slug `attributes` there is another mod, from 2018). One dependency
less.

The tree spends the points and the `attribute` reward applies the value. All JSON in
`config/puffish_skills/`, reloadable with `/reload`.

Three categories of tree, aligned with the pack:

- **Combat:** damage, reach, dodge (it talks to Combat Roll and Better Combat).
- **Crafts:** mining, farming, cooking, enchanting.
- **Arcane:** spells, mana, runes (it talks to Spell Engine and Runes).

Each category has a maximum tier and opens with the tier of the world:
`/puffish_skills category lock` and `unlock` do this without code.

## 5. The quests

One FTB Quests chapter per tier, plus three side chapters that never
close:

- **Guide:** the first chapter, required, teaches how to open the skills table,
  see the attributes and read the book.
- **Tier 1 to 5:** one per dimension (quests T1-1 to T5-4 above).
- **Optional bosses:** everything that is not required, so that there is no player
  stuck on a boss he cannot kill.
- **Crafts:** farming, cooking, enchanting, collections.
- **Post-game:** goals after killing the Ender Dragon.

### Chapter: Optional bosses

These never block the main progression; they give attribute points and extra
items to whoever wants to face them.

| # | Quest | Condition | Reward |
|---|-------|-----------|--------|
| OPT-1 | Naga (Mowzie, miniboss) | Have killed the first boss of tier 1 | 1 attribute point |
| OPT-2 | Sand Warrior (H's bosses, miniboss) | Have visited the desert | 1 attribute point |
| OPT-3 | The Leviathan (Cataclysm, ocean) | Have entered the Nether | 2 attribute points |
| OPT-4 | The Harbinger (Cataclysm, cave) | Have entered the Nether | 2 attribute points |
| OPT-5 | Maledictus (Cataclysm, snow) | Have entered the Nether | 2 attribute points |
| OPT-6 | Ancient Remnant (Cataclysm, desert) | Have entered the Nether | 2 attribute points |
| OPT-7 | Kobolediator (Cataclysm, miniboss, desert) | Have entered the Nether | 1 attribute point |
| OPT-8 | Scylla (Cataclysm, ocean) | To confirm in game | 2 attribute points |
| OPT-9 | The Prowler (Cataclysm) | To confirm in game | 2 attribute points |
| OPT-10 | The Watcher (Cataclysm) | To confirm in game | 2 attribute points |
| OPT-11 | Wadjet (Cataclysm, miniboss) | To confirm in game | 1 attribute point |
| OPT-12 | Atlatitan (Alex's Caves) | To confirm in game | 2 attribute points |
| OPT-13 | Relicheirus (Alex's Caves) | To confirm in game | 2 attribute points |
| OPT-14 | Luxtructosaurus (Alex's Caves) | To confirm in game | 3 attribute points |
| OPT-15 | Maze Mother (Aquamirae) | To confirm in game | 2 attribute points |
| OPT-16 | Shipbreaker (Aquamirae) | To confirm in game | 2 attribute points |
| OPT-17 | Pirate Captain (Bosses'Rise, miniboss) | To confirm in game | 1 attribute point |

### Chapter: Crafts

| # | Quest | Condition | Reward |
|---|-------|-----------|--------|
| CRAFT-1 | First ore | Break an ore | 1 attribute point |
| CRAFT-2 | First craft | Craft an item for the first time | 1 attribute point |
| CRAFT-3 | Farming | Plant and harvest a crop | 1 attribute point |
| CRAFT-4 | Cooking | Cook a food | 1 attribute point |
| CRAFT-5 | Enchanting | Enchant an item | 1 attribute point |
| CRAFT-6 | Structure collection | Visit 5 different structures | 2 attribute points |

### Chapter: Post-game

| # | Quest | Condition | Reward |
|---|-------|-----------|--------|
| POST-1 | All classes at maximum | Have spent all 60 attribute points | Master title |
| POST-2 | Complete collection | Have obtained one item of each boss | Display item |
| POST-3 | Post-End | Have killed the Ender Dragon and explored the End | Free attribute points |

Task types to use, in this order of preference: kill, obtain item,
advancement, structure visited, dimension visited. Avoid tasks
that ask for large amounts of rare items: they turn the pack into grinding.

Rewards: XP, attribute points, and the dimension keys. Never diamonds
as a generic reward, that empties the economy.

Estimate: 60 to 80 quests for the five tiers. It is an estimate, not a
measurement.

## 6. How the dimensions close

FTB Quests alone does not gate dimensions. The missing piece is
`Advancement Portals`, which gates any dimension behind advancements and talks
to FTB Quests and FTB Teams.

The circuit, for each dimension:

1. The quest of the last boss of the previous tier has as a reward a command:
   `/advancement grant @p modpackbombom:tier2_nether`.
2. `Advancement Portals` has the Nether gated waiting for that advancement.
3. The player enters the portal and goes through, because the advancement is already there.

Advantage: if the player loses the quest progress, the advancement stays and the
dimension does not close again. And it works on a server with FTB Teams.

The two modded dimensions come in through their normal portal, the Twilight Forest through its own and
the Aether through its own. The End has two gates, and needs both:

1. **The entrance.** The End portal is vanilla and the player can build it early,
   so it is the one that really needs `Advancement Portals` gated waiting
   for the Aether advancement. Without this, the last tier could be skipped.
2. **The eye of ender.** Without an eye the portal is not lit, and without a portal there is no
   entrance. The eye has never been craftable in this pack: a datapack replaces the
   vanilla recipe with an empty `forge:conditional` and clears the eye from the 9 loot
   tables that gave it (7 chests of BetterEnd, the `gloopy_urn` of Unusual End and the
   `crystal_skeleton` of Realm RPG: Skeletons, the only one that drops in the Overworld).
   Paxi loads that datapack from `overrides/config/paxi/datapacks`.

The eyes become a reward, not a craft: the quest that closes the Aether gives
20, which are enough for the 12 frames of the portal and for the throws that locate
the stronghold, because each throw has an 80% chance of being lost. The gate and the gift
come from the same place, and there is no way to have one without the other.

This gates survival, not creative. In creative the eye is in the inventory
and the player flies to the portal; no datapack changes that.

### Built on 2026-12-07

The four gates exist and are in the instance. The advancements live in the datapack
`bombom-gates`, in `data/modpackbombom/advancements/`, with the criterion
`minecraft:impossible`: only the quest command grants them. The config
`overrides/config/advancement_portals-common.toml` requires them like this:

| Dimension | Advancement that opens it |
|---|---|
| `minecraft:the_nether` | `modpackbombom:tier2_nether` |
| `twilightforest:twilight_forest` | `modpackbombom:tier3_twilight` |
| `aether:the_aether` | `modpackbombom:tier4_aether` |
| `minecraft:the_end` | `modpackbombom:tier5_end` |

`operatorsBypassGates` is at **false**, otherwise whoever plays with cheats (operator)
would pass the gates without noticing them. `creativePlayersBypassGates` stays at true,
so that creative serves to build.

All of it generated by `.backups/gerar-trancas.py`. These files are not edited by hand.

**Proven in game on 2026-12-07.** With the test world, the Nether barred the
passage and opened after `/advancement grant @s only modpackbombom:tier2_nether`.
The log confirms the reading of the config: `Loaded 4 dimension gate(s) containing 4
unique advancements`, and the sharing of advancements through FTB Teams stayed active.

Two traps that the test revealed and that stay recorded:

1. **The game rewrites the config on startup.** If the config of the pack and the one of the instance
   diverge, the one that wins is the game's. `sincronizar-instancia.py` started to
   compare content to catch this.
2. **Config is only read on startup.** `/reload` reloads data packs and advancements,
   not configs. Changing a gate forces you to close and reopen the game.

## 7. Mods to install

All 1.20.1 Forge. The installation is through the CurseForge launcher, in the instance,
followed by a new export to `bombom-0.0.2`. Nothing is written by hand in the
`manifest.json`: without a CurseForge API key there is no way to confirm the
`fileID`, and a wrong `fileID` breaks the installation of the whole pack.

| Mod | Why it comes in |
|---|---|
| FTB Quests | The script and the chapters |
| FTB Teams | Team progression in the quests |
| FTB Library | Dependency of the two above |
| Advancement Portals | Gating dimensions behind advancements |
| Paxi | Reading the datapack that kills the ender eye recipe |
| Twilight Forest | Tier 3 |
| The Aether | Tier 4 |

Dependencies checked: the Aether asks for Curios, which the pack already has, and brings
Cumulus embedded in the jar. The Twilight Forest asks for nothing. FTB Quests asks for
FTB Library and FTB Teams. No other line comes in by guesswork.

IDs confirmed on the CurseForge pages (version 1.20.1, Forge, release):

| Mod | projectID | fileID | File |
|---|---:|---:|---|
| FTB Quests | 289412 | 8078538 | ftb-quests-forge-2001.4.22.jar |
| FTB Teams | 404468 | 7499810 | ftb-teams-forge-2001.3.2.jar |
| FTB Library | 404465 | 8226927 | ftb-library-forge-2001.2.13.jar |
| Advancement Portals | 1107136 | 8397623 | advancement_portals-3.1.0-1.20.1 |
| Twilight Forest | 227639 | 5468648 | twilightforest-1.20.1-4.3.2508-universal.jar |
| The Aether | 255308 | 6134920 | aether-1.20.1-1.5.2-neoforge.jar (Forge and NeoForge) |

## 8. Order of work

- **F0. Install and start.** The 6 mods, start the game, confirm that the 263
  old items keep loading. Without this, nothing of the rest counts.
- **F1. Attributes.** The five attributes as `attribute` rewards and a minimal tree
  of one node per attribute, to prove that the point reaches the game.
- **F2. Tier 1.** Chapter 1 of FTB Quests complete, from the first stick to the last
  required boss, with the Nether gate working from end to end.
- **F3. Tiers 2 and 3.** Nether and Twilight Forest, with the confirmed bosses.
- **F4. Tiers 4 and 5.** Aether and the End, already with the proven format. The End closes the
  pack, so it is the last chapter to be written.
- **F5. Side ones.** Optional bosses, crafts and post-game.

F0 and F2 are the ones that prove the concept. If the Nether gate works in F2, the
rest is repetition.

## 9. Risks

- **Two progressions inside one.** The Twilight Forest has a boss order of its
  own. If the quests of the pack ask for another order, the player gets stuck.
  Solution: in tier 3, the pack imposes no order, it only records.
- **Conflict of keys and of attributes.** Better Combat and Combat Roll already
  touch reach and attack speed. The Dexterity attribute has to be
  tested against them, not added blindly.
- **Bosses without a confirmed ID.** Four mods of tier 1 have boss names that I
  did not verify. Each quest of those is written after confirming the ID in the game.
- **Weight of the pack.** 269 items and 8 GB of RAM recommended. Two dimensions and three new
  libraries bring the pack close to the limit of what an average PC can take.
- **The quest file is SNBT.** One syntax error and the chapter does not load.
  Test with `/reload` and with the log open, never blindly.

## 10. Outside this plan

- Publishing on CurseForge.
- Fine balancing of damage and of boss health.
- Translations.
- A sixth tier with a third dimension. It stays for after the fifth is
  working in game.
