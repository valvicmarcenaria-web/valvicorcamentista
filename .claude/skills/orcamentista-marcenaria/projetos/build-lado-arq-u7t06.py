# -*- coding: utf-8 -*-
"""LADO ARQ · U7T06 — caderno de proposta, linhas Häfele e Blum  [03/12/2026]

⭐ [Jonathan, 03/12/2026] "monte a proposta com hafele e Blum. 150dias. formas de pagamento: a combinar"
Cliente e obra lidos no carimbo das pranchas: Paulo César e Edilene · U7T06, Alphaville Lagoa dos Ingleses ·
projeto Lado Arquitetura. Valores: `lado-arq-u7t06/linhas.py` (o mesmo TSV da planilha; a linha Blum bate com a
planilha a menos de um real). Häfele em paridade com a Hettich (Linha Gold, 10 anos); Blum 30 anos (garantia.md).
Pulsador e articulador são Blum nas duas linhas (regra do ICA): o que muda é a dobradiça e a corrediça.
Layout: o da Ellen Corradi (dois ambientes por folha, escolha e investimento em folha própria).
⛔ Sem metragem e sem contagem nas descrições · nenhum número digitado · nada em inglês.
"""
import pathlib, subprocess, os, sys, base64, html, re, io, contextlib

P = pathlib.Path(__file__).resolve().parent
R = P / 'lado-arq-u7t06'
sys.path.insert(0, str(R)); sys.path.insert(0, str(P))
with contextlib.redirect_stdout(io.StringIO()):
    import linhas as LN
CSS = (P / 'css-apresentacao.css').read_text(encoding='utf-8')
src = (P / 'build-gustavo-caderno.py').read_text(encoding='utf-8')
src_ellen = (P / 'build-ellen-corradi.py').read_text(encoding='utf-8')

CLIENTE = 'Paulo César e Edilene'
ARQ = 'Lado Arquitetura'
OBRA = 'Casa U7T06 · Alphaville Lagoa dos Ingleses'
DATA = 'Dezembro de 2026'
PRAZO, VALIDADE = '150 dias corridos', '7 dias corridos'
LIN = ('Häfele', 'Blum')
GAR = LN.GARANTIA
CHAMADA = {'Häfele': 'Ferragem Häfele', 'Blum': 'Ferragem Blum'}

br = lambda v: 'R$ ' + f'{v:,.2f}'.replace(',', '@').replace('.', ',').replace('@', '.')
brs = lambda v: f'{v:,.0f}'.replace(',', '.')
E = lambda t: html.escape(str(t))
def b64(p): return 'data:image/jpeg;base64,' + base64.b64encode(p.read_bytes()).decode()
IMG = {p.stem: b64(p) for p in (R / 'img').glob('*.jpg')}
IMG['fer-corredica-oculta'] = b64(P / 'img-ellen-corradi' / 'fer-corredica-oculta.jpg')

# ── os valores: por ambiente, em real cheio; o total é a soma do que se lê ──
PRC = {l: LN.preco(l)[1] for l in LIN}
ABAS = list(PRC['Blum'])
# ⭐ [Jonathan, 03/12/2026] "desça a hafele em 7%" — ambiente por ambiente, sobre o preço da planilha
# ⭐ [Jonathan, 03/12/2026] "desça ambos em mais 10%" — sobre o que já estava: Häfele 0,93 × 0,90, Blum 0,90
# ⭐ [Jonathan, 03/12/2026] "desça a hafele mais 5%" — Häfele 0,93 × 0,90 × 0,95
FATOR = {'Häfele': 0.93 * 0.90 * 0.95, 'Blum': 0.90}
VAL = {l: [round(PRC[l][a] * FATOR[l]) for a in ABAS] for l in LIN}
# ⭐ [Jonathan, 03/12/2026] "corrija a despensa · elas não têm ferragem para diferenciar preço": ambiente sem
#   dobradiça e sem corrediça tem o MESMO preço nas duas linhas — fica o da Blum (só o desconto comum de 10%)
SEM_FERRAGEM = ['03 Despensa']
for a in SEM_FERRAGEM:
    i = ABAS.index(a); VAL['Häfele'][i] = VAL['Blum'][i]
