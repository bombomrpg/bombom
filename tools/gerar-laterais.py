# -*- coding: utf-8 -*-
"""Gera os três capítulos laterais do FTB Quests: OPT, CRAFT e POST.

Escreve quests/chapters/opt_bosses.snbt, quests/chapters/craft_trades.snbt e
quests/chapters/post_game.snbt no layout que o FTB Quests 1.20.1 lê (tudo dentro
de quests/), com cada quest já embutida no capítulo e com title, subtitle e
description inline. Não escreve ficheiros de quest avulsos: o mod nunca os leu.
Acrescenta as chaves de língua a quests/lang/pt_br.snbt e quests/lang/en_us.snbt.

Recompensa "ponto de atributo" = xp_levels (o Pufferfish dá um ponto por nível;
o FTB Quests 2001.4.22 não tem reward type "attribute").
"""
import os, uuid, json

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_HERE = os.path.dirname(os.path.abspath(__file__))
# Layout duplo: no repo o pack vive em pack/, nesta maquina em bombom-0.0.3/.
if os.path.isdir(os.path.join(BASE, "pack", "overrides", "config", "ftbquests")):
    _PACK = os.path.join(BASE, "pack")
else:
    _PACK = os.path.join(BASE, "bombom-0.0.3")
FTB = os.path.join(_PACK, "overrides", "config", "ftbquests")

def new_id():
    return uuid.uuid4().hex[:16].upper()

# Livro de ids: ids-laterais.json junto do script (repo: tools/; maquina antiga:
# .backups/). E lido no arranque e every id ja guardado volta a ser usado, para
# o rerun ser idempotente. So se cunham ids para chaves novas.
_IDS_PATH = os.path.join(_HERE, "ids-laterais.json")
if not os.path.isfile(_IDS_PATH):
    _IDS_PATH = os.path.join(BASE, ".backups", "ids-laterais.json")
IDBOOK = {"chapters": {}, "quests": {}, "tasks": {}, "rewards": {}, "nether": {}}
if os.path.isfile(_IDS_PATH):
    with open(_IDS_PATH, "r", encoding="utf-8") as _f:
        IDBOOK.update(json.load(_f))

_USED = set()
def _seed(x):
    if isinstance(x, str):
        _USED.add(x)
    elif isinstance(x, list):
        for _i in x:
            _seed(_i)
    elif isinstance(x, dict):
        for _i in x.values():
            _seed(_i)
for _sec in ("chapters", "quests", "tasks", "rewards", "nether"):
    _seed(IDBOOK.get(_sec) or {})

def stable_id(book, key):
    """Devolve o id guardado para key; so cunha (e guarda) se a chave falta."""
    if key in book:
        return book[key]
    nid = new_id()
    while nid in _USED:
        nid = new_id()
    _USED.add(nid)
    book[key] = nid
    return nid

CHAPTERS = {
    "opt": {"file": "opt_bosses", "id": stable_id(IDBOOK["chapters"], "opt"), "order": 6, "icon": "minecraft:writable_book",
        "title": "Chefes Opcionais", "en_title": "Optional Bosses",
        "desc": ["Tudo o que não é obrigatório: chefes extra para pontos de atributo e itens. Enfrenta quem quiseres, quando quiseres."],
        "en_desc": ["Everything optional: extra bosses for attribute points and items. Fight them whenever you like."],
        "subtitle": ["Chefes opcionais que nunca bloqueiam a progressão."],
        "en_subtitle": ["Optional bosses that never block progression."]},
    "craft": {"file": "craft_trades", "id": stable_id(IDBOOK["chapters"], "craft"), "order": 7, "icon": "minecraft:crafting_table",
        "title": "Ofícios", "en_title": "Trades",
        "desc": ["Metas de ofício: minerar, craftar, agricultura, cozinha e encantamento. Nunca bloqueiam os tiers."],
        "en_desc": ["Trade goals: mining, crafting, farming, cooking and enchanting. They never block the tiers."],
        "subtitle": ["Ofícios que se podem fazer ao lado da progressão principal."],
        "en_subtitle": ["Trades you can do alongside the main progression."]},
    "post": {"file": "post_game", "id": stable_id(IDBOOK["chapters"], "post"), "order": 8, "icon": "minecraft:dragon_egg",
        "title": "Pós-jogo", "en_title": "Post-game",
        "desc": ["Metas para depois de derrotar o Ender Dragon e fechar o tier 5."],
        "en_desc": ["Goals for after you defeat the Ender Dragon and finish tier 5."],
        "subtitle": ["Metas depois de fechar os cinco tiers."],
        "en_subtitle": ["Goals after finishing the five tiers."]},
}

