# -*- coding: utf-8 -*-
"""Dados do relatório de perda operacional — Lavanderia 1, obra Nádia.

Editar aqui; o layout está em gerar-perda-lavanderia-nadia.py.

FONTES (tudo conferido, nada estimado salvo onde está dito):
  · painel/programacao-semana-01-04-12.html — linhas "César e Wallace" e "Karla"
  · Transcrições dos áudios Jonathan↔César de 05/12/2026, 09:29 e 09:33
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
PERIODO      = 'Quarta 02 a sexta 04/12/2026'
EMISSAO      = '05/12/2026'

# (dia, planejado, o que aconteceu)
LINHA_TEMPO = [
    ('Qua<br>02/12',
     'Montagem da lavanderia 1 — <b>dia 1 de 2</b>. Carreto da Nádia agendado para '
     'este mesmo dia, caminhão HR.',
     'Carreto chegou <b>perto da hora do almoço</b>. Carregar, levar, descarregar, '
     'preparar o lugar e posicionar os módulos consumiram <b>meia diária</b>.'),
    ('Qui<br>03/12',
     'Montagem da lavanderia 1 — <b>dia 2 de 2</b>. Serviço fechado na quinta.',
     'Montagem em andamento com <b>recorte e tubo pendentes</b> e <b>fita de borda em '
     'falta</b>. O serviço não fechou.'),
    ('Sex<br>04/12',
     'Início da montagem da <b>cozinha</b> (R$ 56.610,00) com Ramon, César, Wallace '
     'e Rafael.',
     'César <b>na obra concluindo a lavanderia</b>. A montagem da cozinha não começou.'),
]

CITACAO_1 = ('“Se tivesse tudo ok, tudo certinho, se tivesse <b>entregue lá um dia antes</b>… '
             'o carreto já foi chegar lá, já era quase na hora do almoço. Chegou, carregou, '
             'levou, descarregou, até que a gente vai preparar o lugar… então perderia muito tempo.”')
CITACAO_2 = ('“O pensamento do senhor aí <b>não foi errado</b>: se tivesse tudo lá, '
             '<b>dá para montar com dois dias</b>, nem que a gente ficava um pouco após o horário.”')

DIAGNOSTICO = (
    'A estimativa de <b>dois dias</b> estava certa — o próprio César confirma. O que falhou foi a '
    '<b>sequência</b>: a programação da semana colocou o carreto e o início da montagem '
    '<b>no mesmo dia</b>. Material e montagem disputando o mesmo turno custam meio dia de '
    'produção, sempre. Somam-se a isso três itens que deveriam estar fechados antes do '
    'carregamento: <b>o recorte, o tubo e a fita de borda</b>.'
)

# (item, detalhe, valor em R$, destaque?)
CONTA = [
    ('Meia diária de quarta', 'carreto ao meio-dia · 0,5 × R$ 172,73', 86.36, False),
    ('Sexta-feira inteira', 'conclusão fora do prazo · 1,0 × R$ 172,73', 172.73, False),
    ('Desembolso extra com o César', 'o que a empresa pagou a mais, em caixa', 259.09, True),
    ('Custo fixo consumido sem produção',
     'R$ 108.942,70/mês ÷ 22 dias ÷ 14 pessoas × 1,5 diária', 530.57, False),
    ('CUSTO TOTAL DA FALHA — César', 'desembolso + custo fixo absorvido', 789.66, True),
]

NOTA_WALLACE = ('O plano punha <b>César e Wallace</b> na mesma frente. Se o Wallace esteve os '
                'mesmos dias e na mesma faixa de custo, a perda dobra: <b>R$ 1.579,31</b>.')

# (título, texto)
LEITURAS = [
    ('A mão de obra do ambiente estourou 50%',
     'Previstas 2 diárias do César (R$ 345,45). Foram 3 (R$ 518,18). O ambiente custou '
     'metade a mais do que foi planejado — sem nenhuma mudança de escopo.'),
    ('O erro custou 2,2× a comissão do ambiente inteiro',
     'A comissão do César pela lavanderia 1 é <b>R$ 116,61</b> (2,5% sobre a receita líquida '
     'de R$ 4.664,50). O atraso custou <b>R$ 259,09</b> em desembolso. A empresa gastou com a '
     'falha mais que o dobro do que o ambiente inteiro remunera o profissional.'),
    ('1,5 diária de capacidade não virou obra',
     'A lavanderia 1 consome 4 diárias-pessoa e vale R$ 4.910,00 — <b>R$ 1.227,50 de contrato '
     'por diária-pessoa</b>. A meia quarta e a sexta somam <b>R$ 1.841,25</b> de capacidade de '
     'produção que não avançou o contrato.'),
]

EXPOSICAO = [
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
    'não tem fluxo de caixa lançado. <b>Não houve frete extra.</b> O que mudou foi o rendimento: '
    'entregue na terça, a quarta renderia um dia inteiro de montagem; entregue na quarta, rendeu '
    'meio. Por isso <b>o custo logístico da falha já está na conta acima</b>, na linha da meia '
    'diária — não é dinheiro a mais, é dia de trabalho a menos pelo mesmo frete. Só haveria frete '
    'extra se uma segunda viagem tivesse sido necessária para levar o que faltou, e não há '
    'lançamento que comprove isso.'
)

CORRECAO = (
    '<b>Carreto sempre no dia anterior ao início da montagem</b>, com conferência de fechamento '
    '— portas, ferragem e fita — <b>antes</b> do carregamento. Item que falta não embarca e não '
    'vira problema na obra: vira pendência na fábrica, onde custa menos.'
)
