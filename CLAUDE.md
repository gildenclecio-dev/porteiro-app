# porteiro-app

App Android "Prova Portaria" (nome na tela do celular; ícone = foto do Gil com quepe e farda, fundo amarelo,
ícone adaptável em `android/res/mipmap-*` + `mipmap-anydpi-v26`) de questões para o cargo de Agente de Portaria/Porteiro (provas da banca FACAPE),
do Gil. O APK instalado no celular é só uma "casca" (WebView) que se atualiza sozinha a partir deste repositório.

## Como a atualização funciona
- O celular abre a última versão guardada (instantâneo, funciona sem internet) e, em segundo plano,
  baixa `app.html` de `https://raw.githubusercontent.com/gildenclecio-dev/porteiro-app/main/app.html`.
  A versão nova vale na PRÓXIMA vez que o app for aberto. O CDN do raw pode levar ~5 min para servir a versão nova.
- O app só aceita o arquivo se tiver `<!--PORTEIRO-APP-->` e `<!--FIM-APP-->` (não remova esses marcadores).
- O histórico (acertos, erros, último resultado por questão) fica no celular (SharedPreferences, chave `s`)
  e NÃO é apagado por atualizações. Mantenha o formato `{ac:{disciplina:n}, er:{...}, ult:{id:"c"|"e"}, lic:{idLicao:1}, pos:{disciplina:"idLicao:n"|"fim"}, vel, vozTipo:"google"|"celular", vozCel, testeAlarme}`
  ou faça migração compatível; os `id` das questões e das lições não devem mudar. "Zerar" apaga só ac/er/ult.
- Tudo de tela, funções e questões muda só com push em `main`. APK novo só para recurso nativo novo
  (permissão Android, notificação, câmera etc.).

## Estrutura
- `fonte/index.html` – o app (HTML/CSS/JS em um arquivo). Placeholders: `{{VERSAO}}`, `<!--QUESTOES-->`
  (o build injeta `QUESTOES`, `LICOES` e `DESENHOS`). Telas: início (só título e 2 botões; info mais abaixo), sobre,
  questões, questão (botão "Pular" com confirmação no mesmo lugar do "Próxima"; "Ouvir" antes de responder),
  estudar (só os nomes das matérias), lição (cartões em sequência; continua de onde parou; no fim recomeça).
  Datas e dados do edital (078/2026) ficam no próprio index.html (`PROVA`, tela "Sobre").
  Foco do estudo = Conhecimentos Específicos (peso 5, metade da nota): aviso de alerta vermelho piscando no início (`.foco-ce`, abre o estudo dela),
  listas na ordem `ORDEM` (Específicos primeiro, com destaque `FOCO`) e, no "Sobre", resolver a prova começando por ela.
  Regras do edital conferidas no Diário Oficial de Petrolina: itens 8.9 (menos de 50 pontos elimina) e 8.10 (zerar disciplina
  elimina); desempate mudou na Retificação 01 (Edital 082/2026, 01/12/2026): mais velho primeiro, depois O.D. das disciplinas.
- Ao abrir: aviso vermelho piscando "Faltam N dias para a prova" (`avisoAbertura()`), a voz fala `AVISOS[n]`
  (textos em `fonte/avisos.py`, gravados como as outras falas) e o aviso some quando a voz termina.
- Alarme da véspera (casca 4.2): o JS chama `Android.alarme("prova", sábado 19/12 19h, título, texto)` a cada abertura;
  `Alarme.smali` (BroadcastReceiver) agenda com `setAlarmClock`, reagenda depois de reiniciar o celular (BOOT_COMPLETED)
  e, na hora, mostra notificação no canal `alarme_prova` com som `res/raw/alarme.mp3` ("pi pi pi" + voz de `avisos.ALARME`,
  montado por `fonte/som_alarme.py`), repetindo até abrir (FLAG_INSISTENT), some em 10 min. Teste: botão na tela
  "Voz e velocidade" (toca em 1 minuto) e um teste automático na 1ª abertura com a casca nova (`dados.testeAlarme`).
  O som do canal não muda depois de criado: se trocar o som, trocar o id do canal.
- `fonte/questoes_src.py` – banco de questões; `exp` é o texto lido em voz alta (TTS do Android).
- `fonte/questoes_extra.py` – por cima do banco: `TEXTO` (imagem da prova descrita: 1ª linha entre colchetes),
  `IMG` (desenho de `DESENHOS`) e `EXP` (explicação falada em tom de professor, com passo a passo,
  dizendo a letra certa só no FIM, porque o áudio pode ser tocado antes de responder).
