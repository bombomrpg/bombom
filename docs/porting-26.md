# Portagem do pack para 26.x

Medição feita a 2026-12-07. Responde a uma pergunta só: dá para levar o
ModpackBombom da 1.20.1 Forge para as versões 26.x, e o que é preciso largar
pelo caminho. Isto é medição e decisão, não plano de execução.

## 1. O que existe hoje

- Versão estável: **26.3** (manifesto oficial da Mojang). A 26.4 está em snapshot.
- Carregadores nos ficheiros 26.x deste pack, contados nos 270 itens: NeoForge e
  Fabric. Ficheiros com tag Forge pura: **0** em 26.1, **1** em 26.2, **2** em 26.3.
- O Forge não é destino. Uma portagem é para NeoForge, ou não é.

## 2. Cobertura dos 270 itens

Pedidos os 50 ficheiros mais recentes de cada um dos 270 projectID à API do
CurseForge, e cruzados com as famílias de versão (26.1, 26.1.1 e 26.1.2 contam
como 26.1).

| Família | Com build | % dos 270 | Com NeoForge |
|---|---:|---:|---:|
| 26.1 | 171 | 63% | 142 |
| 26.2 | 146 | 54% | 115 |
| 26.3 | 139 | 51% | 111 |

**26.1 é o melhor alvo**, ao contrário do que a numeração sugere. A razão está na
secção 3.

## 3. O guião e as trancas só existem em 26.1

| Mod | 26.1 | 26.2 | 26.3 |
|---|---|---|---|
| FTB Quests, FTB Teams, FTB Library | NeoForge | **não** | **não** |
| Advancement Portals | NeoForge | **não** | **não** |
| YUNG's API | NeoForge | **não** | **não** |
| Better Combat, Spell Engine, Curios, Architectury | NeoForge | NeoForge | NeoForge |
| Terralith, Twilight Forest, Pufferfish's Skills | NeoForge | NeoForge | NeoForge |

O guião das quests e o gate das dimensões, que são a espinha do
`docs/progression.md`, morrem na 26.2. Qualquer portagem futura tem de ser para
26.1.

## 4. As classes

A **RPG Series oficial está inteira em 26.1 e em 26.3**, com NeoForge: Wizards,
Archers, Paladins & Priests, Rogues & Warriors, Skill Tree, Better Combat, Spell
Engine, Armory, Arsenal, Jewelry, Relics, Runes, Pufferfish's Skills.

Duas entradas da mesma série que o pack não tem, e que servem para um pack
futuro: **Gazebos** (bibliotecas de feitiços em aldeias, 2,78 milhões de
downloads) e **Village Taverns** (371 mil).

O que falta são as **classes extra**, os addons RPG Series Plus do ProfessorFichte:
Berserker, Elemental Wizards, Forcemaster, Witcher, Archers Expansion e More RPG
Classes Skill Tree.

## 5. Porque não se portam os addons

Os sete repositórios têm código público e todos já têm branch `1.21.1`, com
commits entre 2026-10-24 e 2026-12-04. O autor está a portar. A licença é que
não deixa:

| Repo | Java na 1.21.1 | Licença |
|---|---:|---|
| More-RPG-Classes | 279 | MIT |
| Witcher-RPG-Class | 116 | All rights reserved |
| Elemental-Wizards-RPG-Class | 66 | All rights reserved |
| Forcemaster-RPG-Class | 48 | All rights reserved |
| Archers-Expansion | 48 | All rights reserved |
| Berserker-RPG-Class | 38 | All rights reserved |
| MRPG-SkillTree-Add-On | 36 | All rights reserved |

Código público não é código livre. Seis de sete proíbem fork e redistribuição.
Portar estas classes sem autorização não é uma decisão técnica, é uma violação
de licença. A única porta é o autor.

## 6. Alternativas para as classes em 26.x

Procurados no Modrinth e verificados ficheiro a ficheiro, filtrados por NeoForge e
versões 26.x sem snapshots. O que dá para usar em 26.1:

