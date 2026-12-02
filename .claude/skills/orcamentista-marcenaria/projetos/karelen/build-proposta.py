# -*- coding: utf-8 -*-
"""Monta a proposta da Residência Henrique e Karylen em HTML (A4 paisagem).

Padrão visual tirado da proposta do Michel Cezar Tuler (ICA), por amostragem de
pixel do PDF que o Jonathan mandou:
  fundo escuro #241F1B · ouro #9C7A3C · ouro claro #C6A567
  creme de tabela #F5EEDF · creme de caixa #FAF7F1 · texto #1C1916
Títulos em serifa, corpo em sans, eyebrows em caixa alta com tracking largo.

Preços: karelen/proposta-itens.json, gerado por cenarios.py.
Texto:  karelen/texto-proposta.py
Imagens: renders da APRESENTAÇÃO KARYLEN E HENRIQUE, recortados em ../img.

  python3 build-proposta.py <dir-das-imagens> <saida.html>
"""
import base64, json, os, sys, importlib.util

AQUI = os.path.dirname(os.path.abspath(__file__))
IMGDIR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, 'img')
SAIDA  = sys.argv[2] if len(sys.argv) > 2 else os.path.join(AQUI, 'proposta-karylen.html')

spec = importlib.util.spec_from_file_location('txt', os.path.join(AQUI, 'texto-proposta.py'))
txt = importlib.util.module_from_spec(spec); spec.loader.exec_module(txt)
AMB = txt.AMB

ITENS = json.load(open(os.path.join(AQUI, 'proposta-itens.json'), encoding='utf-8'))

CLIENTE   = 'Karylen e Henrique'
LOCAL     = 'Brisas da Pampulha · BH'
ARQ       = 'Estúdio Roiz'
DATA      = 'Dezembro de 2026'
RODAPE    = 'VALVIC · KARYLEN E HENRIQUE'
CAPA_IMG  = 'pg07'
FIM_IMG   = 'pg04'
TIRA      = ['pg12', 'pg41', 'pg57']

def brl(v):
    return 'R$ ' + format(int(round(v)), ',d').replace(',', '.')

def b64(nome):
    p = os.path.join(IMGDIR, nome + '.jpg')
    with open(p, 'rb') as f:
        return 'data:image/jpeg;base64,' + base64.b64encode(f.read()).decode()

# ── preços por ambiente, na ordem das abas ────────────────────────────────────
ORDEM = list(AMB.keys())
porAmb = {a: [i for i in ITENS if i['ambiente'] == a] for a in ORDEM}
for a in ORDEM:
    n_txt, n_json = len(AMB[a]['itens']), len(porAmb[a])
    if n_txt != n_json:
        raise SystemExit('⛔ %s: %d móveis no texto x %d no orçamento' % (a, n_txt, n_json))
