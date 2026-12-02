# -*- coding: utf-8 -*-
# Lições curtas da seção "Estudar". Linguagem simples, pouco texto por cartão.
# Cada lição: id (não mudar depois de publicado: o progresso fica guardado por id),
# disc, titulo, resumo, video (opcional: id do YouTube, minutos, título, canal) e cartoes.
# Cartão: t (título), x (texto; pode ter <b>, <br>, <ul><li>), ex (exemplo, opcional),
#         dica (opcional), svg (nome de um desenho em DESENHOS, opcional),
#         fala (opcional: texto próprio para o leitor de voz, quando o texto tem símbolos).

P, M, C = "Português", "Matemática", "Conhecimentos Específicos"
L = []
def lic(id, disc, titulo, resumo, cartoes, video=None):
    L.append(dict(id=id, disc=disc, titulo=titulo, resumo=resumo, cartoes=cartoes, video=video))
def k(t, x, ex=None, dica=None, svg=None, fala=None):
    d = dict(t=t, x=x)
    if ex: d["ex"] = ex
    if dica: d["dica"] = dica
    if svg: d["svg"] = svg
    if fala: d["fala"] = fala
    return d
def vid(id, minutos, titulo, canal):
    return dict(id=id, min=minutos, titulo=titulo, canal=canal)

# ======================= CONHECIMENTOS ESPECÍFICOS (NM-303) =======================
lic("ce01", C, "O que faz o Agente de Portaria", "Suas tarefas, segundo o edital", [
  k("Seu trabalho, em uma frase",
    "O Agente de Portaria cuida da <b>segurança da escola</b> e <b>controla quem entra e quem sai</b>. Ele também recebe as pessoas com educação.",
    svg="guarita"),
  k("O que o edital diz que é tarefa sua",
    "<ul><li>Controlar a entrada e a saída da escola.</li><li>Receber alunos, visitantes e servidores com cordialidade.</li><li>Conhecer as chaves de todas as portas.</li><li>Abrir e fechar a escola, conferindo luzes, aparelhos, portas e janelas.</li><li>Ligar e desligar registro de água, disjuntores, lâmpadas e tomadas.</li><li>Ter em mãos os horários das aulas e dos profissionais.</li></ul>"),
  k("Atenção com os alunos",
    "Fique atento na <b>chegada e na saída</b>, principalmente no embarque e desembarque dos veículos. Receba com cuidado os alunos menores e vigie o acesso à rua.",
    dica="Cuidar da segurança no pátio e nas imediações da escola também é tarefa sua."),
  k("O que NÃO é tarefa do porteiro",
    "A prova gosta de misturar funções. Não é tarefa do porteiro:<ul><li>consertar fiação ou curto-circuito (é do eletricista);</li><li>consertar computador (é do técnico);</li><li>cuidar dos veículos da escola;</li><li>controlar a folha de ponto.</li></ul>",
    dica="Ligar e desligar disjuntor pode. Consertar a parte elétrica, não."),
], video=vid("QHhMdInf6rM", 8, "Agente de Portaria: o que faz", "RC PVH"))

lic("ce02", C, "Segurança patrimonial", "O que é e o que ela protege", [
  k("O que é",
    "Segurança patrimonial é o <b>conjunto de medidas de prevenção</b> para evitar perdas em escolas, empresas, condomínios e casas.",
    ex="Trancar portas, controlar a entrada e usar câmeras são medidas de segurança patrimonial.",
    svg="escudo"),
  k("Protege mais do que objetos",
    "Ela protege os <b>bens</b> (prédio, móveis, equipamentos), as <b>pessoas</b> e também as <b>informações</b>, como os dados guardados nos computadores."),
  k("O que acontece sem segurança",
    "<ul><li>Furtos e roubos de objetos e documentos.</li><li>Entrada de pessoas não autorizadas.</li><li>Invasão dos computadores e roubo de dados.</li><li>Prejuízo em dinheiro.</li></ul>",
    dica="“Aumento da produtividade” e “melhor controle de entrada” NÃO são danos. São coisas boas."),
  k("Pegadinhas",
    "Nenhuma medida acaba com o risco <b>para sempre</b>. E a segurança não é <b>só</b> para o patrimônio material.",
    dica="Desconfie de palavras como sempre, nunca, apenas, só, todo e qualquer."),
], video=vid("vtSgsLmiiI8", 15, "Aula de segurança patrimonial para concurso", "Canal dos Concurseiros"))

lic("ce03", C, "Inspeção do prédio", "Conhecer o local, fazer a ronda e comunicar", [
  k("Conheça o seu local de trabalho",
    "Quem conhece bem o prédio age rápido numa emergência. Saiba onde ficam:<ul><li>os disjuntores (quadro de luz);</li><li>o registro de água;</li><li>os extintores e as saídas de emergência;</li><li>a sala de monitoramento das câmeras.</li></ul>",
    svg="ronda"),
  k("A ronda",
    "Ronda é a volta de inspeção pelo prédio. Olhe <b>portas, janelas, cadeados, luzes acesas, torneiras, vazamentos</b> e qualquer coisa fora do normal."),
  k("Achou um problema? Comunique.",
    "Câmera com ponto cego, extintor vazio, porta quebrada: o porteiro <b>avisa os responsáveis</b>. Ele não conserta sozinho, não desliga o sistema e não ignora.",
    ex="Câmera com ponto cego na entrada → avisar a direção para tomar providência."),
  k("Abrir e fechar a escola",
    "Na abertura e no fechamento, confira se <b>portas e janelas estão fechadas</b>, apague as luzes, desligue os aparelhos e feche as torneiras."),
], video=vid("-e32jtsE7jI", 5, "Porteiro pode fazer ronda?", "Vertical Treinamentos"))

lic("ce04", C, "Controle de entrada de pessoas", "Ninguém entra sem identificação", [
  k("A regra de ouro",
    "<b>Ninguém entra sem ser identificado.</b> Nem com pressa, nem dizendo que é técnico, nem por estar bem vestido.",
    svg="cracha"),
  k("Passo a passo do visitante",
    "<ul><li>1. Pergunte o que deseja e com quem vai falar.</li><li>2. Confirme com a direção se há agendamento.</li><li>3. Peça um documento e anote os dados e o horário.</li><li>4. Entregue o crachá de visitante.</li><li>5. Indique o caminho, sem abandonar a portaria.</li></ul>"),
  k("Situações que caem na prova",
    "<ul><li><b>Técnico com urgência:</b> identifique, anote o horário e os dados do veículo, e então libere.</li><li><b>Visitante com reunião:</b> confirme com a direção antes.</li><li><b>Aluno quer sair dizendo que é urgente:</b> avise a coordenação ou a direção. O porteiro não libera sozinho.</li></ul>"),
  k("Documentos que identificam",
    "<b>Valem:</b> carteira de identidade, carteira de motorista (CNH), passaporte, carteira de trabalho e carteira de identificação funcional.<br><b>Não valem:</b> cartão do SUS, carteira de estudante e certidão de nascimento."),
], video=vid("X3plGbeAHMg", 5, "Aula de controle de acesso", "Centro de Formação Infraporte"))

lic("ce05", C, "Veículos, chaves e livro de ocorrências", "Anotar, organizar e informar", [
  k("Veículos",
    "Para controlar os veículos que entram, <b>anote a placa</b> de cada um, com o horário de entrada e de saída.",
    dica="Só contar quantos carros entraram não basta: é preciso saber quais."),
  k("Chaves",
    "As chaves ficam no <b>claviculário</b>: o quadro ou armário com um gancho e uma etiqueta para cada chave.",
    ex="Claviculário = o lugar certo das chaves. Nada de caixa improvisada, envelope ou gaveta.",
    svg="claviculario"),
  k("Livro de ocorrências",
    "Tudo o que acontecer de diferente no plantão é anotado no <b>livro de ocorrências</b>: a hora, o que aconteceu e o que foi feito.<br>Na troca de turno, passe as informações para o colega que chega."),
  k("Para não errar",
    "Anotar e informar é sempre a atitude certa. Esconder um problema ou resolver “do seu jeito” é sempre errado."),
], video=vid("jjEChALEc5k", 12, "Registro de entradas e saídas", "MaratonaConcurseiro"))

lic("ce06", C, "Segurança no trabalho: EPI e EPC", "Prevenir acidentes", [
  k("Prevenir acidentes",
    "Segurança no trabalho é evitar acidentes:<ul><li>ambiente <b>sempre</b> limpo e organizado (não “quando possível”);</li><li>palestras e treinamentos;</li><li>uso correto dos equipamentos de proteção.</li></ul>"),
  k("EPI: proteção individual",
    "Protege <b>uma pessoa só</b> e é usado no corpo: capacete, luvas, óculos de proteção, protetor de ouvido, botas.",
    svg="epi_epc"),
  k("EPC: proteção coletiva",
    "Protege <b>todo mundo no local</b>: cone de sinalização, fita zebrada, placas, corrimão, extintor.",
    ex="Capacete = EPI. Cone de sinalização = EPC."),
  k("Perigo ou segurança?",
    "<b>Perigo:</b> extensão com vários aparelhos ligados (gambiarra), extintor vazio, fio descascado.<br><b>Segurança:</b> guardar armas no armário próprio, trocar a mangueira do gás vencida, guardar produtos inflamáveis separados."),
], video=vid("9JagIrHMJWk", 6, "NR-6: EPI com foco em concursos", "Na Prancheta"))

