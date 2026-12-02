# porteiro-app

App Android de questões para o cargo de Agente de Portaria/Porteiro (provas da banca FACAPE),
do Gil. O APK instalado no celular é só uma "casca" (WebView) que se atualiza sozinha a partir deste repositório.

## Como a atualização funciona
- O celular abre a última versão guardada (instantâneo, funciona sem internet) e, em segundo plano,
  baixa `app.html` de `https://raw.githubusercontent.com/gildenclecio-dev/porteiro-app/main/app.html`.
  A versão nova vale na PRÓXIMA vez que o app for aberto. O CDN do raw pode levar ~5 min para servir a versão nova.
- O app só aceita o arquivo se tiver `<!--PORTEIRO-APP-->` e `<!--FIM-APP-->` (não remova esses marcadores).
- O histórico (acertos, erros, último resultado por questão) fica no celular (SharedPreferences, chave `s`)
  e NÃO é apagado por atualizações. Mantenha o formato `{ac:{disciplina:n}, er:{...}, ult:{id:"c"|"e"}, lic:{idLicao:1}, pos:{disciplina:"idLicao:n"|"fim"}}`
  ou faça migração compatível; os `id` das questões e das lições não devem mudar. "Zerar" apaga só ac/er/ult.
- Tudo de tela, funções e questões muda só com push em `main`. APK novo só para recurso nativo novo
  (permissão Android, notificação, câmera etc.).

## Estrutura
- `fonte/index.html` – o app (HTML/CSS/JS em um arquivo). Placeholders: `{{VERSAO}}`, `<!--QUESTOES-->`
  (o build injeta `QUESTOES`, `LICOES` e `DESENHOS`). Telas: início (só título e 2 botões; info mais abaixo), sobre,
  questões, questão (botão "Pular" com confirmação no mesmo lugar do "Próxima"; "Ouvir" antes de responder),
  estudar (só os nomes das matérias), lição (cartões em sequência; continua de onde parou; no fim recomeça).
  Datas e dados do edital (078/2026) ficam no próprio index.html (`PROVA`, tela "Sobre").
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
  `falar(t)`, `parar()`, `falando()`, `estado()` (voz: <0 = sem pt-BR, -99 = carregando),
  `salvar(s)`, `carregar()`, `tela(bool)` (true = fora do menu; o botão voltar chama `voltar()`).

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

## Regras de conteúdo
- Respostas sempre conforme o gabarito definitivo oficial (rodar `conferir.py`).
- Textos de terceiros protegidos (letras de música, poemas, trechos de livros/autores) não são reproduzidos:
  usar texto próprio equivalente, mesma resposta, `adapt=True`. Imagens viram descrição em texto.
