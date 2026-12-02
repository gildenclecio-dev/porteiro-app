# -*- coding: utf-8 -*-
# Banco de questões do app. Para mudar a explicação (o áudio), edite o campo "exp".
# O app lê o texto de "exp" em voz alta com o leitor de voz do Android.

S26 = "SEDUCE Petrolina 2026"
S25 = "SEDUCE Petrolina 2025"
S23 = "SEDUCE Petrolina 2023"
SOB = "Pref. Sobradinho/BA 2024"
LAG = "Pref. Lagoa Grande/PE 2025"
AND = "Pref. Andorinha/BA 2026"
P, M, C = "Português", "Matemática", "Conhecimentos Específicos"
PREFIXO = {S26: 's26', S25: 's25', S23: 's23', SOB: 'sob', LAG: 'lag', AND: 'and'}

Q = []
def q(org, n, disc, enun, alts, resp, exp, texto="", adapt=False):
    Q.append(dict(id=f"{PREFIXO[org]}-{n:02d}", org=org, n=n, disc=disc,
                  texto=texto, enun=enun, alts=alts, resp=resp, exp=exp, adapt=adapt))

# =====================================================================
# 1) AGENTE DE PORTARIA – SEDUCE PETROLINA – FACAPE – 11/01/2026
# =====================================================================
q(S26, 1, P,
  "As formas verbais “respondeu” e “convencionou” foram conjugadas no:",
  ["modo indicativo – pretérito perfeito.", "modo indicativo – pretérito imperfeito.",
   "modo indicativo – futuro do presente.", "modo indicativo – futuro do pretérito.",
   "modo subjuntivo – pretérito imperfeito."], "A",
  "Resposta: letra A. Respondeu e convencionou indicam ações concluídas no passado, por isso estão no pretérito perfeito do indicativo. Se fosse pretérito imperfeito, seria respondia e convencionava.",
  texto="“Por muito tempo, a maioria das sociedades respondeu às grandes perguntas da vida com explicações religiosas. A esse conjunto de ideias se convencionou dar o nome de criacionismo.”",
  adapt=True)

q(S26, 2, P,
  "O fragmento que o autor usa para dar tom de adversidade (oposição) à sequência do texto é:",
  ["“Ser feliz e realizado...”", "“...é um desejo de todos nós.”",
   "“Todavia, só conseguiremos chegar ao topo...”",
   "“...se tivermos coragem para confiar em nós mesmos.”",
   "“Com fé e esforço, seguiremos em frente sem medo.”"], "C",
  "Resposta: letra C. A palavra todavia é uma conjunção adversativa, igual a mas e porém. Ela introduz uma ideia de oposição, ou seja, de adversidade, em relação ao que foi dito antes.",
  texto="“Ser feliz e realizado é um desejo de todos nós. Todavia, só conseguiremos chegar ao topo se tivermos coragem para confiar em nós mesmos. Com fé e esforço, seguiremos em frente sem medo.”",
  adapt=True)

q(S26, 3, P,
  "O texto acima explora, principalmente:",
  ["a hipocrisia que funciona baseada nas aparências.", "o contraste entre o passado e o presente.",
   "o pessimismo diante da desilusão amorosa.",
   "um relacionamento marcado pela essência da incerteza amorosa.", "a beleza da vida cotidiana."], "D",
  "Resposta: letra D. A pessoa que fala não sabe se é amada de volta: ela fica na dúvida sobre o que o olhar do outro quer dizer. O tema principal é a incerteza no amor.",
  texto="“Quando o teu olhar encontra o meu,\nnão sei se é amor ou só imaginação.\nQueria entender o que dizem teus olhos,\nmas fico na dúvida, sem saber se você sente o mesmo.”\n(Na prova original o texto era uma letra de canção.)",
  adapt=True)

q(S26, 4, P,
  "Sobre a campanha acima, é CORRETO afirmar que:",
  ["as palavras “equilíbrio” e “saúde” estão acentuadas inadequadamente.",
   "a expressão “mental” estabelece com a palavra “saúde” uma relação de regência nominal.",
   "a expressão “mental” estabelece com a palavra “saúde” uma relação de regência verbal.",
   "a expressão “mental” estabelece com a palavra “saúde” uma relação de concordância verbal.",
   "a expressão “mental” estabelece com a palavra “saúde” uma relação de concordância nominal."], "E",
  "Resposta: letra E. Mental é um adjetivo que acompanha o substantivo saúde e concorda com ele em gênero e número. Isso é concordância nominal. Regência trata de palavras que pedem complemento, e concordância verbal é entre o verbo e o sujeito.",
  texto="[Imagem de uma campanha]\nJaneiro Branco 2026\nPAZ. EQUILÍBRIO. SAÚDE MENTAL.")

q(S26, 5, P,
  "Sobre o texto acima, é CORRETO afirmar que:",
  ["as palavras “obstáculos” e “aborrecimento” estão grafadas inadequadamente.",
   "as palavras “terríveis” e “possuímos” estão acentuadas de acordo com as regras de acentuação gráfica.",
   "a conjunção “quando” introduz uma oração com valor semântico de consequência.",
   "a oração “...recebemos instrução sem aborrecimento...” foi empregada na voz reflexiva.",
   "a palavra “espírito” é acentuada porque é paroxítona terminada em “o”."], "B",
  "Resposta: letra B. Terríveis é paroxítona terminada em is, e paroxítonas terminadas em is levam acento. Possuímos leva acento no i porque é um hiato: o i fica sozinho na sílaba depois de outra vogal. A letra E está errada porque espírito é proparoxítona, e toda proparoxítona é acentuada.",
  texto="“A paciência nos ajuda a vencer os mais terríveis obstáculos. Quando a possuímos, recebemos instrução sem aborrecimento e caminhamos com o espírito aberto a novas ideias.”",
  adapt=True)

q(S26, 6, P,
  "No cartaz publicitário acima, observa-se uma falha de:",
  ["concordância verbal.", "concordância nominal.", "ortografia.", "regência verbal.", "regência nominal."], "A",
  "Resposta: letra A. Na voz passiva sintética, com o se, o verbo concorda com o sujeito. Como equipamentos, suporte e suprimentos estão no plural, o correto seria alugam-se equipamentos. Por isso há erro de concordância verbal.",
  texto="[Imagem de um cartaz publicitário]\nALUGA-SE\nEQUIPAMENTOS, SUPORTE, SUPRIMENTOS, GESTÃO\nTUDO INCLUSO")

q(S26, 7, P,
  "Assinale a alternativa que preenche CORRETAMENTE a lacuna do texto acima.",
  ["Tempo verbal", "Modo verbal", "Regência", "Concordância", "Colocação pronominal"], "E",
  "Resposta: letra E. Colocação pronominal estuda onde fica o pronome oblíquo átono, como me, te, se e lhe, em relação ao verbo. Próclise é antes do verbo, ênclise é depois, e mesóclise é no meio, como em dar-te-ei.",
  texto="“................ é a parte da gramática que estuda a posição do pronome oblíquo átono em relação ao verbo. Antes do verbo, chama-se próclise; depois do verbo, ênclise; e no meio do verbo, mesóclise.”",
  adapt=True)

q(S26, 8, P,
  "No texto acima, a função da linguagem que mais se destaca é a:",
  ["fática.", "emotiva.", "metalinguística.", "apelativa.", "referencial."], "B",
  "Resposta: letra B. A função emotiva, também chamada de expressiva, aparece quando quem fala mostra os próprios sentimentos, geralmente em primeira pessoa, com palavras como eu, meu e sinto.",
  texto="“Eu perdi o medo de errar. Hoje sinto uma alegria imensa por ter aprendido com cada tropeço da minha vida!”\n(Na prova original o texto era uma letra de canção.)",
  adapt=True)

q(S26, 9, P,
  "Assinale a alternativa que preenche CORRETAMENTE a lacuna.",
  ["excessão.", "esceção.", "exceção.", "escessão.", "esseção."], "C",
  "Resposta: letra C. A grafia correta é exceção, com x e com cedilha. Uma dica: exceção vem de exceto. As formas com dois esses ou com s no lugar do x estão erradas.",
  texto="“Todos os seres humanos buscam a felicidade, e não há ...................... Cada um usa meios diferentes, mas o objetivo é sempre o mesmo.”",
  adapt=True)

q(S26, 10, P,
  "A oração “ou tinham outros significados”, no texto acima, expressa valor semântico de:",
  ["adição.", "adversidade.", "explicação.", "alternância.", "conclusão."], "D",
  "Resposta: letra D. A conjunção ou liga ideias que se alternam: ou uma coisa, ou outra. Por isso a oração tem valor de alternância.",
  texto="“A língua portuguesa muda com o tempo. Palavras que antes não existiam, ou tinham outros significados, passaram a fazer parte do nosso dia a dia por causa da internet.”",
  adapt=True)

q(S26, 11, M,
  "Sendo o par ordenado (4, 3) a solução do sistema de equações\n  ax + 2y = 18\n  −2x + by = −2\nentão o valor de a + b será igual a:",
  ["2", "3", "4", "5", "6"], "D",
  "Resposta: letra D. Troque x por 4 e y por 3. Na primeira equação: 4a mais 6 é igual a 18, então 4a é 12 e a vale 3. Na segunda: menos 8 mais 3b é igual a menos 2, então 3b é 6 e b vale 2. Logo, a mais b dá 5.")

q(S26, 12, M,
  "Tem-se as seguintes equações do 2º grau:\n  I. x² – 2x – 15 = 0\n  II. x² – 4x = 0\nA soma de todas as raízes dessas equações é:",
  ["0", "1", "2", "4", "6"], "E",
  "Resposta: letra E. A primeira equação tem raízes 5 e menos 3, que somam 2. A segunda, x vezes x menos 4 igual a zero, tem raízes 0 e 4, que somam 4. Somando tudo, 2 mais 4 dá 6. Dica: a soma das raízes é sempre menos b dividido por a.")

q(S26, 13, M,
  "A quantia de R$ 960,00 foi dividida para três pessoas de forma diretamente proporcional, de modo que as duas primeiras receberam quantias iguais e a terceira recebeu valor igual ao dobro da primeira. Assim, a maior quantia recebida por um deles é um valor que está entre:",
  ["R$ 200,00 e R$ 230,00.", "R$ 230,00 e R$ 400,00.", "R$ 400,00 e R$ 500,00.",
   "R$ 500,00 e R$ 550,00.", "R$ 550,00 e R$ 600,00."], "C",
  "Resposta: letra C. Chame a parte da primeira pessoa de x. Fica x mais x mais 2x, que dá 4x igual a 960. Então x vale 240, e a maior parte, que é 2x, vale 480 reais. 480 está entre 400 e 500.")

q(S26, 14, M,
  "Um comerciante adquiriu um lote de produtos e está planejando qual será o preço que colocará à venda. Inicialmente colocou um lucro de 30% sobre o preço de custo. Em seguida, sobre o valor obtido, resolveu fazer um abatimento descontando o mesmo percentual de 30%. Dessa forma, conclui-se que o comerciante:",
  ["obteve prejuízo de 9% sobre o preço inicial de custo.", "obteve lucro de 9% sobre o preço inicial de custo.",
   "vendeu o produto pelo mesmo preço inicial de custo.", "vendeu o produto por um valor igual a 90% do custo inicial.",
   "vendeu o produto por um valor igual a 80% do custo inicial."], "A",
  "Resposta: letra A. Imagine um custo de 100 reais. Com 30 por cento a mais, vai para 130. Tirando 30 por cento de 130, que é 39, fica 91. Vendeu por 91 o que custou 100: prejuízo de 9 por cento. Aumento e desconto do mesmo percentual nunca se anulam.")

q(S26, 15, M,
  "Um feirante doou para uma instituição de caridade 25 kg de bananas e 30 kg de goiabas. A instituição irá separar essas frutas em pacotes menores, colocando em cada um deles a mesma quantidade, em kg, de cada fruta sem misturá-las, de modo a obter a menor quantidade possível de pacotes. A quantidade de pacotes assim obtidos será:",
  ["12", "11", "8", "5", "3"], "B",
  "Resposta: letra B. Para ter o menor número de pacotes, cada pacote deve ser o maior possível, então usamos o MDC de 25 e 30, que é 5 quilos. Bananas: 25 dividido por 5 dá 5 pacotes. Goiabas: 30 dividido por 5 dá 6 pacotes. Total: 11 pacotes.")

q(S26, 16, C,
  "Analise as posturas a seguir, adotadas por um agente de portaria em seu local de trabalho.\n  I. Usar somente a camisa do fardamento, já que a calça não pode ser vista por quem está atrás do balcão de atendimento.\n  II. Contar piadas para os amigos na guarita do plantão, para manter o ambiente descontraído.\n  III. Manter postura atenta às pessoas que circulam nas instalações onde trabalha.\nAdotando C para CORRETO e I para INCORRETO, teremos a respectiva sequência:",
  ["C, I, C.", "C, I, I.", "I, I, I.", "I, C, I.", "I, I, C."], "E",
  "Resposta: letra E. O item um está incorreto, porque o fardamento deve ser usado completo. O item dois também está incorreto, porque o posto de trabalho exige atenção e seriedade. Só o item três está correto: o agente de portaria deve ficar sempre atento a quem circula no local.")

q(S26, 17, C,
  "Uma das responsabilidades de um agente de portaria escolar é o controle de acesso das pessoas à escola. Para isso, é necessário que o agente de portaria, em seu horário de trabalho:",
  ["conheça os horários das aulas bem como dos profissionais que trabalham em cada momento na instituição.",
   "saiba os nomes de todos os alunos e de todos os professores da escola.",
   "faça, por meio dos equipamentos adequados, o reconhecimento facial de todos que acessem o estabelecimento.",
   "anote o nome e o número de um documento oficial de todas as pessoas que acessarem a escola.",
   "permita a entrada e saída das pessoas somente nos horários de encerramento das aulas."], "A",
  "Resposta: letra A. Para controlar quem entra e quem sai, o porteiro precisa conhecer a rotina da escola: os horários das aulas e de quem trabalha em cada turno. As outras alternativas exageram, como saber o nome de todos os alunos ou anotar documento de todo mundo.")

q(S26, 18, C,
  "Nos itens a seguir foram listadas algumas atividades cotidianas em uma escola:\n  I. Realizar a ligação de cabos à fonte fornecedora de energia, garantindo a distribuição segura e eficiente da eletricidade.\n  II. Garantir que todos os veículos de serviço estejam em bom estado e abastecidos para uso imediato em caso de emergência.\n  III. Cuidar pela segurança no pátio e das imediações da escola.\nSobre essas atividades, cabe ao agente de portaria, no exercício de suas funções, o que se afirma apenas em:",
  ["I.", "II.", "III.", "I e II.", "I e III."], "C",
  "Resposta: letra C. Ligar cabos de energia é trabalho do eletricista, e cuidar dos veículos é de outro setor. O que cabe ao agente de portaria é zelar pela segurança do pátio e das imediações da escola.")

q(S26, 19, C,
  "Além das pessoas que estudam e trabalham em uma escola, diariamente diversas outras pessoas frequentam uma unidade escolar em seu horário de funcionamento. Sendo o agente de portaria a primeira pessoa que mantém contato com quem acessa a escola, agirá CORRETAMENTE se recepcionar, sempre de forma cordial:",
  ["aos visitantes estranhos ao dia a dia escolar, já que não lhe cabe fazer a recepção de alunos.",
   "alunos, visitantes e servidores.", "apenas os alunos e os professores que trabalham na escola.",
   "apenas quem chegar após o fechamento dos portões.",
   "somente os alunos que chegarem no horário correto, uma vez que após o fechamento dos portões não é permitida a entrada de alunos."], "B",
  "Resposta: letra B. O agente de portaria é o primeiro contato de todos que chegam à escola. Por isso deve receber com cordialidade todo mundo: alunos, visitantes e servidores, sem exceção.")

q(S26, 20, C,
  "Diversos são os trabalhos que devem ser realizados no dia a dia de uma escola. O agente de portaria precisa estar atento a vários aspectos para que possa melhor desempenhar o seu trabalho. Dentre as necessidades para desempenhar um bom trabalho, tem-se:\n  I. Conhecer as chaves de todas as portas da escola.\n  II. Responsabilizar-se pela abertura e fechamento da unidade escolar.\n  III. Identificar e corrigir curtos-circuitos em instalações elétricas.\nO agente de portaria, exercendo CORRETAMENTE as suas atividades, deverá realizar o que se afirma apenas em:",
  ["I.", "II.", "III.", "I e II.", "I e III."], "D",
  "Resposta: letra D. Conhecer as chaves e cuidar da abertura e do fechamento da escola fazem parte da rotina do agente de portaria. Já corrigir curto-circuito é serviço de eletricista, e não do porteiro.")

q(S26, 21, C,
  "Durante o horário de aulas em uma escola, os aparelhos de ar condicionado pararam de funcionar. Por conta disso as aulas foram suspensas temporariamente, para aguardar um técnico fazer os reparos necessários. Ao chegar um profissional apresentando-se na portaria como técnico que fará a manutenção nos aparelhos de ar condicionado, o agente de portaria deverá:",
  ["liberar imediatamente a entrada do profissional para que a manutenção seja feita e as aulas voltem à normalidade, e após os reparos fazer a identificação do técnico.",
   "ciente da necessidade, fazer a identificação do técnico e liberar a sua entrada, anotando seu horário de entrada na escola, bem como, os dados do veículo em que ele se encontra.",
   "pedir que o profissional aguarde do lado de fora e chamar a gestora da escola para que ela libere a entrada do técnico.",
   "pedir que o técnico aguarde enquanto providencia a saída de todos os alunos da escola, para que os reparos possam ocorrer de forma segura.",
   "dada a urgência do serviço, acompanhar o técnico em cada uma das salas para ter certeza de que os serviços serão realizados de forma rápida."], "B",
  "Resposta: letra B. Mesmo com urgência, ninguém entra sem identificação. O correto é identificar o técnico, anotar o horário de entrada e os dados do veículo, e então liberar. Não precisa chamar a gestora nem esvaziar a escola, e o porteiro não deve abandonar a portaria para acompanhar o serviço.")

