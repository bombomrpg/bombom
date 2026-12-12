# Progressão do ModpackBombom

Plano de conteúdo: níveis, atributos, quests e desbloqueio de dimensões.
Escrito a 2026-12-06. Este documento é o plano, não o estado. O estado vive na
nota do vault, `02 Projetos/ModpackBombom.md`.

## 1. Ponto de partida

Factos medidos no export `bombom-0.0.1`, não supostos:

- 263 itens: 230 mods, 6 shaders, 27 pacotes de textura. A lista está em
  `docs/mods.md`.
- 26 mods de criaturas e chefes, 21 de estruturas, 12 de classes e magia.
  Há conteúdo de sobra para encher uma progressão longa.
- **Zero conteúdo de progressão.** Não há FTB Quests, não há KubeJS, não há
  Game Stages. Não há um único ficheiro de quest.
- `Pufferfish's Skills` está instalado mas é só o motor: `overrides/config/puffish_skills`
  tem apenas um `config.json` com `{"version": 3, "show_warnings": true}`. Não
  existe skill tree nenhuma. O autor diz na página do mod que o mod sozinho não
  faz nada.
- **Zero dimensões modded.** Hoje: Overworld, Nether, End.

## 2. Decisões já tomadas

- Cinco tiers, todos fechados por chefes: Overworld, Nether, Twilight Forest,
  Aether, End. O End é o último, é o fim do pack.
- Duas dimensões novas: Twilight Forest e The Aether. Nada mais por agora.
- Guião em FTB Quests. Níveis e atributos no Pufferfish, não num mod novo de
  leveling.

## 3. A escada

Cada tier abre quando o anterior está fechado. O que fecha um tier são os
chefes obrigatórios desse tier, não uma lista de tarefas aleatórias.

### Tier 1: Overworld

O tier mais largo, porque é onde o pack tem mais conteúdo. Serve para ensinar
os sistemas: Better Combat, as classes RPG, a mesa de skills, a comida.

Chefes obrigatórios (medidos nos jars, confirmados):

- Bosses'Rise: infernal_dragon (Ashlord), kraken (Nerakyss), sandworm (Sirok),
  yeti (Skor).
- Mowzie's Mobs: ferrous_wroughtnaut, frostmaw, umvuthi.
- Aquamirae: captain_cornelia (Captain Cornelia).

Mini-chefes secundários (abrem side-quests, não fecham o tier):

- Mowzie's Mobs: naga.
- H's bosses: sand_warrior.

Secundários do Cataclysm (Overworld, para depois do tier 1): the_leviathan,
the_harbinger, maledictus, ancient_remnant, kobolediator.

A sequencia abaixo e a ordem de dificuldade crescente. Cada quest tem condition
(e o que desbloqueia) e reward (o que o jogador recebe). Ainda sem FTB Quests;
isto e o plano que vira quests no passo seguinte.

| # | Quest | Condition (abre quando) | Reward |
|---|-------|-------------------------|--------|
| T1-1 | Primeiros passos | Abrir o mundo pela primeira vez | Livro de guião do pack + primeiro ponto de atributo |
| T1-2 | Mesa de skills | Ter aberto o inventário | Desbloqueia a mesa de skills (Pufferfish) + 1 ponto de atributo |
| T1-3 | Primeiro chefe | Matar um monstro qualquer | 1 ponto de atributo + item de cura |
| T1-4 | Sandworm do deserto | Matar sandworm (sandworm_nest, deserto) | 2 pontos de atributo + recompensa de arena |
| T1-5 | Yeti da neve | Matar yeti (yeti_hideout, neve) | 2 pontos de atributo + equipamento de frio |
| T1-6 | Kraken do oceano | Matar kraken (kraken_ship, oceano profundo) | 2 pontos de atributo + recompensa de mar |
| T1-7 | Infernal Dragon | Matar infernal_dragon (dragon_tower) | 3 pontos de atributo + item de fogo |
| T1-8 | Ferrous Wroughtnaut | Matar ferrous_wroughtnaut (wrought_chamber) | 3 pontos de atributo + arma pesada |
| T1-9 | Frostmaw | Matar frostmaw (frostmaw_spawn) | 3 pontos de atributo + equipamento de gelo |
| T1-10 | Umvuthi, o Pássaro do Sol | Matar umvuthi (umvuthana_grove) | 3 pontos de atributo + item de sol |
| T1-11 | Capitã Cornelia | Matar captain_cornelia (pirate_outpost, oceano) | 3 pontos de atributo + recompensa de pirata |
| T1-12 | Fecho do tier 1 | Ter matado todos os chefes obrigatórios acima | Chave do Nether: `/advancement grant @p modpackbombom:tier2_nether` |