TOT = {l: sum(VAL[l]) for l in LIN}
assert abs(sum(round(PRC['Blum'][a]) for a in ABAS) - 803167.40) < 30, TOT   # a planilha, linha Blum
assert TOT['Häfele'] < TOT['Blum']

# ── os ambientes: (aba, título, imagem, etiqueta, acabamentos, [(móvel, descrição)]) ──
AMB = [
 ('01 Cozinha', 'A cozinha.', 'cozinha', 'Cozinha',
  'MDF Frapê e Jequitibá, Arauco · interior Branco TX · vidro reflecta bronze · luz embutida',
  [('Aéreos', 'Sobre a geladeira, sobre a janela com básculas em reflecta bronze e interior em Frapê, e o lateral com luz por baixo.'),
   ('Torre quente', 'Com os nichos do micro-ondas e do forno, porta superior e gavetas.'),
   ('Inferiores e ilha', 'Armário da pia, gaveteiros, a ilha do cooktop com gavetões e lixeira embutida, e a mesa em Jequitibá encostada nela.'),
   ('Cristaleira', 'Portas em reflecta bronze com luz, básculas e gavetões.'),
   ('Ripado', 'Painel ripado em Jequitibá com a porta de correr embutida, e os painéis de acabamento.')]),
 ('02 Sala', 'A sala.', 'sala', 'Sala',
  'MDF Petra Magma, Guararapes · Frapê e Jequitibá, Arauco · luz embutida',
  [('Painel de parede', 'Em Petra Magma, com o retorno.'),
   ('Adega', 'Em Frapê, com as prateleiras de garrafa iluminadas e o armário por baixo.'),
   ('Brises', 'Painel de brises em Jequitibá e o revestimento da coluna.')]),
 ('03 Despensa', 'A despensa.', 'despensa', 'Despensa',
  'MDF Jequitibá, Arauco',
  [('Prateleiras', 'Em Jequitibá, engrossadas, contornando a parede.'),
   ('Costura', 'A prateleira de apoio da mesa de costura.')]),
 ('04 Lavabo interno', 'O lavabo.', 'lavabo-interno', 'Lavabo',
  'MDF Búfalo, Arauco · interior Branco TX',
  [('Armário suspenso', 'Sob a bancada, com a frente em báscula e o puxador usinado.')]),
 ('05 Lavanderia', 'A lavanderia.', 'lavanderia', 'Lavanderia',
  'MDF Branco Supremo, Arauco · interior Branco TX',
  [('Aéreo', 'Armário aéreo sobre a área de serviço.'),
   ('Tanque', 'O armário sob o tanque e o compartimento do cesto de roupa, em báscula.'),
   ('Cabideiro', 'Em metal cromado.')]),
 ('06 Gourmet', 'A área gourmet.', 'gourmet', 'Gourmet',
  'MDF Búfalo, Arauco · interior Branco TX · madeira natural e alumínio preto',
  [('Bancada', 'O armário rebaixado da churrasqueira, o gaveteiro e o armário da pia.'),
   ('Prateleiras', 'Em madeira natural, com estrutura em alumínio preto.'),
   ('Ilha da chopeira', 'Portas, divisória e prateleira.')]),
 ('07 Sala de TV', 'A sala de TV.', 'sala-tv', 'Sala de TV',
  'MDF Branco Supremo e Jequitibá, Arauco · vidro temperado',
  [('Painel da TV', 'Dupla face, em Branco Supremo, com friso junto ao forro.'),
   ('Ripado', 'O complemento ripado dupla face em Jequitibá e o painel lateral com a portinhola do quadro de luz.'),
   ('Rack suspenso', 'Com basculantes e um trecho em ripado vazado.'),
   ('Prateleiras', 'Em Jequitibá entre os painéis, e o vidro temperado fixo.')]),
 ('08 Quarto suíte master', 'A suíte master.', 'suite-master', 'Suíte master',
  'MDF Jequitibá, Arauco · Petra Magma, Guararapes · luz embutida',
  [('Cabeceira', 'Painéis em Jequitibá com a faixa em Petra Magma e luz embutida.'),
   ('Armário de vestidos', 'Vertical, com a altura dos vestidos longos.'),
   ('Sapateira', 'Vertical, de gavetas-sapateira.')]),
 ('09 Closet suíte master', 'O closet master.', 'closet-master', 'Closet master',
  'MDF Jequitibá, Arauco · Petra Magma, Guararapes · reflecta bronze · espelho bronze · luz embutida',
  [('Guarda-roupa', 'Portas de correr em reflecta bronze com sistema de correr de trilho oculto, interior em Jequitibá com luz ao abrir.'),
   ('Ilha', 'A rouparia de portas de correr e a mesa de maquiagem com espelho iluminado.'),
   ('Painel', 'Em Petra Magma, com espelho bronze.')]),
 ('10 Banheiro suíte master', 'O banho master.', 'banheiro-suite-master', 'Banho master',
  'MDF Canela, Arauco · interior Branco TX',
  [('Gaveteiro suspenso', 'Sob a bancada, com gavetas de puxador cava.')]),
 ('11 Quarto e closet filha', 'O quarto da filha.', 'quarto-filha', 'Quarto da filha',
  'MDF Branco Supremo, Arauco · Rosa Milkshake e Petra Magma, Guararapes · espelho · luz embutida',
  [('Closet', 'Guarda-roupa de portas de correr, a central espelhada.'),
   ('Ilha', 'A rouparia e a penteadeira com espelho iluminado, voltadas para o closet.'),
   ('Cabeceira', 'Em Rosa Milkshake com a faixa em Petra Magma e luz embutida.'),
   ('Rack e ripado', 'Rack suspenso com basculantes, e o painel ripado em Rosa até o forro, com prateleira.')]),
 ('12 Banheiro filha', 'O banho da filha.', 'banheiro-filha', 'Banho da filha',
  'MDF Rosa Milkshake, Guararapes · interior Branco TX',
  [('Armário suspenso', 'Sob a bancada, com gavetões.')]),
 ('13 Quarto filho 01', 'O quarto do filho 01.', 'quarto-filho-01', 'Filho 01',
  'MDF Branco Supremo e Canela, Arauco · Petra Magma, Guararapes · espelho · vidro · luz embutida',
  [('Cabeceira', 'Em Petra Magma, de parede inteira, com luz embutida.'),
   ('Home-office', 'Mesa engrossada em U, com tampo de vidro.'),
   ('Rack e ripado', 'Rack suspenso em Petra Magma com basculantes, e o painel ripado em Canela até o forro.'),
   ('Guarda-roupa', 'Em L, com portas de giro, parte delas espelhadas.')]),
 ('14 Banheiro filho 01', 'O banho do filho 01.', 'banheiro-filho-01', 'Banho filho 01',
  'MDF Búfalo, Arauco · interior Branco TX',
  [('Armário suspenso', 'Sob a bancada, com gavetões.')]),
 ('15 Quarto filho 02', 'O quarto do filho 02.', 'quarto-filho-02', 'Filho 02',
  'MDF Branco Supremo e Canela, Arauco · Petra Magma, Guararapes · espelho · vidro · luz embutida',
  [('Parede da TV', 'Painel ripado em Canela do piso ao forro, com a prateleira por cima.'),
   ('Rack suspenso', 'Em Petra Magma, com básculas e puxador vazado.'),
   ('Cabeceira e home-office', 'Cabeceira em Petra Magma com luz no topo, e a mesa engrossada com tampo de vidro.'),
   ('Roupeiros', 'Nas duas paredes, com portas de giro, espelhos, nichos, sapateiras, cabideiros e gavetas.')]),
 ('16 Banheiro filho 02', 'O banho do filho 02.', 'banheiro-filho-02', 'Banho filho 02',
  'MDF Tijolo, Guararapes · interior Branco TX',
  [('Gaveteiro suspenso', 'Em Tijolo, sob a bancada, com gavetas de puxador cava.')]),
]
assert [a[0] for a in AMB] == ABAS, [a[0] for a in AMB]
NOME = dict(zip(ABAS, ['Cozinha', 'Sala', 'Despensa', 'Lavabo', 'Lavanderia', 'Gourmet', 'Sala de TV', 'Suíte master',
                       'Closet master', 'Banho master', 'Quarto e closet da filha', 'Banho da filha',
                       'Quarto do filho 01', 'Banho do filho 01', 'Quarto do filho 02', 'Banho do filho 02']))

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
  <div class="cv-nome">Paulo César<br>e Edilene</div>
  <div class="cv-s">A marcenaria da casa inteira,<br>da cozinha aos quartos.</div>
  <div class="cv-meta">
   <div><div class="k">Projeto</div><div class="v">{E(ARQ)}</div></div>
   <div><div class="k">Obra</div><div class="v">{E(OBRA)}</div></div>
   <div><div class="k">Linhas</div><div class="v">Häfele · Blum</div></div>
   <div><div class="k">Data</div><div class="v">{E(DATA)}</div></div>
  </div>
 </div>
 <div class="cv-r"><img src="{IMG['cozinha-cristaleira']}" alt="" style="object-position:50% 50%"></div>
