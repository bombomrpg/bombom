# Dependências entre os mods do ModpackBombom 0.0.2

Relatório gerado a partir da API oficial do CurseForge em 2026-12-06.
Cobre os 270 itens do pack da versão `bombom-0.0.2`: 264 declarados no `manifest.json` e
6 jars que viajam em `overrides/mods` porque os autores desativaram a
distribuição por API. Os locais entram nas contas abaixo como os declarados.
Cada dependência foi lida no ficheiro exato que o pack instala, por
`projectID` e `fileID`, e resolvida contra a lista dos 270 itens do próprio pack.

## Resumo em números

| Dependências | Total | Satisfeitas no pack | Em falta |
|---|---:|---:|---:|
| Obrigatórias (`relationType` 3) | 202 | 193 | 9 |
| Opcionais (`relationType` 2) | 94 | 94 | 0 |

- **Obrigatórias encontradas:** 202, pedidas por 116 dos 270 itens.
- **Obrigatórias satisfeitas dentro do pack:** 193 de 202 (95.5%).
- **Obrigatórias em falta:** 9, em 7 mods distintos.
- **Opcionais (`relationType` 2):** 94, das quais 94 apontam para algo que o pack tem e
  0 para nada que esteja no pack ou seja conhecido.
- **Embutidas (`relationType` 1, biblioteca dentro do jar):** 3, não exigem mod extra.
- **Itens sem nenhuma dependência declarada:** 135.
- **Pacotes de recursos declarados no manifest:** 33. Não são mods e não
  passam pelo carregador de mods, o que muda a leitura do que está em falta.

## O que está em falta

As 9 dependências obrigatórias em falta não valem todas o mesmo. Separo-as
por origem, porque nenhuma delas deve impedir um mod de carregar.

### Pedidas por pacotes de recursos (4)

Quem as pede é um ficheiro `.zip`, não um jar. Não há carregador de
mods a exigi-las, por isso não bloqueiam nada; fica a nota de que estes
pacotes perdem a funcionalidade extra que esses mods de cliente dariam.

| Dependência | `modId` | É exigida por |
|---|---:|---|
| Animatica | 533006 | Enchanting Table Magic Circle |
| LibJF | 482600 | Enchanting Table Magic Circle |
| Pommel - Held Item Models | 1066931 | Fishing Rod 3D Reimagined |
| Respackopts | 430090 | Enchanting Table Magic Circle |

### Tapadas por outro mod do pack (3)

O pack não tem o `projectID` que a API indica, mas tem outro mod que
fornece a mesma API. Este cruzamento é meu, pelo que cada mod faz, e não
sai da API.

| Dependência | `modId` | É exigida por | Tapada no pack por |
|---|---:|---|---|
| Fabric API | 306612 | Fancy World Animations [FWA], Platform | Forgified Fabric API |
| Sodium | 394468 | [DRD] Dynamic Render Distance | Embeddium |
| Sodium/Embeddium Options API | 1103431 | Sodium/Embeddium Dynamic Lights, Sodium/Embeddium Extras | Embeddium |

Sobra o grupo por verificar: nenhuma dependência obrigatória ficou sem
explicação. Nada, à vista da API, impede o pack de carregar por falta de
dependência.

## Os 10 mods que mais dependências obrigatórias exigem

Só jars. Os pacotes de recursos ficam de fora do ranking, porque declaram
dependências de mods de cliente que não passam pelo carregador.

| # | Mod | Obrigatórias | Satisfeitas | Em falta |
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

## Candidatos a estar a fazer nada

Critério: ninguém no pack os declara como dependência, não são bibliotecas
segundo `docs/mods.md`, e não são pacotes de textura nem shaders. Sobram 143
itens. Ser folha é normal num mod de conteúdo, por isso esta lista serve para
triagem e não para remoção: o que interessa é se o mod muda alguma coisa em jogo.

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

## Versões dos ficheiros

Os 237 jars declaram todos 1.20.1 e Forge nas `gameVersions` do ficheiro.
Os outros 33 itens são `.zip`: pacotes de recursos e shaders, que não
dependem do carregador de mods e por isso não têm versão de Forge a declarar.

## Nomes de ficheiro com outro carregador

Estes 5 jars trazem o nome de outro carregador no ficheiro, e ao mesmo
tempo declaram Forge e 1.20.1 nas `gameVersions`. Em 1.20.1 isso é normal:
o NeoForge ainda era o Forge 47.x e os dois lados partilhavam o mesmo jar.
Fica a lista para conferir no log se algum deles reclamar do carregador.

| Mod | Ficheiro | Marcador |
|---|---|---|
| Accessories | `accessories-neoforge-1.0.0-beta.48+1.20.1.jar` | neoforge |
| Advanced Wall Climber API | `awcapi-neoforge-1.20.1-1.0.3.jar` | neoforge |
| Forgified Fabric API | `fabric-api-0.92.6+1.11.15+1.20.1.jar` | fabric |
| The Aether | `aether-1.20.1-1.5.2-neoforge.jar` | neoforge |
| Towns and Towers | `Towns-and-Towers-1.12-Fabric+Forge.jar` | fabric |

## O que este relatório não prova

- Uma dependência obrigatória satisfeita dentro do pack só prova que o
  `projectID` está no manifest. Não prova que a versão do ficheiro seja
  compatível com quem a pede, nem que carregue sem erro em jogo.
- Um `modId` em falta pode estar tapado por outro mod que forneça a mesma API
  com outro `projectID`. A API não diz isso, e o relatório marca como em falta.
- `relationType` 1 é uma biblioteca embutida no jar de quem a declara. Conta
  como resolvida por definição, sem verificação do conteúdo do jar.
- Nada disto foi testado em jogo. A prova é o arranque do pack no launcher.
- Um `.zip` no manifest é tratado como pacote de recursos pelo nome do
  ficheiro. Se algum desses itens for outra coisa, a classificação de origem
  das dependências em falta muda.
- O `overrides/mods` está vazio, por isso não há jars locais a analisar.