lic("ce07", C, "Fogo: o triângulo e os extintores", "Como o fogo nasce e como apagar", [
  k("O triângulo do fogo",
    "Para existir fogo, precisa de três coisas: <b>combustível</b> (o que queima), <b>oxigênio</b> (o ar) e <b>calor</b>. Tire uma delas e o fogo apaga.",
    svg="triangulo_fogo"),
  k("Classes de incêndio",
    "<ul><li><b>A:</b> sólidos que viram cinza (papel, madeira, tecido).</li><li><b>B:</b> líquidos e gases que pegam fogo (gasolina, álcool, gás).</li><li><b>C:</b> aparelhos elétricos ligados.</li><li><b>D:</b> metais.</li><li><b>K:</b> óleo de cozinha.</li></ul>"),
  k("Qual extintor usar",
    "<ul><li><b>Água:</b> só classe A. Nunca em aparelho elétrico nem em óleo.</li><li><b>Pó químico ABC:</b> classes A, B e C.</li><li><b>Gás carbônico (CO₂):</b> classes B e C, bom para aparelhos elétricos.</li></ul>",
    svg="extintor",
    fala="Qual extintor usar. Água: só classe A. Nunca em aparelho elétrico nem em óleo. Pó químico A B C: classes A, B e C. Gás carbônico, o C O dois: classes B e C, bom para aparelhos elétricos."),
  k("Por que isso importa",
    "Usar o extintor errado pode piorar o fogo. Por isso a resposta certa diz “usar o extintor <b>adequado</b>”, e não “o primeiro que encontrar”."),
], video=vid("e4XfZVN3nKo", 5, "Classes de incêndio: qual extintor usar?", "Segurança Simplificada Concursos"))

lic("ce08", C, "Incêndio: o que fazer e números de emergência", "A ordem certa das atitudes", [
  k("A ordem certa",
    "<ul><li>1. Afaste as pessoas do perigo.</li><li>2. Chame os bombeiros: <b>193</b>.</li><li>3. Se for seguro, use o extintor adequado.</li><li>4. Ajude na saída organizada de todos.</li></ul>"),
  k("Números de emergência",
    "<b>190</b> Polícia Militar<br><b>192</b> SAMU (ambulância)<br><b>193</b> Corpo de Bombeiros",
    svg="telefones",
    dica="Lembre: 192 é saúde (SAMU) e 193 é fogo (bombeiros)."),
  k("O que NÃO fazer",
    "<ul><li>Não leve as pessoas para outra sala do mesmo prédio.</li><li>Não espere o fogo apagar sozinho.</li><li>Não salve objetos ou documentos antes das pessoas.</li><li>Não junte gente para apagar com baldes.</li></ul>"),
  k("Prevenção",
    "Evite gambiarras na tomada, guarde produtos inflamáveis longe do calor, troque a mangueira do gás vencida e mantenha os extintores carregados e dentro da validade."),
])

lic("ce09", C, "Primeiros socorros", "Engasgo, convulsão, queimadura e desmaio", [
  k("Primeiro passo",
    "Mantenha a calma, veja se o local é seguro e <b>chame ajuda: SAMU 192</b>."),
  k("Engasgo",
    "Se a pessoa não consegue respirar nem falar, faça a <b>manobra de Heimlich</b>: abrace por trás, mão fechada um pouco acima do umbigo, e puxe <b>para dentro e para cima</b> até o alimento sair.",
    dica="Não dê água, não deite a pessoa e não aperte a garganta."),
  k("Convulsão",
    "Afaste objetos, proteja a cabeça e deixe a pessoa <b>deitada de lado</b>.<br>Não segure braços e pernas. <b>Nunca</b> coloque a mão ou objetos na boca e não puxe a língua.",
    svg="lateral"),
  k("Queimadura",
    "Lave com <b>água corrente fria</b> e, se precisar, sabão neutro, sem esfregar.<br>Não fure bolhas. Não passe pó de café, pasta de dente ou manteiga. Não arranque roupa grudada na pele."),
  k("Desmaio",
    "Deite a pessoa de costas e <b>levante as pernas</b> dela uns 30 centímetros. Afrouxe roupas apertadas e deixe o ar circular."),
], video=vid("mNi1JYtjp3o", 5, "Noções básicas de primeiros socorros", "Farmácias Pague Menos"))

lic("ce10", C, "Comportamento profissional", "Postura, atendimento e prioridade", [
  k("Postura no posto",
    "Fique <b>atento o tempo todo</b>, dentro e em volta do prédio. Use o <b>uniforme completo</b> e limpo. Mantenha uma postura que passe confiança.",
    svg="porteiro"),
  k("O que é errado (e cai na prova)",
    "<ul><li>Ficar no celular ou nas redes sociais.</li><li>Sair do posto com frequência.</li><li>Fechar a guarita para ver televisão.</li><li>Contar piadas no plantão.</li><li>Se meter em conversas dos outros.</li></ul>"),
  k("Atendimento ao público",
    "Seja <b>cordial com todos</b>: alunos, pais, visitantes e servidores. Fale de forma clara e educada. Se não souber a resposta, encaminhe para quem sabe. Nunca se recuse a orientar."),
  k("Atendimento prioritário",
    "Têm prioridade por lei: pessoas com deficiência, pessoas com autismo, <b>idosos a partir de 60 anos</b>, gestantes, mães amamentando, pessoas com criança de colo, obesos, pessoas com mobilidade reduzida e doadores de sangue.",
    dica="O comprovante de doação de sangue vale 120 dias. Pessoa de 55 anos não tem prioridade por idade."),
], video=vid("yUul3PqD52U", 4, "Postura profissional na portaria", "QualiProSeg"))

lic("ce11", C, "Relações humanas no trabalho", "Conviver bem, resolver conflitos e ética", [
  k("Conviver bem",
    "Um bom relacionamento <b>melhora a produtividade</b> e a qualidade do serviço. Respeite opiniões, colabore com a equipe e trate todos com <b>urbanidade</b> (educação e cortesia).",
    svg="conversa"),
  k("Palavras que caem",
    "<ul><li><b>Empatia:</b> se colocar no lugar do outro.</li><li><b>Inteligência emocional:</b> perceber e controlar as próprias emoções.</li><li><b>Inteligência interpessoal:</b> entender os outros e se relacionar bem.</li><li><b>Arbitrariedade:</b> decidir sem seguir regras.</li><li><b>Inveja:</b> incômodo com a felicidade dos outros.</li></ul>"),
  k("Conflitos",
    "Para resolver uma briga entre colegas: <b>ouça os dois lados</b> e busquem juntos uma solução. Não tome partido e não imponha a sua decisão."),
  k("Ética no serviço público",
    "É proibido ao servidor <b>prejudicar de propósito</b> a reputação de colegas ou cidadãos. Fofoca e notícia falsa atrapalham. Cumprir os deveres vale tanto quanto cobrar os direitos."),
], video=vid("sv4MM3q5rWk", 5, "Relações humanas no trabalho", "IBRAGESP"))

lic("ce12", C, "Furto, roubo e abordagem", "O que diz a lei e até onde vai o porteiro", [
  k("Furto ou roubo?",
    "<b>Furto:</b> levar algo sem violência, sem a pessoa ver.<br><b>Roubo:</b> com violência ou grave ameaça, como apontar uma arma.",
    ex="Viu o portão aberto e levou um objeto sem ninguém perceber → furto."),
  k("Revista (busca pessoal)",
    "Quem revista é a <b>polícia</b>, e só quando há <b>fundada suspeita</b> de que a pessoa está com algo ilícito. O porteiro não revista mochilas nem aponta suspeitos “no achismo”."),
  k("Gente reunida na frente da escola",
    "Pessoas reunidas do lado de fora não são crime. O certo é <b>observar com atenção e avisar os colegas</b> da vigilância. Chamar a polícia ou expulsar sem motivo é exagero."),
])

