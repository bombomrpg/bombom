# Fase 1 das sidequests: relatório

Executado a 2026-12-09 sobre o pack `bombom-0.0.3` (Minecraft 1.20.1, Forge
47.4.28). Fase 1 do plano em `docs/sidequests.md`: ligar o Bountiful e o Realm
RPG ao FTB Quests com um capítulo novo e sete quests. Nada foi corrido em jogo,
nenhum mundo foi aberto e nada foi sincronizado com a instância.

## Ficheiros criados

| Ficheiro (dentro de `bombom-0.0.3\`) | Bytes | O que é |
|---|---|---|
| `overrides\mods\realmrpg_quests-0.1.1-forge-1.20.1.jar` | 981 055 | cópia de `.backups\jars-manuais\`, SHA1 igual (`72aee7d0…`) |
| `overrides\config\ftbquests\chapters\sidequests.snbt` | 1 143 | capítulo novo |
| `overrides\config\ftbquests\quests\side_1.snbt` | 744 | quest 1 |
| `overrides\config\ftbquests\quests\side_2.snbt` | 836 | quest 2 |
| `overrides\config\ftbquests\quests\side_3.snbt` | 595 | quest 3 |
| `overrides\config\ftbquests\quests\side_4.snbt` | 580 | quest 4 |
| `overrides\config\ftbquests\quests\side_5.snbt` | 601 | quest 5 |
| `overrides\config\ftbquests\quests\side_6.snbt` | 622 | quest 6 |
| `overrides\config\ftbquests\quests\side_7.snbt` | 546 | quest 7 |

## Ficheiro modificado

| Ficheiro | O que mudou |
|---|---|
| `overrides\config\ftbquests\lang\pt_br.snbt` | acrescentadas as entradas do capítulo (`chapter.C1D2E3F405162738.title` e `.chapter_subtitle`), das 7 quests (`title`, `quest_subtitle`, `quest_desc`) e das 7 tarefas (`task.<id>.title`). O resto do ficheiro não mudou: 136 linhas antes, 148 entradas agora. |

## Capítulo

`sidequests.snbt`, id `C1D2E3F405162738`, título "Sidequests - Contratos e
Encontros", icon `minecraft:writable_book`, `order_index: 5` (a seguir aos cinco
tiers), `group: ""`, sem `dependencies`. Duas colunas: A (Bountiful) em `x = 0`
e B (Realm RPG) em `x = 6`. A primeira quest de cada coluna não depende de nada,
portanto nenhum tier é exigido e nenhum tier depende disto.

## Conteúdo das sete quests

Coluna A, Bountiful, ícones `bountiful:*`:

| Ficheiro | Id | Título (pt-BR) | Tarefa | Recompensa |
|---|---|---|---|---|
| `side_1` | `5D0E1F2A3B4C5D60` | O quadro de contratos | `checkmark` (o jogador confirma que encontrou o quadro) | 8 esmeraldas + 1 `bountiful:decree` |
| `side_2` | `5D0E1F2A3B4C5D61` | Primeiro contrato | `item` `bountiful:bounty` ×1, `consume_items: false` | 8 `farmersdelight:cooked_bacon` + 2 `farmersdelight:hamburger` + 4 esmeraldas |
| `side_3` | `5D0E1F2A3B4C5D62` | Contratos a sério | `stat` `minecraft:talked_to_villager`, `value: 10` | XP 200 |

Coluna B, Realm RPG:

| Ficheiro | Id | Título (pt-BR) | Tarefa | Recompensa |
|---|---|---|---|---|
| `side_4` | `6E1F2A3B4C5D6E70` | Um NPC pelo mundo | `item` `realmrpg_quests:quest_book` ×1, `consume_items: false` | XP 100 |
| `side_5` | `6E1F2A3B4C5D6E71` | Primeira quest concluida | `advancement` `realmrpg_quests:complete_quest`, `criterion: ""` | 16 esmeraldas |
| `side_6` | `6E1F2A3B4C5D6E72` | Dez quests | `advancement` `realmrpg_quests:complete_10_quests` | 2 `cataclysm:ancient_metal_ingot` (**sugestão**, ver abaixo) |
| `side_7` | `6E1F2A3B4C5D6E73` | Cem quests | `advancement` `realmrpg_quests:complete_100_quests` | XP 1000 |

Cadeia: `side_1 → side_2 → side_3` e `side_4 → side_5 → side_6 → side_7`. Sem
dependências cruzadas entre as duas colunas.

Ids de tarefa `5D0E1F2A3B4C5E01…E03` e `6E1F2A3B4C5E70…E73`, ids de recompensa
`5D0E1F2A3B4C5F01…F06` e `6E1F2A3B4C5F70…F73`. Conferido por script: nenhum id
de 16 dígitos hex se repete fora dos pares esperados (id da quest no capítulo e
no ficheiro da quest).

## Provas feitas fora do jogo

- Todos os 43 ficheiros `.snbt` de `quests\` e os 6 de `chapters\` passam um
  parser SNBT escrito para isto: chaves duplicadas, `:` em falta, listas e
  compostos fechados, nada de lixo no fim. Saída: `failures: 0`.
- O `lang\pt_br.snbt` lê-se como pares chave/valor: 148 entradas, sem chaves
  repetidas, e as 7 quests têm `title`, `quest_subtitle` e `quest_desc`.
- Os campos usados em cada tarefa foram lidos do jar `ftb-quests-forge-2001.4.22.jar`
  com `javap`: `CheckmarkTask` não tem campos, `ItemTask` usa `item`/`count`/
  `consume_items`, `StatTask` usa `stat`/`value`, `AdvancementTask` usa
  `advancement`/`criterion`, `XPReward` usa `xp`.
- Os ids de conquista existem no jar do Realm RPG: `complete_quest`,
  `complete_10_quests`, `complete_100_quests`.
- Os itens existem nos jars do pack: `bountiful:bounty`, `bountiful:decree`,
  `bountiful:bountyboard`, `realmrpg_quests:quest_book`,
  `farmersdelight:cooked_bacon`, `farmersdelight:hamburger`,
  `cataclysm:ancient_metal_ingot`.

## Coisas a decidir pelo owner

1. **Recompensa da `side_6`.** O plano deixou-a em aberto. Ficou
   `cataclysm:ancient_metal_ingot` ×2, que é um material raro de verdade do pack
   (L_Ender's Cataclysm) e não um item de progressão. Trocar é uma linha em
   `side_6.snbt`.
2. **`side_3`.** O plano dava duas opções para a tarefa. Ficou
   `minecraft:talked_to_villager` com `value: 10` (dez aldeões falados, contagem
   cumulativa). A alternativa era contar contratos entregues, mas o Bountiful não
   expõe estatística própria e teria de passar por uma conquista dele.
3. **Texto do capítulo.** O FTB Quests do 1.20.1 (`2001.4.22`) guarda o texto
   dentro dos próprios SNBT e não lê `config\ftbquests\lang\*.snbt` — isso só
   entrou no 1.21 (`2100.1.0`, commit `8cd3f90` da FTBTeam). Por isso as 7 quests
   têm `title`, `subtitle` e `description` escritos no próprio ficheiro, e o
   `lang\pt_br.snbt` fica como espelho para quem quiser portar o pack. Se o owner
   preferir só uma das duas fontes, é apagar uma delas; manter as duas não
   estraga nada.

## O que não foi tocado

- `bombom-0.0.3\manifest.json` — data de modificação 2026-12-08 00:32, anterior a
  esta sessão. O Realm RPG entra como jar local, como o Advancement Portals e o
  Aether, e não como entrada no manifest.
- `.backups\gerar-datapack-olho.py`, `.backups\gerar-trancas.py`,
  `.backups\sincronizar-instancia.py`, `.backups\gerar-zip.py` — datas de
  modificação 2026-12-07/08, todas anteriores a esta sessão.
- `config\paxi\datapacks\bombom-gates\`, `config\advancement_portals-common.toml`,
  `options.txt`, `modlist.html`.
- Nada foi copiado para a instância do OffPrism e nenhum zip foi gerado: ficam
  para o orchestrator, depois da revisão.
