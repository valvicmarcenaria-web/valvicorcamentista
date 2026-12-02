# -*- coding: utf-8 -*-
"""Monta a proposta da Residência Henrique e Karylen em HTML (A4 paisagem).

Layout copiado da proposta do ICA · Michel Cezar Tuler, página por página, com as
cores tiradas por amostragem de pixel do PDF dela:
  fundo escuro #241F1B · ouro #9C7A3C · ouro claro #C6A567
  creme de tabela #F5EEDF · creme de caixa #FAF7F1 · texto #1C1916
Títulos em serifa, corpo em sans, eyebrows em caixa alta com tracking largo.
Nenhum dado daquele orçamento entra aqui — só o formato.

⭐ [Jonathan, 02/12/2026] Nesta proposta: DOIS AMBIENTES POR PÁGINA, MC alvo de
45% no cenário Blum e 40% no Häfele, prazo de 150 dias, pagamento em cinco
parcelas de 20%, e aviso explícito de que o orçamento saiu dos DETALHAMENTOS
EXECUTIVOS, não dos renders do 3D.

Preços: karelen/proposta-itens.json, gerado por cenarios.py.
Texto:  karelen/texto-proposta.py
Imagens: renders recortados da apresentação do Estúdio Roiz (ver img/README.md).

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

CLIENTE  = 'Karylen e Henrique'
LOCAL    = 'Brisas da Pampulha · BH'
ARQ      = 'Estúdio Roiz'
DATA     = 'Dezembro de 2026'
RODAPE   = 'VALVIC · KARYLEN E HENRIQUE'
PRAZO    = '150 dias corridos'
PARCELAS = [('Entrada, na assinatura do contrato', '20%'),
            ('60 dias após a assinatura',  '20%'),
            ('90 dias após a assinatura',  '20%'),
            ('120 dias após a assinatura', '20%'),
            ('150 dias após a assinatura', '20%')]
CAPA, FIM = 'pg07', 'pg04'
TIRA = [('pg12', 'COZINHA'), ('pg41', 'SUÍTE MASTER'), ('pg57', 'SUÍTE 02')]

def brl(v):
    return 'R$ ' + format(int(round(v)), ',d').replace(',', '.')

def b64(nome):
    with open(os.path.join(IMGDIR, nome + '.jpg'), 'rb') as f:
        return 'data:image/jpeg;base64,' + base64.b64encode(f.read()).decode()

ORDEM = list(AMB.keys())
porAmb = {a: [i for i in ITENS if i['ambiente'] == a] for a in ORDEM}
for a in ORDEM:
    if len(AMB[a]['itens']) != len(porAmb[a]):
        raise SystemExit('⛔ %s: %d móveis no texto x %d no orçamento'
                         % (a, len(AMB[a]['itens']), len(porAmb[a])))
TOT_B = sum(i['preco_blum'] for i in ITENS)
TOT_H = sum(i['preco_hafele'] for i in ITENS)
DIF = TOT_B - TOT_H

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
.pad{position:absolute;left:18mm;right:18mm;top:14mm;bottom:17mm}
.eyebrow{font-size:8.5px;letter-spacing:.24em;text-transform:uppercase;color:var(--gold);
         font-weight:700}
.eyebrow.ln::after{content:"";display:block;width:30px;height:2px;background:var(--gold);
         margin-top:8px}
h1{font-family:Georgia,'Times New Roman',serif;font-weight:400;font-size:33px;
   line-height:1.14;color:var(--ink);letter-spacing:-.01em}
h2{font-family:Georgia,'Times New Roman',serif;font-weight:400;font-size:20px;line-height:1.25}
p{font-size:10.5px;line-height:1.68;color:var(--muted)}
.lead{font-size:10.5px;line-height:1.72;color:#3A3733}
.badge{position:absolute;top:0;right:0;background:var(--gold);color:#fff;font-size:8px;
       font-weight:700;letter-spacing:.2em;padding:9px 24px;z-index:3}
.foot{position:absolute;left:18mm;right:18mm;bottom:9mm;display:flex;
      justify-content:space-between;font-size:7.5px;letter-spacing:.2em;color:#A8A49C}
.note{background:var(--soft);border-left:3px solid var(--gold);padding:14px 18px}
.note h4{font-size:8px;letter-spacing:.22em;color:var(--gold);font-weight:700;
         text-transform:uppercase;margin-bottom:7px}
.note p{font-size:9.5px;line-height:1.65}
.note.alerta{border-left-color:#8A2E22}
.note.alerta h4{color:#8A2E22}

/* abertura com foto sangrada no topo */
.hero{position:absolute;left:0;right:0;top:0;height:%HERO%;background-size:cover;
      background-position:center}
.hero .lbl{position:absolute;left:0;bottom:0;background:rgba(36,31,27,.88);color:#EDE7DC;
      font-size:8px;letter-spacing:.2em;padding:8px 18px;font-weight:700}

/* capa */
.cover{display:flex;height:100%}
.cover .txt{width:44%;background:var(--dark);padding:17mm 14mm;display:flex;
            flex-direction:column}
.cover .txt .brand{font-size:9px;letter-spacing:.42em;color:var(--goldlt);font-weight:700}
.cover h1{color:#F6F1E7;font-size:46px;line-height:1.08;margin-top:16mm}
.cover .sub{color:#CFC8BC;font-size:10.5px;line-height:1.6;margin-top:7mm}
.cover .grid{margin-top:auto;border-top:1px solid #4A413A;padding-top:7mm;
             display:grid;grid-template-columns:1fr 1fr;gap:6mm 8mm}
.cover .grid .k{font-size:7.5px;letter-spacing:.22em;color:var(--goldlt);font-weight:700}
.cover .grid .v{font-size:10px;color:#EDE7DC;margin-top:4px}
.cover .tag{font-size:7.5px;letter-spacing:.22em;color:#7E756B;margin-top:7mm}
.cover .ph{width:56%;background-size:cover;background-position:center}

/* cartões numerados */
.cards{display:grid;grid-template-columns:repeat(4,1fr);gap:7mm}
.cards .c{border:1px solid var(--line);padding:13px 15px}
.cards .c .n{font-family:Georgia,serif;font-size:19px;color:var(--goldlt);line-height:1}
.cards .c h3{font-size:10px;font-weight:700;margin:7px 0 7px;line-height:1.35}
.cards .c p{font-size:8.6px;line-height:1.6}

/* doze etapas */
.steps{display:grid;grid-template-columns:repeat(4,1fr);border-top:1.5px solid var(--gold);
       padding-top:8mm}
.steps>div{padding:0 7mm;border-left:1px solid var(--line)}
.steps>div:first-child{border-left:0;padding-left:0}
.steps>div:last-child{padding-right:0}
.steps .t{font-size:8px;letter-spacing:.22em;color:var(--gold);font-weight:700;
       text-transform:uppercase}
.steps .s{font-size:8.5px;color:#9A968E;margin:3px 0 7mm}
.steps .e{margin-bottom:6mm;position:relative}
.steps .e .k{font-size:7.5px;letter-spacing:.2em;color:var(--gold);font-weight:700;
       text-transform:uppercase}
.steps .e .nn{position:absolute;right:0;top:-3px;font-family:Georgia,serif;font-size:19px;
       color:var(--goldlt);line-height:1}
.steps .e h3{font-size:10px;font-weight:700;margin:3px 0 4px}
.steps .e p{font-size:8.6px;line-height:1.55}
.steps .e .nb{font-size:8px;line-height:1.5;color:#9A968E;border-left:2px solid var(--line);
       padding-left:7px;margin-top:5px}

/* índice */
.idx{display:grid;grid-template-columns:1fr 1fr;gap:0 10mm}
.idx .row{display:flex;gap:10px;padding:7px 0;border-bottom:1px solid var(--line);
       align-items:baseline}
.idx .row .n{font-family:Georgia,serif;font-size:13px;color:var(--goldlt);width:20px;flex:none}
.idx .row .m{font-size:10px;font-weight:700;width:48mm;flex:none}
.idx .row .d{font-size:8.5px;color:#9A968E;text-align:right;flex:1;line-height:1.45}

/* dois ambientes por página */
.duo{position:absolute;left:0;right:0;top:0;bottom:0;display:grid;
     grid-template-columns:1fr 1fr;gap:0}
.duo>section{position:relative;overflow:hidden;padding:0 0 9mm}
.duo>section+section{border-left:1px solid var(--line)}
.duo .ph{height:88mm;background-size:cover;background-position:center;position:relative}
.duo .ph .lbl{position:absolute;left:0;bottom:0;background:rgba(36,31,27,.88);color:#EDE7DC;
     font-size:7px;letter-spacing:.18em;padding:6px 13px;font-weight:700}
.duo .in{padding:7mm 11mm 0 11mm}
.duo>section+section .in{padding-left:11mm}
.duo .num{font-family:Georgia,serif;font-size:17px;color:var(--gold);line-height:1}
.duo h1{font-size:21px;margin:5px 0 5mm}
.duo ul{list-style:none}
.duo li{border-bottom:1px solid var(--line);padding:4px 0 4px 11px;position:relative;
     font-size:8px;line-height:1.46;color:var(--muted)}
.duo li:last-child{border-bottom:0}
.duo li::before{content:"";position:absolute;left:0;top:8px;width:3px;height:3px;
     background:var(--goldlt)}
.duo li b{color:var(--ink);font-weight:700}
.duo .note{margin-top:4mm;padding:9px 12px}
.duo .note h4{font-size:7px;margin-bottom:5px}
.duo .note p{font-size:7.6px;line-height:1.5}
.duo .mat{font-size:6.6px;letter-spacing:.14em;color:#A8A49C;line-height:1.65;
     margin-top:4mm;text-transform:uppercase}
.duo.tight .ph{height:76mm}
.duo.tight li{font-size:7.2px;line-height:1.38;padding:3px 0 3px 10px}
.duo.tight li::before{top:7px;width:3px;height:3px}
.duo.tight h1{font-size:19px;margin:4px 0 4mm}
.duo.tight .note{margin-top:3mm;padding:8px 11px}
.duo.tight .note p{font-size:7.1px;line-height:1.45}
.duo.tight .mat{font-size:6.2px;margin-top:3mm}
.duo .pg{position:absolute;right:11mm;bottom:3mm;font-size:7.5px;letter-spacing:.2em;
     color:#A8A49C}
.duo .pgl{position:absolute;left:11mm;bottom:3mm;font-size:7.5px;letter-spacing:.2em;
     color:#A8A49C}
.solo{display:flex;height:100%}
.solo .ph{width:57%;background-size:cover;background-position:center;position:relative}
.solo .ph .lbl{position:absolute;left:0;bottom:11mm;background:rgba(36,31,27,.88);color:#EDE7DC;
     font-size:8px;letter-spacing:.2em;padding:7px 16px;font-weight:700}
.solo .col{width:43%;padding:14mm 13mm 8mm 11mm;display:flex;flex-direction:column;
     overflow:hidden;position:relative}
.solo .num{font-family:Georgia,serif;font-size:21px;color:var(--gold);line-height:1}
.solo h1{font-size:26px;margin:6px 0 8mm}
.solo ul{list-style:none;flex:1}
.solo li{border-bottom:1px solid var(--line);padding:6px 0 6px 13px;position:relative;
     font-size:9px;line-height:1.55;color:var(--muted)}
.solo li:last-child{border-bottom:0}
.solo li::before{content:"";position:absolute;left:0;top:11px;width:4px;height:4px;
     background:var(--goldlt)}
.solo li b{color:var(--ink);font-weight:700}
.solo .mat{font-size:7px;letter-spacing:.15em;color:#A8A49C;line-height:1.7;margin-top:6mm;
     text-transform:uppercase}
.solo .cfoot{display:flex;justify-content:space-between;font-size:7.5px;letter-spacing:.2em;
     color:#A8A49C;margin-top:5mm;padding-top:4mm;border-top:1px solid var(--line)}

/* tabelas */
table{border-collapse:collapse;width:100%}
.tbl th{font-size:7.5px;letter-spacing:.2em;color:#8E8A82;font-weight:700;text-align:left;
        padding:0 0 7px;text-transform:uppercase}
.tbl th.r,.tbl td.r{text-align:right}
.tbl td{font-size:9.5px;padding:7px 0;border-bottom:1px solid var(--line);color:var(--ink)}
.tbl td.r{font-weight:700;background:var(--cream);padding-right:10px}
.tbl th.r{background:var(--cream);padding-right:10px;padding-top:7px}
.pay td{font-size:9.5px;padding:9px 0;border-bottom:1px solid var(--line);color:var(--ink)}
.pay td.r{text-align:right;color:var(--gold);font-weight:700}
.tot{font-family:Georgia,serif;font-size:28px;color:var(--ink);margin-top:3px}
.cmp td,.cmp th{padding:10px 12px;font-size:10px;border-bottom:1px solid var(--line)}
.cmp th{font-size:7.5px;letter-spacing:.2em;color:#8E8A82;font-weight:700;text-align:center}
.cmp .k{color:var(--muted);font-size:9.5px}
.cmp .a{background:var(--cream);text-align:center;font-weight:700}
.cmp .b{text-align:center}
.cmp .big{font-family:Georgia,serif;font-size:17px;font-weight:400}
.cmp .inv{font-family:Georgia,serif;font-size:17px;border-bottom:0;padding-top:14px}

/* blocos de condição */
.cond .b{border-bottom:1px solid var(--line);padding-bottom:5mm;margin-bottom:5mm}
.cond .b:last-child{border-bottom:0}
.cond .b .v{font-size:13px;color:var(--ink);margin:5px 0 4px}
.cond .b p{font-size:8.6px;line-height:1.6}
.fora h3{font-size:10px;font-weight:700;margin-bottom:4px}
.fora p{font-size:8.6px;line-height:1.6;margin-bottom:5mm}
.sign{position:absolute;left:0;right:0;bottom:0;display:grid;grid-template-columns:1fr 1fr;
      gap:16mm}
.sign div{border-top:1px solid var(--ink);padding-top:4mm;font-size:9.5px}

/* kpi e colunas */
.cols2{display:grid;grid-template-columns:1fr 1fr;gap:9mm}
.cols3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:9mm}
.kpi .n{font-family:Georgia,serif;font-size:38px;line-height:1;color:var(--ink)}
.kpi .l{font-size:7.5px;letter-spacing:.2em;color:var(--gold);font-weight:700;margin-top:6px;
        text-transform:uppercase}
/* folha de produto: tres colunas com imagem */
.prod{display:grid;grid-template-columns:1fr 1fr 1fr;gap:9mm;margin-top:6mm}
.prod .ims{display:flex;gap:3mm;height:43mm}
.prod .ims div{flex:1;background-size:cover;background-position:center;position:relative}
.prod .ims div span{position:absolute;right:5px;bottom:5px;color:#fff;font-size:7px;
     letter-spacing:.1em;text-shadow:0 1px 3px rgba(0,0,0,.6)}
.prod .cat{font-size:7.5px;letter-spacing:.22em;color:var(--gold);font-weight:700;
     text-transform:uppercase;margin-top:4.5mm}
.prod .nm{font-family:Georgia,serif;font-size:14px;margin:3px 0 3.5mm}
.prod ul{list-style:none}
.prod li{position:relative;padding:0 0 3mm 12px;font-size:8.2px;line-height:1.5;
     color:var(--muted)}
.prod li::before{content:"";position:absolute;left:0;top:6px;width:4px;height:4px;
     border:1px solid var(--goldlt);border-radius:50%}
.prod li b{color:var(--ink);font-weight:700}
.faixa{background:var(--dark);color:#EDE7DC;padding:5.5mm 9mm;display:grid;
     grid-template-columns:52mm 1fr;gap:9mm;align-items:start}
.faixa .kn{font-family:Georgia,serif;font-size:27px;color:var(--goldlt);line-height:1}
.faixa .kl{font-size:7.5px;letter-spacing:.2em;color:var(--goldlt);font-weight:700;
     margin-top:6px;text-transform:uppercase}
.faixa p{color:#CFC8BC;font-size:9px;line-height:1.6}
.faixa b{color:#F6F1E7}
.strip{position:absolute;left:0;right:0;bottom:0;display:grid;
       grid-template-columns:repeat(3,1fr);gap:6mm;height:40mm}
.strip div{background-size:cover;background-position:center;position:relative}
.strip div span{position:absolute;left:0;bottom:0;background:rgba(36,31,27,.85);color:#EDE7DC;
       font-size:7px;letter-spacing:.18em;padding:5px 11px;font-weight:700}
"""

