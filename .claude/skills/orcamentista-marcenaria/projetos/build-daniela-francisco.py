# -*- coding: utf-8 -*-
"""CASA DANIELA E FRANCISCO · Quarto das Crianças — proposta em três páginas, linha Häfele  [09/12/2026]

⭐ [Jonathan, 09/12/2026] "monte a proposta, entrega em 120 dias, pagamento com 30% entrada restante em até
  6 vezes sem juros no cartão"
Valores de `casa-daniela-francisco/precos.py` (margem por peça, com os ajustes de 09/12), em real cheio.
Layout: o da Miriam e Marcos (capa escura com o processo, os itens com a ferragem, investimento e condições).
⛔ Nenhum número digitado · sem metragem nem contagem nas descrições dos itens · nada em inglês.
"""
import pathlib, subprocess, os, sys, base64, html, re, io, contextlib, collections

P = pathlib.Path(__file__).resolve().parent
R = P / 'casa-daniela-francisco'
sys.path.insert(0, str(R))
with contextlib.redirect_stdout(io.StringIO()):
    import precos as PR
CSS = (P / 'css-apresentacao.css').read_text(encoding='utf-8')

CLIENTE, ARQ, OBRA, DATA = 'Daniela e Francisco', 'Flávia Freitas Arquitetura', 'Buritis · Belo Horizonte', 'Dezembro de 2026'
PRAZO, VALIDADE, GARANTIA = '120 dias corridos', '7 dias corridos', 10
PARC = 6
PAGTO = [('Entrada, na assinatura do contrato', 0.30), (f'Saldo, em até {PARC} vezes sem juros no cartão', 0.70)]
assert abs(sum(p for _, p in PAGTO) - 1) < 1e-9

br = lambda v: 'R$ ' + f'{v:,.2f}'.replace(',', '@').replace('.', ',').replace('@', '.')
brs = lambda v: f'{v:,.0f}'.replace(',', '.')
E = lambda t: html.escape(str(t))
IMG = {'corredica': 'data:image/jpeg;base64,' + base64.b64encode(
    (P / 'img-ellen-corradi' / 'fer-corredica-oculta.jpg').read_bytes()).decode()}

# ── os valores: o preço de cada peça já sai do precos.py (margem por peça) ──
A = PR.ambientes()
COD = {'Armário em Bege Papiro': 'C01', 'Painel em Rosa': 'C02', 'Armário em Cinza Puro': 'F01',
       'Escrivaninha': 'F02', 'Painel de parede em Savana': 'F03', 'Painel de prateleiras': 'F04'}
VAL = collections.OrderedDict()
for a, d in A.items():
    for i, v in d['itens']:
        VAL[next(c for k, c in COD.items() if i['movel'].startswith(k))] = round(v['preco'])
TOTAL = sum(VAL.values())
assert abs(TOTAL - sum(d['preco'] for d in A.values())) <= 3, TOTAL

ITENS = [
 ('C01', 'Quarto Cecília', 'O roupeiro',
  'Em MDF Bege Papiro por dentro e por fora, com maleiros, cabideiros, prateleiras, gavetas e coluna de nichos '
  'aberta. Portas de correr em vidro incolor com esquadria de alumínio bronze e LED embutido.',
  'Bege Papiro Duratex · vidro incolor'),
 ('C02', 'Quarto Cecília', 'O painel da cama',
  'MDF Rosa Milkshake com os cantos de cima arredondados, fixado na parede, e a fita de LED embutida '
  'indicada no projeto luminotécnico.', 'Rosa Milkshake Guararapes'),
 ('F01', 'Quarto Fábio', 'O roupeiro',
  'Em MDF Cinza Puro, com maleiros, cabideiros, prateleiras e gavetas. Portas de correr em vidro fumê '
  'com perfil preto e LED embutido.', 'Cinza Puro · vidro fumê'),
 ('F02', 'Quarto Fábio', 'A escrivaninha com armário',
  'Tampo engrossado com pontas e pés arredondados e organizador no fundo; armário de duas portas em cima, '
  'painel azul atrás da TV e coluna de nichos coloridos.',
  'Savana Dual Syncro · laca Sayerlack'),
 ('F03', 'Quarto Fábio', 'O painel com a porta de correr',
  'Painel em Savana revestindo a parede, com a porta de correr do quarto no mesmo acabamento.', 'Savana Dual Syncro'),
 ('F04', 'Quarto Fábio', 'O painel de montar',
  'MDF usinado e laqueado com pinos em relevo, subindo pela parede e seguindo pelo teto como cortineiro com LED, '
  'e as prateleiras coloridas de encaixar.', 'Laca Sayerlack · cinco cores'),
]
assert [i[0] for i in ITENS] == list(VAL), list(VAL)

