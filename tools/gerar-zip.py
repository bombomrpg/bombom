# Gera o zip do pack para importar no launcher, na raiz do projeto, e apaga o
# zip da versao anterior. Um zip so, sempre o mais recente.
#
# O formato que o CurseForge espera: manifest.json na raiz do zip, e a pasta
# overrides ao lado. Nao se mete a pasta do pack por dentro.
#
# A raiz do projeto e a pasta acima de tools\, seja qual for a maquina: o script
# nao depende de um caminho absoluto.
import io, json, os, sys, time, zipfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Versao a empacotar. Aceita argumento: python tools/gerar-zip.py 0.0.2
VERSAO = sys.argv[1] if len(sys.argv) > 1 else "0.0.3"

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

origem = os.path.join(RAIZ, "pack")
manifesto = os.path.join(origem, "manifest.json")
if not os.path.exists(manifesto):
    sys.exit("PARAGEM: nao existe %s" % manifesto)

m = json.load(io.open(manifesto, encoding="utf-8"))
if m.get("version") != VERSAO:
    sys.exit("PARAGEM: o manifest diz %r e a pasta diz %r"
             % (m.get("version"), VERSAO))

alvo = os.path.join(RAIZ, "bombom-%s.zip" % VERSAO)
temporario = alvo + ".a-fazer"

ficheiros = 0
with zipfile.ZipFile(temporario, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    z.write(manifesto, "manifest.json")
    for pasta, _, nomes in os.walk(os.path.join(origem, "overrides")):
        for n in sorted(nomes):
            cheio = os.path.join(pasta, n)
            rel = os.path.relpath(cheio, origem).replace(os.sep, "/")
            z.write(cheio, rel)
            ficheiros += 1

# reler e confirmar antes de substituir
with zipfile.ZipFile(temporario) as z:
    mau = z.testzip()
    if mau is not None:
        sys.exit("PARAGEM: zip corrompido em %s" % mau)
    nomes = z.namelist()
    if "manifest.json" not in nomes:
        sys.exit("PARAGEM: o zip nao tem manifest.json na raiz")
    if any(n.startswith("pack/") for n in nomes):
        sys.exit("PARAGEM: o zip tem a pasta do pack por dentro")

antigo_tamanho = os.path.getsize(alvo) if os.path.exists(alvo) else 0
# O Windows, ou o antivirus, segura o ficheiro recem-escrito durante alguns
# segundos. Insistir com espera resolve; desistir em silencio nao.
for tentativa in range(1, 13):
    try:
        os.replace(temporario, alvo)
        break
    except PermissionError:
        if tentativa == 12:
            sys.exit("PARAGEM: o zip esta bloqueado por outro processo. Fecha-o e "
                     "corre outra vez. O ficheiro novo ficou em %s" % temporario)
        print("  zip bloqueado, espero 5s (tentativa %d)" % tentativa)
        time.sleep(5)
novo_tamanho = os.path.getsize(alvo)

print("zip escrito: %s" % alvo)
print("  %.1f KB | %d ficheiros em overrides mais o manifest"
      % (novo_tamanho / 1024.0, ficheiros))
if antigo_tamanho:
    print("  substituiu um zip de %.1f KB" % (antigo_tamanho / 1024.0))

# apagar os zips das outras versoes
apagados = []
for fn in sorted(os.listdir(RAIZ)):
    if not fn.lower().endswith(".zip"):
        continue
    if fn == os.path.basename(alvo):
        continue
    os.remove(os.path.join(RAIZ, fn))
    apagados.append(fn)
print("zips antigos apagados: %s" % (", ".join(apagados) if apagados else "nenhum"))
print("zips na raiz agora: %s"
      % ", ".join(sorted(f for f in os.listdir(RAIZ) if f.lower().endswith(".zip"))))
