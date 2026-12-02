# -*- coding: utf-8 -*-
"""Dados do checklist de materiais e do termo de responsabilidade do Lennon.

Editar aqui; o layout está em gerar-termo-lennon.py.

Contexto: Lennon Fernandes Gonçalves é prestador de serviço contratado para
executar a área de serviço 2 do projeto Nádia. Na ficha de custo (N.GESTAO 2,
aba 'Nadia '), esse ambiente aparece como "Lavandeira 2", R$ 4.910,00, 4,4% do
projeto nº 79 (entrega prevista 17/12/2026).
"""

# ── partes ────────────────────────────────────────────────────────────────
EMPRESA   = 'Vargas Decor Ltda · Valvic Marcenaria'
CNPJ      = '17.269.304/0001-51'
PRESTADOR = 'Lennon Fernandes Gonçalves'
CPF       = '119.294.596-45'

# ── obra ──────────────────────────────────────────────────────────────────
CLIENTE   = 'Nadia Naouaf'
NPROJETO  = '79'
AMBIENTE  = 'Área de serviço 2'
AMB_FICHA = 'Lavandeira 2 · ficha de custo'
EMISSAO   = '02/12/2026'

# (item, especificação, quantidade)
MATERIAIS = [
    ('Dobradiça Blum', 'caneco padrão', '33 un.'),
    ('Dobradiça 165º', 'abertura ampla', '4 un.'),
    ('Suporte de cabideiro oblongo', '', '1 un.'),
    ('Corrediça oculta Blum', 'vendida e conferida em pares', '3 pares'),
    ('Articulador Blum', '', '2 un.'),
    ('Parafuso 4,0 × 24', 'caixa fechada', '1 caixa'),
    ('Parafuso 5,5 × 65', 'caixa fechada', '1 caixa'),
    ('Suporte de prateleira VB 18 mm', 'Zamac Uniblock · furo 18 mm', '52 un.'),
]

PENDENTE = (
    'O <b>puxador Firenze não foi entregue nesta data</b>. Será enviado '
    'posteriormente e, no momento do envio, a Valvic encaminhará <b>foto '
    'confirmando a entrega</b>. Até lá, o item permanece pendente e o prazo do '
    'serviço considera essa pendência.'
)

# Cláusulas do termo. (título, texto)
CLAUSULAS = [
    ('Objeto',
     'O prestador executará a fabricação e a montagem da <b>área de serviço 2</b> '
     '(Lavandeira 2) do projeto __CLIENTE__, projeto nº __NPROJETO__, conforme o '
     'projeto executivo fornecido pela Valvic.'),
    ('Materiais recebidos',
     'Os materiais relacionados na folha 1 deste termo foram entregues ao prestador '
     'e conferidos <b>item a item no ato da entrega</b>. A assinatura da folha 1 '
     'comprova o recebimento nas quantidades ali descritas.'),
    ('Guarda e conservação',
     'O prestador responde pela guarda, pela conservação e pela correta aplicação '
     'dos materiais recebidos, da entrega até a conclusão do serviço.'),
    ('Uso exclusivo',
     'Os materiais destinam-se <b>exclusivamente</b> ao ambiente descrito na cláusula 1. '
     'Aplicação em outro ambiente ou em outra obra depende de autorização prévia e por '
     'escrito da Valvic.'),
    ('Sobras',
     'Material não aplicado é devolvido à Valvic na entrega do serviço, acompanhado da '
     'relação do que sobrou.'),
    ('Perda, dano ou extravio',
     'Material perdido, extraviado ou danificado por uso indevido sob a guarda do '
     'prestador é reposto por ele, na <b>mesma marca e especificação</b>.'),
    ('Qualidade e retrabalho',
     'O serviço é entregue conforme o projeto executivo. Defeito de execução apontado '
     'na conferência é corrigido pelo prestador, <b>sem custo adicional</b>, no prazo '
     'acordado entre as partes.'),
    ('Material pendente',
     'O puxador Firenze não integra esta entrega. Será enviado posteriormente, com foto '
     'de confirmação, e sua instalação faz parte do escopo da cláusula 1.'),
    ('Vínculo',
     'Este termo não cria vínculo empregatício entre as partes. O prestador atua de forma '
     'autônoma, com meios próprios e sem subordinação hierárquica.'),
]

LINHAS_EXTRA = 7

# Bloco preenchido no fim do serviço, quando o prestador devolve o que sobrou.
LINHAS_SOBRA = 7

DECLARACAO = (
    'Declaro que recebi os materiais relacionados na folha 1 deste termo, conferidos '
    'item a item, que li as cláusulas acima e que estou de acordo com os seus termos.'
)
