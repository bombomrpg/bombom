# Mods do ModpackBombom

Análise dos 269 itens declarados no pack bombom-0.0.2: 236 mods, 6 shaders e 27 pacotes de textura.
Minecraft 1.20.1, Forge 47.4.28, Java 17. O manifest declara 264 ficheiros.

Análise feita a 2026-12-06 a partir de:

- `bombom-0.0.2/manifest.json`, que declara os ficheiros por `projectID` e `fileID`;
- `bombom-0.0.2/modlist.html`, que dá o nome, o autor e o link de cada item;
- a API pública do Modrinth, para a descrição de 226 dos itens originais;
- a página do CurseForge, para os 37 originais que só existem lá;
- a página do CurseForge e a API do Modrinth, para os 6 mods que entraram na 0.0.2.

Uma linha por item: nome, autor e o que faz. A categoria é a função principal;
um mod que serve a duas coisas aparece naquela que mais pesa no pack.

## Resumo por categoria

| Categoria | Itens |
|---|---:|
| Otimização e performance | 24 |
| RPG: classes, magia e progressão | 12 |
| Armas, armaduras e equipamento | 10 |
| Combate e mecânicas de luta | 3 |
| Criaturas e chefes | 26 |
| Estruturas e dungeons | 21 |
| Biomas, dimensões e geração do mundo | 10 |
| Agricultura, comida e bebida | 6 |
| Utilidade, inventário e transporte | 18 |
| Construção, decoração e mobília | 5 |
| Interface, HUD e ferramentas | 10 |
| Visual, imersão e animações | 18 |
| Bibliotecas e APIs | 60 |
| Compatibilidade e correções | 13 |
| Shaders | 6 |
| Resource packs | 27 |
| **Total** | **269** |

## O que este pack é

Um pack de RPG e exploração, não um pack técnico. A espinha é a série RPG
do daedelus (Better Combat, Wizards, Archers, Paladins & Priests, Rogues &
Warriors, Skill Tree, Jewelry, Relics, Runes) com as classes extra do
Fichteee (Berserker, Elemental Wizards, Forcemaster, Witcher). Por cima
disso, muito conteúdo de mundo e de chefes: YUNG's, Moog's, Towns and Towers,
Structory, Mowzie's Mobs, L_Ender's Cataclysm, Bosses of Mass Destruction,
Bosses'Rise, Bosses Oddities, e os biomas do Terralith, Alex's Caves,
BetterEnd e Unusual End.

O lado visual é o segundo maior bloco: Fresh Animations com todas as
extensões, EMF e ETF para os modelos animados, 6 shaders e 27 pacotes de
textura. A performance fica por conta de Embeddium, ModernFix, FerriteCore,
Radium, Entity Culling, BadOptimizations e afins, e há 60 bibliotecas e 13
correções a segurar o resto.

A partir da 0.0.2 entram seis mods de progressão e de mundo: FTB Quests, FTB
Teams e FTB Library fazem o guião, o Advancement Portals tranca as dimensões
atrás de conquistas, e o Twilight Forest e o Aether acrescentam os dois
últimos tiers. O plano completo está em `docs/progression.md`.

## Otimização e performance (24)