S, N = [], [0]
def folha(corpo, dark=False, rodape=True):
    N[0] += 1
    f = (f'<div class="foot"><span>Valvic&nbsp;·&nbsp;{E(CLIENTE)}</span><span>{N[0]:02d} / 03</span></div>'
         if rodape else '')
    S.append(f'<div class="slide{" dark" if dark else ""}">{corpo}{f}</div>')

# ── 01 · capa e os processos da empresa ─────────────────────────────────
ETAPAS = [
 ('Medição técnica', 'Nossa equipe mede a obra pronta para receber a marcenaria, parede por parede.'),
 ('Projeto executivo', 'Detalhamos cada móvel — estrutura, ferragem, folgas — sobre o projeto da arquitetura.'),
 ('Aprovação', 'Vocês e a arquiteta aprovam o executivo antes de qualquer corte.'),
 ('Produção na fábrica', 'Corte, usinagem e fita de borda em máquinas industriais, na nossa fábrica.'),
 ('Montagem e conferência', 'Cada módulo é montado e regulado aqui antes de ser embalado.'),
 ('Instalação e entrega', 'Equipe própria instala, regula e entrega com o termo de garantia assinado.'),
]
et = ''.join(f'<div class="et"><div class="n">{i:02d}</div><div><b>{E(t)}</b><span>{E(d)}</span></div></div>'
             for i, (t, d) in enumerate(ETAPAS, 1))
folha(f'''<div class="p1">
 <div class="p1-l">
  <div class="cv-brand">Valvic Marcenaria</div>
  <div class="p1-nome">Daniela<br>e Francisco</div>
  <div class="p1-s">A marcenaria do quarto da Cecília e do quarto do Fábio.</div>
  <p class="p1-t">Dois roupeiros com portas de vidro, o painel rosa da Cecília, a escrivaninha e o painel de montar
   colorido do Fábio, no projeto da <b>{E(ARQ)}</b>. Uma só empresa responde por tudo o que está nestas folhas,
   da medição à instalação.</p>
  <div class="p1-meta">
   <div><div class="k">Projeto</div><div class="v">{E(ARQ)}</div></div>
   <div><div class="k">Obra</div><div class="v">{E(OBRA)}</div></div>
   <div><div class="k">Ferragem</div><div class="v">Häfele</div></div>
   <div><div class="k">Data</div><div class="v">{E(DATA)}</div></div>
  </div>
 </div>
 <div class="p1-r">
  <div class="eyebrow" style="color:var(--gold)">Como trabalhamos</div><div class="rule"></div>
  <h2 class="h2" style="margin:0 0 2mm;font-size:23pt">Do projeto à casa pronta,<br>um só responsável.</h2>
  <p class="p1-rt">Fábrica e equipe próprias. Nenhuma etapa muda de dono — e é por isso que podemos responder
   pela marcenaria por dez anos.</p>
  <div class="ets">{et}</div>
  <div class="p1-nt"><span><b>02</b> · Os itens contemplados, a ferragem e a garantia</span>
   <span><b>03</b> · Investimento, prazo e pagamento</span></div>
 </div>
</div>''', dark=True, rodape=False)

# ── 02 · os itens contemplados, as definições e a ferragem ──────────────
it = ''.join(f'''<div class="mv4"><div class="cod">{c}</div><div>
   <div class="k">{E(a)}</div><div class="t">{E(t)}</div><p>{E(d)}</p><div class="ac">{E(ac)}</div></div></div>'''
             for c, a, t, d, ac in ITENS)
