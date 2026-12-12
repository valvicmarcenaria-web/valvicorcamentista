# -*- coding: utf-8 -*-
"""Planilha de INSUMOS dos pedidos (sem preço): Resumo · Por ambiente · Peças · Pendências.
Tudo o que é soma no Resumo é fórmula sobre as abas de dados. Roda: python3 planilha_insumos.py → quantitativo-insumos.xlsx"""
import collections, pathlib
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter as COL
import levantamento as L

R = pathlib.Path(__file__).resolve().parent
OUT = R / 'quantitativo-insumos.xlsx'
CURTO = {'Raquel Franco': 'Raquel', 'Sandra Duarte': 'Sandra', 'Attos Henrique · Costa Laguna': 'Attos',
         'Alexandre e Gisele': 'Alexandre e Gisele'}
FONTE = {'Raquel Franco': 'Projeto de fabricação assinado (quarto dez/26, banheiro nov/26) e escopo de venda',
         'Sandra Duarte': 'Executivo ajustado de 19/11 (rack e painel)',
         'Attos Henrique · Costa Laguna': 'Escopo de venda (contrato 06/11) sobre o levantamento do executivo Rev. 03',
         'Alexandre e Gisele': 'Pranchas ARM PISCINA 01 e 02 R01 e ARM LAVANDERIA R00 · escopo de produção'}

ARIAL = 'Arial'; OURO = 'A07C45'
f = lambda **k: Font(name=ARIAL, **{'size': 10, **k})
fino = Side(style='thin', color='D9D9D9'); ouro = Side(style='thin', color=OURO)
NUM = '#,##0.00;-#,##0.00;"–"'; INT = '#,##0;-#,##0;"–"'


def cab(ws, row, tit):
    for j, t in enumerate(tit, 1):
        c = ws.cell(row, j, t); c.font = f(size=9, bold=True, color='444444'); c.border = Border(bottom=ouro)
        c.alignment = Alignment(horizontal='left' if j <= 4 else 'center', vertical='center', wrap_text=True)


def cel(ws, r, j, v, fmt=None, **k):
    c = ws.cell(r, j, v); c.font = f(**k); c.border = Border(bottom=fino)
    if fmt: c.number_format = fmt
    return c


wb = Workbook()
res = wb.active; res.title = 'Resumo'
amb = wb.create_sheet('Por ambiente'); pec = wb.create_sheet('Peças'); pen = wb.create_sheet('Pendências')

# ── Peças ──────────────────────────────────────────────────────────────
cab(pec, 1, ['Cliente', 'Ambiente', 'Item', 'Peça', 'Comp. (cm)', 'Larg. (cm)', 'Qtd', 'Material',
             'Área (m²)', 'Fita por peça (m)', 'Fita com perda (m)'])
r = 2
for it in L.ITENS:
    for n, c, l, q, k, fm in it['pecas']:
        vals = [it['cliente'], it['amb'], it['movel'], n, c, l, q, k, f'=E{r}*F{r}*G{r}/10000', round(fm, 2),
                f'=J{r}*G{r}*(1+Resumo!$C$6)']
        for j, v in enumerate(vals, 1):
            cel(pec, r, j, v, {5: '0.0', 6: '0.0', 7: '0', 9: '0.000', 10: '0.00', 11: '0.00'}.get(j))
        r += 1
PEC_FIM = r - 1
pec.freeze_panes = 'A2'
for col, w in zip('ABCDEFGHIJK', (24, 14, 34, 58, 10, 10, 6, 34, 10, 11, 12)): pec.column_dimensions[col].width = w

# ── Por ambiente: insumo por item (MDF em m², ferragens e insumos na unidade de compra) ──
cab(amb, 1, ['Cliente', 'Ambiente', 'Item', 'Insumo', 'Unid.', 'Qtd'])
r = 2
for it in L.ITENS:
    m2 = collections.defaultdict(float)
    for _n, c, l, q, k, _fm in it['pecas']: m2[k] += c * l * q / 1e4
    linhas = [(k, 'm²', v) for k, v in sorted(m2.items())]
    linhas += [(k, u, q) for (k, u), q in sorted(L.insumos(lambda x, it=it: x is it).items())]
    for k, u, q in linhas:
        for j, v in enumerate([it['cliente'], it['amb'], it['movel'], k, u, round(q, 3)], 1):
            cel(amb, r, j, v, NUM if j == 6 else None, color='666666' if j == 1 else '222222')
        r += 1
AMB_FIM = r - 1
amb.freeze_panes = 'A2'
for col, w in zip('ABCDEF', (24, 14, 40, 44, 8, 10)): amb.column_dimensions[col].width = w

