# Bosses by ID

Inventory measured on 2026-12-07, reading the `entity.<mod>.<id>` keys from the
`lang/en_us.json` files inside the instance's jars. It is not memory nor mod
documentation: it is what the jars say.

The "Where" column measures biome, structure, dimension and the proposed tier. The
tier follows the dimension: Overworld = tier 1, Nether = tier 2, End = tier 5. What
is not proven by the jars is marked "to confirm in game".

It serves to write the quests.

## Bosses'Rise (`block_factorys_bosses`)

The mod with the most usable bosses. Its own structure for each one.

| ID | Name | Where |
|---|---|---|
| `block_factorys_bosses:infernal_dragon` | Ashlord, The Infernal Dragon | dragon_tower / plains, jungle, savanna, swamp and others / Overworld / tier 1 |
| `block_factorys_bosses:kraken` | Nerakyss, The Kraken | kraken_ship / deep ocean / Overworld / tier 1 |
| `block_factorys_bosses:sandworm` | Sirok, The Sandworm | sandworm_nest / desert / Overworld / tier 1 |
| `block_factorys_bosses:underworld_knight` | Helvar, the Underworld Knight | underworld_arena / nether_wastes, soul_sand_valley / Nether / tier 2 |
| `block_factorys_bosses:yeti` | Skor, The Yeti | yeti_hideout / snowy_plains / Overworld / tier 1 |
| `block_factorys_bosses:pirate_captain` | Pirate Captain, structure miniboss | no measured structure of its own / to confirm in game |

It has 41 entity keys in total, but most are parts and projectiles
(`kraken_tentacle`, `rift_projectile`, `ice_spike`, `cage`). Only the six above are
quest targets.

## H's bosses (`hs_bosses`)

| ID | Name | Where |
|---|---|---|
| `hs_bosses:sand_warrior` | Sand Warrior | sand_warrior_arena / desert / Overworld / tier 1 (miniboss) |

A single boss, and a small name for a tier. It serves as a miniboss.

## L_Ender's Cataclysm (`cataclysm`)

102 entities, of which about a dozen are bosses. The names do not follow a
pattern, so the list comes from direct reading and not from a word search.

| ID | Note | Where |
|---|---|---|
| `cataclysm:the_leviathan` | ocean boss, own structure | sunken_city / deep ocean / Overworld / tier 1 |
| `cataclysm:ignis` | Nether boss, own structure | burning_arena / nether_wastes / Nether / tier 2 (structure to confirm in game) |
| `cataclysm:the_harbinger` | boss, own structure | ancient_factory / underground (is_underground) / Overworld / tier 1 |
| `cataclysm:maledictus` | boss, own structure | frosted_prison / snowy_plains / Overworld / tier 1 |
| `cataclysm:ancient_remnant` | boss, desert | cursed_pyramid / desert / Overworld / tier 1 |
| `cataclysm:ender_guardian` | boss, it is the guardian of the End portal | ruined_citadel / end_highlands, end_midlands / End / tier 5 (structure to confirm in game) |
| `cataclysm:netherite_monstrosity` | boss, Nether | soul_black_smith / crimson_forest, nether_wastes, soul_sand_valley, warped_forest / Nether / tier 2 |
| `cataclysm:scylla` | boss, ocean | not confirmed / ocean / to confirm in game |
| `cataclysm:the_prowler` | boss | not measured / to confirm in game |
| `cataclysm:the_watcher` | boss | not measured / to confirm in game |
| `cataclysm:kobolediator` | miniboss | desert_site / desert / Overworld / tier 1 (miniboss) |
| `cataclysm:wadjet` | miniboss | not measured / to confirm in game |

The `ender_guardian` is the one that matters for tier 5: if it guards the End
portal, tier 5 gains a boss before the dragon.

## Mowzie's Mobs (`mowziesmobs`)

| ID | Name | Where |
|---|---|---|
| `mowziesmobs:ferrous_wroughtnaut` | Ferrous Wroughtnaut | wrought_chamber / overworld biomes (has_mowzie_structure) / Overworld / tier 1 |
| `mowziesmobs:frostmaw` | Frostmaw | frostmaw_spawn / overworld biomes (has_mowzie_structure) / Overworld / tier 1 |
| `mowziesmobs:umvuthi` | Umvuthi, the Sunbird | umvuthana_grove / overworld biomes (has_mowzie_structure) / Overworld / tier 1 |
| `mowziesmobs:naga` | Naga, miniboss | monastery / overworld biomes (has_mowzie_structure) / Overworld / tier 1 (miniboss) |

## Alex's Caves (`alexscaves`)

92 entities, but only three with a boss face:

| ID | Name | Where |
|---|---|---|
| `alexscaves:atlatitan` | Atlatitan | abyssal_chasm / Overworld cave / tier 1 (structure to confirm in game) |
| `alexscaves:relicheirus` | Relicheirus | candy_cavity / Overworld cave / tier 1 (structure to confirm in game) |
| `alexscaves:luxtructosaurus` | appears only in a message, confirm in game | not confirmed / to confirm in game |

## Aquamirae (`aquamirae`)

| ID | Name | Where |
|---|---|---|
| `aquamirae:captain_cornelia` | Captain Cornelia | pirate_outpost / pirate_ship / ice_maze / Overworld (ocean) / tier 1 |
| `aquamirae:maze_mother` | Maze Mother | not confirmed / to confirm in game |
| `aquamirae:shipbreaker` | Shipbreaker, to confirm | not confirmed / to confirm in game |

## What is left to measure

1. **Where each one spawns.** Done for the boss with a measured structure of its
   own. What is left is to confirm in game: `pirate_captain`, `ignis`, `ender_guardian`, `scylla`,
   `the_prowler`, `the_watcher`, `wadjet`, `atlatitan`, `relicheirus`,
   `luxtructosaurus`, `maze_mother`, `shipbreaker`.
2. **What the tier of each one is.** The tier follows the dimension: Overworld = 1, Nether =
   2, End = 5. The `ignis` and the `netherite_monstrosity` are clearly tier 2.
3. **The `luxtructosaurus` and the `shipbreaker`.** They have no clean entity key, so
   they stay in doubt until they are seen in game.
4. **The Twilight Forest and the Aether** have their own boss progression and do not enter
   this list: they already are, by themselves, the content of tiers 3 and 4.