</div>
<div class="foot" style="right:auto;width:92mm;border-top-color:rgba(255,255,255,.13)">
 <span>Proposta de marcenaria</span><span>Valvic · Vargas Decor</span></div>''', dark=True, rodape=False)

# ── 02 · abertura ───────────────────────────────────────────────────────
folha(f'''<div class="ambw">
 <div class="band duo3" style="height:96mm"><img src="{IMG['cozinha']}" alt="">
   <img src="{IMG['sala']}" alt=""><img src="{IMG['suite-master']}" alt="">
   <div class="tag">A casa</div></div>
 <div class="low" style="grid-template-columns:1fr;padding:11mm 18mm 12mm">
  <div><div class="eyebrow">O que esta casa pede</div><div class="rule"></div>
   <h1 class="h1" style="margin:0 0 5mm">Uma casa inteira. Uma só mão, do corte à montagem.</h1>
   <p class="lead" style="max-width:none;font-size:10.4pt">No projeto da <b>{E(ARQ)}</b>: o Jequitibá
    quente nos ripados, nos painéis e no interior do closet, o Frapê e o Branco Supremo claros nos armários,
    a Petra Magma nas cabeceiras e nos painéis, o Rosa e o Tijolo nos detalhes, vidro reflecta bronze, espelhos e
    luz embutida. Da cozinha aos quartos dos filhos, <b>uma só empresa responde por tudo o que está nestas
    folhas</b>, da medição à instalação. <em>Um contrato, uma data, um nome para chamar.</em></p></div>
 </div></div>''')

# ── 03 · a empresa e a infraestrutura ───────────────────────────────────
PIL = [
 ('01', 'O projeto pede mais que marcenaria.',
  'Vidro reflecta, espelhos iluminados, sistemas de correr, estrutura em alumínio e a luz embutida. '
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
 <p class="lead" style="max-width:215mm">Uma casa raramente se perde na marcenaria. Ela se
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
_a0 = N[0] + 1
def metade(_aba, titulo, img, tag, acab, itens):
    return f'''<div class="dp">
     <div class="dp-img"><img src="{IMG[img]}" alt=""><div class="tag">{E(tag)}</div></div>
     <div class="dp-txt"><div class="eyebrow">Ambiente</div><div class="rule"></div>
      <h2 class="h2">{E(titulo)}</h2>{mv(itens)}
      <div class="amb-nota" style="background:none;border-left-color:var(--line)">
        <div class="t">Acabamentos</div><p>{E(acab)}</p></div></div></div>'''
for k in range(0, len(AMB), 2):
    folha(f'<div class="duplo">{"".join(metade(*a) for a in AMB[k:k + 2])}</div>')
N_AMB = (_a0, N[0])

# ── a escolha: duas linhas, a diferença está na ferragem ────────────────
DIF = [
 ('Dobradiça', 'Häfele, com amortecimento e regulagem nos três sentidos.',
  'Blum, com amortecimento integrado e regulagem nos três sentidos.'),
 ('Corrediça', 'Oculta Häfele: o trilho corre por baixo da gaveta, com fechamento amortecido.',
  'Oculta Blum: o trilho some por baixo, a gaveta sai inteira e fecha amortecida.'),
 ('Articulador e pulsador', 'Blum.', 'Blum.'),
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
   'A mesma dobradiça em todas as portas de giro da casa, da cozinha aos quartos.']),
 ('Corrediça', 'Oculta, com amortecimento', [
   'O trilho corre <b>escondido por baixo da gaveta</b>: a lateral fica limpa.',
   'A gaveta sai inteira — é o que o gavetão da cozinha e a sapateira pedem.',
   'Fechamento amortecido: a gaveta se recolhe sozinha no fim do curso.']),
 ('Articulador e pulsador', 'Blum nas duas linhas', [
   'As básculas da cozinha <b>sobem e param</b> onde você soltou, no sistema de molas Blum.',
   'As portas sem puxador abrem com um toque, num pulsador mecânico, sem motor e sem fio.',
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
   <figure><img src="{IMG['closet-master']}" alt=""><figcaption>Portas de correr do closet master</figcaption></figure>
   <figure><img src="{IMG['cozinha']}" alt=""><figcaption>Básculas da cozinha</figcaption></figure></div>
 <div class="fers">{''.join(fcol(*f) for f in FER)}</div>
 <div class="garx"><div class="gselo"><b>{GAR['Blum']}</b><span>anos</span></div>
  <div><div class="k">Garantia Valvic · linha Blum</div>
   <div class="t">Trinta anos sobre a marcenaria e a ferragem de movimento da casa inteira.</div>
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
  ferragem</b>: dez anos na linha Häfele e trinta na linha Blum, para a casa inteira. Quem responde é a casa
  que desenhou, produziu e instalou o móvel — e o termo é <b>assinado no dia da entrega</b>, junto com o guia
  de conservação.</p>
 <div class="three" style="margin-top:6mm">
  <div><div class="eyebrow" style="margin-bottom:3mm">Como se aciona</div>{passos}</div>
  <div><div class="eyebrow" style="margin-bottom:3mm">O que o termo cobre</div>
   <div class="term"><div class="k">Marcenaria</div>
    <div class="s">Estrutura, painéis, frentes e acabamento, pelo prazo da linha escolhida.</div></div>
   <div class="term"><div class="k">Ferragem de movimento</div>
    <div class="s">Corrediça, dobradiça, articulador, pulsador e os sistemas de correr, pelo prazo da linha escolhida.</div></div>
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
N0 = N[0] + 1   # ⛔ a primeira folha com preço

# ── investimento ────────────────────────────────────────────────────────
rows = ''.join(
    f'<tr><td class="l">{E(NOME[a])}</td>'
    + ''.join(f'<td{" class=hi" if l == "Blum" else ""}>{brs(VAL[l][i])}</td>' for l in LIN)
    + '</tr>' for i, a in enumerate(ABAS))
def cartao(k):
    # ⭐ [Jonathan, 03/12/2026] "melhore o layout desses quadros": algarismo alinhado, quadro na altura da tabela,
    #   nome da linha em destaque com o selo de garantia ao lado, preço grande e o pagamento num rodapé
    hi = k == 'Blum'
    inteiro, cent = br(TOT[k]).split(',')
    return f'''<div class="tq{" hi" if hi else ""}">
   <div class="tq-top"><div><div class="tq-k">Linha</div><div class="tq-nm">{E(k)}</div></div>
     <div class="tq-g"><b>{GAR[k]}</b><span>anos de<br>garantia</span></div></div>
   <div class="tq-mid"><div class="tq-k">A casa completa</div>
     <div class="tq-v">{inteiro}<small>,{cent}</small></div></div>
   <div class="tq-ft"><span>Forma de pagamento</span><b>A combinar</b></div></div>'''
folha(f'''<div class="pad" style="padding-top:11mm">
 <div class="eyebrow">Investimento</div><div class="rule"></div>
 <h1 class="h1" style="margin:0 0 2mm">A casa, nas duas linhas.</h1>
 <p class="lead" style="max-width:235mm;font-size:9pt">Cada móvel foi levantado <b>peça por peça das pranchas
  de marcenaria</b>. A mesma casa, o mesmo desenho e os mesmos padrões: a diferença é a
  ferragem — e o tempo pelo qual respondemos por ela.</p>
 <div class="invx">
  <table class="inv inv13 inv16">
   <tr><th class="l">Ambiente</th>
    {''.join(f'<th{" class=hi" if l == "Blum" else ""}>{E(l)}</th>' for l in LIN)}</tr>
   {rows}
   <tr class="tot"><td class="l">A casa completa</td>
    {''.join(f'<td{" class=hi" if l == "Blum" else ""}>{brs(TOT[l])}</td>' for l in LIN)}</tr>
  </table>
  <div class="tqs">{cartao('Häfele')}{cartao('Blum')}</div>
 </div>
 <div class="incl"><b>Incluso nas duas linhas:</b> projeto executivo de marcenaria, material, usinagem,
  ferragem da linha escolhida, vidros reflecta, espelhos, tampos de vidro, sistemas de correr, a luz embutida,
  transporte, montagem e instalação — num só contrato, com uma só data.</div>