q(S26, 22, C,
  "A ação rápida diante de um princípio de incêndio pode ser decisiva para evitar maiores danos às pessoas e às instalações. Diante de um princípio de incêndio, a atitude correta a ser adotada por um profissional que atua na segurança do local é:",
  ["desligar toda a rede de energia elétrica para evitar alastramento do fogo e agravamento por meio de curto circuitos.",
   "isolar as pessoas em outro ambiente do mesmo prédio que não tenha sido atingido pelas chamas para protegê-las do fogo e fumaça.",
   "acionar os serviços de emergência e providenciar a evacuação ordenada das pessoas.",
   "reunir todas as pessoas presentes para um mutirão com baldes de água com a finalidade de apagar as chamas.",
   "retirar em primeiro lugar todos os documentos importantes do local."], "C",
  "Resposta: letra C. Num princípio de incêndio, o primeiro passo é chamar o socorro, os bombeiros, e tirar as pessoas do prédio de forma organizada. Deixar as pessoas no mesmo prédio, fazer mutirão com baldes ou salvar documentos antes das pessoas está errado.")

q(S26, 23, C,
  "Em um ambiente escolar algumas atitudes podem contribuir para o acontecimento ou prevenção de incêndios. Nesse sentido, tem-se:\n  ( ) 1. Vários fios elétricos improvisados em diversas tomadas para a ligação dos enfeites de natal.\n  ( ) 2. Materiais de limpeza considerados inflamáveis acondicionados separadamente dos demais itens e em local adequado.\n  ( ) 3. Mangueiras dos botijões de gás de cozinha substituídas por estarem com a validade vencida.\nClassificando como V (verdadeiro) ou F (falso), no que se refere à prevenção de incêndios, tem-se, respectivamente:",
  ["F, V, V.", "F, V, F.", "F, F, V.", "V, F, F.", "V, V, F."], "A",
  "Resposta: letra A. Fios improvisados em várias tomadas sobrecarregam a rede e podem causar incêndio, então o item um é falso como prevenção. Guardar produtos inflamáveis separados e trocar mangueira de gás vencida são atitudes de prevenção, então os itens dois e três são verdadeiros.")

q(S26, 24, C,
  "Ao verificar que ocorreu um acidente na escola e um dos estudantes apresentou queimadura, aparentemente de 2º grau, um agente de portaria, que conhece os procedimentos de primeiros socorros, irá adotar CORRETAMENTE a seguinte medida:",
  ["furar as bolhas que se formarem no local da queimadura e lavar com álcool gel para evitar infecção.",
   "pegar na cozinha pó de café para colocar sobre o local queimado para aliviar as dores e ardência.",
   "retirar a camisa do aluno que ficou colada na pele para iniciar os primeiros socorros.",
   "lavar cuidadosamente o local atingido com sabão de ph neutro evitando esfregar com muita força.",
   "colocar compressas secas e quentes na região atingida."], "D",
  "Resposta: letra D. Em queimadura, o certo é lavar e resfriar o local com água corrente e sabão neutro, com cuidado. Nunca se fura a bolha, nunca se coloca pó de café ou outros produtos, e não se arranca roupa grudada na pele. Compressa quente também está errada.")

q(S26, 25, C,
  "Durante uma atividade no pátio de uma escola, um dos estudantes apresentou crise convulsiva. Dentre as pessoas que perceberam a crise, uma delas disse conhecer os procedimentos de primeiros socorros para essa situação, e adotou os seguintes procedimentos:\n  I. Colocou a vítima deitada, com a cabeça lateralizada, para evitar a broncoaspiração.\n  II. Segurou com força os braços e pernas da vítima para evitar que ela se machucasse ao se debater.\n  III. Com as próprias mãos puxou a língua da vítima que estava enrolada dentro da boca.\nAcerca da situação descrita, está CORRETO o que se afirma apenas em:",
  ["I.", "II.", "III.", "I e II.", "I e III."], "A",
  "Resposta: letra A. Só o item um está certo: deitar a vítima de lado, com a cabeça virada, para ela não se engasgar. Não se deve segurar braços e pernas com força, e nunca se coloca a mão na boca nem se puxa a língua da vítima.")

q(S26, 26, C,
  "Alguns estudiosos definem o relacionamento interpessoal como a competência pela qual o sujeito se relaciona bem com as outras pessoas e instituições com as quais interage, e que provocam mudanças no comportamento do indivíduo. Nesse sentido, algumas habilidades são observadas:\n  I. Entender o que pode ser melhor para o outro de acordo com a realidade dele.\n  II. Capacidade de entender aspectos subjetivos do outro e reagir de forma mais efetiva.\n  III. Capacidade de identificar suas próprias emoções e agir racionalmente frente a elas.\nTais habilidades relacionam-se aos conceitos de:\n  ( ) Inteligência interpessoal.\n  ( ) Inteligência emocional.\n  ( ) Empatia.\nFazendo a associação CORRETA de cada habilidade com os respectivos conceitos com que se relacionam, tem-se, respectivamente:",
  ["III, II e I.", "III, I e II.", "I, II e III.", "II, I e III.", "II, III e I."], "E",
  "Resposta: letra E. Inteligência interpessoal é entender os outros e reagir bem com eles: item dois. Inteligência emocional é reconhecer as próprias emoções e agir com a razão: item três. Empatia é se colocar no lugar do outro, entendendo a realidade dele: item um. A ordem fica dois, três e um.")

q(S26, 27, C,
  "Dois agentes de portaria discordavam sobre a forma que cada um agia diante de uma situação no trabalho. Percebendo que eles não chegavam a um entendimento, outro agente chamou os dois para mediar a situação e encontrar uma solução. Em sua mediação do conflito, é atitude CORRETA:",
  ["determinar que nenhum dos dois está correto e definir como eles deveriam agir.",
   "ouvir as colocações de cada um, e todos juntos encontrarem um protocolo de ações adequado.",
   "sugerir que cada um siga com os procedimentos a seu modo sem interferir no modo de agir do outro.",
   "solicitar que os dois nunca trabalhem juntos para evitar novos conflitos.",
   "tomar partido apenas de um deles e definir que o outro nunca tem razão."], "B",
  "Resposta: letra B. Mediar um conflito é ouvir os dois lados e, juntos, chegar a uma solução. Impor uma decisão, tomar partido ou separar as pessoas não resolve o problema.")

q(S26, 28, C,
  "O agente de portaria exerce papel importante na segurança patrimonial da empresa em que trabalha. Nesse sentido, ao perceber pelo sistema de videomonitoramento, que há uma aglomeração de pessoas desconhecidas na área externa do prédio, uma atitude CORRETA desse agente de portaria é:",
  ["chamar imediatamente a polícia para fazer as abordagens necessárias.",
   "ligar o sistema de som e solicitar que as pessoas saiam do local.",
   "manter-se atento à movimentação das pessoas e comunicar aos demais colegas que fazem a vigilância no local.",
   "ir pessoalmente comunicar que as pessoas devem sair daquele local.",
   "reunir os demais responsáveis pela vigilância para expulsarem as pessoas do local."], "C",
  "Resposta: letra C. Pessoas reunidas do lado de fora não são, por si só, um crime. O correto é ficar atento e avisar os colegas da vigilância. Chamar a polícia ou expulsar as pessoas sem motivo concreto seria exagero.")

q(S26, 29, C,
  "Em um local de vigilância há alguns equipamentos de uso coletivo, que são usados pelos que fazem a segurança do local. Para o seu uso adequado e melhor conservação, os vigilantes responsáveis devem:\n  I. guardar os equipamentos que não estiverem sendo usados em local protegido e adequado.\n  II. ao terminar o uso do equipamento deixar em local separado para que o auxiliar de limpeza providencie a higienização.\n  III. comunicar aos superiores qualquer problema verificado durante o uso para que as providências sejam adotadas.\nEstá CORRETO apenas o que se afirma em:",
  ["I.", "II.", "III.", "I e II.", "I e III."], "E",
  "Resposta: letra E. Guardar os equipamentos em local protegido e avisar os superiores sobre qualquer problema são atitudes corretas. O item dois está errado porque quem usa o equipamento coletivo deve cuidar dele, e não deixar a limpeza para o auxiliar de limpeza.")

q(S26, 30, C,
  "Para melhor ser feita a segurança de uma empresa foi instalado o sistema de monitoramento por câmeras de vigilância. Uma dessas câmeras apresenta um ponto cego na principal entrada da empresa. Ao perceber a existência desse ponto cego, o agente de portaria deve:",
  ["comunicar aos responsáveis para que as providências sejam adotadas.",
   "providenciar uma escada para subir até o local da câmera e fazer a correção.",
   "desligar todo o sistema de monitoramento enquanto aguarda que os responsáveis corrijam o problema.",
   "deixar como está e nenhuma providência adotar, já que as demais câmeras estão em perfeito funcionamento.",
   "redirecionar as demais câmeras existentes para cobrirem o ponto cego."], "A",
  "Resposta: letra A. O agente de portaria deve comunicar o problema aos responsáveis. Ele não deve subir para mexer na câmera, nem desligar o sistema, nem mudar as outras câmeras por conta própria, e muito menos ignorar o problema.")

# =====================================================================
# 2) PORTEIRO – PREFEITURA DE SOBRADINHO/BA – FACAPE – 18/02/2024
#    (questão 01 retirada: era interpretação de um poema protegido)
# =====================================================================
q(SOB, 2, P,
  "A palavra “artesanal”, na campanha, faz parte do grupo dos:",
  ["numerais.", "substantivos.", "advérbios.", "pronomes.", "adjetivos."], "E",
  "Resposta: letra E. Artesanal caracteriza o substantivo pesca, dizendo que tipo de pesca é. Palavra que caracteriza substantivo é adjetivo.",
  texto="[Imagem de divulgação]\nSOBRADINHO-BA\n2º FESTIVAL TERRITORIAL DA PESCA ARTESANAL E AQUICULTURA\nSegurança Alimentar e Sustentabilidade: Nosso Rio, Nossa Casa Comum!")

q(SOB, 3, P,
  "Segundo o texto, é CORRETO afirmar que “bullying”:",
  ["designa atos apenas de agressão física.", "acontece com mais frequência nas escolas.",
   "é todo ato de violência física ou psicológica, intencional e repetitivo.",
   "é praticado por pessoas violentas contra menores que não se enquadram nos padrões sociais tidos como normais.",
   "é caracterizado por constantes agressões de ordem psicológica."], "C",
  "Resposta: letra C. O próprio texto define bullying como todo ato de violência física ou psicológica, intencional e repetitivo. As outras alternativas dizem coisas que o texto não afirma, como apenas agressão física, ou que acontece mais nas escolas.",
  texto="“O bullying, também chamado de intimidação sistemática, é todo ato de violência física ou psicológica, intencional e repetitivo que ocorre sem motivação evidente, praticado por indivíduo ou grupo, contra uma ou mais pessoas, com o objetivo de intimidá-la ou agredi-la, causando dor e angústia à vítima, em uma relação de desequilíbrio de poder entre as partes envolvidas.”\n(portal.mec.gov.br)")

q(SOB, 4, P,
  "Sobre as regras de acentuação gráfica, é CORRETO afirmar que:",
  ["a palavra “lágrima” está acentuada por ser proparoxítona.",
   "a palavra “você” é acentuada por ser paroxítona terminada em “e”.",
   "a palavra “dor” deveria estar acentuada.",
   "a forma verbal “tem” teria que ser acentuada porque está no plural.",
   "a palavra “prejuízo” está acentuada por ser paroxítona terminada em “o”."], "A",
  "Resposta: letra A. Lágrima tem a sílaba forte na antepenúltima, lá, gri, ma, então é proparoxítona, e toda proparoxítona leva acento. Você é oxítona, não paroxítona. Prejuízo tem acento por causa do hiato no i, e não por terminar em o. E tem, no singular, não leva acento; o plural é têm, com chapéu.",
  texto="“Uma lágrima pode ser de alegria. Você sente uma dor que passa, e o que parecia prejuízo vira aprendizado: a vida tem dessas surpresas.”",
  adapt=True)

q(SOB, 5, P,
  "As palavras “RISCO” e “VIDA” foram empregadas na campanha como:",
  ["adjetivos.", "pronomes.", "verbos.", "substantivos.", "advérbios."], "D",
  "Resposta: letra D. Risco e vida dão nome a coisas e vêm com artigo: o risco, a vida. Por isso são substantivos. Os verbos da frase são perceba e proteja.",
  texto="[Imagem de campanha de trânsito – Maio Amarelo]\nPERCEBA O RISCO, PROTEJA A VIDA")

q(SOB, 6, P,
  "No texto, as palavras “alguém”, “invisível” e “indecisões” são, respectivamente:",
  ["pronome, adjetivo e substantivo.", "advérbio, substantivo e adjetivo.",
   "preposição, adjetivo e substantivo.", "conjunção, substantivo e adjetivo.",
   "numeral, adjetivo e substantivo."], "A",
  "Resposta: letra A. Alguém é pronome indefinido, porque se refere a uma pessoa sem dizer quem. Invisível é adjetivo, pois caracteriza a palavra barreira. E indecisões é substantivo, pois dá nome a algo.",
  texto="“É bom contar com alguém nos momentos difíceis. Porém, o excesso de apego pode virar uma barreira invisível e trazer muitas indecisões.”",
  adapt=True)

q(SOB, 7, P,
  "Assinale a alternativa que preenche CORRETAMENTE a lacuna.",
  ["iguinição.", "ingnição.", "ignissão.", "iguinissão.", "ignição."], "E",
  "Resposta: letra E. A grafia correta é ignição, com g antes do n e terminação ção. Não existe u depois do g.",
  texto="“Acorde cada manhã com disposição. Seja seu próprio motor de .................... e não espere ninguém para começar.”",
  adapt=True)

q(SOB, 8, P,
  "A palavra “OÁSIS”, na imagem acima, é uma classe de palavra que pertence ao grupo dos:",
  ["adjetivos.", "substantivos.", "advérbios.", "pronomes.", "verbos."], "B",
  "Resposta: letra B. Oásis dá nome a um lugar e vem com o artigo um: um oásis. Por isso é substantivo.",
  texto="[Imagem de uma reportagem]\nVALE DO SÃO FRANCISCO\nUM OÁSIS DO NORDESTE")

q(SOB, 9, P,
  "Com base no texto acima, assinale a alternativa INCORRETA no que se refere à acentuação gráfica.",
  ["A palavra “gratuito” deveria ter acento gráfico no “u”.",
   "A palavra “tênue” está acentuada de acordo com as normas de acentuação.",
   "A palavra “porém” está acentuada de acordo com as normas de acentuação.",
   "A palavra “íntegra” está acentuada de acordo com as normas de acentuação.",
   "A palavra “consciência” está acentuada de acordo com as normas de acentuação."], "A",
  "Resposta: letra A. A questão pede a alternativa incorreta. Gratuito não tem acento: a sílaba forte é tui, gra, tui, to, e o u i forma ditongo. Já tênue e consciência são paroxítonas terminadas em ditongo, porém é oxítona terminada em em, e íntegra é proparoxítona. Todas essas estão bem acentuadas.",
  texto="“Um favor é algo gratuito, que nasce do coração. A linha entre ajudar e se aproveitar é tênue; porém, quem age com a consciência tranquila mostra uma postura íntegra.”",
  adapt=True)

q(SOB, 10, P,
  "O tema central do texto é demonstrar que a vida é:",
  ["injusta.", "magnífica.", "agitada.", "passageira.", "revoltante."], "D",
  "Resposta: letra D. O texto diz que os dias passam depressa e que ninguém sabe o amanhã. A ideia central é que a vida é passageira, curta, e por isso devemos aproveitá-la.",
  texto="“Os dias correm depressa e ninguém sabe quanto tempo ainda tem. O que vivemos agora pode não se repetir amanhã. Então, abrace quem você ama e não guarde mágoas.”",
  adapt=True)

q(SOB, 11, M,
  "Na fila de um banco havia 45 pessoas aguardando atendimento no momento em que a agência foi fechada e, portanto, nenhuma outra pessoa foi acrescentada a essa fila. Passados alguns minutos, verificou-se que um quinto das pessoas da fila já haviam sido atendidas. Mais alguns minutos se passaram e um nono das pessoas restantes nessa fila também foram atendidas. Após esses dois atendimentos, a quantidade de pessoas restantes que estão aguardando atendimento será igual a:",
  ["31", "32", "36", "38", "40"], "B",
  "Resposta: letra B. Um quinto de 45 é 9, então restaram 36 pessoas. Um nono de 36 é 4, então restaram 36 menos 4, que dá 32 pessoas.")

q(SOB, 12, M,
  "Uma empresa distribuidora de refrigerantes dispõe de 8 pacotes com 12 garrafas em cada um e 6 pacotes contendo 15 garrafas em cada. Deseja juntar todas essas garrafas e colocar à venda em pacotes com 6 garrafas. A quantidade de pacotes que serão obtidos para venda será igual a:",
  ["28", "29", "31", "34", "36"], "C",
  "Resposta: letra C. 8 pacotes de 12 dão 96 garrafas, e 6 pacotes de 15 dão 90. No total são 186 garrafas. Dividindo por 6, temos 31 pacotes.")

