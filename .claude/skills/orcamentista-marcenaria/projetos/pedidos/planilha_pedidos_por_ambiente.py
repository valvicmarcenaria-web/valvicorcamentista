"""Lista dos pedidos por ambiente: Raquel Franco, Sandra Duarte, Attos Henrique,
Alexandre e Gisele. Fonte: escopos de venda/produção e executivo ajustado."""
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from pathlib import Path

OUT = Path(__file__).with_name('pedidos-por-ambiente.xlsx')
C, A, I, E, O = range(5)

P = []  # (cliente, ambiente, item, especificação, observação)
def add(cl, amb, rows):
    for r in rows:
        P.append((cl, amb, *r, *([''] * (3 - len(r)))))

RQ = 'Raquel Franco'
add(RQ, 'Quarto', [
    ('Escrivaninha', 'MDF Noce Amêndoa Duratex · quatro gavetas · caixa de tomadas embutida · nicho'),
    ('Prateleira', 'MDF Cancún Sudati · sem laca'),
    ('Armário aéreo maior', 'MDF Lume Guararapes · puxador passante'),
    ('Armário aéreo menor · 2 un', 'MDF Lume Guararapes · puxador passante'),
    ('Painel da persiana', 'MDF Lume Guararapes · vão recuado para a persiana', 'Medida do recuo a alinhar com a arquiteta'),
    ('Gaveteiro', 'MDF Cancún Sudati · quatro gavetas · rodízio de silicone com trava'),
    ('Mesa de cabeceira', 'MDF Cancún Sudati · uma gaveta · interruptor com tomada'),
    ('Cabideiro · 4 un', 'MDF Lume Guararapes'),
    ('Cama com cabeceira estofada', 'MDF + estofado', 'Tecido a definir com a cliente'),
    ('Painel de meia parede', 'MDF Cancún Sudati · filete em MDF Sal Rosa Arauco · sem perfil metálico'),
])
add(RQ, 'Banheiro', [
    ('Nicho do banheiro', 'MDF Lume Guararapes', 'Prancha 11 cita MDF Verde/Ultra · confirmar'),
    ('Gabinete do banheiro', 'MDF Lume Guararapes · cinco prateleiras internas', 'Prancha 11 cita MDF Verde/Ultra · confirmar'),
    ('Acabamento do espelho · 2 un', 'MDF Lume Guararapes · puxador passante · toalheiro de mão', 'Prancha 11 cita MDF Verde/Ultra · confirmar'),
])

SD = 'Sandra Duarte'
add(SD, 'Sala de TV', [
    ('Rack de TV', 'MDF Guararapes Metalic Champagne · portas e prateleira em vidro reflecta champagne · tampo em vidro bisotado · LED no tampo · rodízios ocultos'),
    ('Painel de TV', 'MDF Guararapes Metalic Champagne · liso com dois frisos em perfil laqueado · prateleira suspensa em estrutura de metalon'),
])

AT = 'Attos Henrique · Costa Laguna'
add(AT, 'Hall', [('Painel do hall', 'Porta da lavanderia mimetizada no painel · bit de canto · puxador em cava usinada')])
add(AT, 'Jantar', [('Aparador suspenso', 'Portas de giro e gaveta interna · suspenso do piso')])
add(AT, 'Cozinha', [
    ('Painel ripado do corredor', 'Duas portas pivotantes (vestiário e despensa) girando dentro do painel', 'Fechadura e puxador na ripa a alinhar'),
    ('Cristaleira', 'Portas de vidro reflecta, perfil, prateleiras e nicho inferior'),
    ('Armário superior com portas de vidro', 'Sobre a bancada existente · dobradiça black Bigfer · vidro reflecta fumê', 'Altura livre fecha na medição · ponto de LED'),
    ('Coluna de eletrodoméstico', 'De piso a teto · vão de forno e micro-ondas'),
])
add(AT, 'Escritório', [
    ('Painel ripado de fundo', 'Parede inteira do fundo'),
    ('Armário superior, bancada e armário inferior', 'Bancada avança em mesa com apoio metálico · armário inferior com gaveteiro', 'Prioridade: instalado até 10/12/2026'),
])
add(AT, 'Sala de TV', [
    ('Painel ripado com duas portas de manutenção', 'Acesso ao quadro de energia e à hidráulica · portas mimetizadas na ripa', 'Pulsador apenas se necessário'),
    ('Painel liso', 'Recebe a televisão, em continuidade com o ripado'),
    ('Rack de TV suspenso', 'Gavetões sobre corrediça oculta'),
])
add(AT, 'Suíte', [
    ('Parede painelada da TV', 'Painel com as duas portas mimetizadas · puxador em cava usinada', 'Porta abre para a direita · validar largura'),
    ('Painel ripado da cabeceira', 'O ripado sobe atrás da cama'),
])
add(AT, 'Suíte 01', [('Cabeceira estofada', 'Base de MDF, espuma e revestimento', 'Medida fecha na medição')])
add(AT, 'Hóspedes', [('Painel liso · cortesia', 'Mesmo padrão dos painéis da casa', 'Medida fecha na medição')])

AG = 'Alexandre e Gisele'
add(AG, 'Gourmet', [('Armário em L sob a bancada gourmet', 'Gaveteiro, portas de canto, gavetão e báscula sob a cuba · frentes Cafelatte Matt · caixaria e interno Frapê Matt (Arauco) · puxador cava com perfil de alumínio bronze')])
add(AG, 'Lavanderia', [('Armário sob a bancada da lavanderia', 'Portas de giro com prateleira interna · todo em Frapê Matt (Arauco) · puxador cava com perfil de alumínio bronze')])

