# -*- coding: utf-8 -*-
"""CASA RM · HALL — lista de material para lançar no Calcme  [18/12/2026]

Releitura pedida pelo Jonathan, sobre a prancha DET_MOB-HALL-R00-01 e o 3D:
  · "o projeto considera 4 básculas, mas serão duas. conforme o 3D"
  · "o acabamento dos frisos será uma usinagem vazada"
  · "os articuladores das básculas serão os Articulador Verso D/450 Aço
     Niquelado Bigfer"
  · "considere a porta com 3 dobradiças Hettich sensys"
  · "o espelho será colado em um painel de mdf branco tx com dobradiças hettich
     sensys, e terá uma estrutura de moldura conforme print do vídeo"
    (o vídeo mostra o QUADRO DE LUZ embutido na parede: o espelho é uma porta
     que o esconde, presa numa caixa de MDF que contorna o quadro)
  · "esqueleto da curva em MDF branco tx de 15, bem como a estrutura do espelho
     e a porta do espelho · compensado flexível para as curvas além do mdf"

Regras: Dossiê · Orçamento no Calcme (Drive, 18/12/2026) — chapa em número cheio
por padrão × espessura (mínimo 1), aproveitamento 80% de 5,0875 m², fita +10% em
metro fechado e só 22/35/100 mm, consumíveis 6% de chapa + fita, embalagem 2%
do custo direto, unidade igual à do cadastro (MDF em "un").
Preços de referência: Valvic · Base de Custos (preço de COMPRA).

⭐ [Jonathan 18/12/2026, segunda leva]
  · "suspensor de armário não temos, usamos cantoneira de fixação com capinha"
    → cantoneira reforçada 3 furos com capa: pacote de 12 a R$ 37,91 no varejo
      (Magazine Luiza) = R$ 3,16 a unidade. 4 na sapateira + 4 na caixa do espelho.
  · "Dobradiças vamos gastar 3 para cada báscula e porta de espelho" → 9 Sensys.
  · Articulador Verso D/450: R$ 155 a 210 a unidade no varejo (Mercado Livre,
    Magazine Luiza) → R$ 160 de referência; 2 por báscula (um de cada lado, 15 kg cada).
  · "considere custo logístico de 600,00" → Outros custos, no item da sapateira.
  · comissões de gestão: projetista Lucas (Projeto 1%), gestão Bruna (Gestão de
    projetos 0,5%), gestão Deivison (Coordenação 1%) — sobre o líquido 2; no
    Calcme entram × 0,905 (sem RT e sem vendedor).
    [Jonathan 18/12] "só as de gestão": Produção 2,5% e Montagem 2,5% NÃO entram.
  · [Jonathan 18/12] "terá RT de arquiteta sim" → RT de 10% sobre o líquido
    (preço − NF 9,5%) para a arquiteta Fernanda, autora do detalhamento. No Calcme
    a RT entra a 9,05% do preço, e as de gestão passam a ×0,8145 (líquido 2 já
    sem a RT). O cadastro dela não foi achado no Drive nem no Gmail; WhatsApp e
    Calcme não estão ao alcance desta sessão — a aba 'Cadastro da arquiteta'
    fica com nome completo e telefone a preencher.

uso: python3 calcme_hall.py   → calcme/*.xlsx
"""
import math, pathlib
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

AQUI = pathlib.Path(__file__).resolve().parent
OUT = AQUI / 'calcme'
CH_UTIL = 5.0875 * 0.80

ERVA, NOG, BTX15, FLEX = ('MDF Erva Mate 18mm', 'MDF Nogueira Caiena 18mm',
                          'MDF Branco Tx 15mm', 'Compensado Flexível 5mm')
FLEX_M2 = 1.60 * 2.20 * 0.80          # o compensado vem em 1600 × 2200

