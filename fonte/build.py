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

def js(v): return json.dumps(v, ensure_ascii=False).replace("</", "<\\/")

versao = open(os.path.join(FONTE, "versao.txt"), encoding="utf-8").read().strip()
html = open(os.path.join(FONTE, "index.html"), encoding="utf-8").read()
bloco = ("<script>\nvar QUESTOES = " + js(Q) + ";\nvar LICOES = " + js(LIC) +
         ";\nvar DESENHOS = " + js(DES) + ";\n</script>")
html = html.replace("{{VERSAO}}", versao).replace("<!--QUESTOES-->", bloco, 1)
assert "<!--PORTEIRO-APP-->" in html and html.rstrip().endswith("<!--FIM-APP-->")

with open(os.path.join(RAIZ, "app.html"), "w", encoding="utf-8") as f: f.write(html)
os.makedirs(os.path.join(RAIZ, "android", "assets"), exist_ok=True)
with open(os.path.join(RAIZ, "android", "assets", "index.html"), "w", encoding="utf-8") as f: f.write(html)
print(f"app.html gerado: versão {versao}, {len(Q)} questões ({novas} com explicação nova), {len(LIC)} lições, {len(html)//1024} KB")