- **[DRD] Dynamic Render Distance** (Bahanos) - Ajusta a distância de render em tempo real conforme os FPS; sem cortes visíveis e compatível com o Bobby.
- **AI Improvements: Performance Tuning** (QueenOfMissiles) - Alivia o custo da IA vanilla, com opção de desligar comportamentos.
- **AllTheLeaks (Memory Leak Fix)** (Uncandango) - Corrige fugas de memória conhecidas do Forge.
- **Alternate Current** (SpaceWalkerRS) - Reimplementação do redstone sem depender de ticks de localização; menos CPU.
- **BadOptimizations** (thosea) - Otimizações fora do render: luz, partículas, HUD.
- **Chunky (Forge/NeoForge)** (pop4959) - Pré-geração de chunks, para deixar o mundo pronto antes de explorar.
- **Clumps** (Jaredlll08) - Junta orbes de experiência para reduzir entidades e lag.
- **Collections Of Optimizations** (Misanthropy) - Conjunto de microlotimizações de cliente e servidor.
- **Connectivity** (someaddon) - Melhora a camada de rede entre cliente e servidor e reduz cortes de ligação.
- **Dynamic FPS** (juliand665) - Baixa o consumo quando a janela está em segundo plano ou em pausa.
- **Embeddium** (FiniteReality) - Porte do Sodium para Forge: render rápido e compatível com shaders.
- **Embeddium (Rubidium) Extra** (dima_dencep) - Definições extra de render por cima do Embeddium.
- **Entity Culling Fabric/Forge** (tr7zw) - Esconde blocos e entidades fora do campo de visão, com tracado assíncrono.
- **FastFurnace** (Shadows_of_Fire) - Fornalhas mais rápidas através de cache de receitas.
- **FastSuite** (Shadows_of_Fire) - Otimiza o sistema de receitas inteiro.
- **FastWorkbench** (Shadows_of_Fire) - Otimiza a bancada de trabalho.
- **FerriteCore ((Neo)Forge)** (malte0811) - Reduz o consumo de memória dos modelos de bloco e de item.
- **Ksyxis** (VidTu) - Acelera o carregamento do mundo cortando chunks que não são precisos.
- **ModernFix** (embeddedt) - Performance e correções: menos memória, arranque mais rápido, vários bugs do Forge.
- **Radium Reforged** (Asek3) - Porte do Lithium para Forge: otimização do lado do servidor.
- **Server Performance - Smooth Chunk Save** (someaddon) - Espalha a gravação de chunks, evitando picos de lag.
- **Sodium/Embeddium Extras** (Txni) - Definições extra do Embeddium/Rubidium, no espírito do Sodium Extra.
- **spark** (Iucko) - Profiler: encontra o que está a travar o cliente ou o servidor.
- **Structure Layout Optimizer** (telepathicgrunt) - Otimiza a geração de estruturas jigsaw.

## RPG: classes, magia e progressão (12)

- **Berserker (RPG Series Plus)** (Fichteee) - Classe Berserker: transe de combate e dano crescente.
- **Elemental Wizards (RPG Series Plus)** (Fichteee) - Classe de mago elemental, com feitiços de cada elemento.
- **Forcemaster (RPG Series Plus)** (Fichteee) - Classe Forcemaster: punhos, artes marciais e feitiços de impacto.
- **More RPG Classes - Skill Tree (RPG Series Plus)** (Fichteee) - Árvore de habilidades para as classes do More RPG.
- **Paladins & Priests (RPG Series)** (daedelus_dev) - Classes de paladino e sacerdote, com cura e proteção.
- **Pufferfish's Skills [Fabric & Forge & NeoForge]** (Pufferfish) - Sistema de skills e atributos com árvore própria.
- **Realm RPG: Quests & Rewards** (NoCube) - Missões dadas por aldeões, com recompensas.
- **Rogues & Warriors (RPG Series)** (daedelus_dev) - Classes de ladino e guerreiro, com habilidades marciais.
- **Runes** (daedelus_dev) - Runas que servem de munição para feitiços.
- **Skill Tree (RPG Series)** (daedelus_dev) - Árvore de habilidades que define a classe do jogador.
- **Witcher (RPG Series Plus)** (Fichteee) - Classe Witcher: caça a monstros com poções e sinais.
- **Wizards (RPG Series)** (daedelus_dev) - Classe de mago: arcano, fogo e gelo.

## Armas, armaduras e equipamento (10)

- **Accessories** (Blodhgarm) - Sistema de acessórios data-driven, alternativa ao Curios para slots extra.
- **Archers (RPG Series)** (daedelus_dev) - Série RPG dos arqueiros: arcos, flechas e habilidades de pontaria.
- **Archers Expansion (RPG Series Plus)** (Fichteee) - Extensão do Archers com conteúdo extra e feitiços.
- **Armory (RPG Series)** (daedelus_dev) - Conjuntos de armadura com desenhos próprios e bónus de conjunto.
- **Arsenal (RPG Series)** (daedelus_dev) - Armas lendárias obtidas por conquista, não por crafting.
- **Artifacts** (ochotonida) - Itens de tesouro (trinkets) encontrados a explorar.
- **Better Weaponry - Better Combat [Fabric & Forge]** (WoroxIV) - Armas novas desenhadas para o Better Combat.
- **Fantasy Armor (Medieval Series)** (Kenddie) - Conjuntos de armadura medievais com modelos 3D.
- **Jewelry (RPG Series)** (daedelus_dev) - Gemas encontradas em profundidade, transformadas em joias com poderes.
- **Relics (RPG Series)** (daedelus_dev) - Trinkets poderosos da série RPG.

## Combate e mecânicas de luta (3)

- **Better Combat [Fabric & Forge]** (daedelus_dev) - Reescreve o combate corpo a corpo: alcance real, arcos de golpe, duas mãos.
- **Combat Roll [Fabric & Forge]** (daedelus_dev) - Rolamento de combate, com atributos e encantamentos ligados.
- **Cut Through** (Fuzs) - Deixa acertar em criaturas através de erva alta e blocos transparentes sem os partir.

