# -*- coding: utf-8 -*-
"""Pontos de atenção — CCT 2026/2027 SINDIMOV-MG × SINDMAR-MG.

Editar aqui; o layout está em gerar-analise-cct-2026.py.

Fonte: Convenção Coletiva de Trabalho 2026/2027, 23 páginas, assinada em
20/07/2026 em Contagem/MG, com termo aditivo de 23/07/2026. Lida integralmente
em 14/12/2026.

NÃO É PARECER JURÍDICO. É leitura operacional e financeira, para orientar a
decisão e apontar o que levar ao contador e ao advogado.
"""

PATRONAL   = 'SINDIMOV-MG · Sindicato das Indústrias do Mobiliário'
PROFISSION = 'SINDMAR-MG · Sindicato dos Oficiais Marceneiros de BH'
VIGENCIA   = '01/07/2026 a 30/06/2027'
DATA_BASE  = '1º de julho'
EMISSAO    = '14/12/2026'

ALERTA_TOPO = (
    '<b>A CCT já se aplica à Valvic hoje, filiada ou não.</b> Convenção coletiva obriga toda a '
    'categoria econômica dentro da base territorial — e Belo Horizonte está no artigo 1º. '
    'Filiar-se muda o custo da contribuição patronal e o acesso aos benefícios do sindicato; '
    '<b>não cria a obrigação, que existe desde 01/07/2026</b>. A pergunta deixa de ser "devemos '
    'aderir?" e passa a ser <b>"estamos em dia com o que já nos obriga há seis meses?"</b>'
)

# (grupo, piso, quem cai aqui)
GRUPOS = [
    ('I', 2735.35,
     'Marceneiro · <b>Maquinista</b> · Montador de Móveis em Fabricação · Serralheiro · Pintor · '
     'Motorista · Almoxarife · Eletricista de Manutenção · Lustrador · Estofador · Prototipista · '
     'Controle de Qualidade'),
    ('II', 1949.39,
     'Acabador de Móveis · <b>Montador de Móveis Pronto</b> · Escriturário · Expedidor · '
     'Moldureiro · Prensista · Vidraceiro · Vigia · Cozinheiro'),
    ('III', 1818.67,
     'Auxiliar / Ajudante de marceneiro, maquinista, montador, pintor, produção, serralheiro, '
     'escritório · Colador · Porteiro · Recepcionista'),
    ('IV', 1720.97,
     'Carregador · Embalador · Lixador Manual · Operador de Máquinas Manual · Polidor · '
     'Raspador · Retocador · Faxineira · Serviços Gerais · <b>nunca abaixo de 1 salário mínimo</b>'),
]

MAQUINISTA = (
    'O parágrafo único da cláusula 4ª define <b>Maquinista</b> como quem opera máquina não manual: '
    'serra circular, esquadrejadeira, tupia, desengrosso, plaina, serra de fita, furadeira múltipla, '
    '<b>seccionadora</b>, viradeira, guilhotina, <b>máquina com CNC</b> e <b>máquina automática com '
    'PLC</b>. Isso coloca no Grupo I, pelo piso mais alto, quem corta na seccionadora e quem opera a '
    'CNC — não há como classificar essas funções como auxiliar.'
)

