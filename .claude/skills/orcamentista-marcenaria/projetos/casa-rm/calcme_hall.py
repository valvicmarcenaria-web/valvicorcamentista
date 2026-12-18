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
L = [  # grupo, nome no Calcme, qtd, un, R$ ref (compra), origem do preço, Valvic?, onde
 ('MDF e chapas', ERVA,  chapas[ERVA],  'un', 700.0, 'Base: Melamínico Fosco 18', 'sim', 'Sapateira'),
 ('MDF e chapas', NOG,   chapas[NOG],   'un', 700.0, 'Base: Melamínico Fosco 18', 'não', 'Sapateira · tampo'),
 ('MDF e chapas', BTX15, chapas[BTX15], 'un', 350.0, 'Base: Branco TX 15', 'sim', 'Esqueleto da curva · caixa e porta do espelho'),
 ('MDF e chapas', FLEX,  chapas[FLEX],  'un', None,  'A COTAR', 'não', 'Pele das duas curvas'),
 ('Fita de borda', 'FITA Erva Mate 22mm',       fita_m['Erva Mate'],       'm', 3.0, 'Base: fita cor 22', 'não', 'Sapateira'),
 ('Fita de borda', 'FITA Nogueira Caiena 22mm', fita_m['Nogueira Caiena'], 'm', 3.0, 'Base: fita cor 22', 'não', 'Tampo'),
 ('Fita de borda', 'FITA Branco Tx 22mm',       fita_m['Branco Tx'],       'm', 2.0, 'Base: fita Branco TX 22', 'não', 'Caixa e porta do espelho'),
 ('Ferragens', 'Articulador Verso D/450 Aço Niquelado Bigfer (par)', 2, 'un', None, 'A COTAR', 'não', '1 par por báscula'),
 ('Ferragens', 'Dobradiça Hettich Sensys 110° reta com amortecimento', 3, 'un', 50.0, 'Base: Hettich Sensys', 'não', 'Porta do espelho'),
 ('Ferragens', 'Suspensor de armário (par)', 1, 'un', None, 'conferir no catálogo', 'não', 'Sapateira suspensa'),
 ('Vidros e espelhos', 'Espelho Prata 4mm', 0.67, 'm²', 600.0, 'Base: Espelho prata', 'não', 'Espelho com cantos arredondados'),
]

conhecido = sum(q*p for g, n, q, u, p, *_ in L if p and g in ('MDF e chapas', 'Fita de borda'))
CONS = 0.06 * conhecido
DIRETO = sum(q*p for g, n, q, u, p, *_ in L if p) + CONS
EMB = 0.02 * DIRETO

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
 ('Fora desta lista', 'A porta de passagem com marco, o banco e o quadro vermelho do 3D não fazem parte '
  'da prancha nem do orçamento.'),
]

COMENT = ('Prancha DET_MOB-HALL-R00-01 com as decisões do Jonathan em 18/12/2026: 2 básculas (não 4), '
 'conforme o 3D; frisos em usinagem vazada (CNC própria); articulador Verso D/450 Bigfer; espelho colado '
 'em porta de MDF Branco TX 15 com 3 dobradiças Hettich Sensys, sobre caixa de MDF que contorna o quadro '
 'de luz. Esqueleto das curvas em Branco TX 15 + compensado flexível em 2 camadas. '
 'Fora do padrão Valvic: Nogueira Caiena (tampo pedido no detalhamento), Hettich Sensys (pedido do '
 'Jonathan; padrão é Novisys), Bigfer Verso (pedido do Jonathan), compensado flexível.')

MEX = ('Orçar só o hall: sapateira suspensa e espelho. Considerar 2 portas básculas em vez de 4, conforme o 3D. '
 'Frisos das portas em usinagem vazada. Articulador da báscula: Verso D/450 Aço Niquelado Bigfer. '
 'Espelho colado em painel de MDF Branco TX 15 com 3 dobradiças Hettich Sensys, preso numa caixa de MDF '
 'Branco TX 15 em volta do quadro de luz. Esqueleto das curvas em MDF Branco TX 15 e compensado flexível '
 'nas curvas. Corpo e frentes em MDF Erva Mate 18; tampo em MDF Nogueira Caiena 18.')