# ── peças: (item, material, descrição, comprimento cm, largura cm, qtd, fita cm por peça, cor da fita)
# Sapateira: 135 × 80 × 25, suspensa. Planta 15 + 105 + 15: o miolo de 105 é a
# caixa, as duas pontas de 15 são as curvas. Tampo de 1,8 em cima, então o corpo
# tem 78,2 e o vão entre base e tampo, 76,4.
CURVA = 43.3     # desenvolvimento de cada ponta curva (meia elipse 15 × 12,5)
S, E = 'Sapateira suspensa', 'Espelho do hall'
P = [
 (S, NOG,   'Tampo (contorno com as curvas, CNC)',     135,   25,   1, 105 + 2*CURVA, 'Nogueira Caiena'),
 (S, ERVA,  'Base (contorno com as curvas, CNC)',      135,   25,   1, 105 + 2*CURVA, 'Erva Mate'),
 (S, ERVA,  'Lateral interna (encontro com a curva)',  76.4,  25,   2, 76.4,  'Erva Mate'),
 (S, ERVA,  'Prateleira divisória',                    101.4, 24,   1, 101.4, 'Erva Mate'),
 (S, ERVA,  'Fundo estrutural (fixação na parede)',    101.4, 76.4, 1, 0,     ''),
 (S, ERVA,  'Frente da báscula (frisos vazados)',      104.6, 38.9, 2, 2*(104.6+38.9), 'Erva Mate'),
 (S, ERVA,  'Bolso da báscula · fundo',                99,    30,   2, 99,    'Erva Mate'),
 (S, ERVA,  'Bolso da báscula · lateral',              30,    18,   4, 30,    'Erva Mate'),
 (S, BTX15, 'Cambota da curva (esqueleto)',            26,    16,   4, 0,     ''),
 (S, BTX15, 'Sarrafo vertical da curva',               76.4,  5,    4, 0,     ''),
 (S, FLEX,  'Pele curva · 2 camadas por ponta',        77,    45,   4, 0,     ''),
 (E, BTX15, 'Caixa em volta do quadro · lateral',      89,    10,   2, 89,    'Branco Tx'),
 (E, BTX15, 'Caixa em volta do quadro · travessa',     61,    10,   2, 61,    'Branco Tx'),
 (E, BTX15, 'Porta do espelho (cantos arredondados)',  93,    68,   1, 2*(93+68), 'Branco Tx'),
]

area = {}
for it, mat, d, c, l, q, f, cf in P:
    area[mat] = area.get(mat, 0) + c*l*q/1e4
chapas = {m: max(1, math.ceil(a/(FLEX_M2 if m == FLEX else CH_UTIL))) for m, a in area.items()}
fita = {}
for it, mat, d, c, l, q, f, cf in P:
    if f: fita[cf] = fita.get(cf, 0) + f*q/100
fita_m = {k: math.ceil(v*1.10) for k, v in fita.items()}

