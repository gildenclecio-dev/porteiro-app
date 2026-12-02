# Gera amostras de voz (Google Cloud Text-to-Speech, vozes Chirp 3 HD) para o Gil escolher.
# Uso no Cloud Shell:  curl -sL <raw>/tts/amostra.py | python3 - eduminicertificados
import json, base64, subprocess, urllib.request, os, sys
PROJ = sys.argv[1] if len(sys.argv) > 1 else "eduminicertificados"
RAW = "https://raw.githubusercontent.com/gildenclecio-dev/porteiro-app/main/tts/"
tok = subprocess.check_output(["gcloud", "auth", "print-access-token"]).decode().strip()
H = {"Authorization": "Bearer " + tok, "x-goog-user-project": PROJ, "Content-Type": "application/json; charset=utf-8"}
def api(caminho, corpo=None):
    req = urllib.request.Request("https://texttospeech.googleapis.com/v1/" + caminho,
                                 data=json.dumps(corpo).encode() if corpo else None, headers=H)
    return json.load(urllib.request.urlopen(req))
vozes = sorted(v["name"] for v in api("voices?languageCode=pt-BR")["voices"] if "Chirp3-HD" in v["name"])
print(len(vozes), "vozes Chirp 3 HD em pt-BR:", ", ".join(n.split("-")[-1] for n in vozes))
cfg = json.load(urllib.request.urlopen(RAW + "amostra.json"))
os.makedirs("amostras", exist_ok=True)
for nome in cfg["vozes"]:
    v = "pt-BR-Chirp3-HD-" + nome
    if v not in vozes:
        print("nao existe:", v); continue
    audio = b""
    for t in cfg["textos"]:
        r = api("text:synthesize", {"input": {"text": t}, "voice": {"languageCode": "pt-BR", "name": v},
                                    "audioConfig": {"audioEncoding": "MP3"}})
        audio += base64.b64decode(r["audioContent"])
    open("amostras/voz_" + nome + ".mp3", "wb").write(audio)
    print("ok", nome, len(audio) // 1024, "KB")
print("PRONTO")
