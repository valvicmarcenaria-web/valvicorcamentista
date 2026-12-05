# -*- coding: utf-8 -*-
"""Sugestão de programação — Ronald e Jomar, semana de 07 a 11/12/2026.

Editar aqui; o layout está em gerar-prog-ronald-07-11-12.py.

Origem: relação do Jonathan em 05/12/2026. O documento é uma PROPOSTA para
o Deivison validar, não uma programação publicada.
"""

EQUIPE   = 'Ronald e Jomar'
VEICULO  = 'Saveiro'
SEMANA   = '07 a 11/12/2026'
PARA     = 'Deivison Gonçalves'
EMISSAO  = '05/12/2026'

# (dia, data, obra, [tarefas])
DIAS = [
    ('Segunda', '07/12', 'Leonardo', [
        'Reinstalar as prateleiras.',
        'Correções gerais, limpeza e acabamento.',
        '<b>A coluna dos fios precisa ser fabricada</b> — corte e acabamento de 4 peças, '
        'serviço rápido. Tem de sair da fábrica <b>pronta</b>, junto com a equipe.',
        '<b>Trazer de volta as escadas da empresa</b>, que já estão na obra.',
    ]),
    ('Segunda', '07/12', 'Ana Carolina', [
        'Passar na obra e <b>fazer a medição para as correções</b>, sob direcionamento da Bruna.',
        '<b>Chamada com os três</b> — Ronald, Bruna e Jonathan — para alinhar o que medir '
        'antes de a equipe chegar.',
        'Levar o <b>checklist de pendências da obra</b> (9 itens, folha de 01/12).',
    ]),
    ('Segunda', '07/12', 'Pampulha', [
        'Passar no cliente para <b>ajustar uma porta</b> — apenas regulagem.',
        'Levar <b>jogo de chaves Allen</b>. <b>Se não houver na empresa, comprar</b> — avisar a Karla antes de segunda.',
    ]),
    ('Terça', '08/12', 'Andrea', [
        '<b>Conclusão da obra</b> — Ronald e Wallace.',
        '<b>A CONFIRMAR.</b> Mapear todas as demandas de conclusão <b>antes</b> da ida.',
    ]),
    ('Quarta', '09/12', 'Ana Carolina', [
        'Concluir a obra <b>com o que estiver pronto</b> da medição de segunda.',
    ]),
    ('Quinta', '10/12', 'Rejane', [
        'Conclusão da obra.',
        '<b>PENDENTE:</b> depende da <b>liberação do profissional da laca</b>.',
    ]),
    ('Sexta', '11/12', 'Rejane', [
        'Conclusão da obra — <b>mesma pendência da laca</b>.',
        '<b>Sobrando tempo:</b> suporte na obra da Nádia.',
    ]),
]

# (item, para quê, quando)
ANTES_DE_SAIR = [
    ('Coluna dos fios — 4 peças', 'obra Leonardo · corte e acabamento',
     'até domingo 06 ou primeira hora de segunda'),
    ('Jogo de chaves Allen', 'cliente da Pampulha · regulagem de porta — <b>se não houver, comprar</b>', 'conferir hoje · compra até segunda'),
    ('Checklist de pendências da Ana Carolina', 'medição de segunda · 9 itens em 4 ambientes',
     'imprimir antes da saída'),
]

# (título, texto, grau)  grau: 'alto' | 'medio'
RISCOS = [
    ('Só a segunda e a quarta estão firmes', 'alto',
     'A terça depende da confirmação da <b>Andrea</b>. A quinta e a sexta dependem da liberação '
     'do <b>profissional da laca</b> na Rejane. São <b>três dos cinco dias</b> sem garantia. '
     'Se as duas pendências caírem, o Ronald e o Jomar ficam com <b>dois dias de frente '
     'definida na semana</b> — e a Nádia, que entrega dia 17, é o destino óbvio dos outros três.'),
    ('A coluna dos fios é peça de fábrica e a obra é segunda cedo', 'alto',
     'Se a peça não sair pronta com a equipe, a segunda vira duas idas ao Leonardo. É '
     'exatamente o que custou <b>R$ 921,27</b> na lavanderia da Nádia: ambiente incompleto '
     'não vira ida à obra, vira data.'),
    ('A quarta depende do que a fábrica produzir na terça', 'alto',
     'A medição é na segunda e a instalação na quarta. Para haver o que instalar, a demanda '
     'tem de chegar à fábrica <b>na segunda à tarde</b> e ser produzida na terça. Sem isso, '
     'a quarta vira visita.'),
    ('A medição depende da chamada com a Bruna', 'medio',
     'Três pessoas na mesma ligação. Se não for agendada antes, a equipe chega à obra sem '
     'saber o que medir e a ida não produz medida.'),
    ('O cliente da Pampulha está sem nome e sem endereço', 'medio',
     'A parada entra na rota de segunda e ninguém tem para onde ir. Falta o cadastro.'),
]

# (pergunta, prazo)
DECISOES = [
    ('Confirmar a obra da Andrea e definir o plano B caso ela caia', 'até segunda, 08h'),
    ('Cobrar a liberação do profissional da laca na Rejane', 'até terça'),
    ('Liberar a fabricação da coluna dos fios — 4 peças', 'até domingo'),
    ('Agendar a chamada Ronald + Bruna + Jonathan sobre a Ana Carolina', 'domingo ou segunda cedo'),
    ('Informar nome e endereço do cliente da Pampulha', 'até segunda, 08h'),
    ('Definir o destino da quinta e da sexta se a laca não liberar', 'até quarta'),
]

NOTA_NADIA = (
    'A <b>Nádia entrega em 17/12</b> e a montagem da cozinha — R$ 56.610,00, metade do projeto — '
    'ainda não começou. Com a Rejane presa na laca, a quinta e a sexta podem ficar vagas: '
    'em vez de “se sobrar tempo”, vale deixar a <b>Nádia como destino automático</b> das duas '
    'diárias caso a liberação não saia até quarta. Assim a semana não depende de uma decisão '
    'tomada na hora.'
)