def page(inner, cls='', foot=True, n=None, hero=None):
    f = ('<div class="foot"><span>%s</span><span>%s</span></div>' % (RODAPE, n or '')) if foot else ''
    css = ('<style>.page:nth-of-type(%s) .hero{height:%s}</style>' % ('x', hero)) if False else ''
    return '<div class="page %s">%s%s%s</div>\n' % (cls, css, inner, f)

def hero(img, lbl, h='48%'):
    return ('<div class="hero" style="height:%s;background-image:url(\'%s\')">'
            '<div class="lbl">%s</div></div>') % (h, b64(img), lbl)

P = []

# 01 · capa ───────────────────────────────────────────────────────────────────
P.append(page("""<div class="cover">
 <div class="txt">
  <div class="brand">VALVIC MARCENARIA</div>
  <h1>Karylen<br>e Henrique</h1>
  <div class="sub">Quinze ambientes de uma casa inteira,<br>do primeiro desenho ao dia da instalação.</div>
  <div class="grid">
   <div><div class="k">PROJETO</div><div class="v">%s</div></div>
   <div><div class="k">LOCAL</div><div class="v">%s</div></div>
   <div><div class="k">CENÁRIOS</div><div class="v"><b>Blum</b> · Häfele</div></div>
   <div><div class="k">DATA</div><div class="v">%s</div></div>
  </div>
  <div class="tag">PROPOSTA DE MARCENARIA &nbsp;·&nbsp; VALVIC · VARGAS DECOR</div>
 </div>
 <div class="ph" style="background-image:url('%s')"></div>
</div>""" % (ARQ, LOCAL, DATA, b64(CAPA)), foot=False))

