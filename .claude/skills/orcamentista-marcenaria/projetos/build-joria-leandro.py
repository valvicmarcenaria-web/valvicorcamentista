# -*- coding: utf-8 -*-
"""CASA JÓRIA E LEANDRO — caderno de proposta, linhas Häfele e Blum  [09/12/2026]

⭐ [Jonathan, 09/12/2026] "pode reduzir a MC para 30% · sala integrada: unifique os itens 1 a 5 · cozinha: 8 e 9,
  10 a 13, 14 a 17 · gourmet: unifique todos e mantenha a MC de 35% · lavanderia: unifique todos · escritório:
  unifique 33 a 36, mantenha a MC de 35% · quarto Júlia: 39 a 44 · quarto Laís: 46 e 47 · quarto casal: 52 e 53,
  58 e 59, 60 e 61 · deixar claro na proposta que painel frisado é diferente de painel ripado · proposta completa
  no estilo da proposta do Michell · versão Häfele e Blum · entrega em 120 dias · pagamento em 5 vezes: entrada de
  20% mais 4 de 20% (60/90/120/150)"
Estilo do caderno do ICA (Jéssica e Michell), na versão autocontida do U7T06: capa, abertura, empresa, doze etapas,
ambientes com render e sem preço, frisado × ripado, a escolha, a ferragem, a garantia, investimento item a item,
as duas linhas com o pagamento, condições e encerramento. Valores: `casa-joria-leandro/precos.py`, por item, nas
duas linhas (Häfele: corrediça a R$ 150; Blum: R$ 300), somados nos grupos pedidos e arredondados em real cheio.
Renders: as perspectivas do próprio caderno da arquiteta (folhas 33 a 38).
⛔ Sem metragem e sem contagem nas descrições · nenhum número digitado · nada em inglês.
"""
import pathlib, subprocess, os, sys, base64, html, re, io, contextlib

P = pathlib.Path(__file__).resolve().parent
R = P / 'casa-joria-leandro'
sys.path.insert(0, str(R)); sys.path.insert(0, str(P))
with contextlib.redirect_stdout(io.StringIO()):
    import precos as PR
CSS = (P / 'css-apresentacao.css').read_text(encoding='utf-8')
src = (P / 'build-gustavo-caderno.py').read_text(encoding='utf-8')
src_ellen = (P / 'build-ellen-corradi.py').read_text(encoding='utf-8')

CLIENTE = 'Jória e Leandro'
ARQ = 'Gabriela Viana'
OBRA = 'Apartamento 201 · Cidade Nova, Belo Horizonte'
DATA = 'Dezembro de 2026'
PRAZO, VALIDADE = '120 dias corridos', '7 dias corridos'
LIN = ('Häfele', 'Blum')
GAR = PR.GARANTIA
CHAMADA = {'Häfele': 'Ferragem Häfele', 'Blum': 'Ferragem Blum'}
PARC = [('Entrada, na assinatura do contrato', 0.20), ('Aos 60 dias', 0.20), ('Aos 90 dias', 0.20),
        ('Aos 120 dias', 0.20), ('Aos 150 dias', 0.20)]
assert abs(sum(p for _, p in PARC) - 1) < 1e-9

br = lambda v: 'R$ ' + f'{v:,.2f}'.replace(',', '@').replace('.', ',').replace('@', '.')
brs = lambda v: f'{v:,.0f}'.replace(',', '.')
E = lambda t: html.escape(str(t))
def b64(p): return 'data:image/jpeg;base64,' + base64.b64encode(p.read_bytes()).decode()
IMG = {p.stem: b64(p) for p in (R / 'img').glob('*.jpg')}
IMG['fer-corredica-oculta'] = b64(P / 'img-ellen-corradi' / 'fer-corredica-oculta.jpg')

# ── os valores: preço de cada item nas duas linhas, somado nos grupos pedidos ──
ITEM = {}
for l in LIN:
    PR.usar(l)
    for a, d in PR.ambientes().items():
        for i, v in d['itens']:
            ITEM.setdefault(v['n'], {})[l] = v['preco']
assert sorted(ITEM) == list(range(1, 64))

# (ambiente, rótulo da linha da tabela, itens do levantamento)
G = lambda *n: list(n)
R_ = lambda a, b: list(range(a, b + 1))
GRUPOS = [
 ('Sala integrada', 'Painéis da TV, frisado e com espelho, rack e aparador', R_(1, 5)),
 ('Sala integrada', 'Espelho lapidado na parede', G(6)),
 ('Sala integrada', 'Cristaleira em reflecta bronze, com vidro e luz', G(7)),
 ('Cozinha', 'Aéreos do cooktop e da pia, com básculas e luz', R_(8, 9)),
 ('Cozinha', 'Inferiores da bancada, canto e armário sob a ilha', R_(10, 13)),
 ('Cozinha', 'Torre quente, armário sobre a geladeira e armários altos', R_(14, 17)),
 ('Área gourmet', 'Armários da bancada, painéis com prateleiras e luz, ripado sobre a ilha', R_(18, 22)),
 ('Lavanderia', 'Armários das bancadas, aéreo e armário alto', R_(23, 26)),
 ('Demi suíte', 'Armário com portas de espelho e luz', G(27)),
 ('Banho suíte 1', 'Armário com portas de espelho, nichos e luz', G(28)),
 ('Banho suíte 1', 'Painel ripado sobre o armário', G(29)),
 ('Banho suíte 2', 'Armário com portas de espelho, nichos e luz', G(30)),
 ('Banho suíte 2', 'Painel ripado sobre o armário', G(31)),
 ('Despensa', 'Prateleiras com suporte invisível', G(32)),
 ('Escritório', 'Painel, mesa suspensa, gaveteiro e aéreo com nichos', R_(33, 36)),
 ('Escritório', 'Guarda-roupa', G(37)),
 ('Quarto Júlia', 'Painel com a cabeceira estofada', G(38)),
 ('Quarto Júlia', 'Painel frisado, espelho, mesa, aéreo e a torre com nichos', R_(39, 44)),
 ('Quarto Júlia', 'Guarda-roupa de canto, com portas de espelho', G(45)),
 ('Quarto Laís', 'Penteadeira suspensa e o aéreo com nichos', R_(46, 47)),
 ('Quarto Laís', 'Cabeceira estofada', G(48)),
 ('Quarto Laís', 'Guarda-roupa de canto, com portas de espelho', G(49)),
 ('Quarto Laís', 'Mesa de cabeceira', G(50)),
 ('Quarto Laís', 'Prateleiras suspensas com luz', G(51)),
 ('Quarto casal', 'Rack e armário alto', R_(52, 53)),
 ('Quarto casal', 'Espelho lapidado na parede', G(54)),
 ('Quarto casal', 'Painel ripado', G(55)),
 ('Quarto casal', 'Painel frisado da cabeceira', G(56)),
 ('Quarto casal', 'Cabeceira estofada', G(57)),
 ('Quarto casal', 'Mesas de cabeceira', R_(58, 59)),
 ('Quarto casal', 'Guarda-roupa de correr e a coluna de nichos com luz', R_(60, 61)),
 ('Quarto casal', 'Espelho com luz e penteadeira suspensa', G(62)),
 ('Quarto casal', 'Guarda-roupa de portas de giro', G(63)),
]
_todos = sorted(n for *_x, ns in GRUPOS for n in ns)
assert _todos == list(range(1, 64)), '⛔ item fora dos grupos ou repetido'
VAL = {l: [round(sum(ITEM[n][l] for n in ns)) for *_x, ns in GRUPOS] for l in LIN}
TOT = {l: sum(VAL[l]) for l in LIN}
for l in LIN:
    assert abs(TOT[l] - sum(ITEM[n][l] for n in ITEM)) <= len(GRUPOS), (l, TOT[l])
