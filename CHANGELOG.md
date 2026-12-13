# Changelog - ModpackBombom

## 0.0.3 - tentativa 26.1 NeoForge, abandonada a 2026-12-07

Não saiu versão. O dono pediu para mudar o pack para 26.1, a 0.0.3 foi montada
com 152 mods em NeoForge 26.1.2.130 e depois o dono decidiu voltar à 1.20.1 e
mandou apagar tudo: pasta, zip e os 80 MB de jars espelhados.

Fica o registo do que a medição disse, para não se repetir o trabalho:

- Dos 270 itens da 0.0.2, **171 têm build 26.1**. Só **142** servem em NeoForge.
- Dos 26 mods de criaturas e chefes, **sobrevivem três**: Alex's Mobs Continued,
  Goblin Traders e Guard Villagers. Nenhum é mod de chefes.
- **O Aether não existe em 26.1.** O tier 4 do plano fica sem dimensão.
- FTB Quests, FTB Teams, FTB Library e Advancement Portals têm NeoForge 26.1,
  por isso o guião e as trancas sobreviviam.
- 26.x pede **Java 25**, não 17.

O desenho completo ficou em `docs/pack-26.md`.

## 0.0.3 - 1.20.1, em curso desde 2026-12-07/08

A pasta de trabalho passou de `bombom-0.0.2` para `bombom-0.0.3`, com
`"version": "0.0.3"` no manifest. É a mesma linha de 1.20.1 Forge 47.4.28, não
a tentativa de 26.1 acima. Estado medido a 2026-12-08:

- 264 ficheiros no `manifest.json`, 1210 ficheiros de config em `overrides\config`,
  333 linhas em `options.txt`, 2 resource packs, 4 shaderpacks.
- `overrides\mods` tem 2 jars locais, Advancement Portals e The Aether, ambos
  também declarados no manifest com o mesmo nome de ficheiro. O do Aether tem
  39 746 073 B contra 39 746 319 B do ficheiro publicado.
- Os 6 mods sem distribuição por API saíram do manifest a 2026-12-07 e não
  voltaram a `overrides\mods`: Structory, Realm RPG: Quests & Rewards, H's
  bosses, Box of Structures: Aquamirae, Essence of the Wild e Better Weaponry.
  Os jars estão em `.backups\jars-manuais`. Uma importação nova fica sem eles.
- Zip da versão: `bombom-0.0.3.zip`, 271,1 MB.

Fase 2 dos sidequests (`docs/sidequests.md`), acrescentada a 2026-12-12, sem subir de
versão:

