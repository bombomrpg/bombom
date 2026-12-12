# Mantem a instancia do OffPrism igual a pasta do pack.
#
# A pasta do pack e a fonte: o que esta em pack\ tem de estar na instancia. O
# contrario nao e verdade e nao se copia: o jogo gera configs proprias ao
# arrancar (twilightforest, aether, paxi, cache de letras) e essas ficam onde
# estao.
#
#   python tools/sincronizar-instancia.py            so verifica e conta
#   python tools/sincronizar-instancia.py --aplicar  copia o que falta e
#                                                    descarrega os jars do
#                                                    manifest que faltem
#
# Caminhos: a pasta do pack sai da localizacao deste ficheiro. A instancia vive
# numa maquina, nao no repo: BOMBOM_INSTANCE aponta para a pasta minecraft da
# instancia. Sem a variavel usa-se o caminho do OffPrism documentado no
# AGENTS.md, e se essa pasta nao existir o script para em vez de adivinhar.
# A chave da API, so precisa para --aplicar, vem de BOMBOM_CURSEFORGE_ENV (ou de
# .backups/curseforge.env, que o git ignora).
#
# O que faz, por pasta:
#   overrides\config         -> minecraft\config
#   overrides\mods           -> minecraft\mods
#   overrides\resourcepacks  -> minecraft\resourcepacks
#   overrides\shaderpacks    -> minecraft\shaderpacks
#   overrides\options.txt    -> minecraft\options.txt
#   manifest.json            -> jars em mods\ e .zip em resourcepacks\ ou
#                               shaderpacks\, descarregados pelo downloadUrl ou
#                               pelo endpoint /download
#
# Nunca mexe em ficheiros .disabled e nunca apaga nada da instancia.
import hashlib, io, json, os, re, shutil, sys, time, urllib.request, urllib.error

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSAO = "0.0.3"
PACK = os.path.join(RAIZ, "pack")
# Caminho do OffPrism nesta serie de maquinas. Noutra maquina, BOMBOM_INSTANCE.
INST_PADRAO = r"E:\Jogos\OffPrism\data\instances\bombom-0.0.3\minecraft"
INST = os.environ.get("BOMBOM_INSTANCE", "").strip() or INST_PADRAO
CACHE = os.path.join(RAIZ, ".backups", "cf-deps.json")
ENV = (os.environ.get("BOMBOM_CURSEFORGE_ENV", "").strip()
       or os.path.join(RAIZ, ".backups", "curseforge.env"))

APLICAR = "--aplicar" in sys.argv

MAP = [("config", "config"), ("mods", "mods"),
       ("resourcepacks", "resourcepacks"), ("shaderpacks", "shaderpacks")]


def chave():
    if not os.path.exists(ENV):
        return None
    for l in io.open(ENV, encoding="utf-8"):
        if l.strip().startswith("CURSEFORGE_API_KEY="):
            return l.strip().split("=", 1)[1].strip().strip('"').strip("'")
    return None


def chave_nome(nome):
    # o disco nem sempre guarda o nome que a API publica: o Prism tira o "!" e
    # as vezes o hifen final. Compara-se sem pontuacao nenhuma.
    return re.sub(r"[^a-z0-9.]", "", nome.lower())


def sha1_ficheiro(caminho):
    h = hashlib.sha1()
    with io.open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def ficheiros(p):
    # pastas com ponto (mods\.index do Prism) sao metadados do launcher, nao
    # conteudo do pack: ficam de fora da contagem.
    s = set()
    for r, dirs, fs in os.walk(p):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for f in fs:
            s.add(os.path.relpath(os.path.join(r, f), p))
    return s


if not os.path.isdir(PACK):
    sys.exit("PARAGEM: pasta do pack ausente: " + PACK)