assert TOT['Häfele'] < TOT['Blum']
AMBS = list(dict.fromkeys(g[0] for g in GRUPOS))
SUB = {l: {a: sum(v for g, v in zip(GRUPOS, VAL[l]) if g[0] == a) for a in AMBS} for l in LIN}
S, N = [], [0]
def folha(corpo, dark=False, rodape=True, foot_r=False, cls=''):
    N[0] += 1
    f = (f'<div class="foot{" r" if foot_r else ""}"><span>Valvic&nbsp;·&nbsp;{E(CLIENTE)}</span>'
         f'<span>{N[0]:02d}</span></div>') if rodape else ''
    S.append(f'<div class="slide{" dark" if dark else ""}{" " + cls if cls else ""}">{corpo}{f}</div>')

def mv(itens):
    return ''.join(f'''<div class="mv"><span class="b"></span><span>
      <span class="t">{E(t)}</span> <span class="d">{d}</span></span></div>''' for t, d in itens)

# ── 01 · capa ───────────────────────────────────────────────────────────
folha(f'''<div class="cv">
 <div class="cv-l" style="padding-bottom:22mm">
  <div class="cv-brand">Valvic Marcenaria</div>
  <div class="cv-nome">Jória<br>e Leandro</div>
  <div class="cv-s">A marcenaria do apartamento inteiro,<br>da sala aos quartos.</div>
  <div class="cv-meta">
   <div><div class="k">Projeto</div><div class="v">{E(ARQ)}</div></div>
   <div><div class="k">Obra</div><div class="v">{E(OBRA)}</div></div>
   <div><div class="k">Linhas</div><div class="v">Häfele · Blum</div></div>
   <div><div class="k">Data</div><div class="v">{E(DATA)}</div></div>
  </div>
 </div>
 <div class="cv-r"><img src="{IMG['sala']}" alt="" style="object-position:40% 50%"></div>
</div>
<div class="foot" style="right:auto;width:92mm;border-top-color:rgba(255,255,255,.13)">
 <span>Proposta de marcenaria</span><span>Valvic · Vargas Decor</span></div>''', dark=True, rodape=False)

# ── 02 · abertura ───────────────────────────────────────────────────────
folha(f'''<div class="ambw">
 <div class="band duo3" style="height:96mm"><img src="{IMG['jantar']}" alt="">
   <img src="{IMG['gourmet']}" alt=""><img src="{IMG['casal']}" alt="">
   <div class="tag">O apartamento</div></div>
 <div class="low" style="grid-template-columns:1fr;padding:11mm 18mm 12mm">
  <div><div class="eyebrow">O que este apartamento pede</div><div class="rule"></div>
   <h1 class="h1" style="margin:0 0 5mm">Um apartamento inteiro. Uma só mão, do corte à montagem.</h1>
   <p class="lead" style="max-width:none;font-size:10.4pt">No projeto de <b>{E(ARQ)}</b>: o Arenas claro nos
    guarda-roupas e na cozinha, o Gianduia nos painéis e nos armários de destaque, a Lâmina Dourada na área
    gourmet e no fundo dos nichos, o Sal Rosa no quarto da Laís, painéis frisados e ripados, espelhos, cabeceiras
    estofadas e luz embutida. Da sala à lavanderia e aos quartos, <b>uma só empresa responde por tudo o que está
    nestas folhas</b>, da medição à instalação. <em>Um contrato, uma data, um nome para chamar.</em></p></div>
 </div></div>''')

# ── 03 · a empresa e a infraestrutura ───────────────────────────────────
PIL = [
 ('01', 'O projeto pede mais que marcenaria.',
  'Vidro reflecta, espelhos, as cabeceiras estofadas, o sistema de correr e a luz embutida. '
  'Tudo isso entra no nosso escopo, no mesmo contrato e na mesma data. <b>Vocês não contratam mais '
  'ninguém</b> para a marcenaria e para o que faz parte dela. O que fica fora vem nomeado.'),
 ('02', 'A peça sai daqui conferida.',
  'Detalhamento, programação, usinagem, montagem e conferência acontecem dentro da nossa '
  'fábrica. Cada módulo é montado aqui antes de ser embalado: porta regulada, gaveta corrida, '
  'báscula ajustada. A conferência é <b>etapa do processo</b>, não boa vontade no fim.'),
 ('03', 'Uma arquiteta responsável pelo projeto.',
  'Do orçamento aprovado à entrega, o projeto tem uma arquiteta nossa como responsável. É ela '
  'quem lê o executivo prancha por prancha, está na medição e segue as peças pela fábrica. Ela '
  f'conversa com a {E(ARQ)} na mesma linguagem técnica. <b>Vocês explicam o projeto '
  'uma vez, a uma pessoa.</b>'),
 ('04', 'O executivo de marcenaria é nosso.',
  'Antes de cortar, a Valvic desenha. O projeto de interiores diz o que o ambiente precisa ser; '
  'o nosso executivo diz como cada móvel se constrói — estrutura, ferragem, sentido de abertura, '
  'folga das portas. É nele que a divergência aparece <em>no papel, antes de virar '
  'retrabalho</em>.'),
]
pil = '\n'.join(f'''<div class="c"><div class="n">{n}</div><div class="t">{E(t)}</div>
  <div class="d">{d}</div></div>''' for n, t, d in PIL)