# ── a lista para importar (nome do catálogo · qtd · unidade do cadastro) + preço de referência
#   ★ = não tem Código Valvic ou não existe no Calcme: cadastrar ou vincular (Parte 4)
L = [  # item, grupo, nome no Calcme, qtd, un, R$ ref (compra), origem do preço, Valvic?, onde
 (S, 'MDF e chapas', ERVA,  chapas[ERVA],  'un', 700.0, 'Base: Melamínico Fosco 18', 'sim', 'corpo, frentes, bolsos e fundo'),
 (S, 'MDF e chapas', NOG,   chapas[NOG],   'un', 700.0, 'Base: Melamínico Fosco 18', 'não', 'tampo'),
 (S, 'MDF e chapas', BTX15, 1,             'un', 350.0, 'Base: Branco TX 15', 'sim', 'esqueleto da curva · a mesma chapa serve o espelho'),
 (S, 'MDF e chapas', FLEX,  chapas[FLEX],  'un', None,  'A COTAR', 'não', 'pele das duas curvas'),
 (S, 'Fita de borda', 'FITA Erva Mate 22mm',       fita_m['Erva Mate'],       'm', 3.0, 'Base: fita cor 22', 'não', 'sapateira'),
 (S, 'Fita de borda', 'FITA Nogueira Caiena 22mm', fita_m['Nogueira Caiena'], 'm', 3.0, 'Base: fita cor 22', 'não', 'tampo'),
 (S, 'Ferragens', 'Articulador Verso D/450 Aço Niquelado Bigfer', 4, 'un', 160.0, 'varejo, 18/12/2026: R$ 155 a 210', 'não', '2 por báscula'),
 (S, 'Ferragens', 'Dobradiça Hettich Sensys 110° reta com amortecimento', 6, 'un', 50.0, 'Base: Hettich Sensys', 'não', '3 por báscula'),
 (S, 'Ferragens', 'Cantoneira reforçada 3 furos com capa', 4, 'un', 3.16, 'varejo: pacote de 12 a R$ 37,91', 'não', 'fixação da sapateira na parede'),
 (E, 'MDF e chapas', BTX15, 0,             'un', 350.0, 'Base: Branco TX 15', 'sim', 'sai da chapa lançada na sapateira'),
 (E, 'Fita de borda', 'FITA Branco Tx 22mm',       fita_m['Branco Tx'],       'm', 2.0, 'Base: fita Branco TX 22', 'não', 'caixa e porta do espelho'),
 (E, 'Ferragens', 'Dobradiça Hettich Sensys 110° reta com amortecimento', 3, 'un', 50.0, 'Base: Hettich Sensys', 'não', 'porta do espelho'),
 (E, 'Ferragens', 'Cantoneira reforçada 3 furos com capa', 4, 'un', 3.16, 'varejo: pacote de 12 a R$ 37,91', 'não', 'fixação da caixa na parede'),
 (E, 'Vidros e espelhos', 'Espelho Prata 4mm', 0.67, 'm²', 600.0, 'Base: Espelho prata', 'não', 'espelho com cantos arredondados'),
]
L = [x for x in L if x[3]]          # a linha de chapa zerada do espelho só documenta
PRECO = {S: 6370.0, E: 1950.0}       # preços declarados na proposta
LOGIST = {S: 600.0, E: 0.0}          # [Jonathan 18/12] R$ 600, uma entrega só
RT = 0.10                            # [Jonathan 18/12] tem RT de arquiteta
LIQ = 1 - 0.095                      # líquido = preço − nota fiscal
LIQ2 = LIQ*(1 - RT)                  # líquido 2 = líquido − RT (sem vendedor)
COM = [('RT · Fernanda (arquiteta parceira)', RT, LIQ),
       ('Projeto · Lucas (projetista)', 0.010, LIQ2),
       ('Gestão técnica · Bruna', 0.005, LIQ2),
       ('Coordenação · Deivison', 0.010, LIQ2)]

CUSTO = {}
for it in (S, E):
    cf = sum(q*p for i, g, n, q, u, p, *_ in L if i == it and p and g in ('MDF e chapas', 'Fita de borda'))
    mat = sum(q*p for i, g, n, q, u, p, *_ in L if i == it and p)
    cons = 0.06*cf
    emb = 0.02*(mat + cons + LOGIST[it])
    tot = mat + cons + emb + LOGIST[it]
    pv = PRECO[it]
    enc = 0.095 + sum(pct*f for _, pct, f in COM)          # fração do preço que sai em NF e comissões
    com = (enc - 0.095)*pv
    mc = (pv - tot - enc*pv)/pv
    pv40 = tot/(1 - enc - 0.40)                            # preço que daria MC 40%
    CUSTO[it] = dict(mat=mat, cons=cons, emb=emb, log=LOGIST[it], tot=tot, pv=pv, com=com, mc=mc, pv40=pv40)

PEND = [
 ('Revestimento das curvas', 'O compensado flexível é o miolo. A face de fora precisa de acabamento '
  'na cor do móvel: laminado (fórmica) colado sobre o flexível ou laca na cor Erva Mate. Não entrou na lista.'),
 ('Moldura preta do espelho', 'O 3D mostra um contorno preto fino. Definir: perfil preto (não dobra no canto '
  'arredondado), espelho com borda pintada ou espelho já emoldurado. Não entrou na lista.'),
 ('Abertura da porta do espelho', 'Sem puxador previsto. Pela borda do espelho, sem ferragem? Se for pulsador, '
  'a Sensys tem de ser a versão sem amortecimento.'),
 ('Tamanho do quadro de luz', 'A caixa em volta do quadro foi estimada (64 × 89, 10 de profundidade) para '
  'caber atrás da porta de 68 × 93. Medir o quadro e a saliência da tampa dele.'),
 ('Fundo da sapateira', 'Entrou em Erva Mate 18 e não em Branco TX 6: os frisos vazados deixam ver o '
  'interior, e o fundo de 18 fixa o móvel na parede. Sai da mesma chapa de Erva Mate.'),
 ('Miolo dos frisos vazados', 'A usinagem vazada deixa o miolo do MDF aparente dentro de cada friso. '
  'Tingir ou aceitar o miolo cru?'),
 ('Puxador das básculas', 'A prancha pede cava usinada. Com os frisos vazados, a pega pode ser no próprio '
  'friso. Confirmar se ainda há cava.'),
 ('Dobradiça da báscula', 'Lancei Sensys também nas básculas (3 por porta). A báscula de sapateira gira '
  'pela base: conferir se é dobradiça de caneco ou dobradiça específica de báscula.'),
 ('Fora desta lista', 'A porta de passagem com marco, o banco e o quadro vermelho do 3D não fazem parte '
  'da prancha nem do orçamento.'),
]