# 02 · o que esta casa pede ────────────────────────────────────────────────────
P.append(page(hero('pg13', 'O QUE ESTA CASA PEDE', '46%') + """
<div style="position:absolute;left:18mm;right:18mm;top:100mm;bottom:17mm">
 <div class="eyebrow ln">O QUE ESTA CASA PEDE</div>
 <h1 style="margin-top:8mm">Uma casa inteira. Uma empresa só.</h1>
 <p class="lead" style="margin-top:7mm;max-width:215mm">Quinze ambientes de uma casa inteira, um só
 projeto do %s — marcenaria, serralheria, vidro, espelho, esquadria de alumínio, palhinha e
 iluminação — e uma só empresa respondendo por tudo o que está nestas folhas: um contrato, uma
 data, um nome para chamar.</p>
 <div class="note alerta" style="position:absolute;left:0;right:0;bottom:0">
  <h4>O QUE FOI ORÇADO — LEIA ANTES DOS NÚMEROS</h4>
  <p>As imagens deste caderno são do <b>estudo em 3D</b> do %s e servem para situar cada ambiente.
  <b>O orçamento não saiu delas.</b> Ele foi levantado peça a peça sobre os <b>detalhamentos
  executivos</b>, prancha por prancha, cota por cota — e é o detalhamento que está precificado
  aqui. Onde o 3D e o detalhamento divergem, vale o detalhamento. O que aparecer no render e não
  estiver no detalhamento não está nesta conta.</p>
 </div>
</div>""" % (ARQ, ARQ), n='02'))