q(SOB, 13, M,
  "João foi fazer uma viagem de férias dirigindo seu carro. No momento em que iniciou sua viagem anotou a marcação do hodômetro do seu carro, que marcava 10.586 km. Quando retornou de sua viagem de férias conferiu novamente o hodômetro que, nesse momento, estava marcando 15.944 km. Portanto, a quantidade de km rodados por João nessa viagem foi:",
  ["5.442", "5.352", "5.382", "5.358", "5.222"], "D",
  "Resposta: letra D. Basta subtrair: 15.944 menos 10.586 dá 5.358 quilômetros.")

q(SOB, 14, M,
  "Na campanha “natal sem fome” realizada no final do ano, 40 voluntários foram ao comércio local para arrecadar donativos. Cada um desses 40 voluntários conseguiu arrecadar 32 kg de alimentos. Além disso, 5 outras empresas se solidarizaram com a campanha e cada uma delas doou mais 80 kg de alimentos. A quantidade total de kg de alimentos que foram arrecadados nessa campanha foi:",
  ["1.280", "1.420", "1.380", "1.400", "1.680"], "E",
  "Resposta: letra E. Os voluntários arrecadaram 40 vezes 32, que dá 1.280 quilos. As empresas doaram 5 vezes 80, que dá 400 quilos. Somando, 1.680 quilos.")

q(SOB, 15, M,
  "Durante uma corrida de rua a senhora Maria manteve seu ritmo lento de corrida e conseguiu percorrer os primeiros 2 km do percurso em 15 minutos. Se ela mantiver esse ritmo durante toda a corrida, a quantidade de km que ela irá percorrer em 60 minutos de corrida será igual a:",
  ["2", "4", "6", "8", "10"], "D",
  "Resposta: letra D. 60 minutos são quatro vezes 15 minutos. Se em 15 minutos ela corre 2 quilômetros, em 60 corre 4 vezes 2, ou seja, 8 quilômetros.")

q(SOB, 16, M,
  "Para que seja dividido igualmente entre os 9 funcionários do setor de cargas de uma fazenda, o valor dos mantimentos que eles compraram para serem usados durante um mês totalizou R$ 1.866,60. Cada um deles deverá arcar com a quantia de:",
  ["R$ 207,40", "R$ 227,40", "R$ 277,45", "R$ 287,40", "R$ 297,00"], "A",
  "Resposta: letra A. Divida 1.866 reais e 60 centavos por 9. O resultado é 207 reais e 40 centavos. Para conferir, 207 e 40 vezes 9 dá 1.866 e 60.")

q(SOB, 17, M,
  "O início das aulas é um período de muito movimento nas livrarias e papelarias. Uma delas organizou alguns pacotes prontos de materiais escolares para serem vendidos aos seus clientes. Cada um desses pacotes contém 3 lápis, 2 canetas e 1 borracha. Em um dia de grande movimentação foram vendidos 45 desses pacotes. Portanto, a quantidade total de lápis que foram vendidos foi:",
  ["45", "90", "135", "225", "270"], "C",
  "Resposta: letra C. Cada pacote tem 3 lápis. Com 45 pacotes vendidos, são 45 vezes 3, que dá 135 lápis. As canetas e borrachas não entram na conta.")

q(SOB, 18, M,
  "Durante uma atividade em sala de aula o professor de matemática escreveu os seguintes valores para que fosse efetuada a operação de multiplicação:\n  2031 × 18 =\nO resultado correto obtido foi:",
  ["36558", "33508", "25668", "18297", "18279"], "A",
  "Resposta: letra A. 2031 vezes 10 dá 20.310, e 2031 vezes 8 dá 16.248. Somando os dois, dá 36.558.")

q(SOB, 19, M,
  "Durante uma atividade em sala de aula o professor de matemática escreveu os seguintes valores para que fosse efetuada a operação de subtração:\n  7103 – 1428 =\nO resultado correto obtido foi:",
  ["3685", "4675", "5685", "5675", "6785"], "D",
  "Resposta: letra D. 7103 menos 1428 dá 5675. Para conferir, some 5675 com 1428 e você volta para 7103.")

q(SOB, 20, M,
  "A quantidade de alunos matriculados nas turmas do ensino fundamental foi anotada na seguinte tabela:\n  5º ano: 88 alunos\n  6º ano: 75 alunos\n  7º ano: 75 alunos\n  8º ano: 70 alunos\n  9º ano: 55 alunos\nA quantidade total de alunos dessa escola matriculados nessas turmas é igual a:",
  ["265", "363", "365", "366", "463"], "B",
  "Resposta: letra B. Somando 88, 75, 75, 70 e 55, o total é 363 alunos.")

q(SOB, 21, C,
  "Acerca do tema segurança patrimonial, analise as assertivas nos itens a seguir:\n  I. Trata-se de um conjunto de medidas de prevenção, que visam evitar perdas patrimoniais de instituições, residências, comércios, dentre outros.\n  II. Conjunto de ações que, quando bem adotadas, elimina para sempre qualquer situação de risco ao patrimônio da empresa.\n  III. Segurança destinada apenas ao patrimônio material da empresa.\nEstá CORRETO o que se afirma apenas em:",
  ["I.", "II.", "III.", "I e II.", "I e III."], "A",
  "Resposta: letra A. Segurança patrimonial é um conjunto de medidas de prevenção para evitar perdas. O item dois está errado porque nenhuma ação elimina o risco para sempre. O item três está errado porque a segurança protege também pessoas e informações, e não só bens materiais.")

q(SOB, 22, C,
  "A falta de investimento em segurança patrimonial pode causar danos às instituições, sejam elas públicas ou privadas, e comprometer o seu bom funcionamento. Sobre isso, considere as afirmações nos itens a seguir:\n  I. Acesso indevido aos dados dos clientes armazenados nos sistemas informatizados.\n  II. Desvios de recursos financeiros.\n  III. Melhor controle de entrada e saída de pessoas no ambiente da instituição.\nOs danos causados às instituições pela falta de investimento em segurança patrimonial estão listados CORRETAMENTE apenas em:",
  ["I.", "II.", "III.", "I e II.", "I e III."], "D",
  "Resposta: letra D. Sem investimento em segurança, podem acontecer acesso indevido aos dados dos clientes e desvio de dinheiro. O item três é o contrário: melhor controle de entrada e saída é um benefício da segurança, e não um dano.")

q(SOB, 23, C,
  "A tecnologia está cada vez mais presente no dia a dia das pessoas. No que se refere à segurança, muitas são as ferramentas tecnológicas que são usadas para proporcionar o bom funcionamento das empresas, bem como, para melhor controlar o fluxo de pessoas. Quando se faz a identificação de pessoas por meio da leitura da impressão digital em um terminal de controle de acesso ou mesmo de um caixa eletrônico, está sendo feito o uso de identificação por:",
  ["alometria.", "biometria.", "densitometria.", "isometria.", "ressonância."], "B",
  "Resposta: letra B. Biometria é a identificação de uma pessoa por características do corpo, como a impressão digital, o rosto ou a íris do olho.")

q(SOB, 24, C,
  "Um profissional de vigilância apresenta-se pela primeira vez em um posto de trabalho. Qual das atitudes relacionadas nas alternativas a seguir é a recomendada para esse profissional adotar, de modo que possa melhor reagir diante de uma situação de emergência?",
  ["Fechar todas as entradas e saídas de emergência mantendo as respectivas chaves escondidas em local secreto e seguro.",
   "Providenciar para que a sua alimentação do dia esteja no seu posto de trabalho para não se ausentar do local de trabalho nos intervalos programados.",
   "Verificar a localização dos disjuntores e interruptores de energia elétrica.",
   "No período noturno manter todas as lâmpadas da parte interna do prédio desligadas.",
   "Desligar as câmeras de vídeo monitoramento no final do expediente aberto ao público."], "C",
  "Resposta: letra C. Ao chegar num posto novo, o vigilante deve conhecer o local, inclusive onde ficam os disjuntores e interruptores de energia, para agir rápido numa emergência. Trancar saídas de emergência, apagar as luzes ou desligar câmeras só aumenta o risco.")

q(SOB, 25, C,
  "Um profissional de portaria exerce importante papel no cotidiano da empresa em que trabalha, sendo responsável por diversas atividades, dentre elas:\n  I. Controle de entrada e saída de veículos nas dependências da empresa.\n  II. Controle da folha de ponto dos funcionários da empresa.\n  III. Atendimento ao público para solucionar as demandas diárias que surgem durante o expediente.\nEstá CORRETO o que se afirma apenas em:",
  ["I.", "II.", "III.", "I e II.", "I e III."], "A",
  "Resposta: letra A, segundo o gabarito oficial. Controlar a entrada e a saída de veículos é tarefa da portaria. Controlar a folha de ponto é do setor de pessoal. E o porteiro recebe e orienta o público, mas não é ele quem soluciona as demandas do expediente; por isso a banca considerou o item três incorreto.")

q(SOB, 26, C,
  "Manter um bom relacionamento com todas as pessoas que fazem o ambiente de trabalho é fundamental para estabelecer a harmonia no local, contribuindo inclusive para um ambiente mais produtivo e saudável. Acerca das atitudes e comportamentos que tornam o local de trabalho mais harmônico e produtivo, considere as afirmações nos itens a seguir:\n  I. Quando atender uma pessoa que chega à recepção e busca informações, ao identificar que o assunto não é de sua competência, recusar-se a passar qualquer tipo de orientação.\n  II. Tratar com educação e urbanidade todos os colegas de trabalho bem como, o público em geral.\n  III. Alimentar a proliferação de notícias falsas no ambiente de trabalho.\nEstá CORRETO o que se afirma apenas em:",
  ["I.", "II.", "III.", "I e II.", "I e III."], "B",
  "Resposta: letra B. Tratar todos com educação e respeito deixa o ambiente harmônico. Recusar qualquer orientação e espalhar notícias falsas prejudicam o ambiente de trabalho.")

q(SOB, 27, C,
  "O agente de uma portaria é responsável pela organização de diversos itens que passam diariamente pela portaria em que exerce seu trabalho. Por isso, é importante ter locais para organizar esses itens de modo a saber localizar e distribuir cada um deles. Para organizar as chaves dos veículos e das portas da empresa, que ficam sob a responsabilidade do agente de portaria, deve existir na portaria:",
  ["uma caixa improvisada para as chaves.", "um envelope específico para as chaves.",
   "uma corrente para pendurar e prender todas as chaves.", "um claviculário.", "uma gaveta."], "D",
  "Resposta: letra D. Claviculário é o quadro ou armário próprio para guardar e organizar chaves, normalmente com a identificação de cada uma.")

q(SOB, 28, C,
  "O tema segurança no trabalho deve se fazer presente no dia a dia das instituições, pois é uma forma de prevenir acidentes e conscientizar todos para adotarem comportamentos seguros no desempenho de suas atividades. Algumas ações podem ser implementadas pelas empresas e pelos profissionais que nela atuam para tornar o ambiente de trabalho mais seguro, tais como:\n  I. Usar adequadamente os Equipamentos de Proteção Individual.\n  II. Manter o ambiente de trabalho limpo e organizado quando possível.\n  III. Promover palestras e treinamentos alusivos ao tema.\nEstá CORRETO o que se afirma apenas em:",
  ["I.", "II.", "III.", "I e II.", "I e III."], "E",
  "Resposta: letra E. Usar direito os equipamentos de proteção individual e promover palestras e treinamentos tornam o trabalho mais seguro. O item dois está errado por causa do quando possível: o ambiente deve estar sempre limpo e organizado.")

q(SOB, 29, C,
  "Para ajudar na preservação do meio ambiente, uma das formas é o recolhimento adequado do lixo gerado diariamente pelas atividades humanas com a sua destinação para lugares adequados. Um local adequado para destinação final do lixo é:",
  ["uma ilha afastada do centro da cidade.", "um lixão a céu aberto.", "um aterro sanitário.",
   "um recipiente coberto.", "uma cooperativa de materiais recicláveis."], "C",
  "Resposta: letra C. O aterro sanitário é o local preparado para receber o lixo de forma correta, protegendo o solo e a água. Lixão a céu aberto polui. A cooperativa recebe recicláveis, mas não é o destino final de todo o lixo.")

q(SOB, 30, C,
  "Uma das formas de reduzir os danos causados ao meio ambiente quando da geração de energia elétrica é a adoção de sistema de geração que se utiliza de placas fotovoltaicas. Nesse caso, trata-se de geração de energia:",
  ["hidrelétrica.", "biomassa.", "nuclear.", "eólica.", "solar."], "E",
  "Resposta: letra E. Placas fotovoltaicas transformam a luz do sol em energia elétrica. Por isso é energia solar.")

# =====================================================================
# 3) PORTEIRO ESCOLAR – PREFEITURA DE LAGOA GRANDE/PE – FACAPE – 21/12/2025
#    (questão 02 foi anulada pela banca; questão 07 retirada: poema protegido)
# =====================================================================
q(LAG, 1, P,
  "No texto acima, evidencia-se a seguinte função da linguagem:",
  ["referencial.", "emotiva.", "fática.", "apelativa.", "metalinguística."], "A",
  "Resposta: letra A. O texto é uma notícia: informa fatos, datas e números de forma objetiva. Quando o foco é passar informação, a função da linguagem é a referencial.",
  texto="“Após quatro dias de intensa programação, a Feira de Negócios da Uva e do Vinho do Nordeste – Vinhuvafest 2025 – encerrou sua nona edição neste domingo (23) celebrando recorde de público, negócios e uma das maiores movimentações já registradas no Parque de Eventos da Uva e do Vinho, em Lagoa Grande. A programação, iniciada na quinta-feira (20), atraiu cerca de 120 mil visitantes nos quatro dias, consolidando o evento como a principal vitrine da vitivinicultura nordestina.”\n(lagoagrande.pe.gov.br)")

q(LAG, 3, P,
  "Na imagem do painel publicitário acima, há um desvio da norma culta no que se refere à:",
  ["concordância nominal.", "grafia e acentuação gráfica.", "regência nominal.", "regência verbal.", "concordância verbal."], "B",
  "Resposta: letra B. A palavra certa é taróloga, com acento no segundo o. No painel aparece taralóga, com a letra trocada e o acento no lugar errado. É erro de grafia e de acentuação.",
  texto="[Foto de um painel publicitário, nome da pessoa trocado]\nTaralóga Rosa\nEspecialista em casos amorosos\nBúzios – Tarot – Cartas")

q(LAG, 4, P,
  "A figura de linguagem presente nessa imagem é:",
  ["onomatopeia.", "hipérbole.", "eufemismo.", "prosopopeia.", "antítese."], "D",
  "Resposta: letra D. Prosopopeia, também chamada de personificação, é dar características humanas a animais ou objetos. Ler é uma ação humana, e na imagem é o cachorro que aparece lendo.",
  texto="[Imagem: foto de um cachorro com o focinho sobre um livro aberto, como se estivesse lendo.]")

q(LAG, 5, P,
  "No texto acima, a oração “...por mais feliz que eu seja...” expressa valor semântico de:",
  ["condição.", "concessão.", "conformidade.", "proporção.", "finalidade."], "B",
  "Resposta: letra B. Por mais que introduz uma concessão: admite um fato que não impede o outro. Mesmo sendo feliz, ainda falta algo. É o mesmo sentido de embora e de ainda que.",
  texto="“Mesmo que todos os conselhos digam para eu seguir em frente sozinho, sinto que, por mais feliz que eu seja, sempre falta alguma coisa.”",
  adapt=True)

q(LAG, 6, P,
  "O autor do texto acima empregou uma oração com valor semântico de finalidade. Assinale-a.",
  ["“Confie nas suas forças.”", "“Você é capaz.”", "“...para agir...”", "“Por isso, não tenha medo.”", "“Olhe para dentro de si.”"], "C",
  "Resposta: letra C. A preposição para antes de um verbo indica finalidade, o objetivo de algo. Foi feito para quê? Para agir. Já por isso indica conclusão, e não finalidade.",
  texto="“Você é capaz. Confie nas suas forças. Tudo em você foi feito para agir e vencer. Por isso, não tenha medo. Olhe para dentro de si.”",
  adapt=True)

q(LAG, 8, P,
  "Assinale a alternativa que contém a forma verbal na voz passiva analítica.",
  ["“O bem-estar das sociedades humanas está ligado aos ecossistemas.”",
   "“As áreas úmidas são ambientes fundamentais para o ciclo da água.”",
   "“A grande biodiversidade do país representa um desafio de preservação.”",
   "“Algumas das mais ricas formas de vida marinha são reveladas pelas ilhas vulcânicas do Pacífico.”",
   "“O Brasil hospeda uma das maiores diversidades de flora e fauna do mundo.”"], "D",
  "Resposta: letra D. A voz passiva analítica é formada pelo verbo ser mais o particípio, com o agente da ação: são reveladas pelas ilhas. Quem revela são as ilhas, e a vida marinha sofre a ação. Nas outras frases há verbo de ligação ou voz ativa.",
  adapt=True)

q(LAG, 9, P,
  "As formas verbais “quiseres” e “sentires” expressam uma:",
  ["possibilidade.", "certeza.", "súplica.", "realidade.", "advertência."], "A",
  "Resposta: letra A. Quiseres e sentires estão no futuro do subjuntivo, que é o modo da hipótese, da possibilidade: algo que pode ou não acontecer, como em se tu quiseres, se tu sentires.",
  texto="“Se um dia quiseres mudar de caminho, eu vou entender; e, se sentires saudade, a porta estará aberta.”",
  adapt=True)

