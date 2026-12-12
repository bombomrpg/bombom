# Sidequests: Bountiful e Realm RPG: Quests & Rewards

Plano para o pack `bombom-0.0.3` (Minecraft 1.20.1, Forge 47.4.28, Java 17).
Escrito a 2026-12-09 a partir do estado real do pack, dos jars da instância e da
API do CurseForge. **Nada foi alterado no pack nem na instância**: este documento
é só o plano.

## Resumo em três linhas

- **Bountiful já está no pack e a correr.** Está no `manifest.json`
  (`projectID 309516`, `fileID 5937417`, `required: true`), o jar
  `Bountiful-6.0.4+1.20.1-forge.jar` está na instância e o `latest.log` mostra o
  mod a registar os quadros de contratos nas aldeias. Não há nada a instalar.
  Falta só configurar/integrar.
- **Realm RPG: Quests & Rewards não está no pack nem na instância**, mas o jar
  `realmrpg_quests-0.1.1-forge-1.20.1.jar` (958 KB, `fileID 5388398`) está em
  `.backups\jars-manuais\`, que é o ficheiro mais recente que existe para 1.20.1
  Forge. A config do mod (`overrides\config\realmrpg\quests\`) já viaja no pack.
- **Não é preciso o owner descarregar nada da CurseForge.** Ver secção 5.

## 1. O que cada mod faz

### Bountiful — 6.0.4+1.20.1 (Ejektaflex, `projectID 309516`)

Quadros de contratos ("bounty boards") em aldeias. Cada quadro tem um **decreto**
que decide o que oferece:

- **Objetivos** (`bounty_pools/*_objs.json`): entregar X de um item, num
  intervalo de quantidades. Cada entrada tem `type`, `content` (id do item),
  `amount {min,max}` e `unitWorth` (quanto vale em "valor" para calcular a
  recompensa).
- **Recompensas** (`bounty_pools/*_rews.json`): itens com pesos, raridade
  (`COMMON`…`EPIC`) e o mesmo `unitWorth`.
- **Decretos** (`bounty_decrees/<profissao>.json`): só listam nomes de pools por
  profissão — `farmer`, `fisherman`, `toolsmith`, `librarian`, `cleric`,
  `armorer`, `butcher`, `fletcher`, `leatherer`, `shepherd`, `mapper`,
  `inventor`, mais os pools "genéricos" `_all_objs`, `_all_rews`,
  `_metal_objs`, `_gardening_rews`, `_equip_rews`.
- Conteúdo registado no jar: bloco **`bountiful:bountyboard`**, itens
  **`bountiful:bounty`** (o contrato que o jogador leva) e **`bountiful:decree`**
  (aplica um decreto a um quadro).
- Os quadros entram nas aldeias por peça de jigsaw
  (`data/bountiful/structures/village/common/bounty_gazebo.nbt`), registada para
  plains, savanna, snowy, taiga e desert — o log confirma as cinco.
- **Tudo é data-driven e recarregável.** O mod lê pools e decretos de
  `data/bountiful/...` (datapacks) **e** de `config/bountiful/bounty_pools` e
  `config/bountiful/bounty_decrees`, como o próprio log diz:
  `Trying to load unloaded files from: config\bountiful\bounty_pools`.
- Config existente: `overrides\config\bountiful\bountiful.json` com
  `boardUpdateFrequency: 45`, `boardGenFrequency: 2`,
  `shouldBountiesHaveTimersAndExpire: true`, `maxNumRewards: 2`,
  `objectiveModifier: 0`, `showCompletionToast: true` e `dataPackExclusions`
  (que já exclui `bounty_pools/bountiful/example_pool`,
  `bounty_pools/*/another_example` e `bounty_decrees/other/*`).

### Realm RPG: Quests & Rewards — 0.1.1-forge-1.20.1 (NoCube, `projectID 1021783`)

Sistema de quests repetíveis estilo MMORPG, feito em MCreator:

- Estruturas novas no Overworld com **NPCs** (angler, cook, monster hunter)
  dentro; falar com o NPC dá uma quest gerada proceduralmente.
- **Diário de quests** (tecla `J`) e **overlay de seguimento** (tecla `K`);
  item `realmrpg_quests:quest_book`.
- Uma quest de cada vez; recusa-se no diário; o NPC não repete a mesma quest
  seguida; quests competitivas em multiplayer (quem entrega primeiro leva).
- **Conteúdo data-driven**: a definição das quests está em
  `config/realmrpg/quests/<npc>.json`, com 15 pares de blocos `_c1..` (comuns) e
  `_r1..` (raras). Tipos usados no ficheiro atual: `deliver`, `kill`, `catch`,
  `tillage`, `craft`, `crit`. Cada bloco aponta para
  `questTarget = realmrpg_quests:quests/<npc>/<nome>` (uma **tag** de itens ou de
  entidades) e `questReward = realmrpg_quests:rewards/<...>` (uma **loot
  table**), o que quer dizer que **tanto os alvos como as recompensas se podem
  substituir por datapack**, sem tocar no jar (licença All Rights Reserved).
- Conquistas próprias, confirmadas dentro do jar:
  `realmrpg_quests:root`, `complete_quest`, `complete_10_quests`,
  `complete_100_quests`, `refuse_quest`, e as três do chefe sem cabeça.
  São o gancho natural para o FTB Quests verificar atividade **sem** rewards
  duplicados.
- Estruturas: 127 `.nbt` (casas de angler, casa do cook, etc.) mais 9 receitas,
  22 loot tables e 57 worldgen JSONs.
- Dependências declaradas no `mods.toml`: `loaderVersion="[47,)"`,
  `minecraft [1.20.1]`, e `geckolib` + `curios_api` (ambas opcionais no toml,
  mas a CurseForge lista-as como obrigatórias). **As duas já estão na instância**
  (`geckolib-forge-1.20.1-4.8.4.jar`, `curios-forge-5.14.1+1.20.1.jar`).

## 2. Compatibilidade com 1.20.1 / Forge 47.4.28

| Verificação | Bountiful 6.0.4 | Realm RPG 0.1.1 |
|---|---|---|
| Versões do ficheiro na CurseForge | só 1.20.1 Forge | só 1.20.1 Forge |
| Último ficheiro para 1.20.1 | **6.0.4 (5937417), 2024-11-25** — é o que temos | **0.1.1 (5388398), 2024-05-31** — é o que temos |
| Dependências | `kotlinforforge 4.12.0` ✓ na instância, `Kambrik 6.1.1` ✓ na instância | GeckoLib ✓, Curios ✓ |
| Já carregou neste pack | **sim**, provado no `latest.log` (2026-12-09) | nunca carregou aqui |
| Risco de conflito conhecido | nenhum; só gere as próprias peças de aldeia | adiciona estruturas e worldgen ao Overworld (convive com Terralith/lithostitched; esperar avisos de jigsaw, não erros) |

Notas de compatibilidade que valem para o pack:

- Bountiful **não** tem qualquer integração com o FTB Quests, e o Realm RPG
  também não. Não há tarefa "bounty" nem "npc" no FTB Quests — a ligação faz-se
  pelos itens e pelas conquistas dos dois mods (secção 3).
- Tipos de tarefa realmente disponíveis no FTB Quests instalado
  (`ftb-quests-forge-2001.4.22.jar`), lidos do jar:
  `item`, `fluid`, `forge_energy`, `xp`, `checkmark`, `advancement`, `biome`,
  `dimension`, `kill`, `stat`, `observation`, `stage`, `custom`, `location`,
  `structure`. **Não existe** `structure` para templates de jigsaw — o
  `StructureTask` procura estruturas do registo `worldgen/structure`, e nem o
  quadro do Bountiful nem as casas do Realm RPG estão lá (são peças de jigsaw).
  Por isso o plano usa item/conquista/checkmark, que são detetáveis.
- O Realm RPG vai dar **mais uma** loot table com o olho de ender? **Não.**
  Varrido o jar inteiro a 2026-12-09: das 22 loot tables (incluindo as de
  `loot_tables/rewards/`), **nenhuma** menciona `ender_eye`. A tranca do
  `bombom-gates` não é afetada e o `.backups\gerar-datapack-olho.py` fica como
  está.

## 3. Plano de integração

Filosofia: **o FTB Quests é o índice, os dois mods são o conteúdo.** O FTB
Quests não passa a controlar quests do Realm RPG (não consegue) nem bounties do
Bountiful (não consegue). Serve para (a) apresentar as duas atividades, (b)
marcar progresso com o que é detetável, (c) dar recompensas do pack sem duplicar
as dos mods, e (d) nunca bloquear a progressão dos tiers.

### Fase 1 — Ligar os dois mods à progressão com um capítulo novo do FTB Quests

Capítulo: `sidequests.snbt`, `order_index: 5` (depois dos cinco tiers),
`id: "C1D2E3F405162738"`, `title: "Sidequests - Contratos e Encontros"`,
`icon: "minecraft:writable_book"`. Sem dependências vindas dos tiers 1-5, e
nenhum tier depende dele: é opcional por construção.

Duas colunas dentro do capítulo:

**Coluna A — Contratos (Bountiful), x = 0**

| Id da quest | Título | Tarefa | Recompensa |
|---|---|---|---|
| `5D0E1F2A3B4C5D60` | O quadro de contratos | `checkmark` (o jogador procura uma aldeia e confirma) | 8 esmeraldas + `bountiful:decree` |
| `5D0E1F2A3B4C5D61` | Primeiro contrato | `item` `bountiful:bounty` ×1, `consume_items: false` | 1 baú de loot do pack (`minecraft:loot_table` não existe como reward: usar itens) |
| `5D0E1F2A3B4C5D62` | Contratos a sério | `stat` — `minecraft:custom` / `minecraft:talked_to_villager` ou contagem de contratos entregues, a validar em jogo | XP 200 |

**Coluna B — Encontros (Realm RPG), x = 6**

| Id da quest | Título | Tarefa | Recompensa |
|---|---|---|---|
| `6E1F2A3B4C5D6E70` | Um NPC pelo mundo | `item` `realmrpg_quests:quest_book` ×1 | XP 100 |
| `6E1F2A3B4C5D6E71` | Primeira quest concluída | `advancement` `realmrpg_quests:complete_quest` | 16 esmeraldas |
| `6E1F2A3B4C5D6E72` | Dez quests | `advancement` `realmrpg_quests:complete_10_quests` | item raro do pack (a decidir pelo owner) |
| `6E1F2A3B4C5D6E73` | Cem quests | `advancement` `realmrpg_quests:complete_100_quests` | XP 1000 |

Todas as tarefas acima foram escolhidas por existirem de facto: os três ids de
conquista foram lidos do jar do Realm RPG, e os itens `bountiful:bounty`,
`bountiful:decree`, `bountiful:bountyboard`, `realmrpg_quests:quest_book` estão
registados nos respetivos `BountifulContent.class` e nas tags do jar.

Esta fase não tem risco: é só ficheiros SNBT do FTB Quests.

### Fase 2 — Bounties com a cara do pack (datapack próprio)

Criar um datapack novo, ao lado do `bombom-gates`, carregado pelo Paxi:

`overrides/config/paxi/datapacks/bombom-sidequests/`

```
pack.mcmeta                        (pack_format 15, "ModpackBombom: sidequests")
data/bombom/bounty_pools/pack_objs.json
data/bombom/bounty_pools/pack_rews.json
data/bombom/bounty_decrees/pack.json
data/bombom/loot_tables/sidequests/*.json      (recompensas do FTB Quests, se se quiser loot em vez de itens fixos)
data/realmrpg_quests/tags/items/quests/...     (só se for preciso alargar alvos do Realm RPG)
```

Conteúdo pensado:

- `pack_objs.json`: objetivos com itens que o pack já produz e que hoje não
  interessam a ninguém — peixe do Aquaculture, pratos do Farmer's Delight,
  lingotes do Aether/Cataclysm, materiais do BetterEnd, minérios do Create.
  `unitWorth` baixo para os comuns, alto para os de tier alto.
- `pack_rews.json`: recompensas em esmeraldas + itens do pack (não em itens do
  Realm RPG, para os dois sistemas não se contaminarem).
- `pack.json`: decreto que lista `pack_objs` em `objectives` e `pack_rews` +
  `_all_rews` em `rewards`. **Não** usar a pasta `other/`, que o
  `dataPackExclusions` do `bountiful.json` já manda ignorar; `bombom/` passa.
- Como o datapack entra pelo Paxi, muda-se com `/reload` e não obriga a reiniciar
  o jogo (ao contrário das configs do Advancement Portals).

Risco a validar em jogo: o decreto novo tem de aparecer como item aplicável a um
quadro. Se o mod só aceitar decretos das suas pools, cai-se no plano B (Fase 2b):
mudar `dataPackExclusions` para `[]` no `bountiful.json` e pôr as pools em
`config/bountiful/bounty_pools/bountiful/` como ficheiros próprios.

### Fase 3 — Afinar as quests do Realm RPG ao pack (opcional, mais invasiva)

Só depois de o mod correr e ser jogado:

- Nos três ficheiros `overrides\config\realmrpg\quests\{angler,cook,monster_hunter}.json`,
  trocar `questReward_c*`/`questReward_r*` de
  `realmrpg_quests:rewards/...` para `bombom:rewards/...` (loot tables nossas, no
  datapack da Fase 2). Ganha-se controlo das recompensas sem tocar no jar nem
  nos ficheiros do mod.
- Alargar alvos (tags `realmrpg_quests:quests/<npc>/<nome>`) com itens do pack,
  por override de tag no datapack. Exemplo já feito pelo próprio mod: a tag
  `angler/baits` inclui `aquaculture:minnow` e `aquaculture:worm` — ou seja, o
  autor já pensou em packs com Aquaculture.
- Mexer em `timeBeforeNextQuest` (100), `commonQuestCount`/`rareQuestCount` e
  `questExp_*` para o esforço bater certo com o dos tiers.

**Não fazer** nesta fase: criar NPCs novos. Isso exigiria itens/estruturas
novos (impossível sem o código-fonte do mod, que é MCreator e All Rights
Reserved).

### O que fica de fora, de propósito

- Nenhum tier 1-5 passa a depender das sidequests, e nenhuma sidequest dá
  avanço de tier, olho de ender ou item de tranca. A progressão do pack fica
  como está (`docs/progression.md`).
- `config/bountiful/bountiful.json` mantém os valores do autor na Fase 1. Só se
  mexe em `boardUpdateFrequency`/`shouldBountiesHaveTimersAndExpire` se o owner
  achar os contratos lentos ou stressantes.

## 4. Ficheiros a criar / modificar em `bombom-0.0.3\overrides\`

### Criar

| Ficheiro | Fase | Nota |
|---|---|---|
| `mods\realmrpg_quests-0.1.1-forge-1.20.1.jar` | 1 | cópia de `.backups\jars-manuais\`; mesmo tratamento do Advancement Portals e do Aether |
| `config\ftbquests\chapters\sidequests.snbt` | 1 | capítulo novo, `order_index: 5` |
| `config\ftbquests\quests\side_1.snbt` … `side_7.snbt` | 1 | uma quest por ficheiro, como nos tiers |
| `config\paxi\datapacks\bombom-sidequests\pack.mcmeta` | 2 | `pack_format: 15` |
| `config\paxi\datapacks\bombom-sidequests\data\bombom\bounty_pools\pack_objs.json` | 2 | objetivos |
| `config\paxi\datapacks\bombom-sidequests\data\bombom\bounty_pools\pack_rews.json` | 2 | recompensas |
| `config\paxi\datapacks\bombom-sidequests\data\bombom\bounty_decrees\pack.json` | 2 | decreto |
| `config\paxi\datapacks\bombom-sidequests\data\bombom\loot_tables\sidequests\*.json` | 2/3 | recompensas |

### Modificar

| Ficheiro | Fase | O que muda |
|---|---|---|
| `config\ftbquests\lang\pt_br.snbt` | 1 | acrescentar `chapter.C1D2E3F405162738.title`, `quest.<id>.title`, `.quest_subtitle`, `.quest_desc` das 7 quests |
| `config\bountiful\bountiful.json` | 2b | só se a Fase 2 falhar: `dataPackExclusions: []` |
| `config\realmrpg\quests\angler.json` | 3 | `questReward_*` → `bombom:rewards/...` |
| `config\realmrpg\quests\cook.json` | 3 | idem |
| `config\realmrpg\quests\monster_hunter.json` | 3 | idem |

### Não tocar

- `bombom-0.0.3\manifest.json` — o Bountiful já lá está; o Realm RPG entra como
  jar local, como o Advancement Portals e o Aether.
- `config\paxi\datapacks\bombom-gates\` e os scripts que o geram
  (`tools\gerar-datapack-olho.py`, e o antigo `.backups\gerar-trancas.py`).
- `config\advancement_portals-common.toml` e as conquistas
  `modpackbombom:tier*`.
- `bombom-0.0.3\overrides\config\` de outros mods, `options.txt`, `modlist.html`.

⚠ **Armadilha encontrada:** `gerar-trancas.py` ainda aponta para o layout antigo
(`E:\Workspace\Projects\ModpackBombom\bombom-0.0.2`, quando o pack ainda não era
`pack/`). Esse script é um de uso único e vive em `.backups/`, fora do git; se
alguém o correr outra vez, escreve na pasta errada e o datapack do olho fica
desatualizado. A versão em uso, `tools\gerar-datapack-olho.py`, já resolve a
raiz do repo a partir da própria localização. Quem mexer no datapack usa a de
`tools/`.

## 5. Downloads manuais do owner

**Nenhum.** O estado real:

| Mod | O que existe hoje | Falta fazer |
|---|---|---|
| Bountiful 6.0.4 | no `manifest.json` (`309516`/`5937417`), jar na instância, mod a correr em jogo | nada |
| Realm RPG: Quests & Rewards 0.1.1 | só o jar em `.backups\jars-manuais\realmrpg_quests-0.1.1-forge-1.20.1.jar` (958 KB) | copiar o jar para `bombom-0.0.3\overrides\mods\` e espelhar na instância |

Se o ficheiro de `.backups\jars-manuais\` se perder, o owner descarrega **este**
e mais nenhum (página do ficheiro, escolher 1.20.1 / Forge):

- Realm RPG: Quests & Rewards — `realmrpg_quests-0.1.1-forge-1.20.1.jar`
  (`fileID 5388398`)
  <https://www.curseforge.com/minecraft/mc-mods/realm-rpg-quests-rewards/files/5388398>
  → guardar em `bombom-0.0.3\overrides\mods\`
- Bountiful (só se a instância for refeita de zero):
  `Bountiful-6.0.4+1.20.1-forge.jar` (`fileID 5937417`)
  <https://www.curseforge.com/minecraft/mc-mods/bountiful/files/5937417>
  → o launcher instala sozinho, porque está no manifest. Se falhar, guardar em
  `bombom-0.0.3\overrides\mods\`.

Download automático pela API continua bloqueado (All Rights Reserved nos dois,
"third-party distribution disabled"), por isso o OffPrism não os vai buscar. É
exatamente o mesmo caso dos 6 mods já resolvidos por jar local.

## 6. Próximos passos, por ordem

1. ~~Varrer o jar do Realm RPG à procura de olho de ender~~ — **feito a
   2026-12-09**: nenhuma das 22 loot tables dá `minecraft:ender_eye`. A tranca do
   `bombom-gates` não é tocada e não há nada a acrescentar ao
   `.backups\gerar-datapack-olho.py`.
2. **Copiar o jar para `overrides\mods\`** e correr
   `python .backups\gerar-zip.py`. O `CHANGELOG.md` ganha um parágrafo na 0.0.3 a
   justificar o jar local (regra do `AGENTS.md`).
3. **Espelhar na instância**: `python .backups\sincronizar-instancia.py` tem de
   dizer `EM SINCRONIA`, e depois `--aplicar` se for preciso.
4. **Arrancar o jogo e provar**: o `latest.log` tem de listar
   `realmrpg_quests 0.1.1` na lista de mods, não pode haver
   `Missing or unsupported mandatory dependencies`, e o criativo tem de mostrar
   os itens `realmrpg_quests:quest_book` na JEI. Numa vila, confirmar o quadro do
   Bountiful (já provado) e, num mundo novo, procurar uma casa de NPC do Realm
   RPG.
5. **Fase 1 do FTB Quests** (capítulo + 7 quests + lang pt-br), `/reload` não
   chega para as configs do FTB Quests: validar dentro do jogo com `J` do FTB
   Quests aberto, e confirmar que as 7 quests aparecem e que o capítulo não
   bloqueia nada.
6. **Fase 2** (datapack de bounties do pack): aplicar, `/reload` e verificar no
   log `Trying to load unloaded files from: config\bountiful\bounty_pools` sem
   erros de parse ao lado; pegar num contrato de um quadro e confirmar que os
   objetivos novos aparecem.
7. **Fase 3** só se o owner quiser recompensas afinadas; é config, e o ficheiro
   a mexer é o do mod, portanto entra no changelog.
8. **Fechar**: `python .backups\gerar-zip.py`, `CHANGELOG.md`, nota do vault
   `02 Projetos\ModpackBombom.md`, e o item 238 do Orca passa de *planned* a
   *done* (ou fica *planned* com a Fase 2/3 pendente).