| Mod | Downloads | Licença | 26.1 NeoForge | O que traz |
|---|---:|---|---|---|
| **RPG Series oficial** | 5,7 M (Wizards) | All Rights Reserved nos mods de classe, Spell Engine GPL-3.0 | sim | 4 classes, mais a série de equipamento |
| **Fabled Roots** | 20 895 | GPL-3.0-or-later | sim, sem dependências | 10 classes e 10 raças |
| Default Skill Trees | 660 944 | CC0-1.0 | sim, pede Pufferfish | as árvores do Pufferfish |
| Adventurer Skills | 26 362 | MIT | sim | árvore alternativa para o Pufferfish |
| Talentium | 45 150 | LGPL-3.0-only | sim | 13 talentos com curva de nível |
| Jobs+ | 228 004 | Apache-2.0 | sim | 10 profissões |

Com as quatro classes oficiais e as dez do `Fabled Roots`, um pack 26.1 fica com
**14 classes**. O pack actual tem quatro oficiais mais os addons do Fichte, o que
dá cerca de nove. A alternativa é maior, e não depende de autor nenhum.

O `Fabled Roots` é GPL-3.0-or-later, ou seja, é código livre: se faltar alguma
coisa nas dez classes, pode ser corrigida por nós e publicada. O mesmo não se
pode dizer da RPG Series: os mods de classe estão como All Rights Reserved, o que
não impede usá-los, mas impede forká-los.

## 6.1 O que foi rejeitado, e porquê

| Mod | Downloads | Porque não serve |
|---|---:|---|
| Archetypes: RPG Classes & Skills | 3 628 | em 26.x só tem build **Fabric**. NeoForge só até 1.21.1 |
| LevelZ | 2 025 946 | NeoForge só na **26.3**, e o guião (FTB Quests) só existe em 26.1 |
| Mine and Slash | 65 459 | nada acima de 1.20.1 |
| Iron's Spells 'n Spellbooks | 6,2 M | nada em 26.x |
| Epic Fight | 4,1 M | nada em 26.x |
| Ars Nouveau | 4,1 M | nada em 26.x |
| Mana and Artifice | 103 119 | nada em 26.x |
| Origins | 3,2 M | nada em 26.x; o porte `Neo Origins` cobre 26.1 mas é raças |

Os mods grandes de RPG e de combate não deram o salto. A escolha real em 26.1 é
RPG Series mais Fabled Roots, e mais nada.

## 7. Custo técnico de uma portagem 1.20.1 Forge para 26.1 NeoForge

- Carregador: API do Forge para NeoForge, barramento de eventos, rede, configs.
- Render: o pipeline mudou em 1.21.5 e os modelos de item em 1.21.4.
- Dados: receitas, loot e advancements passam a codecs. O `forge:conditional` que
  mata a receita do olho de ender deixa de existir e a tranca teria de ser
  reescrita.
- Mixins e access transformers a rever um a um.

Um addon de 40 ficheiros são dias ou semanas. Os grandes de conteúdo são meses.

## 8. Veredicto

- **Não há conversão deste pack.** 99 dos 270 itens não têm build para 26.1, e são
  os chefes e as dimensões que lhe dão identidade: Mowzie's Mobs, L_Ender's
  Cataclysm, The Aether, Alex's Caves, Aquamirae, Bosses'Rise, BetterEnd,
  Unusual End. Dos 99, 62 têm código publicado e 37 não têm fonte nenhuma.
- **As classes não são o problema.** Em 26.1 há 14 classes legais e sem pedir
  autorização a ninguém: 4 oficiais mais 10 do `Fabled Roots`.
- **Um pack 26.1 novo é possível**, com o esqueleto do guião e das trancas, as 14
  classes e conteúdo escolhido de novo. Não é o ModpackBombom.

## 9. Mensagem para o autor (opcional)

O dono decidiu não enviar. Fica aqui registada a via legal que existiria, para o
caso de um dia ser precisa.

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

[o teu nome / link do pack]
```

## 10. O que não foi verificado

- Que a RPG Series oficial corra toda junta em 26.1. Ter ficheiro não é ter
  compatibilidade.
- Se o `Fabled Roots` presta. 20 mil downloads é pouco para um mod de classes.
- Se o autor responde, e em quanto tempo.
- Se o `forge:conditional` tem equivalente no NeoForge 26.1. Se não tiver, a
  tranca do olho de ender terá de ser reescrita com outro método.