COMENT = ('Prancha DET_MOB-HALL-R00-01 com as decisões do Jonathan em 18/12/2026: 2 básculas (não 4), '
 'conforme o 3D; frisos em usinagem vazada (CNC própria); articulador Verso D/450 Bigfer; espelho colado '
 'em porta de MDF Branco TX 15 com 3 dobradiças Hettich Sensys, sobre caixa de MDF que contorna o quadro '
 'de luz. Esqueleto das curvas em Branco TX 15 + compensado flexível em 2 camadas. '
 '3 Sensys por báscula e 3 na porta do espelho (9). Fixação com cantoneira reforçada com capa. '
 'Logística R$ 600 lançada no item da sapateira. RT 10% sobre o líquido para a arquiteta Fernanda '
 '(9,05% do preço). Comissões de gestão sobre o líquido 2: Lucas (projeto), Bruna (gestão técnica), '
 'Deivison (coordenação). '
 'Fora do padrão Valvic: Nogueira Caiena (tampo pedido no detalhamento), Hettich Sensys (pedido do '
 'Jonathan; padrão é Novisys), Bigfer Verso (pedido do Jonathan), compensado flexível.')

MEX = ('Orçar só o hall: sapateira suspensa e espelho. Considerar 2 portas básculas em vez de 4, conforme o 3D. '
 'Frisos das portas em usinagem vazada. Articulador da báscula: Verso D/450 Aço Niquelado Bigfer. '
 'Espelho colado em painel de MDF Branco TX 15 com 3 dobradiças Hettich Sensys, preso numa caixa de MDF '
 'Branco TX 15 em volta do quadro de luz, presa com cantoneiras com capa. 3 dobradiças Hettich Sensys por báscula. '
 'Fixação da sapateira com cantoneira reforçada com capa (não usamos suspensor). Esqueleto das curvas em MDF Branco TX 15 e compensado flexível '
 'nas curvas. Corpo e frentes em MDF Erva Mate 18; tampo em MDF Nogueira Caiena 18.')

# ── planilhas ──────────────────────────────────────────────────────────────────
OUT.mkdir(exist_ok=True)
H = Font(bold=True, color='FFFFFF'); HF = PatternFill('solid', fgColor='241F1B')
def cab(ws, cols, larg):
    ws.append(cols)
    for i, c in enumerate(ws[ws.max_row], 1):
        c.font, c.fill = H, HF
        ws.column_dimensions[c.column_letter].width = larg[i-1]

# 1 · as de importar: três colunas, nada mais (Parte 2.4 do dossiê) — uma por item do Calcme
for it, arq in ((S, 'sapateira'), (E, 'espelho')):
    wb = Workbook(); ws = wb.active; ws.title = 'Materiais'
    cab(ws, ['Material/Descrição', 'Quantidade', 'Unidade'], [58, 12, 10])
    for i, g, n, q, u, *_ in L:
        if i == it: ws.append([n, q, u])
    wb.save(OUT / f'casa-rm-hall-{arq}-importar-calcme.xlsx')
(OUT / 'casa-rm-hall-importar-calcme.xlsx').unlink(missing_ok=True)

# 2 · a lista completa
wb = Workbook(); ws = wb.active; ws.title = 'Lista de material'
cab(ws, ['Item no Calcme', 'Grupo', 'Material (nome no Calcme)', 'Qtd', 'Un', 'R$ unit. ref.', 'R$ total ref.',
         'Origem do preço', 'Código Valvic?', 'Onde vai'], [20, 16, 50, 7, 6, 13, 13, 30, 14, 40])
for i, g, n, q, u, p, o, v, w in L:
    ws.append([i, g, n, q, u, p, None, o, v, w]); r = ws.max_row
    ws.cell(r, 7).value = f'=IF(F{r}="","A COTAR",D{r}*F{r})'