q(LAG, 10, P,
  "O conectivo “pois”, no texto acima, introduz uma oração que:",
  ["inicia uma contradição em relação à oração anterior.", "expressa uma condição em relação à oração anterior.",
   "expressa uma alternância em relação à oração anterior.", "evidencia um acréscimo em relação à oração anterior.",
   "justifica uma sugestão declarada na oração anterior."], "E",
  "Resposta: letra E. O pois, nesse caso, explica: ele justifica o que foi dito antes. Primeiro vem a sugestão, educar a vontade, e depois o pois diz o porquê.",
  texto="“Devemos educar a nossa vontade, pois a felicidade depende de cultivar bons pensamentos e de afastar as emoções dolorosas.”",
  adapt=True)

q(LAG, 11, M,
  "Uma empresa que faz entregas de encomendas com motocicletas estabelece a seguinte tabela para calcular o preço a ser cobrado por cada entrega que realiza:\n  • Taxa fixa de R$ 3,50 pelo acionamento do serviço.\n  • Taxa variável de R$ 1,50 por cada quilômetro percorrido desde a central de distribuição até o local da entrega.\nUm cliente, que mora a 12 km da central de distribuição, solicitou a entrega de uma encomenda. O valor total que será cobrado por essa entrega será:",
  ["R$ 15,50", "R$ 18,00", "R$ 21,50", "R$ 24,50", "R$ 26,00"], "C",
  "Resposta: letra C. A parte variável é 12 quilômetros vezes 1 real e 50, que dá 18 reais. Somando a taxa fixa de 3 reais e 50, o total é 21 reais e 50 centavos.")

q(LAG, 12, M,
  "Frações e números decimais são dois exemplos que fazem parte do conjunto dos números racionais. Ocorre que um valor representado na forma de fração pode ser convertido para a sua representação na forma de número decimal, e vice-versa. Os números decimais 0,625 e 0,80, quando convertidos para frações são, respectivamente, iguais a:",
  ["5/8 e 4/5", "5/6 e 4/8", "6/5 e 5/4", "62/5 e 80/10", "8/5 e 4/5"], "A",
  "Resposta: letra A. 0,625 é 625 milésimos; simplificando, dá cinco oitavos. 0,80 é 80 centésimos, que simplificado dá quatro quintos. Para conferir: 5 dividido por 8 dá 0,625, e 4 dividido por 5 dá 0,8.")

q(LAG, 13, M,
  "Tem-se a seguir as operações de adição e subtração entre valores representados na forma de fração:\n  1/2 + 1/6 − 2/5\nAo serem efetuadas as operações, o resultado CORRETO será:",
  ["0/3", "4/15", "2/5", "8/15", "3/4"], "B",
  "Resposta: letra B. O mínimo múltiplo comum de 2, 6 e 5 é 30. Um meio vira 15 trinta avos, um sexto vira 5 trinta avos, e dois quintos viram 12 trinta avos. Então 15 mais 5 menos 12 dá 8 trinta avos, que simplificando fica quatro quinze avos.")

q(LAG, 14, M,
  "O gerente de uma loja reajustou o preço de um produto que estava sendo vendido por R$ 300,00, elevando esse preço em 10%. Dois dias após, percebendo que o produto estava tendo muitas vendas, fez um novo reajuste sobre o preço que o produto estava sendo vendido, dessa vez elevando o seu valor em apenas mais 5%. Assim, após esses dois reajustes, o produto passou a ser vendido por:",
  ["R$ 315,00", "R$ 330,00", "R$ 345,00", "R$ 346,50", "R$ 365,50"], "D",
  "Resposta: letra D. Primeiro aumento: 10 por cento de 300 é 30, e o preço vai para 330. Segundo aumento: 5 por cento de 330 é 16 reais e 50, e o preço vai para 346 reais e 50 centavos. Cuidado: o segundo aumento é sobre o preço novo, e não sobre os 300.")

q(LAG, 15, M,
  "Se o par ordenado (x, y) é a solução do sistema de equações\n  2x + 3y = 4\n  3x + y = 13\nentão o valor de xʸ (x elevado a y) é igual a:",
  ["−5", "−2", "2", "5", "1/25"], "E",
  "Resposta: letra E. Da segunda equação, y é igual a 13 menos 3x. Trocando na primeira: 2x mais 39 menos 9x igual a 4, então x vale 5. Daí y vale 13 menos 15, que é menos 2. Agora, 5 elevado a menos 2 é 1 sobre 25.")

q(LAG, 16, M,
  "A equação do 2º grau que tem como conjunto solução S = {−4, 3} é:",
  ["x² + x – 12 = 0", "x² – 3x + 4 = 0", "x² – 4x + 3 = 0", "2x² – 4x + 6 = 0", "2x² + 4x – 12 = 0"], "A",
  "Resposta: letra A. Se as raízes são menos 4 e 3, a soma é menos 1 e o produto é menos 12. A equação fica: x ao quadrado, menos a soma vezes x, mais o produto. Isso dá x ao quadrado mais x menos 12 igual a zero.")

q(LAG, 17, M,
  "No mês de dezembro os enfeites natalinos tomam conta da cidade. Foi instalado na praça pública um enfeite com luzes coloridas que piscam de forma programada produzindo um bonito efeito. Quando o enfeite é ligado, todas as luzes acendem ao mesmo tempo. Após isso, todas se apagam e as luzes de cada cor acendem individualmente, da seguinte forma: as vermelhas a cada 3 segundos, as verdes a cada 4 segundos e as azuis a cada 6 segundos. Em determinado momento as luzes de todas as cores voltam a acender simultaneamente, repetindo assim o ciclo programado. O tempo decorrido para que as luzes das três cores se acendam simultaneamente, em segundos, é:",
  ["3", "6", "8", "10", "12"], "E",
  "Resposta: letra E. As luzes voltam a acender juntas no mínimo múltiplo comum de 3, 4 e 6, que é 12 segundos.")

q(LAG, 18, M,
  "Deseja-se dividir em quantidades iguais as balas contidas em três caixas. Uma dessas caixas contém 18 balas de chocolate, outra, 27 balas de morango e a terceira, 45 de uva. Na divisão, a quantidade de balas desejada deve ser a maior possível, sem que haja sobras e sem misturar os sabores. Dessa forma, a quantidade de balas que torna possível a divisão da forma desejada é:",
  ["3", "6", "9", "12", "15"], "C",
  "Resposta: letra C. Queremos o maior número que divide 18, 27 e 45 sem sobrar nada. Isso é o MDC, que vale 9.")

q(LAG, 19, M,
  "O processo seletivo para o cargo de auxiliar administrativo conta com a participação de 720 candidatos. Para esse cargo foram oferecidas 12 vagas. Assim, a relação candidatos por vaga é de:",
  ["20", "40", "60", "80", "100"], "C",
  "Resposta: letra C. 720 candidatos divididos por 12 vagas dá 60 candidatos por vaga.")

q(LAG, 20, M,
  "Ao fazer busca em um aplicativo para planejar sua viagem, João foi informado que se for desenvolvida a velocidade média de 80 km/h, dirigindo por 6 horas diárias, a viagem terá a duração de 5 dias. Então João verificou que se mantiver a mesma proporção e dirigir por apenas 4 horas diárias conseguirá cumprir o percurso da viagem em 8 dias se a velocidade média desenvolvida, em km/h, for:",
  ["60", "70", "72", "75", "85"], "D",
  "Resposta: letra D. A distância total é 80 quilômetros por hora, vezes 6 horas, vezes 5 dias, que dá 2.400 quilômetros. Com 4 horas por dia durante 8 dias, são 32 horas. 2.400 dividido por 32 dá 75 quilômetros por hora.")

q(LAG, 21, C,
  "Há no Brasil legislação que garante o atendimento prioritário de algumas pessoas. Assinale a alternativa em que todas as pessoas listadas possuem prioridade de atendimento, nos termos da lei.",
  ["Pessoas com deficiência e pessoas pretas ou pardas.", "Gestantes e pessoas com transtorno do espectro autista.",
   "Pessoas trans e pessoas com mobilidade reduzida.", "Idosos a partir de 55 anos de idade e doadores de sangue.",
   "Cadeirantes e crianças."], "B",
  "Resposta: letra B. Pela lei, têm atendimento prioritário: pessoas com deficiência, pessoas com autismo, idosos a partir de 60 anos, gestantes, lactantes, pessoas com criança de colo, obesos, pessoas com mobilidade reduzida e doadores de sangue. A letra D erra na idade, que é 60 e não 55, e criança sozinha não está na lista.")

q(LAG, 22, C,
  "João está em seu posto de serviço quando percebe um princípio de incêndio em uma das salas de aula da escola onde trabalha. Sendo conhecedor de procedimentos básicos contra incêndios, a atitude CORRETA a ser adotada por João é:",
  ["afastar as pessoas imediatamente do local, fazer uso de extintor de incêndio adequado, acionar o corpo de bombeiros.",
   "pegar o primeiro extintor de incêndio que encontrar e direcionar seu jato para o foco do incêndio, com a finalidade de extinguir o fogo antes que se propague.",
   "retirar todas as pessoas do prédio, manter a observação no local, esperar a extinção natural do foco de incêndio.",
   "priorizar a retirada de objetos de valor que estão na sala de aula e posteriormente acionar o corpo de bombeiros.",
   "reunir todas as pessoas presentes para improvisarem formas de combater o princípio de incêndio."], "A",
  "Resposta: letra A. Primeiro, afastar as pessoas do perigo; depois, usar o extintor certo para aquele tipo de fogo, e chamar os bombeiros. Usar qualquer extintor pode piorar o fogo, e esperar o fogo apagar sozinho ou salvar objetos antes de pessoas está errado.")

q(LAG, 23, C,
  "Um agente de portaria precisa ficar atento a situações diversas que podem ocorrer em seu local de trabalho e nas imediações durante o seu turno de serviço. Em caso de necessidade, é importante conhecer alguns números de telefones de emergência para que o acionamento rápido e correto seja feito. Tem-se os seguintes números de emergência: 190, 192 e 193. Esses números são associados aos seguintes órgãos:\n  ( ) Corpo de Bombeiros\n  ( ) Polícia Militar\n  ( ) SAMU\nA sequência CORRETA que associa os números de emergência aos respectivos órgãos listados é:",
  ["192; 190; 193.", "190; 192; 193.", "190; 193; 192.", "193; 192; 190.", "193; 190; 192."], "E",
  "Resposta: letra E. Corpo de Bombeiros é 193, Polícia Militar é 190, e SAMU é 192. Na ordem pedida: 193, 190 e 192.")

q(LAG, 24, C,
  "Um profissional que trabalha na portaria de uma instituição normalmente é quem mantém o primeiro contato com as pessoas que procuram atendimento nesse local. Por isso, são importantes algumas características por parte desse profissional. Considere as características listadas nos itens a seguir:\n  I. Fluência em vários idiomas: saber falar fluentemente pelo menos cinco idiomas para se comunicar adequadamente com os diversos públicos.\n  II. Apresentação pessoal: ter boa postura em seu local de trabalho e manter seu uniforme em bom estado e corretamente utilizado.\n  III. Boa comunicação: saber falar de forma clara e educada com as pessoas que circulam na instituição.\nAs características exigíveis ao profissional de portaria são as listadas apenas em:",
  ["I.", "II.", "III.", "I e III.", "II e III."], "E",
  "Resposta: letra E. Boa apresentação pessoal e boa comunicação são essenciais para quem atende na portaria. Falar cinco idiomas não é exigência para o cargo.")

q(LAG, 25, C,
  "Qualquer profissional deve manter um comportamento e conduta compatíveis com o ambiente de trabalho. Percebe-se, no entanto, atitudes corretas e incorretas por parte de alguns profissionais no local em que trabalham. Uma atitude INCORRETA adotada por um agente de portaria em seu trabalho é:",
  ["cumprimento dos horários estabelecidos pelos superiores hierárquicos.", "ausentar-se frequentemente de seu posto de serviço.",
   "não se envolver nas conversas particulares mantidas por pessoas que estejam próximas.",
   "permanente atenção às pessoas que circulam no local.", "tratamento formal e cortês às pessoas."], "B",
  "Resposta: letra B. A questão pede a atitude incorreta. Sair do posto de serviço com frequência deixa a portaria desprotegida. As outras alternativas são atitudes corretas.")

q(LAG, 26, C,
  "Um vendedor de livros chegou à portaria da escola e informou que havia agendado uma reunião com a gestora da escola. Para agir corretamente, o porteiro:",
  ["acompanhou o vendedor de livros até a sala da gestora.",
   "informou ao vendedor de livros que não estava sabendo desse agendamento e pediu que ele voltasse em outro dia.",
   "após confirmar o agendamento da reunião encaminhou o vendedor de livros até a sala da gestora sem exigir maiores detalhes a seu respeito.",
   "confirmou que a reunião estava agendada, colheu dados para identificar o vendedor de livros, entregou a ele um crachá de identificação e o encaminhou ao local da reunião.",
   "chamou a gestora da escola até a portaria para fazer a identificação do vendedor de livros para liberar a sua entrada."], "D",
  "Resposta: letra D. O correto é confirmar o agendamento, identificar o visitante, entregar um crachá e encaminhar ao local da reunião. Assim a escola sabe quem entrou e para onde foi.")

q(LAG, 27, C,
  "Uma das formas de fazer a identificação de pessoas é por meio de documentos legalmente emitidos pelos órgãos competentes. Nesse sentido, é considerado um documento público para que o cidadão seja considerado civilmente identificado:",
  ["Certidão de nascimento.", "Registro de Casamento.", "Carteira de estudante.",
   "Carteira de Identificação Funcional.", "Cartão do SUS."], "D",
  "Resposta: letra D. Pela lei de identificação civil, valem como identificação documentos como carteira de identidade, carteira de trabalho, carteira profissional, passaporte e carteira de identificação funcional. Certidão de nascimento, carteira de estudante e cartão do SUS não servem para isso.")

q(LAG, 28, C,
  "Durante uma situação de emergência, a aplicação de técnicas de primeiros socorros pode salvar vidas. Nesse sentido, o engasgo, que é a obstrução total ou parcial das vias aéreas, pode levar a vítima à morte. Percebendo que uma pessoa se engasgou enquanto se alimentava e não está conseguindo respirar, pois a comida está obstruindo suas vias aéreas, uma conduta de primeiros socorros que deve ser adotada é:",
  ["deitar a pessoa e deixar ela tossir livremente para que a comida seja expelida.",
   "fazer a pessoa tomar água para ajudar a comida a descer e assim desobstruir suas vias aéreas.",
   "aplicar a manobra de Heimlich, que é um procedimento de compressões abdominais que ajuda a expelir o objeto obstrutor.",
   "fazer compressões em sua garganta para expelir a comida que está obstruindo a garganta.",
   "soprar fortemente na boca da vítima para que a comida obstrutora possa descer e desobstruir as suas vias aéreas."], "C",
  "Resposta: letra C. Quando a pessoa engasgada não consegue respirar, usa-se a manobra de Heimlich: abraçar por trás e fazer compressões no abdômen, um pouco acima do umbigo, para cima, até o alimento sair. Não se dá água, não se deita a pessoa e não se aperta a garganta.")

q(LAG, 29, C,
  "Havendo uma situação de roubo no interior de uma escola, foi chamada a autoridade policial competente para a adoção das medidas cabíveis. Uma das medidas possíveis é a abordagem de algumas pessoas, que legalmente se dará:",
  ["abordando indistintamente todas as pessoas que estiverem no local.",
   "quando houver fundada suspeita de que o indivíduo esteja de posse dos objetos ilícitos.",
   "somente às pessoas que sejam desconhecidas da direção da escola.",
   "revistando as bolsas de todos os alunos, porém, sem abordagem pessoal.",
   "quando for feita às pessoas apontadas pelo porteiro da escola, que conhece todos os alunos e sabe quem é suspeito."], "B",
  "Resposta: letra B. Pela lei, a busca pessoal só pode ser feita quando houver fundada suspeita de que a pessoa está com objetos ilícitos. Abordar todo mundo sem critério, ou só pela opinião do porteiro, não é permitido.")

q(LAG, 30, C,
  "As relações de trabalho exigem uma série de comportamentos éticos que fazem com que a convivência entre os profissionais seja benéfica, tanto para os próprios profissionais como para o desenvolvimento de seus trabalhos. Como líder de uma equipe, qual comportamento deve ser mantido para que se preserve o respeito entre as partes e a eficiência no trabalho?",
  ["Ser direto na determinação das atribuições e fazer cobranças extremas, além da capacidade de cada liderado, para obter o máximo de eficiência de cada um deles.",
   "Emitir as ordens com clareza devendo para isso elevar o tom de voz, em qualquer ambiente que esteja, para ter certeza se foi compreendido por todos.",
   "Ter capacidade para desenvolver trabalhos em equipe.",
   "Saber comandar sem aceitar opiniões dos subordinados.",
   "Ser simpático com todos os colegas de trabalho e manter com eles vários tipos de brincadeiras durante o horário de expediente para transmitir confiança."], "C",
  "Resposta: letra C. Um bom líder trabalha em equipe, respeita e ouve as pessoas. Cobrar além da capacidade, gritar, não aceitar opiniões ou fazer brincadeiras o tempo todo prejudicam o respeito e a eficiência.")