# ======================= LÍNGUA PORTUGUESA (NM-100) =======================
lic("pt01", P, "Interpretação de texto", "Ler com calma e não inventar", [
  k("Leia a pergunta primeiro",
    "Leia a pergunta, depois o texto. Assim você já sabe <b>o que procurar</b>.",
    svg="lupa"),
  k("A resposta está no texto",
    "Quando a pergunta diz “<b>segundo o texto</b>”, a resposta tem que estar escrita lá. Não use o que você acha ou sabe de fora."),
  k("Cuidado com exageros",
    "Alternativas com <b>sempre, nunca, apenas, todos, exclusivamente</b> costumam estar erradas, porque dizem mais do que o texto disse."),
  k("Texto não verbal",
    "Imagens, placas, cartazes e campanhas também são textos.<ul><li><b>Verbal:</b> usa palavras.</li><li><b>Não verbal:</b> usa imagens.</li><li><b>Misto:</b> usa os dois.</li></ul>",
    ex="Mulher com a mão aberta, num gesto de “pare”, em campanha → violência contra a mulher."),
], video=vid("8chVWl8riTU", 5, "Linguagem verbal, não verbal e mista", "Brasil Escola Oficial"))

lic("pt02", P, "Classes de palavras", "Substantivo, adjetivo, pronome e as outras", [
  k("Substantivo e adjetivo",
    "<b>Substantivo</b> dá nome: casa, vida, risco, oásis, corações.<br><b>Adjetivo</b> dá característica ao substantivo: pesca <b>artesanal</b>, saúde <b>mental</b>, prisão <b>invisível</b>.",
    svg="etiquetas"),
  k("Verbo e advérbio",
    "<b>Verbo</b> indica ação ou estado: correr, perceber, proteger, estar.<br><b>Advérbio</b> indica tempo, lugar ou modo: hoje, aqui, depressa, não."),
  k("Pronome",
    "Substitui ou acompanha o nome.<ul><li><b>Pessoais:</b> eu, tu, ele, nós.</li><li><b>Possessivos</b> (indicam posse): meu, minha, sua.</li><li><b>Indefinidos:</b> alguém, ninguém, algum.</li></ul>"),
  k("Preposição e conjunção",
    "<b>Preposição</b> liga palavras: de, para, entre, com, em.<br><b>Conjunção</b> liga frases: mas, porque, e, ou, quando."),
  k("Truque rápido",
    "Se dá para colocar <b>o</b> ou <b>a</b> na frente, é substantivo: <b>o</b> risco, <b>a</b> vida.<br>Se responde “<b>como é?</b>”, é adjetivo: pesca artesanal (como é a pesca? artesanal)."),
])

lic("pt03", P, "Funções da linguagem", "Para que serve cada texto", [
  k("Qual é o foco do texto?",
    "Cada texto tem um foco principal. Descubra o foco e você acha a função.",
    svg="comunicacao"),
  k("As três que mais caem",
    "<ul><li><b>Referencial:</b> informa fatos de forma objetiva (notícia).</li><li><b>Emotiva:</b> mostra os sentimentos de quem fala, com “eu” (desabafo).</li><li><b>Conativa ou apelativa:</b> quer convencer o leitor, com verbo de ordem: “Doe”, “Seja”, “Faça” (propaganda).</li></ul>"),
  k("As outras",
    "<ul><li><b>Metalinguística:</b> a língua explicando a língua (dicionário).</li><li><b>Fática:</b> testa a conversa (“Alô? Está me ouvindo?”).</li><li><b>Poética:</b> capricha na forma, nas rimas e nos sons (poema).</li></ul>"),
  k("Exemplos",
    "“Seja doadora de leite materno.” → <b>conativa</b><br>“A feira recebeu 120 mil visitantes.” → <b>referencial</b><br>“Hoje sinto uma alegria imensa!” → <b>emotiva</b>"),
], video=vid("Fed2zHk7Ja0", 5, "Funções da linguagem, “Quer que desenhe?”", "Descomplica"))

lic("pt04", P, "Figuras de linguagem", "Jeitos de falar além do sentido literal", [
  k("O que são",
    "São jeitos de falar que <b>fogem do sentido literal</b>, para dar mais expressão ao que se diz."),
  k("Comparação e metáfora",
    "<b>Comparação</b> usa “como”: “forte <b>como</b> um touro”.<br><b>Metáfora</b> compara sem o “como”: “A saudade <b>é</b> uma casa vazia”."),
  k("Prosopopeia (personificação)",
    "Dá ações de gente a animais ou coisas: “a chuva <b>chorava</b>”, um cachorro “<b>lendo</b>” um livro.",
    svg="cao_livro"),
  k("Outras que caem",
    "<ul><li><b>Hipérbole:</b> exagero (“morri de rir”).</li><li><b>Antítese:</b> ideias opostas (“riso e choro”).</li><li><b>Eufemismo:</b> suaviza (“ele partiu” em vez de “morreu”).</li><li><b>Onomatopeia:</b> imita sons (“tic-tac”, “au-au”).</li></ul>"),
], video=vid("xfjSzZf6JA4", 9, "Figuras de linguagem, “Quer que desenhe?”", "Descomplica"))

lic("pt05", P, "Conectivos: o sentido de cada um", "Mas, porque, embora, para...", [
  k("Conectivo liga ideias",
    "Mas, porque, embora, para... <b>cada um dá um sentido</b> à frase. A prova pergunta qual é esse sentido."),
  k("Oposição (adversidade)",
    "<b>mas, porém, contudo, todavia, entretanto, no entanto</b>",
    ex="“Estudou muito, <b>mas</b> ficou nervoso.”"),
  k("Causa e explicação",
    "<b>porque, pois, já que, visto que, uma vez que</b>",
    ex="“Seja grato, <b>já que</b> ninguém vence sozinho.”"),
  k("Outros sentidos",
    "<ul><li><b>Adição:</b> e, nem, além disso.</li><li><b>Alternância:</b> ou... ou.</li><li><b>Conclusão:</b> logo, portanto, por isso.</li><li><b>Concessão:</b> embora, ainda que, por mais que.</li><li><b>Finalidade:</b> para, a fim de.</li><li><b>Conformidade:</b> conforme, segundo, de acordo com.</li><li><b>Condição:</b> se, caso.</li></ul>"),
  k("Truque",
    "Troque o conectivo por outro do mesmo grupo. Se o sentido continuar igual, você acertou o grupo.",
    ex="“Já que” → “visto que”: o sentido fica igual. Então é causa."),
], video=vid("tCoaqWAaOKk", 10, "Orações adverbiais em paródia", "Professor Noslen"))

lic("pt06", P, "Ortografia", "As palavras que mais caem", [
  k("Escreva certo",
    "<table class='tab'><tr><th>Certo</th><th>Errado</th></tr><tr><td>exceção</td><td>excessão</td></tr><tr><td>através</td><td>atravez</td></tr><tr><td>privilégio</td><td>previlégio</td></tr><tr><td>extensão</td><td>extenção</td></tr><tr><td>prazerosamente</td><td>prazeirosamente</td></tr><tr><td>escassez</td><td>escassês</td></tr><tr><td>ignição</td><td>iguinição</td></tr></table>",
    fala="Escreva certo: exceção, através, privilégio, extensão, prazerosamente, escassez e ignição."),
  k("Palavra da mesma família",
    "Pense na palavra “mãe” dela:<ul><li><b>exceção</b> vem de exceto;</li><li><b>prazerosamente</b> vem de prazer (sem i);</li><li><b>privilégio</b> vem de privilegiar.</li></ul>"),
  k("Verbos em -nder",
    "Verbos terminados em <b>-nder</b> formam palavras em <b>-nsão</b>: pretender → pretensão; compreender → compreensão; suspender → suspensão."),
  k("Na hora da prova",
    "Quando a questão pede a palavra errada, leia <b>devagar, sílaba por sílaba</b>. A errada costuma ter uma letra a mais (prazeirosamente) ou trocada (previlégio)."),
], video=vid("yMzzVuPIt0Q", 13, "Ortografia para concurso", "Professor Noslen"))

lic("pt07", P, "Acentuação", "Ache a sílaba forte e aplique a regra", [
  k("Ache a sílaba forte",
    "Fale a palavra como se chamasse alguém: <b>lá</b>-gri-ma, ca-<b>fé</b>, <b>fá</b>-cil. A sílaba que sai mais forte é a <b>tônica</b>.",
    svg="silabas"),
  k("Proparoxítona: TODAS têm acento",
    "A sílaba forte é a <b>antepenúltima</b>: lágrima, prática, física, cérebro, espírito, estímulo, cardíaco."),
  k("Oxítona",
    "A sílaba forte é a <b>última</b>. Leva acento se terminar em <b>a, e, o, em, ens</b>: café, você, avó, porém, parabéns.<br>Sem acento: dor, cor, amor, feliz."),
  k("Paroxítona",
    "A sílaba forte é a <b>penúltima</b> (a maioria das palavras). Leva acento se terminar em <b>l, r, x, ão, um</b> ou em ditongo: fácil, possível, açúcar, tórax, órgão, álbum, tênue, história, consciência."),
  k("I e U sozinhos (hiato)",
    "Quando o <b>i</b> ou o <b>u</b> fica sozinho na sílaba, depois de outra vogal, leva acento: sa-<b>ú</b>-de, pre-ju-<b>í</b>-zo, pos-su-<b>í</b>-mos, con-te-<b>ú</b>-do.",
    dica="“Gratuito” não tem acento: gra-tui-to. Ele tem, eles têm: o chapéu marca o plural."),
], video=vid("Sy_LUnePfRE", 16, "Acentuação com a “Malha Funk da Acentuação”", "Professor Noslen"))

