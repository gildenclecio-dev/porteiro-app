# Falas curtas fora das lições e questões (gravadas com a mesma voz do Google).
# CONTAGEM: dita ao abrir o app, conforme quantos dias faltam para a prova (domingo, 20/12/2026).
# ALARME: toca no sábado, 19/12, às 19h, depois do "pi pi pi" (vai dentro do APK em android/res/raw/alarme.mp3).
DATA_FALADA = "domingo, dia 20 de dezembro"


def contagem(n):
    if n == 0:
        return "Hoje é o dia da prova! Respira fundo, confia no que você estudou, e boa prova!"
    if n == 1:
        return f"Falta só 1 dia! A prova é amanhã, {DATA_FALADA}. Hoje é dia de revisar com calma e dormir cedo."
    return f"Faltam {n} dias para a prova. A prova é no {DATA_FALADA}. Bora estudar!"


CONTAGEM = {n: contagem(n) for n in range(0, 41)}

ALARME = ("Atenção! A prova é amanhã, " + DATA_FALADA + ". Os portões abrem às 8 e fecham às 9 horas da manhã. "
          "Confira o local no cartão de inscrição, separe o documento com foto e durma cedo. Boa sorte!")
