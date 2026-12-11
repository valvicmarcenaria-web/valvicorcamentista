# -*- coding: utf-8 -*-
"""Planilha de INSUMOS dos quartos Mateus e Manuela (sem preço): Resumo · Móveis · Peças · Ferragens e insumos.
Tudo o que é soma é fórmula sobre as abas de dados. Roda: python3 planilha_insumos.py → levantamento-insumos.xlsx"""
import pathlib
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter as COL
import levantamento as L

R = pathlib.Path(__file__).resolve().parent
OUT = R / 'levantamento-insumos.xlsx'
CURTO = {'Quarto Mateus': ['Roupeiro', 'Nicho da cama', 'Cabeceira estofada', 'Mesinha de cabeceira',
                           'Painéis da TV e prateleiras', 'Escrivaninha', 'Rack', 'Painel ripado com porta mimetizada',
                           'Forro de MDF', 'Espelho oval'],
         'Quarto Manuela': ['Guarda-roupa', 'Painel ripado com porta mimetizada', 'Painel de MDF no teto',
                            'Cabeceira em 3 arcos', 'Mesinha de cabeceira', 'Painel do rack com arco ripado', 'Rack',
                            'Escrivaninha com estante e espelho', 'Espelho oval']}
INSUMO = {'Dobradiça Hettich': ('Dobradiça com amortecimento', 'un'), 'Corrediça Hettich': ('Corrediça oculta', 'par'),
          'Articulador Blum HK-xs': ('Articulador Blum HK-xs', 'conjunto'), 'Puxador Slim Prata': ('Puxador Slim Prata', 'un'),
          'Cabideiro': ('Cabideiro', 'un'), 'Suporte de prateleira': ('Suporte de prateleira (conjunto de 4)', 'prateleira'),
          'Alma de aço': ('Alma de aço', 'un'), 'Fixação invisível': ('Fixação invisível', 'un'), 'Fecho toque': ('Fecho toque', 'un'),
          'LED conjunto': ('Fita de LED 110 V com perfil', 'm'), 'Perfil de proteção de piso': ('Perfil de proteção de piso', 'm'),
          'Espelho prata': ('Espelho prata', 'm²')}
SERVICO = {'Usinagem de ripa', 'Usinagem de moldura', 'Cava usinada', 'Recorte de espelho', 'Recorte em CNC',
           'Recorte para spot', 'Furo de serra-copo', 'Estofado'}
ORDEM_MDF = ['Branco TX 15', 'Branco TX 18', 'Branco TX 6', 'Carvalho Hanover Duratex 18', 'Carvalho Hanover Duratex 15',
             'Carvalho Hanover Duratex 6', 'Azul Astral Duratex 18', 'Azul Astral Duratex 15', 'Azul Astral Duratex 6',
             'Rosa Milkshake Guararapes 18', 'Rosa Milkshake Guararapes 15', 'Rosa Milkshake Guararapes 6',
             'Bilbao Guararapes 18', 'Bilbao Guararapes 6']
QUARTOS = L.AMBIENTES

FONTE = 'Arial'
OURO = 'A07C45'
f_base = Font(name=FONTE, size=10)
f_tit = Font(name=FONTE, size=16)
f_sub = Font(name=FONTE, size=10, color='666666')
f_sec = Font(name=FONTE, size=11, bold=True, color=OURO)
f_cab = Font(name=FONTE, size=9, bold=True, color='444444')
f_tot = Font(name=FONTE, size=10, bold=True)
f_inp = Font(name=FONTE, size=10, color='0000FF')
f_nota = Font(name=FONTE, size=9, italic=True, color='666666')
fino = Side(style='thin', color='BFBFBF')
ouro = Side(style='thin', color=OURO)
FONTE_DADOS = ('Fonte: levantamento Valvic sobre os executivos da A Urbanística, arq. Paloma Fabíula R. Silva '
               '(Quarto Mateus 12/2025, Quarto Manuela 11/2025), feito em 11/12/2026. Peças em _lev_mateus.py e _lev_manuela.py.')