DEF = [
 ('Portas de vidro', 'Cecília: <b>incolor, esquadria bronze</b>, sem cobrir os nichos. Fábio: <b>fumê, perfil preto</b>.'),
 ('Pintura', '<b>Laca Sayerlack</b> nas cores do projeto, sobre MDF.'),
 ('Pinos em relevo', 'Feitos no próprio MDF, <b>usinados e laqueados</b>.'),
 ('Curvas', 'Na escrivaninha, <b>MDF curvado</b> em camadas.'),
 ('Iluminação', '<b>LED embutido com fonte</b>. Dos spots da escrivaninha, só a furação.'),
 ('Fora do escopo', 'As <b>borboletas</b> decorativas do painel da Cecília.'),
]
defs = ''.join(f'<li><span>{E(k)}</span><p>{d}</p></li>' for k, d in DEF)
folha(f'''<div class="pad p2">
 <div class="eyebrow">Os itens contemplados</div><div class="rule"></div>
 <h1 class="h1" style="margin:0 0 4mm">Dois quartos, seis peças.</h1>
 <div class="p2g">
  <div>
   <div class="mvs">{it}</div>
   <div class="dfs"><div class="dk">Definições consideradas nesta proposta</div>
    <div class="ds">Pontos combinados na leitura do projeto; todos estão nos valores.</div>
    <ul>{defs}</ul></div>
  </div>
  <div class="het">
   <div class="hf"><img src="{IMG['corredica']}" alt=""></div>
   <div class="hk">A ferragem · linha Häfele</div>
   <div class="ht">Ferragem alemã, com amortecimento em toda porta e gaveta.</div>
   <p>Corrediças <b>ocultas</b>, que correm por baixo da gaveta e fecham amortecidas, e dobradiças com
    amortecimento e regulagem nos três sentidos: a porta se realinha na obra ou anos depois.</p>
   <div class="hs"><div class="sl"><b>{GARANTIA}</b><span>anos</span></div>
    <div><div class="hk">Garantia Valvic</div><div class="hx">Dez anos sobre a marcenaria e a ferragem.
     Instalação e regulagem, dois anos. Termo assinado na entrega.</div></div></div>
   <div class="gc">
    <div><b>Como se aciona</b><span>Chamado direto com a fábrica, retorno em 24 horas e visita em até três dias
     úteis, sem custo no prazo de garantia.</span></div>
    <div><b>O que fica de fora</b><span>Desgaste de uso, dano por umidade ou infiltração da obra e alteração feita
     por terceiro depois da entrega.</span></div>
   </div>
  </div>
 </div>
</div>''')

# ── 03 · investimento e condições ───────────────────────────────────────
rows = ''.join(f'<tr><td class="l"><span class="cd2">{c}</span> {E(t)}<div class="sub">{E(a)}</div></td>'
               f'<td class="hi">{brs(VAL[c])}</td></tr>' for c, a, t, _d, _ac in ITENS)
PARCELA = TOTAL * PAGTO[1][1] / PARC
pay = ''.join(f'<tr><td>{E(r)}</td><td class="d">{p*100:.0f}%</td><td class="d">{br(TOTAL * p)}</td></tr>'
              for r, p in PAGTO)
