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
for x in Q:
    assert len(x["alts"]) == 5, x["id"]
    assert x["resp"] in "ABCDE", x["id"]
    assert x["exp"].startswith("Resposta: letra " + x["resp"]), x["id"]

versao = open(os.path.join(FONTE, "versao.txt"), encoding="utf-8").read().strip()
html = open(os.path.join(FONTE, "index.html"), encoding="utf-8").read()
dados = json.dumps(Q, ensure_ascii=False).replace("</", "<\\/")
html = html.replace("{{VERSAO}}", versao).replace("<!--QUESTOES-->", "<script>\nvar QUESTOES = " + dados + ";\n</script>", 1)
assert "<!--PORTEIRO-APP-->" in html and html.rstrip().endswith("<!--FIM-APP-->")

with open(os.path.join(RAIZ, "app.html"), "w", encoding="utf-8") as f: f.write(html)
os.makedirs(os.path.join(RAIZ, "android", "assets"), exist_ok=True)
with open(os.path.join(RAIZ, "android", "assets", "index.html"), "w", encoding="utf-8") as f: f.write(html)
print(f"app.html gerado: versão {versao}, {len(Q)} questões, {len(html)//1024} KB")
