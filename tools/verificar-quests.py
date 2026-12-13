# -*- coding: utf-8 -*-
"""Verifica as quests do FTB Quests do pack. Corre sem argumentos, da raiz do
projeto (resolve o pack pela propria localizacao, como os outros scripts).

Cinco verificacoes, cada uma com PASS / FAIL / SKIP no ecran:
  1. todo id de quest declarado num chapters/*.snbt tem ficheiro em quests/
  2. todo id de dependencia (nos capitulos e nos ficheiros de quest) resolve
     para uma quest que existe
  3. os 78 ficheiros .snbt (capitulos, quests e linguas) fazem parse SNBT
     real (parser proprio, sem regex estrutural), o id de topo de cada quest
     tem 16 caracteres hex e nenhum id se repete em lado nenhum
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

# ------------------------------------------------------------- parser SNBT
# Parser proprio de SNBT: tokens + descida recursiva. Nada de contar chavetas
# nem regex estrutural: um ficheiro so passa se a arvore fecha toda.
# Coberta a subset que o pack usa: compounds, listas, strings quotadas com
# escapes, numeros com sufixo (0.0d, 1L), booleanos e chaves sem aspas.

class SNBTError(Exception):
    def __init__(self, msg, line):
        super(SNBTError, self).__init__("linha %d: %s" % (line, msg))
        self.line = line

_PUNCT = "{}[],:"
_ESCAPABLE = "\"\\/"

def _tokenize(text):
    """Tokens: ("punct", c, linha), ("str", valor, linha), ("raw", texto, linha)."""
    toks, i, n, line = [], 0, len(text), 1
    while i < n:
        c = text[i]
        if c == "\n":
            line += 1
            i += 1
        elif c in " \t\r":
            i += 1
        elif c == "#":
            while i < n and text[i] != "\n":
                i += 1
        elif c in "\"'":
            quote, start = c, line
            i += 1
            buf = []
            while True:
                if i >= n:
                    raise SNBTError("string sem fecho", start)
                c = text[i]
                if c == "\n":
                    raise SNBTError("string que cruza linhas", start)
                if c == "\\" and i + 1 < n:
                    nxt = text[i + 1]
                    if nxt not in _ESCAPABLE:
                        raise SNBTError("escape invalido \\%s" % nxt, line)
                    buf.append(nxt)
                    i += 2
                    continue
                if c == quote:
                    i += 1
                    break
                buf.append(c)
                i += 1
            toks.append(("str", "".join(buf), start))
        elif c in _PUNCT:
            toks.append(("punct", c, line))
            i += 1
        else:
            j = i
            while j < n and text[j] not in " \t\r\n{}[],:\"'":
                j += 1
            toks.append(("raw", text[i:j], line))
            i = j
    return toks

class _Parser:
    def __init__(self, toks):
        self.toks = toks
        self.i = 0

    def peek(self):
        return self.toks[self.i] if self.i < len(self.toks) else None

    def advance(self):
        t = self.peek()
        if t is None:
            raise SNBTError("fim inesperado", self.toks[-1][2] if self.toks else 1)
        self.i += 1
        return t

    def expect(self, p):
        t = self.advance()
        if t[0] != "punct" or t[1] != p:
            raise SNBTError("esperava %r, encontrei %r" % (p, t[1]), t[2])

    def compound(self):
        self.expect("{")
        out = {}
        while True:
            t = self.peek()
            if t is None:
                raise SNBTError("compound sem fecho", self.toks[-1][2])
            if t == ("punct", "}", t[2]):
                self.i += 1
                return out
            if t[0] == "punct" and t[1] == ",":
                self.i += 1
                continue
            k = self.advance()[1]
            self.expect(":")
            v = self.value()
            if k in out:
                raise SNBTError("chave duplicada %r" % k, t[2])
            out[k] = v

    def value(self):
        t = self.peek()
        if t is None:
            raise SNBTError("valor em falta", self.toks[-1][2])
        if t[0] == "punct":
            if t[1] == "{":
                return self.compound()
            if t[1] == "[":
                return self.list()
            raise SNBTError("valor inesperado %r" % t[1], t[2])
        self.i += 1
        return t[1]

    def list(self):
        self.expect("[")
        out = []
        while True:
            t = self.peek()
            if t is None:
                raise SNBTError("lista sem fecho", self.toks[-1][2])
            if t[0] == "punct" and t[1] == "]":
                self.i += 1
                return out
            if t[0] == "punct" and t[1] == ",":
                self.i += 1
                continue
            out.append(self.value())

def parse_snbt(text):
    """Devolve a arvore. Compound com chavetas; sem elas, aceita a lista de
    pares chave: valor ao nivel de topo (formato dos ficheiros de lingua)."""
    p = _Parser(_tokenize(text))
    t = p.peek()
    if t is not None and t[0] == "punct" and t[1] == "{":
        return p.compound()
    out = {}
    while p.peek() is not None:
        k = p.advance()[1]
        p.expect(":")
        v = p.value()
        if k in out:
            raise SNBTError("chave duplicada %r" % k, p.toks[p.i - 1][2])
        out[k] = v
    return out

def walk(obj):
    """Percorre a arvore toda e rende (chave, valor) de cada compound."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield k, v
            for kv in walk(v):
                yield kv
    elif isinstance(obj, list):
        for v in obj:
            for kv in walk(v):
                yield kv

