# Dependencies between the mods of ModpackBombom 0.0.2

Report generated from the official CurseForge API on 2026-12-06.
It covers the 270 items of the pack of version `bombom-0.0.2`: 264 declared in the `manifest.json` and
6 jars that travel in `overrides/mods` because the authors disabled
distribution through the API. The local ones enter the counts below like the declared ones.
Each dependency was read in the exact file that the pack installs, by
`projectID` and `fileID`, and resolved against the list of the 270 items of the pack itself.

## Summary in numbers

| Dependencies | Total | Satisfied in the pack | Missing |
|---|---:|---:|---:|
| Required (`relationType` 3) | 202 | 193 | 9 |
| Optional (`relationType` 2) | 94 | 94 | 0 |

- **Required ones found:** 202, asked for by 116 of the 270 items.
- **Required ones satisfied inside the pack:** 193 of 202 (95.5%).
- **Required ones missing:** 9, in 7 distinct mods.
- **Optional ones (`relationType` 2):** 94, of which 94 point to something the pack has and
  0 to anything that is in the pack or is known.
- **Embedded ones (`relationType` 1, library inside the jar):** 3, they do not require an extra mod.
- **Items with no declared dependency at all:** 135.
- **Resource packs declared in the manifest:** 33. They are not mods and do not
  go through the mod loader, which changes the reading of what is missing.

## What is missing

The 9 missing required dependencies are not all worth the same. I separate them
by origin, because none of them should stop a mod from loading.

### Asked for by resource packs (4)

What asks for them is a `.zip` file, not a jar. There is no mod
loader to require them, so they block nothing; the note remains that these
packs lose the extra functionality that those client mods would give.

| Dependency | `modId` | Is asked for by |
|---|---:|---|
| Animatica | 533006 | Enchanting Table Magic Circle |
| LibJF | 482600 | Enchanting Table Magic Circle |
| Pommel - Held Item Models | 1066931 | Fishing Rod 3D Reimagined |
| Respackopts | 430090 | Enchanting Table Magic Circle |

### Covered by another mod of the pack (3)

The pack does not have the `projectID` that the API indicates, but it has another mod that
provides the same API. This crossing is mine, by what each mod does, and does not
come from the API.

| Dependency | `modId` | Is asked for by | Covered in the pack by |
|---|---:|---|---|
| Fabric API | 306612 | Fancy World Animations [FWA], Platform | Forgified Fabric API |
| Sodium | 394468 | [DRD] Dynamic Render Distance | Embeddium |
| Sodium/Embeddium Options API | 1103431 | Sodium/Embeddium Dynamic Lights, Sodium/Embeddium Extras | Embeddium |

What is left is the group to verify: no required dependency was left without
an explanation. Nothing, in view of the API, stops the pack from loading for lack of
a dependency.

## The 10 mods that require the most required dependencies

Jars only. Resource packs stay out of the ranking, because they declare
dependencies of client mods that do not go through the loader.

| # | Mod | Required | Satisfied | Missing |
|---:|---|---:|---:|---:|
| 1 | Integrated Mowzie's Mobs | 6 | 6 | 0 |
| 2 | Integrated Bosses of Mass Destruction | 5 | 5 | 0 |
| 3 | Adorable Hamster Pets | 4 | 4 | 0 |
| 4 | Archers (RPG Series) | 4 | 4 | 0 |
| 5 | More RPG Classes - Skill Tree (RPG Series Plus) | 4 | 4 | 0 |
| 6 | Spell Engine | 4 | 4 | 0 |
| 7 | Aquamirae Delight | 3 | 3 | 0 |
| 8 | Archers Expansion (RPG Series Plus) | 3 | 3 | 0 |
| 9 | Arsenal (RPG Series) | 3 | 3 | 0 |
| 10 | Artifacts | 3 | 3 | 0 |

## Candidates for doing nothing

Criterion: nobody in the pack declares them as a dependency, they are not libraries
according to `docs/mods.md`, and they are not texture packs nor shaders. 143
items are left. Being a leaf is normal in a content mod, so this list serves for
triage and not for removal: what matters is whether the mod changes anything in game.