# =====================================================================
# 4) AGENTE DE PORTARIA – SEDUCE PETROLINA – FACAPE – Edital 32/2023 – 28/05/2023
# =====================================================================
q(S23, 1, P,
  "A conjunção “entretanto”, nesse contexto, evidencia uma relação coesiva de:",
  ["adição.", "alternância.", "adversidade.", "explicação.", "conclusão."], "C",
  "Resposta: letra C. Entretanto é conjunção adversativa, com o mesmo sentido de mas e porém. Ela mostra uma oposição entre a primeira ideia, querer conquistar mais, e a segunda, esquecer o que já tem.",
  texto="“O ser humano sonha em crescer e conquistar cada vez mais. Entretanto, muitas vezes esquece de cuidar do que já tem.”",
  adapt=True)

q(S23, 2, P,
  "Sobre o texto, é CORRETO afirmar que:",
  ["a palavra “social” em “...um movimento social de mobilização...” estabelece com o substantivo “movimento” uma relação de concordância verbal.",
   "a palavra “construída” foi acentuada em desacordo com as regras de acentuação gráfica.",
   "as palavras “lúdica” e “conteúdos” obedecem à mesma regra de acentuação gráfica.",
   "a forma verbal “tenham” foi empregada no plural em “A ideia é que as pessoas tenham acesso...” porque concorda com a palavra “pessoas”.",
   "as vírgulas em “...mudanças climáticas, energias renováveis, descarte de lixo, coleta seletiva, entre outros.” foram empregadas inadequadamente."], "D",
  "Resposta: letra D. O sujeito de tenham é as pessoas, que está no plural, por isso o verbo vai para o plural. Social com movimento é concordância nominal, e não verbal. Construída tem acento correto por causa do hiato. Lúdica é proparoxítona e conteúdos leva acento por causa do hiato, então são regras diferentes. E as vírgulas separam itens de uma enumeração, o que está certo.",
  texto="“O Programa Escola Verde é um movimento social de mobilização das escolas para enfrentar problemas ambientais. Sua página foi construída para divulgar conhecimentos científicos. A ideia é que as pessoas tenham acesso, de forma lúdica e rápida, a conteúdos como mudanças climáticas, energias renováveis, descarte de lixo, coleta seletiva, entre outros.”",
  adapt=True)

q(S23, 3, P,
  "Nessa campanha, cujo tema é a doação de leite materno, predomina a função de linguagem denominada:",
  ["emotiva.", "referencial.", "conativa.", "metalinguística.", "poética."], "C",
  "Resposta: letra C. A campanha fala diretamente com o leitor e tenta convencê-lo, usando verbos no imperativo: seja doadora, faça a diferença. Isso é a função conativa, também chamada de apelativa.",
  texto="[Imagem de campanha]\nSeja doadora de leite materno e faça a diferença na vida de muitas crianças.")

q(S23, 4, P,
  "Com base no texto, compreende-se que:",
  ["a sustentabilidade, através de ações contínuas, visa garantir melhorias na qualidade de vida da população de Petrolina.",
   "as Escolas de Tempo Integral de todo o sertão pernambucano estão desenvolvendo, no ambiente escolar, um projeto ambiental relevante.",
   "temas relacionados a políticas públicas ambientais serão trabalhados apenas nas escolas municipais da zona rural de Petrolina.",
   "o foco do Planejamento Estratégico da Prefeitura de Petrolina é a importância da coleta seletiva de todos os bairros de Petrolina.",
   "a reutilização dos resíduos sólidos tem o objetivo de sensibilizar a comunidade escolar de Petrolina, Lagoa Grande e Afrânio."], "A",
  "Resposta: letra A. O texto diz que a meta é uma cidade mais sustentável, com ações contínuas, para melhorar a qualidade de vida da população. As outras alternativas inventam coisas que o texto não diz: todo o sertão, só a zona rural, ou outras cidades.",
  texto="“O Planejamento Estratégico da Prefeitura de Petrolina tem como meta tornar a cidade mais sustentável, com ações contínuas que buscam melhorar a qualidade de vida da população. As Escolas de Tempo Integral desenvolvem o projeto ‘Petrolina Sustentável’, que trabalha temas como a coleta seletiva e os 3Rs: reduzir, reutilizar e reciclar. O objetivo é sensibilizar a comunidade escolar e toda a população.”",
  adapt=True)

q(S23, 5, P,
  "Sobre o texto é CORRETO afirmar que:",
  ["o texto tem como objetivo orientar e persuadir os homens sobre os diversos problemas de saúde e distúrbios comuns na vida das mulheres.",
   "no trecho “A prevenção da mortalidade materna começa antes mesmo da gravidez, com a consulta de planejamento familiar...” há uma falha referente à grafia de uma palavra.",
   "as palavras “prevenção” e “planejamento” no trecho “A prevenção da mortalidade materna começa antes mesmo da gravidez, com a consulta de planejamento familiar...” são sinônimas.",
   "no fragmento “Além disso, são estabelecidas medidas preventivas, como melhoria da alimentação...”, o coesivo “Além disso” expressa valor de conclusão.",
   "as palavras “prática” e “físicas” são acentuadas por serem proparoxítonas."], "E",
  "Resposta: letra E. Prática e físicas têm a sílaba forte na antepenúltima: prá, ti, ca; fí, si, cas. São proparoxítonas, e toda proparoxítona é acentuada. Além disso indica acréscimo, e não conclusão.",
  texto="“O dia 28 de maio é de extrema importância para as mulheres. A data marca duas lutas para a saúde feminina: o Dia Internacional de Luta Pela Saúde da Mulher e o Dia Nacional de Redução da Mortalidade Materna. Ambos têm como objetivo chamar a atenção e conscientizar a sociedade dos diversos problemas de saúde e distúrbios comuns na vida das mulheres.\nA prevenção da mortalidade materna começa antes mesmo da gravidez, com a consulta de planejamento familiar, em que são identificadas quais são as doenças de base da mulher e como tratá-las. Além disso, são estabelecidas medidas preventivas, como melhoria da alimentação e prática de atividades físicas.”\n(parademinas.mg.gov.br)")

q(S23, 6, P,
  "Assinale a alternativa em que NÃO ocorre desvio no que se refere à ortografia vigente.",
  ["O jovem, normalmente, é despretencioso.",
   "O Brasil conta com grandes reservatórios públicos adequados à pscicultura.",
   "Muitas pessoas, atravez da dor, aprendem as mais sublimes lições.",
   "A leitura de um bom livro é uma extenção da memória e da imaginação.",
   "Apenas uma gota de água pode ser muito desejada em um momento de escassez."], "E",
  "Resposta: letra E. Escassez está escrita certa, com dois esses e z no final. Nas outras, o correto seria despretensioso, com s; piscicultura; através, com s; e extensão, com s.")

q(S23, 7, P,
  "O fenômeno semântico que ocorre entre as palavras “indo” e “vindo” é denominado:",
  ["sinonímia.", "antonímia.", "paronímia.", "homonímia.", "polissemia."], "B",
  "Resposta: letra B. Indo e vindo têm sentidos opostos: ir e vir. Palavras de sentido contrário são antônimas, por isso o fenômeno é a antonímia.",
  texto="“A vida é como o mar: as ondas estão sempre indo e vindo, e nada fica parado no mesmo lugar.”\n(Na prova original o texto era uma letra de canção.)",
  adapt=True)

q(S23, 8, P,
  "A passagem “...que põem à prova a nossa paciência...” faz referência ao termo:",
  ["“objetivos”.", "“obstáculos”.", "“cansaço”.", "“dificuldades”.", "“vitórias”."], "D",
  "Resposta: letra D. O pronome que retoma a palavra que vem logo antes dele: as dificuldades que põem à prova a nossa paciência. Por isso o verbo põem está no plural, concordando com dificuldades.",
  texto="“Para alcançar nossos objetivos, enfrentamos muitos obstáculos. Falta de tempo, falta de dinheiro e excesso de cansaço são algumas das dificuldades que põem à prova a nossa paciência, mas elas fazem as vitórias valerem ainda mais.”",
  adapt=True)

q(S23, 9, P,
  "O elemento coesivo “já que” poderia ser substituído, sem qualquer alteração de sentido, por:",
  ["por mais que.", "ainda que.", "no entanto.", "visto que.", "logo que."], "D",
  "Resposta: letra D. Já que indica causa: explica o motivo. Visto que tem o mesmo sentido, assim como porque e uma vez que. Ainda que e por mais que indicam concessão, e no entanto indica oposição.",
  texto="“Seja grato a quem o ajudou, já que ninguém vence sozinho.”",
  adapt=True)

q(S23, 10, P,
  "O último verso do texto inicia com o conectivo “como”. Esse conectivo sinaliza para o leitor que o autor pretende:",
  ["enquadrar os versos anteriores temporalmente.", "operar uma condição em relação ao verso anterior.",
   "alterar os versos anteriores para uma linha mais contraditória.", "estabelecer uma comparação com o verso anterior.",
   "encaminhar o poema para a sua conclusão."], "D",
  "Resposta: letra D. Aqui o como compara duas coisas parecidas: o fundo agitado do rio e o coração de quem sofre calado. Quando liga dois elementos assim, o como é uma conjunção comparativa.",
  texto="“Os rios são calmos por fora,\nmas guardam correntezas no fundo,\ncomo o coração de quem sofre em silêncio.”\n(Na prova original o texto era um poema.)",
  adapt=True)

q(S23, 11, M,
  "Em determinado momento existem alguns carros no estacionamento de uma escola. Verificou-se que são 12 carros de cor branca, 8 de cor vermelha e 5 de cor cinza. O percentual de carros de cor vermelha que estão nesse estacionamento é igual a:",
  ["20%", "25%", "30%", "32%", "48%"], "D",
  "Resposta: letra D. O total de carros é 12 mais 8 mais 5, que dá 25. Os vermelhos são 8 de 25. 8 dividido por 25 dá 0,32, ou seja, 32 por cento.")

q(S23, 12, M,
  "O senhor João gasta semanalmente R$ 340,00 na compra de medicamentos. De acordo com as notícias veiculadas nos órgãos de imprensa, para o próximo mês, o preço de todos os medicamentos sofrerá um aumento de 12,5%. Se as notícias se confirmarem, o valor que o senhor João vai gastar com a compra de seus medicamentos será:",
  ["R$ 342,50", "R$ 382,50", "R$ 425,00", "R$ 352,50", "R$ 452,50"], "B",
  "Resposta: letra B. 12,5 por cento de 340 é 42 reais e 50. Somando, 340 mais 42 e 50 dá 382 reais e 50 centavos.")

q(S23, 13, M,
  "Uma loja de eletrodomésticos vendeu um fogão por R$ 483,00. Verificou-se com essa venda que obteve um lucro de 15% sobre o respectivo preço de custo. Assim, o preço de custo desse fogão, ou seja, o preço sem o lucro, é igual a:",
  ["R$ 410,55", "R$ 468,00", "R$ 438,00", "R$ 460,00", "R$ 420,00"], "E",
  "Resposta: letra E. Com lucro de 15 por cento, o preço de venda é o custo vezes 1,15. Então o custo é 483 dividido por 1,15, que dá 420 reais. Cuidado: não é só tirar 15 por cento de 483.")

q(S23, 14, M,
  "Na garagem de uma associação de motoristas de transporte por aplicativo existe um reservatório com capacidade para 1,5 m³ de gasolina. A associação vai manter no estoque 10% desse combustível e o restante vai ser dividido de forma igual para abastecer os 45 veículos dessa associação. A quantidade de litros que caberá a cada um deles será:",
  ["40 litros.", "38 litros.", "36 litros.", "34 litros.", "30 litros."], "E",
  "Resposta: letra E. 1 metro cúbico tem 1000 litros, então 1,5 metro cúbico tem 1500 litros. Guardando 10 por cento, que é 150 litros, sobram 1350. Dividindo por 45 veículos, cada um recebe 30 litros.")

q(S23, 15, M,
  "Na distribuição da merenda escolar, uma jarra com 1 litro de suco foi servida para quatro alunos, da seguinte forma: os alunos “A” e “B” colocaram em seus respectivos copos 200 mililitros cada um; o aluno “C” colocou no seu copo 250 mililitros; o aluno “D” serviu-se apenas com 50 mililitros. Após esses quatro alunos terem se servido, a quantidade de suco que ainda resta na jarra é:",
  ["0,3 litros.", "3 mililitros.", "0,03 litros.", "30 mililitros.", "0,003 litros."], "A",
  "Resposta: letra A. Os alunos tiraram 200 mais 200 mais 250 mais 50, que dá 700 mililitros. De 1000 mililitros sobram 300 mililitros, que é o mesmo que 0,3 litro.")

q(S23, 16, M,
  "Na portaria de uma empresa existe um painel eletrônico colocado pela CIPA – Comissão Interna de Prevenção de Acidentes, e em determinado momento o painel exibia a seguinte informação: “Estamos com 4 dias, 15 horas e 10 minutos sem acidentes”. Nesse momento, a quantidade de minutos sem acidentes é igual a:",
  ["1.306", "1.296", "5.760", "6.660", "6.670"], "E",
  "Resposta: letra E. Um dia tem 1440 minutos, então 4 dias são 5760 minutos. 15 horas são 900 minutos. Somando 5760, 900 e 10, dá 6670 minutos.")

q(S23, 17, M,
  "Três estudantes – André, Bianca e Carlos – participaram de uma competição sobre matemática e obtiveram um total de 15 pontos em uma prova quando somadas as notas dos três. Por se tratar de uma competição de matemática, a nota deles foi divulgada da seguinte forma: André obteve um terço da pontuação total; Bianca obteve o equivalente a dois quintos do restante dos pontos e Carlos ficou com a pontuação restante, completando assim a pontuação total obtida por eles. Portanto, pode-se concluir que:",
  ["Carlos obteve a maior pontuação.", "Bianca e Carlos obtiveram a mesma pontuação.",
   "André ficou com 6 pontos.", "Carlos obteve 4 pontos.", "Bianca obteve 5 pontos."], "A",
  "Resposta: letra A. André fez um terço de 15, que é 5. Sobraram 10 pontos. Bianca fez dois quintos de 10, que é 4. Carlos ficou com o resto, 6 pontos. Logo, Carlos teve a maior pontuação.")

q(S23, 18, M,
  "Para a realização de um passeio, do qual participaram 24 estudantes, 8 professores e 2 técnicos administrativos, foi fretado um ônibus por R$ 480,00. Ficou acertado que apenas os estudantes e os professores dividiriam igualmente entre si o valor do frete. Nesse caso, a quantia que cada um deles pagou foi:",
  ["R$ 14,11", "R$ 12,00", "R$ 15,00", "R$ 16,20", "R$ 20,00"], "C",
  "Resposta: letra C. Só estudantes e professores pagaram: 24 mais 8, que dá 32 pessoas. 480 dividido por 32 dá 15 reais para cada um.")

q(S23, 19, M,
  "Uma escola tem 120 alunos matriculados. Esses alunos estão distribuídos em quatro turmas do ensino fundamental, da seguinte forma: um quarto deles são do 6º ano; um quinto, do 7º ano; dois oitavos desses alunos são do 8º ano; os demais são do 9º ano. A quantidade de alunos matriculados no 9º ano é igual a:",
  ["24", "30", "32", "36", "40"], "D",
  "Resposta: letra D. Um quarto de 120 é 30; um quinto de 120 é 24; dois oitavos de 120 é 30. Somando, dá 84 alunos. Então o 9º ano tem 120 menos 84, que dá 36 alunos.")

q(S23, 20, M,
  "Ao efetuarmos a subtração 6.451 – 2.783, obteremos como resultado CORRETO:",
  ["4.332", "4.778", "3.668", "4.668", "3.332"], "C",
  "Resposta: letra C. 6451 menos 2783 dá 3668. Para conferir, 3668 mais 2783 volta a dar 6451.")

q(S23, 21, C,
  "Visando evitar prejuízos e assegurar o bom funcionamento das instituições, é fundamental o investimento em segurança patrimonial. Assinale a alternativa que indica um conceito de segurança patrimonial.",
  ["Conjunto de medidas de prevenção para evitar perdas patrimoniais em empresas, instituições, condomínios e residências.",
   "Algumas medidas adotadas após a verificação de situações de risco de acidentes nos locais de trabalho, para que tais situações não voltem a acontecer.",
   "Conjunto de ações que visam prevenir a ocorrência de acidentes de trabalho e promover a saúde dos funcionários.",
   "Medidas que visam oferecer segurança e que devem ser adotadas somente por empresas que trabalham com segurança de valores.",
   "Conjunto de ações capazes de eliminar para sempre todo e qualquer risco à saúde, ao patrimônio e à agressão ao meio ambiente e às pessoas que atuam nas instituições."], "A",
  "Resposta: letra A. Segurança patrimonial é o conjunto de medidas de prevenção para evitar perdas de patrimônio, em empresas, instituições, condomínios e residências. As letras B e C falam de segurança do trabalho, e nenhuma ação elimina o risco para sempre.")

q(S23, 22, C,
  "Todas as instituições, públicas ou privadas, devem se cercar de medidas de segurança para garantir a continuidade do bom funcionamento e bem-estar das pessoas que trabalham e frequentam essas instituições. Negligenciar os investimentos em segurança patrimonial pode acarretar vários danos, como os listados nas alternativas a seguir, EXCETO:",
  ["Invasão dos sistemas de informática e sequestro de dados por hackers.", "Furtos de objetos ou documentos.",
   "Acesso a pessoas não autorizadas.", "Aumento da produtividade.", "Prejuízos financeiros."], "D",
  "Resposta: letra D. A questão pede o que não é um dano. Aumento da produtividade é algo bom, e não um prejuízo causado pela falta de segurança.")