# (tema, o que a CCT determina, cláusula)
REGRAS = [
    ('Reajuste', '<b>7%</b> sobre os salários vigentes em 01/07/2025, aplicado a partir de '
     '<b>01/07/2026</b>. Quem foi admitido depois de 01/07/2025 tem reajuste proporcional, por '
     'tabela de fatores. As diferenças podiam ser pagas até a folha de <b>agosto/2026</b> sem ônus.', '3ª'),
    ('Data-base', 'Mantida em <b>1º de julho</b>. A próxima negociação vale de 01/07/2027.', '2ª'),
    ('Hora extra', '<b>65%</b> de adicional sobre o salário contratual — contra os 50% da CLT.', '6ª'),
    ('Escala 5×2', 'Autorizada: a empresa pode suprimir o sábado acrescendo jornada nos demais dias, '
     'totalizando <b>44h semanais</b> — 8h48 por dia. <b>Dispensa acordo escrito individual.</b>', '16ª'),
    ('Banco de horas', '<b>1 ano</b> para compensar, contra os 6 meses do acordo individual da CLT. '
     'Sábado pode ser usado; <b>descanso semanal não</b>. Feriado e domingo contam <b>em dobro</b>.', '46ª'),
    ('Promoção', 'Experiência de até 60 dias na nova função (90 para chefia). Onde não há paradigma, '
     'a promoção implica aumento <b>nunca inferior a 10%</b>.', '7ª'),
    ('Ponto', 'Tolerância de <b>10 minutos</b> antes e depois da jornada, e <b>15 minutos de atraso '
     'por semana</b>. Passando disso, todo o excesso é hora extra.', '14ª e 15ª'),
    ('Adiantamento', 'Se concedido, mínimo de <b>40%</b> do salário nominal, pago <b>até o dia 15</b>.', '25ª'),
    ('Rescisão', 'Pagamento e documentos em <b>até 10 dias</b> do término — igual à CLT.', '20ª'),
    ('Jornada 12×36', 'Facultada, sem acréscimo salarial, desde que anotada na CTPS.', '56ª'),
]

# (nº, título, texto, grau)  grau: alto | medio
ATENCAO = [
    ('01', 'O piso do Grupo I é R$ 2.735,35 e pega quase todo o chão de fábrica', 'alto',
     'Marceneiro, maquinista, montador em fabricação, serralheiro, pintor, motorista e almoxarife '
     'estão todos no Grupo I. Pelos lançamentos do fluxo de caixa há salários bem abaixo disso — '
     'mas <b>lançamento de caixa não é folha</b>: parte deles pode ser parcela. É a folha que '
     'precisa ser conferida linha a linha, e o resultado define o tamanho do ajuste.'),
    ('02', 'Os 7% de julho/2026 podem estar em aberto há seis meses', 'alto',
     'O reajuste valeu a partir de <b>01/07/2026</b> e as diferenças podiam ser quitadas até a folha '
     'de agosto. Se não foi aplicado, há <b>seis meses de diferença salarial</b> acumulada, com '
     'reflexo em 13º, férias, FGTS e nas rescisões já feitas — a do Douglas Lopes Viana em 04/12 '
     'e a do Bruno, que está em curso.'),
    ('03', 'A cota assistencial de agosto/2026 venceu e não foi vista no fluxo', 'alto',
     'A cláusula 51ª manda descontar <b>3% do salário mínimo</b> de cada empregado na folha de '
     '<b>agosto/2026</b> e recolher ao SINDMAR até o dia 15 do mês seguinte. Não recolher gera '
     '<b>multa de 10% + juros de 1% ao mês + IGPM</b>. Vale conferir com o contador se foi feito.'),
    ('04', 'Hora extra a 65% muda a conta do que já se paga hoje', 'medio',
     'A Valvic já paga dias e horas extras — Wallace, Ronald, Bruno, Jomar, Joelson e Davi aparecem '
     'no fluxo. Hoje são valores fechados por dia; pela CCT o cálculo passa a ser <b>hora × 1,65</b>. '
     'No Grupo I a hora extra fica em <b>R$ 20,52</b>.'),
    ('05', 'Na rescisão, o débito do banco de horas é zerado', 'medio',
     'Cláusula 46ª §5º: horas que o empregado deve à empresa <b>são automaticamente zeradas</b> na '
     'rescisão, e a empresa não pode cobrar. Já o crédito dele é pago <b>com 65% de adicional</b>. '
     'Isso é assimétrico e pesa na decisão do recesso de dezembro.'),
    ('06', 'Ferramentas e uniformes são obrigação da empresa', 'medio',
     'A cláusula 10ª diz "mesmo que manuais e de pequeno porte". O jogo de chaves Allen que entrou '
     'na programação do Ronald, para comprar se não houver, é exemplo: pela CCT é a empresa que '
     'fornece, não o colaborador.'),
]