- Novo datapack Paxi `overrides\config\paxi\datapacks\bombom-sidequests\`
  (`pack_format: 15`, descrição "ModpackBombom: sidequests"), ao lado do
  `bombom-gates`. Traz um decreto do Bountiful com a cara do pack: pool de
  objetivos `bombom/pack_objs` (culturas e pratos do Farmer's Delight,
  madeiras e lingotes do Twilight Forest, ambrosium e zanite do Aether,
  thallasium/terminite/aeternium do BetterEnd e lingotes do Cataclysm) e pool
  de recompensas `bombom/pack_rews` (esmeraldas mais itens do pack). O decreto
  `bombom/pack` aponta para `pack_objs` e `pack_rews` + `_all_rews`.
- O esquema dos JSON foi copiado dos pools de exemplo dentro do jar
  `Bountiful-6.0.4+1.20.1-forge.jar` (`data/bountiful/bounty_pools/bountiful/`),
  não adivinhado. Todos os IDs de item foram confirmados no `data/` JSON dos
  jars do pack (o `steeleaf` foi corrigido para `steeleaf_ingot`); nada de
  Aquaculture nem Create, que não estão no pack.
- Não mexe em `bountiful.json` nem no `bombom-gates`. A validar em jogo: o
  decreto `pack` tem de aparecer aplicável a uma board e os contratos têm de
  mostrar os objetivos novos.

## 0.0.2 - 2026-12-06

Primeira versão de progressão. O pack ganha guião, níveis e duas dimensões.

Mods novos, todos 1.20.1 Forge, com IDs confirmados na página do CurseForge:

- FTB Quests (289412) e FTB Teams (404468), com FTB Library (404465): o guião.
- Advancement Portals (1107136): tranca dimensões atrás de conquistas.
- The Twilight Forest (227639): tier 4.
- The Aether (255308): tier 5. Pede o Curios, que o pack já tem.

Total: 263 para 269 ficheiros no `manifest.json`. O `modlist.html` acompanha.

O plano completo, com os cinco tiers, os atributos e a ordem de trabalho, está em
`docs/progressao.md`. A justificação de cada mod está em `docs/mods.md`.

Ainda não testado em jogo. Arrancar é o passo F0 do plano.

Correção feita a 2026-12-07, a mesma versão, sem pasta nova:

- O campo `required` do `manifest.json` é o que o CurseForge e o Prism usam para
  montar a lista de mods opcionais, e estava ao contrário. Os únicos dois
  `false` eram Mowzie's Mobs (250498) e Integrated Mowzie's Mobs (1587709), que
  são conteúdo de jogo, com config própria em
  `overrides/config/mowziesmobs-common.toml`, e por isso eram instalados
  desativados. Passaram a `required: true`.
- Passaram a opcionais seis mods de cliente que se pode saltar sem quebrar o
  pack: Oculus (581495), Embeddium (Rubidium) Extra (654373), Entity Culling
  (448233), BadOptimizations (949555), Dynamic FPS (335493) e [DRD] Dynamic
  Render Distance (1455682).
- O Embeddium em si fica obrigatório: é a base de render e o Oculus depende
  dele. Nenhum mod do pack declara os seis novos opcionais como dependência
  obrigatória, por isso saltá-los não deixa nada pendurado.
- Diff do manifest: 8 linhas, só os `required`. Nenhum `fileID` mudou e a
  versão continua `0.0.2`. Script em `.backups/marcar-opcionais.py`, original em
  `.backups/0.0.2-antes-required-2026-12-07.json`.
- Os 6 mods que a API do CurseForge não deixa descarregar passaram para
  `overrides/mods` e saíram do `manifest.json` (269 para 263 ficheiros). São
  Structory, Realm RPG: Quests & Rewards, H's bosses, Box of Structures:
  Aquamirae, Essence of the Wild e Better Weaponry. Razão: nesses 6 a API
  devolve `downloadUrl` nulo, o Prism só descarrega o que a API aponta, e a
  importação parava no diálogo de mods bloqueados. Os jars foram tirados de
  `curseforge.com/api/v1/mods/<id>/files/<id>/download` e conferidos por SHA1
  contra a API, 6 de 6. Ficam no export para o import correr em qualquer
  launcher. Script em `.backups/passar-jars-para-overrides.py`, original em
  `.backups/0.0.2-antes-jars-locais-2026-12-07.json`.
- `docs/dependencias.md` regenerado para continuar a cobrir os 269 itens: 263 do
  manifest mais os 6 locais. As contas não mudaram (201 obrigatórias, 192
  satisfeitas, 9 em falta).
- Entrou o **Paxi** (515708, fileID 4749994, `Paxi-1.20-Forge-4.0.jar`) e um
  datapack em `overrides/config/paxi/datapacks/bombom-gates`: 270 itens. O
  datapack mata as duas receitas do olho de ender, a vanilla e a de âmbar do
  BetterEnd (`betterend:ender_eye_amber`, com `amber_gem` e `crystal_shards`),
  por um `forge:conditional` vazio, e tira o olho das 9 loot tables que o davam, 7 do
  BetterEnd, o `gloopy_urn` do Unusual End e o `crystal_skeleton` do Realm RPG:
  Skeletons. O Paxi pede o YUNG's API, que o pack já tinha. Assim o End só abre
  depois do Aether, e os olhos passam a ser recompensa da quest que fecha o
  Aether, não artesanato. O `docs/mods.md` fica nos 269 porque é gerado do
  `modlist.html`, que só muda no próximo export do CurseForge.
- Jogado a 2026-12-07: o pack arranca, 292 mods carregados, sem dependências em
  falta e sem crash. Ver os avisos em `docs/dependencias.md` e na nota do vault.
- Quem tiver um zip da 0.0.2 anterior a esta data tem de o gerar de novo.

Uma secção por versão publicada. A versão é a da pasta do export
(`bombom-<versão>`) e o campo `version` do `manifest.json`.

## 0.0.1 - 2026-12-06

Base inicial, export do CurseForge.

- Minecraft 1.20.1, Forge 47.4.28, Java 17, 8128 MB de RAM recomendada.
- 263 mods declarados no manifest.
- `overrides/mods` vazio: todos os mods vêm do CurseForge.
- 1179 ficheiros de config em `overrides/config`.
- 2 resource packs: Clear Glass Pack 1.20, Quark Programmer Art.
- 4 shaderpacks referidos em `overrides/shaderpacks`, todos com extensão
  `.zip.txt` (os zips não fazem parte do export).

Correção feita neste dia, fora do jogo:

- `manifest.json`: `name` passou de `"rpg melhorado "` para `"ModpackBombom"` e
  `version` passou de vazio para `"0.0.1"`. Cópia do original em
  `.backups/manifest.json.bak-2026-12-06`.