# tasks: ("checkmark",) | ("biome", "#minecraft:is_desert") | ("dimension", "minecraft:the_nether")
#        | ("item", id, consume) | ("stat", stat, value) | ("kill", entity, value)
# rewards: ("xp_levels", n) | ("item", id, count)
QUESTS = [
 dict(q="opt_1",  ch="opt",  icon="twilightforest:naga_scale", dep=[], post=False,
      tasks=[("checkmark", "Matei o primeiro chefe do tier 1", "I killed the first tier 1 boss")],
      rewards=[("xp_levels", 1)],
      pt=("Naga", "Derrota o primeiro minichefe",
          "Confirma aqui que já mataste o primeiro chefe do tier 1. É a porta de entrada dos chefes opcionais."),
      en=("Naga", "Defeat the first mini-boss",
          "Confirm here that you already killed the first tier 1 boss. It is the gateway to the optional bosses.")),
 dict(q="opt_2",  ch="opt",  icon="minecraft:sandstone", dep=["opt_1"], post=False,
      tasks=[("biome", "#minecraft:is_desert", "Visitei um deserto", "I visited a desert")],
      rewards=[("xp_levels", 1)],
      pt=("Sand Warrior", "Encontra o guerreiro de areia",
          "Visita um deserto, onde o Sand Warrior de H's bosses aparece. A tarefa marca-se ao pisares qualquer bioma de deserto."),
      en=("Sand Warrior", "Find the sand warrior",
          "Visit a desert, where the H's bosses Sand Warrior shows up. The task ticks as soon as you step into any desert biome.")),
 dict(q="opt_3",  ch="opt",  icon="minecraft:heart_of_the_sea", dep=["opt_1"], post=False,
      tasks=[("dimension", "minecraft:the_nether", "Entrei no Nether", "I entered the Nether")],
      rewards=[("xp_levels", 2)],
      pt=("The Leviathan", "Entra no Nether",
          "O Leviathan de Cataclysm espera no oceano. A tarefa pede primeiro o Nether, o segundo tier do pack, de onde vem o chefe."),
      en=("The Leviathan", "Enter the Nether",
          "The Cataclysm Leviathan waits in the ocean. The task first asks for the Nether, the pack's second tier, where the boss comes from.")),
 dict(q="opt_4",  ch="opt",  icon="minecraft:soul_lantern", dep=["opt_3"], post=False,
      tasks=[("dimension", "minecraft:the_nether", "Entrei no Nether", "I entered the Nether")],
      rewards=[("xp_levels", 2)],
      pt=("The Harbinger", "Entra no Nether",
          "O Harbinger de Cataclysm vive nas cavernas do Nether. Marca a tarefa ao entrar na dimensão."),
      en=("The Harbinger", "Enter the Nether",
          "The Cataclysm Harbinger lives in the Nether caves. The task ticks when you enter the dimension.")),
 dict(q="opt_5",  ch="opt",  icon="minecraft:packed_ice", dep=["opt_4"], post=False,
      tasks=[("dimension", "minecraft:the_nether", "Entrei no Nether", "I entered the Nether")],
      rewards=[("xp_levels", 2)],
      pt=("Maledictus", "Entra no Nether",
          "O Maledictus de Cataclysm caça nas zonas de neve do Nether. Marca a tarefa ao entrar na dimensão."),
      en=("Maledictus", "Enter the Nether",
          "The Cataclysm Maledictus hunts in the Nether's snow areas. The task ticks when you enter the dimension.")),
 dict(q="opt_6",  ch="opt",  icon="minecraft:sand", dep=["opt_5"], post=False,
      tasks=[("dimension", "minecraft:the_nether", "Entrei no Nether", "I entered the Nether")],
      rewards=[("xp_levels", 2)],
      pt=("Ancient Remnant", "Entra no Nether",
          "O Ancient Remnant de Cataclysm dorme nos desertos do Nether. Marca a tarefa ao entrar na dimensão."),
      en=("Ancient Remnant", "Enter the Nether",
          "The Cataclysm Ancient Remnant sleeps in the Nether deserts. The task ticks when you enter the dimension.")),
 dict(q="opt_7",  ch="opt",  icon="minecraft:cactus", dep=["opt_6"], post=False,
      tasks=[("dimension", "minecraft:the_nether", "Entrei no Nether", "I entered the Nether")],
      rewards=[("xp_levels", 1)],
      pt=("Kobolediator", "Entra no Nether",
          "O Kobolediator de Cataclysm é um minichefe dos desertos do Nether. Marca a tarefa ao entrar na dimensão."),
      en=("Kobolediator", "Enter the Nether",
          "The Cataclysm Kobolediator is a mini-boss of the Nether deserts. The task ticks when you enter the dimension.")),
 dict(q="opt_8",  ch="opt",  icon="minecraft:prismarine_shard", dep=["opt_1"], post=False,
      tasks=[("checkmark", "Enfrentei a Scylla", "I fought Scylla")],
      rewards=[("xp_levels", 2)],
      pt=("Scylla", "A confirmar em jogo",
          "A Scylla de Cataclysm caça no oceano. A condição exata está por confirmar em jogo; a quest fica em confirmação manual até lá."),
      en=("Scylla", "To be confirmed in game",
          "The Cataclysm Scylla hunts in the ocean. The exact condition is still to be confirmed in game; the quest stays a manual check until then.")),
 dict(q="opt_9",  ch="opt",  icon="minecraft:leather", dep=["opt_8"], post=False,
      tasks=[("checkmark", "Enfrentei o Prowler", "I fought the Prowler")],
      rewards=[("xp_levels", 2)],
      pt=("The Prowler", "A confirmar em jogo",
          "O Prowler de Cataclysm ronda os bosques escuros. A condição exata está por confirmar em jogo; a quest fica em confirmação manual até lá."),
      en=("The Prowler", "To be confirmed in game",
          "The Cataclysm Prowler roams the dark forests. The exact condition is still to be confirmed in game; the quest stays a manual check until then.")),
 dict(q="opt_10", ch="opt",  icon="minecraft:ender_eye", dep=["opt_9"], post=False,
      tasks=[("checkmark", "Enfrentei o Watcher", "I fought the Watcher")],
      rewards=[("xp_levels", 2)],
      pt=("The Watcher", "A confirmar em jogo",
          "O Watcher de Cataclysm observa do alto. A condição exata está por confirmar em jogo; a quest fica em confirmação manual até lá."),
      en=("The Watcher", "To be confirmed in game",
          "The Cataclysm Watcher watches from above. The exact condition is still to be confirmed in game; the quest stays a manual check until then.")),
 dict(q="opt_11", ch="opt",  icon="minecraft:lapis_lazuli", dep=["opt_10"], post=False,
      tasks=[("checkmark", "Enfrentei a Wadjet", "I fought Wadjet")],
      rewards=[("xp_levels", 1)],
      pt=("Wadjet", "A confirmar em jogo",
          "A Wadjet de Cataclysm é um minichefe egípcio. A condição exata está por confirmar em jogo; a quest fica em confirmação manual até lá."),
      en=("Wadjet", "To be confirmed in game",
          "The Cataclysm Wadjet is an Egyptian mini-boss. The exact condition is still to be confirmed in game; the quest stays a manual check until then.")),
 dict(q="opt_12", ch="opt",  icon="minecraft:bone", dep=["opt_1"], post=False,
      tasks=[("checkmark", "Enfrentei o Atlatitan", "I fought the Atlatitan")],
      rewards=[("xp_levels", 2)],
      pt=("Atlatitan", "A confirmar em jogo",
          "O Atlatitan de Alex's Caves voa sobre as cavernas primordiais. A condição exata está por confirmar em jogo; a quest fica em confirmação manual até lá."),
      en=("Atlatitan", "To be confirmed in game",
          "Alex's Caves' Atlatitan flies over the primordial caves. The exact condition is still to be confirmed in game; the quest stays a manual check until then.")),
 dict(q="opt_13", ch="opt",  icon="minecraft:bone_block", dep=["opt_12"], post=False,
      tasks=[("checkmark", "Enfrentei o Relicheirus", "I fought the Relicheirus")],
      rewards=[("xp_levels", 2)],
      pt=("Relicheirus", "A confirmar em jogo",
          "O Relicheirus de Alex's Caves vive nas cavernas primordiais. A condição exata está por confirmar em jogo; a quest fica em confirmação manual até lá."),
      en=("Relicheirus", "To be confirmed in game",
          "Alex's Caves' Relicheirus lives in the primordial caves. The exact condition is still to be confirmed in game; the quest stays a manual check until then.")),
 dict(q="opt_14", ch="opt",  icon="minecraft:egg", dep=["opt_13"], post=False,
      tasks=[("checkmark", "Enfrentei o Luxtructosaurus", "I fought the Luxtructosaurus")],
      rewards=[("xp_levels", 3)],
      pt=("Luxtructosaurus", "A confirmar em jogo",
          "O Luxtructosaurus de Alex's Caves é o maior dinossauro do pack. A condição exata está por confirmar em jogo; a quest fica em confirmação manual até lá."),
      en=("Luxtructosaurus", "To be confirmed in game",
          "Alex's Caves' Luxtructosaurus is the pack's largest dinosaur. The exact condition is still to be confirmed in game; the quest stays a manual check until then.")),
 dict(q="opt_15", ch="opt",  icon="minecraft:string", dep=["opt_1"], post=False,
      tasks=[("checkmark", "Enfrentei a Maze Mother", "I fought the Maze Mother")],
      rewards=[("xp_levels", 2)],
      pt=("Maze Mother", "A confirmar em jogo",
          "A Maze Mother de Aquamirae tece teias nos labirintos. A condição exata está por confirmar em jogo; a quest fica em confirmação manual até lá."),
      en=("Maze Mother", "To be confirmed in game",
          "Aquamirae's Maze Mother weaves webs through the mazes. The exact condition is still to be confirmed in game; the quest stays a manual check until then.")),
 dict(q="opt_16", ch="opt",  icon="minecraft:trident", dep=["opt_15"], post=False,
      tasks=[("checkmark", "Enfrentei o Shipbreaker", "I fought the Shipbreaker")],
      rewards=[("xp_levels", 2)],
      pt=("Shipbreaker", "A confirmar em jogo",
          "O Shipbreaker de Aquamirae ataca os naufrágios. A condição exata está por confirmar em jogo; a quest fica em confirmação manual até lá."),
      en=("Shipbreaker", "To be confirmed in game",
          "Aquamirae's Shipbreaker attacks the shipwrecks. The exact condition is still to be confirmed in game; the quest stays a manual check until then.")),
 dict(q="opt_17", ch="opt",  icon="minecraft:spyglass", dep=["opt_1"], post=False,
      tasks=[("checkmark", "Enfrentei o Pirate Captain", "I fought the Pirate Captain")],
      rewards=[("xp_levels", 1)],
      pt=("Pirate Captain", "A confirmar em jogo",
          "O Pirate Captain de Bosses' Rise é um minichefe pirata. A condição exata está por confirmar em jogo; a quest fica em confirmação manual até lá."),
      en=("Pirate Captain", "To be confirmed in game",
          "Bosses' Rise's Pirate Captain is a pirate mini-boss. The exact condition is still to be confirmed in game; the quest stays a manual check until then.")),
 dict(q="craft_1", ch="craft", icon="minecraft:iron_pickaxe", dep=[], post=False,
      tasks=[("item", "minecraft:raw_iron", False, "Obtive ferro em bruto", "I got raw iron")],
      rewards=[("xp_levels", 1)],
      pt=("Primeiro minério", "Quebra um minério",
          "Minera qualquer minério com uma picareta. A tarefa pede ferro em bruto, que cai de qualquer minério de ferro."),
      en=("First ore", "Mine an ore",
          "Mine any ore with a pickaxe. The task asks for raw iron, which drops from any iron ore.")),
 dict(q="craft_2", ch="craft", icon="minecraft:crafting_table", dep=["craft_1"], post=False,
      tasks=[("item", "minecraft:crafting_table", False, "Obtive uma mesa de crafting", "I got a crafting table")],
      rewards=[("xp_levels", 1)],
      pt=("Primeiro craft", "Crafta a tua primeira mesa",
          "Faz o teu primeiro craft. A tarefa pede a própria mesa de crafting, que só se obtém craftando."),
      en=("First craft", "Craft your first table",
          "Do your first craft. The task asks for the crafting table itself, which you can only get by crafting it.")),
 dict(q="craft_3", ch="craft", icon="minecraft:wheat", dep=["craft_2"], post=False,
      tasks=[("item", "minecraft:wheat", False, "Colhi trigo", "I harvested wheat")],
      rewards=[("xp_levels", 1)],
      pt=("Agricultura", "Planta e colhe",
          "Planta sementes em terra arada e apanha o trigo quando estiver dourado."),
      en=("Farming", "Plant and harvest",
          "Plant seeds on tilled soil and pick the wheat once it is golden.")),
 dict(q="craft_4", ch="craft", icon="minecraft:cooked_beef", dep=["craft_3"], post=False,
      tasks=[("item", "minecraft:cooked_beef", False, "Obtive um bife assado", "I got a steak")],
      rewards=[("xp_levels", 1)],
      pt=("Cozinha", "Cozinha um alimento",
          "Cozinha qualquer alimento no forno. A tarefa pede um bife assado."),
      en=("Cooking", "Cook a food item",
          "Cook any food in the furnace. The task asks for a steak.")),
 dict(q="craft_5", ch="craft", icon="minecraft:enchanting_table", dep=["craft_4"], post=False,
      tasks=[("stat", "minecraft:enchant_item", 1, "Encantei um item", "I enchanted an item")],
      rewards=[("xp_levels", 1)],
      pt=("Encantamento", "Encanta um item",
          "Usa a mesa de encantamentos para encantar um item. A tarefa conta pela estatística de itens encantados."),
      en=("Enchanting", "Enchant an item",
          "Use the enchanting table to enchant an item. The task counts the enchanted-items statistic.")),
 dict(q="craft_6", ch="craft", icon="minecraft:filled_map", dep=["craft_5"], post=False,
      tasks=[("checkmark", "Visitei 5 estruturas", "I visited 5 structures")],
      rewards=[("xp_levels", 2)],
      pt=("Colecção de estruturas", "Visita 5 estruturas",
          "Visita cinco estruturas diferentes do mundo: aldeias, templos, naufrágios, minas abandonadas. Confirma aqui cada visita."),
      en=("Structure collection", "Visit 5 structures",
          "Visit five different structures in the world: villages, temples, shipwrecks, abandoned mines. Confirm each visit here.")),
 dict(q="post_1", ch="post", icon="minecraft:name_tag", dep=[], post=True,
      tasks=[("checkmark", "Gastei os 60 pontos", "I spent the 60 points")],
      rewards=[("item", "minecraft:name_tag", 1)],
      pt=("Todas as classes ao máximo", "Gasta os 60 pontos",
          "Gasta todos os 60 pontos de atributo na árvore do Pufferfish's Skills. A recompensa é uma etiqueta com o título de mestre."),
      en=("All classes maxed", "Spend the 60 points",
          "Spend all 60 attribute points in the Pufferfish's Skills tree. The reward is a name tag with the master title.")),
 dict(q="post_2", ch="post", icon="minecraft:item_frame", dep=[], post=True,
      tasks=[("checkmark", "Completei a colecção", "I completed the collection")],
      rewards=[("item", "minecraft:item_frame", 1)],
      pt=("Colecção completa", "Um item de cada chefe",
          "Reúne um item de cada chefe do pack e confirma aqui a colecção. A recompensa é uma moldura para a exibir."),
      en=("Complete collection", "One item from every boss",
          "Gather one item from every boss in the pack and confirm the collection here. The reward is an item frame to display it.")),
 dict(q="post_3", ch="post", icon="minecraft:dragon_egg", dep=[], post=True,
      tasks=[("kill", "minecraft:ender_dragon", 1, "Matei o Ender Dragon", "I killed the Ender Dragon"),
             ("dimension", "minecraft:the_end", "Explorei o End", "I explored the End")],
      rewards=[("xp_levels", 10)],
      pt=("Pós-End", "Mata o dragão e explora o End",
          "Mata o Ender Dragon e explora o End. São duas tarefas: a morte do dragão e a visita à dimensão."),
      en=("Post-End", "Kill the dragon and explore the End",
          "Kill the Ender Dragon and explore the End. Two tasks: the dragon's death and the visit to the dimension.")),
]

