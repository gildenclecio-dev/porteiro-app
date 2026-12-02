import importlib.util, collections
spec = importlib.util.spec_from_file_location("q", __import__("os").path.join(__import__("os").path.dirname(__file__), "questoes_src.py")); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
# gabaritos oficiais (definitivos), X = anulada
gab = {
 'SEDUCE Petrolina 2026': "ACDEBAEBCD DECABEACBD BCADAEBCEA",
 'SEDUCE Petrolina 2025': "DEBCCBAEDA ACDAEDACEB ABCAEDCDBE",
 'SEDUCE Petrolina 2023': "CDCAEEBDDD DBEEAEACDC ADDBECBAAC",
 'Pref. Sobradinho/BA 2024': "AECADAEBAD BCDEDACADB ADBCABDECE",
 'Pref. Lagoa Grande/PE 2025': "AXBDBCEDAE CABDEAECCD BAEEBDDCBC",
 'Pref. Andorinha/BA 2026': "ECBDACEBAD DBCBBCACAE AECBADDCEB",
}
bad=0
for x in m.Q:
    g = gab[x['org']].replace(' ','')[x['n']-1]
    if g != x['resp']: print("DIVERGE", x['id'], x['resp'], g); bad+=1
print("divergencias:", bad, "| total:", len(m.Q), dict(collections.Counter(x['org'] for x in m.Q)), dict(collections.Counter(x['disc'] for x in m.Q)))