def cab(ws, row, titulos, larg=None):
    for i, t in enumerate(titulos, 1):
        c = ws.cell(row, i, t); c.font = f_cab; c.border = Border(bottom=ouro)
        c.alignment = Alignment(horizontal='left' if i == 1 else 'center', vertical='center', wrap_text=True)


def estilo(c, fmt=None, font=f_base, borda=True):
    c.font = font
    if fmt: c.number_format = fmt
    if borda: c.border = Border(bottom=fino)


wb = Workbook()
res = wb.active; res.title = 'Resumo'
mov = wb.create_sheet('Móveis'); pec = wb.create_sheet('Peças'); ins = wb.create_sheet('Ferragens e insumos')

# ── Peças ─────────────────────────────────────────────────────────────
cab(pec, 1, ['Quarto', 'Móvel', 'Peça', 'Comp. (cm)', 'Larg. (cm)', 'Qtd', 'Material', 'Fita por peça (m)',
             'Área (m²)', 'Fita com perda (m)'])
pec['A1'].comment = Comment(FONTE_DADOS, 'Valvic')
r = 2
for a in QUARTOS:
    its = [i for i in L.ITENS if i['amb'] == a]
    for n, it in enumerate(its, 1):
        nome = f'{n} · {CURTO[a][n - 1]}'
        for pn, c, l, q, k, fm in it['pecas']:
            vals = [a, nome, pn, c, l, q, k, round(fm, 2), f'=D{r}*E{r}*F{r}/10000', f'=H{r}*F{r}*(1+Resumo!$C$8)']
            for j, v in enumerate(vals, 1):
                estilo(pec.cell(r, j, v), {4: '0.0', 5: '0.0', 6: '0', 8: '0.00', 9: '0.000', 10: '0.00'}.get(j))
            r += 1
PEC_FIM = r - 1
for col, w in zip('ABCDEFGHIJ', (15, 34, 70, 11, 11, 6, 34, 13, 11, 14)): pec.column_dimensions[col].width = w
pec.freeze_panes = 'A2'; pec.auto_filter.ref = f'A1:J{PEC_FIM}'

# ── Ferragens e insumos ───────────────────────────────────────────────
cab(ins, 1, ['Quarto', 'Móvel', 'Descrição no levantamento', 'Insumo', 'Unidade', 'Qtd'])
ins['A1'].comment = Comment(FONTE_DADOS + ' Serviços (usinagens, recortes, furos) e estofado ficam fora: não são insumo.', 'Valvic')
r = 2
for a in QUARTOS:
    its = [i for i in L.ITENS if i['amb'] == a]
    for n, it in enumerate(its, 1):
        nome = f'{n} · {CURTO[a][n - 1]}'
        linhas = [(fn, k, q) for fn, q, k in it['ferr']]
        linhas += [(mn, k, f'={c:g}*{l:g}*{q:g}/10000') for mn, c, l, q, k in it.get('m2', [])]
        for fn, k, q in linhas:
            assert k in INSUMO or k in SERVICO, k
            if k in SERVICO: continue
            nm, un = INSUMO[k]
            for j, v in enumerate([a, nome, fn, nm, un, q], 1):
                estilo(ins.cell(r, j, v), '0.00' if j == 6 and un in ('m', 'm²') else ('0' if j == 6 else None))
            r += 1
INS_FIM = r - 1
for col, w in zip('ABCDEF', (15, 34, 62, 34, 11, 9)): ins.column_dimensions[col].width = w
ins.freeze_panes = 'A2'; ins.auto_filter.ref = f'A1:F{INS_FIM}'