lic("pt08", P, "Concordância", "Quem combina com quem", [
  k("Concordância nominal",
    "O adjetivo combina com o substantivo em <b>gênero e número</b>: saúde mental, pessoas educadas, portões abertos."),
  k("Concordância verbal",
    "O verbo combina com o <b>sujeito</b>: as pessoas <b>tenham</b> acesso; as dificuldades <b>põem</b> à prova; eles <b>têm</b>.",
    dica="Pergunte “quem?” ao verbo. Quem tem acesso? As pessoas (plural) → tenham."),
  k("A pegadinha do “se”",
    "“Aluga-se casas” está <b>errado</b>. O certo é “<b>Alugam</b>-se casas”, porque as casas são alugadas (plural).",
    ex="Vende-se um carro. Vendem-se dois carros."),
], video=vid("ywzFkWiP7Oc", 7, "Concordância verbal em 5 minutos", "Prof. Álvaro Ferreira"))

lic("pt09", P, "Regência, crase e posição do pronome", "Palavras que pedem preposição", [
  k("Regência",
    "Algumas palavras pedem uma preposição depois.<ul><li>Se é um <b>verbo</b> que pede: regência <b>verbal</b> (gostar <b>de</b>, obedecer <b>a</b>).</li><li>Se é um <b>nome</b> que pede: regência <b>nominal</b> (combate <b>à</b> fome, respeito <b>a</b>).</li></ul>"),
  k("Crase (à)",
    "A crase é a junção de <b>a</b> (preposição) + <b>a</b> (artigo).<br><b>Truque:</b> troque por uma palavra masculina. Se virar “<b>ao</b>”, tem crase.",
    ex="Combate à fome → combate ao frio. Vou à escola → vou ao colégio."),
  k("Posição do pronome",
    "Me, te, se, lhe, o, a podem ficar:<ul><li><b>antes</b> do verbo (próclise): “Não <b>me</b> deixe.”</li><li><b>depois</b> (ênclise): “Deixe-<b>me</b>.”</li><li><b>no meio</b> (mesóclise): “Dar-<b>te</b>-ei.”</li></ul>",
    dica="Não, nunca, que, quem e alguém puxam o pronome para antes do verbo."),
], video=vid("7Cmno9rE1wc", 9, "Regência verbal e nominal, “Quer que desenhe?”", "Descomplica"))

lic("pt10", P, "Vozes verbais", "Ativa, passiva e reflexiva", [
  k("Voz ativa",
    "O sujeito <b>faz</b> a ação.",
    ex="“O porteiro abriu o portão.”"),
  k("Voz passiva analítica",
    "O sujeito <b>sofre</b> a ação, com <b>ser + particípio</b> (aberto, revelado, feito).",
    ex="“O portão <b>foi aberto</b> pelo porteiro.”"),
  k("Voz passiva sintética",
    "Verbo + <b>se</b>, com sentido passivo. O verbo concorda com o sujeito.",
    ex="“Destacam-se três ecossistemas” = três ecossistemas são destacados."),
  k("Voz reflexiva",
    "O sujeito <b>faz e recebe</b> a ação ao mesmo tempo.",
    ex="“Ele se machucou.” “Maria se olhou no espelho.”"),
], video=vid("jaNKBDtxKoI", 5, "Voz ativa, passiva e reflexiva", "Português sem Enrolação"))

lic("pt11", P, "Tempos e modos verbais", "Certeza, possibilidade e ordem", [
  k("Indicativo: certeza",
    "Fala de fatos.<ul><li><b>Presente:</b> eu estudo.</li><li><b>Pretérito perfeito</b> (ação terminada): eu estudei, ele respondeu.</li><li><b>Pretérito imperfeito</b> (ação que durava ou se repetia): eu estudava, ele chegava.</li><li><b>Futuro:</b> eu estudarei.</li></ul>"),
  k("Subjuntivo: possibilidade",
    "Fala de hipótese, desejo ou dúvida: “que eu estude”, “se eu estudasse”, “quando eu estudar”, “se tu quiseres”."),
  k("Imperativo: ordem ou pedido",
    "“Seja doadora”, “Faça”, “Acredite”, “Não desista”. Muito usado em propaganda."),
  k("Truque",
    "Terminou em <b>-ava</b> ou <b>-ia</b> (estudava, chegava, respondia): é pretérito <b>imperfeito</b>.<br>Ação que já acabou (estudou, respondeu): pretérito <b>perfeito</b>."),
], video=vid("wv7iLu-hU9k", 5, "Tempos verbais para a prova", "Toda Matéria"))

# ======================= MATEMÁTICA (NM-200) =======================
lic("mt01", M, "As quatro operações no dia a dia", "Troco, dividir conta e problemas", [
  k("Entenda o que pede",
    "Antes de calcular, veja o que a questão quer:<ul><li><b>total</b> → somar;</li><li><b>quanto sobra</b> → subtrair;</li><li><b>tantas vezes</b> → multiplicar;</li><li><b>dividir igual</b> → dividir.</li></ul>"),
  k("Troco",
    "Pagou com duas notas de R$ 20 uma compra de R$ 27,45:<br><b>40,00 − 27,45 = 12,55</b> de troco.",
    fala="Troco. Pagou com duas notas de vinte reais uma compra de vinte e sete reais e quarenta e cinco. Quarenta menos vinte e sete e quarenta e cinco dá doze reais e cinquenta e cinco de troco."),
  k("Dividir a conta",
    "Conta de R$ 80,70 para 6 pessoas:<br><b>80,70 ÷ 6 = 13,45</b> para cada uma.",
    dica="Confira multiplicando de volta: 13,45 × 6 = 80,70.",
    fala="Dividir a conta. Oitenta reais e setenta para seis pessoas. Oitenta e setenta dividido por seis dá treze reais e quarenta e cinco para cada uma. Confira multiplicando de volta: treze e quarenta e cinco vezes seis dá oitenta e setenta."),
  k("Uma conta de cada vez",
    "40 voluntários com 32 kg cada → 40 × 32 = 1.280 kg<br>5 empresas com 80 kg cada → 5 × 80 = 400 kg<br>Total: 1.280 + 400 = <b>1.680 kg</b>",
    fala="Uma conta de cada vez. Quarenta voluntários com trinta e dois quilos cada: quarenta vezes trinta e dois dá mil duzentos e oitenta quilos. Cinco empresas com oitenta quilos cada: quatrocentos quilos. Total: mil seiscentos e oitenta quilos."),
])

lic("mt02", M, "Frações e números decimais", "Parte de um todo", [
  k("O que é fração",
    "Fração é <b>parte de um todo</b>.<br>Embaixo: em quantas partes o todo foi dividido.<br>Em cima: quantas partes pegamos.",
    ex="Pizza em 8 pedaços, comi 3 → 3/8 (três oitavos).",
    svg="pizza",
    fala="O que é fração. Fração é parte de um todo. Embaixo fica em quantas partes o todo foi dividido. Em cima, quantas partes pegamos. Pizza em oito pedaços, comi três: três oitavos."),
  k("Fração de uma quantidade",
    "Divida pelo número de baixo e multiplique pelo de cima.<br>1/5 de 45 → 45 ÷ 5 = <b>9</b><br>5/7 de 35 → 35 ÷ 7 = 5, e 5 × 5 = <b>25</b>",
    fala="Fração de uma quantidade. Divida pelo número de baixo e multiplique pelo de cima. Um quinto de quarenta e cinco: quarenta e cinco dividido por cinco dá nove. Cinco sétimos de trinta e cinco: trinta e cinco dividido por sete dá cinco, e cinco vezes cinco dá vinte e cinco."),
  k("Somar frações",
    "Só soma direto se o número de baixo for igual. Se não for, use o MMC:<br>1/3 + 2/5 = 5/15 + 6/15 = <b>11/15</b>",
    fala="Somar frações. Só soma direto se o número de baixo for igual. Se não for, use o M M C. Um terço mais dois quintos: vira cinco quinze avos mais seis quinze avos, que dá onze quinze avos."),
  k("Multiplicar frações",
    "Cima vezes cima, baixo vezes baixo:<br>3/4 × 8/5 = 24/20 = <b>6/5</b>",
    fala="Multiplicar frações. Cima vezes cima, baixo vezes baixo. Três quartos vezes oito quintos dá vinte e quatro vinte avos, que simplificado é seis quintos."),
  k("Decimal e fração",
    "0,5 = 1/2 &nbsp; 0,25 = 1/4 &nbsp; 0,8 = 4/5 &nbsp; 1,6 = 8/5",
    dica="Para conferir, divida o de cima pelo de baixo: 8 ÷ 5 = 1,6.",
    fala="Decimal e fração. Zero vírgula cinco é um meio. Zero vírgula vinte e cinco é um quarto. Zero vírgula oito é quatro quintos. Um vírgula seis é oito quintos. Para conferir, divida o de cima pelo de baixo."),
], video=vid("UdYXJC6B4WM", 6, "Frações em problemas", "Dicasdemat Sandro Curió"))