folha(f'''<div class="pad">
 <div class="eyebrow">A empresa e a infraestrutura</div><div class="rule"></div>
 <h1 class="h1" style="margin:0 0 4mm">A Valvic articula todas as soluções do projeto.</h1>
 <p class="lead" style="max-width:215mm">Um apartamento raramente se perde na marcenaria. Ela se
  perde na costura entre os ofícios, quando cada um chega com contrato, prazo e medida
  próprios. Aqui não há essa costura para fazer: tudo o que esta proposta reúne entra no mesmo
  escopo, no mesmo contrato e na mesma data.</p>
 <div class="fr" style="margin-top:6mm;flex:1;min-height:0">{pil}</div>
 <div class="box" style="margin-top:5mm"><p style="font-size:9.4pt;color:var(--ink)">
   Na próxima folha, o caminho que o projeto percorre — etapa por etapa, até o dia em que a
   casa está em uso.</p></div>
</div>''')

# ── 04 · as doze etapas (as mesmas do caderno de referência) ────────────
BLOCOS = eval(re.search(r'^BLOCOS = (\[.*?\n\])', src, re.S | re.M).group(1))
assert sum(len(b[2]) for b in BLOCOS) == 12
_n = [0]
def etapa(k, t, l, e):
    _n[0] += 1
    return f'''<div class="pe"><div class="pe-n">{_n[0]:02d}</div><div class="pe-k">{E(k)}</div>
      <div class="pe-t">{E(t)}</div><div class="pe-l">{E(l)}</div><div class="pe-e">{E(e)}</div></div>'''
cols = '\n'.join(f'''<div class="pb"><div class="pb-h">{E(nm)}</div><div class="pb-s">{E(sub)}</div>
  {''.join(etapa(*e) for e in ets)}</div>''' for nm, sub, ets in BLOCOS)
folha(f'''<div class="pad" style="padding:13mm 15mm 20mm">
 <div class="eyebrow">O caminho do seu projeto</div><div class="rule"></div>
 <div style="display:flex;align-items:baseline;gap:9mm;margin-bottom:5mm">
  <h1 class="h1" style="margin:0">Doze etapas,<br>um só responsável</h1>
  <p class="lead" style="margin:0;max-width:112mm">Da sua decisão até a casa pronta são doze
    etapas — e nenhuma delas muda de dono.</p></div>
 <div class="rail"></div><div class="proc">{cols}</div>
</div>''')

# ── as folhas de ambiente, SEM preço, dois por folha ────────────────────
AMB = [
 ('A sala integrada.', 'sala', 'Sala integrada',
  'MDF Gianduia Puro, Duratex · Arenas, Eucatex · espelho lapidado · reflecta bronze · luz embutida',
  [('Parede da TV', 'Painel liso em Gianduia com luz embutida acima e abaixo, o painel com espelho e o painel frisado.'),
   ('Rack e aparador', 'Em Arenas, com portas e gavetas de puxador cava chanfrado e a base recuada.'),
   ('Espelho', 'Espelho lapidado colado na parede, com os recortes para os pontos elétricos.'),
   ('Cristaleira', 'Em Gianduia, portas em reflecta bronze, prateleiras de vidro e luz nas laterais.')]),
 ('A cozinha.', 'cozinha', 'Cozinha',
  'MDF Arenas, Eucatex · Gianduia Puro, Duratex · interior Branco TX · luz embutida',
  [('Aéreos', 'Em Gianduia, com portas de giro, básculas e a luz embutida por baixo.'),
   ('Inferiores', 'A bancada do cooktop e da pia com porta tempero, porta pano de prato ripada, o canto em L e o armário sob a ilha com gavetões.'),
   ('Torre quente e armários altos', 'Nicho do micro-ondas com moldura, armário sobre a geladeira e os armários altos com nichos deslizantes.')]),
 ('A área gourmet.', 'gourmet', 'Área gourmet',
  'MDF Lâmina Dourada, Eucatex · interior Branco TX · luz embutida',
  [('Bancada', 'Os armários sob a bancada do cooktop e da pia, com portas, gavetas e gavetão.'),
   ('Painéis', 'Painéis lisos com prateleiras engrossadas e luz embutida.'),
   ('Ripado', 'O painel ripado sobre a ilha.')]),
 ('A lavanderia e a despensa.', 'lavanderia', 'Lavanderia',
  'MDF Branco · suporte metálico invisível',
  [('Lavanderia', 'Os armários das duas bancadas, com portas e gavetões, o aéreo e o armário alto.'),
   ('Despensa', 'Prateleiras em L do piso ao alto, sobre suporte metálico invisível.')]),
 ('Os banheiros.', 'banho-2', 'Banheiros',
  'MDF Arenas, Eucatex · Gianduia Puro, Duratex · Branco · espelho · luz embutida',
  [('Demi suíte', 'Armário suspenso com portas de espelho passantes e luz frontal e por baixo.'),
   ('Banhos das suítes', 'Armários suspensos com portas de espelho, nichos e luz, e o painel ripado por cima, que esconde os cabos da iluminação.')]),
 ('O escritório.', 'escritorio', 'Escritório',
  'MDF Gianduia Puro, Duratex · Arenas e Lâmina Dourada, Eucatex · luz embutida',
  [('Mesa', 'Mesa suspensa em Gianduia com cantos arredondados, gavetas, gaveteiro e caixa de tomadas embutida.'),
   ('Painel e aéreo', 'Painel liso com a cava da cortina e o aéreo com nichos de fundo em Lâmina Dourada.'),
   ('Guarda-roupa', 'Em Arenas, com puxador esculpido, nichos, cabideiros, gavetas e sapateiras.')]),
 ('O quarto da Júlia.', 'julia', 'Quarto Júlia',
  'MDF Arenas e Lâmina Dourada, Eucatex · Sal Rosa, Arauco · espelho · estofado · luz embutida',
  [('Cabeceira', 'Painel liso em Arenas com a cabeceira estofada em arcos.'),
   ('Mesa', 'Painel frisado nas paredes da mesa, espelho em arco iluminado, mesa suspensa e aéreo com nicho.'),
   ('Guarda-roupa', 'Em L, com portas de espelho, puxadores esculpidos em Lâmina Dourada, a torre com nichos e a porta em Sal Rosa.')]),
 ('O quarto da Laís.', 'lais', 'Quarto Laís',
  'MDF Arenas e Lâmina Dourada, Eucatex · espelho · estofado · luz embutida',
  [('Penteadeira', 'Suspensa, com o tampo que abre em báscula e espelho iluminado por dentro, e o aéreo com nichos arredondados.'),
   ('Cabeceira', 'Estofada em arcos, sobre painel liso, com a mesa de cabeceira.'),
   ('Guarda-roupa', 'Em L, com portas de giro, portas de espelho, nichos, cabideiros, gavetas e sapateiras.'),
   ('Prateleiras', 'Suspensas, com cantos arredondados e luz ao fundo.')]),
 ('O quarto do casal.', 'casal', 'Quarto casal',
  'MDF Gianduia Puro, Duratex · Arenas, Eucatex · espelho · estofado · luz embutida',
  [('Cabeceira', 'O painel frisado em Gianduia com a cabeceira estofada e as mesas de cabeceira.'),
   ('Rack', 'Em Gianduia, com gavetões e gavetas, o armário alto, o espelho e o painel ripado.')]),
 ('O closet do casal.', 'casal-closet', 'Closet do casal',
  'MDF Arenas, Eucatex · Gianduia Puro, Duratex · espelho · luz embutida',
  [('Guarda-roupas', 'O de correr, com fundo frisado voltado para o quarto, e o de portas de giro com puxador esculpido.'),
   ('Nichos', 'A coluna de nichos em Arenas com fundo em Gianduia e luz.'),
   ('Penteadeira', 'Suspensa, com o espelho iluminado nas laterais.')]),
]
_a0 = N[0] + 1
def metade(titulo, img, tag, acab, itens):
    return f'''<div class="dp">
     <div class="dp-img"><img src="{IMG[img]}" alt=""><div class="tag">{E(tag)}</div></div>
     <div class="dp-txt"><div class="eyebrow">Ambiente</div><div class="rule"></div>
      <h2 class="h2">{E(titulo)}</h2>{mv(itens)}
      <div class="amb-nota" style="background:none;border-left-color:var(--line)">
        <div class="t">Acabamentos</div><p>{E(acab)}</p></div></div></div>'''