</div>''')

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
     <div class="s">Aprovado por vocês e pela {E(ARQ)} antes de qualquer corte.</div></div>
  </div>
  <div>
   <div class="term"><div class="k">Formas de pagamento</div><div class="v">A combinar</div>
     <div class="s">Definimos juntos a entrada e as parcelas, de acordo com o cronograma da obra.</div></div>
  </div>
  <div class="fora">
   <div class="eyebrow" style="margin-bottom:3mm">O que não está nesta proposta</div>
   <ul>
    <li><div class="k">Pedra</div><div class="v">Bancadas, frontões, soleiras e a frente dos sóculos em
      pedra.</div></li>
    <li><div class="k">Eletros, metais e box</div><div class="v">Eletrodomésticos, cubas, torneiras,
      chopeira, box de vidro dos banheiros e ar-condicionado.</div></li>
    <li><div class="k">Móveis soltos e decoração</div><div class="v">Sofás, mesas, cadeiras, colchões,
      tapetes, cortinas, luminárias e objetos.</div></li>
    <li><div class="k">Peças só das imagens</div><div class="v">O que aparece nas imagens e não está nas
      pranchas de marcenaria entra por aditivo, depois de desenhado.</div></li>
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
  <div class="cv-s">Obrigado pela confiança. O projeto da {E(ARQ)} sai da nossa
   fábrica e chega instalado.</div>
  <div class="cv-meta">
   <div><div class="k">Proposta</div><div class="v">{E(CLIENTE)}</div></div>
   <div><div class="k">Validade</div><div class="v">{E(VALIDADE)}</div></div>
  </div>
 </div>
 <div class="cv-r"><img src="{IMG['sala-cozinha']}" alt="" style="object-position:50% 50%"></div>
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
           'Jessica', 'Jéssica', 'Orlando', 'Ivone', 'Lara', 'Isabela', 'Lívia', 'Costa Laguna', 'Hettich', 'Hardt',
           'Telescópica', 'telescópica'):
    assert _c not in _t, f'⛔⛔ VESTÍGIO DE OUTRO CLIENTE OU LINHA: {_c}'
assert not [c for c in '⭐⛔⚠' if c in ''.join(S)], '⛔ marcação interna'
for _p in ('cartão', 'cartao', 'desconto', 'margem', 'custo direto', 'mc '):
    assert _p not in _t.lower(), f'⛔ a peça fala em "{_p}"'
_amb = re.sub(r'<[^>]+>', ' ', re.sub(r'data:[^"]+', '', ''.join(S[N_AMB[0] - 1:N_AMB[1]])))
assert not re.search(r'\d+\s*(cm|mm|m²|m\b)', _amb), '⛔ medida na descrição'
assert not re.search(r'\b(\d+|duas|dois|três|quatro|cinco|seis|sete|oito|nove|dez)\s+(portas?|folhas?|gavet\w+|básculas?|nichos?|prateleiras?)', _amb, re.I), '⛔ contagem'

OUT = R / 'proposta-paulo-cesar-edilene.html'
OUT.write_text(HTML, encoding='utf-8')
PDF = R / 'proposta-paulo-cesar-edilene.pdf'
subprocess.run(['node', str(P / 'render-pdf.js'), str(OUT), str(PDF)], check=True,
               env=dict(os.environ, NODE_PATH='/opt/node22/lib/node_modules'))
print(f'{PDF.name} · {NF} folhas · {PDF.stat().st_size // 1024} kB · primeiro preço na folha {N0}')
for l in LIN:
    print(f'  {l:7s} {br(TOT[l])}')