## Criaturas e chefes (26)

- **Adorable Hamster Pets** (The_Scarlet_Fox) - Hamsters de estimação com genética processual, variantes selvagens e inventário nas bochechas.
- **Alex's Mobs** (sbom_xela) - Mais de 85 criaturas novas, com equipamento e drops próprios.
- **Alex's Mobs Continued** (CodxIO) - Continuação não oficial do Alex's Mobs, com correções e portes para versões novas.
- **Aquamirae 🧩 Forge/NeoForge** (Obscuria) - Cemitério de navios e criaturas abissais, com chefe próprio.
- **Archie's Dinosaurs** (eternalcreations) - Dinossauros domesticáveis e montáveis.
- **Ben's Sharks** (benndevs) - Tubarões com comportamento simples e drops.
- **Bosses Oddities** (praizazdd) - Chefe Queen of Orchid, com santuário, coração de invocação e equipamento próprio.
- **Bosses of Mass Destruction [Forge | NeoForge]** (Cerbon) - Chefes com arena própria desenhados para combate de equipa.
- **Bosses'Rise - Epic Souls like boss fights** (blockfactorystudio) - Chefes estilo souls-like, com esquiva e padrões de ataque.
- **Crazy Chocobos!** (DragN0007) - Chocobos do Final Fantasy, domesticáveis e montáveis.
- **Essence of the Wild** (Funado15) - Refaz animais vanilla (ratos, raposas, ovelhas com leite, patos, lebres) e acrescenta javali montável, saco-cama, canhão de teia e árvores de manga.
- **Faunify** (Peppercorn) - Animais selvagens e de estimação adicionais.
- **Goblin Traders** (MrCrayfish) - Goblins comerciantes escondidos em cavernas, com trocas próprias.
- **Guard Ribbits** (sunbatheproductions28) - Guardas nas aldeias dos Ribbits.
- **Guard Villagers** (almightytallestred) - Aldeões armados que defendem as aldeias.
- **H's bosses** (Heilru) - Chefes adicionais do autor Heilru.
- **Hybrid Aquatic** (HybridLabs) - Rios, pântanos, oceanos e cavernas submersas mais ricos, com fauna nova.
- **Icy's Better Horses** (icywhenhot) - Reescreve os cavalos como companheiros de longo prazo, com progressão.
- **Inhabitants** (JeremySeq) - Criaturas novas com comportamentos e interações distintas.
- **Insects: Recrafted** (fapdos) - Insetos espalhados pelo mundo, alguns comestíveis.
- **L_Ender 's Cataclysm** (mcl_ender) - Dungeons e chefes de combate pesado, com equipamento próprio.
- **Mowzie's Mobs** (bobmowzie) - Criaturas e chefes com IA, atmosfera e animação próprias.
- **New Gem Crabs** (praizazdd) - Caranguejos que dão gemas.
- **Oceanic Realms** (leomard0_o) - Vida marinha nova: tubarões, atuns, peixe-vela e dolphinfish; projeto já sem atualizações.
- **Ribbits** (joosh_7889) - Aldeias de sapos no pântano, com música.
- **Useful Ribbits** (Rogue_one12) - Ribbits que trabalham para ti: apoio e armazenamento.

## Estruturas e dungeons (21)

