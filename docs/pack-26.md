# Pack 26.1: design

**Abandoned on 2026-12-07, the same day it was born.** The owner decided to go back to
1.20.1 and continue on 0.0.2; the folder, the zip and the mirrored jars were deleted.
This document stays as a reference for the measurement, so that the work is not repeated if
the idea comes back.

What is left of it, with numbers: of the 270 items of 0.0.2, 171 have a 26.1 build and only
142 work on NeoForge; of the 26 creature and boss mods three survive, and
none of them is a boss mod; the Aether does not exist in 26.1; 26.x asks for Java 25. The design
below is what got written, not a recommendation.

## 1. Prerequisites, confirmed

- **NeoForge 26.1.2** exists: versions 26.1.2.128 to 26.1.2.130 in the official maven.
- **Minecraft 26.1 asks for Java 25** (the Mojang manifest says `javaVersion 25`).
  It is installed in `D:\Programas\Eclipse Adoptium\jdk-25.0.1.8-hotspot`.
- Forge is not an option: in 26.x, of the 270 items of the current pack, 0 to 2 have a Forge
  file. It is NeoForge, or nothing.

## 2. What survives from the current pack

171 of the 270 items have a 26.1 build. Among them, everything that is a system:

| System | Mods | State in 26.1 |
|---|---|---|
| Script | FTB Quests, FTB Teams, FTB Library | NeoForge, yes |
| Gates | Advancement Portals | NeoForge, yes |
| Classes | Wizards, Archers, Paladins & Priests, Rogues & Warriors | NeoForge, yes |
| Combat and magic | Better Combat, Spell Engine | NeoForge, yes |
| Attributes | Pufferfish's Skills | NeoForge, yes |
| World | Terralith, Twilight Forest | NeoForge, yes |
| Structures | Moog (MES, MOS, MSS), Structory, Towns and Towers, the seven YUNG's, TONI's | 16 of 21, NeoForge |

## 3. The five tiers

What closes each tier are bosses. This is where the design of 26.1 separates from the one of
1.20.1: **Mowzie's, Cataclysm, Alex's Caves, Aquamirae, Bosses'Rise and Bosses of
Mass Destruction do not exist in 26.1.** The boss cast has to be another one.

| Tier | Dimension | Who fills it | State |
|---|---|---|---|
| 1 | Overworld | Terralith, Dungeons and Taverns, RPG Series, classes | bosses to choose |
| 2 | Nether | Incendium Legacy (10,8 M downloads) | bosses to confirm in game |
| 3 | Twilight Forest | the progression of the mod itself | proven, it is the mod's |
| 4 | **Aerial Hell** (replacement for the Aether) | sky dimension, dungeons and bosses | bosses to confirm in game |
| 5 | End | the Ender Dragon, with the end of the pack | a single boss, the dragon |

### Why Aerial Hell and not Antarchy

Two real candidates in 26.1 NeoForge, both with no dependencies:

| Mod | Downloads | License | What it brings |
|---|---:|---|---|
| **Aerial Hell** 0.7.5 | 46 330 | CC-BY-NC-SA-4.0 | sky dimension with islands, dungeons and bosses |
| Antarchy 2.5.2 | 61 228 | All Rights Reserved | 45+ mobs, 8+ bosses, 3 dimensions |

The `Aerial Hell` plays the part of the Aether, which was a sky dimension with bosses. The
`Antarchy` has more bosses, but it is a bag of three dimensions and does not have the profile of
a tier. If Aerial Hell disappoints in game, Antarchy is the swap.

## 4. The classes

Four official plus the ten of **Fabled Roots** (GPL-3.0-or-later, 26.1 and 26.2,
no dependencies). That is 14 classes, more than the roughly nine of the 1.20.1 pack.
The five extra classes of ProfessorFichte do not come in: six of the seven repositories
are All Rights Reserved, and the owner decided not to ask for authorisation.

## 5. What is lost, without beating around the bush

- **The quality bosses.** Of the 26 creature and boss mods of the current pack,
  **three** survive: Alex's Mobs Continued, Goblin Traders and Guard Villagers.
  None of them is a boss mod. The cast of 26.1 has to come from outside it.
- **The Aether**, which was tier 4.
- **The performance stack**, Embeddium and Oculus. In 26.x it is Sodium and Iris, other
  mods, another configuration.
- **YUNG's Better End Island** survives, unlike what I had written:
  it has a NeoForge 26.1 build. The dragon arena can still be changed.
- **The progression work done up to here.** The quests do not exist yet, but the
  boss plan of `progression.md` is left without effect.

## 6. Risks

- **Bosses still to confirm.** I do not know the names nor the ids of the bosses of Incendium and
  of Aerial Hell. Without them no quest at all is written, and it is the first thing to
  do in game.
- **171 mods have never run together in 26.1.** Having a file is not having
  compatibility. The first assembly will give errors, and some will be
  incompatibilities between mods that never met.
- **Fabled Roots is new** (20 895 downloads) and nobody tested it beside the RPG
  Series. The two may touch the same things.
- **26.1 is an intermediate version.** 26.3 is the current stable. But in 26.3 there is no
  FTB Quests nor Advancement Portals, so 26.1 is the only choice that
  keeps the script and the gates.

## 7. State on 2026-12-07

The manifest exists: `bombom-0.0.3\manifest.json`, **152 files**, 145
required and 7 optional, `26.1.2` with `neoforge-26.1.2.130`. It was generated by
`.backups\gerar-manifest-26.py`, which starts from `.backups\resolve-26.1.json`
(142 mods of 0.0.2 with a NeoForge 26.1 file) and adds Sodium, Iris, Incendium,
Aerial Hell and Boss Checklist. Five required dependencies came in through the
dependency closure: Bundle API, Player Animation Lib, Critical Strike, Launchpad and MezzConfig.

A sample of 14 files was confirmed against the API: all of them declare 26.1.2 and
NeoForge. Nothing was invented.

The `overrides` is empty, with the four folders created. The 1179 configs of 0.0.2
are from 1.20.1 and are not copied blindly.

**Left out:** Fancy World Animations (1452982). Its NeoForge file
declares the Fabric API (306612) as a required dependency, and the Fabric API does not
exist in NeoForge. Either it is wrong metadata from the author, or the mod does not work. It is visual and
not worth the risk.

## 8. Next step

1. **Import in OffPrism with Java 25** and see what breaks on the first start.
2. **List the bosses** of Incendium and of Aerial Hell in game, with name and id.
3. Only then: quests, attributes and the gates.