folha(f'''<div class="pad p3">
 <div class="eyebrow">Investimento e condições</div><div class="rule"></div>
 <h1 class="h1" style="margin:0 0 4mm">Os dois quartos, na linha Häfele.</h1>
 <div class="p3g">
  <div>
   <table class="inv inv3"><tr><th class="l">Item</th><th class="hi">Häfele</th></tr>{rows}
    <tr class="tot3"><td class="l">O projeto completo</td><td class="hi">{brs(TOTAL)}</td></tr></table>
   <div class="fora"><div class="eyebrow" style="margin-bottom:2mm">Não estão nesta proposta</div>
    Obra civil e drywall, preparo e pintura das paredes, forro, pontos elétricos, spots e lâmpadas, as borboletas
    decorativas, cortinas, mobiliário solto e qualquer item não descrito na página 2.</div>
  </div>
  <div class="cx">
   <div class="tot"><div class="k">O projeto completo</div><div class="v">{br(TOTAL)}</div>
    <div class="sp"></div><table class="pg">{pay}</table>
    <div class="ob">Entrada por transferência ou PIX. Saldo no cartão de crédito em {PARC} parcelas de {br(PARCELA)}, sem juros.</div></div>
   <div class="cd">
    <div><div class="k">Prazo de entrega</div><div class="v">{E(PRAZO)}</div><div class="s">Contados a partir da medição técnica no local.</div></div>
    <div><div class="k">Validade</div><div class="v">{E(VALIDADE)}</div><div class="s">A partir desta data.</div></div>
    <div><div class="k">Garantia</div><div class="v">{GARANTIA} anos</div><div class="s">Marcenaria e ferragem Häfele. Instalação, dois anos.</div></div>
    <div><div class="k">Incluso</div><div class="v">Do projeto à instalação</div><div class="s">Medição, executivo, material, ferragem, vidros, pintura, LED, transporte, montagem e instalação.</div></div>
   </div>
  </div>
 </div>
 <div class="sig"><div class="ln">{E(CLIENTE)}</div><div class="ln">Valvic Marcenaria · Vargas Decor LTDA</div></div>
</div>''')

