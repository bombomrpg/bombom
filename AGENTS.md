# AGENTS.md - ModpackBombom

Modpack de Minecraft 1.20.1 em Forge, exportado do CurseForge. Não é código:
é um pacote de conteúdo, e o artefacto que conta é o export.

Uma tentativa de pack em 26.1.2 NeoForge usou o nome 0.0.3 e foi
**abandonada a 2026-12-07**, por decisão do dono, que voltou à 1.20.1. A medição
que a sustentava ficou em `docs\pack-26.md` como referência, e não se retoma sem
pedido. A pasta `bombom-0.0.3` que existe hoje não é aquela: é a continuação da
1.20.1, criada na noite de 2026-12-07 para 2026-12-08.

## Contexto e documentação

- Export de base: `E:\Workspace\Projects\ModpackBombom\bombom-0.0.1`
- Versão de trabalho: `bombom-0.0.3`, Minecraft 1.20.1 com Forge 47.4.28, 264
  ficheiros no manifest e 2 jars locais em `overrides\mods`. Os 6 mods sem
  distribuição por API não estão no export: os jars estão em
  `.backups\jars-manuais` e faltam a uma importação nova (ver Regras).
- Análise dos 263 itens do pack, por categoria: `E:\Workspace\Projects\ModpackBombom\docs\mods.md`
- Plano de progressão (tiers, atributos, quests, gates): `E:\Workspace\Projects\ModpackBombom\docs\progressao.md`
- Chefes do pack, por ID de entidade, lidos dos jars: `docs\chefes.md`
- Dependências cruzadas dos 270 itens da 0.0.2, o que falta e o que está tapado:
  `E:\Workspace\Projects\ModpackBombom\docs\dependencias.md`, gerado por
  `.backups\dependencias.py`
- Portagem para 26.x, com números, licenças e o que fica de fora:
  `E:\Workspace\Projects\ModpackBombom\docs\portagem-26.md`. Medição fechada:
  não se repete sem pedido.
- Notas, estado e próximos passos: `E:\Workspace\Workspace-Vault\02 Projetos\ModpackBombom.md`
- Espelho da versão de trabalho na instância do OffPrism, com a regra e o
  mapeamento: secção "Sincronizar a instância" neste ficheiro, e
  `.backups\sincronizar-instancia.py` para provar que as duas pastas coincidem.

## Workspace e vault

Este projeto faz parte de `E:\Workspace`. As regras do workspace valem aqui e
prevalecem sobre estas quando houver conflito: `E:\Workspace\AGENTS.md`.

**Lê a nota do vault antes de propor ou fazer seja o que for neste projeto.**
É lá que o dono anota o que quer a seguir e o que já ficou feito.
`E:\Workspace\Workspace-Vault\02 Projetos\ModpackBombom.md`. Confirma a data no
topo da nota antes de lhe dares crédito: pode estar desatualizada, e nesse caso
pergunta em vez de inventar.

## Sincronizar a instância

A pasta do pack é a fonte. **Cada alteração feita em `bombom-0.0.3\` tem de ser
espelhada na instância do OffPrism**, no mesmo passo, não na sessão seguinte:

```
E:\Jogos\OffPrism\data\instances\bombom-0.0.3\minecraft
```

Prova obrigatória, sem exceções:

```
python .backups\sincronizar-instancia.py
```

Tem de terminar em `EM SINCRONIA`. Se disser `FORA DE SINCRONIA`, corre-se com
`--aplicar`, que copia o que falta e descarrega do CurseForge os jars que estejam
declarados no manifest e ausentes na instância, conferindo o SHA1.

O veredicto compara **conteúdo, não só existência**: um ficheiro presente nos dois
lados com bytes diferentes conta como falta, porque foi assim que uma config do
`Advancement Portals` ficou por aplicar enquanto o script dizia "em sincronia".
Ficam de fora os ficheiros que o jogo reescreve sozinho ao correr, reconhecidos
por terem na instância data de modificação mais recente do que no pack.

O mapeamento:

| No pack | Na instância |
|---|---|
| `overrides\config\` | `minecraft\config\` |
| `overrides\mods\` | `minecraft\mods\` |
| `overrides\resourcepacks\` | `minecraft\resourcepacks\` |
| `overrides\shaderpacks\` | `minecraft\shaderpacks\` |
| `overrides\options.txt` | `minecraft\options.txt` |
| `manifest.json` (jars) | `minecraft\mods\` |
| `manifest.json` (.zip) | `minecraft\resourcepacks\` ou `minecraft\shaderpacks\` |

Regras que vêm com isto:

- **O sentido contrário não é automático.** O jogo escreve configs próprias
  (`twilightforest`, `aether`, `advancement_portals`, `paxi`, caches de letras) e
  essas não voltam para o pack. Só voltam quando o dono decidir que um valor
  afinado em jogo passa a ser o do pack.
- **A comparação de nomes ignora pontuação.** O disco nem sempre guarda o nome
  que a API publica: o Prism tirou o `!` a um pacote de textura. O script
  normaliza antes de comparar.
- **Nunca se mexe em `.disabled`** na instância, nem se apaga nada de lá. Esses
  ficheiros são decisões do launcher.
- **O zip não substitui esta regra.** O `bombom-0.0.3.zip` serve para importar
  noutro launcher e é gerado da pasta do pack; a instância é atualizada à parte.

## O que está na pasta

```
ModpackBombom\
  bombom-0.0.1\          o export original, 263 mods, não se mexe
  bombom-0.0.3\          pack de 1.20.1 em Forge, é o que se joga
    manifest.json        264 ficheiros por projectID/fileID, Forge 47.4.28, MC 1.20.1
    modlist.html         lista gerada, não se edita à mão (não reflete o que saiu do manifest)
    overrides\           o que vai por cima do download dos mods
      config\            1210 ficheiros de config, 214 entradas na raiz
        paxi\datapacks\  bombom-gates: mata a receita do olho de ender (ver Regras)
      mods\              2 jars locais (ver Regras): advancement_portals e aether
      resourcepacks\     2 packs (Clear Glass, Quark Programmer Art)
      shaderpacks\       4 nomes, todos com extensão .zip.txt (os zips não estão no export)
      options.txt        333 linhas, distância 32 chunks, guiScale 3
  CHANGELOG.md           changelog do pack, uma secção por versão
  docs\                  mods.md (análise), progressao.md (plano),
                         dependencias.md, portagem-26.md,
                         pack-26.md (a tentativa abandonada de 26.1)
  .backups\              cópias datadas do que se substitui
  .sync\                 metadados do Syncthing, não é do pack
  bombom-0.0.3.zip       o zip da versão atual, para importar