lic("mt03", M, "Razão, proporção e regra de três", "Comparar e descobrir o valor que falta", [
  k("Razão",
    "Razão é uma divisão que compara.",
    ex="720 candidatos para 12 vagas → 720 ÷ 12 = 60 candidatos por vaga.",
    fala="Razão é uma divisão que compara. Setecentos e vinte candidatos para doze vagas: setecentos e vinte dividido por doze dá sessenta candidatos por vaga."),
  k("Regra de três simples",
    "Em 15 minutos, Maria corre 2 km. E em 60 minutos?<br>60 é <b>4 vezes</b> 15, então: 4 × 2 = <b>8 km</b>.",
    svg="regra_tres",
    fala="Regra de três simples. Em quinze minutos, Maria corre dois quilômetros. E em sessenta minutos? Sessenta é quatro vezes quinze, então quatro vezes dois dá oito quilômetros."),
  k("Direta ou inversa?",
    "<b>Diretamente proporcional:</b> as duas crescem juntas (mais tempo, mais distância).<br><b>Inversamente proporcional:</b> uma sobe e a outra desce (mais horas por dia, menos dias de viagem)."),
  k("Divisão proporcional",
    "Dividir R$ 960 em partes x, x e 2x:<br>x + x + 2x = 4x = 960 → x = 240<br>A maior parte é 2x = <b>R$ 480</b>.",
    fala="Divisão proporcional. Dividir novecentos e sessenta reais em partes x, x e dois x. Somando, dá quatro x igual a novecentos e sessenta, então x vale duzentos e quarenta. A maior parte é dois x, quatrocentos e oitenta reais."),
], video=vid("q846Qdi-od8", 7, "Regra de três simples, fácil e rápido", "Dicasdemat Sandro Curió"))

lic("mt04", M, "Porcentagem", "De cada 100", [
  k("O que é",
    "Por cento quer dizer <b>de cada 100</b>.<br>30% = 30 de cada 100 = 0,30",
    svg="cem",
    fala="Porcentagem. Por cento quer dizer de cada cem. Trinta por cento é trinta de cada cem, ou zero vírgula trinta."),
  k("Calcular rápido",
    "<ul><li><b>10%:</b> divida por 10 (10% de 300 = 30).</li><li><b>5%:</b> metade de 10%.</li><li><b>1%:</b> divida por 100.</li><li><b>50%:</b> a metade.</li></ul>",
    fala="Calcular rápido. Dez por cento: divida por dez. Dez por cento de trezentos dá trinta. Cinco por cento é a metade de dez por cento. Um por cento: divida por cem. Cinquenta por cento é a metade."),
  k("Aumento em duas etapas",
    "R$ 300 com aumento de 10% → 300 + 30 = 330<br>Mais 5% sobre 330 → 330 + 16,50 = <b>346,50</b>",
    dica="O segundo aumento é sobre o preço novo, não sobre o primeiro.",
    fala="Aumento em duas etapas. Trezentos reais com aumento de dez por cento vai para trezentos e trinta. Mais cinco por cento sobre trezentos e trinta: mais dezesseis e cinquenta, total trezentos e quarenta e seis e cinquenta. O segundo aumento é sobre o preço novo."),
  k("Aumento e desconto iguais não se anulam",
    "100 + 30% = 130<br>130 − 30% = 91<br>Resultado: <b>prejuízo de 9%</b>.",
    fala="Aumento e desconto iguais não se anulam. Cem mais trinta por cento dá cento e trinta. Cento e trinta menos trinta por cento dá noventa e um. Resultado: prejuízo de nove por cento."),
  k("Que porcentagem é?",
    "Divida a parte pelo total.",
    ex="8 carros vermelhos de 25 → 8 ÷ 25 = 0,32 = 32%",
    fala="Que porcentagem é? Divida a parte pelo total. Oito carros vermelhos de vinte e cinco: oito dividido por vinte e cinco dá zero vírgula trinta e dois, que é trinta e dois por cento."),
], video=vid("azedx0uou64", 9, "Porcentagem em 8 minutos", "Dicasdemat Sandro Curió"))

lic("mt05", M, "Juros simples", "Juros sempre sobre o valor inicial", [
  k("O que é",
    "Nos juros simples, os juros são calculados <b>sempre sobre o valor inicial</b>.<br>Juros = valor × taxa × tempo",
    fala="Juros simples. Os juros são calculados sempre sobre o valor inicial. Juros é igual a valor vezes taxa vezes tempo."),
  k("O boleto atrasado",
    "Boleto de R$ 450, atrasado 15 dias, juros de 0,1% ao dia:<br>0,1% de 450 = 0,45 por dia<br>15 × 0,45 = 6,75<br>Total: <b>R$ 456,75</b>",
    fala="O boleto atrasado. Boleto de quatrocentos e cinquenta reais, atrasado quinze dias, juros de zero vírgula um por cento ao dia. Zero vírgula um por cento de quatrocentos e cinquenta dá quarenta e cinco centavos por dia. Quinze dias dão seis reais e setenta e cinco. Total: quatrocentos e cinquenta e seis reais e setenta e cinco."),
  k("Atenção ao tempo",
    "Se a taxa é <b>ao dia</b>, conte em dias. Se é <b>ao mês</b>, conte em meses."),
], video=vid("9Tbz7rkrm98", 15, "Juros simples em 15 minutos", "Dicasdemat Sandro Curió"))

lic("mt06", M, "Tabelas e gráficos", "Ler antes de calcular", [
  k("Leia o título e as legendas",
    "Antes de calcular, veja <b>o que cada linha, coluna ou barra</b> representa."),
  k("Somar com cuidado",
    "Alunos por série: 88, 75, 75, 70 e 55.<br>Some de dois em dois: 88 + 75 = 163; 75 + 70 = 145; 163 + 145 = 308; 308 + 55 = <b>363</b>.",
    fala="Somar com cuidado. Alunos por série: oitenta e oito, setenta e cinco, setenta e cinco, setenta e cinquenta e cinco. Some de dois em dois. O total dá trezentos e sessenta e três."),
  k("Gráfico de barras",
    "A barra mais alta é o <b>maior valor</b>. Compare pela altura e confira o número.",
    svg="barras"),
], video=vid("w04GL8KDc-0", 12, "Gráficos e tabelas: questões de concurso", "Professor em Casa"))

lic("mt07", M, "Múltiplos, divisores, MMC e MDC", "Quando usar cada um", [
  k("Múltiplos e divisores",
    "<b>Múltiplos de 3:</b> 3, 6, 9, 12, 15...<br><b>Divisores de 12:</b> 1, 2, 3, 4, 6, 12 (dividem 12 sem sobrar nada)."),
  k("MMC: quando algo se repete",
    "Luzes piscam a cada 3, 4 e 6 segundos. Quando piscam <b>juntas de novo</b>?<br>MMC de 3, 4 e 6 = <b>12 segundos</b>.",
    svg="luzes",
    fala="M M C, quando algo se repete. Luzes piscam a cada três, quatro e seis segundos. Quando piscam juntas de novo? O mínimo múltiplo comum de três, quatro e seis é doze segundos."),
  k("MDC: dividir igual, o maior possível",
    "Caixas com 18, 27 e 45 balas. Maior quantidade igual por pacote, sem sobrar e sem misturar: MDC = <b>9</b>.",
    fala="M D C: dividir igual, o maior possível. Caixas com dezoito, vinte e sete e quarenta e cinco balas. Maior quantidade igual por pacote, sem sobrar: o máximo divisor comum é nove."),
  k("Truque",
    "“Juntos de novo”, “ao mesmo tempo” → <b>MMC</b>.<br>“Maior possível”, “sem sobra”, “menor número de pacotes” → <b>MDC</b>.",
    dica="MMC × MDC = um número × o outro. Ex.: 30 × 5 = 10 × 15.",
    fala="Truque. Juntos de novo, ao mesmo tempo: M M C. Maior possível, sem sobra, menor número de pacotes: M D C. E o M M C vezes o M D C é igual a um número vezes o outro."),
], video=vid("yqKOhCuo3hA", 6, "MMC e MDC: resumão", "Gis com Giz"))

