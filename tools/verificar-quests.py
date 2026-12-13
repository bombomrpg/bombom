# -*- coding: utf-8 -*-
"""Verifica as quests do FTB Quests do pack no layout 1.20.1. Corre sem
argumentos, da raiz do projeto (resolve o pack pela propria localizacao, como
os outros scripts).

Tudo vive em pack/overrides/config/ftbquests/quests/: os capitulos em
chapters/*.snbt com cada quest embutida, e as linguas em lang/*.snbt. Nao ha
ficheiros de quest avulsos: o FTB Quests 2001.4.22 nunca os leu.

Cinco verificacoes, cada uma com PASS / FAIL / SKIP no ecran:
  1. todo id de quest nos capitulos e unico e tem 16 caracteres hexadecimais
  2. toda dependencia resolve, nao ha ciclos e todas as quests sao alcancaveis
     a partir das quests sem dependencias
  3. toda quest tem title, subtitle e description inline, sem & literal por
     escapar (regra de texto do FTB Library: & literal escreve-se barra+&)
  4. as chaves de quests/lang/pt_br.snbt e quests/lang/en_us.snbt sao as
     mesmas dos dois lados
  5. a cadeia esta intacta: a quest 8000000000000005 existe e a primeira quest
     do capitulo 9000000000000100 depende dela

Sai com codigo 0 so se nada falha; SKIP nao conta como falha.
"""
import os, re, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if os.path.isdir(os.path.join(BASE, "pack", "overrides", "config", "ftbquests")):
    _PACK = os.path.join(BASE, "pack")
else:
    _PACK = os.path.join(BASE, "bombom-0.0.3")
FTB = os.path.join(_PACK, "overrides", "config", "ftbquests")
QDIR = os.path.join(FTB, "quests")

# Entrada de quest: bloco a 2 tabulacoes dentro de quests: [ ... ]. As tarefas
# e recompensas ficam a 4+ tabulacoes, por isso o match preguicoso termina no
# fecho da propria quest.
QUEST = re.compile(r'\n\t\t\{\n(.*?)\n\t\t\}(?=\n)', re.S)
QID = re.compile(r'[0-9A-Fa-f]{16}')
HEX16 = re.compile(r'^[0-9A-Fa-f]{16}$')
DEPS = re.compile(r'dependencies:\s*\[([^\]]*)\]')
KEYLINE = re.compile(r'^\s*([A-Za-z0-9_.\-]+)\s*:', re.M)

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
for fn in sorted(os.listdir(os.path.join(QDIR, "chapters"))):
    if fn.endswith(".snbt"):
        chapters[fn] = read(os.path.join(QDIR, "chapters", fn))

quests = {}   # id -> {"chapter": fn, "deps": [...], "block": texto da entrada}
problems = []
for fn, text in chapters.items():
    if text.count("{") != text.count("}"):
        problems.append("%s: chavetas desequilibradas (%d vs %d)"
                        % (fn, text.count("{"), text.count("}")))
    m = re.search(r'\n\tquests:\s*\[\n(.*)\n\t\]\n\}\s*$', text, re.S)
    body = m.group(1) if m else ""
    entries = QUEST.findall("\n" + body + "\n")
    if not entries:
        problems.append("%s: sem entradas de quest em quests: [ ]" % fn)
    for block in entries:
        idm = re.search(r'^\t\t\tid:\s*"([^"]*)"', block, re.M)
        if not idm:
            problems.append("%s: entrada de quest sem id" % fn)
            continue
        qid = idm.group(1)
        deps = QID.findall(DEPS.search(block).group(1) if DEPS.search(block) else "")
        if qid in quests:
            problems.append("%s: id repetido %s (ja em %s)" % (fn, qid, quests[qid]["chapter"]))
        quests[qid] = {"chapter": fn, "deps": deps, "block": block}

# ---------------------------------------------------------------- check 1
bad_hex = sorted(q for q in quests if not HEX16.match(q))
problems += ["id fora do formato hex16: %s" % x for x in bad_hex]
verdict("1 ids de quest unicos hex16 (%d quests em %d capitulos)" % (len(quests), len(chapters)),
        not problems, "; ".join(problems[:6]) if problems else "")

# ---------------------------------------------------------------- check 2
alldeps = set(d for q in quests.values() for d in q["deps"])
unresolved = sorted(alldeps - set(quests))
# ciclos: ordenacao topologica de Kahn; se sobrar vertices, ha ciclo.
grau = {q: len(qs["deps"]) for q, qs in quests.items()}
seguintes = {q: [] for q in quests}
for q, qs in quests.items():
    for d in qs["deps"]:
        seguintes[d].append(q)