for k in range(0, len(AMB), 2):
    folha(f'<div class="duplo">{"".join(metade(*a) for a in AMB[k:k + 2])}</div>')
N_AMB = (_a0, N[0])

# ── frisado não é ripado ────────────────────────────────────────────────
# ⭐ [Jonathan, 09/12/2026] "deixar claro na proposta que painel frisado é diferente de painel ripado"
SVG_F = '''<svg viewBox="0 0 300 70" width="100%"><rect x="6" y="22" width="288" height="26" fill="#D8CBB4" stroke="#8C7A5B"/>
 ''' + ''.join(f'<rect x="{x}" y="22" width="5" height="9" fill="#5B4A33"/>' for x in range(22, 290, 24)) + '''
 <line x1="6" y1="58" x2="294" y2="58" stroke="#8C7A5B" stroke-dasharray="3 3"/>
 <text x="150" y="68" font-size="8" text-anchor="middle" fill="#6E6152">uma chapa só · os frisos são sulcos usinados nela</text></svg>'''
SVG_R = '''<svg viewBox="0 0 300 70" width="100%"><rect x="6" y="38" width="288" height="10" fill="#EFE7D8" stroke="#8C7A5B"/>
 ''' + ''.join(f'<rect x="{x}" y="16" width="14" height="22" fill="#D8CBB4" stroke="#8C7A5B"/>' for x in range(10, 285, 26)) + '''
 <line x1="6" y1="58" x2="294" y2="58" stroke="#8C7A5B" stroke-dasharray="3 3"/>
 <text x="150" y="68" font-size="8" text-anchor="middle" fill="#6E6152">ripas independentes, coladas sobre uma base, com vão entre elas</text></svg>'''
def acab(k, nome, svg, pts, onde):
    li = ''.join(f'<li>{x}</li>' for x in pts)
    return f'''<div class="fc fr2"><div class="fk">{E(k)}</div><div class="fn">{E(nome)}</div>
      <div class="sv">{svg}</div><ul>{li}</ul><div class="onde"><b>Neste projeto</b> {E(onde)}</div></div>'''
folha(f'''<div class="pad" style="padding-top:13mm">
 <div class="eyebrow">Dois acabamentos · não se confundem</div><div class="rule"></div>
 <div style="display:flex;align-items:baseline;gap:9mm;margin-bottom:5mm">
  <h1 class="h1" style="margin:0;white-space:nowrap">Frisado não é ripado.</h1>
  <p class="lead" style="margin:0;max-width:130mm">Os dois aparecem neste projeto e, de longe, parecem
   parentes. São construções diferentes, com relevo, sombra e manutenção diferentes — e cada parede está
   orçada exatamente com o acabamento que o projeto pede.</p></div>
 <div class="fers" style="grid-template-columns:1fr 1fr">
  {acab('Painel frisado', 'Uma superfície contínua', SVG_F, [
    'É <b>uma chapa só</b>, lisa, com frisos rasos <b>usinados na própria superfície</b>.',
    'O relevo é discreto: a parede continua plana ao toque, desenhada por linhas finas de sombra.',
    'Limpa como um painel liso — não acumula pó entre peças.'],
    'Ao lado da TV da sala, nas paredes da mesa da Júlia, na cabeceira do casal e no fundo do guarda-roupa de correr.')}
  {acab('Painel ripado', 'Peças em relevo', SVG_R, [
    'São <b>ripas independentes</b>, cortadas uma a uma e <b>coladas sobre uma base</b>, com vão entre elas.',
    'O relevo é marcado: cada ripa projeta sombra própria, e o painel ganha profundidade.',
    'É a solução também para esconder cabos e passar a luz entre as ripas.'],
    'Sobre a ilha da área gourmet, acima dos armários dos banhos das suítes e ao lado do espelho do quarto do casal.')}
 </div>
 <div class="box" style="margin-top:5mm"><p style="font-size:9pt;color:var(--ink)">Trocar um pelo outro muda o
  material, a mão de obra e o preço da parede. Se em algum ponto a intenção for a outra, ajustamos antes do
  executivo de marcenaria.</p></div>
</div>''')