# POST quests dependem do fecho do tier 5 (B000000000000004)
for q in QUESTS:
    if q["post"]:
        q["dep"] = ["B000000000000004"]

# ---------------------------------------------------------------------------
# Nether (tier 2): as cinco quests declaradas em chapters/tier2_nether.snbt,
# com ids fixos 8000000000000001..8000000000000005 (o capitulo ja os declara e
# tier3_1 depende do ...05). As chaves de lingua ja existem nos dois ficheiros
# e o write_lang nao as toca. Tarefas so com ids vanilla, verificaveis no pack:
# dimensao the_nether, item netherite_scrap, kill minecraft:wither.
# tasks: ("dimension", id) | ("item", id, consume, count) | ("kill", entidade, valor)
# rewards: ("xp", n) | ("item", id, count) | ("command", comando)
NETHER_QUESTS = [
 dict(q="tier2_1", qid="8000000000000001", dep=["6C7D8E9FA0B1C2D3"], y=0.0,
      icon="minecraft:obsidian",
      tasks=[("dimension", "minecraft:the_nether")],
      task_ids=["8000000000000101"],
      rewards=[("item", "minecraft:iron_ingot", 2), ("xp", 150)],
      reward_ids=["8000000000000201", "8000000000000301"],
      pt=("Entrar no Nether", "Use a chave do Nether", "Com a conquista do tier 1, entre no Nether."),
      en=("Enter the Nether", "Use the Nether key", "With the tier 1 advancement, enter the Nether.")),
 dict(q="tier2_2", qid="8000000000000002", dep=["8000000000000001"], y=3.0,
      icon="minecraft:netherite_scrap",
      tasks=[("item", "minecraft:netherite_scrap", False, 1)],
      task_ids=["8000000000000102"],
      rewards=[("xp", 300)],
      reward_ids=["8000000000000202"],
      pt=("Igni, o chefe do Nether", "Derrote o Igni", "Enfrente o Igni na arena do Nether."),
      en=("Ignis, the Nether boss", "Defeat Ignis", "Ignis waits in the Nether arena.")),
 dict(q="tier2_3", qid="8000000000000003", dep=["8000000000000002"], y=6.0,
      icon="minecraft:netherite_scrap",
      tasks=[("item", "minecraft:netherite_scrap", False, 4)],
      task_ids=["8000000000000103"],
      rewards=[("xp", 400)],
      reward_ids=["8000000000000203"],
      pt=("Monstruosidade de Netherite", "Derrote a Monstruosidade", "Enfrente a Monstruosidade de Netherite na forja negra."),
      en=("Netherite Monstrosity", "Defeat the Monstrosity", "Face the Netherite Monstrosity at the black forge.")),
 dict(q="tier2_4", qid="8000000000000004", dep=["8000000000000003"], y=9.0,
      icon="minecraft:netherite_scrap",
      tasks=[("item", "minecraft:netherite_scrap", False, 4)],
      task_ids=["8000000000000104"],
      rewards=[("xp", 250)],
      reward_ids=["8000000000000204"],
      pt=("Wither", "Derrote o Wither", "Invoca e mate o Wither."),
      en=("Wither", "Defeat the Wither", "Face the Wither.")),
 dict(q="tier2_5", qid="8000000000000005", dep=["8000000000000004"], y=12.0,
      icon="minecraft:nether_star",
      tasks=[("kill", "minecraft:wither", 1)],
      task_ids=["8000000000000105"],
      rewards=[("item", "minecraft:nether_star", 1), ("command", "/advancement grant @p modpackbombom:tier3_twilight")],
      reward_ids=["8000000000000205", "8000000000000305"],
      pt=("Fecho do tier 2", "Abra o Twilight Forest", "Depois dos chefes do Nether, receba a chave do Twilight Forest."),
      en=("Tier 2 finale", "Open the Aether", "After the Nether bosses, receive the key to the Aether.")),
]
for _q in NETHER_QUESTS:
    _USED.add(_q["qid"])
    _USED.update(_q["task_ids"])
    _USED.update(_q["reward_ids"])

