# Chefes por ID

Inventário medido a 2026-12-07, lendo as chaves `entity.<mod>.<id>` dos ficheiros
`lang/en_us.json` dentro dos jars da instância. Não é memória nem documentação de
mod: é o que os jars dizem.

A coluna "Onde" mede bioma, estrutura, dimensão e o tier proposto. O tier segue a
dimensão: Overworld = tier 1, Nether = tier 2, End = tier 5. O que não está
provado pelos jars fica marcado "a confirmar em jogo".

Serve para escrever as quests.

## Bosses'Rise (`block_factorys_bosses`)

O mod com mais chefes utilizáveis. Estrutura própria para cada um.

| ID | Nome | Onde |
|---|---|---|
| `block_factorys_bosses:infernal_dragon` | Ashlord, The Infernal Dragon | dragon_tower / plains, jungle, savanna, swamp e outros / Overworld / tier 1 |
| `block_factorys_bosses:kraken` | Nerakyss, The Kraken | kraken_ship / deep ocean / Overworld / tier 1 |
| `block_factorys_bosses:sandworm` | Sirok, The Sandworm | sandworm_nest / desert / Overworld / tier 1 |
| `block_factorys_bosses:underworld_knight` | Helvar, the Underworld Knight | underworld_arena / nether_wastes, soul_sand_valley / Nether / tier 2 |
| `block_factorys_bosses:yeti` | Skor, The Yeti | yeti_hideout / snowy_plains / Overworld / tier 1 |
| `block_factorys_bosses:pirate_captain` | Pirate Captain, minichefe de estrutura | sem estrutura própria medida / a confirmar em jogo |

Tem 41 entidades registadas ao todo, mas a maioria são partes e projéteis
(`kraken_tentacle`, `rift_projectile`, `ice_spike`, `cage`). Só as seis acima são
alvos de quest.

## H's bosses (`hs_bosses`)

| ID | Nome | Onde |
|---|---|---|
| `hs_bosses:sand_warrior` | Sand Warrior | sand_warrior_arena / desert / Overworld / tier 1 (minichefe) |

Um chefe só, e é um nome pequeno para um tier. Serve como mini-chefe.

## L_Ender's Cataclysm (`cataclysm`)

102 entidades, das quais cerca de uma dúzia são chefes. Os nomes não seguem
padrão, por isso a lista sai da leitura directa e não de uma busca por palavras.

| ID | Nota | Onde |
|---|---|---|
| `cataclysm:the_leviathan` | chefe do oceano, estrutura própria | sunken_city / deep ocean / Overworld / tier 1 |
| `cataclysm:ignis` | chefe do Nether, estrutura própria | burning_arena / nether_wastes / Nether / tier 2 (estrutura a confirmar em jogo) |
| `cataclysm:the_harbinger` | chefe, estrutura própria | ancient_factory / underground (is_underground) / Overworld / tier 1 |
| `cataclysm:maledictus` | chefe, estrutura própria | frosted_prison / snowy_plains / Overworld / tier 1 |
| `cataclysm:ancient_remnant` | chefe, deserto | cursed_pyramid / desert / Overworld / tier 1 |
| `cataclysm:ender_guardian` | chefe, é o guardião do portal do End | ruined_citadel / end_highlands, end_midlands / End / tier 5 (estrutura a confirmar em jogo) |
| `cataclysm:netherite_monstrosity` | chefe, Nether | soul_black_smith / crimson_forest, nether_wastes, soul_sand_valley, warped_forest / Nether / tier 2 |
| `cataclysm:scylla` | chefe, oceano | não confirmado / oceano / a confirmar em jogo |
| `cataclysm:the_prowler` | chefe | não medido / a confirmar em jogo |
| `cataclysm:the_watcher` | chefe | não medido / a confirmar em jogo |
| `cataclysm:kobolediator` | mini-chefe | desert_site / desert / Overworld / tier 1 (minichefe) |
| `cataclysm:wadjet` | mini-chefe | não medido / a confirmar em jogo |

O `ender_guardian` é o que interessa ao tier 5: se ele guarda o portal do End,
o tier 5 ganha um chefe antes do dragão.

## Mowzie's Mobs (`mowziesmobs`)

| ID | Nome | Onde |
|---|---|---|
| `mowziesmobs:ferrous_wroughtnaut` | Ferrous Wroughtnaut | wrought_chamber / biomas overworld (has_mowzie_structure) / Overworld / tier 1 |
| `mowziesmobs:frostmaw` | Frostmaw | frostmaw_spawn / biomas overworld (has_mowzie_structure) / Overworld / tier 1 |
| `mowziesmobs:umvuthi` | Umvuthi, the Sunbird | umvuthana_grove / biomas overworld (has_mowzie_structure) / Overworld / tier 1 |
| `mowziesmobs:naga` | Naga, mini-chefe | monastery / biomas overworld (has_mowzie_structure) / Overworld / tier 1 (minichefe) |

## Alex's Caves (`alexscaves`)

92 entidades, mas só três com cara de chefe:

| ID | Nome | Onde |
|---|---|---|
| `alexscaves:atlatitan` | Atlatitan | abyssal_chasm / caverna Overworld / tier 1 (estrutura a confirmar em jogo) |
| `alexscaves:relicheirus` | Relicheirus | candy_cavity / caverna Overworld / tier 1 (estrutura a confirmar em jogo) |
| `alexscaves:luxtructosaurus` | aparece só numa mensagem, confirmar em jogo | não confirmado / a confirmar em jogo |

## Aquamirae (`aquamirae`)

| ID | Nome | Onde |
|---|---|---|
| `aquamirae:captain_cornelia` | Captain Cornelia | pirate_outpost / pirate_ship / ice_maze / Overworld (oceano) / tier 1 |
| `aquamirae:maze_mother` | Maze Mother | não confirmado / a confirmar em jogo |
| `aquamirae:shipbreaker` | Shipbreaker, a confirmar | não confirmado / a confirmar em jogo |

## O que falta medir

1. **Onde cada um nasce.** Feito para os boss com estrutura própria medida. Resta
   confirmar em jogo: `pirate_captain`, `ignis`, `ender_guardian`, `scylla`,
   `the_prowler`, `the_watcher`, `wadjet`, `atlatitan`, `relicheirus`,
   `luxtructosaurus`, `maze_mother`, `shipbreaker`.
2. **Qual é o tier de cada um.** O tier segue a dimensão: Overworld = 1, Nether =
   2, End = 5. O `ignis` e o `netherite_monstrosity` são claramente do tier 2.
3. **O `luxtructosaurus` e o `shipbreaker`.** Não têm chave de entidade limpa, por
   isso ficam em dúvida até se ver em jogo.
4. **O Twilight Forest e o Aether** têm progressão de chefes própria e não entram
   nesta lista: já são, por si, o conteúdo dos tiers 3 e 4.