# ── a escolha: duas linhas, a diferença está na ferragem ────────────────
DIF = [
 ('Dobradiça', 'Häfele, com amortecimento e regulagem nos três sentidos.',
  'Blum, com amortecimento integrado e regulagem nos três sentidos.'),
 ('Corrediça', 'Oculta Häfele: o trilho corre por baixo da gaveta, com fechamento amortecido.',
  'Oculta Blum: o trilho some por baixo, a gaveta sai inteira e fecha amortecida.'),
 ('Pistões das básculas', 'Os mesmos.', 'Os mesmos.'),
 ('O que não muda', 'Desenho, padrões de MDF, vidros, espelhos, luz e a equipe própria.', 'Os mesmos.'),
]
OPC = {
 'Häfele': 'Ferragem alemã de linha superior, com amortecimento em toda porta e gaveta. '
           '<b>Dez anos</b> de garantia sobre a marcenaria.',
 'Blum': 'A referência mundial em ferragem de movimento. O mesmo desenho, com a ferragem que nos deixa '
         'responder pela casa <b>por trinta anos</b>.',
}
ops = ''.join(f'''<div class="c{" hi" if k == "Blum" else ""}">
     <div class="anos">{GAR[k]}</div><div class="unid">anos de garantia</div>
     <div class="nm">{E(CHAMADA[k])}</div><div class="x">{OPC[k]}</div></div>''' for k in LIN)
linhas = ''.join(f'<tr><td class="l">{E(k)}</td><td style="text-align:left;font-size:8.3pt">{E(a)}</td>'
                 f'<td class="hi" style="text-align:left;font-size:8.3pt">{E(b)}</td></tr>' for k, a, b in DIF)
folha(f'''<div class="pad">
 <div class="eyebrow">Uma escolha · duas linhas</div><div class="rule"></div>
 <h1 class="h1" style="margin:0 0 3mm">A diferença está na ferragem.</h1>
 <p class="lead" style="max-width:225mm">A ferragem é a única peça da marcenaria que <b>se usa todo dia e
  se desgasta</b>. O desenho e os materiais são os mesmos nas duas linhas; a garantia do conjunto
  segue a ferragem escolhida.</p>
 <div class="gar justo duas" style="margin-top:5mm">{ops}</div>
 <table class="cmp" style="margin-top:5mm">
  <tr><th class="l" style="text-align:left"></th>
   {''.join(f'<th{" class=hi" if n == "Blum" else ""}>{E(n)}</th>' for n in LIN)}</tr>
  {linhas}
 </table>
</div>''')

# ── a ferragem ──────────────────────────────────────────────────────────
FER = [
 ('Dobradiça', 'Amortecida, com regulagem', [
   'Amortecimento <b>integrado</b>: a porta fecha suave e em silêncio, sem bater.',
   'Regulagem nos três sentidos: a porta se realinha em minutos, na obra ou anos depois.',
   'A mesma dobradiça em todas as portas de giro, da cozinha aos quartos.']),
 ('Corrediça', 'Oculta, com amortecimento', [
   'O trilho corre <b>escondido por baixo da gaveta</b>: a lateral fica limpa.',
   'A gaveta sai inteira — é o que o gavetão da lavanderia e a sapateira pedem.',
   'Fechamento amortecido: a gaveta se recolhe sozinha no fim do curso.']),
 ('Básculas e correr', 'Iguais nas duas linhas', [
   'As básculas da cozinha <b>sobem amortecidas</b>, sustentadas por pistões, e descem sem bater.',
   'O guarda-roupa do casal corre num sistema de trilho com amortecimento nas duas pontas.',
   'Esta parte da ferragem é a mesma nas duas linhas: a escolha está na dobradiça e na corrediça.']),
]
def fcol(k, nome, pts):
    li = ''.join(f'<li>{x}</li>' for x in pts)
    return f'''<div class="fc"><div class="fk">{E(k)}</div><div class="fn">{E(nome)}</div><ul>{li}</ul></div>'''
folha(f'''<div class="pad" style="padding-top:13mm">
 <div class="eyebrow">A ferragem</div><div class="rule"></div>
 <div style="display:flex;align-items:baseline;gap:9mm;margin-bottom:4mm">
  <h1 class="h1" style="margin:0;white-space:nowrap">O que se toca todo dia.</h1>
  <p class="lead" style="margin:0;max-width:118mm">A ferragem é a única parte do móvel que
   trabalha todos os dias — e é ela que decide por quanto tempo o móvel continua fechando bem.</p></div>
 <div class="faixa"><figure><img src="{IMG['fer-corredica-oculta']}" alt="">
   <figcaption>A corrediça oculta, sob a gaveta</figcaption></figure>
   <figure><img src="{IMG['casal-closet']}" alt=""><figcaption>O closet do casal</figcaption></figure>
   <figure><img src="{IMG['cozinha']}" alt=""><figcaption>Básculas da cozinha</figcaption></figure></div>
 <div class="fers">{''.join(fcol(*f) for f in FER)}</div>
 <div class="garx"><div class="gselo"><b>{GAR['Blum']}</b><span>anos</span></div>
  <div><div class="k">Garantia Valvic · linha Blum</div>
   <div class="t">Trinta anos sobre a marcenaria e a ferragem de movimento do apartamento inteiro.</div>
   <div class="s">Na linha Häfele, dez anos. Instalação e regulagem, dois anos em qualquer linha.</div></div>
  <div class="leg-f">Imagens ilustrativas.</div></div>
</div>''')