# IDs: reutilizar os que ids-laterais.json guarda; so se cunham os que faltam.
for q in QUESTS:
    q["qid"] = stable_id(IDBOOK["quests"], q["q"])
    saved_t = IDBOOK["tasks"].get(q["q"]) or []
    saved_r = IDBOOK["rewards"].get(q["q"]) or []
    q["task_ids"] = [saved_t[i] if i < len(saved_t)
                     else stable_id(IDBOOK["tasks"], "%s.task%d" % (q["q"], i))
                     for i in range(len(q["tasks"]))]
    q["reward_ids"] = [saved_r[i] if i < len(saved_r)
                       else stable_id(IDBOOK["rewards"], "%s.reward%d" % (q["q"], i))
                       for i in range(len(q["rewards"]))]

# Dependencias simbolicas ("opt_1") passam a ids; ids brutos passam direto.
_by_name = {q["q"]: q["qid"] for q in QUESTS}
for q in QUESTS + NETHER_QUESTS:
    q["dep_ids"] = [_by_name.get(d, d) for d in q["dep"]]

# Rede de seguranca: nenhum id pode repetir-se em lado nenhum.
_all_ids = ([c["id"] for c in CHAPTERS.values()]
            + [q["qid"] for q in QUESTS + NETHER_QUESTS]
            + [t for q in QUESTS + NETHER_QUESTS for t in q["task_ids"]]
            + [r for q in QUESTS + NETHER_QUESTS for r in q["reward_ids"]])
