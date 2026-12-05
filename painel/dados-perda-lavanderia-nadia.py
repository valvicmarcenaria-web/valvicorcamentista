# -*- coding: utf-8 -*-
"""Dados do relatório de perda operacional — Lavanderia 1, obra Nádia.

Editar aqui; o layout está em gerar-perda-lavanderia-nadia.py.

ESTADO: o serviço NÃO está concluído. Faltam 2 h de acabamento nas portas,
na fábrica, e meia diária do César instalando na obra.

O QUE NÃO ACONTECEU (corrigido pelo Jonathan em 05/12): as portas não
deixaram de ser conferidas — elas simplesmente não foram produzidas. O
Jonathan autorizou o início da montagem sem elas. Não é falha de
conferência; é decisão consciente, e o que este relatório mede é o preço
dela. O Wallace também não trabalhou na sexta: a sexta foi só do César.

FONTES:
  · painel/programacao-semana-01-04-12.html — linhas "César e Wallace" e "Karla"
  · Transcrições dos áudios Jonathan↔César de 05/12/2026, 09:29 e 09:33
  · Correções do Jonathan em 05/12 (portas, Wallace, 2 h + meia diária restantes)
  · N.GESTAO 2, aba 'Nadia ' — Lavandeira 1: Cesar, 2,5%, R$ 116,61
  · N.GESTAO 1, 'Pagamentos 2026' linha 63 — saldo R$ 67.500 · 'O mês' — custo fixo R$ 108.942,70
"""

PROFISSIONAL = 'César'
VINCULO      = 'PJ · R$ 3.800,00/mês · 2,5% de comissão'
OBRA         = 'Nádia Naouaf'
NPROJETO     = '79'
AMBIENTE     = 'Lavanderia 1'
VALOR_AMB    = 'R$ 4.910,00'
DIARIAS_TXT  = '2 diárias previstas · 3,5 reais'
PERIODO      = 'Desde 02/12 · serviço em aberto'
EMISSAO      = '05/12/2026'

# (dia, planejado, o que aconteceu)
LINHA_TEMPO = [
    ('Ter<br>01/12',
     'Concluir a fabricação da lavanderia 1. Embalar mesmo sem o puxador.',
     '<b>As portas não foram produzidas.</b> O Jonathan autorizou começar a montagem '
     'sem elas, para não perder a semana.'),
    ('Qua<br>02/12',
     'Montagem — <b>dia 1 de 2</b>, César e Wallace. Carreto da Nádia agendado para '
     'este mesmo dia, caminhão HR.',
     'Carreto chegou <b>perto da hora do almoço</b>. Carregar, levar, descarregar, preparar o '
     'lugar e posicionar os módulos consumiram <b>meia diária</b> dos dois.'),
    ('Qui<br>03/12',
     'Montagem — <b>dia 2 de 2</b>. Serviço fechado na quinta.',
     'Montagem com <b>recorte e tubo pendentes</b> e <b>fita de borda em falta</b>. '
     'O serviço não fechou.'),
    ('Sex<br>04/12',
     'Início da montagem da <b>cozinha</b> (R$ 56.610,00) com Ramon, César, Wallace e Rafael.',
     '<b>Só o César</b> ficou na lavanderia. A montagem da cozinha não começou.'),
    ('A<br>fazer',
     '— nada previsto: o serviço deveria estar fechado há dois dias.',
     '<b>2 h de acabamento nas portas</b>, na fábrica, e <b>meia diária do César</b> '
     'instalando na obra. É a quarta ida.'),
]

CITACAO_1 = ('“Se tivesse tudo ok, tudo certinho, se tivesse <b>entregue lá um dia antes</b>… '
             'o carreto já foi chegar lá, já era quase na hora do almoço. Chegou, carregou, '
             'levou, descarregou, até que a gente vai preparar o lugar… então perderia muito tempo.”')
CITACAO_2 = ('“O pensamento do senhor aí <b>não foi errado</b>: se tivesse tudo lá, '
             '<b>dá para montar com dois dias</b>, nem que a gente ficava um pouco após o horário.”')

DIAGNOSTICO = (
    'A estimativa de <b>dois dias</b> estava certa — o próprio César confirma. O ambiente é que '
    'não estava pronto para ser montado em dois dias, por duas razões distintas. '
    '<b>A produção não entregou as portas</b>: diante disso, a direção autorizou começar sem elas '
    'para não perder a semana — decisão consciente, e o que está medido aqui é o preço dela. '
    'E <b>o carreto foi marcado para o mesmo dia do início da montagem</b>: esse é erro de '
    'sequência puro, material e montagem disputando o mesmo turno custam meia diária, sempre. '
    'O resultado dos dois é <b>fracionamento</b>: um ambiente de 2 idas virou 4.'
)