# ── a garantia ──────────────────────────────────────────────────────────
PASSOS = [('Vocês nos chamam', 'Por telefone, WhatsApp ou e-mail, direto com a fábrica. Sem central e sem intermediário.'),
          ('Respondemos em 24 horas', 'Esse é o nosso compromisso de retorno, contado a partir do chamado.'),
          ('Visita em até três dias úteis', 'Se não resolvermos pelo telefone, a equipe vai ao local. Dentro do prazo de garantia, visita e reparo não têm custo.')]
passos = ''.join(f'''<div class="pe"><div class="pe-n">{i:02d}</div><div class="pe-t">{E(t)}</div>
  <div class="pe-l">{E(d)}</div></div>''' for i, (t, d) in enumerate(PASSOS, 1))
folha(f'''<div class="pad">
 <div class="eyebrow">Garantia</div><div class="rule"></div>
 <h1 class="h1" style="margin:0 0 3mm">A garantia que vale aqui é a nossa.</h1>
 <p class="lead" style="max-width:215mm">A garantia da Valvic é sobre a marcenaria e <b>acompanha a
  ferragem</b>: dez anos na linha Häfele e trinta na linha Blum, para o apartamento inteiro. Quem responde é a casa
  que desenhou, produziu e instalou o móvel — e o termo é <b>assinado no dia da entrega</b>, junto com o guia
  de conservação.</p>
 <div class="three" style="margin-top:6mm">
  <div><div class="eyebrow" style="margin-bottom:3mm">Como se aciona</div>{passos}</div>
  <div><div class="eyebrow" style="margin-bottom:3mm">O que o termo cobre</div>
   <div class="term"><div class="k">Marcenaria</div>
    <div class="s">Estrutura, painéis, frentes e acabamento, pelo prazo da linha escolhida.</div></div>
   <div class="term"><div class="k">Ferragem de movimento</div>
    <div class="s">Corrediça, dobradiça, pistões e o sistema de correr, pelo prazo da linha escolhida.</div></div>
   <div class="term"><div class="k">Montagem e instalação</div>
    <div class="s">Instalações e regulagens têm garantia de dois anos em qualquer linha.</div></div></div>
  <div><div class="eyebrow" style="margin-bottom:3mm">O que fica de fora</div>
   <div class="term"><div class="k">Iluminação em LED</div>
    <div class="s">É componente eletrônico e segue a garantia do fabricante.</div></div>
   <div class="term"><div class="k">Desgaste de uso</div>
    <div class="s">Assim como o dano por umidade ou infiltração vinda da obra.</div></div>
   <div class="term"><div class="k">Alteração por terceiro</div>
    <div class="s">Feita no móvel depois da entrega.</div></div></div>
 </div></div>''')
N0_DUMMY = 0
N0 = N[0] + 1   # ⛔ a primeira folha com preço

# ── investimento item a item: duas colunas de tabela ────────────────────
def linhas_tab(ambs):
    out = ''
    for a in ambs:
        out += (f'<tr class="sa"><td class="l">{E(a)}</td>'
                + ''.join(f'<td{" class=hi" if l == "Blum" else ""}>{brs(SUB[l][a])}</td>' for l in LIN) + '</tr>')
        for k, g in enumerate(GRUPOS):
            if g[0] != a: continue
            out += (f'<tr><td class="l it">{E(g[1])}</td>'
                    + ''.join(f'<td{" class=hi" if l == "Blum" else ""}>{brs(VAL[l][k])}</td>' for l in LIN) + '</tr>')
    return out
def tab(ambs):
    return (f'<table class="inv ii"><tr><th class="l">Ambiente e item</th>'
            + ''.join(f'<th{" class=hi" if l == "Blum" else ""}>{E(l)}</th>' for l in LIN) + '</tr>'
            + linhas_tab(ambs) + '</table>')
CORTE = AMBS.index('Quarto Júlia')
_item_a_item = (f'''<div class="pad" style="padding-top:11mm">
 <div class="eyebrow">Investimento · item a item</div><div class="rule"></div>
 <h1 class="h1" style="margin:0 0 2mm">Cada ambiente, cada móvel.</h1>
 <p class="lead" style="max-width:235mm;font-size:8.8pt">Cada móvel foi levantado <b>peça por peça das folhas de
  marcenaria</b>. Os valores estão em reais, nas duas linhas de ferragem.</p>
 <div class="iig">{tab(AMBS[:CORTE])}{tab(AMBS[CORTE:])}</div>
</div>''')

# ── as duas linhas, o total e o pagamento ───────────────────────────────
rows = ''.join(
    f'<tr><td class="l">{E(a)}</td>'
    + ''.join(f'<td{" class=hi" if l == "Blum" else ""}>{brs(SUB[l][a])}</td>' for l in LIN)
    + '</tr>' for a in AMBS)
def cartao(k):
    hi = k == 'Blum'
    inteiro, cent = br(TOT[k]).split(',')
    parc = br(TOT[k] * PARC[0][1])
    return f'''<div class="tq{" hi" if hi else ""}">
   <div class="tq-top"><div><div class="tq-k">Linha</div><div class="tq-nm">{E(k)}</div></div>
     <div class="tq-g"><b>{GAR[k]}</b><span>anos de<br>garantia</span></div></div>
   <div class="tq-mid"><div class="tq-k">O apartamento completo</div>
     <div class="tq-v">{inteiro}<small>,{cent}</small></div></div>
   <div class="tq-ft"><span>Em cinco parcelas de</span><b>{parc}</b></div></div>'''
folha(f'''<div class="pad" style="padding-top:11mm">
 <div class="eyebrow">Investimento</div><div class="rule"></div>
 <h1 class="h1" style="margin:0 0 2mm">O apartamento, nas duas linhas.</h1>
 <p class="lead" style="max-width:235mm;font-size:9pt">O mesmo apartamento, o mesmo desenho e os mesmos padrões:
  a diferença é a ferragem — e o tempo pelo qual respondemos por ela.</p>
 <div class="invx">
  <table class="inv inv13 inv16">
   <tr><th class="l">Ambiente</th>
    {''.join(f'<th{" class=hi" if l == "Blum" else ""}>{E(l)}</th>' for l in LIN)}</tr>
   {rows}
   <tr class="tot"><td class="l">O apartamento completo</td>
    {''.join(f'<td{" class=hi" if l == "Blum" else ""}>{brs(TOT[l])}</td>' for l in LIN)}</tr>
  </table>
  <div class="tqs">{cartao('Häfele')}{cartao('Blum')}</div>
 </div>
 <div class="incl"><b>Incluso nas duas linhas:</b> projeto executivo de marcenaria, material, usinagem,
  ferragem da linha escolhida, vidro reflecta, espelhos, cabeceiras estofadas, sistema de correr, a luz
  embutida, transporte, montagem e instalação — num só contrato, com uma só data.</div>
</div>''')

