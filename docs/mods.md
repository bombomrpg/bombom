# Mods of ModpackBombom

Analysis of the 269 items declared in the pack bombom-0.0.2: 236 mods, 6 shaders and 27 texture packs.
Minecraft 1.20.1, Forge 47.4.28, Java 17. The manifest declares 264 files.

Analysis made on 2026-12-06 from:

- `bombom-0.0.2/manifest.json`, which declares the files by `projectID` and `fileID`;
- `bombom-0.0.2/modlist.html`, which gives the name, the author and the link of each item;
- the public Modrinth API, for the description of 226 of the original items;
- the CurseForge page, for the 37 originals that only exist there;
- the CurseForge page and the Modrinth API, for the 6 mods that came in 0.0.2.

One line per item: name, author and what it does. The category is the main function;
a mod that serves two things appears in the one that weighs most in the pack.

## Summary by category

| Category | Items |
|---|---:|
| Optimization and performance | 24 |
| RPG: classes, magic and progression | 12 |
| Weapons, armour and equipment | 10 |
| Combat and fighting mechanics | 3 |
| Creatures and bosses | 26 |
| Structures and dungeons | 21 |
| Biomes, dimensions and world generation | 10 |
| Farming, food and drink | 6 |
| Utility, inventory and transport | 18 |
| Building, decoration and furniture | 5 |
| Interface, HUD and tools | 10 |
| Visuals, immersion and animations | 18 |
| Libraries and APIs | 60 |
| Compatibility and fixes | 13 |
| Shaders | 6 |
| Resource packs | 27 |
| **Total** | **269** |

## What this pack is

An RPG and exploration pack, not a technical pack. The backbone is the RPG series
of daedelus (Better Combat, Wizards, Archers, Paladins & Priests, Rogues &
Warriors, Skill Tree, Jewelry, Relics, Runes) with the extra classes of
Fichteee (Berserker, Elemental Wizards, Forcemaster, Witcher). On top
of that, a lot of world and boss content: YUNG's, Moog's, Towns and Towers,
Structory, Mowzie's Mobs, L_Ender's Cataclysm, Bosses of Mass Destruction,
Bosses'Rise, Bosses Oddities, and the biomes of Terralith, Alex's Caves,
BetterEnd and Unusual End.

The visual side is the second biggest block: Fresh Animations with all the
extensions, EMF and ETF for the animated models, 6 shaders and 27 texture
packs. Performance is handled by Embeddium, ModernFix, FerriteCore,
Radium, Entity Culling, BadOptimizations and the like, and there are 60 libraries and 13
fixes holding the rest up.

From 0.0.2 on, six progression and world mods come in: FTB Quests, FTB
Teams and FTB Library make the script, Advancement Portals gates the dimensions
behind advancements, and the Twilight Forest and the Aether add the two
last tiers. The complete plan is in `docs/progression.md`.

## Optimization and performance (24)

