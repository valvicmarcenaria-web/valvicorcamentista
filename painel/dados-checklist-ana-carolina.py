# -*- coding: utf-8 -*-
"""Dados do checklist de pendências da obra da Ana Carolina.

Editar aqui; o layout está em gerar-checklist-ana-carolina.py.

Fonte: anotação do Jonathan no caderno (foto de 01/12/2026), relacionada por
ambiente, mais o item da base interna do forno acrescentado na mesma data.

Não confundir com o documento Valvic_Pendencias_Ana_Carolina.pdf, de 20/11:
aquele trata de outras três pendências (espelho do lavabo, furo da porta do
lavabo e prateleira da lavanderia). Esta lista é posterior e independente.
"""

CLIENTE  = 'Ana Carolina Abreu'
OBRA     = 'Apto Funcionários'
EMISSAO  = '01/12/2026'
ORIGEM   = 'Caderno do Jonathan · relacionado por ambiente'

NOTA_ORDEM = (
    'Três itens da área de serviço são <b>peça nova de fábrica</b>, não ajuste de obra: '
    'as gavetas no lugar do nicho, o nicho acima da bancada e as divisões de gaveta. '
    'Medir os três <b>nesta visita</b> e sair com a medida no papel — sem isso a fábrica '
    'não produz e a obra volta mais uma vez.'
)

# (ambiente, [(item, especificação)])
AMBIENTES = [
    ('Sala', [
        ('Instalar fecho toque no armário da sala', ''),
        ('Acertar as prateleiras', 'têm de ficar com medidas iguais'),
    ]),
    ('Lavabo', [
        ('Recolocar o rodapé que soltou', 'cortar e colocar'),
        ('Rodapé de marcenaria do lavabo', 'conferir se é o mesmo item acima ou peça separada'),
        ('Espelho do lavabo — furo', 'confirmar na obra o que o furo exige'),
    ]),
    ('Cozinha', [
        ('Base interna do forno', 'medir o vão antes de produzir'),
    ]),
    ('Área de serviço', [
        ('Fazer gavetas no lugar do nicho', 'ver o croqui ao lado · hoje é lixeira + porta'),
        ('Fazer o nicho que falta acima da bancada', 'onde fica o porta-lixo'),
        ('Fazer as divisões de gaveta', ''),
    ]),
]

# (material, para quê)
MATERIAL = [
    ('Fita de borda nogueira caiena', '15 cm · 2 m — área de serviço'),
    ('Fecho toque', 'armário da sala'),
]

# Croqui do caderno: o nicho da área de serviço, hoje.
CROQUI = ('LIXO', 'PORTA')
CROQUI_LEGENDA = 'Como está hoje o nicho da área de serviço — é o que vira gaveta.'

# Itens que ficaram em aberto na leitura do caderno e precisam de confirmação na obra.
CONFIRMAR = [
    'Rodapé do lavabo: é um item só (o que soltou) ou são dois — um recolocar e outro fazer?',
    'Fita nogueira caiena: 15 cm ou 1,5 cm? Conferir antes de comprar os 2 m.',
    'Onde a fita de borda vai ser aplicada na área de serviço.',
]

LINHAS_NOVAS = 11