# ── condições ───────────────────────────────────────────────────────────
cron = ''.join(f'<tr><td>{E(r)}</td><td class="d">{p*100:.0f}%</td>'
               + ''.join(f'<td class="d{" hi" if l == "Blum" else ""}">{br(TOT[l] * p)}</td>' for l in LIN) + '</tr>'
               for r, p in PARC)
folha(f'''<div class="pad" style="padding-bottom:20mm">
 <div class="eyebrow">Condições</div><div class="rule"></div>
 <h1 class="h1" style="margin:0 0 3mm">Prazo, pagamento e fronteiras.</h1>
 <div class="three">
  <div>
   <div class="term"><div class="k">Validade desta proposta</div><div class="v">{E(VALIDADE)}</div>
     <div class="s">A partir desta data.</div></div>
   <div class="term"><div class="k">Prazo de execução</div><div class="v">{E(PRAZO)}</div>
     <div class="s">Contados a partir da medição técnica no local, não da assinatura. A
       medição tem data própria no cronograma.</div></div>
   <div class="term"><div class="k">Garantia</div><div class="v">Conforme a linha</div>
     <div class="s">Trinta anos na Blum e dez na Häfele. Instalação e regulagem, dois anos.
       Termo assinado na entrega.</div></div>
   <div class="term"><div class="k">Projeto executivo de marcenaria</div><div class="v">Incluso</div>
     <div class="s">Aprovado por vocês e pela arquiteta antes de qualquer corte.</div></div>
  </div>
  <div>
   <div class="term"><div class="k">Forma de pagamento</div><div class="v">Cinco parcelas iguais</div>
     <div class="s">Vinte por cento na assinatura e quatro parcelas de vinte por cento, aos 60, 90, 120 e 150
       dias da assinatura.</div></div>
   <table class="pgc"><tr><th></th><th class="d"></th>{''.join(f'<th class="d{" hi" if l == "Blum" else ""}">{E(l)}</th>' for l in LIN)}</tr>{cron}</table>
  </div>
  <div class="fora">
   <div class="eyebrow" style="margin-bottom:3mm">O que não está nesta proposta</div>
   <ul>
    <li><div class="k">Pedra</div><div class="v">Bancadas, ilhas, frontões, testeiras, prateleiras em quartzo e
      os sóculos de alvenaria revestidos.</div></li>
    <li><div class="k">Eletros, metais e box</div><div class="v">Eletrodomésticos, cubas, torneiras,
      churrasqueira, box de vidro dos banheiros e ar-condicionado.</div></li>
    <li><div class="k">Móveis soltos e decoração</div><div class="v">Sofás, mesas, cadeiras, colchões,
      tapetes, cortinas, persianas, luminárias e objetos.</div></li>
    <li><div class="k">Peças só das imagens</div><div class="v">O que aparece nas imagens e não está nas
      folhas de marcenaria entra por aditivo, depois de desenhado.</div></li>
    <li><div class="k">Obra</div><div class="v">Pontos elétricos, forro, piso, revestimentos e pintura de
      parede.</div></li>
   </ul>
  </div>
 </div>
 <div class="sig"><div class="ln">{E(CLIENTE)}</div><div class="ln">Valvic Marcenaria · Vargas Decor LTDA</div></div>
</div>''')

folha(f'''<div class="cv">
 <div class="cv-l" style="padding-bottom:22mm">
  <div class="cv-brand">Valvic Marcenaria</div>
  <div class="cv-nome" style="font-size:36pt">Um contrato.<br>Uma data.<br>Um nome<br>para chamar.</div>
  <div class="cv-s">Obrigado pela confiança. O projeto de {E(ARQ)} sai da nossa
   fábrica e chega instalado.</div>
  <div class="cv-meta">
   <div><div class="k">Proposta</div><div class="v">{E(CLIENTE)}</div></div>
   <div><div class="k">Validade</div><div class="v">{E(VALIDADE)}</div></div>
  </div>
 </div>
 <div class="cv-r"><img src="{IMG['casal-closet']}" alt="" style="object-position:50% 50%"></div>
</div>''', dark=True, rodape=False)