# ── Resumo ─────────────────────────────────────────────────────────────
res.sheet_view.showGridLines = False
res['A1'] = 'Quantitativo de insumos · pedidos'; res['A1'].font = f(size=16)
res['A2'] = 'Raquel Franco · Sandra Duarte · Attos Henrique · Alexandre e Gisele — sem preço, só insumo de compra'
res['A2'].font = f(color='666666')
res['A4'] = 'Premissas'; res['A4'].font = f(size=11, bold=True, color=OURO)
res['A5'] = 'Área útil da chapa 275 × 185 a 80% (m²)'; res['C5'] = '=2.75*1.85*0.8'
res['A6'] = 'Perda da fita de borda'; res['C6'] = 0.10
for a in ('A5', 'A6'): res[a].font = f()
res['C5'].font = f(color='000000'); res['C5'].number_format = '0.00'
res['C6'].font = f(color='0000FF'); res['C6'].number_format = '0%'

CLI = L.CLI
H = 8
cab(res, H, ['Insumo', 'Unid.'] + [CURTO[c] for c in CLI] + ['Total'])
for j, c in enumerate(CLI, 3):                  # nome completo escondido na linha de cima, para o SUMIFS
    x = res.cell(H - 1, j, c); x.font = f(size=8, color='999999')
TOT = 3 + len(CLI)
r = H + 1


def secao(titulo):
    global r
    r += 1
    c = res.cell(r, 1, titulo); c.font = f(size=11, bold=True, color=OURO); r += 1


def linha(nome, unid, formula, fmt):
    global r
    cel(res, r, 1, nome); cel(res, r, 2, unid, color='666666')
    for j in range(3, TOT):
        cel(res, r, j, formula(COL(j)), fmt).alignment = Alignment(horizontal='center')
    cel(res, r, TOT, f'=SUM({COL(3)}{r}:{COL(TOT - 1)}{r})', fmt, bold=True).alignment = Alignment(horizontal='center')
    r += 1


mats = sorted({k for it in L.ITENS for *_x, k, _fm in it['pecas']},
              key=lambda k: (0 if 'Branco' in k else 1, k))
P_ = f"Peças!$A$2:$A${PEC_FIM}"; PM = f"Peças!$H$2:$H${PEC_FIM}"
secao('Chapas MDF 275 × 185 (número cheio por cliente)')
for k in mats:
    linha(k, 'chapa', lambda c, k=k: (L.CHAPAS_FIX[(CLI[ord(c) - 67], k)] if (CLI[ord(c) - 67], k) in L.CHAPAS_FIX else
                                      f'=ROUNDUP(SUMIFS(Peças!$I$2:$I${PEC_FIM},{P_},{c}${H - 1},{PM},"{k}")/$C$5,0)'), INT)
secao('Fita de borda (com perda)')
for k in mats:
    if not any(fm for it in L.ITENS for *_x, kk, fm in it['pecas'] if kk == k): continue
    linha(f'Fita {k[4:]}', 'm', lambda c, k=k: f'=SUMIFS(Peças!$K$2:$K${PEC_FIM},{P_},{c}${H - 1},{PM},"{k}")', '#,##0;-#,##0;"–"')
secao('Ferragens e insumos')
ins = sorted(L.insumos().keys())
A_ = f"'Por ambiente'!$A$2:$A${AMB_FIM}"; AD = f"'Por ambiente'!$D$2:$D${AMB_FIM}"
for k, u in ins:
    linha(k, u, lambda c, k=k: f"=SUMIFS('Por ambiente'!$F$2:$F${AMB_FIM},{A_},{c}${H - 1},{AD},\"{k}\")",
          INT if u in ('un', 'par', 'conjunto', 'prateleira', 'jogo') else NUM)
r += 1
for (cli, k), n in L.CHAPAS_FIX.items():
    c = res.cell(r, 1, f'{CURTO[cli]}: {k} fixado em {n} chapas pelo Jonathan (12/12), não pela área.')
    c.font = f(size=9, italic=True, color='666666'); r += 1
r += 1
for cli in CLI:
    c = res.cell(r, 1, f'{CURTO[cli]}: {FONTE[cli]}'); c.font = f(size=9, italic=True, color='666666'); r += 1
for col, w in zip('ABCDEFGH', (46, 10, 12, 12, 12, 16, 12, 12)): res.column_dimensions[col].width = w
res.freeze_panes = f'C{H + 1}'

# ── Pendências ────────────────────────────────────────────────────────
pen.sheet_view.showGridLines = False
cab(pen, 1, ['Cliente', 'Pendência / premissa'])
r = 2
for cli in CLI:
    for t in L.PENDENTE.get(cli, []):
        cel(pen, r, 1, cli, color='666666'); cel(pen, r, 2, t).alignment = Alignment(wrap_text=True, vertical='top')
        r += 1
pen.column_dimensions['A'].width = 28; pen.column_dimensions['B'].width = 120

wb.save(OUT)
print(OUT, PEC_FIM - 1, 'peças', AMB_FIM - 1, 'linhas por ambiente')