- **[DRD] Dynamic Render Distance** (Bahanos) - Adjusts the render distance in real time according to the FPS; no visible cuts and compatible with Bobby.
- **AI Improvements: Performance Tuning** (QueenOfMissiles) - Relieves the cost of vanilla AI, with an option to turn behaviours off.
- **AllTheLeaks (Memory Leak Fix)** (Uncandango) - Fixes known memory leaks of Forge.
- **Alternate Current** (SpaceWalkerRS) - Redstone reimplementation without depending on location ticks; less CPU.
- **BadOptimizations** (thosea) - Optimizations outside the render: light, particles, HUD.
- **Chunky (Forge/NeoForge)** (pop4959) - Chunk pre-generation, to have the world ready before exploring.
- **Clumps** (Jaredlll08) - Merges experience orbs to reduce entities and lag.
- **Collections Of Optimizations** (Misanthropy) - A set of micro-optimizations for client and server.
- **Connectivity** (someaddon) - Improves the network layer between client and server and reduces connection drops.
- **Dynamic FPS** (juliand665) - Lowers the consumption when the window is in the background or paused.
- **Embeddium** (FiniteReality) - Port of Sodium to Forge: fast render and compatible with shaders.
- **Embeddium (Rubidium) Extra** (dima_dencep) - Extra render settings on top of Embeddium.
- **Entity Culling Fabric/Forge** (tr7zw) - Hides blocks and entities outside the field of view, with async tracing.
- **FastFurnace** (Shadows_of_Fire) - Faster furnaces through recipe caching.
- **FastSuite** (Shadows_of_Fire) - Optimizes the whole recipe system.
- **FastWorkbench** (Shadows_of_Fire) - Optimizes the crafting table.
- **FerriteCore ((Neo)Forge)** (malte0811) - Reduces the memory consumption of block and item models.
- **Ksyxis** (VidTu) - Speeds up world loading by cutting chunks that are not needed.
- **ModernFix** (embeddedt) - Performance and fixes: less memory, faster startup, several Forge bugs.
- **Radium Reforged** (Asek3) - Port of Lithium to Forge: server-side optimization.
- **Server Performance - Smooth Chunk Save** (someaddon) - Spreads chunk saving out, avoiding lag spikes.
- **Sodium/Embeddium Extras** (Txni) - Extra settings for Embeddium/Rubidium, in the spirit of Sodium Extra.
- **spark** (Iucko) - Profiler: finds what is slowing the client or the server down.
- **Structure Layout Optimizer** (telepathicgrunt) - Optimizes jigsaw structure generation.

## RPG: classes, magic and progression (12)

- **Berserker (RPG Series Plus)** (Fichteee) - Berserker class: combat trance and growing damage.
- **Elemental Wizards (RPG Series Plus)** (Fichteee) - Elemental wizard class, with spells of each element.
- **Forcemaster (RPG Series Plus)** (Fichteee) - Forcemaster class: fists, martial arts and impact spells.
- **More RPG Classes - Skill Tree (RPG Series Plus)** (Fichteee) - Skill tree for the More RPG classes.
- **Paladins & Priests (RPG Series)** (daedelus_dev) - Paladin and priest classes, with healing and protection.
- **Pufferfish's Skills [Fabric & Forge & NeoForge]** (Pufferfish) - Skill and attribute system with its own tree.
- **Realm RPG: Quests & Rewards** (NoCube) - Quests given by villagers, with rewards.
- **Rogues & Warriors (RPG Series)** (daedelus_dev) - Rogue and warrior classes, with martial abilities.
- **Runes** (daedelus_dev) - Runes that serve as ammunition for spells.
- **Skill Tree (RPG Series)** (daedelus_dev) - Skill tree that defines the player's class.
- **Witcher (RPG Series Plus)** (Fichteee) - Witcher class: monster hunting with potions and signs.
- **Wizards (RPG Series)** (daedelus_dev) - Mage class: arcane, fire and ice.

## Weapons, armour and equipment (10)

- **Accessories** (Blodhgarm) - Data-driven accessory system, an alternative to Curios for extra slots.
- **Archers (RPG Series)** (daedelus_dev) - The RPG series of the archers: bows, arrows and aiming abilities.
- **Archers Expansion (RPG Series Plus)** (Fichteee) - Extension of Archers with extra content and spells.
- **Armory (RPG Series)** (daedelus_dev) - Armour sets with their own designs and set bonuses.
- **Arsenal (RPG Series)** (daedelus_dev) - Legendary weapons obtained by advancement, not by crafting.
- **Artifacts** (ochotonida) - Treasure items (trinkets) found while exploring.
- **Better Weaponry - Better Combat [Fabric & Forge]** (WoroxIV) - New weapons designed for Better Combat.
- **Fantasy Armor (Medieval Series)** (Kenddie) - Medieval armour sets with 3D models.
- **Jewelry (RPG Series)** (daedelus_dev) - Gems found deep down, turned into jewellery with powers.
- **Relics (RPG Series)** (daedelus_dev) - Powerful trinkets of the RPG series.

## Combat and fighting mechanics (3)

