# -*- coding: utf-8 -*-
"""Pontos de atenção — contrato DinaBox × Vargas Decor.

Editar aqui; o layout está em gerar-analise-contrato-dinabox.py.

Fonte: contrato de prestação de serviços de TI e licenciamento de software
DinaBox Soluções em Automação Ltda, 24 páginas, Contrato ID 3086686,
lido integralmente em 07/12/2026.

NÃO É PARECER JURÍDICO. É leitura operacional e financeira, para orientar a
negociação e para apontar o que levar a um advogado.
"""

CONTRATADA = 'DinaBox Soluções em Automação Ltda'
CNPJ_DB    = '27.246.021/0001-48 · Marau/RS'
CONTRATANTE= 'Vargas Decor Ltda'
REPRES     = 'Paulo Henrique Teixeira'
CONTRATO   = '3086686'
EMISSAO    = '07/12/2026'

# (rótulo, valor, detalhe)
NUMEROS = [
    ('Adesão e implantação', 'R$ 20.000,00',
     'R$ 30.000,00 menos R$ 10.000,00 de desconto · 10 × R$ 2.000,00, de 10/12/2026 a 10/09/2027'),
    ('Mensalidade · Plano PRO', 'R$ 980,00',
     '20 usuários · primeira cobrança em 10/02/2027'),
    ('Compromisso do 1º ano', 'R$ 30.780,00',
     'adesão integral + 11 mensalidades dentro da fidelidade'),
    ('A partir do 2º ano', 'R$ 11.760,00/ano',
     'antes do reajuste de IPCA + 5% ao ano'),
]

# (nº, título, texto, clausula)
CRITICOS = [
    ('01', 'A multa de rescisão tem duas leituras, e a diferença é de 6 vezes',
     'A cláusula 10.1 diz que a multa é <b>10% sobre o total da avença</b> — saldo da adesão mais '
     'mensalidades vincendas. A 11.1.b diz que é 10% <b>“acrescida dos valores de implantação e '
     'taxas discriminados no Anexo I”</b>. Saindo no 6º mês: pela primeira leitura, R$ 1.188,00; '
     'pela segunda, <b>R$ 7.188,00</b>. O contrato não resolve a contradição — e quem a interpreta '
     'é quem cobra.',
     '10.1 e 11.1.b'),
    ('02', 'Na prática, a Valvic só pode processar a DinaBox em Marau/RS',
     'O foro é “à escolha da parte autora: Marau/RS <b>ou</b> o domicílio da parte ré”. Se a DinaBox '
     'processa, ela escolhe entre Marau e BH. Se a <b>Valvic</b> processa, a ré é a DinaBox, cujo '
     'domicílio <b>é Marau</b> — as duas opções viram a mesma. A redação parece recíproca e não é: '
     'cobrar a Valvic pode ser em BH, cobrar a DinaBox só a 1.600 km.',
     'Do Foro'),
    ('03', 'A DinaBox pode alterar o contrato sozinha, e o silêncio vale como aceite',
     'Os Termos de Uso podem ser atualizados <b>“a seu exclusivo critério”</b>, e a aceitação deles '
     '“implica automaticamente na aceitação das alterações <b>deste contrato</b>”. Mais: '
     '“a continuidade do acesso após a publicação será considerada <b>aceitação integral das novas '
     'condições</b>”. Ou seja, o que foi assinado pode mudar sem aviso e continuar usando é concordar.',
     '28.2, 28.3 e 28.4'),
    ('04', 'O reajuste é IPCA mais 5% ao ano — 21,6% acima da inflação em cinco anos',
     'Reajuste anual “pela variação do IPCA/IBGE, <b>acrescida de 5%</b>”. Não é correção: é aumento '
     'real composto. Com IPCA a 4%, a mensalidade sai de R$ 980,00 para <b>R$ 1.383,00</b> no 5º ano. '
     'E o atraso é corrigido por <b>IGP-M</b>, índice diferente e normalmente maior — dois pesos.',
     '8.7 e 8.5.III'),
    ('05', 'O SLA de 99% não tem nenhuma penalidade',
     '99,0% em 30 dias permite <b>7h12 de sistema fora do ar por mês</b> — quase um dia de produção. '
     'E não há multa, desconto nem crédito previsto se o número não for cumprido. Um SLA sem remédio '
     'é declaração de intenção, não obrigação.',
     '15'),
    ('06', 'A DinaBox não responde nem por dano direto — e o software gera plano de corte e CNC',
     '“Não se responsabiliza por quaisquer danos <b>diretos</b>, indiretos, incidentais, '
     'consequenciais, lucros cessantes”. E a responsabilidade por “listas, arquivos ou comandos '
     'gerados a partir do sistema” é <b>exclusiva da Valvic</b>, cabendo a ela conferir tudo antes '
     'de produzir. Se um nesting errado picar um lote de chapas, o prejuízo é inteiro da casa.',
     '13.2, 13.3 e 13.4'),
    ('07', 'Vazamento de dados: a Valvic é a responsável legal, a DinaBox quase nunca',
     'Pela LGPD, a <b>Valvic é a Controladora</b> e a DinaBox a Operadora. Mas o contrato diz que ela '
     '“não será responsável por eventuais vazamentos, <b>salvo se comprovado dolo ou conduta criminosa '
     'de integrantes do seu próprio quadro</b>”. Vazamento por negligência dela fica sem cobertura — '
     'e quem responde à ANPD e aos clientes é a Valvic.',
     '14.4, 17.2 e 18.3'),
]

