# -*- coding: utf-8 -*-
# Texto falado: prepara o texto para a voz (Google ou a do celular) sem mudar o que aparece na legenda.
# As mesmas regras existem em JavaScript no index.html (função pronuncia) para a voz do celular.
import re
SIGLAS = {"SAMU": "Samu", "FACAPE": "Facape", "EPI": "é pê í", "EPC": "é pê cê", "MMC": "eme eme cê",
          "MDC": "eme dê cê", "IBGE": "í bê gê é", "SUS": "sus", "CNH": "cê ene agá", "CIPA": "Cipa"}
def pronuncia(t):
    t = t.replace("→", ", ").replace("%", " por cento").replace("º", "º")
    t = re.sub(r"(\d)\.(\d{3})\b", r"\1\2", t)            # 1.280 -> 1280 (a voz lê como número)
    for k, v in SIGLAS.items():
        t = re.sub(r"\b" + k + r"\b", v, t)
    t = re.sub(r"\bB\b", "bê", t)                           # a letra B sozinha a voz lê como palavra
    return re.sub(r"\s+", " ", t).strip()
def frases(t):
    """Divide em frases (uma legenda por frase). Junta frases muito curtas com a seguinte."""
    partes = [p.strip() for p in re.findall(r"[^.!?…]+[.!?…]*", t) if p.strip()]
    out = []
    for p in partes:
        if out and len(out[-1]) < 28:
            out[-1] = out[-1] + " " + p
        else:
            out.append(p)
    return out