q(S23, 23, C,
  "O profissional que trabalha na portaria dos estabelecimentos exerce importante papel para a segurança local, pois atua no controle de acesso às diversas pessoas e prestadores de serviço. Sobre esse controle de acesso a pessoas, observe as situações descritas nos itens a seguir:\n  I. Apresenta-se na portaria uma pessoa informando que foi chamada para fazer manutenção dos aparelhos de ar-condicionado. O responsável pela portaria não tinha conhecimento da realização desse serviço, mas sabe que tem um aparelho sem funcionar e, por isso, libera imediatamente a entrada dessa pessoa.\n  II. Um representante comercial tem hora marcada para falar com o diretor de uma empresa. Esse representante comercial se dirige à portaria e se identifica. O responsável pela portaria, que já havia sido informado previamente sobre esse agendamento, interfona para a diretoria e informa que o representante chegou. A diretoria pede que ele entre. Mesmo assim, o responsável pela portaria entrega um crachá de visitante para o representante comercial e libera a sua entrada.\n  III. Um vendedor de livros chega à portaria e pede ao porteiro para entrar no estabelecimento para oferecer seus livros aos funcionários. Observando que ele está bem-vestido e que está com vários exemplares de livros em uma bolsa, conclui que, de fato, se trata de um vendedor de livros e imediatamente libera a sua entrada sem a necessidade de outros meios de identificação.\nAo classificar cada um dos procedimentos descritos nos itens como R (recomendado) ou NR (não recomendado), conclui-se que a sequência CORRETA é, respectivamente:",
  ["R; NR; R.", "R; R; NR.", "NR; NR; NR.", "NR; R; NR.", "NR; R; R."], "D",
  "Resposta: letra D. O item um não é recomendado: ninguém entra sem confirmação e identificação, mesmo dizendo que veio consertar algo. O item dois é recomendado: houve agendamento, identificação, autorização da diretoria e crachá de visitante. O item três não é recomendado: aparência não é identificação.")

q(S23, 24, C,
  "Na portaria de um órgão público existe um claviculário. Esse claviculário serve para que o agente responsável pela portaria coloque de forma organizada:",
  ["correspondências.", "chaves.", "lista telefônica dos funcionários.", "crachás dos visitantes.", "documentação pessoal dos funcionários."], "B",
  "Resposta: letra B. Claviculário é o quadro ou armário próprio para guardar chaves de forma organizada.")

q(S23, 25, C,
  "Observe algumas atitudes de um agente de portaria durante um dia de serviço:\n  I. Passou um longo tempo conferindo mensagens no seu celular, parando somente quando um entregador de encomendas o chamou no portão.\n  II. Permitiu que o entregador de encomendas adentrasse ao estabelecimento para fazer a entrega sem ser identificado, já que era um conhecido seu.\n  III. Manteve atenção permanente durante o seu período de plantão e fez anotações no livro de ocorrências de anormalidades que percebeu durante sua rotina diária.\nSão atitudes CORRETAS desse agente de portaria, apenas as descritas em:",
  ["I.", "II.", "I e II.", "II e III.", "III."], "E",
  "Resposta: letra E. Só o item três está correto: ficar atento e anotar as ocorrências no livro. Ficar muito tempo no celular e deixar alguém entrar sem identificação, mesmo sendo conhecido, são atitudes erradas.")

q(S23, 26, C,
  "Manter comportamentos e atitudes condizentes com o ambiente de trabalho é uma regra básica a ser seguida por todo profissional. Nas alternativas a seguir, assinale a que contém um comportamento INCORRETO por parte de um profissional na instituição em que trabalha.",
  ["Ser um profissional que conhece e cumpre as suas atribuições e responsabilidades.",
   "Respeitar as normas da instituição bem como seus superiores hierárquicos.",
   "Ser um profissional que exige o respeito aos seus direitos, mas que negligencia no cumprimento dos seus deveres.",
   "Evitar a proliferação de “fofocas” dentro do ambiente de trabalho.",
   "Manter respeito pela opinião dos colegas de trabalho."], "C",
  "Resposta: letra C. A questão pede o comportamento incorreto. Cobrar os próprios direitos e não cumprir os deveres é uma atitude errada. As outras alternativas são boas atitudes.")

q(S23, 27, C,
  "Um agente de portaria percebe um incêndio de grandes proporções se alastrando no interior da empresa e necessita acionar o corpo de bombeiros. Esse acionamento pode ser feito pelo número de emergência dos bombeiros, que está indicado CORRETAMENTE na alternativa:",
  ["194", "193", "192", "191", "190"], "B",
  "Resposta: letra B. O número do Corpo de Bombeiros é 193. O 192 é o SAMU, e o 190 é a Polícia Militar.")

q(S23, 28, C,
  "Durante um atendimento de primeiros socorros realizado por equipe do SAMU, o atendente afirmou que a vítima estava com obstrução das vias aéreas. Nesse caso, a vítima está com:",
  ["bloqueio parcial ou completo das vias respiratórias que impede o fluxo de ar.",
   "entupimento de veias que impede a circulação sanguínea.", "obstrução na parte superior do intestino.",
   "contratura involuntária muscular.", "obstrução nas artérias, impedindo a circulação do ar."], "A",
  "Resposta: letra A. Obstrução das vias aéreas é o bloqueio, parcial ou total, do caminho do ar até os pulmões, como acontece no engasgo.")

q(S23, 29, C,
  "No dia a dia da sociedade as pessoas interagem umas com as outras. No local de trabalho, a boa relação entre os funcionários torna o ambiente mais harmônico e, portanto, mais produtivo. Assinale a alternativa que apresenta atitude ou comportamento que é exemplo para um ambiente de trabalho harmônico.",
  ["Tratar com urbanidade os colegas de trabalho e o público em geral.",
   "Numa situação de conflito entre dois colegas de trabalho, tomar partido daquele colega com quem você tem mais afinidade.",
   "Ter a humildade de pedir ajuda quando sentir necessidade, porém, não agir com reciprocidade.",
   "Numa situação de atendimento ao público usar palavras depreciativas.",
   "Diante dos colegas, comprometer-se que irá realizar determinada tarefa, mas na prática não realiza."], "A",
  "Resposta: letra A. Tratar com urbanidade, ou seja, com educação e cortesia, os colegas e o público deixa o ambiente harmônico. As outras alternativas mostram atitudes que prejudicam o ambiente.")

q(S23, 30, C,
  "A relação humana se dá quando existe qualquer tipo de interação entre pessoas. Durante esse processo de interação, pode ocorrer de algumas pessoas agirem com:\n  I. Empatia.\n  II. Arbitrariedade.\n  III. Inveja.\nCada uma das formas de agir citadas anteriormente se relaciona com as descrições a seguir:\n  ( ) Tomar decisões que não acompanham nem dependem de regras ou normas.\n  ( ) Sentir o que uma outra pessoa sente caso estivesse na mesma situação vivenciada por ela.\n  ( ) Desgosto provocado pela felicidade ou prosperidade alheia.\nA sequência CORRETA será:",
  ["II; III; I.", "III; II; I.", "II; I; III.", "I; II; III.", "I; III; II."], "C",
  "Resposta: letra C. Tomar decisões sem seguir regras é arbitrariedade, item dois. Sentir o que o outro sente é empatia, item um. Ficar incomodado com a felicidade dos outros é inveja, item três. A ordem fica dois, um e três.")

# =====================================================================
# 5) AGENTE DE PORTARIA – SEDUCE PETROLINA – FACAPE – Edital 060/2024 – 19/01/2025
# =====================================================================
q(S25, 1, P,
  "Na oração “De acordo com o IBGE...”, o conectivo destacado (“De acordo com”) expressa valor semântico de:",
  ["oposição.", "proporção.", "finalidade.", "conformidade.", "explicação."], "D",
  "Resposta: letra D. De acordo com tem o mesmo sentido de conforme, segundo e consoante. Ele indica conformidade: a informação está de acordo com o que o IBGE diz.",
  texto="“De acordo com o IBGE, bioma é o conjunto de vida vegetal e animal formado por tipos de vegetação parecidos, em uma mesma região, com clima semelhante e uma história de mudanças em comum.”",
  adapt=True)

q(S25, 2, P,
  "O emprego das formas verbais no imperativo, no texto acima, é característica de uma função de linguagem denominada:",
  ["emotiva.", "referencial.", "fática.", "metalinguística.", "conativa."], "E",
  "Resposta: letra E. Os verbos descubra, siga e acredite estão no imperativo, falando diretamente com o leitor para convencê-lo de algo. Essa é a função conativa, também chamada de apelativa.",
  texto="“Descubra o que você ama, siga os seus sonhos e acredite em você mesmo.”",
  adapt=True)

q(S25, 3, P,
  "Nos versos sublinhados (o último verso do Texto 1 e o primeiro verso do Texto 2) foram empregadas, respectivamente, as figuras de linguagem:",
  ["aliteração e metáfora.", "prosopopeia e metáfora.", "antítese e sinestesia.", "metáfora e eufemismo.", "pleonasmo e hipérbato."], "B",
  "Resposta: letra B. A chuva não para de chorar é prosopopeia, ou personificação: chorar é ação humana dada à chuva. A saudade é uma casa vazia é metáfora: uma comparação direta, sem a palavra como.",
  texto="Texto 1:\n“A noite cai devagar sobre o vale,\no vento passa sem fazer barulho,\na chuva não para de chorar.” (verso sublinhado: o último)\n\nTexto 2:\n“A saudade é uma casa vazia\nonde a gente ainda escuta vozes.” (verso sublinhado: o primeiro)\n(Na prova original os textos eram poemas.)",
  adapt=True)

q(S25, 4, P,
  "Sobre a campanha acima, é CORRETO afirmar que:",
  ["a expressão “à fome” estabelece com a palavra “combate” uma relação de regência verbal.",
   "a expressão “à fome” estabelece com a palavra “combate” uma relação de concordância nominal.",
   "a expressão “à fome” estabelece com a palavra “combate” uma relação de regência nominal.",
   "a expressão “à fome” estabelece com a palavra “combate” uma relação de concordância verbal.",
   "a palavra “Ciência” está acentuada inadequadamente."], "C",
  "Resposta: letra C. Combate é um substantivo, um nome, e pede um complemento com preposição: combate a alguma coisa. Quando um nome pede complemento, temos regência nominal. Se fosse um verbo pedindo complemento, seria regência verbal.",
  texto="[Imagem de campanha]\nInstituto Nacional de Ciência e Tecnologia\nCombate à Fome")

q(S25, 5, P,
  "Considerando a norma ortográfica vigente, assinale a alternativa na qual a palavra está INCORRETAMENTE grafada.",
  ["Encharcar.", "Cochichar.", "Previlégio.", "Pretensão.", "Excesso."], "C",
  "Resposta: letra C. O certo é privilégio, com i depois do p, pri, vi, lé, gio. As outras palavras estão escritas corretamente.")

q(S25, 6, P,
  "A ................... é estruturada por verbo transitivo direto, pronome apassivador “se” e sujeito paciente, como ocorre no trecho “Na Floresta Amazônica destacam-se três ecossistemas principais.”\nAssinale a alternativa que preenche CORRETAMENTE a lacuna do conceito acima.",
  ["frase ativa", "frase passiva sintética", "frase reflexiva", "frase passiva analítica", "frase exclamativa"], "B",
  "Resposta: letra B. Verbo mais o pronome se, com sentido passivo, forma a voz passiva sintética: destacam-se três ecossistemas é o mesmo que três ecossistemas são destacados. Repare que o verbo concorda com ecossistemas, que é o sujeito. A passiva analítica usa o verbo ser mais particípio.",
  adapt=True)

q(S25, 7, P,
  "Com base no texto acima, analise as proposições abaixo e, em seguida, assinale a alternativa CORRETA:\n  I. O conectivo “mas” em “...não é sinal de fraqueza, mas de força interior.” expressa valor de adversidade.\n  II. Segundo o texto, perdoar é revidar uma agressão.\n  III. As palavras “elegância” e “altruísmo” estão acentuadas em desacordo com as regras de acentuação gráfica.",
  ["Apenas a proposição I está correta.", "Apenas a proposição II está correta.", "Apenas a proposição III está correta.",
   "Apenas as proposições I e II estão corretas.", "Apenas as proposições II e III estão corretas."], "A",
  "Resposta: letra A. Só a primeira está certa: mas é conjunção adversativa, indica oposição. A segunda está errada, porque perdoar é o contrário de revidar. A terceira está errada: elegância é paroxítona terminada em ditongo, e altruísmo tem acento por causa do hiato no i; as duas estão bem acentuadas.",
  texto="“Perdoar não é sinal de fraqueza, mas de força interior. Quem perdoa mostra elegância diante da ofensa e altruísmo ao desejar o bem de quem errou.”",
  adapt=True)

q(S25, 8, P,
  "Na última oração, “...que oculte a face.”, o coesivo “que” expressa valor semântico:",
  ["que contraria a expressão “proibido o ingresso”.", "com ideia de acréscimo.",
   "que está em conformidade com a palavra “pessoas”.", "que indica um fato hipotético.",
   "que restringe o termo antecedente."], "E",
  "Resposta: letra E. O que é um pronome relativo: ele retoma cobertura e restringe o sentido, dizendo de qual cobertura se trata, apenas a que oculta o rosto. É uma oração adjetiva restritiva.",
  texto="[Imagem de uma placa]\nPROIBIDO O INGRESSO E A PERMANÊNCIA DE PESSOAS UTILIZANDO CAPACETE OU QUALQUER TIPO DE COBERTURA QUE OCULTE A FACE.\n(Lei Estadual nº 14.955/13 – SP)")

q(S25, 9, P,
  "O conceito transcrito acima faz referência:",
  ["às funções da linguagem.", "aos processos de construção sintática.", "aos textos verbais e não verbais.",
   "às figuras de linguagem.", "aos valores semânticos da coordenação."], "D",
  "Resposta: letra D. Recursos que fogem do sentido literal para dar mais expressão ao que se diz são as figuras de linguagem, como a metáfora, a hipérbole e a prosopopeia.",
  texto="“São recursos expressivos que fogem do sentido literal das palavras, pois nem sempre uma ideia precisa ser dita ao pé da letra. Eles dão mais criatividade e emoção à comunicação.”",
  adapt=True)

q(S25, 10, P,
  "O tema abordado neste texto é a felicidade. Para enfatizá-lo, o autor apresenta três modos de vida baseados no livro de Aristóteles. Assinale a alternativa que contém apenas UM desses modos.",
  ["Vida política.", "Ações virtuosas.", "Pensamento e justiça.", "Confiança e honestidade.", "Vida de sonhos e ilusões."], "A",
  "Resposta: letra A. Os três modos de vida citados são a vida do prazer, a vida política e a vida contemplativa. Ações virtuosas, pensamento e justiça aparecem no texto, mas como o caminho para a felicidade, e não como um dos três modos de vida.",
  texto="“No livro Ética a Nicômaco, Aristóteles diz que, para ser feliz, o ser humano deve agir com virtude, guiado pelo pensamento, pela justiça e pela razão. Ele descreve três modos de vida que buscam a felicidade: a vida do prazer, voltada à satisfação dos impulsos; a vida política, ligada às honras, às riquezas e ao reconhecimento dos outros; e a vida contemplativa, a mais elevada, guiada pela razão.”",
  adapt=True)

q(S25, 11, M,
  "Dois adolescentes usaram uma fita métrica para medir suas alturas. Um deles constatou que sua altura foi de 1,60 m e o outro 1,45 m. Essas medidas podem ser representadas em forma de frações, sendo respectivamente iguais a:",
  ["8/5 e 29/20", "16/5 e 7/5", "4/5 e 14/5", "8/10 e 29/10", "4/10 e 14/10"], "A",
  "Resposta: letra A. 1,60 é 160 centésimos, que simplificado dá oito quintos. 1,45 é 145 centésimos, que simplificado dá vinte e nove vinte avos. Confira: 8 dividido por 5 dá 1,6, e 29 dividido por 20 dá 1,45.")

q(S25, 12, M,
  "Dois estudantes, João e Maria, foram submetidos a uma prova de matemática composta por 40 questões. Eles fizeram a prova juntos sendo que João acertou três quintos das questões da prova e Maria acertou um quarto do restante. Sendo assim, o total de questões que os dois juntos acertaram foi:",
  ["16", "24", "28", "32", "34"], "C",
  "Resposta: letra C. Três quintos de 40 é 24, os acertos de João. Restaram 16 questões. Um quarto de 16 é 4, os acertos de Maria. Juntos: 24 mais 4, que dá 28.")

q(S25, 13, M,
  "Sobre dois números naturais A e B, foram dadas as seguintes informações:\n  I. O MMC (mínimo múltiplo comum) deles é igual a 30.\n  II. O MDC (máximo divisor comum) é igual a 5.\n  III. O número A = 10.\nCom base nessas informações é possível concluir que o número B é igual a:",
  ["5", "6", "12", "15", "25"], "D",
  "Resposta: letra D. Existe uma regra: A vezes B é igual ao MMC vezes o MDC. Então 10 vezes B é igual a 30 vezes 5, que dá 150. Logo, B vale 15.")