Abre: o Nether (tier 2).

### Tier 2: Nether

Chefes obrigatórios (medidos nos jars):

- Cataclysm: ignis (burning_arena, nether_wastes) — a confirmar em jogo.
- Cataclysm: netherite_monstrosity (soul_black_smith, Nether).
- Vanilla: Wither.

Abre: o Twilight Forest (tier 3).

| # | Quest | Condition | Reward |
|---|-------|-----------|--------|
| T2-1 | Entrar no Nether | Ter a chave do nether (conquista tier2_nether) | 1 ponto de atributo |
| T2-2 | Igni, o chefe do Nether | Matar ignis (burning_arena) | 3 pontos de atributo + equipamento de fogo |
| T2-3 | Monstruosidade de Netherite | Matar netherite_monstrosity (soul_black_smith) | 3 pontos de atributo + armadura de netherite |
| T2-4 | Wither | Invocar e matar o Wither | 4 pontos de atributo + estrela do nether |
| T2-5 | Fecho do tier 2 | Ter matado os 3 chefes obrigatórios | Chave do Twilight Forest: `/advancement grant @p modpackbombom:tier3_twilight` |

### Tier 3: Twilight Forest

A progressão do próprio Twilight Forest, que já é feita por ordem de chefes:
Naga, Twilight Lich, Hydra, Ur-Ghast, Alpha Yeti, Snow Queen. Aqui as quests não
inventam ordem, seguem a do mod.

| # | Quest | Condition | Reward |
|---|-------|-----------|--------|
| T3-1 | Entrar no Twilight Forest | Ter a chave do twilight (conquista tier3_twilight) | 1 ponto de atributo |
| T3-2 | Naga | Matar Naga | 2 pontos de atributo |
| T3-3 | Twilight Lich | Matar Twilight Lich | 3 pontos de atributo |
| T3-4 | Hydra | Matar Hydra | 3 pontos de atributo |
| T3-5 | Ur-Ghast | Matar Ur-Ghast | 4 pontos de atributo |
| T3-6 | Alpha Yeti | Matar Alpha Yeti | 4 pontos de atributo |
| T3-7 | Snow Queen | Matar Snow Queen | 4 pontos de atributo |
| T3-8 | Fecho do tier 3 | Ter matado todos os chefes do Twilight Forest | Chave do Aether: `/advancement grant @p modpackbombom:tier4_aether` |

Abre: o Aether (tier 4).

### Tier 4: Aether

Chefes: Slider, Valkyrie Queen, Sun Spirit. O Aether é curto e serve de
antecâmara do fecho: dá o equipamento e o nível que o End vai exigir.

| # | Quest | Condition | Reward |
|---|-------|-----------|--------|
| T4-1 | Entrar no Aether | Ter a chave do aether (conquista tier4_aether) | 1 ponto de atributo |
| T4-2 | Slider | Matar Slider | 3 pontos de atributo |
| T4-3 | Valkyrie Queen | Matar Valkyrie Queen | 3 pontos de atributo |
| T4-4 | Sun Spirit | Matar Sun Spirit | 4 pontos de atributo |
| T4-5 | Fecho do tier 4 | Ter matado os 3 chefes do Aether | Chave do End: `/advancement grant @p modpackbombom:tier5_end` + 20 olhos de ender |

Abre: o End (tier 5).

### Tier 5: End