# ── estilo e montagem ───────────────────────────────────────────────────
EXTRA = re.search(r"EXTRA = '''(.*?)'''", src, re.S).group(1)
AJUSTE = re.search(r"AJUSTE = '''(.*?)'''", src, re.S).group(1)
EXTRA += re.search(r"EXTRA \+= '''(.*?)'''", src_ellen, re.S).group(1)
EXTRA += '''
.invx .inv16 td,.invx .inv16 th{padding-top:1.05mm !important;padding-bottom:1.05mm !important;font-size:8.4pt}
.fora ul li{padding-top:1.6mm;padding-bottom:1.6mm}
.invx{align-items:stretch}
.tqs{display:flex;flex-direction:column;gap:5mm;height:100%}
.tq{flex:1;display:flex;flex-direction:column;justify-content:space-between;border:1.2px solid var(--line);
    border-radius:4px;padding:5.5mm 6.5mm 4.5mm;background:#fff;font-variant-numeric:lining-nums}
.tq.hi{background:var(--deep);color:#F6F1E7;border-color:var(--deep)}
.tq-top{display:flex;justify-content:space-between;align-items:flex-start}
.tq-k{font-size:6.4pt;letter-spacing:.24em;text-transform:uppercase;color:var(--gold);font-weight:700}
.tq.hi .tq-k{color:var(--gold-lt)}
.tq-nm{font-family:'Cormorant Garamond',Georgia,serif;font-size:24pt;line-height:1;margin-top:1mm;font-weight:500}
.tq-g{display:flex;align-items:center;gap:2.2mm;border:1.2px solid var(--gold);border-radius:30mm;padding:1.4mm 4mm 1.4mm 3.4mm}
.tq.hi .tq-g{border-color:var(--gold-lt)}
.tq-g b{font-family:'Cormorant Garamond',Georgia,serif;font-size:22pt;line-height:1;color:var(--gold);font-weight:600;
        font-variant-numeric:lining-nums}
.tq.hi .tq-g b{color:var(--gold-lt)}
.tq-g span{font-size:6pt;letter-spacing:.16em;text-transform:uppercase;line-height:1.35}
.tq-v{font-family:'Cormorant Garamond',Georgia,serif;font-size:31pt;line-height:1.05;margin-top:1.2mm;font-weight:500;
      font-variant-numeric:lining-nums}
.tq-v small{font-size:17pt;opacity:.7}
.tq-ft{display:flex;justify-content:space-between;align-items:baseline;border-top:1px solid var(--hair);padding-top:2.6mm}
.tq.hi .tq-ft{border-top-color:rgba(255,255,255,.18)}
.tq-ft span{font-size:6.4pt;letter-spacing:.22em;text-transform:uppercase;color:var(--mut);font-weight:600}
.tq.hi .tq-ft span{color:#BDB3A2}
.tq-ft b{font-family:'Cormorant Garamond',Georgia,serif;font-size:14pt;font-weight:500}
'''
EXTRA += '''
.ii{width:100%}
.iig{display:grid;grid-template-columns:1fr 1fr;gap:8mm;margin-top:4mm;align-items:start}
.ii td,.ii th{padding-top:.55mm !important;padding-bottom:.55mm !important;font-size:7.3pt;line-height:1.25}
.ii tr.sa td{font-weight:700;border-top:1.2px solid var(--ink);padding-top:1.3mm !important;font-size:7.8pt}
.ii td.it{padding-left:4mm;color:var(--soft);font-weight:400}
.fr2 .sv{margin:3mm 0 1mm;background:#FBF8F2;border:1px solid var(--hair);border-radius:3px;padding:2mm 3mm}
.fr2 .onde{margin-top:3mm;padding-top:2.4mm;border-top:1px solid var(--hair);font-size:8pt;color:var(--soft);line-height:1.45}
.fr2 .onde b{display:block;font-size:6.4pt;letter-spacing:.22em;text-transform:uppercase;color:var(--gold);margin-bottom:.8mm}
.pgc{width:100%;border-collapse:collapse;margin-top:3mm;font-size:7.8pt;font-variant-numeric:lining-nums}
.pgc td,.pgc th{padding:1.4mm 0;border-bottom:1px solid var(--hair);text-align:left}
.pgc .d{text-align:right;padding-left:2mm;white-space:nowrap}
.pgc th{font-size:6.4pt;letter-spacing:.2em;text-transform:uppercase;color:var(--gold)}
.pgc .hi{font-weight:700}
'''
HTML = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
        f'<title>Proposta · {E(CLIENTE)}</title>'
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
        'family=Cormorant+Garamond:wght@400;500;600&family=DM+Sans:opsz,wght@'
        '9..40,400;9..40,500;9..40,600;9..40,700&display=swap">'
        f'<style>{CSS}{EXTRA}</style></head><body>' + ''.join(S)
        + f'<script>{AJUSTE}caber();</script></body></html>')

# ── as travas ───────────────────────────────────────────────────────────
NF = len(S)
assert 'R$' not in ''.join(S[:N0 - 1]), '⛔⛔ PREÇO ANTES DA FOLHA DE VALOR'
_t = re.sub(r'<[^>]+>', ' ', re.sub(r'data:image/[a-z]+;base64,[A-Za-z0-9+/=]+', '', ''.join(S)))
for _c in ('Ellen', 'Corradi', 'Sollero', 'Michell', 'Arlei', 'Gustavo', 'Raposo', 'Haverson', 'Karylen', 'Odiney',
           'Phillip', 'Giselle', 'Gisele', 'Alexandre', 'Ana Carolina', 'Attos', 'Kenia', 'Centurion', 'Dayane',
           'Jessica', 'Jéssica', 'Orlando', 'Ivone', 'Isabela', 'Lívia', 'Costa Laguna', 'Hettich', 'Hardt',
           'Paulo', 'Edilene', 'Lado Arq', 'Miriam', 'Daniela', 'Francisco', 'U7T06', 'Telescópica', 'telescópica'):
    assert _c not in _t, f'⛔⛔ VESTÍGIO DE OUTRO CLIENTE OU LINHA: {_c}'
assert not [c for c in '⭐⛔⚠' if c in ''.join(S)], '⛔ marcação interna'
for _p in ('cartão', 'cartao', 'desconto', 'margem', 'custo direto', 'mc '):
    assert _p not in _t.lower(), f'⛔ a peça fala em "{_p}"'
_amb = re.sub(r'<[^>]+>', ' ', re.sub(r'data:[^"]+', '', ''.join(S[N_AMB[0] - 1:N_AMB[1]])))
assert not re.search(r'\d+\s*(cm|mm|m²|m\b)', _amb), '⛔ medida na descrição'
assert not re.search(r'\b(\d+|duas|dois|três|quatro|cinco|seis|sete|oito|nove|dez)\s+(portas?|folhas?|gavet\w+|básculas?|nichos?|prateleiras?)', _amb, re.I), '⛔ contagem'

OUT = R / 'proposta-joria-leandro.html'
OUT.write_text(HTML, encoding='utf-8')
PDF = R / 'proposta-joria-leandro.pdf'
subprocess.run(['node', str(P / 'render-pdf.js'), str(OUT), str(PDF)], check=True,
               env=dict(os.environ, NODE_PATH='/opt/node22/lib/node_modules'))
print(f'{PDF.name} · {NF} folhas · {PDF.stat().st_size // 1024} kB · primeiro preço na folha {N0}')
for l in LIN:
    print(f'  {l:7s} {br(TOT[l])} · 5 × {br(TOT[l] * 0.2)}')
for g, h, b in zip(GRUPOS, VAL['Häfele'], VAL['Blum']): print(f'  {g[0]:15s} {h:8,d} {b:8,d}  {g[1]}')