if not os.path.isdir(INST):
    sys.exit("PARAGEM: pasta da instancia ausente: %s\n"
             "Esta pasta e por maquina. Aponta BOMBOM_INSTANCE para a pasta "
             "minecraft da instancia, por exemplo:\n"
             "  BOMBOM_INSTANCE='E:\\Jogos\\OffPrism\\data\\instances\\"
             "bombom-0.0.3\\minecraft' python tools/sincronizar-instancia.py"
             % INST)

manifest = json.load(io.open(os.path.join(PACK, "manifest.json"), encoding="utf-8"))
print("pack: %s | manifest: %d ficheiros | instancia: %s" % (
    VERSAO, len(manifest["files"]), INST))
print("modo: %s" % ("aplicar" if APLICAR else "verificar"))

faltam_total = 0
copiados = 0
descarregados = 0

# ---------- pastas dos overrides ----------
for sub, destino in MAP:
    origem = os.path.join(PACK, "overrides", sub)
    alvo = os.path.join(INST, destino)
    if not os.path.isdir(origem):
        continue
    os.makedirs(alvo, exist_ok=True)
    a, b = ficheiros(origem), ficheiros(alvo)
    falta = sorted(a - b)
    sobra = len(b - a)
    # Existir nao chega: um ficheiro que existe nos dois lados mas com conteudo
    # diferente e uma alteracao que nunca chegou a instancia. Foi assim que uma
    # config do Advancement Portals ficou por aplicar e o verificador disse
    # "em sincronia" sem ser verdade.
    comuns = sorted(a & b)
    diferente = []
    reescritas = 0
    for f in comuns:
        o, d = os.path.join(origem, f), os.path.join(alvo, f)
        if sha1_ficheiro(o) == sha1_ficheiro(d):
            continue
        # Se a copia da instancia e mais recente do que a do pack, foi o jogo que
        # a escreveu por cima ao correr. Nao e uma alteracao por aplicar, e nao
        # conta como falta: senao a sincronia nunca fechava.
        if os.path.getmtime(d) > os.path.getmtime(o) + 2:
            reescritas += 1
            continue
        diferente.append(f)
    if reescritas:
        print("      (%d ficheiros reescritos pelo jogo, ignorados)" % reescritas)
    print("  %-14s pack=%-5d instancia=%-5d falta=%-3d difere=%-3d sobra=%d (sobra = gerado pelo jogo)" % (
        sub, len(a), len(b), len(falta), len(diferente), sobra))
    if falta:
        faltam_total += len(falta)
        for f in falta[:6]:
            print("      FALTA", f)
        if len(falta) > 6:
            print("      ... e mais %d" % (len(falta) - 6))
    if diferente:
        faltam_total += len(diferente)
        for f in diferente[:6]:
            print("      DIFERENTE", f)
        if len(diferente) > 6:
            print("      ... e mais %d" % (len(diferente) - 6))
    if APLICAR:
        for f in falta + diferente:
            d = os.path.join(alvo, f)
            os.makedirs(os.path.dirname(d), exist_ok=True)
            shutil.copy2(os.path.join(origem, f), d)
            copiados += 1

# ---------- options.txt ----------
op = os.path.join(PACK, "overrides", "options.txt")
if os.path.exists(op):
    if not os.path.exists(os.path.join(INST, "options.txt")):
        faltam_total += 1
        print("  options.txt    em falta na instancia")
        if APLICAR:
            shutil.copy2(op, os.path.join(INST, "options.txt"))
            copiados += 1

# ---------- jars e zips do manifest ----------
mods_norm = {chave_nome(n) for n in os.listdir(os.path.join(INST, "mods"))}
rp_norm = {chave_nome(n) for n in os.listdir(os.path.join(INST, "resourcepacks"))}
sp_norm = {chave_nome(n) for n in os.listdir(os.path.join(INST, "shaderpacks"))}
cache = json.load(io.open(CACHE, encoding="utf-8"))
ficha = {str(v["projectID"]): v for v in cache["items"].values()}
esperados = []
em_falta = []
for f in manifest["files"]:
    d = ficha.get(str(f["projectID"]))
    if not d:
        print("  AVISO: projectID %d sem ficha na cache" % f["projectID"])
        continue
    esperados.append(d["fileName"])
    fn = d["fileName"]
    if fn.lower().endswith(".zip"):
        existe = (chave_nome(fn) in rp_norm) or (chave_nome(fn) in sp_norm)
    else:
        existe = chave_nome(fn) in mods_norm
    if not existe:
        em_falta.append((f["projectID"], f["fileID"], fn))