- **Better Combat [Fabric & Forge]** (daedelus_dev) - Rewrites melee combat: real reach, swing arcs, two hands.
- **Combat Roll [Fabric & Forge]** (daedelus_dev) - Combat roll, with linked attributes and enchantments.
- **Cut Through** (Fuzs) - Lets you hit creatures through tall grass and transparent blocks without breaking them.

## Creatures and bosses (26)

- **Adorable Hamster Pets** (The_Scarlet_Fox) - Pet hamsters with procedural genetics, wild variants and an inventory in the cheeks.
- **Alex's Mobs** (sbom_xela) - More than 85 new creatures, with their own equipment and drops.
- **Alex's Mobs Continued** (CodxIO) - Unofficial continuation of Alex's Mobs, with fixes and ports to new versions.
- **Aquamirae 🧩 Forge/NeoForge** (Obscuria) - Ship graveyard and abyssal creatures, with a boss of its own.
- **Archie's Dinosaurs** (eternalcreations) - Tameable and rideable dinosaurs.
- **Ben's Sharks** (benndevs) - Sharks with simple behaviour and drops.
- **Bosses Oddities** (praizazdd) - Queen of Orchid boss, with a shrine, a summoning heart and its own equipment.
- **Bosses of Mass Destruction [Forge | NeoForge]** (Cerbon) - Bosses with their own arena designed for team combat.
- **Bosses'Rise - Epic Souls like boss fights** (blockfactorystudio) - Souls-like bosses, with dodging and attack patterns.
- **Crazy Chocobos!** (DragN0007) - Chocobos from Final Fantasy, tameable and rideable.
- **Essence of the Wild** (Funado15) - Reworks vanilla animals (mice, foxes, milk sheep, ducks, hares) and adds a rideable boar, a sleeping bag, a web cannon and mango trees.
- **Faunify** (Peppercorn) - Additional wild and pet animals.
- **Goblin Traders** (MrCrayfish) - Trading goblins hidden in caves, with trades of their own.
- **Guard Ribbits** (sunbatheproductions28) - Guards in the villages of the Ribbits.
- **Guard Villagers** (almightytallestred) - Armed villagers that defend the villages.
- **H's bosses** (Heilru) - Additional bosses from the author Heilru.
- **Hybrid Aquatic** (HybridLabs) - Richer rivers, swamps, oceans and submerged caves, with new fauna.
- **Icy's Better Horses** (icywhenhot) - Rewrites horses as long-term companions, with progression.
- **Inhabitants** (JeremySeq) - New creatures with distinct behaviours and interactions.
- **Insects: Recrafted** (fapdos) - Insects spread across the world, some of them edible.
- **L_Ender 's Cataclysm** (mcl_ender) - Dungeons and heavy combat bosses, with their own equipment.
- **Mowzie's Mobs** (bobmowzie) - Creatures and bosses with their own AI, atmosphere and animation.
- **New Gem Crabs** (praizazdd) - Crabs that give gems.
- **Oceanic Realms** (leomard0_o) - New sea life: sharks, tuna, sailfish and dolphinfish; project no longer updated.
- **Ribbits** (joosh_7889) - Frog villages in the swamp, with music.
- **Useful Ribbits** (Rogue_one12) - Ribbits that work for you: support and storage.

## Structures and dungeons (21)