# 03 · a empresa ───────────────────────────────────────────────────────────────
P.append(page("""<div class="pad">
 <div class="eyebrow ln">A EMPRESA E A INFRAESTRUTURA</div>
 <h1 style="margin-top:8mm">A Valvic articula todas as soluções do projeto.</h1>
 <p class="lead" style="margin-top:7mm">Uma casa de quinze ambientes raramente se perde na
 marcenaria. Ela se perde na costura entre os ofícios, quando cada um chega com contrato próprio,
 prazo próprio e medida própria: o vidraceiro atrasa, a esquadria vem com a cota de antes, o
 tapeceiro da palhinha aparece depois da instalação — e alguém tem de decidir quem espera quem.
 Esse alguém costuma ser o dono da casa. Aqui não há essa costura para fazer: os ofícios que esta
 proposta reúne entram no mesmo escopo, no mesmo contrato e na mesma data. Um interlocutor, uma
 data, uma responsabilidade.</p>
 <div class="cards" style="margin-top:10mm">
  <div class="c"><div class="n">01</div><h3>A casa pede mais que marcenaria.</h3>
   <p>O detalhamento do %s pede vidro, espelho, esquadria de alumínio de borda infinita,
   serralheria, palhinha trançada e iluminação embutida — e nada disso é marcenaria. Tudo o que
   este caderno lista entra no nosso escopo e sai no mesmo contrato: uma só especificação, uma só
   medição, uma só data.</p></div>
  <div class="c"><div class="n">02</div><h3>A peça sai daqui conferida.</h3>
   <p>Detalhamento, programação, usinagem, montagem e conferência acontecem dentro da nossa
   fábrica. Cada módulo é montado aqui antes de ser embalado: porta regulada, gaveta corrida,
   acabamento visto de perto, com luz e com tempo. O que chega na obra chega para ser instalado,
   não para ser resolvido.</p></div>
  <div class="c"><div class="n">03</div><h3>Uma arquiteta responsável pelo projeto.</h3>
   <p>Do orçamento aprovado à entrega, o projeto tem uma arquiteta nossa como responsável. É ela
   quem lê o executivo prancha por prancha, leva as decisões técnicas até vocês, está na medição
   no local e segue as peças pela fábrica até o dia da instalação.</p></div>
  <div class="c"><div class="n">04</div><h3>O executivo de marcenaria é nosso.</h3>
   <p>Antes de cortar, a Valvic desenha. O projeto de interiores diz o que a casa precisa ser; o
   nosso executivo de marcenaria diz como cada móvel se constrói — estrutura, ferragem, sentido de
   abertura, passagem de fiação, folga de instalação. Ele é aprovado por vocês e pelo %s, e é
   isso que a fábrica executa.</p></div>
 </div>
 <div class="note" style="position:absolute;left:0;right:0;bottom:0">
  <p>Quinze ambientes, uma casa inteira, uma só empresa respondendo por tudo. Na próxima folha, o
  caminho que o projeto percorre — etapa por etapa, até o dia em que a casa está em uso.</p>
 </div>
</div>""" % (ARQ, ARQ), n='03'))

# 04 · as doze etapas ──────────────────────────────────────────────────────────
ETAPAS = [
 ('PARTIDA', 'da decisão ao contrato', [
  ('DECISÃO', 'Aprovação', 'Escopo, acabamentos e cenário de ferragem definidos. Nada entra em '
   'produção sem essa decisão.', 'Escopo fechado, ambiente por ambiente.'),
  ('REGISTRO', 'Contrato', 'Contrato assinado, prazos e responsabilidades registrados. Tudo o que '
   'foi dito fica escrito.', 'Contrato e cronograma com datas.')]),
 ('ENGENHARIA', 'da obra ao arquivo de máquina', [
  ('PAREDE', 'Medição técnica', 'Nossa equipe mede a obra no local. O detalhamento passa a '
   'conversar com a parede real.', 'Medidas da obra construída, não do desenho.'),
  ('DESENHO', 'Detalhamento', 'Fechamos com vocês e com o %s cada decisão de execução antes de '
   'cortar nada.' % ARQ, 'Nenhuma decisão de execução em aberto.'),
  ('ARQUIVO', 'Programação', 'O detalhamento vira arquivo de máquina. O erro é corrigido na tela, '
   'não na chapa.', 'Plano de corte e usinagem programado.')]),
 ('FÁBRICA', 'onde o móvel nasce e é testado', [
  ('CORTE', 'Usinagem', 'Corte, furação, fresa e acabamento de borda. Tudo acontece dentro da '
   'nossa fábrica.', 'Peças prontas e identificadas, uma por uma.'),
  ('ENCAIXE', 'Montagem em fábrica', 'O móvel é montado aqui antes de ir para a obra. Problema de '
   'encaixe morre aqui.', 'Móvel montado e testado antes de sair.'),
  ('CHECKLIST', 'Conferência', 'Peça por peça contra o projeto: medida, cor, ferragem, sentido de '
   'abertura, luz.', 'Checklist assinado antes do carregamento.')]),
 ('ENTREGA', 'da nossa fábrica à sua casa', [
  ('CARGA', 'Transporte', 'Embalagem, carregamento e transporte são nossos, da nossa fábrica até a '
   'porta da sua casa. O móvel não troca de mão no caminho.', 'Móvel embalado e carregado por quem '
   'o montou.'),
  ('PRUMO', 'Instalação', 'Equipe própria instala, nivela e regula. A obra recebe móvel pronto, '
   'não peça solta.', 'Móveis no lugar, nivelados e regulados.'),
  ('TESTE', 'Vistoria técnica', 'Com vocês, abrimos tudo: cada porta, cada gaveta, cada luz. Nada '
   'passa sem testar.', 'Ajustes finais feitos na sua frente.'),
  ('CASA', 'Entrega final', 'Ambiente limpo, móvel em uso e termo de garantia na sua mão. O '
   'projeto virou casa.', 'Termo de garantia emitido e assinado.')]),
]
cols, k = '', 0
for titulo, sub, etapas in ETAPAS:
    c = '<div><div class="t">%s</div><div class="s">%s</div>' % (titulo, sub)
    for key, nome, texto, nota in etapas:
        k += 1
        c += ('<div class="e"><div class="k">%s</div><div class="nn">%02d</div><h3>%s</h3>'
              '<p>%s</p><div class="nb">%s</div></div>') % (key, k, nome, texto, nota)
    cols += c + '</div>'
P.append(page("""<div class="pad">
 <div class="eyebrow ln">O CAMINHO DO SEU PROJETO</div>
 <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:7mm;
      margin-bottom:7mm">
  <h1>Doze etapas, um só responsável</h1>
  <p style="max-width:95mm;padding-bottom:4px">Da sua decisão até a sua casa pronta são doze
  etapas — e nenhuma delas muda de dono.</p>
 </div>
 <div class="steps">%s</div>
</div>""" % cols, n='04'))

# 05 · quem responde ───────────────────────────────────────────────────────────
P.append(page("""<div style="display:flex;height:100%%">
 <div style="width:46%%;padding:16mm 11mm 14mm 18mm;display:flex;flex-direction:column">
  <div class="eyebrow ln">QUEM RESPONDE</div>
  <h1 style="margin-top:8mm;font-size:28px">Uma arquiteta responsável, do começo ao fim</h1>
  <p class="lead" style="margin-top:7mm">Do orçamento aprovado à entrega, o seu projeto tem uma
  arquiteta responsável. É ela que está na obra no dia da medição, detalha a execução junto com o
  %s, confere o móvel montado na fábrica e está na sua casa no dia da instalação.</p>
  <p style="margin-top:5mm">Vocês não explicam o seu projeto duas vezes. Falam sempre com a mesma
  pessoa — e essa pessoa conhece o projeto inteiro, não um ambiente dele.</p>
  <div class="note" style="margin-top:auto">
   <h4>O QUE ISSO MUDA NA PRÁTICA</h4>
   <p>Quando o vidro de uma espelheira chega com 3 mm a mais, não é vocês que descobrem. Quando a
   pedra atrasa e o gaveteiro suspenso depende dela, a data se reorganiza dentro da nossa casa,
   não na de vocês.</p>
  </div>
  <div style="display:flex;justify-content:space-between;font-size:7.5px;letter-spacing:.2em;
       color:#A8A49C;margin-top:7mm">
   <span>%s</span><span>05</span></div>
 </div>
 <div style="width:54%%;background-size:cover;background-position:center;position:relative;
      background-image:url('%s')">
  <div style="position:absolute;left:0;bottom:11mm;background:rgba(36,31,27,.88);color:#EDE7DC;
       font-size:8px;letter-spacing:.2em;padding:7px 16px;font-weight:700">SUÍTE MASTER</div>
 </div>
</div>""" % (ARQ, RODAPE, b64('pg41')), foot=False))