print("  manifest       declarados=%d | em falta na instancia=%d" % (
    len(esperados), len(em_falta)))
faltam_total += len(em_falta)
for pid, fid, fn in em_falta:
    print("      FALTA", fn)

if APLICAR and em_falta:
    k = chave()
    if not k:
        sys.exit("PARAGEM: sem chave da API em %s, nao descarrego. Aponta "
                 "BOMBOM_CURSEFORGE_ENV para o ficheiro com "
                 "CURSEFORGE_API_KEY=..." % ENV)
    H = {"x-api-key": k, "Accept": "application/json", "User-Agent": "pi-agent/1.0"}
    for pid, fid, fn in em_falta:
        destino = os.path.join(INST, "mods" if not fn.lower().endswith(".zip") else "resourcepacks", fn)
        try:
            r = urllib.request.Request(
                "https://api.curseforge.com/v1/mods/%d/files/%d" % (pid, fid), headers=H)
            with urllib.request.urlopen(r, timeout=45) as fh:
                d = json.loads(fh.read().decode())["data"]
            url = d.get("downloadUrl") or (
                "https://www.curseforge.com/api/v1/mods/%d/files/%d/download" % (pid, fid))
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=180) as fh:
                b = fh.read()
            sha = {h["algo"]: h["value"] for h in d.get("hashes") or []}.get(1)
            if sha and hashlib.sha1(b).hexdigest() != sha:
                print("      SHA1 DIFERENTE, nao escrevo:", fn)
                continue
            io.open(destino, "wb").write(b)
            descarregados += 1
            print("      descarregado", fn)
        except Exception as e:
            print("      FALHA a descarregar %s: %s" % (fn, e))
        time.sleep(0.3)

print()

# Depois de aplicar, o veredicto tem de ser refeito: a contagem acima foi feita
# antes de copiar, e dizer "fora de sincronia" depois de corrigir seria mentira.
if APLICAR and faltam_total and (copiados or descarregados):
    resta = 0
    for sub, destino in MAP:
        origem = os.path.join(PACK, "overrides", sub)
        if os.path.isdir(origem):
            resta += len(ficheiros(origem) - ficheiros(os.path.join(INST, destino)))
    if os.path.exists(op) and not os.path.exists(os.path.join(INST, "options.txt")):
        resta += 1
    mods_norm = {chave_nome(n) for n in os.listdir(os.path.join(INST, "mods"))}
    rp_norm = {chave_nome(n) for n in os.listdir(os.path.join(INST, "resourcepacks"))}
    sp_norm = {chave_nome(n) for n in os.listdir(os.path.join(INST, "shaderpacks"))}
    for f in manifest["files"]:
        d = ficha.get(str(f["projectID"]))
        if not d:
            continue
        fn = d["fileName"]
        existe = (chave_nome(fn) in (rp_norm | sp_norm)) if fn.lower().endswith(".zip") \
            else (chave_nome(fn) in mods_norm)
        if not existe:
            resta += 1
    print("depois de aplicar: %d copiados, %d descarregados, faltam %d" % (
        copiados, descarregados, resta))
    faltam_total = resta

if faltam_total == 0:
    print("EM SINCRONIA: nada falta na instancia.")
else:
    print("FORA DE SINCRONIA: %d ficheiro(s) em falta." % faltam_total)
    if APLICAR:
        print("aplicado: %d copiados, %d descarregados" % (copiados, descarregados))
    else:
        print("corre outra vez com --aplicar para copiar e descarregar.")