lic("mt08", M, "Equação do 1º grau e sistemas", "A balança equilibrada", [
  k("Equação é uma balança",
    "O que fizer de um lado, faça do outro.<br>3x + 120 = 870<br>3x = 870 − 120 = 750<br>x = 750 ÷ 3 = <b>250</b>",
    svg="balanca",
    fala="Equação é uma balança. O que fizer de um lado, faça do outro. Três x mais cento e vinte é igual a oitocentos e setenta. Tirando cento e vinte dos dois lados, três x é setecentos e cinquenta. Dividindo por três, x é duzentos e cinquenta."),
  k("Montando a equação",
    "Cesta no 1º dia = x; no 2º = x + 50; no 3º = x + 70. Pagou 870 nas três:<br>x + (x + 50) + (x + 70) = 870 → 3x + 120 = 870 → x = 250",
    fala="Montando a equação. Cesta no primeiro dia vale x, no segundo x mais cinquenta, no terceiro x mais setenta. Pagou oitocentos e setenta nas três. Somando, três x mais cento e vinte igual a oitocentos e setenta, então x vale duzentos e cinquenta."),
  k("Sistema de equações",
    "Duas equações e duas letras. Isole uma letra e coloque na outra equação.<br>3x + y = 13 → y = 13 − 3x<br>2x + 3y = 4 → 2x + 39 − 9x = 4 → x = 5 e y = −2",
    fala="Sistema de equações. Duas equações e duas letras. Isole uma letra e coloque na outra equação. Da primeira, y é treze menos três x. Colocando na segunda, x dá cinco e y dá menos dois."),
  k("Truque das bolas e carrinhos",
    "90 brinquedos, bola R$ 2, carrinho R$ 3, total R$ 220.<br>Se fossem todos bolas: 90 × 2 = 180. Faltam 40. Cada carrinho custa 1 a mais → <b>40 carrinhos</b>.",
    fala="Truque das bolas e carrinhos. Noventa brinquedos, bola dois reais, carrinho três reais, total duzentos e vinte. Se fossem todos bolas, daria cento e oitenta. Faltam quarenta. Cada carrinho custa um real a mais, então são quarenta carrinhos."),
], video=vid("iUrjKc8VDlw", 8, "Equação do 1º grau com problemas", "Dicasdemat Sandro Curió"))

lic("mt09", M, "Equação do 2º grau", "O jeito rápido: soma e produto", [
  k("Como ela é",
    "ax² + bx + c = 0<br>Tem até <b>duas respostas</b>, chamadas raízes.",
    fala="Equação do segundo grau. A x ao quadrado mais b x mais c igual a zero. Tem até duas respostas, chamadas raízes."),
  k("Soma e produto",
    "Em x² + bx + c = 0, as raízes <b>somam −b</b> e <b>multiplicam c</b>.",
    ex="x² + 6x + 5 = 0 → números que somam −6 e multiplicam 5: −1 e −5.",
    fala="Soma e produto. Quando a equação começa com x ao quadrado, as raízes somam menos b e multiplicam c. Em x ao quadrado mais seis x mais cinco, os números que somam menos seis e multiplicam cinco são menos um e menos cinco."),
  k("Quando falta o número sozinho",
    "x² − 4x = 0 → x · (x − 4) = 0<br>Então x = 0 ou x = 4.",
    fala="Quando falta o número sozinho. X ao quadrado menos quatro x igual a zero. Coloque x em evidência: x vezes x menos quatro igual a zero. Então x é zero ou x é quatro."),
  k("Montar a equação pelas raízes",
    "Raízes −4 e 3: soma = −1, produto = −12.<br>x² − (soma)x + produto = 0 → <b>x² + x − 12 = 0</b>",
    fala="Montar a equação pelas raízes. Raízes menos quatro e três: a soma é menos um e o produto é menos doze. A equação fica x ao quadrado mais x menos doze igual a zero."),
], video=vid("CBNtKwbZuj0", 6, "Fórmula de Bhaskara, rápido e fácil", "Dicasdemat Sandro Curió"))

lic("mt10", M, "Medidas do dia a dia", "Tempo, litros e distância", [
  k("Tempo",
    "1 minuto = 60 segundos<br>1 hora = 60 minutos = 3.600 segundos<br>1 dia = 24 horas = 1.440 minutos = 86.400 segundos",
    fala="Tempo. Um minuto tem sessenta segundos. Uma hora tem sessenta minutos, ou três mil e seiscentos segundos. Um dia tem vinte e quatro horas, mil quatrocentos e quarenta minutos, ou oitenta e seis mil e quatrocentos segundos."),
  k("Litros e metros cúbicos",
    "1 m³ = 1.000 litros<br>1 litro = 1.000 mL<br>18,5 m³ = 18.500 litros &nbsp;·&nbsp; 300 mL = 0,3 litro",
    fala="Litros e metros cúbicos. Um metro cúbico tem mil litros. Um litro tem mil mililitros. Dezoito vírgula cinco metros cúbicos são dezoito mil e quinhentos litros. Trezentos mililitros são zero vírgula três litro."),
  k("Distância",
    "1 km = 1.000 metros.<br>Ida e volta: dobre a distância. 2,5 km até a escola → 5 km ida e volta.",
    fala="Distância. Um quilômetro tem mil metros. Ida e volta: dobre a distância. Dois quilômetros e meio até a escola dão cinco quilômetros ida e volta."),
])

