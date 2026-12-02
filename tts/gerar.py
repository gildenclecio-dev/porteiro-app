# Grava a voz do Google (Chirp 3 HD) para todos os textos falados do app.
# Roda no Cloud Shell (a rede do ambiente do Claude não chega no Google):
#   curl -sL https://raw.githubusercontent.com/gildenclecio-dev/porteiro-app/main/tts/g.sh | bash
# Lê tts/roteiro.json (gerado pelo build), pula o que já está em audio/indice.json,
# grava o texto inteiro (WAV 24 kHz), acha o início de cada frase pelas pausas (para a legenda)
# e converte para MP3. Saída: ~/audios.zip (audio/<ah>.mp3 + audio/novos.json).
import json, base64, subprocess, urllib.request, os, sys, io, wave, zipfile, time, concurrent.futures as cf
import lameenc, urllib.error
AVISOU = [0]
FIOS = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3].strip() else 2   # pedidos ao mesmo tempo
PROJ = sys.argv[1] if len(sys.argv) > 1 else "eduminicertificados"
LIMITE = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].strip() else 0          # 0 = tudo
REF = sys.argv[4] if len(sys.argv) > 4 and sys.argv[4].strip() else "main"   # commit exato (o CDN do raw demora a atualizar a main)
RAW = "https://raw.githubusercontent.com/gildenclecio-dev/porteiro-app/" + REF + "/"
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
    for tentativa in range(10):
        try:
            req = urllib.request.Request("https://texttospeech.googleapis.com/v1/text:synthesize",
                data=json.dumps(corpo).encode(), headers={"Authorization": "Bearer " + token(),
                "x-goog-user-project": PROJ, "Content-Type": "application/json; charset=utf-8"})
            wav = base64.b64decode(json.load(urllib.request.urlopen(req, timeout=150))["audioContent"])
            with wave.open(io.BytesIO(wav)) as w:
                return w.readframes(w.getnframes())          # PCM 16 bits mono 24 kHz
        except urllib.error.HTTPError as e:
            corpo_erro = e.read().decode("utf-8", "replace")
            if e.code == 401: tok[1] = 0          # chave de acesso venceu: pega outra na próxima tentativa
            if not AVISOU[0]:
                AVISOU[0] = 1; print("  Google respondeu", e.code, corpo_erro[:400].replace("\n", " "), flush=True)
            espera = min(90, 20 * (tentativa + 1)) if e.code == 429 else 3 + 3 * tentativa
            print(f"  {e.code}: esperando {espera}s e tentando de novo", flush=True); time.sleep(espera)
        except Exception as e:
            print("  tentando de novo:", str(e)[:120], flush=True); time.sleep(5 + 5 * tentativa)
    raise RuntimeError("falhou: " + texto[:60])
import array
def tempos(pcm, frases):
    """Início de cada frase: procura, perto do ponto esperado (pela proporção de letras), a pausa da voz."""
    a = array.array("h"); a.frombytes(pcm)
    q = 480                                   # quadros de 20 ms (24 kHz)
    n = len(a) // q
    mudo = [max(a[i*q:(i+1)*q]) < 700 and -min(a[i*q:(i+1)*q]) < 700 for i in range(n)]
    pausas, i = [], 0
    while i < n:
        if mudo[i]:
            j = i
            while j < n and mudo[j]: j += 1
            if (j - i) * 0.02 >= 0.14: pausas.append(j * 0.02)     # fim da pausa = começo da fala seguinte
            i = j
        else:
            i += 1
    dur = len(a) / 24000.0
    tot = float(sum(len(f) for f in frases)) or 1.0
    ini, acc, ant = [0.0], 0, 0.0
    for k in range(len(frases) - 1):
        acc += len(frases[k])
        esperado = dur * acc / tot
        cands = [p for p in pausas if p > ant + 0.4]
        melhor = min(cands, key=lambda p: abs(p - esperado)) if cands else None
        t = melhor - 0.05 if melhor is not None and abs(melhor - esperado) < 3.0 else esperado
        ant = t; ini.append(round(max(t, 0.0), 2))
    return ini
def grava(item):
    # o texto inteiro de uma vez (entonação natural, como na amostra aprovada)
    try: pcm = sintetiza(" ".join(item["frases"]))
    except Exception as e:
        print("  FALHOU", item["ah"], str(e)[:100], flush=True); return item["ah"], None, None
    pcm += b"\x00\x00" * int(24000 * 0.3)
    tp = tempos(pcm, item["frases"])
    enc = lameenc.Encoder(); enc.set_bit_rate(48); enc.set_in_sample_rate(24000); enc.set_channels(1); enc.set_quality(2)
    mp3 = enc.encode(pcm) + enc.flush()
    return item["ah"], mp3, tp
os.makedirs("audio", exist_ok=True)
# retoma: o que já foi gravado nesta máquina (audio/novos.json + mp3) não é gravado de novo
try: novos = json.load(open("audio/novos.json"))["tempos"]
except Exception: novos = {}
novos = {ah: t for ah, t in novos.items() if os.path.exists("audio/" + ah + ".mp3")}
itens = [i for i in itens if i["ah"] not in novos]
print(f"retomando: {len(novos)} já gravados aqui, faltam {len(itens)}", flush=True)
falhas = 0
with cf.ThreadPoolExecutor(FIOS) as ex:
    for n, (ah, mp3, inicios) in enumerate(ex.map(grava, itens), 1):
        if mp3 is None: falhas += 1; continue
        open("audio/" + ah + ".mp3", "wb").write(mp3); novos[ah] = inicios
        json.dump({"voz": VOZ, "tempos": novos}, open("audio/novos.json", "w"))
        if n % 10 == 0 or n == len(itens): print(f"  {n}/{len(itens)} prontos ({time.strftime('%H:%M')})", flush=True)
if falhas: print("ATENÇÃO:", falhas, "textos falharam; rode de novo para tentar só esses", flush=True)
with zipfile.ZipFile("audios.zip", "w", zipfile.ZIP_STORED) as z:
    for ah in novos: z.write("audio/" + ah + ".mp3")
    z.write("audio/novos.json")
print("PRONTO", len(novos), "áudios em ~/audios.zip", flush=True)
