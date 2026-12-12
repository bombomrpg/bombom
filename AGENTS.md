# AGENTS.md - ModpackBombom

Modpack de Minecraft 1.20.1 em Forge, exportado do CurseForge. Não é código:
é um pacote de conteúdo, e o artefacto que conta é o export.

Uma tentativa de pack em 26.1.2 NeoForge usou o nome 0.0.3 e foi
**abandonada a 2026-12-07**, por decisão do dono, que voltou à 1.20.1. A medição
que a sustentava ficou em `docs/pack-26.md` como referência, e não se retoma sem
pedido. O `pack/` que existe hoje não é aquela tentativa: é a continuação da
1.20.1, criada na noite de 2026-12-07 para 2026-12-08.

## Onde isto vive

- **Repositório:** https://github.com/bombomrpg/bombom. Clona-se com
  `git clone https://github.com/bombomrpg/bombom.git` e trabalha-se dentro dele.
- **Nada se faz diretamente em `main`.** Uma alteração vai numa branch e entra
  por pull request.
- **Jars e zips não são ficheiros do git.** São assets de release:
  `bombom-<versao>.zip` é o export para importar no launcher, e
  `jars-<versao>.zip` leva os 3 jars locais de `pack/overrides/mods` e os 6 mods
  que não têm distribuição por API. Quem clona o repo fica sem eles e tem de os
  descarregar da release; o `.gitignore` recusa `*.jar` e `*.zip`.
- **A instância do launcher vive numa máquina, não no repo.** Os scripts que
  precisam dela leem `BOMBOM_INSTANCE` (a pasta `minecraft` da instância); sem a
  variável usam o caminho do OffPrism documentado em "Sincronizar a instância",
  e param se essa pasta não existir.

## Duas máquinas, duas pessoas

- O repo é dos dois maintainers, `marrombombom8` e `hexcess`, e ambos entram por
  pull request. Pedidos de revisão, respostas e discussão vão no GitHub, no
  próprio pull request ou issue: não por fora, nem por mensagem privada.
- O mesmo bot, **Bombom Orchestrator**, trabalha nas duas máquinas. Nada neste
  repo pode depender de uma máquina em particular: a instância do launcher e a
  chave do CurseForge chegam por `BOMBOM_INSTANCE` e `BOMBOM_CURSEFORGE_ENV`, e o
  que é específico de uma máquina fica fora do repo, nunca num ficheiro versionado.
- Uma alteração feita numa máquina chega à outra pelo GitHub — branch, commit,
  push, pull request. O pack não se copia à mão entre máquinas.

## Contexto e documentação

- Pack de trabalho: `pack/`, Minecraft 1.20.1 com Forge 47.4.28, 264 ficheiros
  no manifest e 3 jars locais em `pack/overrides/mods`. Os 6 mods sem
  distribuição por API não estão lá, e faltam a uma importação nova (ver Regras).
- Análise dos 263 itens do pack, por categoria: `docs/mods.md`
- Plano de progressão (tiers, atributos, quests, gates): `docs/progressao.md`
- Chefes do pack, por ID de entidade, lidos dos jars: `docs/chefes.md`
- Dependências cruzadas dos itens do pack, o que falta e o que está tapado:
  `docs/dependencias.md`, gerado por `tools/dependencias.py`, que precisa da
  chave da API e da cache local `.backups/cf-deps.json` (pasta fora do git)
- Portagem para 26.x, com números, licenças e o que fica de fora:
  `docs/portagem-26.md`. Medição fechada: não se repete sem pedido.
- A tentativa 26.1 abandonada, como referência: `docs/pack-26.md`
- Notas, estado e próximos passos: no vault do dono, fora deste repo. Não está
  clonado em todo o lado. Se a nota não estiver na máquina, pergunta o estado em
  vez de o inventares; se estiver, confirma a data no topo antes de lhe dares
  crédito, que pode estar desatualizada.

## Sincronizar a instância

A pasta do pack é a fonte. **Cada alteração feita em `pack/` tem de ser espelhada
na instância do launcher, no mesmo passo, não na sessão seguinte.** A instância é
por máquina; nesta série de máquinas é a do OffPrism, e a pasta que conta é a
`minecraft` lá dentro:

```
<instancia>/minecraft     ex.: <OffPrism>/data/instances/bombom-0.0.3/minecraft
```

Prova obrigatória, sem exceções:

```
python tools/sincronizar-instancia.py
```

