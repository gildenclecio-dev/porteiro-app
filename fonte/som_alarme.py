# Monta android/res/raw/alarme.mp3 = "pi pi pi ... pi pi pi" + a voz gravada de avisos.ALARME.
# Rodar depois do build (que grava tts/alarme_ah.txt) e de baixar o mp3 dessa fala para audio/.
# O som vai dentro do APK: mudou o texto do alarme = regravar a fala, rodar isto e gerar APK novo.
import math, os, struct, subprocess, sys, tempfile, wave

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 24000


def tom(freq, dur, vol=0.55):
    n, fade = int(SR * dur), int(SR * 0.006)
    return [vol * min(1, i / fade, (n - i) / fade) *
            (math.sin(2 * math.pi * freq * i / SR) + 0.25 * math.sin(4 * math.pi * freq * i / SR)) for i in range(n)]


def sil(d):
    return [0.0] * int(SR * d)


bips = []
for _ in range(2):                          # dois grupos de 3 bipes
    for _ in range(3):
        bips += tom(2000, 0.13) + sil(0.09)
    bips += sil(0.35)

ah = open(os.path.join(RAIZ, "tts", "alarme_ah.txt")).read().strip()
voz = os.path.join(RAIZ, "audio", ah + ".mp3")
if not os.path.exists(voz):
    sys.exit("falta a gravação da fala do alarme: audio/" + ah + ".mp3 (grave no Cloud Shell)")
tmp = tempfile.mkdtemp()
w = wave.open(os.path.join(tmp, "bips.wav"), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, x)) * 32000)) for x in bips)); w.close()
saida = os.path.join(RAIZ, "android", "res", "raw", "alarme.mp3")
os.makedirs(os.path.dirname(saida), exist_ok=True)
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", os.path.join(tmp, "bips.wav"), "-i", voz,
                "-filter_complex", "[1:a]aresample=24000,volume=1.6[v];[0:a][v]concat=n=2:v=0:a=1[s]", "-map", "[s]",
                "-ac", "1", "-ar", "24000", "-b:a", "64k", saida], check=True)
print("ok:", saida)
