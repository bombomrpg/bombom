# Porting the pack to 26.x

Measurement made on 2026-12-07. It answers a single question: can ModpackBombom be
carried from 1.20.1 Forge to the 26.x versions, and what has to be let go
along the way. This is measurement and decision, not an execution plan.

## 1. What exists today

- Stable version: **26.3** (official Mojang manifest). 26.4 is in snapshot.
- Loaders in the 26.x files of this pack, counted across the 270 items: NeoForge and
  Fabric. Files with a pure Forge tag: **0** in 26.1, **1** in 26.2, **2** in 26.3.
- Forge is not a destination. A port is to NeoForge, or it is not.

## 2. Coverage of the 270 items

The 50 most recent files of each of the 270 projectIDs were requested from the CurseForge
API, and crossed with the version families (26.1, 26.1.1 and 26.1.2 count
as 26.1).

| Family | With build | % of the 270 | With NeoForge |
|---|---:|---:|---:|
| 26.1 | 171 | 63% | 142 |
| 26.2 | 146 | 54% | 115 |
| 26.3 | 139 | 51% | 111 |

**26.1 is the best target**, contrary to what the numbering suggests. The reason is in
section 3.

## 3. The script and the gates only exist in 26.1

| Mod | 26.1 | 26.2 | 26.3 |
|---|---|---|---|
| FTB Quests, FTB Teams, FTB Library | NeoForge | **no** | **no** |
| Advancement Portals | NeoForge | **no** | **no** |
| YUNG's API | NeoForge | **no** | **no** |
| Better Combat, Spell Engine, Curios, Architectury | NeoForge | NeoForge | NeoForge |
| Terralith, Twilight Forest, Pufferfish's Skills | NeoForge | NeoForge | NeoForge |

The quest script and the dimension gate, which are the backbone of
`docs/progression.md`, die in 26.2. Any future port has to be to
26.1.

## 4. The classes

The **official RPG Series is whole in 26.1 and in 26.3**, with NeoForge: Wizards,
Archers, Paladins & Priests, Rogues & Warriors, Skill Tree, Better Combat, Spell
Engine, Armory, Arsenal, Jewelry, Relics, Runes, Pufferfish's Skills.

Two entries of the same series that the pack does not have, and that serve a future
pack: **Gazebos** (spell libraries in villages, 2,78 million
downloads) and **Village Taverns** (371 thousand).

What is missing are the **extra classes**, the RPG Series Plus addons of ProfessorFichte:
Berserker, Elemental Wizards, Forcemaster, Witcher, Archers Expansion and More RPG
Classes Skill Tree.

## 5. Why the addons are not ported

The seven repositories have public code and all of them already have a `1.21.1` branch, with
commits between 2026-10-24 and 2026-12-04. The author is porting. The licence is what
does not allow it:

| Repo | Java in 1.21.1 | License |
|---|---:|---|
| More-RPG-Classes | 279 | MIT |
| Witcher-RPG-Class | 116 | All rights reserved |
| Elemental-Wizards-RPG-Class | 66 | All rights reserved |
| Forcemaster-RPG-Class | 48 | All rights reserved |
| Archers-Expansion | 48 | All rights reserved |
| Berserker-RPG-Class | 38 | All rights reserved |
| MRPG-SkillTree-Add-On | 36 | All rights reserved |

Public code is not free code. Six of seven forbid fork and redistribution.
Porting these classes without authorisation is not a technical decision, it is a licence
violation. The only door is the author.

## 6. Alternatives for the classes in 26.x

Searched on Modrinth and checked file by file, filtered by NeoForge and
26.x versions without snapshots. What can be used in 26.1:

| Mod | Downloads | License | 26.1 NeoForge | What it brings |
|---|---:|---|---|---|
| **Official RPG Series** | 5,7 M (Wizards) | All Rights Reserved on the class mods, Spell Engine GPL-3.0 | yes | 4 classes, plus the equipment series |
| **Fabled Roots** | 20 895 | GPL-3.0-or-later | yes, no dependencies | 10 classes and 10 races |
| Default Skill Trees | 660 944 | CC0-1.0 | yes, asks for Pufferfish | the Pufferfish trees |
| Adventurer Skills | 26 362 | MIT | yes | alternative tree for Pufferfish |
| Talentium | 45 150 | LGPL-3.0-only | yes | 13 talents with a level curve |
| Jobs+ | 228 004 | Apache-2.0 | yes | 10 professions |

