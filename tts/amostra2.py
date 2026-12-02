# Compara a voz Chirp 3 HD com a Gemini-TTS (mesma voz, com instrução de estilo).
import json, base64, subprocess, urllib.request, os, sys, time
PROJ = sys.argv[1] if len(sys.argv) > 1 else "eduminicertificados"
RAW = "https://raw.githubusercontent.com/gildenclecio-dev/porteiro-app/main/tts/"
tok = subprocess.check_output(["gcloud", "auth", "print-access-token"]).decode().strip()
H = {"Authorization": "Bearer " + tok, "x-goog-user-project": PROJ, "Content-Type": "application/json; charset=utf-8"}
cfg = json.load(urllib.request.urlopen(RAW + "amostra2.json?t=" + str(int(time.time()))))
os.makedirs("amostras2", exist_ok=True)
for v in cfg["versoes"]:
    audio = b""
    try:
        for t in cfg["textos"]:
            entrada = {"text": t}
            if v.get("estilo"): entrada["prompt"] = cfg["estilo"]
            corpo = {"input": entrada, "voice": v["voz"], "audioConfig": {"audioEncoding": "MP3"}}
            req = urllib.request.Request("https://texttospeech.googleapis.com/v1/text:synthesize",
                                         data=json.dumps(corpo).encode(), headers=H)
            audio += base64.b64decode(json.load(urllib.request.urlopen(req, timeout=120))["audioContent"])
        open("amostras2/" + v["arquivo"] + ".mp3", "wb").write(audio)
        print("ok", v["arquivo"], len(audio) // 1024, "KB", flush=True)
    except urllib.error.HTTPError as e:
        print("ERRO", v["arquivo"], e.code, e.read().decode()[:300], flush=True)
print("PRONTO")