- **Box of Structures: Aquamirae** (boxknight) - Five new structures for the Ice Maze of Aquamirae: lighthouses, ice caves with treasure.
- **Call of Yucatán** (Unusual_Squad) - Dungeons inspired by Mayan mythology.
- **Epic Structures: Jungle Temples** (ATii) - Large jungle temples, with rooms and loot.
- **Farmers Structures** (BlackAuresArt) - Structures that teach the mechanics of Farmer's Delight.
- **Legendary Shrines** (legendary_workshop) - Shrines spread across the world, with loot and challenges.
- **MES - Moog's End Structures** (finndog_123) - Many structures in the End, in the vanilla style.
- **MOS - Moog's Ocean Structures** (finndog_123) - More than 100 ocean structures in the vanilla style.
- **MSS - Moog's Soaring Structures** (finndog_123) - Floating islands with loot, creatures and dungeons.
- **Realm RPG: Fallen Adventurers** (NoCube) - Skeletons of fallen adventurers with treasure, in the vanilla style.
- **Structory** (botanydev) - Atmospheric structures with a light thread of story.
- **Structure Essentials** (someaddon) - Locates structures and relieves the cost of generation.
- **Structurify - Structure Control** (Faboslav) - Structure control without datapacks: spacing, overlapping, flat terrain.
- **TONI's Better Shipwrecks: Sunken Ships & Pirate Wrecks (Forge/Fabric)** (Toni_Carter) - Improved shipwrecks and pirate remains.
- **Towns and Towers** (Biban_Auriu) - New villages, pillager outposts and ships.
- **YUNG's Better Desert Temples (Forge/NeoForge)** (YUNGNICKYOUNG) - Redesign of the desert temples.
- **YUNG's Better Dungeons (Forge/NeoForge)** (YUNGNICKYOUNG) - Redesign of the vanilla dungeons.
- **YUNG's Better End Island (Forge/NeoForge)** (YUNGNICKYOUNG) - Reworks the main End island and the fight with the dragon.
- **YUNG's Better Ocean Monuments (Forge/NeoForge)** (YUNGNICKYOUNG) - Redesign of the ocean monuments.
- **YUNG's Better Strongholds (Forge/NeoForge)** (YUNGNICKYOUNG) - Redesign of the strongholds.
- **YUNG's Better Witch Huts (Forge/NeoForge)** (YUNGNICKYOUNG) - Reworked witch huts in the swamp.
- **YUNG's Bridges (Forge/NeoForge)** (YUNGNICKYOUNG) - Natural bridges spread across the world.

## Biomes, dimensions and world generation (10)

- **Alex's Caves** (sbom_xela) - Six rare cave biomes in the Overworld, with their own creatures and bosses.
- **BetterEnd: Before Dawn** (Raijin2312) - Port of BetterEnd: End biomes and content.
- **Coral Up** (Coda1552) - Bushy and tall corals, obtained with bone meal.
- **Geophilic – Vanilla Biome Overhauls** (bebebea_loste) - Reworks vanilla Overworld biomes without replacing them.
- **Streams Reflowing** (NiceJohn) - Streams that run through the terrain.
- **Terralith** (Starmute) - Almost 100 new biomes, built only with vanilla blocks.
- **The Aether** (TheAetherTeam) - Sky dimension, with three dungeons, bosses and an accessory system.
- **The Endergetic Expansion** (TeamAbnormals) - Reworks the look and the biomes of the End.
- **The Twilight Forest** (Benimatic) - Twilight forest dimension, with its own progression through bosses.
- **Unusual End** (Sweetygamer) - Improved End in the vanilla+ style.

## Farming, food and drink (6)