# ---------------------------------------------------------------- ficheiros
snbt_files = {}
for sub in ("chapters", "quests", "lang"):
    d = os.path.join(FTB, sub)
    for fn in sorted(os.listdir(d)):
        if fn.endswith(".snbt"):
            snbt_files[sub + "/" + fn] = read(os.path.join(d, fn))

parsed, parse_errors = {}, []
for rel, text in snbt_files.items():
    try:
        parsed[rel] = parse_snbt(text)
    except SNBTError as e:
        parse_errors.append("%s: %s" % (rel, e))

# ids de topo, dependencias e itens de recompensa, tirados da arvore parseada
quest_ids, file_deps, all_obj_ids, reward_items = [], [], [], []
n_quest_files = sum(1 for r in parsed if r.startswith("quests/"))
for rel, data in sorted(parsed.items()):
    if not rel.startswith("quests/"):
        continue
    if not isinstance(data, dict) or not isinstance(data.get("id"), str):
        parse_errors.append("%s: sem id de topo" % rel)
        continue
    quest_ids.append(data["id"])
    for k, v in walk(data):
        if k == "id" and isinstance(v, str) and re.fullmatch(r"[0-9A-Fa-f]{16}", v):
            all_obj_ids.append(v)
        elif k == "dependencies" and isinstance(v, list):
            file_deps += [d for d in v if isinstance(d, str) and d]
        elif k == "rewards" and isinstance(v, list):
            for r in v:
                if isinstance(r, dict) and isinstance(r.get("item"), dict):
                    item_id = r["item"].get("id")
                    if isinstance(item_id, str):
                        reward_items.append(item_id)

# ids declarados nos capitulos (stubs dentro de quests: [ ... ]) e dependencias
stub_ids, stub_deps = [], []
for rel, data in sorted(parsed.items()):
    if not rel.startswith("chapters/"):
        continue
    for k, v in walk(data):
        if k == "quests" and isinstance(v, list):
            for entry in v:
                if isinstance(entry, dict) and isinstance(entry.get("id"), str):
                    stub_ids.append(entry["id"])
                    deps = entry.get("dependencies")
                    if isinstance(deps, list):
                        stub_deps += [d for d in deps if isinstance(d, str) and d]

# ---------------------------------------------------------------- check 1
declared = set(stub_ids)
have = set(quest_ids)
missing_files = sorted(declared - have)
verdict("1 capitulos->ficheiros (%d declarados, %d ficheiros)" % (len(declared), n_quest_files),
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
verdict("3 snbt parseavel (%d ficheiros)" % len(snbt_files), not problems,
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
verdict("4 lingua en<->pt (%d chaves en, %d chaves pt)" % (len(en), len(pt)),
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
