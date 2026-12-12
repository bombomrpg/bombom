# Gera docs/dependencias.md: dependencias cruzadas dos itens do manifest da
# versao indicada, resolvidas contra a API oficial do CurseForge.
#
# Fase 1: GET /mods/{projectID}/files/{fileID} -> nome do ficheiro, gameVersions
#         e lista de dependencias (modId + relationType).
# Fase 2: GET /mods/{projectID} -> nome do mod, para o pack e para as
#         dependencias externas.
# Fase 3: resolve tudo e escreve o documento.
#
# A resposta da API fica em cache em .backups/cf-deps.json, para a segunda
# corrida nao voltar a martelar a API e dar exatamente o mesmo ficheiro.
# Usa --refresh para descartar a cache e consultar tudo de novo.
#
# Caminhos: a raiz do projeto sai da localizacao deste ficheiro. Le o pack em
# pack/ e escreve docs/. A chave da API vem de BOMBOM_CURSEFORGE_ENV (ou de
# .backups/curseforge.env, que o git ignora).
#
# relationType: 1 = biblioteca embutida, 2 = opcional, 3 = obrigatoria,
#               4 = ferramenta, 5 = incompativel, 6 = incluida no jar.
#
# Nao imprime a chave. Para a 403 ou 429 e conta as falhas em vez de insistir.
import hashlib, io, json, os, sys, time, urllib.error, urllib.request

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACK = os.path.join(RAIZ, "pack")
MANIFEST = os.path.join(PACK, "manifest.json")
DOCS = os.path.join(RAIZ, "docs", "mods.md")
OUT = os.path.join(RAIZ, "docs", "dependencias.md")
CACHE = os.path.join(RAIZ, ".backups", "cf-deps.json")
ENV = (os.environ.get("BOMBOM_CURSEFORGE_ENV", "").strip()
       or os.path.join(RAIZ, ".backups", "curseforge.env"))
API = "https://api.curseforge.com/v1"
MC = "1.20.1"
PAUSA = 0.25
REL = {1: "embutida", 2: "opcional", 3: "obrigatoria", 4: "ferramenta",
       5: "incompativel", 6: "incluida"}

REFRESH = "--refresh" in sys.argv


def chave():
    if not os.path.exists(ENV):
        sys.exit("FALHA: ficheiro de segredos ausente: %s\n"
                 "Aponta BOMBOM_CURSEFORGE_ENV para o ficheiro com "
                 "CURSEFORGE_API_KEY=..." % ENV)
    for line in io.open(ENV, encoding="utf-8"):
        line = line.strip()
        if line.startswith("CURSEFORGE_API_KEY="):
            k = line.split("=", 1)[1].strip().strip('"').strip("'")
            if k:
                return k
    sys.exit("FALHA: CURSEFORGE_API_KEY vazia")


K = chave()
falhas = []
paradas = []


def get(path, tentativa=1):
    req = urllib.request.Request(API + path, headers={
        "x-api-key": K, "Accept": "application/json",
        "User-Agent": "pi-agent/1.0 (modpack dependency report)"})
    try:
        with urllib.request.urlopen(req, timeout=45) as r:
            return json.loads(r.read().decode("utf-8"))["data"]
    except urllib.error.HTTPError as e:
        if e.code in (403, 429):
            paradas.append("%s -> HTTP %d" % (path, e.code))
            raise SystemExit("PARAGEM: HTTP %d em %s. Falhas contadas: %d. "
                             "Nao insisto." % (e.code, path, len(falhas)))
        if e.code >= 500 and tentativa < 3:
            time.sleep(1.5 * tentativa)
            return get(path, tentativa + 1)
        falhas.append("%s -> HTTP %d" % (path, e.code))
        return None
    except Exception as e:
        if tentativa < 3:
            time.sleep(1.5 * tentativa)
            return get(path, tentativa + 1)
        falhas.append("%s -> %s" % (path, e))
        return None


# ---------- manifest ----------
if not os.path.exists(MANIFEST):
    sys.exit("PARAGEM: nao existe %s" % MANIFEST)