TOT_B = sum(i['preco_blum'] for i in ITENS)
TOT_H = sum(i['preco_hettich'] for i in ITENS)
DIF   = TOT_B - TOT_H

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
:root{--dark:#241F1B;--gold:#9C7A3C;--goldlt:#C6A567;--cream:#F5EEDF;
      --soft:#FAF7F1;--ink:#1C1916;--muted:#565351;--line:#E4E0D8}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:Arial,Helvetica,sans-serif;color:var(--ink);background:#555}
@page{size:297mm 210mm;margin:0}
.page{width:297mm;height:210mm;position:relative;overflow:hidden;background:#fff;
      page-break-after:always;break-after:page}
.page:last-child{page-break-after:auto}
.pad{position:absolute;left:18mm;right:18mm;top:14mm;bottom:16mm}
.eyebrow{font-size:8.5px;letter-spacing:.24em;text-transform:uppercase;color:var(--gold);
         font-weight:700}
.eyebrow.ln::after{content:"";display:block;width:30px;height:2px;background:var(--gold);
         margin-top:7px}
h1{font-family:Georgia,'Times New Roman',serif;font-weight:400;font-size:31px;
   line-height:1.16;color:var(--ink);letter-spacing:-.008em}
h2{font-family:Georgia,'Times New Roman',serif;font-weight:400;font-size:21px;
   line-height:1.25;color:var(--ink)}
p{font-size:10.5px;line-height:1.65;color:var(--muted)}
.lead{font-size:11px;line-height:1.7;color:#3A3733}
.badge{position:absolute;top:0;right:0;background:var(--gold);color:#fff;font-size:8px;
       font-weight:700;letter-spacing:.2em;padding:9px 24px}
.foot{position:absolute;left:18mm;right:18mm;bottom:9mm;display:flex;
      justify-content:space-between;font-size:7.5px;letter-spacing:.2em;color:#A8A49C}
.note{background:var(--soft);border-left:3px solid var(--gold);padding:13px 17px}
.note h4{font-size:8px;letter-spacing:.22em;color:var(--gold);font-weight:700;
         text-transform:uppercase;margin-bottom:7px}
.note p{font-size:9.5px;line-height:1.62}

/* capa e contracapa */
.cover{display:flex;height:100%}
.cover .txt{width:44%;background:var(--dark);padding:17mm 14mm;display:flex;
            flex-direction:column;position:relative}
.cover .txt .brand{font-size:9px;letter-spacing:.42em;color:var(--goldlt);font-weight:700}
.cover h1{color:#F6F1E7;font-size:46px;line-height:1.08;margin-top:16mm}
.cover .sub{color:#CFC8BC;font-size:10.5px;line-height:1.6;margin-top:7mm}
.cover .grid{margin-top:auto;border-top:1px solid #4A413A;padding-top:7mm;
             display:grid;grid-template-columns:1fr 1fr;gap:6mm 8mm}
.cover .grid .k{font-size:7.5px;letter-spacing:.22em;color:var(--goldlt);font-weight:700}
.cover .grid .v{font-size:10px;color:#EDE7DC;margin-top:4px}
.cover .tag{font-size:7.5px;letter-spacing:.22em;color:#7E756B;margin-top:7mm}
.cover .ph{width:56%;background-size:cover;background-position:center}

/* ambiente */
.env{display:flex;height:100%}
.env .ph{width:57%;background-size:cover;background-position:center;position:relative}
.env .ph .lbl{position:absolute;left:0;bottom:11mm;background:rgba(36,31,27,.88);color:#EDE7DC;
      font-size:8px;letter-spacing:.2em;padding:7px 16px;font-weight:700}
.env .col{width:43%;padding:14mm 13mm 8mm 11mm;display:flex;flex-direction:column;
        overflow:hidden;position:relative}
.env .num{font-family:Georgia,serif;font-size:21px;color:var(--gold);line-height:1}
.env h1{font-size:26px;margin:7px 0 9mm}
.env ul{list-style:none;flex:1}
.env li{border-bottom:1px solid var(--line);padding:5.5px 0 5.5px 13px;position:relative;
        font-size:9px;line-height:1.52;color:var(--muted)}
.env.tight li{font-size:8.1px;line-height:1.45;padding:3.6px 0 3.6px 11px}
.env.tight li::before{top:9px;width:3px;height:3px}
.env.tight .note p{font-size:8.6px;line-height:1.5}
.env.tight h1{font-size:23px;margin-bottom:6mm}
.env li:last-child{border-bottom:0}
.env li::before{content:"";position:absolute;left:0;top:11px;width:4px;height:4px;
        background:var(--goldlt)}
.env li b{color:var(--ink);font-weight:700}
.env .mat{font-size:7px;letter-spacing:.15em;color:#A8A49C;line-height:1.7;
        margin-top:6mm;text-transform:uppercase}
.env .cfoot{display:flex;justify-content:space-between;font-size:7.5px;letter-spacing:.2em;
        color:#A8A49C;margin-top:5mm;padding-top:4mm;border-top:1px solid var(--line)}

/* tabelas */
table{border-collapse:collapse;width:100%}
.tbl th{font-size:7.5px;letter-spacing:.2em;color:#8E8A82;font-weight:700;text-align:left;
        padding:0 0 7px;text-transform:uppercase}
.tbl th.r,.tbl td.r{text-align:right}
.tbl td{font-size:9.5px;padding:7px 0;border-bottom:1px solid var(--line);color:var(--ink)}
.tbl td.r{font-weight:700;background:var(--cream);padding-right:10px}
.tbl th.r{background:var(--cream);padding-right:10px;padding-top:7px}
.tot{font-family:Georgia,serif;font-size:28px;color:var(--ink);margin-top:3px}

/* comparativo */
.cmp td,.cmp th{padding:10px 12px;font-size:10px;border-bottom:1px solid var(--line)}
.cmp th{font-size:7.5px;letter-spacing:.2em;color:#8E8A82;font-weight:700;text-align:center}
.cmp .k{color:var(--muted);font-size:9.5px}
.cmp .a{background:var(--cream);text-align:center;font-weight:700}
.cmp .b{text-align:center}
.cmp .big{font-family:Georgia,serif;font-size:17px;font-weight:400}
.cmp .inv{font-family:Georgia,serif;font-size:17px;border-bottom:0;padding-top:14px}

/* blocos */
.cols2{display:grid;grid-template-columns:1fr 1fr;gap:9mm}
.cols3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8mm}
.cols4{display:grid;grid-template-columns:repeat(4,1fr);gap:7mm}
.kpi .n{font-family:Georgia,serif;font-size:40px;line-height:1;color:var(--ink)}
.kpi .l{font-size:7.5px;letter-spacing:.2em;color:var(--gold);font-weight:700;margin-top:6px;
        text-transform:uppercase}
.step .t{font-size:8px;letter-spacing:.2em;color:var(--gold);font-weight:700;
        border-top:2px solid var(--gold);padding-top:8px;text-transform:uppercase}
.step .s{font-size:8.5px;color:#8E8A82;margin:3px 0 9px}
.step ol{list-style:none;counter-reset:s}
.step li{counter-increment:s;font-size:9px;line-height:1.5;color:var(--ink);
        padding:5px 0 5px 20px;position:relative;border-bottom:1px solid var(--line)}
.step li::before{content:counter(s,decimal-leading-zero);position:absolute;left:0;top:5px;
        font-size:8px;color:var(--goldlt);font-weight:700}
.idx{display:grid;grid-template-columns:1fr 1fr;gap:0 10mm}
.idx .row{display:flex;gap:9px;padding:5.5px 0;border-bottom:1px solid var(--line);
        font-size:9px;align-items:baseline}
.idx .row .n{color:var(--goldlt);font-weight:700;width:17px;flex:none}
.idx .row .m{color:var(--ink);font-weight:700;width:52mm;flex:none}
.idx .row .d{color:#9A968E;font-size:7.5px;letter-spacing:.08em;text-transform:uppercase}
.strip{position:absolute;left:0;right:0;bottom:0;display:grid;
       grid-template-columns:repeat(3,1fr);gap:6mm;height:40mm}
.strip div{background-size:cover;background-position:center;position:relative}
.strip div span{position:absolute;left:0;bottom:0;background:rgba(36,31,27,.85);color:#EDE7DC;
       font-size:7px;letter-spacing:.18em;padding:5px 11px;font-weight:700}
.dark{background:var(--dark);color:#EDE7DC}
.dark h1,.dark h2{color:#F6F1E7}
.dark p{color:#BFB8AC}
.dark .eyebrow{color:var(--goldlt)}
.dark .eyebrow.ln::after{background:var(--goldlt)}
"""

def page(inner, cls='', foot=True, n=None):
    f = ('<div class="foot"><span>%s</span><span>%s</span></div>' % (RODAPE, n or '')) if foot else ''
    return '<div class="page %s">%s%s</div>\n' % (cls, inner, f)

P = []

# 1 · capa ────────────────────────────────────────────────────────────────────
P.append(page("""<div class="cover">
 <div class="txt">
  <div class="brand">VALVIC MARCENARIA</div>
  <h1>Karylen<br>e Henrique</h1>
  <div class="sub">Quinze ambientes de uma casa inteira,<br>do primeiro desenho ao dia da instalação.</div>
  <div class="grid">
   <div><div class="k">PROJETO</div><div class="v">%s</div></div>
   <div><div class="k">LOCAL</div><div class="v">%s</div></div>
   <div><div class="k">CENÁRIOS</div><div class="v"><b>Blum</b> · Hettich</div></div>
   <div><div class="k">DATA</div><div class="v">%s</div></div>
  </div>
  <div class="tag">PROPOSTA DE MARCENARIA &nbsp;·&nbsp; VALVIC · VARGAS DECOR</div>
 </div>
 <div class="ph" style="background-image:url('%s')"></div>
</div>""" % (ARQ, LOCAL, DATA, b64(CAPA_IMG)), foot=False))

# 2 · o que esta casa pede ─────────────────────────────────────────────────────
P.append(page("""<div class="pad">
 <div class="eyebrow ln">O QUE ESTA CASA PEDE</div>
 <h1 style="margin-top:9mm;max-width:155mm">Uma casa inteira.<br>Uma empresa só.</h1>
 <div class="cols2" style="margin-top:11mm">
  <div>
   <p class="lead">Quinze ambientes de uma casa inteira, um só projeto do %s — marcenaria,
   serralheria, vidro, espelho, palhinha, esquadria de alumínio e iluminação — e uma só empresa
   respondendo por tudo o que está nestas folhas: um contrato, uma data, um nome para chamar.</p>
   <p style="margin-top:6mm">Da despensa ao banho da suíte master, cada ambiente tem aqui a sua
   folha, com os móveis que a Valvic executa ali, como cada um abre e o que entra no mesmo
   contrato. Nada do que está desenhado nas pranchas ficou de fora da conta, e nada que não está
   desenhado entrou nela.</p>
  </div>
  <div>
   <div class="cols2">
    <div class="kpi"><div class="n">15</div><div class="l">AMBIENTES</div></div>
    <div class="kpi"><div class="n">59</div><div class="l">MÓVEIS</div></div>
   </div>
   <div class="cols2" style="margin-top:9mm">
    <div class="kpi"><div class="n">152</div><div class="l">CHAPAS DE MDF</div></div>
    <div class="kpi"><div class="n">2</div><div class="l">CENÁRIOS DE FERRAGEM</div></div>
   </div>
   <div class="note" style="margin-top:11mm">
    <h4>LEVANTADO PEÇA A PEÇA</h4>
    <p>Este orçamento não foi estimado por metro linear. Cada móvel foi desenhado peça a peça —
    lateral, tampo, prateleira, frente, fundo — e cada chapa, fita, ferragem e serviço de terceiro
    entrou pelo nome. É por isso que a diferença entre os dois cenários de ferragem pode ser
    mostrada com esta precisão.</p>
   </div>
  </div>
 </div>
</div>""" % ARQ, n='02'))

# 3 · a empresa ────────────────────────────────────────────────────────────────
P.append(page("""<div class="pad">
 <div class="eyebrow ln">A EMPRESA E A INFRAESTRUTURA</div>
 <h1 style="margin-top:9mm;max-width:170mm">A Valvic articula todas as soluções do projeto.</h1>
 <div class="cols2" style="margin-top:10mm">
  <div>
   <p class="lead">Uma casa de quinze ambientes raramente se perde na marcenaria. Ela se perde na
   costura entre os ofícios, quando cada um chega com contrato próprio, prazo próprio e medida
   própria: o vidraceiro atrasa, a esquadria vem com a cota de antes, o tapeceiro da palhinha
   aparece depois da instalação — e alguém tem de decidir quem espera quem. Esse alguém costuma
   ser o dono da casa.</p>
   <p style="margin-top:6mm">Aqui não há essa costura para fazer: os ofícios que esta proposta
   reúne entram no mesmo escopo, no mesmo contrato e na mesma data. Um interlocutor, uma data,
   uma responsabilidade.</p>
  </div>
  <div class="cols2">
   <div>
    <div class="eyebrow">NO MESMO CONTRATO</div>
    <ul style="list-style:none;margin-top:8px">
     <li style="font-size:9.5px;color:#1C1916;padding:5px 0;border-bottom:1px solid #E4E0D8">Marcenaria e usinagem</li>
     <li style="font-size:9.5px;color:#1C1916;padding:5px 0;border-bottom:1px solid #E4E0D8">Vidro e espelho</li>
     <li style="font-size:9.5px;color:#1C1916;padding:5px 0;border-bottom:1px solid #E4E0D8">Esquadria de alumínio</li>
     <li style="font-size:9.5px;color:#1C1916;padding:5px 0;border-bottom:1px solid #E4E0D8">Serralheria</li>
     <li style="font-size:9.5px;color:#1C1916;padding:5px 0;border-bottom:1px solid #E4E0D8">Palhinha natural trançada</li>
     <li style="font-size:9.5px;color:#1C1916;padding:5px 0;border-bottom:1px solid #E4E0D8">Iluminação embutida</li>
     <li style="font-size:9.5px;color:#1C1916;padding:5px 0">Frete, montagem e instalação</li>
    </ul>
   </div>
   <div>
    <div class="note">
     <h4>FÁBRICA PRÓPRIA</h4>
     <p>O móvel é cortado, usinado e montado na nossa fábrica, e é lá que ele é testado antes de
     sair. Quem confere o móvel montado é a mesma pessoa que o detalhou.</p>
    </div>
    <div class="note" style="margin-top:7mm">
     <h4>UM SÓ CONTRATO</h4>
     <p>Vocês não contratam vidraceiro, serralheiro nem tapeceiro à parte. Eles entram no nosso
     escopo, e a Valvic responde por eles.</p>
    </div>
   </div>
  </div>
 </div>
</div>""", n='03'))

# 4 · o caminho ────────────────────────────────────────────────────────────────
P.append(page("""<div class="pad">
 <div class="eyebrow ln">O CAMINHO DO SEU PROJETO</div>
 <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:9mm">
  <h1 style="max-width:120mm">Doze etapas,<br>um só responsável</h1>
  <p style="max-width:105mm;text-align:right">Da sua decisão até a sua casa pronta são doze
  etapas — e nenhuma delas muda de dono.</p>
 </div>
 <div class="cols4 step" style="margin-top:12mm">
  <div><div class="t">PARTIDA</div><div class="s">da decisão ao contrato</div>
   <ol><li>Aprovação desta proposta</li><li>Contrato e primeira parcela</li>
       <li>Medição técnica na obra</li></ol></div>
  <div><div class="t">ENGENHARIA</div><div class="s">da obra ao arquivo de máquina</div>
   <ol start="4"><li>Detalhamento de execução</li><li>Aprovação de vocês e do %s</li>
       <li>Plano de corte e compra</li></ol></div>
  <div><div class="t">FÁBRICA</div><div class="s">onde o móvel nasce e é testado</div>
   <ol start="7"><li>Corte e usinagem</li><li>Montagem e regulagem</li>
       <li>Conferência do móvel montado</li></ol></div>
  <div><div class="t">ENTREGA</div><div class="s">da nossa fábrica à sua casa</div>
   <ol start="10"><li>Embalagem e transporte</li><li>Instalação e ajuste fino</li>
       <li>Vistoria e termo de garantia</li></ol></div>
 </div>
 <div class="note" style="position:absolute;left:0;right:0;bottom:0">
  <h4>A MEDIÇÃO TÉCNICA TEM DATA PRÓPRIA</h4>
  <p>O prazo de execução conta da aprovação do detalhamento, não da assinatura. A medição entra
  antes disso e depende da obra: parede revestida, piso assentado e, nos banhos e na cozinha, a
  pedra já instalada — porque a altura dos gaveteiros suspensos sai dela.</p>
 </div>
</div>""" % ARQ, n='04'))

# 5 · quem responde ────────────────────────────────────────────────────────────
P.append(page("""<div class="env">
 <div class="col" style="width:46%%;padding:17mm 11mm 9mm 13mm">
  <div class="eyebrow ln">QUEM RESPONDE</div>
  <h1 style="margin-top:9mm;font-size:27px">Uma arquiteta responsável, do começo ao fim</h1>
  <p class="lead" style="margin-top:7mm">Do orçamento aprovado à entrega, o seu projeto tem uma
  arquiteta responsável. É ela que está na obra no dia da medição, detalha a execução junto com o
  %s, confere o móvel montado na fábrica e está na sua casa no dia da instalação.</p>
  <p style="margin-top:5mm">Vocês não explicam o seu projeto duas vezes. Falam sempre com a mesma
  pessoa — e essa pessoa conhece o projeto inteiro, não um ambiente dele.</p>
  <div class="note" style="margin-top:auto">
   <h4>O QUE ISSO MUDA NA PRÁTICA</h4>
   <p>Quando o vidro de uma espelheira chega com 3 mm a mais, não é vocês que descobrem. Quando a
   pedra atrasa e o gaveteiro depende dela, a data se reorganiza dentro da nossa casa, não na de
   vocês.</p>
  </div>
 </div>
 <div class="ph" style="width:54%%;background-image:url('%s')">
  <div class="lbl">SUÍTE MASTER</div>
 </div>
</div>""" % (ARQ, b64('pg41')), n='05'))

# 6 · índice dos ambientes ─────────────────────────────────────────────────────
rows = ''
for n, a in enumerate(ORDEM, 1):
    d = AMB[a]
    mat = ' · '.join(d['mat'].split(' · ')[:2])
    rows += ('<div class="row"><span class="n">%02d</span><span class="m">%s</span>'
             '<span class="d">%s</span></div>') % (n, d['nome'], mat)
P.append(page("""<div class="pad">
 <div class="eyebrow ln">OS AMBIENTES</div>
 <h1 style="margin-top:8mm">Quinze ambientes,<br>uma casa inteira.</h1>
 <p style="margin-top:5mm">Uma folha para cada um, com o que a Valvic executa ali e o que entra no
 mesmo contrato.</p>
 <div class="idx" style="margin-top:8mm">%s</div>
</div>""" % rows, n='06'))

# 7..21 · uma folha por ambiente ───────────────────────────────────────────────
for n, a in enumerate(ORDEM, 1):
    d = AMB[a]
    lis = ''.join('<li><b>%s</b> %s</li>' % (nome, desc) for nome, desc in d['itens'])
    tight = ' tight' if len(d['itens']) >= 6 else ''
    P.append(page("""<div class="env%s">
 <div class="ph" style="background-image:url('%s')"><div class="lbl">%s</div></div>
 <div class="col">
  <div class="num">%02d</div>
  <div class="eyebrow" style="letter-spacing:.3em">AMBIENTE</div>
  <h1>%s</h1>
  <ul>%s</ul>
  <div class="note" style="margin-top:6mm"><h4>O QUE ESTE AMBIENTE PEDE</h4><p>%s</p></div>
  <div class="mat">%s</div>
  <div class="cfoot"><span>%s</span><span>%02d</span></div>
 </div>
</div>""" % (tight, b64(d['render']), d['nome'].upper(), n, d['nome'], lis, d['pede'],
             d['mat'], RODAPE, n + 6), foot=False))

# 22 · a ferragem ──────────────────────────────────────────────────────────────
P.append(page("""<div class="pad">
 <div class="eyebrow ln">A FERRAGEM</div>
 <div class="cols2" style="margin-top:9mm">
  <div>
   <h1>A parte do móvel que vocês só descobrem no terceiro ano.</h1>
   <div class="note" style="margin-top:9mm">
    <h4>O QUE MUDA ENTRE OS DOIS CENÁRIOS</h4>
    <p>Só a dobradiça e a corrediça de gaveta. O articulador das básculas, o pulsador e a
    corrediça de abertura por toque são Blum nos dois — e o projeto executivo, a fábrica, a
    equipe e a arquiteta responsável são os mesmos.</p>
   </div>
  </div>
  <div>
   <p class="lead">Chapa, cor e puxador vocês conferem no dia da entrega. Dobradiça e corrediça,
   não: essas vocês só descobrem no terceiro ano, quando a porta começa a cair ou a gaveta a
   raspar. É por isso que a ferragem tem folha própria neste caderno — e dois cenários abertos,
   para vocês decidirem com a informação na mão.</p>
   <p style="margin-top:5mm">A comparação entre os dois é série contra série, pelo mesmo tipo de
   ensaio: ciclos de abrir e fechar na dobradiça. Comparar marca com marca não diz nada, porque
   cada fabricante tem linha de entrada e linha de topo, e o ensaio muda muito de uma para a
   outra. Nos dois cenários desta casa entram as séries de topo.</p>
   <p style="margin-top:5mm">A Valvic articula todas as soluções do projeto, e a ferragem é uma
   delas. Ela não é item que vocês compram à parte: sai no mesmo contrato da marcenaria, já
   instalada e regulada, e a Valvic responde por ela. Nas folhas seguintes, cada cenário com o
   que tem atrás de si.</p>
  </div>
 </div>
 <div class="strip">%s</div>
</div>""" % ''.join('<div style="background-image:url(\'%s\')"><span>%s</span></div>' % (
      b64(i), t) for i, t in zip(TIRA, ['COZINHA', 'SUÍTE MASTER', 'SUÍTE 02'])), n='22'))

# 23 · cenário Blum ────────────────────────────────────────────────────────────
P.append(page("""<div class="badge">O CENÁRIO RECOMENDADO</div>
<div class="pad">
 <div class="eyebrow ln">O CENÁRIO QUE A VALVIC RECOMENDA</div>
 <h1 style="margin-top:8mm">Blum. É aqui que a Valvic não abre mão.</h1>
 <div style="display:grid;grid-template-columns:62mm 62mm 1fr;gap:9mm;margin-top:10mm">
  <div class="kpi"><div class="n">30 anos</div><div class="l">DE GARANTIA · LINHA BLUM</div></div>
  <div class="kpi"><div class="n">200.000</div><div class="l">CICLOS DE ENSAIO NA DOBRADIÇA</div>
   <p style="font-size:9px;margin-top:7px">São vinte anos abrindo a mesma porta mais de vinte
   vezes por dia. É o número que a Blum publica para os ensaios de durabilidade das suas
   dobradiças: ensaio de laboratório, sobre amostra, e não promessa de prazo.</p></div>
  <p class="lead">A ferragem é a parte do móvel que vocês vão acionar dezenas de vezes por dia e
  nunca olhar. É nela que a Valvic não abre mão, justamente porque aqui a diferença não aparece
  na foto — ela aparece no terceiro ano. A Blum é austríaca, familiar, e é a marca que o cliente
  informado pede pelo nome.</p>
 </div>
 <div class="cols3" style="margin-top:12mm">
  <div><h2 style="font-size:14px">O que está atrás dos 200.000 ciclos</h2>
   <p style="margin-top:6px">O ensaio é de tipo: a dobradiça vai ao laboratório e é aberta e
   fechada até o número publicado, com a carga da folha. Não é garantia de prazo — é o que a peça
   aguentou em bancada.</p></div>
  <div><h2 style="font-size:14px">Áustria, 1952, e ainda da família</h2>
   <p style="margin-top:6px">Julius Blum era ferreiro. A casa segue familiar, fabrica a própria
   ferragem e publica os próprios ensaios.</p></div>
  <div><h2 style="font-size:14px">Reposição dentro do Brasil</h2>
   <p style="margin-top:6px">A Blum tem empresa própria no país. Peça de reposição e assistência
   técnica não dependem de importação a cada chamado.</p></div>
 </div>
 <div class="note" style="margin-top:10mm">
  <h4>NESTA CASA, O CENÁRIO BLUM SÃO</h4>
  <p>94 dobradiças Clip Top com amortecimento · 76 gavetas em corrediça oculta Movento de extração
  total · 8 gavetas em corrediça de abertura por toque · 17 básculas em articulador AVENTOS ·
  5 pulsadores TIP-ON.</p>
 </div>
</div>""", n='23'))

# 24 · o que não entra na escolha ──────────────────────────────────────────────
P.append(page("""<div class="pad">
 <div class="eyebrow ln">O QUE NÃO ENTRA NA ESCOLHA</div>
 <h1 style="margin-top:8mm;max-width:175mm">Nos dois cenários, articulador, pulsador e abertura
 por toque são Blum.</h1>
 <div class="cols2" style="margin-top:9mm">
  <div>
   <p class="lead">Esta é a parte que a casa não negocia. O articulador é o sistema de molas que
   levanta a frente basculante e a segura onde vocês deixaram: é a peça que recebe o peso inteiro
   da porta, todos os dias, com vocês embaixo dela. O pulsador é a abertura por toque da porta e
   da báscula: leva a pancada do dedo e do joelho, dezenas de vezes por dia.</p>
   <p style="margin-top:5mm">Na gaveta, quem abre ao toque é a própria corrediça, que já vem com
   essa função — gaveta não leva pulsador. São as ferragens que o morador aciona com mais força e
   mais vezes, e as que, quando falham, param o móvel inteiro. Por isso não entram na comparação.</p>
  </div>
  <div class="cols3">
   <div><div class="eyebrow">ARTICULADOR</div>
    <h2 style="font-size:14px;margin-top:7px">AVENTOS · Blum</h2>
    <p style="margin-top:6px">Sistema de molas. A frente sobe e para onde você deixou. Dimensionado
    pela altura e pelo peso de cada folha, pela tabela do fabricante.</p>
    <p style="margin-top:6px;color:var(--gold);font-weight:700;font-size:9px">17 básculas</p></div>
   <div><div class="eyebrow">PULSADOR</div>
    <h2 style="font-size:14px;margin-top:7px">TIP-ON · Blum</h2>
    <p style="margin-top:6px">Abertura por toque, cem por cento mecânica. Sem motor, sem cabo e sem
    nada para ligar na tomada.</p>
    <p style="margin-top:6px;color:var(--gold);font-weight:700;font-size:9px">5 frentes</p></div>
   <div><div class="eyebrow">ABERTURA POR TOQUE NA GAVETA</div>
    <h2 style="font-size:14px;margin-top:7px">Corrediça Blum</h2>
    <p style="margin-top:6px">A função vem dentro da própria corrediça. É o que o projeto pede nas
    escrivaninhas das duas suítes.</p>
    <p style="margin-top:6px;color:var(--gold);font-weight:700;font-size:9px">8 gavetas</p></div>
  </div>
 </div>
 <div class="note" style="position:absolute;left:0;right:0;bottom:0">
  <h4>O QUE MUDA ENTRE OS CENÁRIOS</h4>
  <p>Dobradiça e corrediça de gaveta. Só isso — e é por isso que, nas duas folhas de investimento
  que seguem, o móvel que não leva ferragem de movimento sai exatamente pelo mesmo valor nos dois
  cenários. Onde o preço muda, mudou a ferragem.</p>
 </div>
</div>""", n='24'))

# 25 · cenário Hettich ─────────────────────────────────────────────────────────
P.append(page("""<div class="pad">
 <div class="eyebrow ln">O SEGUNDO CENÁRIO — REFERÊNCIA EUROPEIA</div>
 <h1 style="margin-top:8mm">Hettich. Alemã, de 1888, e sem meio-termo.</h1>
 <div style="display:grid;grid-template-columns:62mm 62mm 1fr;gap:9mm;margin-top:10mm">
  <div class="kpi"><div class="n">10 anos</div><div class="l">DE GARANTIA · LINHA HETTICH</div></div>
  <div class="kpi"><div class="n">80.000</div><div class="l">CICLOS DE ENSAIO NA DOBRADIÇA</div>
   <p style="font-size:9px;margin-top:7px">Vem de relatório de ensaio da própria Hettich, pela
   DIN EN 15570 / ISO 4769, nível 3 — o nível mais alto da norma europeia. São menos ciclos que no
   outro cenário, e é o mesmo tipo de ensaio: por isso a comparação entre os dois é justa.</p></div>
  <p class="lead">A Hettich é a outra casa europeia de referência: carga declarada por norma,
  amortecimento dentro da própria peça, montagem e regulagem sem ferramenta. É ferragem que a
  Valvic especifica sem ressalva técnica e assina do mesmo jeito. O que muda neste cenário é a
  dobradiça e a corrediça de gaveta — articulador, pulsador e abertura por toque continuam Blum,
  também aqui.</p>
 </div>
 <div class="cols3" style="margin-top:12mm">
  <div><h2 style="font-size:14px">Alemã, familiar, desde 1888</h2>
   <p style="margin-top:6px">Fundada em Herford. Segue familiar e fabrica a própria ferragem, com
   ensaio publicado por norma europeia.</p></div>
  <div><h2 style="font-size:14px">Sensys: a dobradiça</h2>
   <p style="margin-top:6px">Amortecimento integrado ao corpo da dobradiça, sem peça aplicada, e
   regulagem nos três eixos sem ferramenta.</p></div>
  <div><h2 style="font-size:14px">Quadro e Actro: as corrediças</h2>
   <p style="margin-top:6px">Corrediça oculta de extração total, com carga declarada por norma e
   amortecimento no próprio perfil.</p></div>
 </div>
 <div class="note" style="margin-top:10mm">
  <h4>NESTA CASA, O CENÁRIO HETTICH SÃO</h4>
  <p>94 dobradiças Sensys com amortecimento · 76 gavetas em corrediça oculta Hettich de extração
  total · e, sem mudança, as 8 gavetas de abertura por toque, as 17 básculas em articulador
  AVENTOS e os 5 pulsadores TIP-ON, todos Blum.</p>
 </div>
</div>""", n='25'))

# 26 · a garantia ──────────────────────────────────────────────────────────────
P.append(page("""<div class="pad">
 <div class="eyebrow ln">A GARANTIA</div>
 <h1 style="margin-top:8mm;max-width:175mm">A garantia que vale aqui é a nossa.</h1>
 <p class="lead" style="margin-top:7mm;max-width:195mm">A Valvic dá garantia sobre a marcenaria, e
 o prazo acompanha a ferragem de movimento do projeto: trinta anos no cenário Blum, dez no cenário
 Hettich. Quem responde é a casa que desenhou, produziu e instalou o móvel. Vocês não falam com
 fabricante nenhum — abrem um chamado com a Valvic, e a Valvic responde.</p>
 <div style="display:grid;grid-template-columns:52mm 52mm 1fr;gap:10mm;margin-top:13mm">
  <div class="kpi"><div class="n">30</div><div class="l">ANOS · CENÁRIO BLUM</div></div>
  <div class="kpi"><div class="n">10</div><div class="l">ANOS · CENÁRIO HETTICH</div></div>
  <div>
   <div class="eyebrow">O TERMO · O QUE ESTÁ ESCRITO</div>
   <p style="margin-top:8px">A garantia cobre defeito de fabricação e de montagem da marcenaria:
   estrutura, colagem, fita, usinagem e a ferragem de movimento que esta proposta nomeia.
   Instalação e regulagem têm dois anos. O termo é assinado na entrega, com o número de cada
   ambiente desta proposta.</p>
   <p style="margin-top:6px">Não cobre mau uso, excesso de carga, umidade por vazamento ou obra,
   nem peça trocada por terceiro. Vidro, espelho e pedra seguem a garantia do seu próprio
   fornecedor contra defeito de fabricação — a instalação é nossa.</p>
  </div>
 </div>
 <div class="note" style="position:absolute;left:0;right:0;bottom:0">
  <h4>POR QUE O PRAZO ACOMPANHA A FERRAGEM</h4>
  <p>Porque é a ferragem de movimento que define quanto tempo o móvel continua funcionando como no
  dia da entrega. A caixa, a chapa e a usinagem são as mesmas nos dois cenários; o que muda é
  quantos anos a porta continua fechando sozinha e a gaveta correndo macia.</p>
 </div>
</div>""", n='26'))

# 27 e 28 · investimento por cenário ───────────────────────────────────────────
TIRAHTML = ''.join('<div style="background-image:url(\'%s\')"><span>%s</span></div>' % (
    b64(i), t) for i, t in zip(TIRA, ['COZINHA', 'SUÍTE MASTER', 'SUÍTE 02']))

def folha_investimento(campo, titulo, eyebrow, badge, garantia, total, pag):
    meta = len(ORDEM) - len(ORDEM) // 2
    col1, col2 = ORDEM[:meta], ORDEM[meta:]
    def tab(ks):
        r = '<table class="tbl"><tr><th>AMBIENTE</th><th class="r">INVESTIMENTO</th></tr>'
        for k in ks:
            v = sum(i[campo] for i in porAmb[k])
            r += '<tr><td>%s</td><td class="r">%s</td></tr>' % (AMB[k]['nome'], brl(v))
        return r + '</table>'
    return page("""%s<div class="pad">
 <div class="eyebrow ln">%s</div>
 <h1 style="margin-top:7mm">%s</h1>
 <div style="display:grid;grid-template-columns:1fr 1fr 78mm;gap:8mm;margin-top:8mm">
  <div>%s</div>
  <div>%s</div>
  <div>
   <div class="note"><h4>O QUE ESTÁ INCLUSO</h4><p>Projeto executivo de marcenaria, material,
   usinagem, ferragens, iluminação embutida, os demais ofícios que a folha de cada ambiente
   nomeia, frete, montagem e instalação — num só contrato, com uma só data e uma só arquiteta
   responsável.</p></div>
   <div class="note" style="margin-top:6mm"><h4>GARANTIA</h4><p>%s</p></div>
   <div style="border-top:1px solid #1C1916;margin-top:7mm;padding-top:7mm">
    <div class="eyebrow" style="color:#8E8A82">%s</div>
    <div class="tot">%s</div>
    <p style="font-size:9px;margin-top:4px">Quinze ambientes · 59 móveis · a casa completa</p>
   </div>
  </div>
 </div>
 <div class="strip">%s</div>
</div>""" % (badge, eyebrow, titulo, tab(col1), tab(col2), garantia,
             'TOTAL · ' + eyebrow.split('· ')[-1], brl(total), TIRAHTML), n=pag)

P.append(folha_investimento(
    'preco_blum', 'O investimento, ambiente a ambiente.',
    'INVESTIMENTO · CENÁRIO BLUM', '<div class="badge">O CENÁRIO RECOMENDADO</div>',
    'Trinta anos sobre a marcenaria, contra defeito de fabricação e de montagem. '
    'Instalação e regulagem, 2 anos.', TOT_B, '27'))
P.append(folha_investimento(
    'preco_hettich', 'O segundo cenário, ambiente a ambiente.',
    'INVESTIMENTO · CENÁRIO HETTICH', '',
    'Dez anos sobre a marcenaria, contra defeito de fabricação e de montagem. '
    'Instalação e regulagem, 2 anos.', TOT_H, '28'))

# 29 · a decisão ───────────────────────────────────────────────────────────────
linhas_cmp = [
    ('Garantia sobre a marcenaria', '30 anos', '10 anos', True),
    ('Ciclos de ensaio na dobradiça', '200.000', '80.000', False),
    ('Articulador, pulsador e abertura por toque', 'Blum', 'Blum', False),
    ('Dobradiça e corrediça de gaveta', 'Blum', 'Hettich', False),
    ('Projeto executivo, fábrica, equipe e arquiteta', 'As mesmas', 'As mesmas', False),
]
tr = ''
for k, va, vb, big in linhas_cmp:
    c = ' big' if big else ''
    tr += ('<tr><td class="k">%s</td><td class="a%s">%s</td><td class="b%s">%s</td></tr>'
           % (k, c, va, c, vb))
P.append(page("""<div class="badge">O CENÁRIO RECOMENDADO</div>
<div class="pad">
 <div class="eyebrow ln">A DECISÃO</div>
 <h1 style="margin-top:8mm">Os dois cenários, lado a lado.</h1>
 <table class="cmp" style="margin-top:10mm">
  <tr><th style="text-align:left;border-bottom:1px solid #1C1916"></th>
      <th style="background:var(--cream);border-bottom:1px solid #1C1916">CENÁRIO BLUM</th>
      <th style="border-bottom:1px solid #1C1916">CENÁRIO HETTICH</th></tr>
  %s
  <tr><td class="k" style="border-bottom:0;padding-top:14px"><span class="eyebrow"
      style="color:#8E8A82">INVESTIMENTO</span></td>
   <td class="a inv">%s</td><td class="b inv">%s</td></tr>
 </table>
 <div class="note" style="margin-top:11mm;max-width:205mm">
  <h4>A RECOMENDAÇÃO DA CASA</h4>
  <p>A diferença entre os dois cenários é de %s — e ela está inteira na dobradiça e na corrediça de
  gaveta, as duas peças que vocês vão acionar dezenas de vezes por dia durante vinte anos e nunca
  vão olhar. É a parte do móvel que não aparece na foto e aparece no terceiro ano. Em todo móvel
  que não leva ferragem de movimento, o valor é o mesmo nos dois cenários: a comparação é honesta
  item por item. A Valvic assina os dois; recomenda o primeiro.</p>
 </div>
</div>""" % (tr, brl(TOT_B), brl(TOT_H), brl(DIF)), n='29'))

# 30 · condições ───────────────────────────────────────────────────────────────
P.append(page("""<div class="pad">
 <div class="eyebrow ln">CONDIÇÕES</div>
 <h1 style="margin-top:7mm">Prazo, pagamento e fronteiras.</h1>
 <div style="display:grid;grid-template-columns:1fr 1fr 78mm;gap:9mm;margin-top:9mm">
  <div>
   <div class="eyebrow">VALIDADE DESTA PROPOSTA</div>
   <h2 style="font-size:17px;margin:5px 0 4px">30 dias</h2>
   <p style="font-size:9px">Preço de material e de ferragem importada reajusta com câmbio.</p>
   <div class="eyebrow" style="margin-top:8mm">PRAZO DE EXECUÇÃO</div>
   <h2 style="font-size:17px;margin:5px 0 4px">90 dias corridos</h2>
   <p style="font-size:9px">Contados da aprovação do detalhamento de execução, não da assinatura.
   A medição técnica entra antes e tem data própria no cronograma.</p>
   <div class="eyebrow" style="margin-top:8mm">GARANTIA</div>
   <h2 style="font-size:17px;margin:5px 0 4px">Conforme o cenário</h2>
   <p style="font-size:9px">Trinta anos no cenário Blum, dez anos no cenário Hettich, sobre a
   marcenaria. Instalação e regulagem, dois anos. Termo assinado na entrega.</p>
   <div class="eyebrow" style="margin-top:8mm">PROJETO EXECUTIVO DE MARCENARIA</div>
   <h2 style="font-size:17px;margin:5px 0 4px">Incluso</h2>
   <p style="font-size:9px">Aprovado por vocês e pelo %s antes de qualquer corte.</p>
  </div>
  <div>
   <div class="eyebrow">FORMAS DE PAGAMENTO</div>
   <table class="tbl" style="margin-top:9px">
    <tr><td>Entrada, na assinatura do contrato</td><td class="r">30%%</td></tr>
    <tr><td>30 dias após a assinatura</td><td class="r">20%%</td></tr>
    <tr><td>60 dias após a assinatura</td><td class="r">20%%</td></tr>
    <tr><td>90 dias após a assinatura</td><td class="r">30%%</td></tr>
   </table>
   <p style="font-size:9px;margin-top:7px">Todas as parcelas por transferência bancária.</p>
   <div class="note" style="margin-top:9mm"><h4>UM INTERLOCUTOR</h4>
    <p>Da aprovação à entrega, vocês tratam com a arquiteta responsável pelo projeto. Um contrato,
    uma data, um nome para chamar.</p></div>
  </div>
  <div>
   <div class="eyebrow">O QUE NÃO ESTÁ NESTA PROPOSTA</div>
   <div style="margin-top:9px">
    <h2 style="font-size:12px">Pedra</h2>
    <p style="font-size:9px;margin-bottom:6mm">Granito, quartzito e qualquer bancada, sóculo ou
    tampo em pedra não entram no escopo da Valvic.</p>
    <h2 style="font-size:12px">Eletrodomésticos, adegas e metais</h2>
    <p style="font-size:9px;margin-bottom:6mm">Cooktop, forno, coifa, chopeira, geladeira, as duas
    adegas da sala de jantar, cubas, torneiras e metais sanitários. O nicho e o ponto de cada um
    são nossos; o equipamento, não.</p>
    <h2 style="font-size:12px">Obra civil e instalações</h2>
    <p style="font-size:9px;margin-bottom:6mm">Alvenaria, elétrica, hidráulica, pintura de parede,
    forro e piso.</p>
    <h2 style="font-size:12px">Decoração</h2>
    <p style="font-size:9px">Mobiliário solto, cortinas, tapetes, objetos e quadros.</p>
   </div>
  </div>
 </div>
 <div style="position:absolute;left:0;right:0;bottom:0;display:flex;justify-content:space-between;
      border-top:1px solid var(--line);padding-top:6mm;font-size:9.5px">
  <span>%s</span><span style="color:#8E8A82">Valvic Marcenaria · Vargas Decor LTDA</span>
 </div>
</div>""" % (ARQ, CLIENTE), n='30'))

# 31 · contracapa ──────────────────────────────────────────────────────────────
P.append(page("""<div class="cover">
 <div class="txt">
  <div class="brand">VALVIC MARCENARIA</div>
  <h1 style="font-size:40px">Um contrato.<br>Uma data.<br>Um nome<br>para chamar.</h1>
  <div class="sub">Obrigado pela confiança em pôr esta casa<br>na nossa mão.</div>
  <div class="grid">
   <div><div class="k">PROPOSTA</div><div class="v">%s · Brisas da Pampulha</div></div>
   <div><div class="k">VALIDADE</div><div class="v">30 dias</div></div>
   <div><div class="k">CENÁRIO RECOMENDADO</div><div class="v">Blum · %s</div></div>
   <div><div class="k">SEGUNDO CENÁRIO</div><div class="v">Hettich · %s</div></div>
  </div>
  <div class="tag">VALVIC · VARGAS DECOR LTDA &nbsp;·&nbsp; %s</div>
 </div>
 <div class="ph" style="background-image:url('%s')"></div>
</div>""" % (CLIENTE, brl(TOT_B), brl(TOT_H), DATA, b64(FIM_IMG)), foot=False))

html = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
        '<title>Proposta Valvic · Karylen e Henrique</title><style>%s</style></head><body>%s'
        '</body></html>') % (CSS, ''.join(P))
open(SAIDA, 'w', encoding='utf-8').write(html)
print('%s · %d páginas · %.1f MB' % (SAIDA, len(P), len(html) / 1e6))
print('BLUM %s · HETTICH %s · diferença %s' % (brl(TOT_B), brl(TOT_H), brl(DIF)))