O script resolve `pack/` a partir da sua própria localização e a instância de
`BOMBOM_INSTANCE`; sem a variável usa o caminho do OffPrism acima. Se a pasta da
instância não existir, para com mensagem e código de saída não-zero — nunca
adivinha. Tem de terminar em `EM SINCRONIA`. Se disser `FORA DE SINCRONIA`,
corre-se com `--aplicar`, que copia o que falta e descarrega do CurseForge os
jars que estejam declarados no manifest e ausentes na instância, conferindo o
SHA1.

O veredicto compara **conteúdo, não só existência**: um ficheiro presente nos dois
lados com bytes diferentes conta como falta, porque foi assim que uma config do
`Advancement Portals` ficou por aplicar enquanto o script dizia "em sincronia".
Ficam de fora os ficheiros que o jogo reescreve sozinho ao correr, reconhecidos
por terem na instância data de modificação mais recente do que no pack.

O mapeamento:

| No pack | Na instância |
|---|---|
| `pack/overrides/config/` | `minecraft/config/` |
| `pack/overrides/mods/` | `minecraft/mods/` |
| `pack/overrides/resourcepacks/` | `minecraft/resourcepacks/` |
| `pack/overrides/shaderpacks/` | `minecraft/shaderpacks/` |
| `pack/overrides/options.txt` | `minecraft/options.txt` |
| `pack/manifest.json` (jars) | `minecraft/mods/` |
| `pack/manifest.json` (.zip) | `minecraft/resourcepacks/` ou `minecraft/shaderpacks/` |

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
- **O zip não substitui esta regra.** O `bombom-<versao>.zip` serve para importar
  noutro launcher e é gerado da pasta `pack/`; a instância é atualizada à parte.

## O que está na pasta

```
bombom\
  pack\                  o pack de 1.20.1 em Forge, é o que se joga
    manifest.json        264 ficheiros por projectID/fileID, Forge 47.4.28, MC 1.20.1
    modlist.html         lista gerada, não se edita à mão (não reflete o que saiu do manifest)
    overrides\           o que vai por cima do download dos mods
      config\            1243 ficheiros de config, 214 entradas na raiz
        paxi\datapacks\  bombom-gates: mata a receita do olho de ender (ver Regras)
      mods\              3 jars locais (ver Regras); os jars não vão no git
      resourcepacks\     2 packs
      shaderpacks\       4 nomes, todos com extensão .zip.txt (os zips não vão no git)
      options.txt        333 linhas, distância 32 chunks, guiScale 3
  docs\                  mods.md (análise), progressao.md (plano), chefes.md,
                         dependencias.md, portagem-26.md, pack-26.md
  tools\                 os scripts que tratam do export:
                           gerar-zip.py            fazer o zip para importar
                           sincronizar-instancia.py  provar/forçar a instância
                           gerar-datapack-olho.py    gerar o datapack do olho
                           corrigir-manifest.py      corrigir metadados do export
                           dependencias.py           gerar docs/dependencias.md
  reports\               relatórios de trabalho, com a data no nome
  AGENTS.md              este ficheiro
  CHANGELOG.md           changelog do pack, uma secção por versão
  .backups\              cópias datadas, scripts de uso único, caches e a chave
                         da API; a pasta inteira está fora do git, nada lá
                         dentro é versionado
  bombom-0.0.1\          o export original, fora do git, não se mexe
```

## O zip para importar

**Há sempre um zip por versão, e só um:** `bombom-<versao>.zip`, o da versão mais
recente, guardado como **asset de release** e não no git. É por aqui que o dono
importa no launcher. Cada alteração que mexa no pack, em `overrides` ou no
`manifest.json`, termina com:

```
python tools/gerar-zip.py
```

O script escreve o zip na raiz do projeto no formato que o CurseForge espera
(`manifest.json` na raiz, `overrides` ao lado, nada de pasta do pack por dentro),
confere-o relendo-o, substitui o anterior e **apaga os zips das outras versões**
da raiz. O zip não se faz à mão e não se guarda versão antiga na raiz: o que fica
para trás é o histórico do pack, que já está no git e nas releases. Depois de
gerado, sobe-se o zip para a release da versão.

O zip da 0.0.3 dá cerca de 271 MB porque leva as 1243 configs dentro de
`overrides`.

## Regras

- **O olho de ender está trancado por datapack.** `pack/overrides/config/paxi/datapacks/bombom-gates`
  substitui a receita vanilla e a receita de âmbar do BetterEnd
  (`betterend:ender_eye_amber`) por um `forge:conditional` vazio, e limpa o olho
  das 9 loot tables que o davam. É gerado por `tools/gerar-datapack-olho.py`,
  que lê os loot tables originais dos jars da instância (a pasta vem de
  `BOMBOM_INSTANCE`). Não se edita à mão: o script remove as entradas e volta a
  escrever. Os olhos passam a vir da quest que fecha o Aether (20). Mudar a
  receita? Muda o script e corre outra vez.
  **Provado em jogo a 2026-12-07**: o datapack carrega, as duas receitas
  desaparecem da JEI e da bancada, e as 9 loot tables dão itens sem darem olho.