EXTRA = '''
:root{--paper:#FCFAF5}
.slide{background:var(--paper)}
.slide.dark{background:var(--deep)}
.p1{display:grid;grid-template-columns:128mm 1fr;height:100%}
.p1-l{padding:16mm 12mm 13mm 16mm;display:flex;flex-direction:column;color:#F6F1E7;border-right:1px solid rgba(226,201,142,.18)}
.p1-nome{font-family:'Cormorant Garamond',Georgia,serif;font-size:44pt;line-height:1;margin-top:12mm}
.p1-s{color:var(--gold-lt);font-size:9pt;letter-spacing:.06em;margin-top:4mm}
.p1-t{font-size:9pt;line-height:1.65;color:#D9D2C4;margin-top:9mm}
.p1-t b{color:#F6F1E7}
.p1-meta{display:grid;grid-template-columns:1fr 1fr;gap:3mm 6mm;margin-top:auto;padding-top:4mm;border-top:1px solid rgba(255,255,255,.14)}
.p1-meta .k{font-size:6.2pt;letter-spacing:.24em;text-transform:uppercase;color:var(--gold-lt)}
.p1-meta .v{font-size:8.4pt;margin-top:.6mm}
.p1-r{padding:16mm 16mm 13mm 13mm;color:#F6F1E7;display:flex;flex-direction:column}
.p1-r .h2{color:#F6F1E7}
.p1-rt{font-size:8.6pt;line-height:1.55;color:#BDB5A6;margin:0 0 5mm}
.ets{display:grid;grid-template-columns:1fr 1fr;gap:5.5mm 7mm;margin-top:6mm}
.p1-nt{margin-top:auto;padding-top:4mm;border-top:1px solid rgba(255,255,255,.14);display:flex;gap:8mm;font-size:7.6pt;color:#BDB5A6}
.p1-nt b{color:var(--gold-lt);font-weight:600;letter-spacing:.06em}
.et{display:flex;gap:3mm;border-top:1px solid rgba(226,201,142,.3);padding-top:2.6mm}
.et .n{font-family:'Cormorant Garamond',Georgia,serif;font-size:20pt;line-height:.9;color:var(--gold-lt);flex:none;width:9mm;
  font-variant-numeric:lining-nums}
.et b{display:block;font-size:8.6pt;color:#F6F1E7}
.et span{font-size:7.6pt;color:#BDB5A6;line-height:1.45}
.p2,.p3{padding-bottom:18mm}
.p2g{display:grid;grid-template-columns:2.1fr 1fr;gap:7mm;flex:1;min-height:0}
.mvs{display:grid;grid-template-columns:1fr 1fr 1fr;gap:3.6mm 5mm}
.mv4{display:flex;gap:3mm;border-top:2px solid var(--gold);padding-top:2.4mm}
.mv4 .cod{font-family:'Cormorant Garamond',Georgia,serif;font-size:13pt;color:var(--gold);line-height:1;flex:none;width:9mm;
  font-variant-numeric:lining-nums}
.mv4 .k{font-size:6.2pt;letter-spacing:.24em;text-transform:uppercase;color:var(--gold);font-weight:700}
.mv4 .t{font-family:'Cormorant Garamond',Georgia,serif;font-size:13.5pt;line-height:1.1;margin-top:.6mm}
.mv4 p{font-size:7.2pt;color:var(--soft);line-height:1.4;margin-top:1mm}
.mv4 .ac{font-size:6.6pt;letter-spacing:.12em;text-transform:uppercase;color:var(--mut);margin-top:1.2mm}
.dfs{margin-top:4mm;border:1.4px solid var(--gold);border-radius:4px;background:rgba(201,169,106,.07);padding:3.6mm 4.4mm}
.dfs .dk{font-size:6.8pt;letter-spacing:.24em;text-transform:uppercase;color:var(--gold);font-weight:700}
.dfs .ds{font-size:7.4pt;color:var(--soft);margin-top:.8mm}
.dfs ul{list-style:none;margin:2mm 0 0;padding:0;display:grid;grid-template-columns:1fr 1fr;column-gap:6mm}
.dfs li{display:grid;grid-template-columns:19mm 1fr;gap:2mm;padding:1.2mm 0;border-top:1px solid var(--hair)}
.dfs li span{font-size:7.4pt;font-weight:700;color:var(--ink)}
.dfs li p{font-size:7.6pt;line-height:1.4;color:var(--soft);margin:0}
.dfs li p b{color:var(--ink)}
.het{background:var(--deep);color:#F6F1E7;border-radius:4px;padding:5mm;display:flex;flex-direction:column}
.het .hf{height:30mm;background:#fff;border-radius:2px;overflow:hidden}
.het .hf img{width:100%;height:100%;object-fit:contain;display:block}
.het .hk{font-size:6.4pt;letter-spacing:.24em;text-transform:uppercase;color:var(--gold-lt);font-weight:600;margin-top:3.6mm}
.het .ht{font-family:'Cormorant Garamond',Georgia,serif;font-size:15pt;line-height:1.15;margin-top:1mm}
.het p{font-size:7.8pt;line-height:1.5;color:#D9D2C4;margin-top:1.6mm}
.het p b{color:#F6F1E7}
.het .hs{display:flex;gap:4mm;align-items:center;margin-top:3.4mm;padding-top:3.4mm;border-top:1px solid rgba(226,201,142,.3)}
.het .sl{width:20mm;height:20mm;border-radius:50%;border:1.4px solid var(--gold-lt);display:flex;flex-direction:column;
  align-items:center;justify-content:center;flex:none}
.het .sl b{font-family:'Cormorant Garamond',Georgia,serif;font-size:25pt;line-height:.9;color:var(--gold-lt);font-weight:600;
  font-variant-numeric:lining-nums}
.het .sl span{font-size:5.8pt;letter-spacing:.24em;text-transform:uppercase}
.het .hs .hk{margin-top:0}
.het .hx{font-size:7.4pt;color:#D9D2C4;line-height:1.45;margin-top:.8mm}
.het .gc{display:grid;gap:2.4mm;margin-top:auto;padding-top:3mm}
.het .gc b{display:block;font-size:7.2pt;color:var(--gold-lt);letter-spacing:.06em}
.het .gc span{font-size:7.2pt;color:#BDB5A6;line-height:1.45}
.p3g{display:grid;grid-template-columns:1.2fr 1fr;gap:9mm;flex:1;min-height:0}
.inv3 td,.inv3 th{padding-top:2.4mm !important;padding-bottom:2.4mm !important;font-size:10pt}
.inv3 td .sub{font-size:7.2pt;color:var(--mut);font-weight:400;margin-top:.5mm;letter-spacing:.08em;text-transform:uppercase}
.inv3 .cd2{font-family:'Cormorant Garamond',Georgia,serif;color:var(--gold);font-size:11pt;margin-right:1.5mm;font-variant-numeric:lining-nums}
.inv3 tr.tot3 td{border-top:1.4px solid var(--ink);font-weight:700;font-size:11pt}
.fora{margin-top:6mm;font-size:7.8pt;color:var(--soft);line-height:1.5}
.cx{display:flex;flex-direction:column;gap:5mm}
.tot{background:var(--deep);color:#F6F1E7;border-radius:4px;padding:5mm 6mm}
.tot .k{font-size:6.4pt;letter-spacing:.24em;text-transform:uppercase;color:var(--gold-lt);font-weight:600}
.tot .v{font-family:'Cormorant Garamond',Georgia,serif;font-size:30pt;line-height:1.05;margin-top:1mm;font-variant-numeric:lining-nums}
.tot .sp{height:1px;background:rgba(226,201,142,.35);margin:3.6mm 0}
.tot .pg{width:100%;border-collapse:collapse;font-size:8.4pt}
.tot .pg td{padding:1.6mm 0;border-bottom:1px solid rgba(255,255,255,.1)}
.tot .pg td.d{text-align:right;color:var(--gold-lt);white-space:nowrap;padding-left:3mm}
.tot .ob{font-size:6.8pt;color:#BDB5A6;margin-top:2mm}
.cd{display:grid;grid-template-columns:1fr 1fr;gap:3.6mm 6mm}
.cd .k{font-size:6.4pt;letter-spacing:.22em;text-transform:uppercase;color:var(--gold);font-weight:700}
.cd .v{font-family:'Cormorant Garamond',Georgia,serif;font-size:14pt;margin-top:.6mm;font-variant-numeric:lining-nums}
.cd .s{font-size:7.2pt;color:var(--soft);line-height:1.4;margin-top:.4mm}
.sig{display:grid;grid-template-columns:1fr 1fr;gap:14mm;margin-top:6mm}
.sig .ln{border-top:1px solid var(--ink);padding-top:1.6mm;font-size:7.4pt;color:var(--soft)}
'''
HTML = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
        f'<title>Proposta · {E(CLIENTE)}</title>'
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600&'
        'family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700&display=swap">'
        f'<style>{CSS}{EXTRA}</style></head><body>' + ''.join(S) + '</body></html>')