O último tier, e o fim do modpack. Chefes: o Ender Guardian do Cataclysm na
cidadela, e o Ender Dragon como derradeiro, com o YUNG's Better End Island a
mudar a arena. Matar o dragão fecha o pack: é a vitória do Minecraft, e depois
dele não há outra dimensão para abrir.

| # | Quest | Condition | Reward |
|---|-------|-----------|--------|
| T5-1 | Entrar no End | Ter a chave do end (conquista tier5_end) | 1 ponto de atributo |
| T5-2 | Ender Guardian | Matar cataclysm:ender_guardian (ruined_citadel, End) | 4 pontos de atributo |
| T5-3 | Ender Dragon | Matar o Ender Dragon | 6 pontos de atributo + vitória do pack |
| T5-4 | Pós-jogo | Ter matado o dragão | Título de campeão + pontos de atributo livres |

Abre: nada. O que sobra depois do dragão é pós-jogo opcional.

## 4. O jogador

### Nível e atributos

Cinco atributos, um ponto por nível:

| Atributo | O que faz |
|---|---|
| Força | Dano de corpo a corpo e de arma pesada |
| Destreza | Velocidade de ataque, alcance e dano de arco |
| Constituição | Vida máxima e resistência a dano |
| Inteligência | Dano de feitiço e recarga de feitiço |
| Fé | Cura, duração de efeito e dano sagrado |

Níveis por tier, para o jogador não passar o tier 1 a nível 40:

| Tier | Níveis | Total de pontos |
|---|---|---|
| 1 Overworld | 1 a 15 | 15 |
| 2 Nether | 16 a 25 | 25 |
| 3 Twilight Forest | 26 a 35 | 35 |
| 4 Aether | 36 a 48 | 48 |
| 5 End | 49 a 60 | 60 |

Um ponto extra a cada cinco níveis, para haver escolhas que doem. O tecto é 60 e
o tecto de cada atributo é 20.

### De onde vem a experiência

O XP tem de vir de ações de qualquer mod, não só de matar. As fontes, por ordem
de peso:

1. Matar criatura, com peso maior nos chefes.
2. Quebrar minério.
3. Craftar item novo (primeira vez apenas, para não haver farm de bancada).
4. Completar uma quest do FTB Quests.
5. Descobrir estrutura nova.
6. Pescar e cozinhar, em peso baixo.

O detalhe que faz isto funcionar com 263 mods: as fontes usam tags
(`#forge:ores`, `#minecraft:bosses` não existe, por isso entidade a entidade),
não listas de IDs de vanilla.

### Onde os atributos vivem

O `Pufferfish's Skills` já traz o que é preciso: a documentação do mod lista, nos
rewards, um tipo `attribute` que aplica modificadores de atributo do jogo. Não é
preciso o `Pufferfish's Attributes`, que existe no Modrinth mas não tem projeto
no CurseForge (o slug `attributes` lá é outro mod, de 2018). Uma dependência a
menos.

A árvore gasta os pontos e o reward `attribute` aplica o valor. Tudo JSON em
`config/puffish_skills/`, recarregável com `/reload`.

Três categorias de árvore, alinhadas com o pack:

- **Combate:** dano, alcance, esquiva (fala com o Combat Roll e o Better Combat).
- **Ofícios:** mineração, agricultura, cozinha, encantamento.
- **Arcano:** feitiços, mana, runas (fala com o Spell Engine e o Runes).

Cada categoria tem um tier máximo e abre com o tier do mundo:
`/puffish_skills category lock` e `unlock` fazem isto sem código.

## 5. As quests

Um capítulo do FTB Quests por tier, mais três capítulos laterais que nunca
fecham:

- **Guia:** o primeiro capítulo, obrigatório, ensina a abrir a mesa de skills,
  a ver os atributos e a ler o livro.
- **Tier 1 a 5:** um por dimensão (quests T1-1 a T5-4 acima).
- **Chefes opcionais:** tudo o que não é obrigatório, para não haver um jogador
  preso num chefe que não consegue matar.