# (nº, título, texto, clausula)
ALTOS = [
    ('08', 'Suspensão automática em 5 dias corridos de atraso',
     'Passados 5 dias do vencimento o acesso cai para a versão gratuita. Os arquivos e projetos ficam '
     'acessíveis, mas o plano para. Com o caixa da casa, 5 dias é pouco — e o ERP e o PCP param junto.',
     '6.1 e 6.1-A'),
    ('09', 'O atraso encarece 23,6% já no primeiro mês',
     'Multa de 2% + juros de 1% ao mês + IGP-M + <b>honorários advocatícios de 20%</b> cobrados já na '
     'fase extrajudicial, a partir de 30 dias. Um débito de R$ 2.980,00 vira R$ 3.683,28. E o contrato '
     'é <b>título executivo extrajudicial</b>: a execução vai direto, sem processo de conhecimento.',
     '8.5 e 9.3'),
    ('10', 'Emissão de nota fiscal NÃO está inclusa no plano PRO',
     'No Anexo I, três itens do ERP aparecem como <b>“módulo opcional com custo adicional”</b>: '
     'emissão de nota fiscal, controle de pedidos com gateway de pagamento e assinatura eletrônica de '
     'contratos. Se o plano era emitir NF pelo sistema, falta orçar.',
     'Anexo I'),
    ('11', 'O SketchUp é obrigatório, não está incluso e só roda em Windows',
     'A licença do SketchUp é por conta da Valvic, comprada na Trimble, “não fazendo parte do objeto '
     'deste contrato”. Com 20 usuários, é uma conta à parte que ninguém orçou. E a DinaBox pode '
     '<b>restringir versões não homologadas</b> — uma atualização do SketchUp pode travar o plugin, '
     'e o prazo de liberação é dela.',
     'Definições'),
    ('12', 'A implantação não tem data-limite para terminar',
     'O consultor entra em contato em 3 a 5 dias úteis para <b>agendar</b>. Não há prazo contratual '
     'para <b>concluir</b>. Mas o pagamento começa em 10/12/2026 e a mensalidade em 10/02/2027, '
     'independentemente de o sistema estar operando.',
     '27.1 e 27.6'),
]

# (título, texto)
OPERACIONAIS = [
    ('A numeração das cláusulas está quebrada',
     'O contrato repete “1.” em sete seções, tem itens “0.”, e as referências cruzadas não batem: '
     'fala em “Cláusula 5ª” para encargos que estão em 8.5, e em “Cláusulas 10ª e 11ª” que aparecem '
     'como 10.1 e 11.1. Num litígio isso vira discussão sobre qual cláusula vale. Pedir renumeração.'),
    ('Quem assina é o Paulo, não o Jonathan',
     'O contrato traz <b>Paulo Henrique Teixeira</b>, CPF 075.458.226-05, como representante da '
     'Vargas Decor. Confirmar se é essa a intenção, já que o aceite eletrônico vincula a empresa.'),
    ('WhatsApp com o consultor não tem valor contratual',
     'Toda comunicação sobre cancelamento, rescisão, mudança de plano ou upgrade tem de sair '
     '<b>exclusivamente</b> do e-mail cadastrado — financeirovalvic@gmail.com. Por outros meios, '
     '“sem efeito jurídico”. Esse e-mail precisa de dono e de rotina de leitura.'),
    ('Fazer upgrade durante a fidelidade aumenta a multa de saída',
     'Contratar módulo novo “não elimina a multa, que <b>passará a incidir sobre o novo pacote</b>”. '
     'Crescer dentro do contrato encarece sair dele.'),
    ('O plano cobre 1 seccionadora, 1 router e 1 centro de usinagem',
     'Está no Anexo I. Com as máquinas da fábrica nova entrando, integração adicional é contratação '
     'à parte, a preço “vigente no momento da aquisição” — sem trava de valor. O mesmo vale para '
     'usuários além dos 20.'),
    ('Há cláusula proibindo pedido de cancelamento, sob pena civil e criminal',
     'A Valvic se compromete a “não emitir qualquer ordem de cancelamento ou negativa de '
     'reconhecimento de compra, <b>sob pena de responsabilidade civil e criminal</b>”. O pagamento é '
     'por boleto e Pix, onde estorno quase não existe — a cláusula é mais intimidação que mecanismo.'),
]

# (pedido, por quê)
PEDIR = [
    ('Resolver a contradição da multa: escrever uma só fórmula, no corpo do contrato',
     'hoje a diferença é de R$ 1.188 para R$ 7.188'),
    ('Foro em Belo Horizonte, ou eleição recíproca de verdade',
     'como está, só se processa a DinaBox em Marau/RS'),
    ('Alteração de preço, escopo ou prazo só por aceite expresso',
     'tirar a aceitação tácita por continuidade de uso'),
    ('Reajuste por IPCA puro, sem os 5%',
     'ou travar o acréscimo em 2% com teto'),
    ('Multa ou crédito em mensalidade se o SLA de 99% não for cumprido',
     'SLA sem remédio não obriga a nada'),
    ('Prazo-limite para concluir a implantação, com suspensão da mensalidade se estourar',
     'hoje paga-se desde 10/12 sem data de entrega'),
    ('Subir a suspensão por atraso de 5 para 15 dias corridos',
     'e tirar os 20% de honorários da fase extrajudicial'),
    ('Orçar à parte: emissão de NF, licenças SketchUp e integração das máquinas novas',
     'não estão no R$ 980,00 e ninguém somou'),
]

RESSALVA = (
    'Este documento <b>não é parecer jurídico</b>. É leitura operacional e financeira do contrato, '
    'feita para orientar a negociação. Os pontos 01, 02, 03, 06 e 07 envolvem risco jurídico real e '
    'merecem revisão de advogado <b>antes</b> do aceite eletrônico — que, uma vez dado, não admite '
    'alteração, conforme a própria cláusula 9.1.'
)