# (tema, o que a CCT diz, a favor de quem)
FAVORAVEIS = [
    ('Serviço externo habitual', 'Quem exerce função externa por hábito está <b>excluído</b> do '
     'reembolso obrigatório de refeição e de transporte (cláusulas 11ª e 12ª, parágrafo único). '
     'Alcança Ronald, Wallace e a equipe de montagem.', 'empresa'),
    ('Montador de móveis pronto', 'Fica no <b>Grupo II</b> (R$ 1.949,39), não no Grupo I. '
     'Montagem na obra do cliente é móvel pronto — R$ 785,96 por mês de diferença por pessoa.', 'empresa'),
    ('Vale-transporte em dinheiro', 'Autorizado, e <b>sem natureza salarial</b>: não incide INSS, '
     'não incide FGTS e não é rendimento tributável (cláusula 54ª). A Valvic já paga assim.', 'empresa'),
    ('Escala 5×2 sem acordo individual', 'A cláusula 16ª <b>dispensa</b> contrato escrito com cada '
     'empregado para suprimir o sábado. É a escala que a casa quer, já liberada.', 'empresa'),
    ('Banco de horas de 1 ano', 'O dobro do prazo do acordo individual. Para o recesso de 22/12 a '
     '05/01 — <b>79,2 horas por pessoa</b> na escala 5×2 — a diferença entre 6 meses e 1 ano é o que '
     'torna a compensação viável sem apertar a produção.', 'empresa'),
    ('CEDETEM', 'O sindicato patronal cede <b>10% das vagas</b> de cada curso regular do Centro de '
     'Desenvolvimento Tecnológico da Madeira, gratuitamente, via SINDMAR. Transporte, alimentação e '
     'EPI ficam com o aluno.', 'equipe'),
]

# (título, texto)
COMPLEXO = [
    ('Classificar as 14 pessoas nos 4 grupos e anotar na CTPS',
     'É o ajuste mais trabalhoso e o de maior risco. A diferença entre o Grupo I e o Grupo III é de '
     '<b>R$ 916,68 por mês por pessoa</b>. Classificar errado para baixo vira passivo; para cima, '
     'vira custo fixo permanente. Quem opera seccionadora ou CNC é Grupo I, sem margem.'),
    ('Fechar o salário mais novo contra o mais antigo',
     'O §3º da cláusula 3ª proíbe que o empregado mais novo ganhe mais que o mais antigo <b>na mesma '
     'função</b>. Ao subir alguém para o piso, pode nascer equiparação com quem já estava. '
     'É preciso olhar a folha inteira de uma vez, não pessoa por pessoa.'),
    ('Implantar banco de horas com controle que sustente auditoria',
     'A CCT autoriza, mas a compensação precisa de registro. A Valvic já apura ponto — o que falta é '
     'o extrato de débito e crédito por pessoa, visível para os dois lados.'),
]

SIMPLES = [
    'Uniformes e ferramentas — já fornecem, com termo assinado',
    'Local apropriado para refeições — já existe na fábrica',
    'Vale-transporte em dinheiro — já praticam, e a CCT autoriza',
    'Comprovante de pagamento discriminado — já emitem',
    'Quadro de avisos do sindicato e liberação de diretor sindical',
    'Auxílio funeral (1 salário), kit bebê e licenças — eventos raros',
    'Contribuição patronal: 20% do salário mínimo, uma vez por ano',
]

# (passo, prazo)
AGORA = [
    ('Confrontar a folha de novembro com os quatro pisos, nome a nome', 'esta semana'),
    ('Confirmar com o contador se os 7% de julho/2026 foram aplicados', 'esta semana'),
    ('Confirmar se a cota assistencial de agosto/2026 foi descontada e recolhida', 'esta semana'),
    ('Definir o grupo de cada função e anotar na CTPS', 'antes da folha de janeiro'),
    ('Formalizar a escala 5×2 e o banco de horas, com extrato por pessoa', 'antes do recesso'),
    ('Levar ao advogado os itens 01, 02 e 03 e a questão da contribuição patronal', 'antes de assinar a filiação'),
]

RESSALVA = (
    'Este documento <b>não é parecer jurídico</b>. É leitura operacional e financeira da convenção. '
    'Os salários citados vêm de <b>lançamentos do fluxo de caixa</b>, que podem ser parcelas e não o '
    'salário cheio — só a folha fecha a conta. E a cobrança da contribuição assistencial patronal de '
    'empresa não associada é tema controvertido: é pergunta para o advogado, não para mim.'
)