```

## O zip para importar

**A raiz do projeto tem sempre um zip, e só um:** `bombom-<versao>.zip`, o da
versão mais recente. É por aqui que o dono importa no launcher. Cada alteração
que mexa no pack, em `overrides` ou no `manifest.json`, termina com:

```
python .backups\gerar-zip.py
```

O script faz o zip no formato que o CurseForge espera (`manifest.json` na raiz,
`overrides` ao lado, nada de pasta do pack por dentro), confere-o relendo-o,
substitui o anterior e **apaga os zips das outras versões**. O zip não se faz à
mão e não se guarda versão antiga na raiz: o que fica para trás é o histórico do
pack, que já está nas pastas `bombom-0.0.x` e no git quando houver.

A 0.0.3 dá um zip de 271 MB porque leva as 1210 configs dentro de `overrides`.

## Regras

- **O olho de ender está trancado por datapack.** `overrides\config\paxi\datapacks\bombom-gates`
  substitui a receita vanilla e a receita de âmbar do BetterEnd
  (`betterend:ender_eye_amber`) por um `forge:conditional` vazio, e limpa o olho
  das 9 loot tables que o davam. É gerado por `.backups\gerar-datapack-olho.py`,
  que lê os loot tables originais dos jars da instância. Não se edita à mão: o
  script remove as entradas e volta a escrever. Os olhos passam a vir da quest
  que fecha o Aether (20). Mudar a receita? Muda o script e corre outra vez.
  **Provado em jogo a 2026-12-07**: o datapack carrega, as duas receitas
  desaparecem da JEI e da bancada, e as 9 loot tables dão itens sem darem olho.
- **A pasta `.sync\` é do Syncthing.** Não apagar, não renomear, não copiar para
  dentro do export. A pasta do projeto está sincronizada.
- **Não se edita `manifest.json` à mão sem cópia datada.** O script
  `.backups\corrigir-manifest.py` mostra o padrão: cópia antes, `json.dump` a
  seguir, reler, e confirmar que só mudaram as chaves que deviam mudar.
- **`modlist.html` é gerado pelo CurseForge.** Se divergir do `manifest.json`,
  o manifest manda.
- **Versão do pack = nome da pasta do export.** Hoje `bombom-0.0.3`, com
  `"version": "0.0.3"` no manifest. Uma versão nova é uma pasta nova, não se
  reescreve a antiga. Correções de metadados ficam na versão em curso, com cópia
  datada em `.backups\`.
- **O campo `required` do manifest é a lista de opcionais.** Com `false`, o
  CurseForge e o Prism instalam o mod desativado. Hoje os opcionais são seis
  mods de cliente (shaders e otimização); conteúdo de jogo fica sempre `true`.
- **Nada de jars em `overrides\mods\` sem razão.** Um jar local é um desvio ao
  pack publicado e tem de ser justificado no changelog. Hoje há 2, e ambos estão
  também no `manifest.json` com o mesmo nome de ficheiro: Advancement Portals
  (`advancement_portals-3.1.0-1.20.1.jar`) e The Aether
  (`aether-1.20.1-1.5.2-neoforge.jar`). O jar local do Aether tem 39 746 073 B
  contra 39 746 319 B do ficheiro publicado, por isso os dois não são iguais.
  Pendente: decidir se ficam ou saem.
- **Faltam os 6 mods sem distribuição por API.** Structory, Realm RPG: Quests &
  Rewards, H's bosses, Box of Structures: Aquamirae, Essence of the Wild e Better
  Weaponry não estão no `manifest.json` nem em `overrides\mods`. Os jars estão
  em `.backups\jars-manuais` e são os mesmos que a instância ainda tem. Uma
  importação nova deste export fica sem eles até serem repostos.
- **Não mexer no `recommendedRam` (8128 MB) sem medir.** É o valor que o
  CurseForge usa ao criar a instância.
- **A chave da API do CurseForge vive em `E:\Workspace\Dev\secrets\curseforge.env`.**
  Faz leitura de mods e de ficheiros, mas `/v1/mods/search` devolve 403 com
  esta chave: para procurar por nome, usar a API do Modrinth ou a página do
  site. O valor começa por `$` e parte-se num shell sem plicas.

## Como correr

Não há build. O pack testa-se importando o export no CurseForge launcher:

1. Launcher do CurseForge, `Create Custom Profile`, `Import`, ou o Prism/OffPrism.
2. Escolher `bombom-0.0.3\manifest.json`.
3. Java 17, 8 GB de RAM, Forge 47.4.28.

Antes de publicar, o export tem de ser gerado de novo no launcher
(`Export Profile`) para a pasta do pack, e o `CHANGELOG.md` atualizado com a
versão que saiu.