_dupes = sorted(set(x for x in _all_ids if _all_ids.count(x) > 1))
if _dupes:
    raise SystemExit("ids duplicados: %s" % ", ".join(_dupes))

def dnum(x):
    return ("%.1fd" % x)

def esc(s):
    """Texto de FTB Library: & literal muda para \\&; aspas mudam para \\"."""
    return s.replace("&", "\\&").replace('"', '\\"')

# b = numero de tabulacoes das linhas de campo do objecto (task/reward).
# Dentro de um capitulo, a quest fica a 2 tabulacoes, os campos a 3 e os
# objectos de task/reward a 4, com campos a 5.
def task_snbt(tid, t, b):
    tab, fld = "\t" * b, "\t" * (b + 1)
    kind = t[0]
    if kind == "checkmark":
        return '%s{\n%sid: "%s"\n%stype: "checkmark"\n%s}' % (tab, fld, tid, fld, tab)
    if kind == "biome":
        return '%s{\n%sid: "%s"\n%stype: "biome"\n%sbiome: "%s"\n%s}' % (tab, fld, tid, fld, fld, t[1], tab)
    if kind == "dimension":
        return '%s{\n%sid: "%s"\n%stype: "dimension"\n%sdimension: "%s"\n%s}' % (tab, fld, tid, fld, fld, t[1], tab)
    if kind == "item":
        consume = "true" if t[2] else "false"
        # contagem opcional no 4o elemento; nas laterais o 4o e texto de lingua
        n = t[3] if len(t) > 3 and isinstance(t[3], int) else 1
        return ('%s{\n%sid: "%s"\n%stype: "item"\n%sitem: { count: %d, id: "%s" }\n'
                '%scount: %dL\n%sconsume_items: %s\n%s}') % (tab, fld, tid, fld, fld, n, t[1], fld, n, fld, consume, tab)
    if kind == "stat":
        return '%s{\n%sid: "%s"\n%stype: "stat"\n%sstat: "%s"\n%svalue: %d\n%s}' % (tab, fld, tid, fld, fld, t[1], fld, t[2], tab)
    if kind == "kill":
        return '%s{\n%sid: "%s"\n%stype: "kill"\n%sentity: "%s"\n%svalue: %d\n%s}' % (tab, fld, tid, fld, fld, t[1], fld, t[2], tab)
    raise ValueError(kind)