- **[Let's Do] Lili's Lucky Lures** (satisfy) - Fishing with new equipment: rod, hat, dynamite, and fish and junk pools.
- **Aquamirae Delight** (tinfoilknight) - Dishes and compatibility between Aquamirae and Farmer's Delight.
- **Drink Beer Refill** (DragonsPlus) - Beer, distillery and bar trades.
- **Farmer's Delight** (vectorwing) - Farming and cooking expansion, with a pot, a cutting board and new crops.
- **Hybrid Delights** (HybridLabs) - Dishes that link the fauna of Hybrid Aquatic to Farmer's Delight.
- **Stardew Fishing** (garflemn) - Fishing minigame inspired by Stardew Valley.

## Utility, inventory and transport (18)

- **Advancement Portals** (Bandit_Bytes) - Gates the dimensions behind advancements and tells the player what is still missing.
- **Bountiful** (Ejektaflex) - Contract boards that pay for gathering blocks and items.
- **Bridging Mod** (CG360) - Places blocks at a distance, reacharound style, without building bridges by hand.
- **Carry On** (Tschipp) - Lifting and carrying chests, furnaces and animals.
- **Corpse** (henkelmax) - Leaves a body with the inventory where you die, instead of spreading everything on the ground.
- **Essential Mod** (SparkUniverse_) - Hosted worlds, friends chat and cosmetics, in a single mod.
- **FTB Quests** (FTB) - The pack's script: chapters, tasks and rewards. It is the backbone of the progression.
- **FTB Teams** (FTB) - Teams and shared quest progression.
- **Gliders** (Jeryn) - Gliders to cross terrain and soften falls.
- **Lootr (Forge & NeoForge)** (Noobanidus) - Loot chests instanced per player, nobody is left with nothing.
- **PlayerRevive** (CreativeMD) - Reviving fallen players instead of immediate death.
- **Profet's Timber** (Profet) - Chops the whole tree in one swing.
- **Quark** (Vazkii) - Large collection of small vanilla improvements, with decoration and simple automation.
- **Shippy Ships** (Caesius_Leo) - Navigable ships to explore the world.
- **Sophisticated Backpacks** (P3pp3rF1y) - Backpacks placeable in the world, with colours and upgrades.
- **Trade Cycling** (henkelmax) - Cycles the villagers' offers without breaking the table.
- **TrashSlot** (BlayTheNinth) - Draggable trash slot in every inventory.
- **Weather Glass** (duffopuffo) - Item that shows the weather forecast.

## Building, decoration and furniture (5)

- **Amendments** (plantspookable) - Small changes to vanilla blocks: hanging lanterns, torches, pots.
- **MrCrayfish's Furniture Mod (Legacy)** (MrCrayfish) - Classic MrCrayfish furniture, Legacy version.
- **MrCrayfish's Furniture Mod: Refurbished** (MrCrayfish) - The reworked furniture, with working blocks such as a fridge and an oven.
- **Placeable Items** (Ferdz_) - Lets you place items on the ground as decoration.
- **Supplementaries** (MehVahdJukaar) - Vanilla+ blocks and objects: jars, signs, faucets, catapults, pots, lights.

## Interface, HUD and tools (10)

- **Advancement Plaques [Neo/Forge]** (Grend_G) - Replaces the advancement notice in the corner of the screen with animated plaques.
- **AppleSkin** (squeek502) - Shows hunger, saturation and the food value on the bar and in the item tooltip.
- **Better Search** (Rivalzin) - Typo-tolerant search in the item search of the game and of the mods.
- **Equipment Compare [Neo/Forge]** (Grend_G) - Compares the worn equipment with what you have in hand, in the tooltip.
- **Jade 🔍** (Snownee) - Shows what you are looking at: block, creature, contents, with icons.
- **JEI++(JEI Plus)** (lingmu) - Extras and quality-of-life adjustments on top of JEI.
- **Just Enough Items (JEI)** (mezz) - See recipes and uses of any item; it is the base of many other mods.
- **Just Zoom** (Keksuccino) - Zoom with more options and an improved spyglass.
- **Modmenu (Forge Port)** (AizOf_Developer) - Mod list with icons, search, sorting and config editing inside the game.
- **Nature's Compass** (Chaosyr) - Locates biomes anywhere in the world.

## Visuals, immersion and animations (18)

- **[EMF] Entity Model Features [Fabric & Forge]** (Traben) - Replaces entity models with the OptiFine format (CEM), which allows animated models.
- **[ETF] Entity Texture Features - [Fabric & Forge]** (Traben) - Random and emissive entity textures in the OptiFine format; it is the base of the packs with Fresh Animations.
- **Chat Heads** (dzwdz) - Shows the face of whoever is talking in the chat.
- **Fancy World Animations [FWA]** (maDU59_) - Animates interactive blocks: doors, trapdoors, levers, buttons, lanterns.
- **Fusion (Connected Textures)** (SuperMartijn642) - Connected textures and extra models for resource packs.
- **Immersive Melodies** (Conczin) - Playable instruments, with their own melodies and audible in multiplayer.
- **Immersive Walk** (Javieljefe) - Key to walk slowly, on foot or mounted.
- **Oculus** (Asek3) - Port of Iris to Forge, loads the shaders.
- **Particular ✨ Reforged** (Project8gbDeRam) - Hand-made ambient visual effects.
- **Show the Lyrics** (FireStund) - Shows the lyrics of the song that is playing, on screen.
- **Smooth Loading Screen** (TechyTechster) - Smooth transition between the world selection and the game.
- **Sodium/Embeddium Dynamic Lights** (Txni) - Dynamic lights (item in hand lights up) for Embeddium.
- **Subtle Effects** (MincraftEinstein) - Discreet particles and sounds that bring the world to life.
- **SWAY API** (RazorPlay01) - Realistic interaction and deformation of foliage.
- **Swivel - Better 3rd Person / Third Person Camera, Free Look & Orbit Camera (Controller Support)** (comedy) - Reworked third-person camera, with free look and controller support.
- **Toni's Immersive Lanterns** (Txni) - Lanterns with dynamic light and physics, compatible with accessories.
- **Touch'n Motion** (stradat) - Animates the player's hands and feet when interacting with the world; it needs an EMF model such as Fresh Animations Player Extension.
- **Windy: Configurable** (MacatMovie) - Configurable wind: foliage and particles with movement.

## Libraries and APIs (60)

- **Advanced Wall Climber API** (Nyfaria) - API that gives entities the ability to climb walls like spiders.
- **Architectury API** (shedaniel) - Common layer between Forge and Fabric.
- **Armor Model API** (daedelus_dev) - Renders armour with Bedrock/GeckoLib models through the vanilla pipeline.
- **Astemir Re Lib** (Astemir) - Astemir's library for his mods.
- **Athena** (terrariumearth) - Terrarium library, used for textures and events of the author's mods.
- **BaguetteLib** (Project8gbDeRam) - Library for death and inventory (Project8gbDeRam).
- **Balm** (BlayTheNinth) - BlayTheNinth's multi-loader abstraction layer.
- **BCLib: Before Dawn** (Raijin2312) - Port of BCLib, the base of the BetterX (BetterEnd) mods on Forge.
- **Biolith** (Prospector) - Biome placement with controlled distribution.
- **Blueprint** (TeamAbnormals) - Framework of the Team Abnormals mods.
- **CERBON's API [Forge | Fabric | NeoForge]** (Cerbon) - Library of the CERBON mods.
- **Citadel** (sbom_xela) - Lightweight library of sbom_xela, used by Alex's Mobs.
- **Cloth Config API (Fabric/Forge/NeoForge)** (shedaniel) - Library of configuration screens.
- **Codxlib** (CodxIO) - Shared library of the Codx mods.
- **CreativeCore** (CreativeMD) - Base library of CreativeMD.
- **Cristel Lib** (Cristelknight) - Library for structure configuration and runtime datapacks.
- **Cupboard** (someaddon) - Shared utilities of the someaddon mods.
- **Curios API** (TheIllusiveC4) - Accessory slot API: rings, belts, amulets.
- **Forgified Fabric API** (Su5eD) - Reimplements the Fabric API on top of Forge, for Fabric mods through Connector.
- **Fragmentum 🧩 Forge** (Obscuria) - Lightweight framework of the Obscuria collection.
- **Framework** (MrCrayfish) - MrCrayfish library, the base of his mods.
- **FTB Library** (FTB) - GUI and common code library of the FTB mods.
- **Fzzy Config** (fzzyhmstrs) - Configuration library with an automatic screen and client-server sync.
- **GeckoLib** (Gecko) - 3D animation library for entities, blocks, items and armour.
- **Hybrid API [HAPI]** (HybridLabs) - Library that links the Hybrid Labs mods.
- **Iceberg [Neo/Forge]** (Grend_G) - Event and utility library (Grend).
- **Ingenium API** (Caesius_Leo) - Base API for Shippy Ships and cannons.
- **Integrated API** (CraisinLord) - Library of the Integrated Structures series.
- **Kambrik** (Ejektaflex) - Kotlin library.
- **Konkrete** (Keksuccino) - Keksuccino's library.
- **Kotlin for Forge** (thedarkcolour) - Kotlin loader for Forge mods.
- **Library Ferret - Forge** (jtl_elisa) - Library of the jtl_elisa mods.
- **Lionfish API** (mcl_ender) - Lightweight animation API, used by L_Ender's Cataclysm.
- **Lithostitched** (Apollo) - More control and compatibility in world generation.
- **Modonomicon** (kli_kli) - In-game documentation, Thaumonomicon style.
- **Moog's Structure Lib (moogs_structures)** (finndog_123) - Library of the Moog structures.
- **Moonlight Lib** (MehVahdJukaar) - Moonlight Lib: dynamic datapacks, villager activities, map markers.
- **More RPG Library** (Fichteee) - Library of the More RPG classes and content.
- **Obscure API 🧩 Forge** (Obscuria) - Auxiliary library of the Obscuria mods.
- **Patchouli** (Vazkii) - Book documentation for mods and modpacks.
- **Placebo** (Shadows_of_Fire) - Library of the Shadows_of_Fire mods.
- **Platform** (BlackGear) - Common Forge/Fabric layer on top of Architectury.
- **playerAnimator** (KosmX) - Animates players and models; it is the base of Better Combat.
- **Puzzles Lib** (Fuzs) - Library of the Fuzs mods.
- **Ranged Weapon API** (daedelus_dev) - API to create functional bows and crossbows.
- **Resourceful Config** (ThatGravyBoat) - Cross-platform configuration for mods.
- **Shield API** (TheRedBrain) - Shields with their own models.
- **Sinytra Connector** (Su5eD) - Lets Fabric mods run on Forge and on NeoForge.
- **Sophisticated Core** (P3pp3rF1y) - Library of the Sophisticated backpacks and chests.
- **Spell Engine** (daedelus_dev) - Data-driven magic library.
- **Spell Power Attributes** (daedelus_dev) - Spell power attributes and linked effects.
- **Structure Pool API** (daedelus_dev) - API to inject structures into the pools.
- **TerraBlender (Forge)** (TheAdubbz) - Biome registration in a way compatible with other mods.
- **TONI's Core Lib** (Toni_Carter) - Base library of the Toni mods.
- **TONI's Structure Lib** (Toni_Carter) - Toni's structure library.
- **TxniLib** (Txni) - Library of the Txni projects.
- **WunderLib: Before Dawn** (Raijin2312) - Library of the BetterX mods on Forge.
- **YetAnotherConfigLib** (isXander) - Configuration screen library (YACL).
- **YUNG's API (Forge/NeoForge)** (YUNGNICKYOUNG) - Library of the YUNG mods.
- **Zeta** (Vazkii) - Library of the modular Vazkii mods.

## Compatibility and fixes (13)

- **Blueprint Texture Issue Fix** (Txni) - Fixes texture problems caused by Blueprint.
- **BossesRise DodgeRoll Removal Fix** (Maaavs) - Removes the dodge roll of Bosses'Rise so it does not collide with Combat Roll.
- **Corpse x Curios API Compat** (Project8gbDeRam) - Makes Corpse equip the Curios items again after recovering the body.
- **EMF Compat: Better Combat** (stradat) - Makes Better Combat work with player models animated by EMF.
- **EMF Compat: Carry On** (stradat) - The same for Carry On.
- **EMF Compat: Core** (stradat) - Common base of the EMF Compat family.
- **EMF Compat: Gliders** (stradat) - The same for the Gliders.
- **EMF Compat: Immersive Melodies** (stradat) - The same for Immersive Melodies.
- **Integrated Bosses of Mass Destruction** (Aarods) - Reintegrates the BOMD structures into the world with the improvements of the Integrated series.
- **Integrated Mowzie's Mobs** (Aarods) - The same for the Mowzie's Mobs structures.
- **Integrated Patches** (Aarods) - Fixes for generation problems of the Integrated API.
- **Model Gap Fix** (MehVahdJukaar) - Fixes gaps in block and item models.
- **Not Enough Crashes (Forge)** (NatanFudge) - Better crash reports and less world loss when something fails.

## Shaders (6)

- **ARTShade** (Arthiya) - Stylized, bright fantasy shader.
- **Complementary Shaders - Unbound** (EminGT) - Reference shader: high quality with good performance.
- **E-LITE shaders (MakeUp edit)** (Entokito) - Light edition of MakeUp: fast and very configurable.
- **I Like Vanilla** (what42pizza) - Improves the vanilla style without replacing it.
- **MakeUp - Ultra Fast | Shaders** (XavierFST) - Best quality/performance ratio, adaptable to weak PCs.
- **Miniature Shader** (ukrech) - Very light, with shadows and reflections.

## Resource packs (27)

- **(Bee's) Fancy Crops** (bebebea_loste) - Prettier crops, compatible with mods.
- **[Moonsu] Better GUI for Villagers!** (Moongosu) - Trading interface with villagers inspired by a market.
- **Armory Conglomery** (lukidon) - Vanilla armours with a renewed look.
- **Bees Reimagined** (Reijvi) - Redesigned bees.
- **Better Lily Pads** (Jacosvaldo) - Lets you rest torches and other blocks on lily pads.
- **Better Minecarts** (synth_24) - Diamond minecarts; in practice it is a small mod, it came in the bundle as a texture.
- **BetterHotbar+** (T2rtleStudio) - Hotbar and light/dark interface, both prettier.
- **Boss Refreshed** (lukidon) - Renewed boss models.
- **Canoe Boats** (caninegray) - Canoe-shaped boats.
- **Colourful Containers Dark Mode GUI** (Kingybu) - Container interfaces in dark mode, by block colour.
- **Enchanting Table Magic Circle** (Jacosvaldo) - Magic circle on the enchanting table when you get close.
- **Fast Better Grass** (robotkoer) - Grass that uses the top texture on the sides, with no performance cost.
- **Fast Better Grass For Simple Grass Flowers** (Jacosvaldo) - Compatibility between Fast Better Grass and Simple Grass Flowers.
- **Fishing Rod 3D Reimagined** (Mweed) - 3D fishing rod in the vanilla style.
- **Fragrant Flowers: Expanded** (MacatMovie) - Flowers with more detail.
- **Fresh Animations** (FreshLX) - Entity animations in the style of the trailers.
- **Fresh Animations: Creepers** (FreshLX) - Extension of Fresh Animations for creepers.
- **Fresh Animations: Player Extension** (FreshLX) - Player animations in the Fresh Animations style; it is the model that Touch'n Motion uses.
- **Fresh Animations: Quivers** (FreshLX) - Quivers on the skeletons.
- **Golems Refreshed + Fresh Animations** (lukidon) - Renewed golems, compatible with Fresh Animations.
- **Hydron - Clear Water** (PrecisionZero) - More transparent water.
- **Just Fancy Torches** (SR400X) - Torches with a new model.
- **Leaves Experience+** (Kryqu) - Denser foliage, in the vanilla style.
- **Mobs Refreshed + Fresh Animations** (lukidon) - Renewed creatures with Fresh Animations.
- **More Piglins with Fresh Animation** (Fabich_GM) - Piglin variants with Fresh Animations.
- **Simple Grass Flowers** (2dwisp) - Discreet flowers and stones on the grass, podzol, mycelium and nylium.
- **Villagers Refreshed** (lukidon) - Redesigned villagers.

## Notes from the analysis

- `overrides/mods` is empty. The 269 items all come from CurseForge through the
  `manifest.json`, so the list in this document is the real list of the pack.
- The `modlist.html` classifies 27 items as a texture pack and 6 as a shader.
  Better Minecarts shows up as a texture but is a small mod, and that is how
  the pack is going to install it.
- `overrides/shaderpacks` only has the names of the 4 shaders with extension `.zip.txt`,
  that is, the files are not in the export. The shaders in this list are the ones
  the `manifest.json` installs.
- Libraries exist to serve other mods and do not change the game on their own.
  If the pack fails to start, the absence of one of them is the first thing to
  check; with 0.0.2 there are 60 of them.
- The compatibility and fix entries exist because of concrete conflicts:
  the EMF Compat because Fresh Animations changes the player
  models, the BossesRise DodgeRoll Removal Fix because Combat Roll and
  Bosses'Rise use the same key, and Integrated Patches because the generation of
  the Integrated API breaks with certain combinations of structures.
