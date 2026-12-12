# Gera o datapack que fecha o olho de ender, para o Paxi carregar.
#
# Duas partes:
#   1. data/minecraft/recipes/ender_eye.json com um forge:conditional vazio, que
#      substitui a receita vanilla. O olho deixa de se poder craftar.
#   2. Os loot tables dos mods que davam o olho, reescritos sem essa entrada.
#      Sao 9: 7 nos baus do BetterEnd, o gloopy_urn do Unusual End e o
#      crystal_skeleton do Realm RPG: Skeletons. Os 8 primeiros so existem no
#      End, mas o do crystal_skeleton cai no Overworld.
#
# Os originais sao lidos dos jars da instancia, porque os jars nao vivem no
# projeto. A pasta do pack sai da localizacao deste ficheiro; os jars vem da
# instancia, que e por maquina: BOMBOM_INSTANCE aponta para a pasta minecraft e
# sem a variavel usa-se o caminho do OffPrism documentado no AGENTS.md. Se essa
# pasta nao existir, o script para.
#
# Os olhos passam a vir da quest que fecha o Aether, nao da receita.
import io, json, os, sys, zipfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACK = os.path.join(RAIZ, "pack")
DP = os.path.join(PACK, "overrides", "config", "paxi", "datapacks", "bombom-gates")
INST_PADRAO = r"E:\Jogos\OffPrism\data\instances\bombom-0.0.3\minecraft"
MODS = os.path.join(os.environ.get("BOMBOM_INSTANCE", "").strip()
                    or INST_PADRAO, "mods")
ALVO = "minecraft:ender_eye"

# Receitas de outros mods que tambem produzem o olho. A do BetterEnd usa
# betterend:amber_gem e betterend:crystal_shards, materiais do End, mas fica
# tapada na mesma: e o unico acesso alternativo que existe nos 237 jars.
RECEITAS_EXTRAS = [
    ("BetterEnd-20.0.13-forge.jar", "data/betterend/recipes/ender_eye_amber.json"),
]

TABELAS = [
    ("BetterEnd-20.0.13-forge.jar", "data/betterend/loot_tables/chests/biome.json"),
    ("BetterEnd-20.0.13-forge.jar", "data/betterend/loot_tables/chests/chorus_forest.json"),
    ("BetterEnd-20.0.13-forge.jar", "data/betterend/loot_tables/chests/common.json"),
    ("BetterEnd-20.0.13-forge.jar", "data/betterend/loot_tables/chests/foggy_mushroomland.json"),
    ("BetterEnd-20.0.13-forge.jar", "data/betterend/loot_tables/chests/lantern_woods.json"),
    ("BetterEnd-20.0.13-forge.jar", "data/betterend/loot_tables/chests/shadow_forest.json"),
    ("BetterEnd-20.0.13-forge.jar", "data/betterend/loot_tables/chests/umbrella_jungle.json"),
    ("realmrpg_skeletons-1.1.0-forge-1.20.1.jar",
     "data/realmrpg_skeletons/loot_tables/blocks/crystal_skeleton.json"),
    ("unusualend-2.3.1d.jar", "data/unusualend/loot_tables/blocks/gloopy_urn.json"),
]


def poda(no):
    """Remove entradas de olho, descendo por children/entries."""
    removidos = 0
    if isinstance(no, dict):
        if no.get("name") == ALVO:
            return None, 1
        for k in ("entries", "children"):
            if isinstance(no.get(k), list):
                novo = []
                for filho in no[k]:
                    f2, n = poda(filho)
                    removidos += n
                    if f2 is not None:
                        novo.append(f2)
                no[k] = novo
        if isinstance(no.get("pools"), list):
            for p in no["pools"]:
                p2, n = poda(p)
                removidos += n
    return no, removidos


if not os.path.isdir(MODS):
    sys.exit("PARAGEM: pasta de mods da instancia ausente: %s\n"
             "Os jars originais so existem na instancia. Aponta BOMBOM_INSTANCE "
             "para a pasta minecraft da instancia." % MODS)

os.makedirs(os.path.join(DP, "data", "minecraft", "recipes"), exist_ok=True)
with io.open(os.path.join(DP, "pack.mcmeta"), "w", encoding="utf-8", newline="\n") as fh:
    json.dump({"pack": {"pack_format": 15,
                        "description": "ModpackBombom: trancas do pack"}}, fh,
              ensure_ascii=False, indent=2)

# ---------- receita ----------
rec = os.path.join(DP, "data", "minecraft", "recipes", "ender_eye.json")
with io.open(rec, "w", encoding="utf-8", newline="\n") as fh:
    json.dump({"type": "forge:conditional", "recipes": []}, fh, ensure_ascii=False, indent=2)
print("receita substituida: data/minecraft/recipes/ender_eye.json")

for jar, ent in RECEITAS_EXTRAS:
    with zipfile.ZipFile(os.path.join(MODS, jar)) as z:
        original = json.loads(z.read(ent))
    if "ender_eye" not in json.dumps(original.get("result", {})):
        sys.exit("PARAGEM: %s ja nao produz o olho" % ent)
    destino = os.path.join(DP, ent.replace("/", os.sep))
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with io.open(destino, "w", encoding="utf-8", newline=chr(10)) as fh:
        json.dump({"type": "forge:conditional", "recipes": []}, fh, ensure_ascii=False, indent=2)
    print("receita substituida: %s (%s)" % (ent.split("data/")[-1], jar))

# ---------- loot tables ----------
total = 0
for jar, ent in TABELAS:
    with zipfile.ZipFile(os.path.join(MODS, jar)) as z:
        d = json.loads(z.read(ent))
    d2, n = poda(d)
    if n == 0:
        sys.exit("PARAGEM: nenhuma entrada de olho em %s" % ent)
    destino = os.path.join(DP, ent.replace("/", os.sep))
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with io.open(destino, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(d2, fh, ensure_ascii=False, indent=2)
    total += n
    print("  %-58s -%d entrada(s)" % (ent.split("loot_tables/")[-1], n))

# ---------- verificar o que ficou escrito ----------
erros = []
for raiz, _, ficheiros in os.walk(DP):
    for f in ficheiros:
        if not f.endswith(".json"):
            continue
        p = os.path.join(raiz, f)
        try:
            t = io.open(p, encoding="utf-8").read()
            json.loads(t)
        except Exception as e:
            erros.append("%s nao e JSON valido: %s" % (f, e))
            continue
        if ALVO in t:
            erros.append("%s ainda tem %s" % (f, ALVO))
if erros:
    print("ERROS:")
    for e in erros:
        print("  ", e)
    sys.exit(1)

nficheiros = sum(len(fs) for _, _, fs in os.walk(DP))
print("\ndatapack: %s" % DP)
print("ficheiros: %d | entradas de olho removidas: %d | olho restante em ficheiro nenhum" % (
    nficheiros, total))