def reward_snbt(rid, r, b):
    tab, fld = "\t" * b, "\t" * (b + 1)
    if r[0] == "xp_levels":
        return '%s{\n%sid: "%s"\n%stype: "xp_levels"\n%sxp_levels: %d\n%s}' % (tab, fld, rid, fld, fld, r[1], tab)
    if r[0] == "xp":
        return '%s{\n%sid: "%s"\n%stype: "xp"\n%sxp: %d\n%s}' % (tab, fld, rid, fld, fld, r[1], tab)
    if r[0] == "item":
        return '%s{\n%sid: "%s"\n%stype: "item"\n%sitem: { count: %d, id: "%s" }\n%s}' % (tab, fld, rid, fld, fld, r[2], r[1], tab)
    if r[0] == "command":
        return ('%s{\n%sid: "%s"\n%stype: "command"\n%scommand: "%s"\n%spermission_level: 1\n%s}'
                % (tab, fld, rid, fld, fld, r[1], fld, tab))
    raise ValueError(r[0])

def quest_entry(q):
    """Entrada de quest embutida na lista quests: [ ... ] de um capitulo.

    O corpo e o mesmo que os ficheiros de quest avulsos tinham: id,
    dependencies, title, subtitle, description, icon, x, y, shape, size,
    tasks e rewards, agora dentro do proprio capitulo.
    """
    deps = "[ ]" if not q["dep_ids"] else "[" + " ".join('"%s"' % d for d in q["dep_ids"]) + "]"
    tasks = "\n".join(task_snbt(q["task_ids"][i], t, 4) for i, t in enumerate(q["tasks"]))
    rewards = "\n".join(reward_snbt(q["reward_ids"][i], r, 4) for i, r in enumerate(q["rewards"]))
    y = q["y"] if "y" in q else 3.0 * [x for x in QUESTS if x["ch"] == q["ch"]].index(q)
    return ('\t\t{\n\t\t\tid: "%s"\n\t\t\tdependencies: %s\n\t\t\ttitle: "%s"\n\t\t\tsubtitle: "%s"\n'
            '\t\t\tdescription: [\n\t\t\t\t"%s"\n\t\t\t]\n\t\t\ticon: "%s"\n\t\t\tx: 0.0d\n\t\t\ty: %s\n'
            '\t\t\tshape: "circle"\n\t\t\tsize: 1.0d\n\t\t\ttasks: [\n%s\n\t\t\t]\n'
            '\t\t\trewards: [\n%s\n\t\t\t]\n\t\t}') % (
        q["qid"], deps, esc(q["pt"][0]), esc(q["pt"][1]), esc(q["pt"][2]),
        q["icon"], dnum(y), tasks, rewards)

