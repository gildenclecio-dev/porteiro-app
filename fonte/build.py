# Gera o app a partir das fontes.
#   python3 fonte/build.py
# Saídas:
#   app.html                    -> versão publicada; os celulares baixam daqui (raw.githubusercontent.com)
#   android/assets/index.html   -> cópia que vai dentro do APK (usada na 1ª abertura ou sem internet)
import json, os, sys, importlib.util

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTE = os.path.join(RAIZ, "fonte")

spec = importlib.util.spec_from_file_location("questoes_src", os.path.join(FONTE, "questoes_src.py"))
q = importlib.util.module_from_spec(spec); spec.loader.exec_module(q)
Q = q.Q
ids = [x["id"] for x in Q]
assert len(ids) == len(set(ids)), "ids repetidos"

spec = importlib.util.spec_from_file_location("licoes_src", os.path.join(FONTE, "licoes_src.py"))
li = importlib.util.module_from_spec(spec); spec.loader.exec_module(li)
LIC, DES = li.L, li.DESENHOS

# complementos: descrição das imagens, desenhos e explicação falada (tom de professor)
spec = importlib.util.spec_from_file_location("questoes_extra", os.path.join(FONTE, "questoes_extra.py"))
qe = importlib.util.module_from_spec(spec); spec.loader.exec_module(qe)
for tab in (qe.TEXTO, qe.IMG, qe.EXP):
    for k in tab: assert k in ids, ("id desconhecido em questoes_extra", k)
novas = 0
for x in Q:
    if x["id"] in qe.TEXTO: x["texto"] = qe.TEXTO[x["id"]]
    if x["id"] in qe.IMG:
        assert qe.IMG[x["id"]] in DES, x["id"]; x["img"] = qe.IMG[x["id"]]
    if x["id"] in qe.EXP: x["exp"] = qe.EXP[x["id"]].strip(); novas += 1
    assert len(x["alts"]) == 5, x["id"]
    assert x["resp"] in "ABCDE", x["id"]
    e = x["exp"]
    if x["id"] in qe.EXP:   # formato novo: a letra certa só aparece no fim
        assert ("letra " + x["resp"]) in e[-90:], ("a explicação deve terminar dizendo a letra", x["id"])
        assert not e.startswith("Resposta"), x["id"]
    else:
        assert e.startswith("Resposta: letra " + x["resp"]), x["id"]
lids = [x["id"] for x in LIC]
assert len(lids) == len(set(lids)), "ids de lição repetidos"
for x in LIC:
    assert x["disc"] in ("Português", "Matemática", "Conhecimentos Específicos"), x["id"]
    for c in x["cartoes"]:
        assert "svg" not in c or c["svg"] in DES, (x["id"], c.get("svg"))
        assert c.get("fala"), ("cartão sem fala", x["id"], c["t"])

# ---- áudio: frases (legenda) e voz do Google gravada (tts/gerar.py grava audio/<ah>.mp3) ----
import hashlib
sys.path.insert(0, FONTE)
from fala import pronuncia, frases
VOZ = open(os.path.join(FONTE, "voz.txt"), encoding="utf-8").read().strip()
idx_path = os.path.join(RAIZ, "audio", "indice.json")
INDICE = json.load(open(idx_path, encoding="utf-8")) if os.path.exists(idx_path) else {}
ROTEIRO, com_audio = [], 0
def prepara(texto):
    """Devolve (fim de cada frase no texto, hash do áudio, tempos de início de cada frase ou None)."""
    global com_audio
    fs = frases(texto)
    fr, pos = [], 0
    for f in fs:
        pos = texto.index(f, pos) + len(f); fr.append(pos)
    faladas = [pronuncia(f) for f in fs]
    ah = hashlib.sha1((VOZ + "|" + "\n".join(faladas)).encode("utf-8")).hexdigest()[:16]
    ROTEIRO.append({"ah": ah, "frases": faladas})
    tp = INDICE.get(ah)
    if tp: com_audio += 1
    return fr, ah, (tp if tp and len(tp) == len(fs) else None)
for x in Q:
    x["fr"], x["ah"], tp = prepara(x["exp"])
    if tp: x["tp"] = tp
for l in LIC:
    for c in l["cartoes"]:
        c["fr"], c["ah"], tp = prepara(c["fala"])
        if tp: c["tp"] = tp
# falas curtas: contagem ao abrir o app e o alarme da véspera (o alarme vai como som dentro do APK)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import avisos
AV = {}
for n, t in avisos.CONTAGEM.items():
    fr_, ah_, tp_ = prepara(t)
    AV[n] = {"t": t, "fr": fr_, "ah": ah_}
    if tp_: AV[n]["tp"] = tp_
ALARME_AH = prepara(avisos.ALARME)[1]
open(os.path.join(RAIZ, "tts", "alarme_ah.txt"), "w").write(ALARME_AH + "\n")
vistos = set(); ROTEIRO = [r for r in ROTEIRO if not (r["ah"] in vistos or vistos.add(r["ah"]))]
os.makedirs(os.path.join(RAIZ, "tts"), exist_ok=True)
json.dump({"voz": VOZ, "itens": ROTEIRO}, open(os.path.join(RAIZ, "tts", "roteiro.json"), "w", encoding="utf-8"),
          ensure_ascii=False)

def js(v): return json.dumps(v, ensure_ascii=False).replace("</", "<\\/")

versao = open(os.path.join(FONTE, "versao.txt"), encoding="utf-8").read().strip()
html = open(os.path.join(FONTE, "index.html"), encoding="utf-8").read()
bloco = ("<script>\nvar QUESTOES = " + js(Q) + ";\nvar LICOES = " + js(LIC) +
         ";\nvar DESENHOS = " + js(DES) + ";\nvar AVISOS = " + js(AV) + ";\n</script>")
html = html.replace("{{VERSAO}}", versao).replace("<!--QUESTOES-->", bloco, 1)
assert "<!--PORTEIRO-APP-->" in html and html.rstrip().endswith("<!--FIM-APP-->")

with open(os.path.join(RAIZ, "app.html"), "w", encoding="utf-8") as f: f.write(html)
os.makedirs(os.path.join(RAIZ, "android", "assets"), exist_ok=True)
with open(os.path.join(RAIZ, "android", "assets", "index.html"), "w", encoding="utf-8") as f: f.write(html)
print(f"app.html gerado: versão {versao}, {len(Q)} questões ({novas} com explicação nova), {len(LIC)} lições, "
      f"{com_audio}/{len(ROTEIRO)} textos com voz gravada ({VOZ}), {len(html)//1024} KB")