With the four official classes and the ten of `Fabled Roots`, a 26.1 pack ends up with
**14 classes**. The current pack has four official plus the Fichte addons, which
gives about nine. The alternative is bigger, and does not depend on any author.

`Fabled Roots` is GPL-3.0-or-later, that is, it is free code: if something is missing
in the ten classes, it can be fixed by us and published. The same cannot be
said of the RPG Series: the class mods are listed as All Rights Reserved, which
does not stop them being used, but stops them being forked.

## 6.1 What was rejected, and why

| Mod | Downloads | Why it does not serve |
|---|---:|---|
| Archetypes: RPG Classes & Skills | 3 628 | in 26.x it only has a **Fabric** build. NeoForge only up to 1.21.1 |
| LevelZ | 2 025 946 | NeoForge only in **26.3**, and the script (FTB Quests) only exists in 26.1 |
| Mine and Slash | 65 459 | nothing above 1.20.1 |
| Iron's Spells 'n Spellbooks | 6,2 M | nothing in 26.x |
| Epic Fight | 4,1 M | nothing in 26.x |
| Ars Nouveau | 4,1 M | nothing in 26.x |
| Mana and Artifice | 103 119 | nothing in 26.x |
| Origins | 3,2 M | nothing in 26.x; the `Neo Origins` port covers 26.1 but it is races |

The big RPG and combat mods did not make the jump. The real choice in 26.1 is
RPG Series plus Fabled Roots, and nothing else.

## 7. Technical cost of a port from 1.20.1 Forge to 26.1 NeoForge

- Loader: Forge API to NeoForge, event bus, networking, configs.
- Render: the pipeline changed in 1.21.5 and the item models in 1.21.4.
- Data: recipes, loot and advancements become codecs. The `forge:conditional` that
  kills the ender eye recipe stops existing and the gate would have to be
  rewritten.
- Mixins and access transformers to review one by one.

An addon of 40 files is days or weeks. The big content ones are months.

## 8. Verdict

- **There is no conversion of this pack.** 99 of the 270 items have no build for 26.1, and they
  are the bosses and the dimensions that give it its identity: Mowzie's Mobs, L_Ender's
  Cataclysm, The Aether, Alex's Caves, Aquamirae, Bosses'Rise, BetterEnd,
  Unusual End. Of the 99, 62 have published code and 37 have no source at all.
- **The classes are not the problem.** In 26.1 there are 14 legal classes and without asking
  anyone for authorisation: 4 official plus 10 of `Fabled Roots`.
- **A new 26.1 pack is possible**, with the skeleton of the script and of the gates, the 14
  classes and content chosen anew. It is not ModpackBombom.

## 9. Message for the author (optional)

The owner decided not to send it. The legal route that would exist is recorded here, in
case it is needed one day.

```text
Hi ProfessorFichte,

I run a private 1.20.1 Forge pack (269 mods, RPG Series plus your RPG Series
Plus addons: Berserker, Elemental Wizards, Forcemaster, Witcher, Archers
Expansion and More RPG Classes Skill Tree). They are the class variety in the
pack and my players would not want to lose them.

I see the 1.21.1 branches on GitHub and the recent commits, so I assume the port
is in progress. Two questions:

1. Are NeoForge 26.1 or 26.2 builds planned for the addons? 26.1 is the one that
   matters to me, because FTB Quests and Advancement Portals, which the pack
   depends on, are not on 26.2 yet.
2. If they are not planned, would you allow a community port of the addons to
   26.1? The repositories are marked all rights reserved, so I will not touch
   them without your permission. I would keep them separate from your releases,
   credit you, and send the patches upstream so you keep control.

I can also help with testing: a 26.1 NeoForge instance with the RPG Series
official mods already installed.

Thanks for the mods either way.

[your name / pack link]
```

## 10. What was not verified

- That the official RPG Series runs all together in 26.1. Having a file is not having
  compatibility.
- Whether `Fabled Roots` delivers. 20 thousand downloads is little for a class mod.
- Whether the author answers, and in how long.
- Whether `forge:conditional` has an equivalent in NeoForge 26.1. If it does not, the
  ender eye gate will have to be rewritten with another method.