def chapter_file(key):
    ch = CHAPTERS[key]
    qs = [q for q in QUESTS if q["ch"] == key]
    entries = [quest_entry(q) for q in qs]
    return ('{\n\tdefault_hide_dependency_lines: false\n\tdefault_quest_shape: ""\n\tfilename: "%s"\n'
            '\tgroup: ""\n\ticon: { id: "%s" }\n\tid: "%s"\n\ttitle: "%s"\n\tdescription: [\n\t\t"%s"\n\t]\n'
            '\timages: [ ]\n\torder_index: %d\n\tquest_links: [ ]\n\tquests: [\n%s\n\t]\n}\n') % (
        ch["file"], ch["icon"], ch["id"], esc(ch["title"]), esc(ch["desc"][0]), ch["order"], "\n".join(entries))

def write_lang(suffix):
    """Acrescenta só as chaves que ainda não existem no ficheiro.

    Um rerun com as chaves presentes não escreve nada: os ficheiros de língua
    ficam byte a byte iguais. As quests do Nether entram na lista mas as suas
    chaves já existem nos dois ficheiros, por isso nunca são reescritas.
    """
    pt = suffix == "pt_br"
    path = os.path.join(FTB, "quests", "lang", "%s.snbt" % suffix)
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    if not content.endswith("\n"):
        content += "\n"
    cap = []
    for key, ch in CHAPTERS.items():
        t = ch["title"] if pt else ch["en_title"]
        sub = ch["subtitle"] if pt else ch["en_subtitle"]
        cap.append(('chapter.%s.title' % ch["id"], 'chapter.%s.title: "%s"' % (ch["id"], esc(t))))
        cap.append(('chapter.%s.chapter_subtitle' % ch["id"],
                    'chapter.%s.chapter_subtitle: [ "%s" ]' % (ch["id"], esc(sub[0]))))
    qks = []
    for q in QUESTS + NETHER_QUESTS:
        t, s, d = q["pt"] if pt else q["en"]
        qks.append(('quest.%s.title' % q["qid"], 'quest.%s.title: "%s"' % (q["qid"], esc(t))))
        qks.append(('quest.%s.quest_subtitle' % q["qid"], 'quest.%s.quest_subtitle: "%s"' % (q["qid"], esc(s))))
        qks.append(('quest.%s.quest_desc' % q["qid"], 'quest.%s.quest_desc: [ "%s" ]' % (q["qid"], esc(d))))
    tks = []
    for q in QUESTS:
        for i, t in enumerate(q["tasks"]):
            li = 1 if t[0] == "checkmark" else (2 if t[0] in ("biome", "dimension") else 3)
            tks.append(('task.%s.title' % q["task_ids"][i],
                        'task.%s.title: "%s"' % (q["task_ids"][i], esc(t[li] if pt else t[li + 1]))))
    blocos = [("# Capítulos laterais: chefes opcionais, ofícios e pós-jogo (0.0.3)", cap),
              ("# Quests dos capítulos laterais e do Nether (0.0.3)", qks),
              ("# Tarefas dos capítulos laterais", tks)]
    for titulo, pares in blocos:
        faltam = [(k, linha) for k, linha in pares if ("\n%s:" % k) not in "\n" + content]
        if not faltam:
            continue
        content += "\n" + titulo + "\n"
        for k, linha in faltam:
            content += linha + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)