- **Box of Structures: Aquamirae** (boxknight) - Cinco estruturas novas para o Ice Maze do Aquamirae: faróis, cavernas de gelo com tesouro.
- **Call of Yucatán** (Unusual_Squad) - Dungeons inspiradas na mitologia maia.
- **Epic Structures: Jungle Temples** (ATii) - Templos de selva grandes, com salas e loot.
- **Farmers Structures** (BlackAuresArt) - Estruturas que ensinam as mecânicas do Farmer's Delight.
- **Legendary Shrines** (legendary_workshop) - Santuários espalhados pelo mundo, com loot e desafios.
- **MES - Moog's End Structures** (finndog_123) - Muitas estruturas no End, no estilo vanilla.
- **MOS - Moog's Ocean Structures** (finndog_123) - Mais de 100 estruturas oceânicas no estilo vanilla.
- **MSS - Moog's Soaring Structures** (finndog_123) - Ilhas flutuantes com loot, criaturas e dungeons.
- **Realm RPG: Fallen Adventurers** (NoCube) - Esqueletos de aventureiros caídos com tesouro, no estilo vanilla.
- **Structory** (botanydev) - Estruturas atmosféricas com um fio de história leve.
- **Structure Essentials** (someaddon) - Localiza estruturas e alivia o custo da geração.
- **Structurify - Structure Control** (Faboslav) - Controlo de estruturas sem datapacks: espaçamento, sobreposição, terreno plano.
- **TONI's Better Shipwrecks: Sunken Ships & Pirate Wrecks (Forge/Fabric)** (Toni_Carter) - Naufrágios e restos de piratas melhorados.
- **Towns and Towers** (Biban_Auriu) - Aldeias, postos de pillagers e navios novos.
- **YUNG's Better Desert Temples (Forge/NeoForge)** (YUNGNICKYOUNG) - Redesenho dos templos do deserto.
- **YUNG's Better Dungeons (Forge/NeoForge)** (YUNGNICKYOUNG) - Redesenho das dungeons vanilla.
- **YUNG's Better End Island (Forge/NeoForge)** (YUNGNICKYOUNG) - Reformula a ilha principal do End e a luta com o dragão.
- **YUNG's Better Ocean Monuments (Forge/NeoForge)** (YUNGNICKYOUNG) - Redesenho dos monumentos oceânicos.
- **YUNG's Better Strongholds (Forge/NeoForge)** (YUNGNICKYOUNG) - Redesenho das fortalezas.
- **YUNG's Better Witch Huts (Forge/NeoForge)** (YUNGNICKYOUNG) - Cabanas de bruxa reformuladas no pântano.
- **YUNG's Bridges (Forge/NeoForge)** (YUNGNICKYOUNG) - Pontes naturais espalhadas pelo mundo.

## Biomas, dimensões e geração do mundo (10)

- **Alex's Caves** (sbom_xela) - Seis biomas de caverna raros no Overworld, com criaturas e chefes próprios.
- **BetterEnd: Before Dawn** (Raijin2312) - Porte do BetterEnd: biomas e conteúdo do End.
- **Coral Up** (Coda1552) - Corais arbustivos e altos, obtidos com farinha de osso.
- **Geophilic – Vanilla Biome Overhauls** (bebebea_loste) - Reformula biomas vanilla do Overworld sem os substituir.
- **Streams Reflowing** (NiceJohn) - Riachos que correm pelo terreno.
- **Terralith** (Starmute) - Quase 100 biomas novos, construídos só com blocos vanilla.
- **The Aether** (TheAetherTeam) - Dimensão do céu, com três dungeons, chefes e sistema de acessórios.
- **The Endergetic Expansion** (TeamAbnormals) - Reformula o visual e os biomas do End.
- **The Twilight Forest** (Benimatic) - Dimensão da floresta do crepúsculo, com progressão própria por chefes.
- **Unusual End** (Sweetygamer) - End melhorado no estilo vanilla+.

## Agricultura, comida e bebida (6)