- **Ofícios:** agricultura, cozinha, encantamento, colecções.
- **Pós-jogo:** metas depois de matar o Ender Dragon.

### Capítulo: Chefes opcionais

Estes nunca bloqueiam a progressão principal; dão pontos de atributo e itens
extra para quem os quiser enfrentar.

| # | Quest | Condition | Reward |
|---|-------|-----------|--------|
| OPT-1 | Naga (Mowzie, minichefe) | Ter matado o primeiro chefe do tier 1 | 1 ponto de atributo |
| OPT-2 | Sand Warrior (H's bosses, minichefe) | Ter visitado o deserto | 1 ponto de atributo |
| OPT-3 | The Leviathan (Cataclysm, oceano) | Ter entrado no Nether | 2 pontos de atributo |
| OPT-4 | The Harbinger (Cataclysm, caverna) | Ter entrado no Nether | 2 pontos de atributo |
| OPT-5 | Maledictus (Cataclysm, neve) | Ter entrado no Nether | 2 pontos de atributo |
| OPT-6 | Ancient Remnant (Cataclysm, deserto) | Ter entrado no Nether | 2 pontos de atributo |
| OPT-7 | Kobolediator (Cataclysm, minichefe, deserto) | Ter entrado no Nether | 1 ponto de atributo |
| OPT-8 | Scylla (Cataclysm, oceano) | A confirmar em jogo | 2 pontos de atributo |
| OPT-9 | The Prowler (Cataclysm) | A confirmar em jogo | 2 pontos de atributo |
| OPT-10 | The Watcher (Cataclysm) | A confirmar em jogo | 2 pontos de atributo |
| OPT-11 | Wadjet (Cataclysm, minichefe) | A confirmar em jogo | 1 ponto de atributo |
| OPT-12 | Atlatitan (Alex's Caves) | A confirmar em jogo | 2 pontos de atributo |
| OPT-13 | Relicheirus (Alex's Caves) | A confirmar em jogo | 2 pontos de atributo |
| OPT-14 | Luxtructosaurus (Alex's Caves) | A confirmar em jogo | 3 pontos de atributo |
| OPT-15 | Maze Mother (Aquamirae) | A confirmar em jogo | 2 pontos de atributo |
| OPT-16 | Shipbreaker (Aquamirae) | A confirmar em jogo | 2 pontos de atributo |
| OPT-17 | Pirate Captain (Bosses'Rise, minichefe) | A confirmar em jogo | 1 ponto de atributo |

### Capítulo: Ofícios

| # | Quest | Condition | Reward |
|---|-------|-----------|--------|
| CRAFT-1 | Primeiro minério | Quebrar um minério | 1 ponto de atributo |
| CRAFT-2 | Primeiro craft | Craftar um item pela primeira vez | 1 ponto de atributo |
| CRAFT-3 | Agricultura | Plantar e colher uma cultura | 1 ponto de atributo |
| CRAFT-4 | Cozinha | Cozinhar um alimento | 1 ponto de atributo |
| CRAFT-5 | Encantamento | Encantar um item | 1 ponto de atributo |
| CRAFT-6 | Colecção de estruturas | Visitar 5 estruturas diferentes | 2 pontos de atributo |

### Capítulo: Pós-jogo

| # | Quest | Condition | Reward |
|---|-------|-----------|--------|
| POST-1 | Todas as classes ao máximo | Ter gasto todos os 60 pontos de atributo | Título de mestre |
| POST-2 | Coleção completa | Ter obtido um item de cada chefe | Item de exibição |
| POST-3 | Pós-End | Ter matado o Ender Dragon e explorado o End | Pontos de atributo livres |

Tipos de tarefa a usar, por esta ordem de preferência: matar (kill), obter item,
conquista (advancement), estrutura visitada, dimensão visitada. Evitar tarefas
que peçam quantidades grandes de itens raros: transformam o pack em grinding.

Recompensas: XP, pontos de atributo, e as chaves de dimensão. Nunca diamantes
como recompensa genérica, isso esvazia a economia.

Estimativa: 60 a 80 quests para os cinco tiers. É uma estimativa, não uma
medição.

## 6. Como as dimensões fecham

O FTB Quests sozinho não tranca dimensões. A peça que falta é o
`Advancement Portals`, que tranca qualquer dimensão atrás de conquistas e fala
com FTB Quests e FTB Teams.

O circuito, para cada dimensão:

1. A quest do último chefe do tier anterior tem como recompensa um comando:
   `/advancement grant @p modpackbombom:tier2_nether`.
2. O `Advancement Portals` tem o Nether trancado à espera dessa conquista.
3. O jogador entra no portal e passa, porque a conquista já lá está.

Vantagem: se o jogador perder o progresso das quests, a conquista fica e a
dimensão não fecha outra vez. E funciona em servidor com FTB Teams.

As duas dimensões modded entram por portal normal, Twilight Forest pelo seu e
Aether pelo seu. O End tem duas trancas, e precisa das duas:

1. **A entrada.** O portal do End é vanilla e o jogador pode construí-lo cedo,
   por isso é ele que precisa mesmo do `Advancement Portals` trancado à espera
   da conquista do Aether. Sem isto, o último tier podia ser saltado.
2. **O olho de ender.** Sem olho não se acende o portal, e sem portal não há
   entrada. O olho nunca foi craftável neste pack: um datapack substitui a
   receita vanilla por um `forge:conditional` vazio e limpa o olho das 9 loot
   tables que o davam (7 baús do BetterEnd, o `gloopy_urn` do Unusual End e o
   `crystal_skeleton` do Realm RPG: Skeletons, o único que cai no Overworld).
   O Paxi carrega esse datapack de `overrides/config/paxi/datapacks`.

Os olhos passam a ser recompensa, não artesanato: a quest que fecha o Aether dá
20, que chegam para os 12 quadros do portal e para os lançamentos que localizam
a fortaleza, porque cada lançamento tem 80% de se perder. O gate e o presente
saem do mesmo sítio, e não há como haver um sem o outro.

Isto tranca sobrevivência, não criativo. Em criativo o olho está no inventário
e o jogador voa até ao portal; nenhum datapack muda isso.

### Construído a 2026-12-07

As quatro trancas existem e estão na instância. As conquistas vivem no datapack
`bombom-gates`, em `data/modpackbombom/advancements/`, com o critério
`minecraft:impossible`: só o comando da quest as concede. A config
`overrides/config/advancement_portals-common.toml` exige-as assim:

| Dimensão | Conquista que abre |
|---|---|
| `minecraft:the_nether` | `modpackbombom:tier2_nether` |
| `twilightforest:twilight_forest` | `modpackbombom:tier3_twilight` |
| `aether:the_aether` | `modpackbombom:tier4_aether` |
| `minecraft:the_end` | `modpackbombom:tier5_end` |

O `operatorsBypassGates` está a **false**, senão quem joga com cheats (operador)
passava as trancas sem dar por elas. O `creativePlayersBypassGates` fica a true,
para o criativo servir para construir.

Tudo gerado por `.backups/gerar-trancas.py`. Não se editam estes ficheiros à mão.

**Provado em jogo a 2026-12-07.** Com o mundo de teste, o Nether barrou a
passagem e abriu depois do `/advancement grant @s only modpackbombom:tier2_nether`.
O log confirma a leitura da config: `Loaded 4 dimension gate(s) containing 4
unique advancements`, e a partilha de conquistas por FTB Teams ficou activa.

Duas armadilhas que o teste revelou e que ficam registadas:

1. **O jogo reescreve a config ao arrancar.** Se a config do pack e a da instância
   divergirem, quem ganha é a do jogo. O `sincronizar-instancia.py` passou a
   comparar conteúdo para apanhar isto.
2. **Config só é lida no arranque.** `/reload` recarrega data packs e conquistas,
   não configs. Mudar uma tranca obriga a fechar e abrir o jogo.

## 7. Mods a instalar

Todos 1.20.1 Forge. A instalação é pelo launcher da CurseForge, na instância,
seguida de um export novo para `bombom-0.0.2`. Não se escreve à mão no
`manifest.json`: sem chave da API do CurseForge não há como confirmar o
`fileID`, e um `fileID` errado quebra a instalação do pack inteiro.

| Mod | Porque entra |
|---|---|
| FTB Quests | O guião e os capítulos |
| FTB Teams | Progressão de equipa nas quests |
| FTB Library | Dependência dos dois acima |
| Advancement Portals | Trancar dimensões atrás de conquistas |
| Paxi | Ler o datapack que mata a receita do olho de ender |
| Twilight Forest | Tier 3 |
| The Aether | Tier 4 |

Dependências verificadas: o Aether pede o Curios, que o pack já tem, e traz o
Cumulus embutido no jar. O Twilight Forest não pede nada. O FTB Quests pede o
FTB Library e o FTB Teams. Nenhuma outra linha entra por adivinhar.

IDs confirmados nas páginas do CurseForge (versão 1.20.1, Forge, release):

| Mod | projectID | fileID | Ficheiro |
|---|---:|---:|---|
| FTB Quests | 289412 | 8078538 | ftb-quests-forge-2001.4.22.jar |
| FTB Teams | 404468 | 7499810 | ftb-teams-forge-2001.3.2.jar |
| FTB Library | 404465 | 8226927 | ftb-library-forge-2001.2.13.jar |
| Advancement Portals | 1107136 | 8397623 | advancement_portals-3.1.0-1.20.1 |
| Twilight Forest | 227639 | 5468648 | twilightforest-1.20.1-4.3.2508-universal.jar |
| The Aether | 255308 | 6134920 | aether-1.20.1-1.5.2-neoforge.jar (Forge e NeoForge) |

## 8. Ordem de trabalho

- **F0. Instalar e arrancar.** Os 6 mods, arrancar o jogo, confirmar que os 263
  itens antigos continuam a carregar. Sem isto, nada do resto conta.
- **F1. Atributos.** Os cinco atributos como rewards `attribute` e uma árvore
  mínima de um nó por atributo, para provar que o ponto chega ao jogo.
- **F2. Tier 1.** Capítulo 1 do FTB Quests completo, do primeiro pau ao último
  chefe obrigatório, com o gate do Nether a funcionar de ponta a ponta.
- **F3. Tiers 2 e 3.** Nether e Twilight Forest, com os chefes confirmados.
- **F4. Tiers 4 e 5.** Aether e o End, já com o formato provado. O End fecha o
  pack, por isso é o último capítulo a ser escrito.
- **F5. Laterais.** Chefes opcionais, ofícios e pós-jogo.

O F0 e o F2 são os que provam o conceito. Se o gate do Nether funcionar no F2, o
resto é repetição.

## 9. Riscos

- **Duas progressões dentro de uma.** O Twilight Forest tem ordem de chefes
  própria. Se as quests do pack pedirem outra ordem, o jogador fica preso.
  Solução: no tier 3, o pack não impõe ordem, só regista.
- **Conflito de teclas e de atributos.** O Better Combat e o Combat Roll já
  mexem em alcance e velocidade de ataque. O atributo Destreza tem de ser
  testado contra eles, não somado às cegas.
- **Chefes sem ID confirmado.** Quatro mods do tier 1 têm nomes de chefe que eu
  não verifiquei. Cada quest desses é escrita depois de confirmar o ID no jogo.
- **Peso do pack.** 269 itens e 8 GB de RAM recomendada. Duas dimensões e três
  bibliotecas novas aproximam o pack do limite do que um PC médio aguenta.
- **O ficheiro de quests é SNBT.** Um erro de sintaxe e o capítulo não carrega.
  Testar com `/reload` e com o log aberto, nunca às cegas.

## 10. Fora deste plano

- Publicar no CurseForge.
- Balanceamento fino de dano e de vida dos chefes.
- Traduções.
- Um sexto tier com uma terceira dimensão. Fica para depois de o quinto estar
  a funcionar em jogo.