_t = re.sub(r'<[^>]+>', ' ', re.sub(r'data:image/[a-z]+;base64,[A-Za-z0-9+/=]+', '', ''.join(S)))
assert 'R$' not in ''.join(S[:2]), '⛔ preço antes da folha de valor'
assert not [c for c in '⭐⛔⚠' if c in _t]
for _p in ('desconto', 'margem', 'comissão', 'blum', 'hettich', 'sensys', 'jessica', 'dayane', 'odiney',
           'paulo', 'edilene', 'lado arq', 'ellen', 'miriam', 'marcos', 'distinto'):
    assert _p not in _t.lower(), _p
_it = re.sub(r'<[^>]+>', ' ', ''.join(S[1]))
_it = _it[:_it.index('Definições consideradas')]
assert not re.search(r'\d+\s*(cm|mm|m²|m\b)', _it), '⛔ medida na descrição dos itens'
OUT = R / 'proposta-daniela-francisco.html'
OUT.write_text(HTML, encoding='utf-8')
PDF = R / 'proposta-daniela-francisco.pdf'
subprocess.run(['node', str(P / 'render-pdf.js'), str(OUT), str(PDF)], check=True,
               env=dict(os.environ, NODE_PATH='/opt/node22/lib/node_modules'))
npg = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', str(PDF)], capture_output=True, text=True).stdout).group(1))
assert npg == 3, f'⛔ 3 páginas: saiu com {npg}'
print(f'{PDF.name} · {npg} folhas · {br(TOTAL)} · ' + ' · '.join(f'{r} {br(TOTAL * p)}' for r, p in PAGTO) + f' · parcela {br(PARCELA)}')
print(dict(VAL))