- `fonte/licoes_src.py` – seção "Estudar": lições curtas em cartões (texto simples, exemplo, dica, desenho SVG
  feito em código em `DESENHOS`, `fala` obrigatória = aula falada em tom de professor, não a leitura da tela; link de vídeo
  do YouTube que abre fora do app). Cada assunto começa explicando o que é; dicas de prova e passo a passo depois.
  Público: pessoa de 55 anos, nível fundamental → frases curtas, pouco texto por cartão.
- `fonte/conferir.py` – confere cada resposta com o gabarito oficial definitivo.
- `fonte/versao.txt` – versão mostrada no rodapé do menu. Aumente a cada publicação.
- `fonte/build.py` – gera `app.html` (publicado) e `android/assets/index.html` (cópia dentro do APK).
- `android/` – fonte da casca (smali + manifest, montado com Apktool). Ponte JS → `window.Android`:
  `falar(t)`, `parar()`, `falando()`, `estado()` (voz: <0 = sem pt-BR, -99 = carregando), `vozes()`, `usarVoz(n)`, `velocidade(f)` (4.0),
  `salvar(s)`, `carregar()`, `tela(bool)` (true = fora do menu; o botão voltar chama `voltar()`), `alarme(id, ms, título, texto)` (4.2).

## Voz (áudio)
- Texto falado = `fala` das lições e `EXP` das questões. Tom: professor amigável, leve, com humor, frases curtas.
  A letra certa só no fim ("A resposta certa é a letra B."). Nada de símbolo, sigla estranha, "usa" (a voz lê USA),
  número colado em letra ("4a"); integrais em algarismos sem ponto, dinheiro e decimais por extenso.
- `fonte/fala.py` (e `pronuncia()` no index.html): o que a voz lê sem mudar a legenda — letra B vira "bê",
  siglas por extenso, milhar sem ponto. `frases()` divide em frases (uma legenda por frase).
- Voz do Google (Chirp 3 HD, voz em `fonte/voz.txt`): o build gera `tts/roteiro.json` (hash `ah` por texto).
  A rede do Claude NÃO chega no Google: grava-se no Cloud Shell do Gil (projeto eduminicertificados, API já ativa):
  `curl -sL https://raw.githubusercontent.com/gildenclecio-dev/porteiro-app/main/tts/g.sh | bash`
  (ou, para não pegar versão velha do CDN: baixar `tts/gerar.py` pelo commit e rodar `python3 gerar.py eduminicertificados 0 3 <commit>`;
  a cota do Google é baixa: com 429 o script espera e tenta de novo)
  (digite o comando em pedaços curtos: o terminal trava com texto longo). Ele baixa `audios.zip` para ~/Downloads
  (pasta ligada ao Claude): extraia em `audio/` (mp3 por `ah`) e junte `novos.json` em `audio/indice.json`
  (`{ah: [início de cada frase em s]}`); o build marca `tp` e o app toca de raw.githubusercontent.
  Sem internet ou sem gravação: voz do celular, frase por frase. Texto mudou = hash novo = regravar só ele.
- Sem legenda na tela e sem marca-texto nas palavras (o Gil achou que atrapalhava): `legenda()` só guarda a frase atual
  e o botão mostra "⏳ Carregando..." / "■ Parar". O único destaque é a alternativa certa: quando a frase falada tem
  "letra X" (na questão), `focar()` põe a borda azul `.alvo` nela e rola até ela; fica até trocar de questão.
- Casca 4.0 (APK): `vozes()`, `usarVoz(nome)`, `velocidade(f)`, tela cheia de vídeo (`Cromo`), página com
  endereço https (o YouTube embutido exige; sem isso dá Erro 153). Na casca 3.0 o vídeo vira link.

## Publicar uma mudança
1. Editar `fonte/…`, aumentar `fonte/versao.txt`.
2. `python3 fonte/conferir.py && python3 fonte/build.py`
3. Testar `app.html` num navegador (sem `window.Android` ele usa localStorage e speechSynthesis).
4. Commit e push em `main`.

## APK (só quando a casca mudar)
- Ferramentas: Apktool 2.10.0 e uber-apk-signer 1.3.0 (releases no GitHub). `apktool b android -o u.apk`, depois assinar.
- A chave `porteiro.keystore` NÃO fica neste repositório (é público). Está no `porteiro-app-fonte.zip`
  da pasta Downloads do Gil (alias `porteiro`). Sem ela, o APK novo não instala por cima (teria que desinstalar e perder o histórico).
- Aumentar `versionCode` em `android/apktool.yml`.
- `doNotCompress` do apktool.yml precisa ter `mp3`: som de notificação comprimido dentro do APK não toca (só vibra).

## Regras de conteúdo
- Respostas sempre conforme o gabarito definitivo oficial (rodar `conferir.py`).
- Textos de terceiros protegidos (letras de música, poemas, trechos de livros/autores) não são reproduzidos:
  usar texto próprio equivalente, mesma resposta, `adapt=True`. Imagens viram descrição em texto.