# (item, detalhe, valor em R$, destaque?)
CONTA = [
    ('Mão de obra prevista — César', '2 diárias × R$ 172,73 · serviço fechado na quinta', 345.45, False),
    ('Sexta-feira inteira', 'só o César na obra · 1,0 × R$ 172,73', 172.73, False),
    ('Meia diária instalando as portas', 'a fazer · 0,5 × R$ 172,73', 86.36, False),
    ('2 h de acabamento nas portas', 'na fábrica · 2 × R$ 21,59', 43.18, False),
    ('Desembolso extra', '1,5 diária + 2 h · <b>+75%</b> sobre o previsto', 302.27, True),
    ('Custo fixo consumido sem produção',
     'R$ 108.942,70/mês ÷ 22 dias ÷ 14 pessoas × 1,75 diária-pessoa', 618.99, False),
    ('CUSTO TOTAL DA PERDA DE EFICIÊNCIA', 'desembolso + custo fixo absorvido', 921.27, True),
]

NOTA_WALLACE = ('O <b>Wallace cumpriu as 2 diárias previstas</b> e não entra no estouro: a sexta '
                'foi só do César. A meia diária perdida no carreto na quarta atingiu os dois, mas '
                'coube dentro dos dias que o Wallace já tinha reservados.')

CESAR_TITULO = 'O César trabalha 75% a mais e recebe o mesmo'
CESAR_TEXTO = (
    'A comissão dele pela lavanderia 1 é <b>R$ 116,61</b> e <b>não muda</b> — é 2,5% sobre o '
    'ambiente, não sobre o tempo. Com as 2 diárias previstas, rende <b>R$ 58,31 por dia de '
    'trabalho</b>. Com 3,5 diárias, rende <b>R$ 33,32</b>: cai 43%. A diária e meia a mais '
    'valeria <b>R$ 87,46</b> de comissão se estivesse em outro ambiente. A empresa perdeu '
    'R$ 921,27 e o profissional perdeu R$ 87,46 — <b>no mesmo erro, e nenhum dos dois o causou</b>.'
)

# (título, texto)
LEITURAS = [
    ('A mão de obra do César subiu 75%',
     'Previstas 2 diárias (R$ 345,45). Serão 3,5 (R$ 604,55). O ambiente não mudou de escopo: '
     'mudou de número de idas.'),
    ('O estouro custa 2,6× a comissão do ambiente inteiro',
     'Desembolso extra de <b>R$ 302,27</b> contra uma comissão de R$ 116,61. A empresa gasta com '
     'a ineficiência mais que o dobro do que o ambiente inteiro remunera o profissional.'),
    ('A produtividade caiu 30% e o ambiente virou 4 idas',
     'Previsto: 4 diárias-pessoa para R$ 4.910,00, ou <b>R$ 1.227,50 de contrato por '
     'diária-pessoa</b>. Real: 5,75 diárias-pessoa, <b>R$ 853,91</b>. Cada ida a mais tem '
     'deslocamento, preparação e rearranjo que não produzem móvel.'),
]

EXPOSICAO = [
    ('A lavanderia ainda está aberta',
     'Faltam 2 h de acabamento e meia diária de instalação — numa obra que deveria estar '
     'fechada desde quinta.'),
    ('A cozinha é metade do projeto e escorregou',
     'R$ 56.610,00 · 50,3% da Nádia. A montagem deveria ter começado na sexta 04/12. '
     'A entrega prevista é <b>17/12</b> — restam 8 dias úteis.'),
    ('R$ 67.500,00 a receber dependem da entrega',
     'A Nádia pagou R$ 45.000,00 de R$ 112.500,00. Faltam <b>60% do contrato</b>.'),
    ('O serviço feito não está registrado',
     'Na ficha da Nádia, “Fabricado em” e “Montado em” da lavanderia 1 continuam <b>vazios</b>. '
     'Sem a data, o ambiente não entra em Fabricado nem em Entregue no fechamento do mês.'),
]

LOGISTICA = (
    'O carreto custaria <b>o mesmo</b> na terça ou na quarta: é uma viagem de caminhão HR, na '
    'faixa de R$ 500,00 a R$ 1.000,00 pela referência de novembro — dezembro ainda não tem fluxo '
    'lançado. <b>Não houve frete extra até aqui</b>, e por isso esse custo já está na conta acima: '
    'não é dinheiro a mais, é dia de trabalho a menos pelo mesmo frete. <b>A quarta ida muda '
    'isso</b> — é um deslocamento que não estava previsto em lugar nenhum e que existe só porque '
    'as portas ficaram para depois. Quando ela sair, o valor entra aqui.'
)

CORRECAO = (
    '<b>Ambiente incompleto não vira ida à obra: vira data.</b> Quando uma peça não fica pronta, '
    'a decisão de começar assim mesmo precisa vir com a conta na mesa — aqui ela foi de '
    'R$ 921,27 e uma viagem a mais, para economizar dias que no fim não se economizaram. '
    'E o carreto sai <b>na véspera</b> do início da montagem, nunca no mesmo dia.'
)