- **[Let's Do] Lili's Lucky Lures** (satisfy) - Pesca com equipamento novo: cana, chapéu, dinamite, e pools de peixe e detritos.
- **Aquamirae Delight** (tinfoilknight) - Pratos e compatibilidade entre o Aquamirae e o Farmer's Delight.
- **Drink Beer Refill** (DragonsPlus) - Cerveja, destilaria e trocas de bar.
- **Farmer's Delight** (vectorwing) - Expansão de agricultura e cozinha, com panela, tábua de cortar e novos cultivos.
- **Hybrid Delights** (HybridLabs) - Pratos que ligam a fauna do Hybrid Aquatic ao Farmer's Delight.
- **Stardew Fishing** (garflemn) - Minijogo de pesca inspirado no Stardew Valley.

## Utilidade, inventário e transporte (18)

- **Advancement Portals** (Bandit_Bytes) - Tranca dimensões atrás de conquistas e diz ao jogador o que ainda falta.
- **Bountiful** (Ejektaflex) - Quadros de contratos que pagam por recolher blocos e itens.
- **Bridging Mod** (CG360) - Coloca blocos à distância, estilo reacharound, sem construir pontes à mão.
- **Carry On** (Tschipp) - Levantar e transportar baús, fornalhas e animais.
- **Corpse** (henkelmax) - Deixa um corpo com o inventário onde morres, em vez de espalhar tudo pelo chão.
- **Essential Mod** (SparkUniverse_) - Mundos hospedados, chat de amigos e cosméticos, num só mod.
- **FTB Quests** (FTB) - Guião do pack: capítulos, tarefas e recompensas. É a espinha da progressão.
- **FTB Teams** (FTB) - Equipas e progressão partilhada das quests.
- **Gliders** (Jeryn) - Planadores para atravessar terreno e amortecer quedas.
- **Lootr (Forge & NeoForge)** (Noobanidus) - Baús de loot instanciados por jogador, ninguém fica sem nada.
- **PlayerRevive** (CreativeMD) - Reanimação de jogadores caídos em vez de morte imediata.
- **Profet's Timber** (Profet) - Corta a árvore inteira com um golpe.
- **Quark** (Vazkii) - Coleção grande de pequenas melhorias vanilla, com decoração e automação simples.
- **Shippy Ships** (Caesius_Leo) - Navios navegáveis para explorar o mundo.
- **Sophisticated Backpacks** (P3pp3rF1y) - Mochilas colocáveis no mundo, com cores e melhorias.
- **Trade Cycling** (henkelmax) - Troca as ofertas dos aldeões sem partir a bancada.
- **TrashSlot** (BlayTheNinth) - Slot de lixo arrastável em todos os inventários.
- **Weather Glass** (duffopuffo) - Item que mostra a previsão do tempo.

## Construção, decoração e mobília (5)

- **Amendments** (plantspookable) - Pequenas mudanças em blocos vanilla: lanternas penduradas, tochas, vasos.
- **MrCrayfish's Furniture Mod (Legacy)** (MrCrayfish) - Mobília clássica do MrCrayfish, versão Legacy.
- **MrCrayfish's Furniture Mod: Refurbished** (MrCrayfish) - A mobília reformulada, com blocos funcionais como frigorífico e forno.
- **Placeable Items** (Ferdz_) - Deixa colocar itens no chão como decoração.
- **Supplementaries** (MehVahdJukaar) - Blocos e objetos vanilla+: frascos, placas, torneiras, catapultas, vasos, luzes.

## Interface, HUD e ferramentas (10)

- **Advancement Plaques [Neo/Forge]** (Grend_G) - Substitui o aviso de conquista do canto do ecrã por placas animadas.
- **AppleSkin** (squeek502) - Mostra fome, saturação e o valor de comida na barra e na tooltip dos itens.
- **Better Search** (Rivalzin) - Pesquisa tolerante a erros na busca de itens do jogo e dos mods.
- **Equipment Compare [Neo/Forge]** (Grend_G) - Compara o equipamento vestido com o que tens na mão, na tooltip.
- **Jade 🔍** (Snownee) - Mostra o que estás a olhar: bloco, criatura, conteúdo, com ícones.
- **JEI++(JEI Plus)** (lingmu) - Extras e ajustes de qualidade de vida por cima do JEI.
- **Just Enough Items (JEI)** (mezz) - Ver receitas e usos de qualquer item; é a base de muitos outros mods.
- **Just Zoom** (Keksuccino) - Zoom com mais opções e melhoria da luneta.
- **Modmenu (Forge Port)** (AizOf_Developer) - Lista de mods com ícones, busca, ordenação e edição de configs dentro do jogo.
- **Nature's Compass** (Chaosyr) - Localiza biomas em qualquer ponto do mundo.

## Visual, imersão e animações (18)

- **[EMF] Entity Model Features [Fabric & Forge]** (Traben) - Substitui os modelos das entidades pelo formato OptiFine (CEM), o que permite modelos animados.
- **[ETF] Entity Texture Features - [Fabric & Forge]** (Traben) - Texturas de entidade aleatórias e emissivas no formato OptiFine; é a base dos pacotes com Fresh Animations.
- **Chat Heads** (dzwdz) - Mostra a cara de quem fala no chat.
- **Fancy World Animations [FWA]** (maDU59_) - Anima blocos interativos: portas, alçapões, alavancas, botões, lanternas.
- **Fusion (Connected Textures)** (SuperMartijn642) - Texturas ligadas e modelos extra para resource packs.
- **Immersive Melodies** (Conczin) - Instrumentos tocáveis, com melodias próprias e audíveis em multiplayer.
- **Immersive Walk** (Javieljefe) - Tecla para andar devagar, a pé ou montado.
- **Oculus** (Asek3) - Porte do Iris para Forge, carrega os shaders.
- **Particular ✨ Reforged** (Project8gbDeRam) - Efeitos visuais de ambiente feitos à mão.
- **Show the Lyrics** (FireStund) - Mostra a letra da música que está a tocar, no ecrã.
- **Smooth Loading Screen** (TechyTechster) - Transição suave entre a seleção de mundo e o jogo.
- **Sodium/Embeddium Dynamic Lights** (Txni) - Luzes dinâmicas (item na mão ilumina) para o Embeddium.
- **Subtle Effects** (MincraftEinstein) - Partículas e sons discretos que dão vida ao mundo.
- **SWAY API** (RazorPlay01) - Interação e deformação realista da folhagem.
- **Swivel - Better 3rd Person / Third Person Camera, Free Look & Orbit Camera (Controller Support)** (comedy) - Câmara em terceira pessoa reformulada, com free look e suporte de comando.
- **Toni's Immersive Lanterns** (Txni) - Lanternas com luz dinâmica e física, compatíveis com acessórios.
- **Touch'n Motion** (stradat) - Anima as mãos e os pés do jogador ao interagir com o mundo; precisa de um modelo EMF como o Fresh Animations Player Extension.
- **Windy: Configurable** (MacatMovie) - Vento configurável: folhagem e partículas com movimento.

## Bibliotecas e APIs (60)

- **Advanced Wall Climber API** (Nyfaria) - API que dá a entidades a capacidade de trepar paredes como aranhas.
- **Architectury API** (shedaniel) - Camada comum entre Forge e Fabric.
- **Armor Model API** (daedelus_dev) - Renderiza armaduras com modelos Bedrock/GeckoLib pelo pipeline vanilla.
- **Astemir Re Lib** (Astemir) - Biblioteca do Astemir para os mods dele.
- **Athena** (terrariumearth) - Biblioteca do Terrarium, usada para texturas e eventos dos mods do autor.
- **BaguetteLib** (Project8gbDeRam) - Biblioteca para morte e inventário (Project8gbDeRam).
- **Balm** (BlayTheNinth) - Camada de abstração multi-loader do BlayTheNinth.
- **BCLib: Before Dawn** (Raijin2312) - Porte do BCLib, base dos mods BetterX (BetterEnd) no Forge.
- **Biolith** (Prospector) - Colocação de biomas com distribuição controlada.
- **Blueprint** (TeamAbnormals) - Framework dos mods da Team Abnormals.
- **CERBON's API [Forge | Fabric | NeoForge]** (Cerbon) - Biblioteca dos mods do CERBON.
- **Citadel** (sbom_xela) - Biblioteca leve do sbom_xela, usada pelo Alex's Mobs.
- **Cloth Config API (Fabric/Forge/NeoForge)** (shedaniel) - Biblioteca de ecrãs de configuração.
- **Codxlib** (CodxIO) - Biblioteca partilhada dos mods do Codx.
- **CreativeCore** (CreativeMD) - Biblioteca base do CreativeMD.
- **Cristel Lib** (Cristelknight) - Biblioteca de configuração de estruturas e de datapacks em runtime.
- **Cupboard** (someaddon) - Utilitários partilhados dos mods do someaddon.
- **Curios API** (TheIllusiveC4) - API de slots de acessório: anéis, cintos, amuletos.
- **Forgified Fabric API** (Su5eD) - Reimplementa a Fabric API em cima do Forge, para mods Fabric via Connector.
- **Fragmentum 🧩 Forge** (Obscuria) - Framework leve da coleção Obscuria.
- **Framework** (MrCrayfish) - Biblioteca do MrCrayfish, base dos mods dele.
- **FTB Library** (FTB) - Biblioteca de GUI e código comum dos mods da FTB.
- **Fzzy Config** (fzzyhmstrs) - Biblioteca de configuração com ecrã automático e sincronização cliente-servidor.
- **GeckoLib** (Gecko) - Biblioteca de animação 3D para entidades, blocos, itens e armaduras.
- **Hybrid API [HAPI]** (HybridLabs) - Biblioteca que liga os mods da Hybrid Labs.
- **Iceberg [Neo/Forge]** (Grend_G) - Biblioteca de eventos e utilitários (Grend).
- **Ingenium API** (Caesius_Leo) - API de base para o Shippy Ships e canhões.
- **Integrated API** (CraisinLord) - Biblioteca da série Integrated Structures.
- **Kambrik** (Ejektaflex) - Biblioteca Kotlin.
- **Konkrete** (Keksuccino) - Biblioteca do Keksuccino.
- **Kotlin for Forge** (thedarkcolour) - Carregador de Kotlin para mods Forge.
- **Library Ferret - Forge** (jtl_elisa) - Biblioteca dos mods do jtl_elisa.
- **Lionfish API** (mcl_ender) - API de animação leve, usada pelo L_Ender's Cataclysm.
- **Lithostitched** (Apollo) - Mais controlo e compatibilidade na geração de mundo.
- **Modonomicon** (kli_kli) - Documentação dentro do jogo, estilo Thaumonomicon.
- **Moog's Structure Lib (moogs_structures)** (finndog_123) - Biblioteca das estruturas do Moog.
- **Moonlight Lib** (MehVahdJukaar) - Moonlight Lib: datapacks dinâmicos, atividades de aldeões, marcadores de mapa.
- **More RPG Library** (Fichteee) - Biblioteca das classes e do conteúdo More RPG.
- **Obscure API 🧩 Forge** (Obscuria) - Biblioteca auxiliar dos mods da Obscuria.
- **Patchouli** (Vazkii) - Documentação em livro para mods e modpacks.
- **Placebo** (Shadows_of_Fire) - Biblioteca dos mods do Shadows_of_Fire.
- **Platform** (BlackGear) - Camada comum Forge/Fabric em cima do Architectury.
- **playerAnimator** (KosmX) - Anima jogadores e modelos; é a base do Better Combat.
- **Puzzles Lib** (Fuzs) - Biblioteca dos mods do Fuzs.
- **Ranged Weapon API** (daedelus_dev) - API para criar arcos e bestas funcionais.
- **Resourceful Config** (ThatGravyBoat) - Configuração multiplataforma para mods.
- **Shield API** (TheRedBrain) - Escudos com modelos próprios.
- **Sinytra Connector** (Su5eD) - Deixa correr mods Fabric no Forge e no NeoForge.
- **Sophisticated Core** (P3pp3rF1y) - Biblioteca das mochilas e dos baús Sophisticated.
- **Spell Engine** (daedelus_dev) - Biblioteca de magia data-driven.
- **Spell Power Attributes** (daedelus_dev) - Atributos de poder de feitiço e efeitos ligados.
- **Structure Pool API** (daedelus_dev) - API para injetar estruturas nos pools.
- **TerraBlender (Forge)** (TheAdubbz) - Registo de biomas de forma compatível com outros mods.
- **TONI's Core Lib** (Toni_Carter) - Biblioteca base dos mods do Toni.
- **TONI's Structure Lib** (Toni_Carter) - Biblioteca de estruturas do Toni.
- **TxniLib** (Txni) - Biblioteca dos projetos do Txni.
- **WunderLib: Before Dawn** (Raijin2312) - Biblioteca dos mods BetterX no Forge.
- **YetAnotherConfigLib** (isXander) - Biblioteca de ecrãs de configuração (YACL).
- **YUNG's API (Forge/NeoForge)** (YUNGNICKYOUNG) - Biblioteca dos mods do YUNG.
- **Zeta** (Vazkii) - Biblioteca dos mods modulares do Vazkii.

## Compatibilidade e correções (13)

- **Blueprint Texture Issue Fix** (Txni) - Corrige problemas de textura causados pelo Blueprint.
- **BossesRise DodgeRoll Removal Fix** (Maaavs) - Tira o rolamento de esquiva do Bosses'Rise para não colidir com o Combat Roll.
- **Corpse x Curios API Compat** (Project8gbDeRam) - Faz o Corpse equipar outra vez os itens de Curios depois de recuperar o corpo.
- **EMF Compat: Better Combat** (stradat) - Faz o Better Combat funcionar com modelos de jogador animados pelo EMF.
- **EMF Compat: Carry On** (stradat) - O mesmo para o Carry On.
- **EMF Compat: Core** (stradat) - Base comum da família EMF Compat.
- **EMF Compat: Gliders** (stradat) - O mesmo para os Gliders.
- **EMF Compat: Immersive Melodies** (stradat) - O mesmo para os Immersive Melodies.
- **Integrated Bosses of Mass Destruction** (Aarods) - Reintegra as estruturas do BOMD no mundo com as melhorias da série Integrated.
- **Integrated Mowzie's Mobs** (Aarods) - O mesmo para as estruturas do Mowzie's Mobs.
- **Integrated Patches** (Aarods) - Correções para problemas de geração do Integrated API.
- **Model Gap Fix** (MehVahdJukaar) - Corrige fendas nos modelos de bloco e de item.
- **Not Enough Crashes (Forge)** (NatanFudge) - Relatórios de crash melhores e menos perda de mundo quando algo falha.

## Shaders (6)

- **ARTShade** (Arthiya) - Shader estilizado, brilhante, de fantasia.
- **Complementary Shaders - Unbound** (EminGT) - Shader de referência: qualidade alta com bom desempenho.
- **E-LITE shaders (MakeUp edit)** (Entokito) - Edição leve do MakeUp: rápido e muito configurável.
- **I Like Vanilla** (what42pizza) - Melhora o estilo vanilla sem o substituir.
- **MakeUp - Ultra Fast | Shaders** (XavierFST) - Melhor relação qualidade/desempenho, adaptável a PCs fracos.
- **Miniature Shader** (ukrech) - Muito leve, com sombras e reflexos.

## Resource packs (27)

- **(Bee's) Fancy Crops** (bebebea_loste) - Plantações mais bonitas, compatíveis com mods.
- **[Moonsu] Better GUI for Villagers!** (Moongosu) - Interface de trocas com aldeões inspirada num mercado.
- **Armory Conglomery** (lukidon) - Armaduras vanilla com aspeto renovado.
- **Bees Reimagined** (Reijvi) - Abelhas redesenhadas.
- **Better Lily Pads** (Jacosvaldo) - Deixa apoiar tochas e outros blocos em nenúfares.
- **Better Minecarts** (synth_24) - Minecarts de diamante; na prática é um mod pequeno, veio no pacote como textura.
- **BetterHotbar+** (T2rtleStudio) - Barra de atalhos e interface clara/escura, mais bonitas.
- **Boss Refreshed** (lukidon) - Modelos de chefes renovados.
- **Canoe Boats** (caninegray) - Barcos em forma de canoa.
- **Colourful Containers Dark Mode GUI** (Kingybu) - Interfaces de contentores em modo escuro, por cor de bloco.
- **Enchanting Table Magic Circle** (Jacosvaldo) - Círculo mágico na mesa de encantamentos quando te aproximas.
- **Fast Better Grass** (robotkoer) - Erva que usa a textura do topo nos lados, sem custo de desempenho.
- **Fast Better Grass For Simple Grass Flowers** (Jacosvaldo) - Compatibilidade entre o Fast Better Grass e o Simple Grass Flowers.
- **Fishing Rod 3D Reimagined** (Mweed) - Cana de pesca em 3D no estilo vanilla.
- **Fragrant Flowers: Expanded** (MacatMovie) - Flores com mais detalhe.
- **Fresh Animations** (FreshLX) - Animações de entidades ao estilo dos trailers.
- **Fresh Animations: Creepers** (FreshLX) - Extensão do Fresh Animations para creepers.
- **Fresh Animations: Player Extension** (FreshLX) - Animações de jogador no estilo Fresh Animations; é o modelo que o Touch'n Motion usa.
- **Fresh Animations: Quivers** (FreshLX) - Aljavas nos esqueletos.
- **Golems Refreshed + Fresh Animations** (lukidon) - Golems renovados, compatíveis com Fresh Animations.
- **Hydron - Clear Water** (PrecisionZero) - Água mais transparente.
- **Just Fancy Torches** (SR400X) - Tochas com modelo novo.
- **Leaves Experience+** (Kryqu) - Folhagem mais densa, no estilo vanilla.
- **Mobs Refreshed + Fresh Animations** (lukidon) - Criaturas renovadas com Fresh Animations.
- **More Piglins with Fresh Animation** (Fabich_GM) - Variantes de piglin com Fresh Animations.
- **Simple Grass Flowers** (2dwisp) - Flores e pedras discretas na erva, podzol, micélio e nylium.
- **Villagers Refreshed** (lukidon) - Aldeões redesenhados.

## Notas da análise

- `overrides/mods` está vazio. Os 269 itens vêm todos do CurseForge pelo
  `manifest.json`, por isso a lista deste documento é a lista real do pack.
- O `modlist.html` classifica 27 itens como pacote de textura e 6 como shader.
  O Better Minecarts aparece como textura mas é um mod pequeno, e é assim que
  o pack o vai instalar.
- `overrides/shaderpacks` só tem os nomes dos 4 shaders com extensão `.zip.txt`,
  ou seja os ficheiros não estão no export. Os shaders desta lista são os que
  o `manifest.json` instala.
- As bibliotecas existem para servir outros mods e não mudam o jogo sozinhas.
  Se o pack falhar ao arrancar, a falta de uma delas é a primeira coisa a
  verificar; com a 0.0.2 passam a ser 60.
- As entradas de compatibilidade e correção existem por causa de conflitos
  concretos: os EMF Compat porque o Fresh Animations muda os modelos do
  jogador, o BossesRise DodgeRoll Removal Fix porque o Combat Roll e o
  Bosses'Rise usam a mesma tecla, e o Integrated Patches porque a geração do
  Integrated API parte com certas combinações de estruturas.
