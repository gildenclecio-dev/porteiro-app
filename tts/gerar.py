# Grava a voz do Google (Chirp 3 HD) para todos os textos falados do app.
# Roda no Cloud Shell (a rede do ambiente do Claude não chega no Google):
#   curl -sL https://raw.githubusercontent.com/gildenclecio-dev/porteiro-app/main/tts/g.sh | bash
# Lê tts/roteiro.json (gerado pelo build), pula o que já está em audio/indice.json,
# grava cada frase (WAV 24 kHz), junta com uma pausa curta, converte para MP3 e anota
# o início de cada frase (para a legenda). Saída: ~/audios.zip (audio/<ah>.mp3 + audio/novos.json).
import json, base64, subprocess, urllib.request, os, sys, io, wave, zipfile, time, concurrent.futures as cf
import lameenc
PROJ = sys.argv[1] if len(sys.argv) > 1 else "eduminicertificados"
LIMITE = int(sys.argv[2]) if len(sys.argv) > 2 else 0          # 0 = tudo
RAW = "https://raw.githubusercontent.com/gildenclecio-dev/porteiro-app/main/"
def baixa(c):
    return json.load(urllib.request.urlopen(RAW + c + "?t=" + str(int(time.time()))))
rot = baixa("tts/roteiro.json")
try: feitos = baixa("audio/indice.json")
except Exception: feitos = {}
VOZ = rot["voz"]
itens = [i for i in rot["itens"] if i["ah"] not in feitos]
if LIMITE: itens = itens[:LIMITE]
total_chars = sum(len(f) for i in itens for f in i["frases"])
print(f"voz {VOZ} | {len(itens)} textos para gravar ({total_chars} caracteres) | já prontos: {len(feitos)}", flush=True)
tok = [subprocess.check_output(["gcloud", "auth", "print-access-token"]).decode().strip(), time.time()]
def token():
    if time.time() - tok[1] > 1500:
        tok[0] = subprocess.check_output(["gcloud", "auth", "print-access-token"]).decode().strip(); tok[1] = time.time()
    return tok[0]
def sintetiza(texto):
    corpo = {"input": {"text": texto}, "voice": {"languageCode": "pt-BR", "name": VOZ},
             "audioConfig": {"audioEncoding": "LINEAR16", "sampleRateHertz": 24000}}
    for tentativa in range(5):
        try:
            req = urllib.request.Request("https://texttospeech.googleapis.com/v1/text:synthesize",
                data=json.dumps(corpo).encode(), headers={"Authorization": "Bearer " + token(),
                "x-goog-user-project": PROJ, "Content-Type": "application/json; charset=utf-8"})
            wav = base64.b64decode(json.load(urllib.request.urlopen(req, timeout=60))["audioContent"])
            with wave.open(io.BytesIO(wav)) as w:
                return w.readframes(w.getnframes())          # PCM 16 bits mono 24 kHz
        except Exception as e:
            print("  tentando de novo:", str(e)[:120], flush=True); time.sleep(2 + 3 * tentativa)
    raise RuntimeError("falhou: " + texto[:60])
PAUSA = b"\x00\x00" * int(24000 * 0.28)
def grava(item):
    pcm, tempos = b"", []
    for f in item["frases"]:
        tempos.append(round(len(pcm) / 48000, 2))
        pcm += sintetiza(f) + PAUSA
    enc = lameenc.Encoder(); enc.set_bit_rate(48); enc.set_in_sample_rate(24000); enc.set_channels(1); enc.set_quality(2)
    mp3 = enc.encode(pcm) + enc.flush()
    return item["ah"], mp3, tempos
novos = {}
os.makedirs("audio", exist_ok=True)
with cf.ThreadPoolExecutor(6) as ex:
    for n, (ah, mp3, tempos) in enumerate(ex.map(grava, itens), 1):
        open("audio/" + ah + ".mp3", "wb").write(mp3); novos[ah] = tempos
        if n % 20 == 0 or n == len(itens): print(f"  {n}/{len(itens)} prontos", flush=True)
json.dump({"voz": VOZ, "tempos": novos}, open("audio/novos.json", "w"))
with zipfile.ZipFile("audios.zip", "w", zipfile.ZIP_STORED) as z:
    for ah in novos: z.write("audio/" + ah + ".mp3")
    z.write("audio/novos.json")
print("PRONTO", len(novos), "áudios em ~/audios.zip", flush=True)