# ======================= DESENHOS (SVG feitos em código) =======================
_T = 'font-family="sans-serif"'
DESENHOS = {
"guarita": f'''<svg viewBox="0 0 320 170" {_T}><rect x="0" y="150" width="320" height="20" fill="#cfd4da"/><rect x="30" y="40" width="110" height="110" fill="#f4f1e8" stroke="#1c3f6e" stroke-width="3"/><rect x="22" y="28" width="126" height="18" fill="#1c3f6e"/><text x="85" y="42" font-size="12" font-weight="bold" fill="#ffc61f" text-anchor="middle">PORTARIA</text><rect x="45" y="58" width="80" height="40" fill="#9fd3e6" stroke="#1c3f6e" stroke-width="2"/><circle cx="85" cy="76" r="9" fill="#e0b090"/><rect x="73" y="85" width="24" height="13" rx="4" fill="#1c3f6e"/><rect x="70" y="110" width="30" height="40" fill="#5b6470"/><rect x="160" y="96" width="12" height="54" fill="#333"/><rect x="172" y="98" width="130" height="10" fill="#d9231a"/><rect x="192" y="98" width="20" height="10" fill="#fff"/><rect x="232" y="98" width="20" height="10" fill="#fff"/><rect x="272" y="98" width="20" height="10" fill="#fff"/><circle cx="166" cy="103" r="8" fill="#333"/></svg>''',
"escudo": f'''<svg viewBox="0 0 320 170" {_T}><path d="M160 12 L230 38 L230 88 C230 128 196 152 160 162 C124 152 90 128 90 88 L90 38 Z" fill="#1c3f6e"/><rect x="134" y="80" width="52" height="40" rx="6" fill="#ffc61f"/><path d="M144 80 v-12 a16 16 0 0 1 32 0 v12" fill="none" stroke="#ffc61f" stroke-width="7"/><circle cx="160" cy="97" r="6" fill="#1c3f6e"/><rect x="157" y="100" width="6" height="12" fill="#1c3f6e"/><text x="40" y="70" font-size="13" fill="#1c3f6e">bens</text><text x="245" y="70" font-size="13" fill="#1c3f6e">pessoas</text><text x="235" y="130" font-size="13" fill="#1c3f6e">informações</text></svg>''',
"ronda": f'''<svg viewBox="0 0 320 170" {_T}><rect x="80" y="18" width="160" height="140" rx="8" fill="#f4f1e8" stroke="#1c3f6e" stroke-width="3"/><rect x="130" y="10" width="60" height="18" rx="4" fill="#1c3f6e"/><g font-size="14" fill="#222"><text x="120" y="55">portas e janelas</text><text x="120" y="83">luzes e aparelhos</text><text x="120" y="111">torneiras e registro</text><text x="120" y="139">extintores</text></g><g stroke="#1b7f2a" stroke-width="4" fill="none"><path d="M96 48 l6 7 l10 -12"/><path d="M96 76 l6 7 l10 -12"/><path d="M96 104 l6 7 l10 -12"/><path d="M96 132 l6 7 l10 -12"/></g></svg>''',
"cracha": f'''<svg viewBox="0 0 320 170" {_T}><path d="M160 0 L135 40 M160 0 L185 40" stroke="#1c3f6e" stroke-width="5"/><rect x="100" y="38" width="120" height="125" rx="10" fill="#fff" stroke="#1c3f6e" stroke-width="3"/><rect x="100" y="38" width="120" height="26" rx="10" fill="#1c3f6e"/><text x="160" y="57" font-size="13" font-weight="bold" fill="#fff" text-anchor="middle">VISITANTE</text><circle cx="160" cy="92" r="16" fill="#cfd4da"/><rect x="140" y="110" width="40" height="10" rx="5" fill="#cfd4da"/><rect x="122" y="130" width="76" height="7" rx="3" fill="#9aa3ad"/><rect x="132" y="144" width="56" height="7" rx="3" fill="#9aa3ad"/></svg>''',
"claviculario": f'''<svg viewBox="0 0 320 170" {_T}><rect x="18" y="8" width="284" height="156" rx="6" fill="#8b5a2b"/><rect x="28" y="18" width="264" height="136" fill="#f4f1e8"/>{"".join(f'<circle cx="{62+i*66}" cy="{32+j*66}" r="4" fill="#333"/><circle cx="{62+i*66}" cy="{46+j*66}" r="7" fill="#c9a227"/><rect x="{60+i*66}" y="{50+j*66}" width="4" height="18" fill="#c9a227"/><rect x="{64+i*66}" y="{60+j*66}" width="6" height="3" fill="#c9a227"/><text x="{62+i*66}" y="{82+j*66}" font-size="11" font-weight="bold" fill="#1c3f6e" text-anchor="middle">{["SALA 1","SALA 2","PORTÃO","COZINHA","DIREÇÃO","DEPÓSITO","QUADRA","SALA 3"][i+4*j]}</text>' for i in range(4) for j in range(2))}</svg>''',
"epi_epc": f'''<svg viewBox="0 0 320 170" {_T}><path d="M40 105 a55 55 0 0 1 110 0 z" fill="#ffc61f" stroke="#a37c00" stroke-width="3"/><rect x="30" y="102" width="130" height="12" rx="6" fill="#e0a800"/><text x="95" y="150" font-size="18" font-weight="bold" fill="#1c3f6e" text-anchor="middle">EPI</text><text x="95" y="166" font-size="11" fill="#555" text-anchor="middle">protege uma pessoa</text><path d="M225 20 L255 120 L195 120 Z" fill="#f26b1d"/><path d="M215 55 L235 55 L241 75 L209 75 Z" fill="#fff"/><path d="M205 90 L245 90 L250 105 L200 105 Z" fill="#fff"/><rect x="185" y="118" width="80" height="10" fill="#333"/><text x="225" y="150" font-size="18" font-weight="bold" fill="#1c3f6e" text-anchor="middle">EPC</text><text x="225" y="166" font-size="11" fill="#555" text-anchor="middle">protege todo mundo</text></svg>''',
"triangulo_fogo": f'''<svg viewBox="0 0 320 170" {_T}><path d="M160 12 L235 145 L85 145 Z" fill="none" stroke="#1c3f6e" stroke-width="5"/><path d="M160 66 c18 20 22 38 8 55 c-4 -10 -10 -14 -16 -16 c4 12 -2 20 -10 22 c-14 -16 -4 -40 18 -61 z" fill="#f26b1d"/><path d="M160 94 c8 10 8 20 2 27 c-6 -2 -10 -8 -8 -16 z" fill="#ffc61f"/><text x="160" y="166" font-size="16" font-weight="bold" fill="#c0261c" text-anchor="middle">CALOR</text><text x="55" y="80" font-size="15" font-weight="bold" fill="#1c3f6e" text-anchor="middle">COMBUS-</text><text x="55" y="97" font-size="15" font-weight="bold" fill="#1c3f6e" text-anchor="middle">TÍVEL</text><text x="268" y="88" font-size="15" font-weight="bold" fill="#1c3f6e" text-anchor="middle">OXIGÊNIO</text></svg>''',
"extintor": f'''<svg viewBox="0 0 320 170" {_T}><rect x="110" y="40" width="60" height="120" rx="22" fill="#d9231a"/><rect x="128" y="22" width="24" height="22" fill="#333"/><path d="M152 28 h30 l8 8" stroke="#333" stroke-width="6" fill="none"/><path d="M128 34 C 90 34 86 70 94 100" stroke="#333" stroke-width="6" fill="none"/><rect x="122" y="80" width="36" height="40" rx="4" fill="#fff"/><text x="140" y="98" font-size="11" font-weight="bold" fill="#d9231a" text-anchor="middle">PQS</text><text x="140" y="112" font-size="11" font-weight="bold" fill="#d9231a" text-anchor="middle">ABC</text><g font-size="15" fill="#222"><text x="196" y="68">A: papel, madeira</text><text x="196" y="94">B: gasolina, gás</text><text x="196" y="120">C: elétrico</text></g></svg>''',
"telefones": f'''<svg viewBox="0 0 320 170" {_T}><g text-anchor="middle"><rect x="10" y="30" width="90" height="110" rx="12" fill="#1c3f6e"/><text x="55" y="88" font-size="34" font-weight="bold" fill="#fff">190</text><text x="55" y="116" font-size="13" fill="#fff">Polícia</text><rect x="115" y="30" width="90" height="110" rx="12" fill="#c0261c"/><text x="160" y="88" font-size="34" font-weight="bold" fill="#fff">192</text><text x="160" y="116" font-size="13" fill="#fff">SAMU</text><rect x="220" y="30" width="90" height="110" rx="12" fill="#e07b00"/><text x="265" y="88" font-size="34" font-weight="bold" fill="#fff">193</text><text x="265" y="116" font-size="13" fill="#fff">Bombeiros</text></g></svg>''',
"lateral": f'''<svg viewBox="0 0 320 170" {_T}><rect x="0" y="140" width="320" height="10" fill="#cfd4da"/><circle cx="60" cy="112" r="20" fill="#e0b090"/><path d="M80 105 Q150 92 230 108 L232 136 Q150 140 82 132 Z" fill="#1c3f6e"/><path d="M228 110 L290 128 L288 140 L226 136 Z" fill="#5b6470"/><path d="M120 110 Q112 88 95 80" stroke="#e0b090" stroke-width="10" fill="none" stroke-linecap="round"/><text x="160" y="40" font-size="15" fill="#1c3f6e" text-anchor="middle" font-weight="bold">pessoa deitada de lado</text><text x="160" y="62" font-size="12" fill="#555" text-anchor="middle">cabeça protegida, nada na boca</text></svg>''',
"porteiro": f'''<svg viewBox="0 0 320 170" {_T}><circle cx="160" cy="45" r="22" fill="#e0b090"/><rect x="138" y="20" width="44" height="12" rx="4" fill="#1c3f6e"/><path d="M118 160 L124 85 Q160 70 196 85 L202 160 Z" fill="#1c3f6e"/><rect x="152" y="80" width="16" height="30" fill="#fff"/><path d="M160 82 l-5 6 l5 18 l5 -18 z" fill="#c0261c"/><rect x="176" y="100" width="18" height="12" rx="2" fill="#ffc61f"/><text x="60" y="80" font-size="13" fill="#1b7f2a">✓ atento</text><text x="230" y="80" font-size="13" fill="#1b7f2a">✓ uniforme</text><text x="40" y="130" font-size="13" fill="#1b7f2a">✓ educado</text><text x="225" y="130" font-size="13" fill="#c0261c">✗ celular</text></svg>''',
"conversa": f'''<svg viewBox="0 0 320 170" {_T}><circle cx="85" cy="110" r="24" fill="#e0b090"/><path d="M50 170 Q85 130 120 170" fill="#1c3f6e"/><circle cx="235" cy="110" r="24" fill="#c99a74"/><path d="M200 170 Q235 130 270 170" fill="#1b7f2a"/><rect x="20" y="15" width="130" height="50" rx="14" fill="#fff" stroke="#1c3f6e" stroke-width="2"/><path d="M70 65 l10 14 l6 -14" fill="#fff" stroke="#1c3f6e" stroke-width="2"/><text x="85" y="46" font-size="13" fill="#1c3f6e" text-anchor="middle">Como posso ajudar?</text><rect x="170" y="15" width="130" height="50" rx="14" fill="#fff" stroke="#1b7f2a" stroke-width="2"/><path d="M230 65 l6 14 l10 -14" fill="#fff" stroke="#1b7f2a" stroke-width="2"/><text x="235" y="46" font-size="13" fill="#1b7f2a" text-anchor="middle">Obrigado!</text></svg>''',
"lupa": f'''<svg viewBox="0 0 320 170" {_T}><rect x="40" y="15" width="170" height="145" rx="6" fill="#fff" stroke="#9aa3ad" stroke-width="2"/><g fill="#9aa3ad">{"".join(f'<rect x="55" y="{30+i*16}" width="{140 if i%3 else 110}" height="6" rx="3"/>' for i in range(8))}</g><rect x="55" y="78" width="120" height="6" rx="3" fill="#ffc61f"/><circle cx="215" cy="85" r="38" fill="rgba(159,211,230,.35)" stroke="#1c3f6e" stroke-width="7"/><path d="M243 113 L285 155" stroke="#1c3f6e" stroke-width="12" stroke-linecap="round"/></svg>''',
"etiquetas": f'''<svg viewBox="0 0 320 170" {_T}><text x="160" y="60" font-size="30" text-anchor="middle" fill="#222">pesca artesanal</text><path d="M70 72 v18 M240 72 v18" stroke="#9aa3ad" stroke-width="2"/><rect x="20" y="92" width="110" height="32" rx="16" fill="#1c3f6e"/><text x="75" y="113" font-size="14" fill="#fff" text-anchor="middle">substantivo</text><rect x="190" y="92" width="110" height="32" rx="16" fill="#1b7f2a"/><text x="245" y="113" font-size="14" fill="#fff" text-anchor="middle">adjetivo</text><text x="75" y="145" font-size="12" fill="#555" text-anchor="middle">dá nome</text><text x="245" y="145" font-size="12" fill="#555" text-anchor="middle">dá característica</text></svg>''',
"comunicacao": f'''<svg viewBox="0 0 320 170" {_T}><g text-anchor="middle"><rect x="5" y="55" width="90" height="56" rx="10" fill="#1c3f6e"/><text x="50" y="88" font-size="14" fill="#fff">quem fala</text><rect x="115" y="55" width="90" height="56" rx="10" fill="#ffc61f"/><text x="160" y="88" font-size="14" fill="#222">mensagem</text><rect x="225" y="55" width="90" height="56" rx="10" fill="#1b7f2a"/><text x="270" y="88" font-size="14" fill="#fff">quem ouve</text><text x="50" y="135" font-size="12" fill="#555">emotiva</text><text x="160" y="135" font-size="12" fill="#555">poética</text><text x="270" y="135" font-size="12" fill="#555">conativa</text></g><path d="M97 83 h14 M207 83 h14" stroke="#555" stroke-width="3"/><path d="M107 78 l6 5 l-6 5 M217 78 l6 5 l-6 5" stroke="#555" stroke-width="3" fill="none"/></svg>''',
"cao_livro": f'''<svg viewBox="0 0 320 170" {_T}><ellipse cx="160" cy="70" rx="40" ry="34" fill="#a86b3c"/><ellipse cx="118" cy="78" rx="14" ry="30" fill="#7a4a24"/><ellipse cx="202" cy="78" rx="14" ry="30" fill="#7a4a24"/><circle cx="146" cy="64" r="5" fill="#222"/><circle cx="174" cy="64" r="5" fill="#222"/><ellipse cx="160" cy="84" rx="9" ry="6" fill="#222"/><rect x="128" y="50" width="26" height="16" rx="7" fill="none" stroke="#222" stroke-width="2"/><rect x="166" y="50" width="26" height="16" rx="7" fill="none" stroke="#222" stroke-width="2"/><path d="M154 58 h12" stroke="#222" stroke-width="2"/><path d="M90 120 L160 108 L230 120 L230 160 L160 148 L90 160 Z" fill="#fff" stroke="#1c3f6e" stroke-width="3"/><path d="M160 108 V148" stroke="#1c3f6e" stroke-width="2"/></svg>''',
"silabas": f'''<svg viewBox="0 0 320 170" {_T}><g text-anchor="middle"><rect x="30" y="40" width="80" height="60" rx="10" fill="#c0261c"/><text x="70" y="80" font-size="28" font-weight="bold" fill="#fff">LÁ</text><rect x="120" y="40" width="80" height="60" rx="10" fill="#e9ecef"/><text x="160" y="80" font-size="28" fill="#222">GRI</text><rect x="210" y="40" width="80" height="60" rx="10" fill="#e9ecef"/><text x="250" y="80" font-size="28" fill="#222">MA</text><text x="70" y="125" font-size="12" fill="#555">antepenúltima</text><text x="160" y="125" font-size="12" fill="#555">penúltima</text><text x="250" y="125" font-size="12" fill="#555">última</text><text x="160" y="155" font-size="14" fill="#c0261c" font-weight="bold">sílaba forte = tônica</text></g></svg>''',
"pizza": f'''<svg viewBox="0 0 320 170" {_T}><g transform="translate(110 85)">{"".join(f'<path d="M0 0 L{70*__import__("math").cos(__import__("math").radians(-90+i*45)):.1f} {70*__import__("math").sin(__import__("math").radians(-90+i*45)):.1f} A70 70 0 0 1 {70*__import__("math").cos(__import__("math").radians(-45+i*45)):.1f} {70*__import__("math").sin(__import__("math").radians(-45+i*45)):.1f} Z" fill="{"#f26b1d" if i<3 else "#ffe8a3"}" stroke="#a37c00" stroke-width="2"/>' for i in range(8))}</g><text x="250" y="80" font-size="40" font-weight="bold" fill="#1c3f6e" text-anchor="middle">3</text><rect x="225" y="88" width="50" height="4" fill="#1c3f6e"/><text x="250" y="128" font-size="40" font-weight="bold" fill="#1c3f6e" text-anchor="middle">8</text></svg>''',
"regra_tres": f'''<svg viewBox="0 0 320 170" {_T}><g font-size="22" text-anchor="middle" fill="#222"><text x="95" y="45">15 min</text><text x="225" y="45">2 km</text><text x="95" y="150">60 min</text><text x="225" y="150" fill="#c0261c" font-weight="bold">8 km</text></g><path d="M150 38 h20 M150 143 h20" stroke="#777" stroke-width="3"/><g stroke="#1b7f2a" stroke-width="3" fill="none"><path d="M95 58 V120 M87 110 L95 122 L103 110"/><path d="M225 58 V120 M217 110 L225 122 L233 110"/></g><g font-size="18" font-weight="bold" fill="#1b7f2a"><text x="108" y="96">×4</text><text x="238" y="96">×4</text></g></svg>''',
"cem": f'''<svg viewBox="0 0 320 170" {_T}><g transform="translate(95 10)">{"".join(f'<rect x="{c*15}" y="{r*15}" width="13" height="13" fill="{"#1b7f2a" if r*10+c<30 else "#e9ecef"}"/>' for r in range(10) for c in range(10))}</g><text x="270" y="90" font-size="28" font-weight="bold" fill="#1b7f2a" text-anchor="middle">30%</text><text x="270" y="112" font-size="11" fill="#555" text-anchor="middle">30 de 100</text></svg>''',
"barras": f'''<svg viewBox="0 0 320 170" {_T}><path d="M30 145 H300" stroke="#555" stroke-width="2"/>{"".join(f'<rect x="{45+i*52}" y="{145-v*1.4:.0f}" width="34" height="{v*1.4:.0f}" fill="{"#c0261c" if v==88 else "#1c3f6e"}"/><text x="{62+i*52}" y="{140-v*1.4:.0f}" font-size="12" text-anchor="middle" fill="#222">{v}</text><text x="{62+i*52}" y="162" font-size="11" text-anchor="middle" fill="#555">{s}</text>' for i,(v,s) in enumerate([(88,"5º"),(75,"6º"),(75,"7º"),(70,"8º"),(55,"9º")]))}</svg>''',
"luzes": f'''<svg viewBox="0 0 320 170" {_T}>{"".join(f'<circle cx="{70+i*90}" cy="65" r="30" fill="{c}"/><rect x="{60+i*90}" y="95" width="20" height="14" fill="#555"/><text x="{70+i*90}" y="135" font-size="15" text-anchor="middle" fill="#222">a cada {t} s</text>' for i,(c,t) in enumerate([("#d9231a",3),("#1b7f2a",4),("#1c6fd1",6)]))}<text x="160" y="162" font-size="15" font-weight="bold" fill="#1c3f6e" text-anchor="middle">juntas a cada 12 s (MMC)</text></svg>''',
"balanca": f'''<svg viewBox="0 0 320 170" {_T}><rect x="155" y="40" width="10" height="110" fill="#555"/><rect x="120" y="150" width="80" height="10" fill="#555"/><rect x="50" y="40" width="220" height="8" fill="#555"/><path d="M80 48 L55 100 M80 48 L105 100 M240 48 L215 100 M240 48 L265 100" stroke="#555" stroke-width="2"/><path d="M45 100 h70 a35 12 0 0 1 -70 0z" fill="#ffc61f"/><path d="M205 100 h70 a35 12 0 0 1 -70 0z" fill="#ffc61f"/><rect x="42" y="72" width="76" height="28" rx="5" fill="#fff" stroke="#1c3f6e" stroke-width="2"/><rect x="212" y="72" width="56" height="28" rx="5" fill="#fff" stroke="#1c3f6e" stroke-width="2"/><text x="80" y="92" font-size="16" font-weight="bold" text-anchor="middle" fill="#1c3f6e">3x + 120</text><text x="240" y="92" font-size="16" font-weight="bold" text-anchor="middle" fill="#1c3f6e">870</text><text x="160" y="28" font-size="20" font-weight="bold" text-anchor="middle" fill="#1b7f2a">=</text></svg>''',
}

if __name__ == "__main__":
    import collections
    ids = [l["id"] for l in L]
    assert len(ids) == len(set(ids)), "ids de lição repetidos"
    for l in L:
        assert len(l["cartoes"]) >= 2, l["id"]
        for c in l["cartoes"]:
            if "svg" in c: assert c["svg"] in DESENHOS, (l["id"], c["svg"])
    print(len(L), "lições", sum(len(l["cartoes"]) for l in L), "cartões", dict(collections.Counter(l["disc"] for l in L)))
