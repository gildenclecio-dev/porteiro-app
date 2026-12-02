# -*- coding: utf-8 -*-
# Complementos das questões (aplicados pelo build.py por cima de questoes_src.py):
#   TEXTO[id] – texto de apoio. Imagem da prova: 1ª linha entre colchetes = descrição da imagem;
#               linhas seguintes = o que está escrito nela (o app mostra como um cartaz).
#   IMG[id]   – desenho (nome em DESENHOS de licoes_src.py) mostrado junto com a descrição.
#   EXP[id]   – explicação falada, em tom de professor: explica o raciocínio e o passo a passo
#               e só no FIM diz a letra certa ("... Por isso, a resposta é a letra B.").
#               Sem EXP, vale o exp de questoes_src.py (formato antigo, "Resposta: letra X. ...").

TEXTO = {
 "s26-04": "[Cartaz da campanha Janeiro Branco 2026, que fala de saúde mental. Nele está escrito:]\nJaneiro Branco 2026\nPAZ. EQUILÍBRIO. SAÚDE MENTAL.",
 "s26-06": "[Cartaz publicitário de uma empresa que aluga equipamentos. Nele está escrito:]\nALUGA-SE\nEQUIPAMENTOS, SUPORTE, SUPRIMENTOS, GESTÃO\nTUDO INCLUSO",
 "sob-02": "[Cartaz de divulgação de um festival em Sobradinho-BA. Nele está escrito:]\nSOBRADINHO-BA\n2º FESTIVAL TERRITORIAL DA PESCA ARTESANAL E AQUICULTURA\nSegurança Alimentar e Sustentabilidade: Nosso Rio, Nossa Casa Comum!",
 "sob-05": "[Cartaz da campanha de trânsito Maio Amarelo. Nele está escrito:]\nPERCEBA O RISCO, PROTEJA A VIDA",
 "sob-08": "[Capa de uma reportagem sobre o Vale do São Francisco. Nela está escrito:]\nVALE DO SÃO FRANCISCO\nUM OÁSIS DO NORDESTE",
 "lag-03": "[Foto de um painel publicitário de uma cartomante (o nome da pessoa foi trocado). Nele está escrito:]\nTaralóga Rosa\nEspecialista em casos amorosos\nBúzios – Tarot – Cartas",
 "lag-04": "[Foto de um cachorro com o focinho sobre um livro aberto, como se estivesse lendo. Não há palavras na imagem.]",
 "s23-03": "[Cartaz de uma campanha de doação de leite materno. Nele está escrito:]\nSeja doadora de leite materno e faça a diferença na vida de muitas crianças.",
 "s25-04": "[Cartaz de campanha. Nele está escrito:]\nInstituto Nacional de Ciência e Tecnologia\nCombate à Fome",
 "s25-08": "[Placa na entrada de um estabelecimento. Nela está escrito:]\nPROIBIDO O INGRESSO E A PERMANÊNCIA DE PESSOAS UTILIZANDO CAPACETE OU QUALQUER TIPO DE COBERTURA QUE OCULTE A FACE.\n(Lei Estadual nº 14.955/13 – SP)",
 "and-01": "[Capa de um livro. O título é:]\nNossos corações brincam de telefone sem fio",
 "and-06": "[Desenho sem palavras: uma mulher com o rosto virado, se protegendo, com a mão aberta estendida para a frente, num gesto de “pare”.]",
 "and-11": "[Figura dividida em 8 partes iguais. 3 partes estão pintadas de escuro.]",
}

IMG = {
 "lag-04": "cao_livro",
 "and-06": "mao_pare",
 "and-11": "oito_partes",
}

EXP = {}