# As quests do Nether nao se escrevem aqui: vivem no capitulo tier2_nether.snbt,
# que este script nao gera. O write_lang so garante as chaves de lingua.
CHDIR = os.path.join(FTB, "quests", "chapters")
for key, ch in CHAPTERS.items():
    with open(os.path.join(CHDIR, ch["file"] + ".snbt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(chapter_file(key))
write_lang("pt_br")
write_lang("en_us")

mapping = {"chapters": {k: v["id"] for k, v in CHAPTERS.items()},
           "quests": {**{q["q"]: q["qid"] for q in QUESTS},
                      **{q["q"]: q["qid"] for q in NETHER_QUESTS}},
           "tasks": {**{q["q"]: q["task_ids"] for q in QUESTS},
                     **{q["q"]: q["task_ids"] for q in NETHER_QUESTS}},
           "rewards": {**{q["q"]: q["reward_ids"] for q in QUESTS},
                       **{q["q"]: q["reward_ids"] for q in NETHER_QUESTS}},
           "nether": {q["q"]: {"quest": q["qid"], "tasks": q["task_ids"], "rewards": q["reward_ids"]}
                      for q in NETHER_QUESTS}}
with open(_IDS_PATH, "w", encoding="utf-8") as f:
    json.dump(mapping, f, indent=2)
print("OK: %d capítulos em quests/chapters com %d quests embutidas (%d do Nether só em chaves de língua)"
      % (len(CHAPTERS), len(QUESTS), len(NETHER_QUESTS)))
for k, v in mapping["chapters"].items():
    print(k, v)