- YUNG's Bridges (Forge/NeoForge)
- Guard Villagers
- FastSuite
- EMF Compat: Carry On
- Streams Reflowing
- Elemental Wizards (RPG Series Plus)
- Alex's Mobs Continued
- MrCrayfish's Furniture Mod (Legacy)
- Subtle Effects
- Integrated Bosses of Mass Destruction
- Collections Of Optimizations
- SWAY API
- Unusual End
- MrCrayfish's Furniture Mod: Refurbished
- ModernFix
- Useful Ribbits
- Equipment Compare [Neo/Forge]
- Forcemaster (RPG Series Plus)
- More RPG Classes - Skill Tree (RPG Series Plus)
- Cut Through
- Just Zoom
- Relics (RPG Series)
- [DRD] Dynamic Render Distance
- Integrated Mowzie's Mobs
- Farmers Structures
- Arsenal (RPG Series)
- MSS - Moog's Soaring Structures
- Artifacts
- Clumps
- Chunky (Forge/NeoForge)
- Archers Expansion (RPG Series Plus)
- Not Enough Crashes (Forge)
- Coral Up
- FerriteCore ((Neo)Forge)
- Combat Roll [Fabric & Forge]
- Hybrid Delights
- Bosses Oddities
- Touch'n Motion
- AppleSkin
- BossesRise DodgeRoll Removal Fix
- Terralith
- Entity Culling Fabric/Forge
- Advancement Plaques [Neo/Forge]
- Insects: Recrafted
- Armory (RPG Series)
- Alex's Mobs
- Realm RPG: Fallen Adventurers
- Sodium/Embeddium Extras
- Radium Reforged
- Lootr (Forge & NeoForge)
- Fantasy Armor (Medieval Series)
- The Endergetic Expansion
- Ben's Sharks
- Faunify
- Windy: Configurable
- Sophisticated Backpacks
- Connectivity
- Profet's Timber
- Jewelry (RPG Series)
- Call of Yucatán
- Shippy Ships
- Corpse x Curios API Compat
- Stardew Fishing
- New Gem Crabs 
- Fusion (Connected Textures)
- Dynamic FPS
- Modmenu (Forge Port)
- Oceanic Realms
- Blueprint Texture Issue Fix
- Better Search
- [Let's Do] Lili's Lucky Lures
- BadOptimizations
- Towns and Towers
- MOS - Moog's Ocean Structures
- Archie's Dinosaurs
- Bridging Mod
- Icy's Better Horses
- YUNG's Better Dungeons (Forge/NeoForge)
- Embeddium (Rubidium) Extra
- Epic Structures: Jungle Temples
- Swivel - Better 3rd Person / Third Person Camera, Free Look & Orbit Camera (Controller Support)
- Immersive Walk
- FastFurnace
- Trade Cycling
- YUNG's Better Ocean Monuments (Forge/NeoForge)
- Toni's Immersive Lanterns
- YUNG's Better Witch Huts (Forge/NeoForge)
- Bountiful
- Fancy World Animations [FWA]
- FastWorkbench
- Rogues & Warriors (RPG Series)
- Chat Heads
- Paladins & Priests (RPG Series)
- EMF Compat: Immersive Melodies
- Placeable Items
- EMF Compat: Gliders
- TONI's Better Shipwrecks: Sunken Ships & Pirate Wrecks (Forge/Fabric)
- Server Performance - Smooth Chunk Save
- Weather Glass
- Witcher (RPG Series Plus)
- YUNG's Better End Island (Forge/NeoForge)
- JEI++(JEI Plus)
- AllTheLeaks (Memory Leak Fix)
- Inhabitants
- Berserker (RPG Series Plus)
- Guard Ribbits
- Aquamirae Delight
- Smooth Loading Screen
- Legendary Shrines
- BetterEnd: Before Dawn
- Goblin Traders
- Essential Mod
- EMF Compat: Better Combat
- Bosses'Rise - Epic Souls like boss fights
- MES - Moog's End Structures
- Structure Layout Optimizer
- Particular ✨ Reforged
- YUNG's Better Desert Temples (Forge/NeoForge)
- Drink Beer Refill
- PlayerRevive
- Ksyxis
- Nature's Compass
- YUNG's Better Strongholds (Forge/NeoForge)
- Crazy Chocobos!
- Structure Essentials
- Runes
- Structurify - Structure Control
- Show the Lyrics
- AI Improvements: Performance Tuning
- Geophilic – Vanilla Biome Overhauls
- spark
- Alternate Current
- FTB Quests (NeoForge)
- Advancement Portals
- The Twilight Forest
- The Aether
- Paxi (Forge/NeoForge)
- Structory
- Better Weaponry - Better Combat [Fabric & Forge]
- Box of Structures: Aquamirae
- Essence of the Wild
- H's bosses
- Realm RPG: Quests & Rewards

## Versions of the files

All 237 jars declare 1.20.1 and Forge in the `gameVersions` of the file.
The other 33 items are `.zip`: resource packs and shaders, which do not
depend on the mod loader and therefore have no Forge version to declare.

## File names with another loader

These 5 jars carry the name of another loader in the file, and at the same
time declare Forge and 1.20.1 in the `gameVersions`. In 1.20.1 that is normal:
NeoForge was still Forge 47.x and the two sides shared the same jar.
The list stays so it can be checked in the log if any of them complains about the loader.

| Mod | File | Marker |
|---|---|---|
| Accessories | `accessories-neoforge-1.0.0-beta.48+1.20.1.jar` | neoforge |
| Advanced Wall Climber API | `awcapi-neoforge-1.20.1-1.0.3.jar` | neoforge |
| Forgified Fabric API | `fabric-api-0.92.6+1.11.15+1.20.1.jar` | fabric |
| The Aether | `aether-1.20.1-1.5.2-neoforge.jar` | neoforge |
| Towns and Towers | `Towns-and-Towers-1.12-Fabric+Forge.jar` | fabric |

## What this report does not prove

- A required dependency satisfied inside the pack only proves that the
  `projectID` is in the manifest. It does not prove that the version of the file is
  compatible with whoever asks for it, nor that it loads without error in game.
- A missing `modId` may be covered by another mod that provides the same API
  with another `projectID`. The API does not say that, and the report marks it as missing.
- `relationType` 1 is a library embedded in the jar of whoever declares it. It counts
  as resolved by definition, without verification of the jar's contents.
- None of this was tested in game. The proof is the pack starting in the launcher.
- A `.zip` in the manifest is treated as a resource pack by the name of the
  file. If any of those items is something else, the origin classification of the
  missing dependencies changes.
- The `overrides/mods` is empty, so there are no local jars to analyse.