# 06 · índice dos ambientes ────────────────────────────────────────────────────
rows = ''
for n, a in enumerate(ORDEM, 1):
    d = AMB[a]
    mat = ' · '.join(w.capitalize() if w.isupper() else w
                     for w in d['mat'].split(' · ')[:3])
    rows += ('<div class="row"><span class="n">%02d</span><span class="m">%s</span>'
             '<span class="d">%s</span></div>') % (n, d['nome'], mat)
P.append(page("""<div class="pad">
 <div class="eyebrow ln">OS AMBIENTES</div>
 <h1 style="margin-top:8mm">Quinze ambientes,<br>uma casa inteira.</h1>
 <p style="margin-top:6mm">Dois ambientes por folha, com o que a Valvic executa ali e o que entra
 no mesmo contrato. Cada móvel listado foi levantado sobre o detalhamento executivo.</p>
 <div class="idx" style="margin-top:7mm">%s</div>
</div>""" % rows, n='06'))

# 07..14 · dois ambientes por página ───────────────────────────────────────────
def bloco(n, a, pg, lado):
    d = AMB[a]
    lis = ''.join('<li><b>%s</b> %s</li>' % (nome, desc) for nome, desc in d['itens'])
    rod = ('<div class="pgl">%s</div><div class="pg"></div>' % RODAPE) if lado == 0 else \
          ('<div class="pg">%s</div>' % pg)
    return """<section>
 <div class="ph" style="background-image:url('%s')"><div class="lbl">%s</div></div>
 <div class="in">
  <div class="num">%02d</div>
  <div class="eyebrow" style="letter-spacing:.3em;font-size:7.5px">AMBIENTE</div>
  <h1>%s</h1>
  <ul>%s</ul>
  <div class="note"><h4>O QUE ESTE AMBIENTE PEDE</h4><p>%s</p></div>
  <div class="mat">%s</div>
 </div>%s</section>""" % (b64(d['render']), d['nome'].upper(), n, d['nome'], lis, d['pede'],
                          d['mat'], rod)

def solo(n, a, pg):
    d = AMB[a]
    lis = ''.join('<li><b>%s</b> %s</li>' % (nome, desc) for nome, desc in d['itens'])
    return """<div class="solo">
 <div class="ph" style="background-image:url('%s')"><div class="lbl">%s</div></div>
 <div class="col">
  <div class="num">%02d</div>
  <div class="eyebrow" style="letter-spacing:.3em">AMBIENTE</div>
  <h1>%s</h1>
  <ul>%s</ul>
  <div class="note" style="margin-top:6mm"><h4>O QUE ESTE AMBIENTE PEDE</h4><p>%s</p></div>
  <div class="mat">%s</div>
  <div class="cfoot"><span>%s</span><span>%s</span></div>
 </div>
</div>""" % (b64(d['render']), d['nome'].upper(), n, d['nome'], lis, d['pede'], d['mat'],
             RODAPE, pg)