# ── Móveis ────────────────────────────────────────────────────────────
cab(mov, 1, ['Quarto', 'Móvel', 'Descrição', 'Medida (cm)', 'Peças', 'Área de MDF (m²)'])
r = 2
for a in QUARTOS:
    its = [i for i in L.ITENS if i['amb'] == a]
    for n, it in enumerate(its, 1):
        vals = [a, f'{n} · {CURTO[a][n - 1]}', it['movel'], it['medida'],
                f"=SUMIFS(Peças!$F:$F,Peças!$A:$A,$A{r},Peças!$B:$B,$B{r})",
                f"=SUMIFS(Peças!$I:$I,Peças!$A:$A,$A{r},Peças!$B:$B,$B{r})"]
        for j, v in enumerate(vals, 1): estilo(mov.cell(r, j, v), {5: '0', 6: '0.00'}.get(j))
        r += 1
estilo(mov.cell(r, 1, 'Total'), font=f_tot)
for j, fmt in ((5, '0'), (6, '0.00')):
    estilo(mov.cell(r, j, f'=SUM({COL(j)}2:{COL(j)}{r - 1})'), fmt, f_tot)
for col, w in zip('ABCDEF', (15, 34, 90, 34, 8, 15)): mov.column_dimensions[col].width = w
mov.freeze_panes = 'A2'

# ── Resumo ────────────────────────────────────────────────────────────
res['A1'] = 'Quartos Mateus e Manuela · levantamento de insumos'; res['A1'].font = f_tit
res['A2'] = 'Larissa e Rafael · executivos da A Urbanística (Mateus 12/2025, Manuela 11/2025) · sem preço'; res['A2'].font = f_sub
res['A4'] = 'Premissas'; res['A4'].font = f_sec
prem = [('Comprimento da chapa (m)', 2.75, '0.00'), ('Largura da chapa (m)', 1.85, '0.00'),
        ('Aproveitamento da chapa', 0.80, '0%'), ('Perda de fita de borda', 0.10, '0%')]
for i, (t, v, fmt) in enumerate(prem, 5):
    estilo(res.cell(i, 1, t)); estilo(res.cell(i, 3, v), fmt, f_inp)
estilo(res.cell(9, 1, 'Área útil por chapa (m²)')); estilo(res.cell(9, 3, '=C5*C6*C7'), '0.00')
res['C5'].comment = Comment('Regra da casa: chapa de 275 × 185 a 80% de aproveitamento; fita com 10% de perda. '
                            'Números em azul são premissas: mude aqui e a planilha recalcula.', 'Valvic')
res['A10'] = 'Números em azul são premissas que podem ser alteradas.'; res['A10'].font = f_nota

# chapas
res['A12'] = 'Chapas de MDF'; res['A12'].font = f_sec
res['A13'] = 'Material'; res['B13'] = QUARTOS[0]; res['D13'] = QUARTOS[1]; res['F13'] = 'Total'
res.merge_cells('B13:C13'); res.merge_cells('D13:E13')
for c, t in zip('ABCDEF', ('', 'm²', 'chapas', 'm²', 'chapas', 'chapas')): res[f'{c}14'] = t
for row in (13, 14):
    for j in range(1, 7):
        c = res.cell(row, j); c.font = f_cab
        c.alignment = Alignment(horizontal='left' if j == 1 else 'center')
        if row == 14: c.border = Border(bottom=ouro)
usados = set(k for i in L.ITENS for *_x, k, _f in i['pecas'])
mats = ['MDF ' + m for m in ORDEM_MDF if 'MDF ' + m in usados]
assert set(mats) == usados, usados - set(mats)
r0 = r = 15
for m in mats:
    estilo(res.cell(r, 1, m))
    estilo(res.cell(r, 2, f'=SUMIFS(Peças!$I:$I,Peças!$A:$A,$B$13,Peças!$G:$G,$A{r})'), '0.00')
    estilo(res.cell(r, 3, f'=ROUNDUP(ROUND(B{r}/$C$9,4),0)'), '0')
    estilo(res.cell(r, 4, f'=SUMIFS(Peças!$I:$I,Peças!$A:$A,$D$13,Peças!$G:$G,$A{r})'), '0.00')
    estilo(res.cell(r, 5, f'=ROUNDUP(ROUND(D{r}/$C$9,4),0)'), '0')
    estilo(res.cell(r, 6, f'=C{r}+E{r}'), '0', f_tot)
    r += 1
