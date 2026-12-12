# Corrige nome e versao do manifest.json do export do CurseForge.
# Guarda uma copia datada antes, e confirma que mais nada mudou.
#
# Historicamente aponta ao export de base bombom-0.0.1/, que o git ignora. A
# raiz do projeto sai da localizacao deste ficheiro.
import json, shutil, sys, os, hashlib

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MP = os.path.join(RAIZ, "bombom-0.0.1", "manifest.json")
BK = os.path.join(RAIZ, ".backups", "manifest.json.bak-2026-12-06")

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]

if not os.path.exists(MP):
    sys.exit("PARAGEM: nao existe %s. Este script corrige o export de base "
             "bombom-0.0.1/, que nao vai no git; numa copia nova do repo nao ha "
             "nada para corrigir." % MP)
if not os.path.exists(BK):
    shutil.copy2(MP, BK)
print("backup:", BK, sha(BK))

antes = json.load(open(MP, encoding="utf-8"))
print("antes : name=%r version=%r author=%r" % (antes.get("name"), antes.get("version"), antes.get("author")))

d = json.loads(json.dumps(antes))
d["name"] = "ModpackBombom"
d["version"] = "0.0.1"

with open(MP, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, indent=2, ensure_ascii=False)
    f.write("\n")

depois = json.load(open(MP, encoding="utf-8"))
print("depois: name=%r version=%r author=%r" % (depois.get("name"), depois.get("version"), depois.get("author")))

# Diff de conteudo: tudo o que nao seja name/version tem de ser igual.
difs = [k for k in set(antes) | set(depois) if antes.get(k) != depois.get(k)]
print("chaves alteradas:", sorted(difs))
if sorted(difs) != ["name", "version"]:
    print("FALHA: mudou mais do que name/version")
    sys.exit(1)
print("files no manifest:", len(depois["files"]), "| minecraft:", depois["minecraft"]["version"], depois["minecraft"]["modLoaders"][0]["id"])
print("sha novo:", sha(MP))
