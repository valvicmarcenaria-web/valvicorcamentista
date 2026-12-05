# -*- coding: utf-8 -*-
"""Dados do relatório de perda operacional — Lavanderia 1, obra Nádia.

Editar aqui; o layout está em gerar-perda-lavanderia-nadia.py.

ESTADO: o serviço NÃO está concluído. Falta uma quarta ida para cortar as
portas, que saíram da fábrica sem corte, e instalar.

FONTES (tudo conferido, nada estimado salvo onde está dito):
  · painel/programacao-semana-01-04-12.html — linhas "César e Wallace" e "Karla"
  · Transcrições dos áudios Jonathan↔César de 05/12/2026, 09:29 e 09:33
  · Informação do Jonathan em 05/12: falta mais um dia para portas e instalação
  · N.GESTAO 2, aba 'Nadia ' — bloco 3 (Lavandeira 1: Cesar, 2,5%, R$ 116,61)
  · N.GESTAO 1, aba 'Pagamentos 2026' linha 63 — Nádia: recebido R$ 45.000, saldo R$ 67.500
  · N.GESTAO 1, aba 'O mês' — custo fixo de novembro/2026: R$ 108.942,70
"""

PROFISSIONAL = 'César'
VINCULO      = 'PJ · R$ 3.800,00/mês · 2,5% de comissão'
OBRA         = 'Nádia Naouaf'
NPROJETO     = '79'
AMBIENTE     = 'Lavanderia 1'
VALOR_AMB    = 'R$ 4.910,00'
DIARIAS_TXT  = '2 diárias previstas · 4 reais'
PERIODO      = 'Desde 02/12 · serviço em aberto'
EMISSAO      = '05/12/2026'

# (dia, planejado, o que aconteceu)
LINHA_TEMPO = [
    ('Ter<br>01/12',
     'Concluir a fabricação da lavanderia 1. <b>Embalar mesmo sem o puxador — mas passar '
     'antes pela conferência da Bruna.</b>',
     'Embarcou com <b>as portas sem corte</b>. Só o puxador estava autorizado a faltar; '
     'a conferência não barrou o resto.'),
    ('Qua<br>02/12',
     'Montagem — <b>dia 1 de 2</b>. Carreto da Nádia agendado para este mesmo dia, caminhão HR.',
     'Carreto chegou <b>perto da hora do almoço</b>. Carregar, levar, descarregar, preparar o '
     'lugar e posicionar os módulos consumiram <b>meia diária</b>.'),
    ('Qui<br>03/12',
     'Montagem — <b>dia 2 de 2</b>. Serviço fechado na quinta.',
     'Montagem com <b>recorte e tubo pendentes</b> e <b>fita de borda em falta</b>. '
     'O serviço não fechou.'),
    ('Sex<br>04/12',
     'Início da montagem da <b>cozinha</b> (R$ 56.610,00) com Ramon, César, Wallace e Rafael.',
     'César na obra, ainda na lavanderia. <b>A montagem da cozinha não começou.</b>'),
    ('A<br>fazer',
     '— nada previsto: o serviço deveria estar fechado há dois dias.',
     '<b>Falta uma quarta ida:</b> cortar as portas que saíram sem corte e instalar.'),
]

CITACAO_1 = ('“Se tivesse tudo ok, tudo certinho, se tivesse <b>entregue lá um dia antes</b>… '
             'o carreto já foi chegar lá, já era quase na hora do almoço. Chegou, carregou, '
             'levou, descarregou, até que a gente vai preparar o lugar… então perderia muito tempo.”')
CITACAO_2 = ('“O pensamento do senhor aí <b>não foi errado</b>: se tivesse tudo lá, '
             '<b>dá para montar com dois dias</b>, nem que a gente ficava um pouco após o horário.”')

DIAGNOSTICO = (
    'A estimativa de <b>dois dias</b> estava certa — o próprio César confirma. Falharam duas '
    'coisas, e as duas estão escritas na programação. <b>Primeira:</b> o carreto e o início da '
    'montagem foram marcados <b>para o mesmo dia</b>; material e montagem disputando o mesmo '
    'turno custam meio dia de produção, sempre. <b>Segunda:</b> a programação de terça autorizava '
    'embarcar faltando <b>um item só, o puxador</b>, e mandava passar pela conferência da Bruna — '
    'mas as portas saíram <b>sem corte</b>, junto com recorte, tubo e fita pendentes. '
    'Não é só sequência: é peça que embarcou sem estar fechada.'
)