for c in ('F', 'G'):
    for cell in ws[c][1:]: cell.number_format = 'R$ #,##0.00'

ws = wb.create_sheet('Outros custos')
cab(ws, ['Item no Calcme', 'Descrição', 'Terceirizado', 'Qtd', 'Un', 'Custo unit.', 'Observação'],
    [20, 60, 12, 6, 9, 14, 56])
for it in (S, E):
    C = CUSTO[it]
    ws.append([it, 'Consumíveis (cola, lixa, parafuso, cavilha, tapa-furo, bucha, cola de espelho) · 6% de chapa e fita',
               'não', 1, 'serviço', round(C['cons'], 2), 'sem o compensado flexível, que está a cotar' if it == S else ''])
    if C['log']:
        ws.append([it, 'Logística · transporte e entrega', 'sim', 1, 'serviço', C['log'], 'Jonathan, 18/12/2026 · uma entrega para o hall inteiro'])
    ws.append([it, 'Embalagem · 2% do custo direto', 'não', 1, 'serviço', round(C['emb'], 2), 'recalcular quando entrarem os itens a cotar'])
for cell in ws['F'][1:]: cell.number_format = 'R$ #,##0.00'

ws = wb.create_sheet('Comissões')
cab(ws, ['Comissão', '% da Base', 'Sobre', '% a lançar no Calcme (sobre o preço)',
         'R$ na sapateira', 'R$ no espelho', 'R$ no hall'], [36, 10, 30, 30, 16, 16, 14])
for n, pct, f in COM:
    v = [round(pct*f*CUSTO[it]['pv'], 2) for it in (S, E)]
    sobre = 'o líquido (preço − NF 9,5%)' if f == LIQ else 'o líquido 2 (líquido − RT)'
    ws.append([n, f'{pct*100:.1f}%'.replace('.', ','), sobre, f'{pct*f*100:.4f}%'.replace('.', ','),
               *v, round(sum(v), 2)])
ws.append([]); ws.append(['Fatores: líquido = preço × 0,905 · líquido 2 = preço × 0,8145 (com RT, sem vendedor). '
                          'Produção e Montagem não entram [Jonathan 18/12].'])
for c in ('E', 'F', 'G'):
    for cell in ws[c][1:len(COM)+1]: cell.number_format = 'R$ #,##0.00'

ws = wb.create_sheet('Cadastro da arquiteta')
cab(ws, ['Campo', 'Valor', 'Observação'], [26, 40, 70])
for lin in [
 ('Nome', 'Fernanda ⛔ sobrenome a preencher', 'Na prancha aparece só "Fernanda" (desenhista do detalhamento)'),
 ('Telefone / WhatsApp', '⛔ a preencher', 'O contato está no WhatsApp, que esta sessão não alcança'),
 ('Escritório', '⛔ a preencher', 'Carimbo do detalhamento DET_MOB-HALL-R00-01'),
 ('Tipo', 'Arquiteta parceira (especificadora)', 'Canal "Arquiteto parceiro" da lista da N.GESTAO 2'),
 ('RT', '10% sobre o líquido', 'Base de Custos › Comissões · líquido = preço − NF 9,5% → 9,05% do preço'),
 ('Projeto relacionado', 'Casa RM · hall (sapateira e espelho)', 'RT no hall: R$ %s' % f"{sum(RT*LIQ*CUSTO[i]['pv'] for i in (S, E)):.2f}".replace('.', ',')),
 ('Situação do cadastro', 'NÃO encontrado', 'Buscado no Drive (planilhas de comissão, N.GESTAO 1 e 2) e no Gmail em 18/12/2026; Calcme não consultado'),
]: ws.append(list(lin))

ws = wb.create_sheet('Margem')
cab(ws, ['Item', 'Material com preço', 'Consumíveis', 'Logística', 'Embalagem', 'Custo direto',
         'Preço declarado', 'NF + comissões + RT', 'MC estimada', 'Preço para MC 40%'],
    [20, 16, 13, 11, 12, 14, 15, 18, 12, 17])
for it in (S, E):
    C = CUSTO[it]
    ws.append([it, C['mat'], C['cons'], C['log'], C['emb'], C['tot'], C['pv'], C['com'] + 0.095*C['pv'],
               C['mc'], round(C['pv40'], -1)])
    for col in 'BCDEFGHJ': ws[f'{col}{ws.max_row}'].number_format = 'R$ #,##0.00'
    ws[f'I{ws.max_row}'].number_format = '0.0%'
