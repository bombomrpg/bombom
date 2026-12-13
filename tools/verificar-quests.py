# -*- coding: utf-8 -*-
"""Verifica as quests do FTB Quests do pack. Corre sem argumentos, da raiz do
projeto (resolve o pack pela propria localizacao, como os outros scripts).

Cinco verificacoes, cada uma com PASS / FAIL / SKIP no ecran:
  1. todo id de quest declarado num chapters/*.snbt tem ficheiro em quests/
  2. todo id de dependencia (nos capitulos e nos ficheiros de quest) resolve
     para uma quest que existe
  3. cada ficheiro de quest e snbt parseavel: id com 16 caracteres hex, chavetas
     equilibradas, e nenhum id repetido em lado nenhum
  4. toda a chave quest.<id>.title e quest.<id>.quest_desc de en_us.snbt existe
     em pt_br.snbt e vice-versa
  5. se existir uma lista local de itens, todo id de item de recompensa esta nela;
     se nao existir, SKIP com o motivo

Sai com codigo 0 so se nada falha; SKIP nao conta como falha.
"""
import os, re, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if os.path.isdir(os.path.join(BASE, "pack", "overrides", "config", "ftbquests")):
    _PACK = os.path.join(BASE, "pack")
else:
    _PACK = os.path.join(BASE, "bombom-0.0.3")
FTB = os.path.join(_PACK, "overrides", "config", "ftbquests")

STUB = re.compile(r'\{\s*id:\s*"([0-9A-Fa-f]{16})"\s*(?:dependencies:\s*\[([^\]]*)\])?')
IDLINE = re.compile(r'^\s*id:\s*"([0-9A-Fa-f]{16})"\s*$', re.M)
DEPS = re.compile(r'dependencies:\s*\[([^\]]*)\]')
QID = re.compile(r'([0-9A-Fa-f]{16})')
ITEM = re.compile(r'item:\s*\{\s*count:\s*\d+,\s*id:\s*"([^"]+)"\s*\}')

_results = []

def verdict(name, ok, detail=""):
    _results.append(ok)
    print("%-4s %s%s" % ("PASS" if ok else "FAIL", name, (" - " + detail) if detail else ""))

def skip(name, detail):
    _results.append(True)
    print("SKIP %s - %s" % (name, detail))

def read(p):
    with open(p, "r", encoding="utf-8") as f:
        return f.read()

# ---------------------------------------------------------------- ficheiros
chapters = {}
for fn in sorted(os.listdir(os.path.join(FTB, "chapters"))):
    if fn.endswith(".snbt"):
        chapters[fn] = read(os.path.join(FTB, "chapters", fn))
quest_files = {}
for fn in sorted(os.listdir(os.path.join(FTB, "quests"))):
    if fn.endswith(".snbt"):
        quest_files[fn] = read(os.path.join(FTB, "quests", fn))

# ids declarados nos capitulos (stubs dentro de quests: [ ... ]) e dependencias
stub_ids, stub_deps = [], []
for fn, text in chapters.items():
    m = re.search(r'\n\tquests:\s*\[(.*?)\n\t\]', text, re.S)
    body = m.group(1) if m else ""
    for sid, deps in STUB.findall(body):
        stub_ids.append(sid)
        stub_deps += QID.findall(deps or "")

# ids de topo, dependencias e itens de recompensa dos ficheiros de quest
quest_ids, file_deps, all_obj_ids, reward_items = [], [], [], []
parse_errors = []
for fn, text in quest_files.items():
    ids = IDLINE.findall(text)
    if not ids:
        parse_errors.append("%s: sem id de topo" % fn)
        continue
    quest_ids.append(ids[0])
    all_obj_ids += ids
    for d in DEPS.findall(text):
        file_deps += QID.findall(d)
    if text.count("{") != text.count("}"):
        parse_errors.append("%s: chavetas desequilibradas (%d vs %d)"
                            % (fn, text.count("{"), text.count("}")))
    rblock = re.search(r'\n\trewards:\s*\[(.*?)\n\t\]', text, re.S)
    if rblock:
        reward_items += ITEM.findall(rblock.group(1))

# ---------------------------------------------------------------- check 1
declared = set(stub_ids)
have = set(quest_ids)
missing_files = sorted(declared - have)
verdict("1 capitulos->ficheiros (%d declarados, %d ficheiros)" % (len(declared), len(quest_files)),
        not missing_files,
        ("sem ficheiro: %s" % ", ".join(missing_files)) if missing_files else "")

# ---------------------------------------------------------------- check 2
alldeps = set(stub_deps) | set(file_deps)
unresolved = sorted(alldeps - have)
verdict("2 dependencias (%d distintas)" % len(alldeps), not unresolved,
        ("sem quest: %s" % ", ".join(unresolved)) if unresolved else "")

# ---------------------------------------------------------------- check 3
hex_bad = sorted(q for q in quest_ids if not re.fullmatch(r"[0-9A-Fa-f]{16}", q))
dupes = sorted(set(i for i in all_obj_ids if all_obj_ids.count(i) > 1))
problems = (parse_errors
            + ["id fora do formato hex16: %s" % x for x in hex_bad]
            + ["id repetido: %s" % x for x in dupes])
verdict("3 snbt parseavel (%d ficheiros)" % len(quest_files), not problems,
        "; ".join(problems[:6]) if problems else "")

# ---------------------------------------------------------------- check 4
def lang_keys(path):
    keys = set()
    for line in read(path).splitlines():
        m = re.match(r'\s*(quest\.[0-9A-Fa-f]{16}\.(?:title|quest_desc))\s*:', line)
        if m:
            keys.add(m.group(1))
    return keys

en = lang_keys(os.path.join(FTB, "lang", "en_us.snbt"))
pt = lang_keys(os.path.join(FTB, "lang", "pt_br.snbt"))
solo_en = sorted(en - pt)
solo_pt = sorted(pt - en)
verdict("4 lingua em<->pt (%d chaves en, %d chaves pt)" % (len(en), len(pt)),
        not solo_en and not solo_pt,
        "; ".join(["so em en_us: %s" % x for x in solo_en[:4]]
                  + ["so em pt_br: %s" % x for x in solo_pt[:4]]))

# ---------------------------------------------------------------- check 5
candidatos = [os.path.join(BASE, "docs", "itens.md"), os.path.join(BASE, "docs", "items.md"),
              os.path.join(BASE, ".backups", "itens.txt"), os.path.join(BASE, ".backups", "items.txt"),
              os.path.join(BASE, ".backups", "itens.json"), os.path.join(BASE, ".backups", "items.json")]
lista = next((c for c in candidatos if os.path.isfile(c)), None)
if lista is None:
    skip("5 itens de recompensa (%d itens distintos)" % len(set(reward_items)),
         "nenhuma lista local de itens (procurados: docs/itens.md, docs/items.md, "
         ".backups/itens.txt, .backups/items.txt, .backups/itens.json, .backups/items.json)")
else:
    conteudo = read(lista)
    fora = sorted(set(i for i in reward_items if i not in conteudo))
    verdict("5 itens de recompensa vs %s" % os.path.relpath(lista, BASE), not fora,
            ("fora da lista: %s" % ", ".join(fora)) if fora else "")

# ---------------------------------------------------------------- resumo
falhas = _results.count(False)
print("---")
print("%d verificacoes, %d falhas" % (len(_results), falhas))
sys.exit(0 if falhas == 0 else 1)