# ── planilhas ──────────────────────────────────────────────────────────────────
OUT.mkdir(exist_ok=True)
H = Font(bold=True, color='FFFFFF'); HF = PatternFill('solid', fgColor='241F1B')
def cab(ws, cols, larg):
    ws.append(cols)
    for i, c in enumerate(ws[ws.max_row], 1):
        c.font, c.fill = H, HF
        ws.column_dimensions[c.column_letter].width = larg[i-1]

# 1 · a de importar: três colunas, nada mais (Parte 2.4 do dossiê)
wb = Workbook(); ws = wb.active; ws.title = 'Materiais'
cab(ws, ['Material/Descrição', 'Quantidade', 'Unidade'], [58, 12, 10])
for g, n, q, u, *_ in L: ws.append([n, q, u])
wb.save(OUT / 'casa-rm-hall-importar-calcme.xlsx')

# 2 · a lista completa
wb = Workbook(); ws = wb.active; ws.title = 'Lista de material'
cab(ws, ['Grupo', 'Material (nome no Calcme)', 'Qtd', 'Un', 'R$ unit. ref.', 'R$ total ref.',
         'Origem do preço', 'Código Valvic?', 'Onde vai'], [16, 52, 7, 6, 13, 13, 26, 14, 42])
for g, n, q, u, p, o, v, w in L:
    ws.append([g, n, q, u, p, None, o, v, w]); r = ws.max_row
    ws.cell(r, 6).value = f'=IF(E{r}="","A COTAR",C{r}*E{r})'
for c in ('E', 'F'):
    for cell in ws[c][1:]: cell.number_format = 'R$ #,##0.00'

ws = wb.create_sheet('Outros custos')
cab(ws, ['Descrição', 'Qtd', 'Un', 'Custo unit.', 'Observação'], [58, 6, 9, 14, 60])
ws.append(['Consumíveis (cola, lixa, parafuso, cavilha, tapa-furo, bucha) · 6% de chapa e fita', 1, 'serviço',
           round(CONS, 2), 'sem o compensado flexível, que está a cotar: somar 6% dele'])
ws.append(['Embalagem · 2% do custo direto', 1, 'serviço', round(EMB, 2),
           'sobre o que já tem preço; recalcular quando entrarem os itens a cotar'])
for cell in ws['D'][1:]: cell.number_format = 'R$ #,##0.00'

ws = wb.create_sheet('Peças')
cab(ws, ['Item', 'Material', 'Peça', 'Comp. (cm)', 'Larg. (cm)', 'Qtd', 'm²', 'Fita (m)', 'Cor da fita'],
    [20, 28, 44, 11, 11, 6, 8, 9, 16])
for it, mat, d, c, l, q, f, cf in P:
    ws.append([it, mat, d, c, l, q, round(c*l*q/1e4, 3), round(f*q/100, 2), cf])
ws.append([])
for m, a in area.items():
    ws.append(['', m, f'área {a:.2f} m² → {chapas[m]} chapa(s)'])

ws = wb.create_sheet('Cadastrar no Calcme')
cab(ws, ['Nome', 'Tipo de saída', 'Categoria fixa', 'Medida por 1 unidade', 'Não fracionar', 'Preço', 'Observação'],
    [52, 13, 18, 20, 13, 16, 56])
CAD = [
 (NOG, 'Unidade', 'MDF e Chapas', '5,0875 m²', 'sim', 'R$ 700 (ref.)', 'Melamínico fosco 18 da Base; conferir na compra'),
 (FLEX, 'Unidade', 'MDF e Chapas', '3,52 m² (1600 × 2200)', 'sim', 'A COTAR', 'Medida diferente da chapa de MDF'),
 ('FITA Erva Mate 22mm', 'Metro', 'Fita de Borda', '1 m', 'não', 'R$ 3,00 (ref.)', 'Só se ainda não existir'),
 ('FITA Nogueira Caiena 22mm', 'Metro', 'Fita de Borda', '1 m', 'não', 'R$ 3,00 (ref.)', 'Só se ainda não existir'),
 ('Articulador Verso D/450 Aço Niquelado Bigfer (par)', 'Unidade', 'Ferragens', '1 par', 'sim', 'A COTAR', 'Preço do par'),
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

print('áreas:', {m: round(a, 2) for m, a in area.items()})
print('chapas:', chapas); print('fita:', {k: round(v, 2) for k, v in fita.items()}, '→', fita_m)
print(f'consumíveis R$ {CONS:.2f} · embalagem R$ {EMB:.2f} · direto conhecido R$ {DIRETO:.2f}')