fila = [q for q, n in grau.items() if n == 0]
vistos = 0
while fila:
    x = fila.pop()
    vistos += 1
    for s in seguintes[x]:
        grau[s] -= 1
        if grau[s] == 0:
            fila.append(s)
ciclos = vistos < len(quests)
# alcancabilidade: BFS a partir das quests sem dependencias
raizes = [q for q, qs in quests.items() if not qs["deps"]]
alcancaveis = set(raizes)
pilha = list(raizes)
while pilha:
    x = pilha.pop()
    for s in seguintes[x]:
        if s not in alcancaveis:
            alcancaveis.add(s)
            pilha.append(s)
inalcancaveis = sorted(set(quests) - alcancaveis)
ok2 = not unresolved and not ciclos and not inalcancaveis
detalhe = []
if unresolved:
    detalhe.append("sem quest: %s" % ", ".join(unresolved[:6]))
if ciclos:
    detalhe.append("ciclo nas dependencias (%d quests em ciclo ou orfa)" % (len(quests) - vistos))
if inalcancaveis:
    detalhe.append("inalcancavel: %s" % ", ".join(inalcancaveis[:6]))
verdict("2 dependencias (%d distintas, %d raizes)" % (len(alldeps), len(raizes)), ok2,
        "; ".join(detalhe))

# ---------------------------------------------------------------- check 3
sem_texto, amper = [], []
for qid, q in sorted(quests.items()):
    block = q["block"]
    for campo in ("title", "subtitle", "description"):
        m = re.search(r'^\t\t\t%s:\s*(\[\s*\n(?:\s*"(?:[^"\\]|\\.)*"\s*\n)*\s*\]|"(?:[^"\\]|\\.)*")'
                      % campo, block, re.M)
        if not m:
            sem_texto.append("%s sem %s" % (qid, campo))
    for am in re.finditer(r'(?<!\\)&', block):
        amper.append("%s: & literal por escapar em ...%s..."
                     % (qid, block[max(0, am.start() - 20):am.start() + 20].replace("\n", " ")))
        break
ok3 = not sem_texto and not amper
detalhe3 = "; ".join(sem_texto[:6] + amper[:3])
verdict("3 texto inline (%d quests)" % len(quests), ok3, detalhe3)

# ---------------------------------------------------------------- check 4
def lang_keys(path):
    return set(KEYLINE.findall(read(path)))

langdir = os.path.join(QDIR, "lang")
en = lang_keys(os.path.join(langdir, "en_us.snbt"))
pt = lang_keys(os.path.join(langdir, "pt_br.snbt"))
solo_en = sorted(en - pt)
solo_pt = sorted(pt - en)
verdict("4 lingua en<->pt (%d chaves en, %d chaves pt)" % (len(en), len(pt)),
        not solo_en and not solo_pt,
        "; ".join(["so em en_us: %s" % x for x in solo_en[:4]]
                  + ["so em pt_br: %s" % x for x in solo_pt[:4]]))

# ---------------------------------------------------------------- check 5
FECHO_T2 = "8000000000000005"
CAP_T3 = "9000000000000100"
falta = []
if FECHO_T2 not in quests:
    falta.append("quest %s nao existe" % FECHO_T2)
cap3 = next((qs for qs in chapters.values() if ('id: "%s"' % CAP_T3) in qs), None)
if cap3 is None:
    falta.append("capitulo %s nao existe" % CAP_T3)
else:
    m = re.search(r'\n\tquests:\s*\[\n\t\t\{\n(.*?)\n\t\t\}', cap3, re.S)
    primeiro = m.group(1) if m else ""
    pm = re.search(r'^\t\t\tid:\s*"([^"]*)"', primeiro, re.M)
    if not pm:
        falta.append("capitulo %s sem primeira quest" % CAP_T3)
    elif FECHO_T2 not in QID.findall(DEPS.search(primeiro).group(1) if DEPS.search(primeiro) else ""):
        falta.append("primeira quest do capitulo %s (%s) nao depende de %s"
                     % (CAP_T3, pm.group(1), FECHO_T2))
verdict("5 cadeia t2->t3 (%s depende-%s)" % (FECHO_T2, CAP_T3), not falta,
        "; ".join(falta))

# ---------------------------------------------------------------- resumo
falhas = _results.count(False)
print("---")
print("%d verificacoes, %d falhas" % (len(_results), falhas))
sys.exit(0 if falhas == 0 else 1)