q(S25, 14, M,
  "Durante três dias consecutivos foram feitos os levantamentos dos preços de uma cesta natalina em um supermercado. Com isso foi possível constatar o aumento no seu preço. No segundo dia desse levantamento verificou-se que o preço da cesta estava R$ 50,00 maior que no primeiro dia; no terceiro dia, o preço havia aumentado R$ 20,00 com relação ao valor do segundo dia. Uma pessoa que adquiriu uma dessas cestas em cada um desses três dias pagou um total de R$ 870,00. Assim, o valor da cesta natalina praticado no primeiro dia desse levantamento foi:",
  ["R$ 250,00", "R$ 280,00", "R$ 300,00", "R$ 320,00", "R$ 340,00"], "A",
  "Resposta: letra A. Chame o preço do primeiro dia de x. No segundo dia, x mais 50; no terceiro, x mais 70. Somando: 3x mais 120 igual a 870. Então 3x é 750, e x vale 250 reais.")

q(S25, 15, M,
  "O conjunto solução da equação do 2º grau x² + 6x + 5 = 0 é formado por duas raízes reais e diferentes. A menor dessas raízes é:",
  ["6", "5", "1", "–1", "–5"], "E",
  "Resposta: letra E. Procure dois números que somam menos 6 e multiplicados dão 5: são menos 1 e menos 5. A menor raiz é menos 5.")

q(S25, 16, M,
  "Uma pessoa comprou 90 brinquedos, entre bolas e carrinhos, para doar às crianças carentes da comunidade. Cada bola foi comprada por R$ 2,00 e cada carrinho por R$ 3,00. Se essa pessoa pagou o total de R$ 220,00 na compra desses brinquedos, então a quantidade de carrinhos que ela comprou foi:",
  ["10", "20", "30", "40", "50"], "D",
  "Resposta: letra D. Se todos os 90 fossem bolas, custariam 180 reais. Sobram 40 reais de diferença. Cada carrinho custa 1 real a mais que a bola, então são 40 carrinhos. Confira: 50 bolas dão 100 reais e 40 carrinhos dão 120, total 220.")

q(S25, 17, M,
  "Normalmente a medição do consumo de água nas residências é feita em m³. Uma pessoa recebeu a cobrança do mês e verificou que em sua residência foram consumidos 18,5 m³ de água. A quantidade de litros de água consumidos foi, portanto, igual a:",
  ["18.500", "1.850", "185", "18,5", "1,85"], "A",
  "Resposta: letra A. Cada metro cúbico tem 1000 litros. Então 18,5 vezes 1000 dá 18.500 litros.")

q(S25, 18, M,
  "Em um jogo de perguntas e respostas na televisão o participante tinha que responder a seguinte pergunta para ganhar o prêmio máximo: “Quantos segundos há em 24 horas?” Se o participante respondeu corretamente e ganhou o prêmio máximo, então a resposta dada por ele foi:",
  ["14.400", "56.800", "86.400", "144.000", "864.000"], "C",
  "Resposta: letra C. Uma hora tem 3600 segundos. 24 vezes 3600 dá 86.400 segundos.")

q(S25, 19, M,
  "É comum nos dias de fim de ano as pessoas se reunirem em grupo para formar um “bolão” e apostar na loteria, tentando com isso ganhar um bom prêmio em dinheiro. Três amigos formaram um “bolão” para apostar em uma loteria. Cada um deles contribuiu respectivamente com R$ 40,00, R$ 45,00 e R$ 55,00. Com o valor total que eles arrecadaram, fizeram a aposta. No dia do sorteio verificaram que foram contemplados e ganharam o prêmio total de R$ 280.000,00. Se eles dividiram o valor do prêmio entre eles, de forma diretamente proporcional à quantia que cada um investiu no “bolão”, então a diferença entre o maior e o menor valor recebido pelos amigos foi:",
  ["R$ 8.000,00", "R$ 9.000,00", "R$ 11.000,00", "R$ 20.000,00", "R$ 30.000,00"], "E",
  "Resposta: letra E. Juntos eles apostaram 140 reais. 280 mil dividido por 140 dá 2 mil reais para cada real apostado. Quem pôs 55 recebeu 110 mil; quem pôs 40 recebeu 80 mil. A diferença é 30 mil reais.")

q(S25, 20, M,
  "Uma pessoa tinha um boleto de cobrança para pagar no valor de R$ 450,00. Pagando rigorosamente na data do vencimento não há acréscimos. Pagando com atraso, é feita a cobrança de juros de forma simples, com taxa de 0,1% ao dia. Se a pessoa pagou o boleto com 15 dias de atraso, então o valor total que ela pagou foi:",
  ["R$ 417,50", "R$ 456,75", "R$ 465,57", "R$ 517,50", "R$ 675,00"], "B",
  "Resposta: letra B. 0,1 por cento de 450 é 45 centavos por dia. Em 15 dias, são 6 reais e 75 de juros. Somando, 450 mais 6,75 dá 456 reais e 75 centavos.")

q(S25, 21, C,
  "Uma das atribuições do agente de portaria que trabalha em uma escola é o controle de acesso das pessoas ao ambiente escolar. Após a entrada dos alunos e de todas as pessoas que trabalham em uma escola, os portões são fechados e apresentam-se à portaria alguns visitantes informando que estão com uma reunião agendada com a direção da escola. Assinale, dentre as alternativas a seguir, a que contém a atitude correta a ser adotada por um agente de portaria:",
  ["Confirmar junto à direção ou outro servidor responsável se há agendamento e, uma vez confirmado, solicitar a identificação dos visitantes liberando a entrada deles em seguida.",
   "Imediatamente deve liberar a entrada dos visitantes para que não haja atraso na reunião.",
   "Informar aos visitantes que não está sabendo do agendamento dessa reunião e pedir que eles voltem outro dia.",
   "Pedir que os visitantes aguardem o próximo horário de abertura dos portões para que possam entrar.",
   "Solicitar que outra pessoa fique na portaria para que possa acompanhar os visitantes até o local da reunião."], "A",
  "Resposta: letra A. O correto é confirmar o agendamento com a direção, identificar os visitantes e só então liberar a entrada. Liberar direto, mandar embora ou deixar o posto para acompanhar não são atitudes corretas.")

q(S25, 22, C,
  "Em uma escola sempre há uma grande quantidade de alunos. Por conta disso o agente de portaria deve ficar sempre atento, principalmente nos horários de entrada e saída de alunos na escola. Coloque-se no contexto em que você é um agente de portaria em uma escola e os alunos estão no horário de entrada. Como você deve proceder em seu posto de trabalho?",
  ["Ficar atento à parte interna e externa da escola evitando, inclusive, cumprimentar os alunos para não tirar sua atenção.",
   "Manter sua atenção à entrada dos alunos e recepcioná-los de forma cordial.",
   "Manter a atenção total à parte interna da escola, uma vez que a parte externa não é sua atribuição.",
   "Para evitar atos criminosos no interior da escola, revistar as mochilas de todos os alunos.",
   "Se for uma escola somente de ensino infantil não há muito o que se preocupar pois os próprios pais das crianças são os responsáveis."], "B",
  "Resposta: letra B. Na entrada, o agente de portaria deve ficar atento a quem entra e receber os alunos com cordialidade. Deixar de cumprimentar, ignorar a parte externa ou revistar todas as mochilas não são atitudes adequadas.")

q(S25, 23, C,
  "Você é um agente de portaria em uma escola e no horário de aula chega até você um aluno informando que recebeu uma ligação urgente dos pais e precisa sair imediatamente. Nesse caso é correto que você:",
  ["permita a saída imediata do aluno para atender à emergência familiar.",
   "vá com o aluno até a casa dele para auxiliar no atendimento da emergência.",
   "comunique a situação à coordenação ou direção para que as providências adequadas sejam tomadas.",
   "repreenda o aluno e faça com que ele volte à sala de aula.",
   "não dê importância ao que o aluno falou pois sabe que os alunos sempre inventam desculpas para fugir das aulas."], "C",
  "Resposta: letra C. O porteiro não decide sozinho a saída de um aluno. Ele deve avisar a coordenação ou a direção, que vão confirmar com a família e tomar as providências.")

q(S25, 24, C,
  "O controle de acesso de veículos ao interior de um estabelecimento faz parte das atividades diárias de um agente de portaria. Uma forma de estabelecer o controle dos veículos que entram em um estabelecimento é:",
  ["anotar as placas de todos os veículos.",
   "fazer a contagem dos veículos para saber quantos entraram e quantos saíram do estabelecimento.",
   "identificar os lugares onde cada veículo ficou estacionado enquanto esteve no interior do estabelecimento.",
   "recolher as chaves de todos os veículos.",
   "separar o local que cada veículo vai estacionar de acordo com as cores e modelos de cada um."], "A",
  "Resposta: letra A. Anotar a placa identifica cada veículo que entrou. Só contar os carros não diz quais entraram, e recolher chaves ou separar por cor não é controle de acesso.")

q(S25, 25, C,
  "É o conjunto de medidas preventivas que podem ser adotadas para evitar perdas patrimoniais em empresas, instituições, condomínios e residências. O conceito acima refere-se à segurança:",
  ["pública.", "privada.", "eletrônica.", "cibernética.", "patrimonial."], "E",
  "Resposta: letra E. Medidas de prevenção para evitar perdas de patrimônio é a definição de segurança patrimonial.")

q(S25, 26, C,
  "Proteger o patrimônio não significa apenas proteger seus bens. Medidas de proteção e segurança devem estar presentes em todas as instituições, sejam elas públicas ou privadas. Muitas são as consequências para uma instituição que adota medidas de segurança patrimonial; dentre elas, o que se busca é evitar:",
  ["que haja redução nos custos dos seus serviços.",
   "que pessoas, mesmo autorizadas, tenham acesso às instalações.",
   "a proteção de objetos ou documentos sigilosos.",
   "a invasão dos sistemas informatizados da empresa.",
   "toda e qualquer forma de roubo ou furto dentro ou fora da instituição."], "D",
  "Resposta: letra D. A segurança patrimonial também protege informações, então busca evitar a invasão dos sistemas da empresa. A letra E exagera ao falar de toda e qualquer forma de roubo, até fora da instituição, e as outras dizem o contrário do objetivo da segurança.")

q(S25, 27, C,
  "Em um dia de serviço o agente de portaria vivencia muitas situações distintas. Por isso, o agente de portaria precisa estar preparado para agir conforme a ocasião exige. Durante o seu plantão, um agente de portaria:\n  I. Fechou as portas da sua guarita de segurança para assistir a um jogo de futebol que estava passando na televisão.\n  II. Aproveitou que o movimento estava calmo e permaneceu um longo tempo acessando as redes sociais com o seu celular.\n  III. Ao encerrar o seu turno de trabalho informou ao seu sucessor sobre todas as anormalidades percebidas, além de ter feito as devidas anotações no livro de ocorrências.\nAs atitudes corretas do agente de portaria são as descritas apenas em:",
  ["I.", "II.", "III.", "I e II.", "II e III."], "C",
  "Resposta: letra C. Só o item três está certo: passar ao colega do próximo turno tudo o que aconteceu e registrar no livro de ocorrências. Assistir televisão de porta fechada e ficar nas redes sociais tiram a atenção do serviço.")

q(S25, 28, C,
  "O agente de portaria de uma escola necessita conhecer bem o local em que trabalha. Assim, para fazer uma inspeção eficiente do prédio em que trabalha, esse agente:\n  I. conhece todos os lugares onde estão os disjuntores de energia elétrica.\n  II. sabe onde fica a sala de monitoramento eletrônico.\n  III. sabe fazer a manutenção técnica dos computadores para os casos de necessidade em que haja pane.\nOs conhecimentos que o agente de portaria necessita para que possa fazer a correta inspeção no seu local de trabalho estão descritos apenas em:",
  ["I.", "II.", "III.", "I e II.", "II e III."], "D",
  "Resposta: letra D. Saber onde ficam os disjuntores e a sala de monitoramento ajuda o agente a inspecionar o prédio e a agir numa emergência. Consertar computadores é trabalho do técnico de informática.")

q(S25, 29, C,
  "Em uma escola houve um princípio de incêndio. Após usar corretamente os extintores de incêndio, um agente de portaria percebeu que ainda havia focos de fogo em algumas partes da escola e que algumas pessoas necessitavam de atendimento médico. Assim, esse agente de portaria acionou o corpo de bombeiros e o SAMU, ligando respectivamente para os seguintes números de emergência:",
  ["191 e 193.", "193 e 192.", "190 e 192.", "190 e 191.", "181 e 182."], "B",
  "Resposta: letra B. Bombeiros é 193 e SAMU é 192. O 190 é a Polícia Militar.")

q(S25, 30, C,
  "O local de trabalho não é algo individual. É compartilhado por várias pessoas que trabalham no mesmo lugar. Por isso, harmonia e um bom relacionamento são necessários para que todos consigam desempenhar bem suas atividades. Um ambiente de trabalho em que as pessoas se relacionam bem colabora para:",
  ["prejudicar a saúde mental do trabalhador.", "incentivar a competição entre os colegas.",
   "difundir as desavenças entre as pessoas.", "afastar os colegas que exercem funções diferentes.",
   "melhorar a produtividade."], "E",
  "Resposta: letra E. Quando as pessoas se dão bem no trabalho, todos colaboram e o serviço rende mais: melhora a produtividade. As outras alternativas são consequências ruins.")

# =====================================================================
# 6) AGENTE DE PORTARIA – PREFEITURA DE ANDORINHA/BA – FACAPE – Edital 001/2026 – 15/03/2026
# =====================================================================
q(AND, 1, P,
  "No título da capa de livro acima, a palavra “corações” funciona como:",
  ["adjetivo.", "advérbio.", "pronome.", "preposição.", "substantivo."], "E",
  "Resposta: letra E. Corações dá nome a algo e vem acompanhada do pronome nossos. Palavra que dá nome a seres e coisas é substantivo.",
  texto="[Imagem da capa de um livro]\nTítulo: “Nossos corações brincam de telefone sem fio”")

q(AND, 2, P,
  "Com base nos textos acima, é CORRETO afirmar que:",
  ["a palavra “excesso” está grafada inadequadamente.", "a palavra “cérebro” está acentuada inadequadamente.",
   "a palavra “minha” foi empregada como pronome possessivo.", "a palavra “imaginação” foi empregada como adjetivo.",
   "a palavra “medo” foi empregada como advérbio."], "C",
  "Resposta: letra C. Minha indica de quem é a imaginação: a imaginação é minha. Palavra que indica posse é pronome possessivo. Excesso está bem escrita, cérebro está bem acentuada por ser proparoxítona, e imaginação e medo são substantivos.",
  texto="Texto 1: “Vivemos em um tempo de excesso de informações, todas brigando por espaço no cérebro das pessoas.”\nTexto 2: “Os livros alimentavam a minha imaginação e me ajudavam a não ter medo do desconhecido.”",
  adapt=True)

q(AND, 3, P,
  "Sobre o texto acima é CORRETO afirmar que toda profissão:",
  ["pode ser exercida por qualquer cidadão.", "deve ser exercida por profissionais especializados.",
   "pode ser exercida exclusivamente por homens.", "pode ser exercida exclusivamente por mulheres.",
   "deve ser exercida exclusivamente por idosos."], "B",
  "Resposta: letra B. O texto diz que profissão é uma atividade especializada, exercida por um profissional. As outras alternativas falam de coisas que o texto não diz, como só homens, só mulheres ou só idosos.",
  texto="“Profissão é um trabalho ou atividade especializada dentro da sociedade, geralmente exercida por um profissional.”")

q(AND, 4, P,
  "Segundo o texto, a autora:",
  ["afirma que ideais, sonhos e esperanças sempre serão prioridade para as pessoas.",
   "abandona seus ideais por causa da dura realidade da vida.",
   "revela que todos os ideais são absurdos e impraticáveis.",
   "apega-se aos seus ideais por acreditar que as pessoas são boas de coração.",
   "mostra-se extremamente pessimista e deslocada dentro da sociedade em que vive."], "D",
  "Resposta: letra D. A autora diz que, mesmo com a realidade difícil, não desiste dos seus ideais, porque ainda acredita que as pessoas são boas de coração.",
  texto="“Às vezes a realidade parece esmagar nossos sonhos, e meus ideais parecem até impossíveis. Mesmo assim, não desisto deles, porque ainda acredito que as pessoas são boas de coração.”",
  adapt=True)

q(AND, 5, P,
  "A palavra “inapreensível”, empregada no texto acima, é acentuada porque é:",
  ["paroxítona terminada em “l”.", "proparoxítona.", "paroxítona terminada em “vel”.",
   "paroxítona terminada em “avel”.", "paroxítona terminada em “el”."], "A",
  "Resposta: letra A. Inapreensível tem a sílaba forte em ssí, que é a penúltima, então é paroxítona. E as paroxítonas terminadas em l levam acento, como fácil, útil e possível.",
  texto="“A felicidade parece inapreensível: quando achamos que a seguramos, ela já escapou.”",
  adapt=True)

q(AND, 6, P,
  "O texto não verbal acima faz parte de uma campanha bastante divulgada no Brasil. Trata-se de:",
  ["“Saúde Mental”.", "“Doação de Medula Óssea”.", "“Violência contra as Mulheres”.",
   "“Prevenção do Câncer de Mama”.", "“Segurança no Trabalho”."], "C",
  "Resposta: letra C. A imagem mostra uma mulher se protegendo, com a mão aberta à frente, num gesto de pare. Esse é o símbolo das campanhas contra a violência à mulher.",
  texto="[Imagem sem palavras: ilustração de uma mulher com o rosto virado, protegendo-se, com a mão aberta estendida para a frente, num gesto de “pare”.]")