# (item, detalhe, valor em R$, destaque?)
CONTA = [
    ('Mão de obra prevista', '2 diárias × R$ 172,73 — serviço fechado na quinta', 345.45, False),
    ('Mão de obra real', '4 diárias — três gastas e uma ainda por fazer', 690.91, False),
    ('Desembolso extra com o César', '2 diárias a mais · +100% sobre o previsto', 345.45, True),
    ('Custo fixo consumido sem produção',
     'R$ 108.942,70/mês ÷ 22 dias ÷ 14 pessoas × 2 diárias', 707.42, False),
    ('CUSTO TOTAL DA FALHA — César', 'desembolso + custo fixo absorvido', 1052.87, True),
]

NOTA_WALLACE = ('O plano punha <b>César e Wallace</b> na mesma frente. Se o Wallace esteve os '
                'mesmos dias e na mesma faixa de custo, a perda dobra: <b>R$ 2.105,75</b>.')

CESAR_TITULO = 'O César entrega o dobro e recebe o mesmo'
CESAR_TEXTO = (
    'A comissão dele pela lavanderia 1 é <b>R$ 116,61</b> e <b>não muda com o atraso</b> — é 2,5% '
    'sobre o ambiente, não sobre o tempo. Com as 2 diárias previstas, a comissão rende '
    '<b>R$ 58,31 por dia de trabalho</b>. Com 4 diárias, rende <b>R$ 29,15</b>: cai pela metade. '
    'As duas diárias extras valeriam <b>R$ 116,61</b> de comissão se estivessem em outro ambiente '
    '— exatamente o valor da lavanderia inteira. <b>Ele faz a lavanderia duas vezes e recebe por '
    'uma.</b> A empresa se prejudicou em R$ 1.052,87 e prejudicou o profissional no mesmo erro.'
)

# (título, texto)
LEITURAS = [
    ('A mão de obra do ambiente dobrou',
     'Previstas 2 diárias do César (R$ 345,45). Serão 4 (R$ 690,91). <b>+100%</b> — '
     'sem nenhuma mudança de escopo.'),
    ('O estouro custa 3× a comissão do ambiente inteiro',
     'A comissão do César pela lavanderia 1 é R$ 116,61. O estouro de mão de obra é '
     '<b>R$ 345,45</b> — quase o triplo do que o ambiente inteiro remunera o profissional.'),
    ('A produtividade do ambiente caiu pela metade',
     'Previsto: 4 diárias-pessoa para R$ 4.910,00, ou <b>R$ 1.227,50 de contrato por '
     'diária-pessoa</b>. Real: 8 diárias-pessoa, <b>R$ 613,75</b>. A mesma obra, metade do '
     'rendimento.'),
]

EXPOSICAO = [
    ('A lavanderia ainda está aberta',
     'Falta uma quarta ida para cortar as portas e instalar — mais uma saída de equipe, '
     'mais um deslocamento, numa obra que deveria estar fechada desde quinta.'),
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
    'faixa de R$ 500,00 a R$ 1.000,00 pela referência dos carretos de novembro — dezembro ainda '
    'não tem fluxo de caixa lançado. <b>Não houve frete extra até aqui</b>, e por isso o custo '
    'logístico da falha já está na conta acima: não é dinheiro a mais, é dia de trabalho a menos '
    'pelo mesmo frete. <b>A quarta ida muda isso</b> — ela é um deslocamento que não estava '
    'previsto em lugar nenhum e que só existe porque as portas saíram sem corte.'
)

CORRECAO = (
    '<b>Nada embarca sem estar fechado, e o carreto sai na véspera.</b> A conferência antes do '
    'carregamento barra a peça incompleta, e o material chega à obra no dia anterior ao início '
    'da montagem. Peça que falta vira pendência na fábrica, onde custa R$ 172,73 o dia — e não na '
    'obra, onde custa o dia inteiro de dois montadores, o frete já pago e mais uma viagem.'
)