FORA = [
    (RQ, 'Roupeiro (prancha 10) excluído em contrato · puxador de porcelana é fornecimento da cliente'),
    (SD, '—'),
    (AT, 'Retirados: armário do gourmet, painel liso e cabeceira estofada da suíte, mesas de cabeceira e painel da rouparia · pedra é da marmoraria'),
    (AG, '—'),
]
FONTE = {
    RQ: 'Escopo de venda · contrato e executivo (11 pranchas, out/26)',
    SD: 'Executivo ajustado de 19/11 · rack e painel',
    AT: 'Escopo de venda · contrato de 06/11/2026 · executivo Rev. 03',
    AG: 'Escopo de produção · contrato de 26/11/2026',
}

ARIAL = 'Arial'
OURO = 'B08D57'; CINZA = '6B6B6B'; LINHA = Side(style='thin', color='D9D9D9')
ft = lambda **k: Font(name=ARIAL, **{'size': 10, 'color': '222222', **k})

wb = Workbook()
# ---------- Resumo
r = wb.active; r.title = 'Resumo'
r.sheet_view.showGridLines = False
r['A1'] = 'Pedidos por ambiente'; r['A1'].font = ft(size=16, color='111111')
r['A2'] = 'Raquel Franco · Sandra Duarte · Attos Henrique · Alexandre e Gisele'; r['A2'].font = ft(color=CINZA)
hdr = ['Cliente', 'Ambientes', 'Itens', 'Fonte', 'Fora do pedido']
for j, h in enumerate(hdr, 1):
    c = r.cell(4, j, h); c.font = ft(size=9, color=OURO, bold=True); c.border = Border(bottom=Side(style='thin', color=OURO))
clientes = [RQ, SD, AT, AG]
for k, cl in enumerate(clientes):
    row = 5 + k
    r.cell(row, 1, cl)
    r.cell(row, 2, len({p[A] for p in P if p[C] == cl}))
    r.cell(row, 3, f"=COUNTIF(Itens!$A:$A,A{row})")
    r.cell(row, 4, FONTE[cl]); r.cell(row, 5, dict(FORA)[cl])
    for j in range(1, 6):
        c = r.cell(row, j); c.font = ft(); c.border = Border(bottom=LINHA)
        c.alignment = Alignment(vertical='top', wrap_text=j in (4, 5), horizontal='center' if j in (2, 3) else 'left')
tot = 5 + len(clientes)
r.cell(tot, 1, 'Total'); r.cell(tot, 2, f'=SUM(B5:B{tot-1})'); r.cell(tot, 3, f'=SUM(C5:C{tot-1})')
for j in range(1, 4):
    c = r.cell(tot, j); c.font = ft(bold=True); c.alignment = Alignment(horizontal='center' if j > 1 else 'left')
for col, w in zip('ABCDE', (30, 11, 8, 44, 60)): r.column_dimensions[col].width = w

# ---------- Itens
s = wb.create_sheet('Itens'); s.sheet_view.showGridLines = False
cab = ['Cliente', 'Ambiente', 'Item', 'Especificação', 'Observação']
for j, h in enumerate(cab, 1):
    c = s.cell(1, j, h); c.font = ft(size=9, color=OURO, bold=True)
    c.border = Border(bottom=Side(style='thin', color=OURO))
s.freeze_panes = 'A2'
ant = None
for i, p in enumerate(P, 2):
    novo = (p[C], p[A]) != ant; ant = (p[C], p[A])
    for j, v in enumerate(p, 1):
        c = s.cell(i, j, v)
        c.font = ft(color=CINZA if j in (1, 5) else '222222', bold=(j == 2 and novo))
        c.alignment = Alignment(vertical='top', wrap_text=j in (3, 4, 5))
        c.border = Border(top=Side(style='thin', color='BFBFBF') if novo else None, bottom=LINHA)
for col, w in zip('ABCDE', (28, 14, 34, 62, 38)): s.column_dimensions[col].width = w

# ---------- uma aba por cliente
for cl in clientes:
    nome = {RQ: 'Raquel', SD: 'Sandra', AT: 'Attos', AG: 'Alexandre e Gisele'}[cl]
    w = wb.create_sheet(nome); w.sheet_view.showGridLines = False
    w['A1'] = cl; w['A1'].font = ft(size=14, color='111111')
    w['A2'] = FONTE[cl]; w['A2'].font = ft(color=CINZA)
    row = 4; amb_ant = None
    for p in [p for p in P if p[C] == cl]:
        if p[A] != amb_ant:
            if amb_ant: row += 1
            c = w.cell(row, 1, p[A].upper()); c.font = ft(size=9, color=OURO, bold=True)
            for j in range(1, 4): w.cell(row, j).border = Border(bottom=Side(style='thin', color=OURO))
            row += 1; amb_ant = p[A]
        for j, v in enumerate((p[I], p[E], p[O]), 1):
            c = w.cell(row, j, v); c.font = ft(color=CINZA if j == 3 else '222222')
            c.alignment = Alignment(vertical='top', wrap_text=True); c.border = Border(bottom=LINHA)
        row += 1
    f = dict(FORA)[cl]
    if f != '—':
        row += 1; w.cell(row, 1, 'Fora do pedido').font = ft(size=9, color=OURO, bold=True)
        w.cell(row, 2, f).font = ft(color=CINZA); w.cell(row, 2).alignment = Alignment(wrap_text=True)
    for col, wd in zip('ABC', (36, 66, 40)): w.column_dimensions[col].width = wd

wb.save(OUT)
print(OUT, len(P), 'itens')