ws.append([]); ws.append(['Sem o compensado flexível (a cotar). NF 9,5%; RT 10% sobre o líquido; gestão sobre o líquido 2; sem vendedor.'])

ws = wb.create_sheet('Peças')
cab(ws, ['Item', 'Material', 'Peça', 'Comp. (cm)', 'Larg. (cm)', 'Qtd', 'm²', 'Fita (m)', 'Cor da fita'],
    [20, 28, 44, 11, 11, 6, 8, 9, 16])
for it, mat, d, c, l, q, f, cf in P:
    ws.append([it, mat, d, c, l, q, round(c*l*q/1e4, 3), round(f*q/100, 2), cf])
ws.append([])
for m, a in area.items():
    ws.append(['', m, f'área {a:.2f} m² → {chapas[m]} chapa(s)'])
ws.append(['', '', 'Branco Tx 15: a sapateira e o espelho somam 1,25 m² e saem da mesma chapa, lançada na sapateira.'])

ws = wb.create_sheet('Cadastrar no Calcme')
cab(ws, ['Nome', 'Tipo de saída', 'Categoria fixa', 'Medida por 1 unidade', 'Não fracionar', 'Preço', 'Observação'],
    [52, 13, 18, 20, 13, 16, 56])
CAD = [
 (NOG, 'Unidade', 'MDF e Chapas', '5,0875 m²', 'sim', 'R$ 700 (ref.)', 'Melamínico fosco 18 da Base; conferir na compra'),
 (FLEX, 'Unidade', 'MDF e Chapas', '3,52 m² (1600 × 2200)', 'sim', 'A COTAR', 'Medida diferente da chapa de MDF'),
 ('FITA Erva Mate 22mm', 'Metro', 'Fita de Borda', '1 m', 'não', 'R$ 3,00 (ref.)', 'Só se ainda não existir'),
 ('FITA Nogueira Caiena 22mm', 'Metro', 'Fita de Borda', '1 m', 'não', 'R$ 3,00 (ref.)', 'Só se ainda não existir'),
 ('Articulador Verso D/450 Aço Niquelado Bigfer', 'Unidade', 'Ferragens', '1 un', 'sim', 'R$ 160 (varejo)', 'Varejo de R$ 155 a 210; cotar no distribuidor'),
 ('Cantoneira reforçada 3 furos com capa', 'Unidade', 'Ferragens', '1 un', 'não', 'R$ 3,16 (varejo)', 'Pacote de 12 a R$ 37,91'),
 ('Dobradiça Hettich Sensys 110° reta com amortecimento', 'Unidade', 'Ferragens', '1 un', 'sim', 'R$ 50 (Base)', 'Só se ainda não existir'),
]
for c in CAD: ws.append(list(c))
ws.append([]); ws.append(['⛔ Antes de cadastrar, buscar pelo nome, por um trecho e por "Valvic". Código do material vazio.'])

ws = wb.create_sheet('Pendências')
cab(ws, ['Assunto', 'O que falta decidir'], [28, 110])
for a, t in PEND: ws.append([a, t])

ws = wb.create_sheet('Textos para o Calcme')
cab(ws, ['Onde', 'Texto'], [24, 120])
ws.append(['Instrução do meX', MEX]); ws.append(['Comentários internos', COMENT])
for w in wb.worksheets:
    for row in w.iter_rows():
        for c in row: c.alignment = Alignment(wrap_text=True, vertical='top')
wb.save(OUT / 'casa-rm-hall-lista-de-material.xlsx')

print('chapas:', chapas, '· fita:', fita_m)
for it, C in CUSTO.items():
    print(f"{it}: custo direto R$ {C['tot']:.2f} · comissões+RT R$ {C['com']:.2f} · preço R$ {C['pv']:.0f} · MC {C['mc']*100:.1f}% · p/ 40% R$ {C['pv40']:.0f}")
T = {k: sum(C[k] for C in CUSTO.values()) for k in ('tot', 'pv', 'com', 'pv40')}
print(f"hall: MC {(T['pv'] - T['tot'] - T['com'] - 0.095*T['pv'])/T['pv']*100:.1f}% · p/ 40% R$ {T['pv40']:.0f}")