for i in range(0, len(ORDEM), 2):
    pg = '%02d' % (7 + i // 2)
    par = ORDEM[i:i + 2]
    if len(par) == 1:
        P.append(page(solo(i + 1, par[0], pg), foot=False))
    else:
        t = ' tight' if max(len(AMB[a]['itens']) for a in par) >= 7 else ''
        P.append(page('<div class="duo%s">%s</div>'
                      % (t, ''.join(bloco(i + j + 1, a, pg, j) for j, a in enumerate(par))),
                      foot=False))

# 15 · a ferragem ──────────────────────────────────────────────────────────────
P.append(page("""<div class="pad">
 <div class="eyebrow ln">A FERRAGEM — O QUE NINGUÉM VÊ E TODO MUNDO USA</div>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:11mm;margin-top:8mm">
  <div>
   <h1>A parte do móvel que vocês só descobrem no terceiro ano.</h1>
   <p class="lead" style="margin-top:8mm">Chapa, cor e puxador vocês conferem no dia da entrega.
   Dobradiça, corrediça e articulador, não: essas vocês só descobrem no terceiro ano, quando a
   porta começa a cair, a gaveta a raspar ou a báscula a não parar mais onde você deixou.</p>
   <p style="margin-top:5mm">É por isso que a ferragem tem folha própria neste caderno — e dois
   cenários abertos, para vocês decidirem com a informação na mão.</p>
  </div>
  <div>
   <p>A comparação entre os dois é <b>série contra série</b>, pelo mesmo tipo de ensaio: ciclos de
   abrir e fechar na dobradiça, pela norma europeia. Comparar marca com marca não diz nada, porque
   cada fabricante tem linha de entrada e linha de topo, e o ensaio muda muito de uma para a
   outra. Nos dois cenários desta casa entram as séries de topo de cada fabricante.</p>
   <p style="margin-top:5mm">E o conjunto não é híbrido: <b>ou a casa inteira sai com ferragem de
   uma, ou sai com ferragem da outra</b> — dobradiça, corrediça de gaveta e articulador de
   báscula, tudo junto. Não há ferragem de uma marca escondida dentro do cenário da outra.</p>
   <p style="margin-top:5mm">A Valvic articula todas as soluções do projeto, e a ferragem é uma
   delas. Ela não é item que vocês compram à parte: sai no mesmo contrato da marcenaria, já
   instalada e regulada, e a Valvic responde por ela. Vocês não contratam mais ninguém.</p>
  </div>
 </div>
 <div class="faixa" style="margin-top:11mm;grid-template-columns:1fr 1fr 1fr;gap:9mm">
  <div><div class="kn" style="font-size:22px">A dobradiça</div>
   <p style="margin-top:5px">Trabalha toda vez que uma porta abre. Quando cansa, a porta deixa de
   fechar sozinha e começa a desalinhar — e nenhuma regulagem resolve de vez.</p></div>
  <div><div class="kn" style="font-size:22px">A corrediça</div>
   <p style="margin-top:5px">Carrega o peso da gaveta cheia. Quando cansa, a gaveta raspa, trava
   no meio do curso e para de sair inteira.</p></div>
  <div><div class="kn" style="font-size:22px">O articulador</div>
   <p style="margin-top:5px">Segura a frente basculante no ar, com você embaixo dela. Quando
   cansa, a porta deixa de parar onde você deixou.</p></div>
 </div>
 <div class="note" style="position:absolute;left:0;right:0;bottom:0">
  <h4>O QUE MUDA ENTRE OS CENÁRIOS</h4>
  <p>O conjunto de ferragem de movimento inteiro: dobradiça, corrediça de gaveta e articulador de
  báscula. O projeto executivo, o escopo de cada ambiente, a fábrica, a equipe e a arquiteta
  responsável são os mesmos nos dois. Nas duas folhas seguintes, cada cenário com o que tem atrás
  de si.</p>
 </div>
</div>""", n='15'))

# 16 · Blum · a folha de produto ───────────────────────────────────────────────
P.append(page("""<div class="badge">O CENÁRIO RECOMENDADO</div>
<div class="pad">
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:9mm">
  <div>
   <div class="eyebrow ln">O CENÁRIO QUE A VALVIC RECOMENDA</div>
   <h1 style="margin-top:6mm;font-size:30px"><b style="font-weight:700">Blum</b>. É aqui que a
   Valvic não abre mão.</h1>
  </div>
  <p class="lead" style="padding-top:10mm">Cada porta, cada gaveta e cada frente basculante desta
  casa se move sobre uma destas peças. Neste cenário, <b>todas são Blum</b> — a austríaca,
  familiar desde 1952, que fabrica a própria ferragem e publica os próprios ensaios de
  durabilidade.</p>
 </div>
 <div class="faixa" style="margin-top:7mm">
  <div><div class="kn">30 anos</div><div class="kl">DE GARANTIA · LINHA BLUM</div></div>
  <p><b>200.000 ciclos de ensaio na dobradiça.</b> São vinte anos abrindo a mesma porta mais de
  vinte vezes por dia. É o número que a Blum publica para os ensaios de durabilidade das suas
  dobradiças: ensaio de laboratório, sobre amostra, e não promessa de prazo. A Blum tem empresa
  própria no Brasil, em Embu das Artes — peça de reposição e assistência técnica não dependem de
  importação a cada chamado, e é isso que faz uma garantia de trinta anos ser sustentável.</p>
 </div>
 <div class="prod">
  <div>
   <div class="cat" style="margin-top:0">DOBRADIÇA</div>
   <div class="nm">Blum Clip Top Blumotion</div>
   <ul>
    <li><b>Amortecimento dentro do corpo</b> da dobradiça: a porta faz o fim do curso devagar, não
    bate, e não tem amortecedor avulso aparecendo quando você abre.</li>
    <li><b>Clip de encaixe</b>: a porta sai e volta no calço com a mão, sem ferramenta.</li>
    <li>Regulagem nos três eixos, que permite realinhar a frente anos depois sem desmontar nada.</li>
    <li><b>200.000 ciclos</b> de abrir e fechar em ensaio de laboratório.</li>
   </ul>
  </div>
  <div>
   <div class="cat" style="margin-top:0">CORREDIÇA DE GAVETA</div>
   <div class="nm">Blum Movento com Blumotion</div>
   <ul>
    <li><b>Oculta sob a gaveta</b>: a lateral fica limpa, sem trilho de metal à vista.</li>
    <li>Extração total: a gaveta sai inteira e mostra o fundo.</li>
    <li><b>Curso mais macio e maior capacidade de carga</b> — é o que se sente num gavetão cheio,
    que é onde ferragem fraca aparece primeiro.</li>
    <li>Nas escrivaninhas das duas suítes, a mesma corrediça com <b>abertura por toque</b>: a
    gaveta abre com um empurrão, sem puxador à vista.</li>
   </ul>
  </div>
  <div>
   <div class="cat" style="margin-top:0">ARTICULADOR E PULSADOR</div>
   <div class="nm">Blum AVENTOS e TIP-ON</div>
   <ul>
    <li><b>AVENTOS</b>: a frente inteira sobe e fica onde você deixou. É a peça que recebe o peso
    da porta todos os dias, com vocês embaixo dela. Dimensionada pela altura e pelo peso de cada
    folha, pela tabela do fabricante.</li>
    <li><b>TIP-ON</b>: abertura por toque cem por cento mecânica. Sem motor, sem bateria e sem
    nada para ligar na tomada.</li>
    <li>Nesta casa são <b>17 básculas</b> e <b>5 frentes</b> no toque.</li>
   </ul>
  </div>
 </div>
 <div class="note" style="margin-top:6mm">
  <p>Ferragem <b>Blum</b> não entra num projeto por acidente: ela entra por decisão de quem monta
  o móvel. Quando uma marcenaria especifica Blum sem o cliente exigir, está dizendo onde escolheu
  não abrir mão. As três peças acima são as que se movem em cada porta, cada gaveta e cada frente
  basculante desta casa.</p>
 </div>
</div>""", n='16'))

# 17 · Häfele · a folha de produto ─────────────────────────────────────────────
P.append(page("""<div class="pad">
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:9mm">
  <div>
   <div class="eyebrow ln">O SEGUNDO CENÁRIO — REFERÊNCIA EUROPEIA</div>
   <h1 style="margin-top:6mm;font-size:30px"><b style="font-weight:700">Häfele</b>. Alemã, de 1923,
   e sem meio-termo.</h1>
  </div>
  <p class="lead" style="padding-top:10mm">Neste cenário o conjunto inteiro muda de casa:
  <b>dobradiça, corrediça de gaveta e articulador de báscula são Häfele</b>. É ferragem que a
  Valvic especifica sem ressalva técnica e assina do mesmo jeito — com o prazo de garantia que
  essa linha sustenta.</p>
 </div>
 <div style="display:grid;grid-template-columns:52mm 1fr;gap:9mm;margin-top:7mm;
      border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:6mm 0">
  <div class="kpi"><div class="n" style="font-size:30px">10 anos</div>
   <div class="l">DE GARANTIA · LINHA HÄFELE</div></div>
  <p>A Häfele é alemã, de Nagold, e fornece ferragem de móvel no mundo inteiro desde 1923. As
  linhas que entram neste cenário são as de topo do catálogo dela, com <b>amortecimento dentro da
  própria peça</b>, carga declarada por norma e montagem e regulagem sem ferramenta. O ensaio de
  durabilidade da dobradiça segue a norma europeia <b>EN 15570</b> — a mesma família de ensaio do
  outro cenário, o que torna a comparação justa. <b>Obs.:</b> o número de ciclos da linha exata que a Valvic
  compra sai da ficha técnica do fabricante e será anexado ao contrato; por isso ele não está
  cravado nesta folha.</p>
 </div>
 <div class="prod">
  <div>
   <div class="ims"><div style="background-image:url('%s')"></div></div>
   <div class="cat">A FERRAGEM POR DENTRO</div><div class="nm">Häfele Metalla e Matrix</div>
   <ul>
    <li>A <b>dobradiça Metalla</b> tem o amortecimento integrado ao corpo, sem peça aplicada, e
    regulagem nos três eixos sem ferramenta.</li>
    <li>A <b>corrediça Matrix</b> corre por baixo da caixa da gaveta: montada, não se vê ferragem
    nenhuma, só a madeira.</li>
    <li>Caneco de 35 mm, o padrão da marcenaria — a mesma furação de sempre, sem adaptação.</li>
   </ul>
  </div>
  <div>
   <div class="ims"><div style="background-image:url('%s')"></div>
    <div style="background-image:url('%s')"></div></div>
   <div class="cat">SISTEMA DE GAVETA</div><div class="nm">Häfele Matrix Box</div>
   <ul>
    <li><b>Lateral fina de aço</b> e extração total: a gaveta sai inteira, mostra o fundo e abre
    mais espaço útil dentro da mesma caixa.</li>
    <li>Fechamento amortecido no fim do curso, silencioso e sem bater.</li>
    <li>Aceita <b>organizador interno</b> na mesma linha — divisória de talher, de tempero e de
    panela, como nas imagens.</li>
   </ul>
  </div>
  <div>
   <div class="ims"><div style="background-image:url('%s')"></div></div>
   <div class="cat">ARTICULADOR DE BÁSCULA</div><div class="nm">Häfele Free Flap</div>
   <ul>
    <li>A frente sobe e <b>para onde você deixou</b>, sem cair e sem voltar sozinha.</li>
    <li>Ajuste de força na própria peça, pela altura e pelo peso da folha.</li>
    <li><b>Neste cenário o articulador também é Häfele</b> — o conjunto não é híbrido: ou é tudo
    de uma casa, ou é tudo da outra.</li>
   </ul>
  </div>
 </div>
 <div class="note" style="margin-top:6mm">
  <p>As imagens desta folha são do catálogo da própria <b>Häfele</b>. É um cenário honesto:
  ferragem europeia séria, a mesma mão de obra, a mesma arquiteta dedicada, a mesma fábrica. A
  diferença entre ele e o cenário <b>Blum</b> está na margem de ensaio que cada dobradiça tem
  atrás de si, e no prazo de garantia que cada uma sustenta. A Valvic assina os dois.</p>
 </div>
</div>""" % (b64('ferragem/hafele3'), b64('ferragem/hafele1'), b64('ferragem/hafele2'),
             b64('ferragem/hafele4')), n='17'))


# 18 e 19 · investimento por cenário ───────────────────────────────────────────
TIRAHTML = ''.join('<div style="background-image:url(\'%s\')"><span>%s</span></div>'
                   % (b64(i), t) for i, t in TIRA)

def folha_investimento(campo, titulo, eyebrow, badge, garantia, total, pag):
    meta = len(ORDEM) - len(ORDEM) // 2
    def tab(ks):
        r = '<table class="tbl"><tr><th>AMBIENTE</th><th class="r">INVESTIMENTO</th></tr>'
        for k in ks:
            r += '<tr><td>%s</td><td class="r">%s</td></tr>' % (
                AMB[k]['nome'], brl(sum(i[campo] for i in porAmb[k])))
        return r + '</table>'
    return page("""%s<div class="pad">
 <div class="eyebrow ln">%s</div>
 <h1 style="margin-top:7mm">%s</h1>
 <div style="display:grid;grid-template-columns:1fr 1fr 76mm;gap:8mm;margin-top:8mm">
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
</div>""" % (badge, eyebrow, titulo, tab(ORDEM[:meta]), tab(ORDEM[meta:]), garantia,
             'TOTAL · ' + eyebrow.split('· ')[-1], brl(total), TIRAHTML), n=pag)

P.append(folha_investimento(
    'preco_blum', 'O investimento, ambiente a ambiente.',
    'INVESTIMENTO · CENÁRIO BLUM', '<div class="badge">O CENÁRIO RECOMENDADO</div>',
    'Trinta anos sobre a marcenaria, contra defeito de fabricação e de montagem. '
    'Instalação e regulagem, 2 anos.', TOT_B, '18'))
P.append(folha_investimento(
    'preco_hafele', 'O segundo cenário, ambiente a ambiente.',
    'INVESTIMENTO · CENÁRIO HÄFELE', '',
    'Dez anos sobre a marcenaria, contra defeito de fabricação e de montagem. '
    'Instalação e regulagem, 2 anos.', TOT_H, '19'))

# 20 · a decisão e a garantia ───────────────────────────────────────────────────────────────
linhas_cmp = [
    ('Garantia sobre a marcenaria', '30 anos', '10 anos', True),
    ('Ciclos de ensaio na dobradiça', '200.000', 'ficha técnica', False),
    ('Dobradiça', 'Clip Top', 'Metalla', False),
    ('Corrediça de gaveta', 'Movento', 'Matrix', False),
    ('Articulador de báscula', 'AVENTOS', 'Free Flap', False),
    ('Escopo, projeto executivo, fábrica e equipe', 'Os mesmos', 'Os mesmos', False),
    ('Prazo de execução', PRAZO, PRAZO, False),
]
tr = ''.join('<tr><td class="k">%s</td><td class="a%s">%s</td><td class="b%s">%s</td></tr>'
             % (k, ' big' if big else '', va, ' big' if big else '', vb)
             for k, va, vb, big in linhas_cmp)
P.append(page("""<div class="badge">O CENÁRIO RECOMENDADO</div>
<div class="pad">
 <div class="eyebrow ln">A DECISÃO E A GARANTIA</div>
 <h1 style="margin-top:7mm">Os dois cenários, lado a lado.</h1>
 <div style="display:grid;grid-template-columns:1fr 72mm;gap:10mm;margin-top:7mm">
  <table class="cmp">
   <tr><th style="text-align:left;border-bottom:1px solid #1C1916"></th>
       <th style="background:var(--cream);border-bottom:1px solid #1C1916">CENÁRIO BLUM</th>
       <th style="border-bottom:1px solid #1C1916">CENÁRIO HÄFELE</th></tr>
   %s
   <tr><td class="k" style="border-bottom:0;padding-top:12px"><span class="eyebrow"
       style="color:#8E8A82">INVESTIMENTO</span></td>
    <td class="a inv">%s</td><td class="b inv">%s</td></tr>
  </table>
  <div>
   <div class="eyebrow">A GARANTIA · O QUE ESTÁ ESCRITO NO TERMO</div>
   <p style="margin-top:9px;font-size:9.5px">A Valvic dá garantia sobre a marcenaria, e o prazo
   acompanha a ferragem de movimento do projeto. Quem responde é a casa que desenhou, produziu e
   instalou o móvel: vocês não falam com fabricante nenhum — abrem um chamado com a Valvic, e a
   Valvic responde.</p>
   <p style="margin-top:6px;font-size:9.5px"><b>Cobre</b> defeito de fabricação e de montagem:
   estrutura, colagem, fita, usinagem e a ferragem de movimento que esta proposta nomeia.
   Instalação e regulagem têm dois anos. O termo é assinado na entrega, com o número de cada
   ambiente desta proposta.</p>
   <p style="margin-top:6px;font-size:9.5px"><b>Não cobre</b> mau uso, excesso de carga, umidade
   por vazamento ou obra, nem peça trocada por terceiro. Vidro, espelho e pedra seguem a garantia
   do próprio fornecedor contra defeito de fabricação — a instalação é nossa.</p>
   <div class="note" style="margin-top:6mm">
    <h4>POR QUE O PRAZO ACOMPANHA A FERRAGEM</h4>
    <p>É a ferragem de movimento que define quanto tempo o móvel continua funcionando como no dia
    da entrega. A caixa, a chapa e a usinagem são as mesmas nos dois cenários; o que muda é
    quantos anos a porta continua fechando sozinha e a gaveta correndo macia.</p>
   </div>
  </div>
 </div>
 <div class="note" style="position:absolute;left:0;right:0;bottom:0">
  <h4>A RECOMENDAÇÃO DA CASA</h4>
  <p>São duas linhas do mesmo projeto. O escopo é idêntico nas duas, ambiente por ambiente, móvel
  por móvel: mesmo desenho, mesmo padrão de MDF, mesma usinagem, mesma fábrica, mesma equipe e a
  mesma arquiteta responsável. O que muda é o <b>conjunto de ferragem de movimento inteiro</b> —
  dobradiça, corrediça de gaveta e articulador de báscula — e a condição comercial de cada linha,
  que acompanha a garantia: trinta anos contra dez. A Valvic assina as duas; recomenda a
  primeira.</p>
 </div>
</div>""" % (tr, brl(TOT_B), brl(TOT_H)), n='20'))

# 21 · condições ───────────────────────────────────────────────────────────────
pay = ''.join('<tr><td>%s</td><td class="r">%s</td></tr>' % (q, v) for q, v in PARCELAS)
P.append(page("""<div class="pad">
 <div class="eyebrow ln">CONDIÇÕES</div>
 <h1 style="margin-top:7mm">Prazo, pagamento e fronteiras.</h1>
 <div style="display:grid;grid-template-columns:1fr 1fr 76mm;gap:10mm;margin-top:9mm">
  <div class="cond">
   <div class="b"><div class="eyebrow">VALIDADE DESTA PROPOSTA</div><div class="v">30 dias</div>
    <p>Preço de material e ferragem importada reajusta com câmbio.</p></div>
   <div class="b"><div class="eyebrow">PRAZO DE EXECUÇÃO</div><div class="v">%s</div>
    <p>Contados da aprovação do detalhamento de execução, não da assinatura. A medição técnica
    entra antes e tem data própria no cronograma.</p></div>
   <div class="b"><div class="eyebrow">GARANTIA</div><div class="v">Conforme o cenário</div>
    <p>Trinta anos no cenário <b>Blum</b>, dez anos no cenário <b>Häfele</b>, sobre a marcenaria.
    Instalação e regulagem, dois anos. Termo assinado na entrega.</p></div>
   <div class="b"><div class="eyebrow">O QUE FOI ORÇADO</div>
    <div class="v">Os detalhamentos executivos</div>
    <p>O levantamento foi feito peça a peça sobre as pranchas de detalhamento do %s, não sobre as
    imagens do estudo em 3D. Onde os dois divergem, vale o detalhamento.</p></div>
   <div class="b"><div class="eyebrow">PROJETO EXECUTIVO DE MARCENARIA</div>
    <div class="v">Incluso</div>
    <p>Aprovado por vocês e pelo %s antes de qualquer corte.</p></div>
  </div>
  <div>
   <div class="eyebrow">FORMAS DE PAGAMENTO</div>
   <table class="pay" style="margin-top:10px">%s</table>
   <p style="font-size:8.6px;letter-spacing:.04em;margin-top:9px;color:#9A968E">Todas as parcelas
   por transferência bancária.</p>
   <div class="note" style="margin-top:9mm"><h4>UM INTERLOCUTOR</h4>
    <p>Da aprovação à entrega, vocês tratam com a arquiteta responsável pelo projeto. Um contrato,
    uma data, um nome para chamar.</p></div>
  </div>
  <div class="fora">
   <div class="eyebrow" style="margin-bottom:10px">O QUE NÃO ESTÁ NESTA PROPOSTA</div>
   <h3>Pedra</h3><p>Granito, quartzito e qualquer bancada, sóculo ou tampo em pedra não entram no
   escopo da Valvic.</p>
   <h3>Eletrodomésticos, adegas e metais</h3><p>Cooktop, forno, coifa, chopeira, geladeira, as duas
   adegas da sala de jantar, cubas, torneiras e metais sanitários. O nicho e o ponto de cada um são
   nossos; o equipamento, não.</p>
   <h3>Obra civil e instalações</h3><p>Alvenaria, elétrica, hidráulica, pintura de parede, forro e
   piso.</p>
   <h3>Decoração</h3><p>Mobiliário solto, cortinas, tapetes, objetos e quadros.</p>
   <h3>O que só aparece no 3D</h3><p>Item que apareça no render e não esteja no detalhamento
   executivo não está nesta conta — pode ser levantado à parte.</p>
  </div>
 </div>
 <div class="sign"><div>%s</div><div>Valvic Marcenaria · Vargas Decor LTDA</div></div>
</div>""" % (PRAZO, ARQ, ARQ, pay, CLIENTE), n='21'))

# 22 · contracapa ──────────────────────────────────────────────────────────────
P.append(page("""<div class="cover">
 <div class="txt">
  <div class="brand">VALVIC MARCENARIA</div>
  <h1 style="font-size:40px">Um contrato.<br>Uma data.<br>Um nome<br>para chamar.</h1>
  <div class="sub">Obrigado pela confiança em pôr esta casa<br>na nossa mão.</div>
  <div class="grid">
   <div><div class="k">PROPOSTA</div><div class="v">%s · Brisas da Pampulha</div></div>
   <div><div class="k">VALIDADE</div><div class="v">30 dias</div></div>
   <div><div class="k">CENÁRIO RECOMENDADO</div><div class="v">Blum · %s</div></div>
   <div><div class="k">SEGUNDO CENÁRIO</div><div class="v">Häfele · %s</div></div>
  </div>
  <div class="tag">VALVIC · VARGAS DECOR LTDA &nbsp;·&nbsp; %s</div>
 </div>
 <div class="ph" style="background-image:url('%s')"></div>
</div>""" % (CLIENTE, brl(TOT_B), brl(TOT_H), DATA, b64(FIM)), foot=False))

html = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
        '<title>Proposta Valvic · Karylen e Henrique</title><style>%s</style></head><body>%s'
        '</body></html>') % (CSS.replace('%HERO%', '46%'), ''.join(P))
open(SAIDA, 'w', encoding='utf-8').write(html)
print('%s · %d páginas · %.1f MB' % (SAIDA, len(P), len(html) / 1e6))
print('BLUM %s · HÄFELE %s · diferença %s' % (brl(TOT_B), brl(TOT_H), brl(DIF)))