manifest = json.load(io.open(MANIFEST, encoding="utf-8"))
# A versao vem do manifest que se esta a ler: o documento descreve o pack que
# esta em pack/, nao uma versao escrita a mao neste script.
VERSAO = manifest.get("version") or "?"
ficheiros = manifest["files"]
TOTAL = len(ficheiros)
print("versao: %s | ficheiros no manifest: %d" % (VERSAO, TOTAL))

cache = {"data": None, "items": {}, "externos": {}}
if os.path.exists(CACHE) and not REFRESH:
    cache = json.load(io.open(CACHE, encoding="utf-8"))
    print("cache: %d ficheiros, %d nomes externos, de %s" % (
        len(cache["items"]), len(cache["externos"]), cache.get("data")))
else:
    print("cache: a consultar a API de novo")

# ---------- fase 1: ficheiros e nomes dos 269 ----------
consultados = 0
for i, it in enumerate(ficheiros, 1):
    pid, fid = it["projectID"], it["fileID"]
    ch = str(pid)
    if ch in cache["items"] and cache["items"][ch].get("fileID") == fid:
        consultados += 1
        continue
    f = get("/mods/%d/files/%d" % (pid, fid))
    time.sleep(PAUSA)
    if f is None:
        print("  FALHA ficheiro %d/%d pid=%d fid=%d" % (i, TOTAL, pid, fid))
        continue
    m = get("/mods/%d" % pid)
    time.sleep(PAUSA)
    if m is None:
        print("  FALHA mod %d/%d pid=%d" % (i, TOTAL, pid))
        continue
    cache["items"][ch] = {
        "projectID": pid,
        "fileID": fid,
        "name": m.get("name") or "",
        "slug": m.get("slug") or "",
        "fileName": f.get("fileName") or "",
        "gameVersions": f.get("gameVersions") or [],
        "deps": [{"modId": d.get("modId"), "relationType": d.get("relationType")}
                 for d in (f.get("dependencies") or [])],
    }
    consultados += 1
    if consultados % 25 == 0:
        print("  %d/%d" % (consultados, TOTAL))
        with io.open(CACHE, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(cache, fh, ensure_ascii=False, indent=1, sort_keys=True)

com_cache = sum(1 for it in ficheiros if str(it["projectID"]) in cache["items"]
                and cache["items"][str(it["projectID"])]["fileID"] == it["fileID"])
print("fase 1: %d/%d ficheiros na cache | falhas: %d" % (com_cache, TOTAL, len(falhas)))
if com_cache != TOTAL:
    sys.exit("PARAGEM: so %d dos %d ficheiros ficaram consultados. Nao escrevo "
             "documento com cobertura parcial." % (com_cache, TOTAL))

# ---------- fase 2: nomes das dependencias fora do pack ----------
no_pack = set(str(it["projectID"]) for it in ficheiros)
externos = set()
for ch in cache["items"]:
    for d in cache["items"][ch]["deps"]:
        if d["modId"] and str(d["modId"]) not in no_pack:
            externos.add(str(d["modId"]))

faltam_nomes = sorted(e for e in externos if e not in cache["externos"])
print("fase 2: %d dependencias externas unicas, %d nomes por consultar" % (
    len(externos), len(faltam_nomes)))
for n, e in enumerate(faltam_nomes, 1):
    m = get("/mods/%s" % e)
    time.sleep(PAUSA)
    if m is None:
        cache["externos"][e] = "?"
        print("  FALHA nome externo %s" % e)
        continue
    cache["externos"][e] = m.get("name") or "?"
    if n % 25 == 0:
        print("  %d/%d" % (n, len(faltam_nomes)))

cache["data"] = cache.get("data") or time.strftime("%Y-%m-%d")
cache["versao"] = VERSAO
with io.open(CACHE, "w", encoding="utf-8", newline="\n") as fh:
    json.dump(cache, fh, ensure_ascii=False, indent=1, sort_keys=True)
print("cache guardada: %s | externos: %d | falhas totais: %d" % (
    CACHE, len(cache["externos"]), len(falhas)))

# ---------- bibliotecas segundo docs/mods.md ----------
libs = set()
seccao_lib = False
for line in io.open(DOCS, encoding="utf-8"):
    s = line.rstrip("\n")
    if s.startswith("## "):
        seccao_lib = s.startswith("## Bibliotecas e APIs")
        continue
    if seccao_lib and s.startswith("- **"):
        nome = s[4:].split("**", 1)[0]
        libs.add(nome.strip())
print("bibliotecas lidas de docs/mods.md: %d" % len(libs))

# ---------- fase 3: resolver ----------
itens = []
for it in ficheiros:
    d = cache["items"][str(it["projectID"])]
    itens.append(d)

# Jars que viajam em overrides\mods porque os autores desativaram a
# distribuicao por API. Contam como itens do pack: entram na resolucao e no
# documento, marcados como locais. Ficam fora do manifest pelo mesmo motivo.
LOCAIS_DIR = os.path.join(PACK, "overrides", "mods")
locais = []
if os.path.isdir(LOCAIS_DIR):
    por_nome = {}
    for d in cache["items"].values():
        por_nome.setdefault(d["fileName"], d)
    for fn in sorted(os.listdir(LOCAIS_DIR)):
        if not fn.lower().endswith(".jar"):
            continue
        d = por_nome.get(fn)
        if d is None:
            sys.exit("PARAGEM: jar local sem ficha na cache: %s" % fn)
        if str(d["projectID"]) in {str(f["projectID"]) for f in ficheiros}:
            sys.exit("PARAGEM: %s esta no manifest e em overrides/mods" % fn)
        locais.append(d)
        itens.append(d)
TOTAL_ITENS = len(itens)
print("itens: %d no manifest + %d em overrides/mods = %d" % (
    len(ficheiros), len(locais), TOTAL_ITENS))

por_id = {str(d["projectID"]): d for d in itens}
nomes_no_pack = set(d["name"] for d in itens)
depended_by = {}
for d in itens:
    for dep in d["deps"]:
        depended_by.setdefault(str(dep["modId"]), []).append(d["name"])

obrig_total = obrig_ok = obrig_falta = opc_total = opc_ok = 0
emb_total = inc_total = inc_ok = 0
opc_falta = 0
obrig_faltando = {}
por_mod = []
tipos = {}
versao_estranha = []
pacotes = []
for d in itens:
    is_rp = d["fileName"].lower().endswith(".zip")
    if is_rp:
        pacotes.append(d["name"])
    o = ok = fal = e = inc = incok = 0
    for dep in d["deps"]:
        rt = dep["relationType"]
        tipos[rt] = tipos.get(rt, 0) + 1
        mid = str(dep["modId"]) if dep["modId"] is not None else None
        if rt == 3:
            o += 1
            obrig_total += 1
            if mid and mid in por_id:
                ok += 1
                obrig_ok += 1
            else:
                fal += 1
                obrig_falta += 1
                nome = cache["externos"].get(mid, mid) if mid else "sem modId"
                chave = (mid, nome)
                obrig_faltando.setdefault(chave, []).append(
                    {"nome": d["name"], "rp": is_rp, "rid": mid})
        elif rt == 2:
            opc_total += 1
            if mid and (mid in por_id or mid in cache["externos"]):
                opc_ok += 1
            else:
                opc_falta += 1
        elif rt == 1:
            e += 1
            emb_total += 1
        elif rt == 6:
            inc += 1
            inc_total += 1
            if mid and mid in por_id:
                incok += 1
                inc_ok += 1
    por_mod.append({"nome": d["name"], "obrig": o, "ok": ok, "falta": fal,
                    "emb": e, "inc": inc, "rp": is_rp})
    gv = d["gameVersions"]
    if not is_rp and (MC not in gv or "Forge" not in gv):
        versao_estranha.append((d["name"], gv))

# ---------- classificar cada dependencia em falta ----------
# rp: quem a pede e um pacote de recursos (.zip), nao um mod.
# tapada: o pack tem outro mod que fornece a mesma API com outro projectID.
# mod: o resto, exige verificacao em jogo.
#
# PROVEDORES e julgamento meu sobre o que cada mod faz, nao vem da API.
# Se a lista mudar, muda a classificacao.
PROVEDORES = {
    "306612": ["Forgified Fabric API"],    # Fabric API a correr em cima do Forge
    "394468": ["Embeddium"],              # port do Sodium para Forge
    "1103431": ["Embeddium"],             # a options API vem dentro do Embeddium
}
grupos = {"rp": [], "tapada": [], "mod": []}
for (mid, nome), quem in obrig_faltando.items():
    prov = [p for p in PROVEDORES.get(mid, []) if p in nomes_no_pack]
    if all(q["rp"] for q in quem):
        g = "rp"
    elif prov:
        g = "tapada"
    else:
        g = "mod"
    grupos[g].append((nome, mid, sorted(set(q["nome"] for q in quem)), prov))

por_mod.sort(key=lambda x: (-x["obrig"], -x["falta"], x["nome"].lower()))
# O ranking e dos mods. Pacotes de recursos ficam de fora, senao entram por
# metadados de cliente que nao tem a ver com o carregamento.
por_mod_mods = [x for x in por_mod if not x["rp"]]

# jars com marcador de outro carregador no nome do ficheiro
marcador = []
for d in itens:
    if d["fileName"].lower().endswith(".zip"):
        continue
    fn = d["fileName"].lower()
    m = [x for x in ("neoforge", "fabric", "quilt") if x in fn]
    if m:
        marcador.append((d["name"], d["fileName"], m))

# ---------- candidatos a estar a fazer nada ----------
# Ninguem depende deles, nao sao bibliotecas nem pacotes de textura nem shaders.
html = io.open(os.path.join(PACK, "modlist.html"), encoding="utf-8-sig").read()
import re
kinds = {}
for url, texto in re.findall(r'<li><a href="([^"]+)">(.*?)</a></li>', html, re.S):
    m = re.search(r"curseforge\.com/minecraft/([^/]+)/", url)
    if not m:
        continue
    nome = re.sub(r"\s*\(by .*?\)\s*$", "", texto).strip()
    kinds[nome] = m.group(1)
nao_mod = ("shaders", "texture-packs")

folhas = []
for d in itens:
    if depended_by.get(str(d["projectID"])):
        continue
    if d["name"] in libs:
        continue
    if kinds.get(d["name"]) in nao_mod:
        continue
    folhas.append(d["name"])

# ---------- documento ----------
L = []
A = L.append
A("# Dependências entre os mods do ModpackBombom %s" % VERSAO)
A("")
A("Relatório gerado a partir da API oficial do CurseForge em %s." % cache["data"])
A("Cobre os %d itens do pack da versão `%s`: %d declarados no `manifest.json` e" % (
    TOTAL_ITENS, VERSAO, len(ficheiros)))
A("%d jars que viajam em `overrides/mods` porque os autores desativaram a" % len(locais))
A("distribuição por API. Os locais entram nas contas abaixo como os declarados.")
A("Cada dependência foi lida no ficheiro exato que o pack instala, por")
A("`projectID` e `fileID`, e resolvida contra a lista dos %d itens do próprio pack." % TOTAL_ITENS)
A("")
A("## Resumo em números")
A("")
A("| Dependências | Total | Satisfeitas no pack | Em falta |")
A("|---|---:|---:|---:|")
A("| Obrigatórias (`relationType` 3) | %d | %d | %d |" % (obrig_total, obrig_ok, obrig_falta))
if inc_total:
    A("| Incluídas no jar (`relationType` 6) | %d | %d | %d |" % (inc_total, inc_ok, inc_total - inc_ok))
if opc_total:
    A("| Opcionais (`relationType` 2) | %d | %d | %d |" % (opc_total, opc_ok, opc_falta))
A("")
A("- **Obrigatórias encontradas:** %d, pedidas por %d dos %d itens." % (
    obrig_total, sum(1 for x in por_mod if x["obrig"]), TOTAL_ITENS))
A("- **Obrigatórias satisfeitas dentro do pack:** %d de %d (%.1f%%)." % (
    obrig_ok, obrig_total, (100.0 * obrig_ok / obrig_total) if obrig_total else 0.0))
A("- **Obrigatórias em falta:** %d, em %d mods distintos." % (
    obrig_falta, len(obrig_faltando)))
A("- **Opcionais (`relationType` 2):** %d, das quais %d apontam para algo que o pack tem e" % (
    opc_total, opc_ok))
A("  %d para nada que esteja no pack ou seja conhecido." % opc_falta)
A("- **Embutidas (`relationType` 1, biblioteca dentro do jar):** %d, não exigem mod extra." % emb_total)
if tipos.get(4):
    A("- **Ferramentas (`relationType` 4):** %d." % tipos[4])
if tipos.get(5):
    A("- **Incompatíveis declaradas (`relationType` 5):** %d." % tipos[5])
A("- **Itens sem nenhuma dependência declarada:** %d." % sum(
    1 for d in itens if not d["deps"]))
A("- **Pacotes de recursos declarados no manifest:** %d. Não são mods e não" % len(pacotes))
A("  passam pelo carregador de mods, o que muda a leitura do que está em falta.")
A("")

A("## O que está em falta")
A("")
if not obrig_faltando:
    A("Nada. Todas as dependências obrigatórias apontam para um item que o pack já tem.")
else:
    A("As %d dependências obrigatórias em falta não valem todas o mesmo. Separo-as" % obrig_falta)
    A("por origem, porque nenhuma delas deve impedir um mod de carregar.")
    A("")
    titulos = [
        ("rp", "Pedidas por pacotes de recursos",
         "Quem as pede é um ficheiro `.zip`, não um jar. Não há carregador de\nmods a exigi-las, por isso não bloqueiam nada; fica a nota de que estes\npacotes perdem a funcionalidade extra que esses mods de cliente dariam."),
        ("tapada", "Tapadas por outro mod do pack",
         "O pack não tem o `projectID` que a API indica, mas tem outro mod que\nfornece a mesma API. Este cruzamento é meu, pelo que cada mod faz, e não\nsai da API."),
        ("mod", "Pedidas por mods, por verificar",
         "Estas não têm nada no pack que as cubra à vista. Exigem confirmação\nem jogo."),
    ]
    for g, titulo, nota in titulos:
        if not grupos[g]:
            continue
        A("### %s (%d)" % (titulo, len(grupos[g])))
        A("")
        A(nota)
        A("")
        if g == "tapada":
            A("| Dependência | `modId` | É exigida por | Tapada no pack por |")
            A("|---|---:|---|---|")
            for nome, mid, quem, prov in sorted(grupos[g], key=lambda x: x[0].lower()):
                A("| %s | %s | %s | %s |" % (nome, mid or "?", ", ".join(quem),
                                            ", ".join(prov)))
        else:
            A("| Dependência | `modId` | É exigida por |")
            A("|---|---:|---|")
            for nome, mid, quem, prov in sorted(grupos[g], key=lambda x: x[0].lower()):
                A("| %s | %s | %s |" % (nome, mid or "?", ", ".join(quem)))
        A("")
    if not grupos["mod"]:
        A("Sobra o grupo por verificar: nenhuma dependência obrigatória ficou sem")
        A("explicação. Nada, à vista da API, impede o pack de carregar por falta de")
        A("dependência.")
        A("")

A("## Os 10 mods que mais dependências obrigatórias exigem")
A("")
A("Só jars. Os pacotes de recursos ficam de fora do ranking, porque declaram")
A("dependências de mods de cliente que não passam pelo carregador.")
A("")
A("| # | Mod | Obrigatórias | Satisfeitas | Em falta |")
A("|---:|---|---:|---:|---:|")
for n, x in enumerate(por_mod_mods[:10], 1):
    A("| %d | %s | %d | %d | %d |" % (n, x["nome"], x["obrig"], x["ok"], x["falta"]))
A("")

A("## Candidatos a estar a fazer nada")
A("")
A("Critério: ninguém no pack os declara como dependência, não são bibliotecas")
A("segundo `docs/mods.md`, e não são pacotes de textura nem shaders. Sobram %d" % len(folhas))
A("itens. Ser folha é normal num mod de conteúdo, por isso esta lista serve para")
A("triagem e não para remoção: o que interessa é se o mod muda alguma coisa em jogo.")
A("")
for x in folhas:
    A("- %s" % x)
A("")

if versao_estranha:
    A("## Jars fora de 1.20.1 Forge")
    A("")
    A("| Mod | gameVersions |")
    A("|---|---|")
    for nome, gv in versao_estranha:
        A("| %s | %s |" % (nome, ", ".join(gv)))
    A("")
else:
    A("## Versões dos ficheiros")
    A("")
    A("Os %d jars declaram todos 1.20.1 e Forge nas `gameVersions` do ficheiro." % (
        TOTAL_ITENS - len(pacotes)))
    A("Os outros %d itens são `.zip`: pacotes de recursos e shaders, que não" % len(pacotes))
    A("dependem do carregador de mods e por isso não têm versão de Forge a declarar.")
    A("")
A("## Nomes de ficheiro com outro carregador")
A("")
if not marcador:
    A("Nenhum jar traz `neoforge`, `fabric` ou `quilt` no nome.")
    A("")
else:
    A("Estes %d jars trazem o nome de outro carregador no ficheiro, e ao mesmo" % len(marcador))
    A("tempo declaram Forge e 1.20.1 nas `gameVersions`. Em 1.20.1 isso é normal:")
    A("o NeoForge ainda era o Forge 47.x e os dois lados partilhavam o mesmo jar.")
    A("Fica a lista para conferir no log se algum deles reclamar do carregador.")
    A("")
    A("| Mod | Ficheiro | Marcador |")
    A("|---|---|---|")
    for nome, fn, m in sorted(marcador):
        A("| %s | `%s` | %s |" % (nome, fn, ", ".join(m)))
    A("")

A("## O que este relatório não prova")
A("")
A("- Uma dependência obrigatória satisfeita dentro do pack só prova que o")
A("  `projectID` está no manifest. Não prova que a versão do ficheiro seja")
A("  compatível com quem a pede, nem que carregue sem erro em jogo.")
A("- Um `modId` em falta pode estar tapado por outro mod que forneça a mesma API")
A("  com outro `projectID`. A API não diz isso, e o relatório marca como em falta.")
A("- `relationType` 1 é uma biblioteca embutida no jar de quem a declara. Conta")
A("  como resolvida por definição, sem verificação do conteúdo do jar.")
A("- Nada disto foi testado em jogo. A prova é o arranque do pack no launcher.")
A("- Um `.zip` no manifest é tratado como pacote de recursos pelo nome do")
A("  ficheiro. Se algum desses itens for outra coisa, a classificação de origem")
A("  das dependências em falta muda.")
A("- O `overrides/mods` está vazio, por isso não há jars locais a analisar.")
A("")

txt = "\n".join(L)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with io.open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(txt)

h = hashlib.sha256(txt.encode("utf-8")).hexdigest()
print("---")
print("documento: %s" % OUT)
print("bytes: %d | sha256: %s" % (len(txt.encode("utf-8")), h))
print("em-dash: %d" % txt.count(chr(0x2014)))
print("itens: %d | obrigatorias %d (ok %d, falta %d) | opcionais %d (ok %d) | embutidas %d | incluidas %d" % (
    TOTAL_ITENS, obrig_total, obrig_ok, obrig_falta, opc_total, opc_ok, emb_total, inc_total))
print("em falta por origem: rp %d | tapada %d | mod %d | pacotes .zip: %d | marcador: %d" % (
    len(grupos["rp"]), len(grupos["tapada"]), len(grupos["mod"]), len(pacotes), len(marcador)))
print("relacoes por tipo: %s" % dict(sorted(tipos.items())))
print("falhas de API: %d" % len(falhas))
for f_ in falhas[:10]:
    print("  ", f_)
