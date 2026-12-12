# Pack 26.1: desenho

**Abandonado a 2026-12-07, no mesmo dia em que nasceu.** O dono decidiu voltar à
1.20.1 e continuar a 0.0.2; a pasta, o zip e os jars espelhados foram apagados.
Este documento fica como referência da medição, para não se repetir o trabalho se
a ideia voltar.

O que ficou dele, com números: dos 270 itens da 0.0.2, 171 têm build 26.1 e só
142 servem em NeoForge; dos 26 mods de criaturas e chefes sobrevivem três, e
nenhum é de chefes; o Aether não existe em 26.1; 26.x pede Java 25. O desenho
abaixo é o que se chegou a escrever, não uma recomendação.

## 1. Pré-requisitos, confirmados

- **NeoForge 26.1.2** existe: versões 26.1.2.128 a 26.1.2.130 no maven oficial.
- **Minecraft 26.1 pede Java 25** (o manifesto da Mojang diz `javaVersion 25`).
  Está instalado em `D:\Programas\Eclipse Adoptium\jdk-25.0.1.8-hotspot`.
- O Forge não é opção: em 26.x, dos 270 itens do pack atual, 0 a 2 têm ficheiro
  Forge. É NeoForge, ou nada.

## 2. O que sobrevive do pack atual

171 dos 270 itens têm build 26.1. Entre eles, tudo o que é sistema:

| Sistema | Mods | Estado em 26.1 |
|---|---|---|
| Guião | FTB Quests, FTB Teams, FTB Library | NeoForge, sim |
| Trancas | Advancement Portals | NeoForge, sim |
| Classes | Wizards, Archers, Paladins & Priests, Rogues & Warriors | NeoForge, sim |
| Combate e magia | Better Combat, Spell Engine | NeoForge, sim |
| Atributos | Pufferfish's Skills | NeoForge, sim |
| Mundo | Terralith, Twilight Forest | NeoForge, sim |
| Estruturas | Moog (MES, MOS, MSS), Structory, Towns and Towers, os sete YUNG's, TONI's | 16 de 21, NeoForge |

## 3. Os cinco tiers

O que fecha cada tier são chefes. É aqui que o desenho de 26.1 se separa do de
1.20.1: **Mowzie's, Cataclysm, Alex's Caves, Aquamirae, Bosses'Rise e Bosses of
Mass Destruction não existem em 26.1.** O elenco de chefes tem de ser outro.

| Tier | Dimensão | Quem enche | Estado |
|---|---|---|---|
| 1 | Overworld | Terralith, Dungeons and Taverns, RPG Series, classes | chefes a escolher |
| 2 | Nether | Incendium Legacy (10,8 M downloads) | chefes a confirmar em jogo |
| 3 | Twilight Forest | a progressão do próprio mod | provado, é a do mod |
| 4 | **Aerial Hell** (substituto do Aether) | dimensão do céu, dungeons e chefes | chefes a confirmar em jogo |
| 5 | End | o Ender Dragon, com o fim do pack | um chefe só, o dragão |

### Porque Aerial Hell e não Antarchy

Dois candidatos reais em 26.1 NeoForge, ambos sem dependências:

| Mod | Downloads | Licença | O que traz |
|---|---:|---|---|
| **Aerial Hell** 0.7.5 | 46 330 | CC-BY-NC-SA-4.0 | dimensão do céu com ilhas, dungeons e chefes |
| Antarchy 2.5.2 | 61 228 | All Rights Reserved | 45+ mobs, 8+ chefes, 3 dimensões |

O `Aerial Hell` faz o papel do Aether, que era uma dimensão do céu com chefes. O
`Antarchy` tem mais chefes, mas é um saco de três dimensões e não tem o perfil de
um tier. Se o Aerial Hell desiludir em jogo, o Antarchy é a troca.

## 4. As classes

Quatro oficiais mais as dez do **Fabled Roots** (GPL-3.0-or-later, 26.1 e 26.2,
sem dependências). São 14 classes, mais do que as cerca de nove do pack de 1.20.1.
As cinco classes extra do ProfessorFichte não entram: seis dos sete repositórios
são All Rights Reserved, e o dono decidiu não pedir autorização.

## 5. O que se perde, sem rodeios

- **Os chefes de qualidade.** Dos 26 mods de criaturas e chefes do pack atual,
  sobrevivem **três**: Alex's Mobs Continued, Goblin Traders e Guard Villagers.
  Nenhum deles é um mod de chefes. O elenco de 26.1 tem de vir de fora dele.
- **O Aether**, que era o tier 4.
- **A stack de performance**, Embeddium e Oculus. Em 26.x é Sodium e Iris, outros
  mods, outra configuração.
- **O YUNG's Better End Island** sobrevive, ao contrário do que eu tinha escrito:
  tem build NeoForge 26.1. A arena do dragão continua a poder ser mudada.
- **O trabalho de progressão feito até aqui.** As quests ainda não existem, mas o
  plano de chefes do `progression.md` fica sem efeito.

## 6. Riscos

- **Chefes por confirmar.** Não sei os nomes nem os IDs dos chefes do Incendium e
  do Aerial Hell. Sem eles não se escreve quest nenhuma, e é a primeira coisa a
  fazer em jogo.
- **171 mods nunca correram juntos em 26.1.** Ter ficheiro não é ter
  compatibilidade. A primeira montagem vai dar erros, e alguns vão ser
  incompatibilidades entre mods que nunca se encontraram.
- **O Fabled Roots é novo** (20 895 downloads) e ninguém o testou ao lado da RPG
  Series. As duas podem mexer nas mesmas coisas.
- **O 26.1 é uma versão intermédia.** A 26.3 é a estável atual. Mas em 26.3 não há
  FTB Quests nem Advancement Portals, por isso o 26.1 é a única escolha que
  mantém o guião e as trancas.

## 7. Estado a 2026-12-07

O manifest existe: `bombom-0.0.3\manifest.json`, **152 ficheiros**, 145
obrigatórios e 7 opcionais, `26.1.2` com `neoforge-26.1.2.130`. Foi gerado por
`.backups\gerar-manifest-26.py`, que parte de `.backups\resolve-26.1.json`
(142 mods da 0.0.2 com ficheiro NeoForge 26.1) e junta Sodium, Iris, Incendium,
Aerial Hell e Boss Checklist. Cinco dependências obrigatórias entraram pelo
fecho: Bundle API, Player Animation Lib, Critical Strike, Launchpad e MezzConfig.

Uma amostra de 14 ficheiros foi confirmada contra a API: todos declaram 26.1.2 e
NeoForge. Nada foi inventado.

O `overrides` está vazio, com as quatro pastas criadas. As 1179 configs da 0.0.2
são de 1.20.1 e não se copiam às cegas.

**Ficou de fora:** o Fancy World Animations (1452982). O ficheiro NeoForge dele
declara o Fabric API (306612) como dependência obrigatória, e o Fabric API não
existe em NeoForge. Ou é metadata errada do autor, ou o mod não serve. É visual e
não vale o risco.

## 8. Próximo passo

1. **Importar no OffPrism com Java 25** e ver o que parte no primeiro arranque.
2. **Listar os chefes** do Incendium e do Aerial Hell em jogo, com nome e ID.
3. Só depois: quests, atributos e as trancas.
