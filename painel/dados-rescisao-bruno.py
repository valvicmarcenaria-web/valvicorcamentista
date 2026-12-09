# -*- coding: utf-8 -*-
"""Simulação de rescisão — Bruno Cesar de Souza Castro.

Editar aqui; o layout está em gerar-rescisao-bruno.py.

SIMULAÇÃO, não cálculo oficial. O cálculo que vale é o do contador, sobre a
folha de pagamento. Serve para dimensionar o caixa e conferir o que vier.

Premissas dadas pelo Jonathan em 09/12/2026: dispensa sem justa causa,
aviso prévio indenizado, multa de 40% do FGTS, salário de R$ 2.000,00.
"""

COLABORADOR = 'Bruno Cesar de Souza Castro'
ADMISSAO    = '15/09/2026'
DESLIGAMENTO= '10/12/2026'
SALARIO     = 'R$ 2.000,00'
MODALIDADE  = 'Dispensa sem justa causa · aviso prévio indenizado'
EMISSAO     = '09/12/2026'

PROJECAO = (
    'O aviso prévio indenizado é de <b>30 dias</b> — Bruno tem menos de um ano de casa, e a '
    'Lei 12.506/2011 só acrescenta 3 dias por ano completo. Esses 30 dias <b>projetam o contrato</b> '
    'para efeito de 13º e férias (art. 487 §1º da CLT, Súmula 371 do TST): a data que conta para os '
    'avos é <b>09/01/2027</b>, não 10/12. É isso que leva o 13º e as férias de 3/12 para <b>4/12</b> '
    '— uma parcela a mais de cada, R$ 388,89 no total.'
)

# (verba, memória de cálculo, valor)
PROVENTOS = [
    ('Saldo de salário', '10 dias de dezembro · R$ 2.000,00 ÷ 30 × 10', 666.67),
    ('Aviso prévio indenizado', '30 dias · menos de 1 ano de casa', 2000.00),
    ('13º salário proporcional', '4/12 · set, out, nov e dez (com a projeção)', 666.67),
    ('Férias proporcionais', '4/12 · períodos aquisitivos de 15/09 a 09/01', 666.67),
    ('1/3 constitucional sobre as férias', 'um terço de R$ 666,67', 222.22),
]
BRUTO = 4222.22

DESCONTOS = [
    ('INSS sobre o saldo de salário', '7,5% sobre R$ 666,67', 50.00),
    ('INSS sobre o 13º', 'alíquota própria, calculada em separado', 50.00),
    ('IRRF', 'base muito abaixo da faixa de tributação', 0.00),
]
DESC_TOTAL = 100.00
LIQUIDO    = 4122.22

# (linha, base, valor)
FGTS_DEP = [
    ('Setembro · 16 dias', 'R$ 1.066,67', 85.33),
    ('Outubro', 'R$ 2.000,00', 160.00),
    ('Novembro · salário', 'R$ 2.000,00', 160.00),
    ('Novembro · dias extras de 30/11', 'R$ 400,00', 32.00),
]
FGTS_RESC = [
    ('Saldo de salário', 'R$ 666,67', 53.33),
    ('13º proporcional', 'R$ 666,67', 53.33),
    ('Aviso prévio indenizado', 'R$ 2.000,00', 160.00),
]
FGTS_JA   = 437.33
FGTS_NOVO = 266.67
FGTS_TOT  = 704.00
MULTA     = 281.60

CUSTO = [
    ('Verbas rescisórias', 'o que entra no termo de rescisão', 4222.22, False),
    ('FGTS da rescisão', 'depósito sobre saldo, 13º e aviso', 266.67, False),
    ('Multa de 40% do FGTS', 'sobre o saldo total de R$ 704,00', 281.60, False),
    ('CUSTO TOTAL DA RESCISÃO', 'desembolso da empresa', 4770.49, True),
]

PRAZO = (
    'O pagamento e a entrega dos documentos vencem em <b>20/12/2026</b> — 10 dias corridos do '
    'término do contrato, art. 477 §6º da CLT. Atraso gera <b>multa de um salário</b> em favor do '
    'empregado, art. 477 §8º: R$ 2.000,00 a mais, mais do que a multa de 40% inteira.'
)

# (título, texto)
CONFERIR = [
    ('Não achei nenhum lançamento de 13º salário no fluxo',
     'A primeira parcela vencia em <b>30/11</b> e não há registro dela para ninguém da equipe. Se '
     'não foi paga, além da infração, o 13º proporcional inteiro cai na rescisão — como está '
     'calculado aqui. Confirmar com o contador.'),
    ('Os dias extras podem aumentar todas as verbas',
     'Há <b>R$ 400,00 de dias extras em 30/11</b> no fluxo. Incluí na base do FGTS. Mas se a hora '
     'extra foi <b>habitual</b>, a média dela entra também na base do aviso, do 13º e das férias '
     '(Súmulas 45 e 347 do TST) — e o total sobe. Conferir se houve hora extra em setembro e '
     'outubro.'),
    ('As tabelas de INSS e IRRF de 2026 precisam ser confirmadas',
     'Usei a progressiva de referência. Os valores são baixos e a faixa não muda o resultado de '
     'forma relevante, mas quem fecha é o contador.'),
    ('Encargo patronal: confirmar o anexo do Simples',
     'Para indústria (Anexo II), a contribuição patronal está dentro do DAS e não há custo extra '
     'de folha sobre a rescisão. Se a empresa estiver em outro anexo, acrescentar.'),
    ('Seguro-desemprego: provavelmente ele não tem direito',
     'Bruno tem <b>menos de 3 meses de casa</b>. A primeira solicitação exige 12 meses de trabalho '
     'nos últimos 18 — que podem vir de empregos anteriores. Vale conferir o histórico dele antes '
     'de informar qualquer coisa no desligamento.'),
    ('Vale-transporte de dezembro',
     'Há R$ 321,00 de VT lançados em 04/11. Se houver crédito carregado e não usado, conferir no '
     'acerto.'),
]