estilo(res.cell(r, 1, 'Total'), font=f_tot)
for j, fmt in ((2, '0.00'), (3, '0'), (4, '0.00'), (5, '0'), (6, '0')):
    estilo(res.cell(r, j, f'=SUM({COL(j)}{r0}:{COL(j)}{r - 1})'), fmt, f_tot)
CH_TOT = r
res.cell(r + 1, 1, 'O número de chapas é arredondado para cima por material em cada quarto.').font = f_nota

# fita
r += 3; res.cell(r, 1, 'Fita de borda (m, com perda)').font = f_sec
r += 1; cab(res, r, ['Fita do material', QUARTOS[0], QUARTOS[1], 'Total']); hf = r
r += 1; r0 = r
for m in mats:
    if L.fita().get(m, 0) <= 0: continue
    estilo(res.cell(r, 1, m))
    for j in (2, 3):
        estilo(res.cell(r, j, f'=SUMIFS(Peças!$J:$J,Peças!$A:$A,{COL(j)}${hf},Peças!$G:$G,$A{r})'), '0')
    estilo(res.cell(r, 4, f'=B{r}+C{r}'), '0', f_tot)
    r += 1
estilo(res.cell(r, 1, 'Total'), font=f_tot)
for j in (2, 3, 4): estilo(res.cell(r, j, f'=SUM({COL(j)}{r0}:{COL(j)}{r - 1})'), '0', f_tot)

# ferragens e insumos
r += 3; res.cell(r, 1, 'Ferragens e insumos').font = f_sec
r += 1; cab(res, r, ['Insumo', 'Unidade', QUARTOS[0], QUARTOS[1], 'Total']); hi = r
r += 1
for k, (nm, un) in INSUMO.items():
    fmt = '0.00' if un in ('m', 'm²') else '0'
    estilo(res.cell(r, 1, nm)); estilo(res.cell(r, 2, un))
    res.cell(r, 2).alignment = Alignment(horizontal='center')
    for j in (3, 4):
        estilo(res.cell(r, j, f"=SUMIFS('Ferragens e insumos'!$F:$F,'Ferragens e insumos'!$A:$A,{COL(j)}${hi},"
                              f"'Ferragens e insumos'!$D:$D,$A{r})"), fmt)
    estilo(res.cell(r, 5, f'=C{r}+D{r}'), fmt, f_tot)
    r += 1
r += 1
for t in ('Fora desta lista: serviços (usinagem de ripa e de moldura, cava, recortes, furos) e estofado, que entram no preço.',
          'Fora da marcenaria: tinta, gesso e LED do gesso, papel de parede, spots, plafon, pendente, tapetes, cadeiras, cortina, TV, ar-condicionado, cama.',
          'Regras aplicadas: interior de armário fechado em Branco TX; LED sem fonte (fita 110 V); suporte por prateleira; alma de aço acima de 1,20 m.'):
    res.cell(r, 1, t).font = f_nota; r += 1
for col, w in zip('ABCDEF', (40, 16, 16, 16, 16, 12)): res.column_dimensions[col].width = w
for row in res.iter_rows(min_row=15):                     # zero aparece como travessão no resumo
    for c in row:
        if c.number_format in ('0.00', '0'): c.number_format = {'0.00': '0.00;-0.00;"–"', '0': '0;-0;"–"'}[c.number_format]
for ws in wb.worksheets:
    ws.sheet_view.showGridLines = False
    for row in ws.iter_rows():
        for c in row:
            if c.font and c.font.name != FONTE: c.font = Font(name=FONTE, size=c.font.size or 10, bold=c.font.b,
                                                               italic=c.font.i, color=c.font.color)
wb.save(OUT)
print(OUT, 'peças:', PEC_FIM - 1, 'insumos:', INS_FIM - 1, 'chapas total na linha', CH_TOT)