q(AND, 7, P,
  "Considerando o texto acima, pode-se concluir que nele:",
  ["a palavra “ressentimentos” deve ser grafada com “c” e não com “ss”.",
   "a palavra “prejudiciais” foi empregada como verbo.",
   "a palavra “mágoa” está com erro de grafia.",
   "a palavra “cardíacos” está acentuada por ser paroxítona terminada em ditongo.",
   "a palavra “injustiças” foi empregada como substantivo."], "E",
  "Resposta: letra E. Injustiças dá nome a algo e vem depois da preposição de: vítima de injustiças. É substantivo. Ressentimentos e mágoa estão bem escritas, prejudiciais é adjetivo, e cardíacos é proparoxítona.",
  texto="“Guardar ressentimentos é comum, mas pode fazer mal à saúde. A mágoa constante deixa o corpo em alerta e traz efeitos prejudiciais, como batimentos cardíacos acelerados. Com o tempo, a pessoa pode passar a se ver como vítima de injustiças.”",
  adapt=True)

q(AND, 8, P,
  "Sobre o texto acima, assinale a alternativa CORRETA.",
  ["As formas verbais “procurei” e “estava” foram empregadas no mesmo tempo verbal.",
   "A palavra “entre” foi empregada como preposição.",
   "A palavra “epiderme” pertence ao grupo dos adjetivos.",
   "A palavra “cor” deveria estar acentuada graficamente.",
   "A palavra “sua” pertence ao grupo dos advérbios."], "B",
  "Resposta: letra B. Entre liga palavras e indica posição: entre as pessoas. É uma preposição. Procurei está no pretérito perfeito e estava no imperfeito, epiderme é substantivo, cor não tem acento, e sua é pronome possessivo.",
  texto="“Procurei meu irmão entre as pessoas da feira. Ele estava perto da barraca, com a sua camisa de cor azul, protegendo a epiderme do sol.”\n(Na prova original o texto era um poema.)",
  adapt=True)

q(AND, 9, P,
  "Assinale a alternativa cuja palavra em MAIÚSCULAS está inadequadamente grafada.",
  ["“Quem subestima os outros costuma ser PRAZEIROSAMENTE surpreendido.”",
   "“No jardim, uma AÇUCENA branca floresceu entre as pedras.”",
   "“A ABSTENÇÃO de votos foi alta nesta eleição.”",
   "“Não deixe seu coração ENRIJECER com as dificuldades.”",
   "“A leitura é IMPRESCINDÍVEL para a formação de uma pessoa.”"], "A",
  "Resposta: letra A. O certo é prazerosamente, sem o i: vem de prazer e prazeroso. As outras palavras, açucena, abstenção, enrijecer e imprescindível, estão escritas corretamente.",
  adapt=True)

q(AND, 10, P,
  "Sobre as frases acima, assinale a alternativa CORRETA.",
  ["Na frase 1, a forma verbal “mudou” está no modo imperativo.",
   "Na frase 2, a palavra “esperança” é uma forma verbal.",
   "Na frase 3, a palavra “amor” tem a função de adjetivo.",
   "Na frase 4, a forma verbal “segura” está no modo indicativo.",
   "Na frase 5, a palavra “estímulo” está acentuada inadequadamente."], "D",
  "Resposta: letra D. Quem lê segura o mundo: o verbo segura afirma um fato, então está no modo indicativo, presente. Mudou também é indicativo, e não imperativo; esperança e amor são substantivos; e estímulo é proparoxítona, bem acentuada.",
  texto="1. “A leitura mudou a minha vida.”\n2. “Ler é ter esperança.”\n3. “Leia com amor.”\n4. “Quem lê segura o mundo nas mãos.”\n5. “Ler é um estímulo para a mente.”",
  adapt=True)

q(AND, 11, M,
  "Indique nas alternativas a seguir a que contém a fração que representa as partes destacadas em cor escura na figura:\n  ■ ■ ■ □ □ □ □ □\n(a figura tem 8 partes iguais, 3 delas pintadas de escuro)",
  ["8/5", "3/5", "8/3", "3/8", "5/3"], "D",
  "Resposta: letra D. A figura tem 8 partes iguais, que é o denominador, embaixo. 3 estão pintadas, que é o numerador, em cima. A fração é três oitavos.")

q(AND, 12, M,
  "Na compra de um objeto que está sendo vendido por R$ 35,00, é feito o pagamento com uma transferência via PIX. O comprador somente tinha em sua conta, antes do pagamento, a importância de R$ 68,00. Portanto, após o pagamento da compra, o valor restante do seu saldo em conta será:",
  ["R$ 23,00", "R$ 33,00", "R$ 43,00", "R$ 44,00", "R$ 46,00"], "B",
  "Resposta: letra B. 68 menos 35 dá 33 reais.")

q(AND, 13, M,
  "Para presentear 35 crianças com 4 bombons de chocolate para cada uma, a senhora Maria comprou três pacotes dos bombons contendo 40 unidades cada. Portanto, para fazer a distribuição dos chocolates da forma como deseja, a senhora Maria precisa adquirir mais:",
  ["10 bombons.", "15 bombons.", "20 bombons.", "25 bombons.", "30 bombons."], "C",
  "Resposta: letra C. Ela precisa de 35 vezes 4, que dá 140 bombons. Comprou 3 vezes 40, que dá 120. Faltam 20 bombons.")

q(AND, 14, M,
  "João montou sua banca de venda de frutas na praça da cidade e permaneceu fazendo as suas vendas durante 4 dias. As vendas se deram da seguinte forma:\n  • 1º dia: 25 unidades.\n  • 2º dia: 38 unidades.\n  • 3º dia: 40 unidades.\n  • 4º dia: 15 unidades.\nNesses quatro dias, a quantidade de unidades de frutas que João vendeu foi:",
  ["115", "118", "128", "130", "138"], "B",
  "Resposta: letra B. Somando 25, 38, 40 e 15, o total é 118 frutas.")

q(AND, 15, M,
  "Em um posto de saúde há 35 pessoas aguardando para serem atendidas. Se cinco sétimos dessas pessoas foram atendidas e não se encontram mais no posto, a quantidade de pessoas que ainda estão aguardando atendimento é:",
  ["8", "10", "12", "15", "25"], "B",
  "Resposta: letra B. Um sétimo de 35 é 5, então cinco sétimos são 25 pessoas atendidas. Ficaram 35 menos 25, que dá 10 pessoas.")

q(AND, 16, M,
  "Um estudante mora em um local que fica próximo da escola onde estuda. São 2,5 km de sua casa até a escola. Então, ao sair de casa para ir à escola e voltar para a sua casa, a quantidade de km que esse estudante percorre é:",
  ["3", "4", "5", "6", "7"], "C",
  "Resposta: letra C. Ida e volta: 2,5 mais 2,5, que dá 5 quilômetros.")

q(AND, 17, M,
  "As 6 professoras que trabalham juntas em uma escola foram a uma lanchonete. Comeram alguns lanches de modo que o valor total da conta cobrado pela lanchonete foi R$ 80,70. Se elas vão dividir a conta igualmente, a quantia que cada uma delas irá pagar é:",
  ["R$ 13,45", "R$ 14,55", "R$ 15,45", "R$ 16,70", "R$ 17,85"], "A",
  "Resposta: letra A. 80 reais e 70 dividido por 6 dá 13 reais e 45 centavos. Para conferir, 13,45 vezes 6 dá 80,70.")

q(AND, 18, M,
  "A senhora Maria estava no supermercado e comprou produtos de limpeza no valor total de R$ 27,45. Na hora de fazer o pagamento no caixa, ela pagou com duas notas de R$ 20,00. Assim, o valor que a senhora Maria receberá de troco será:",
  ["R$ 10,25", "R$ 11,85", "R$ 12,55", "R$ 15,15", "R$ 18,55"], "C",
  "Resposta: letra C. Duas notas de 20 dão 40 reais. 40 menos 27 e 45 dá 12 reais e 55 centavos de troco.")

q(AND, 19, M,
  "Ao ser efetuada a operação 1/3 + 2/5, o resultado CORRETO obtido será:",
  ["11/15", "3/8", "8/3", "4/15", "15/11"], "A",
  "Resposta: letra A. O mínimo múltiplo comum de 3 e 5 é 15. Um terço vira 5 quinze avos, e dois quintos viram 6 quinze avos. Somando, 11 quinze avos. Cuidado: não se somam os denominadores.")

q(AND, 20, M,
  "A forma simplificada da multiplicação das frações 3/4 × 8/5 é:",
  ["8/5", "5/6", "8/3", "3/4", "6/5"], "E",
  "Resposta: letra E. Na multiplicação, multiplica-se em cima com em cima e embaixo com embaixo: 3 vezes 8 dá 24, e 4 vezes 5 dá 20. 24 vinte avos, simplificando por 4, dá seis quintos.")

q(AND, 21, C,
  "Todo aquele que exerce cargo ou função no serviço público deve nortear suas ações em princípios morais. Nesse sentido, o servidor público deve sempre observar seus direitos e as suas obrigações legais. Sendo assim, é vedado aos servidores públicos:",
  ["prejudicar deliberadamente a reputação de outros servidores ou de cidadãos que deles dependam.",
   "tratar cuidadosamente os usuários dos serviços, aperfeiçoando o processo de comunicação e contato com o público.",
   "facilitar a fiscalização de todos os atos ou serviços por quem de direito.",
   "apresentar-se ao trabalho com vestimentas adequadas ao exercício da função.",
   "manter-se atualizado com as instruções e as normas de serviço."], "A",
  "Resposta: letra A. Vedado quer dizer proibido. Prejudicar de propósito a reputação de colegas ou de cidadãos é proibido pelo código de ética do servidor. As outras alternativas são deveres do servidor, e não proibições.")

q(AND, 22, C,
  "O comportamento individual e a qualificação das pessoas que trabalham em um setor público interferem na qualidade e eficiência dos seus serviços. Assim, exige-se que o agente de portaria de uma escola:\n  I. Tenha boa capacidade de comunicação, devendo para isso ser capaz de se comunicar em pelo menos dois idiomas, além da língua portuguesa.\n  II. Apresente-se com o uniforme completo e em bom estado de uso.\n  III. Habilidade para atendimento, vigilância e organização.\nEstá CORRETO o que se afirma apenas em:",
  ["I.", "II.", "III.", "I e II.", "II e III."], "E",
  "Resposta: letra E. Uniforme completo e em bom estado, e habilidade para atender, vigiar e organizar são exigências do cargo. Falar outros idiomas não é exigido do agente de portaria.")

q(AND, 23, C,
  "No que se refere a situações de segurança ou perigo no local de trabalho, considere os seguintes comportamentos de um servidor em seu posto de serviço:\n  I. No local de trabalho há armas de fogo sobre a mesa. O agente de portaria colocou as armas no armário especificamente destinado às armas.\n  II. Na falta de energia elétrica na guarita de segurança, puxou de outro prédio uma ligação provisória com um fio de extensão, e ligou todos os aparelhos elétricos nesse fio.\n  III. Ao perceber que os extintores de incêndio estavam vazios, alertou todos os demais servidores e solicitou ao setor responsável a imediata substituição dos extintores.\nAo ser feita a classificação das atitudes adotadas pelo servidor, descritas em cada item, como S para atitude de segurança ou P para atitude de perigo, teremos, respectivamente:",
  ["P, P, S.", "P, S, P.", "S, P, S.", "S, S, P.", "S, S, S."], "C",
  "Resposta: letra C. Guardar as armas no armário próprio é segurança. Puxar fio de outro prédio e ligar tudo numa extensão é perigo, pode dar curto e incêndio. Avisar e pedir a troca dos extintores vazios é segurança. Fica S, P, S.")

q(AND, 24, C,
  "Ao verificar que havia uma situação de emergência, após a colisão entre dois veículos, da qual resultaram pessoas feridas bem como um princípio de incêndio em um dos veículos, um cidadão usou seu telefone celular para acionar o socorro do SAMU, o Corpo de Bombeiros e a Polícia Militar, por meio dos respectivos telefones de emergência, que são:",
  ["190, 191, 192.", "192, 193, 190.", "198, 193, 190.", "193, 192, 191.", "191, 192, 190."], "B",
  "Resposta: letra B. SAMU é 192, Corpo de Bombeiros é 193 e Polícia Militar é 190.")

q(AND, 25, C,
  "Durante uma reportagem em um telejornal, o apresentador afirmou que uma pessoa foi detida por ter praticado um roubo em uma residência. Nesse caso, a pessoa detida, para a prática do roubo:",
  ["utilizou-se de arma de fogo fazendo grave ameaça às vítimas.",
   "roubou os objetos da residência sem que as pessoas percebessem no momento do roubo.",
   "aproveitou o momento em que os moradores não estavam na residência.",
   "se fez passar por agente de saúde para ganhar a confiança dos moradores e entrar na residência, e assim cometer o roubo de forma discreta.",
   "percebeu que o portão estava aberto e por não ter qualquer pessoa olhando, entrou e levou para si um objeto de valor."], "A",
  "Resposta: letra A. Roubo é tirar algo de alguém com violência ou grave ameaça, como usar uma arma. Quando a pessoa leva algo sem ninguém ver, sem violência, é furto, e não roubo.")

q(AND, 26, C,
  "O edital de um concurso público exige que o candidato apresente um documento oficial de identificação com foto para ter acesso à sala de provas. NÃO é considerado um documento oficial de identificação:",
  ["Carteira Nacional de Habilitação.", "Carteira de Identidade.", "Carteira de Identificação Funcional.", "Cartão do SUS.", "Passaporte."], "D",
  "Resposta: letra D. O cartão do SUS não tem foto e não serve como documento de identificação. Habilitação, identidade, identificação funcional e passaporte são documentos oficiais com foto.")

q(AND, 27, C,
  "O profissional que exerce suas atividades como agente de portaria de um órgão público deve adotar condutas compatíveis com as suas responsabilidades. Considere o agente de portaria que durante o seu turno de trabalho:\n  I. Dedicou atenção total à área interna do prédio em que trabalha, bem como às imediações.\n  II. Não falou com as pessoas que entraram ou saíram do prédio para não desviar sua atenção.\n  III. Manteve postura corporal que transmitiu confiança para as pessoas que transitam pelo local.\nConsidera-se conduta compatível com o trabalho apenas o que se afirma em:",
  ["I.", "II.", "III.", "I e III.", "II e III."], "D",
  "Resposta: letra D. Ficar atento dentro e em volta do prédio e manter uma postura que passa confiança são condutas corretas. Não falar com as pessoas está errado: o porteiro deve atender com educação quem entra e sai.")

q(AND, 28, C,
  "Algumas pessoas possuem legalmente o direito de atendimento prioritário em bancos e supermercados, por exemplo. Das pessoas listadas nas alternativas a seguir, NÃO têm direito a atendimento prioritário:",
  ["Gestantes.", "Pessoas com transtorno do espectro autista.",
   "Doadores de sangue, mediante apresentação de comprovante de doação, com validade de 2 anos.",
   "Pessoas obesas.", "Pessoas com deficiência."], "C",
  "Resposta: letra C. Doadores de sangue têm prioridade, mas o comprovante de doação vale por 120 dias, e não por 2 anos. Por causa desse prazo errado, a alternativa C é a resposta. Gestantes, autistas, obesos e pessoas com deficiência têm prioridade.")

q(AND, 29, C,
  "Um ambiente de trabalho no qual todas as pessoas mantêm entre si um bom relacionamento colabora para, dentre outras coisas, melhorar a qualidade dos serviços. Comportamentos como:\n  I. Propagar boatos a respeito de outros colegas.\n  II. Respeitar as opiniões dos outros.\n  III. Ser colaborativo nas atividades desenvolvidas em equipe.\nOs comportamentos que contribuem para o bom relacionamento entre as pessoas no ambiente de trabalho são os listados apenas em:",
  ["I.", "II.", "III.", "I e III.", "II e III."], "E",
  "Resposta: letra E. Respeitar as opiniões e colaborar com a equipe ajudam no bom relacionamento. Espalhar boatos prejudica.")

q(AND, 30, C,
  "O uso de EPI – Equipamentos de Proteção Individual – e EPC – Equipamentos de Proteção Coletiva – é importante no dia a dia dos trabalhos. Não é só por prevenção, mas também para minimizar os danos nos casos de acontecimento de acidentes. Dentre as alternativas a seguir, a que indica corretamente um EPI e um EPC, respectivamente, é:",
  ["protetor auricular e luvas de borracha.", "capacete de segurança e cone de sinalização.",
   "protetor facial e óculos de proteção.", "fita zebrada e placa de sinalização.",
   "placa de sinalização e óculos de proteção."], "B",
  "Resposta: letra B. EPI é o que protege uma pessoa só, usado no corpo, como o capacete. EPC protege todo mundo no local, como o cone de sinalização. Na letra A e na C, os dois são EPI; na D, os dois são EPC; e na E a ordem está trocada.")

if __name__ == "__main__":
    import json, sys, collections
    ids = [x["id"] for x in Q]
    assert len(ids) == len(set(ids)), "ids repetidos"
    for x in Q:
        assert len(x["alts"]) == 5, x["id"]
        assert x["resp"] in "ABCDE", x["id"]
        assert x["exp"].startswith("Resposta: letra " + x["resp"]), x["id"]
    print(len(Q), "questões", dict(collections.Counter(x["disc"] for x in Q)), dict(collections.Counter(x["org"] for x in Q)))
    out = sys.argv[1] if len(sys.argv) > 1 else "questoes.js"
    with open(out, "w", encoding="utf-8") as f:
        f.write("// Gerado a partir de questoes_src.py\nvar QUESTOES = ")
        json.dump(Q, f, ensure_ascii=False, indent=1)
        f.write(";\n")