- **A pasta `.sync/` é do Syncthing.** Não apagar, não renomear, não copiar para
  dentro do export. A pasta do projeto está sincronizada, e `.sync/` não vai
  para o git.
- **Não se edita `pack/manifest.json` à mão sem cópia datada.** O script
  `tools/corrigir-manifest.py` mostra o padrão: cópia antes, `json.dump` a
  seguir, reler, e confirmar que só mudaram as chaves que deviam mudar. As cópias
  datadas ficam em `.backups/`, que não vai para o git.
- **`modlist.html` é gerado pelo CurseForge.** Se divergir do `manifest.json`,
  o manifest manda.
- **A versão do pack é o `"version"` do `pack/manifest.json`** (hoje `0.0.3`) e a
  tag da release. A pasta é sempre `pack/`: uma versão nova é uma versão nova do
  manifest e uma release nova, não uma pasta com outro nome. Correções de
  metadados ficam na versão em curso, com cópia datada em `.backups/` (fora do
  git).
- **O campo `required` do manifest é a lista de opcionais.** Com `false`, o
  CurseForge e o Prism instalam o mod desativado. Hoje os opcionais são seis
  mods de cliente (shaders e otimização); conteúdo de jogo fica sempre `true`.
- **O manifest só guarda `projectID`, `fileID`, `required` e `isLocked`.** Não há
  campo com o nome do ficheiro: o nome vem da API do CurseForge (ou da cache
  `.backups/cf-deps.json`). Por isso não se confirma por nome de ficheiro se um
  jar local está declarado no manifest; confirma-se por `projectID`/`fileID`,
  com a API, e por isso também o `sincronizar-instancia.py` precisa da cache para
  saber que ficheiros espera.
- **Nada de jars em `pack/overrides/mods/` sem razão.** Um jar local é um desvio
  ao pack publicado e tem de ser justificado no changelog. Hoje há 3:
  Advancement Portals (`advancement_portals-3.1.0-1.20.1.jar`), The Aether
  (`aether-1.20.1-1.5.2-neoforge.jar`) e Realm RPG: Quests & Rewards
  (`realmrpg_quests-0.1.1-forge-1.20.1.jar`). Os dois primeiros estão também no
  `manifest.json`; o jar local do Aether tem 39 746 073 B contra 39 746 319 B do
  ficheiro publicado, por isso os dois não são iguais. O `realmrpg_quests` não
  está no manifest. Pendente: decidir se ficam ou saem.
- **Faltam 5 dos 6 mods sem distribuição por API.** Structory, H's bosses, Box of
  Structures: Aquamirae, Essence of the Wild e Better Weaponry não estão no
  `manifest.json` nem em `pack/overrides/mods`. O sexto, Realm RPG: Quests &
  Rewards, passou a viajar em `pack/overrides/mods`. Os jars destes 5 (e dos
  outros) estão no asset `jars-<versao>.zip` e, nesta máquina, em
  `.backups/jars-manuais`, fora do git. Uma importação nova deste export fica sem
  os 5 até serem repostos.
- **Não mexer no `recommendedRam` (8128 MB) sem medir.** É o valor que o
  CurseForge usa ao criar a instância.
- **A chave da API do CurseForge não vive no repo.** Os scripts leem-na de
  `BOMBOM_CURSEFORGE_ENV` (o ficheiro com `CURSEFORGE_API_KEY=...`) ou, sem a
  variável, de `.backups/curseforge.env`; a pasta `.backups/` está toda fora do
  git, por isso a chave nunca é versionada. A chave faz leitura
  de mods e de ficheiros, mas `/v1/mods/search` devolve 403 com ela: para
  procurar por nome, usar a API do Modrinth ou a página do site. O valor começa
  por `$` e parte-se num shell sem plicas.

## Como correr

Não há build. O pack testa-se importando o export no CurseForge launcher:

1. Launcher do CurseForge, `Create Custom Profile`, `Import`, ou o Prism/OffPrism.
2. Escolher `pack/manifest.json` (ou o zip da release).
3. Java 17, 8 GB de RAM, Forge 47.4.28.

Antes de publicar, o export tem de ser gerado de novo no launcher
(`Export Profile`) para `pack/`, o `CHANGELOG.md` atualizado com a versão que
saiu, o zip gerado com `tools/gerar-zip.py` e o conjunto publicado como release.
