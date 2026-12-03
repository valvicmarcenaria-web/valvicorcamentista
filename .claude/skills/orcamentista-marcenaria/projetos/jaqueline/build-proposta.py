# -*- coding: utf-8 -*-
"""Proposta da Jaqueline · Alphaville/MG — A4 paisagem, HTML.

⭐⭐ ESTE ARQUIVO SEGUE PÁGINA A PÁGINA O CADERNO DA KARYLEN, que é o padrão da
   casa. Mesmos blocos, mesma ordem, mesmas classes de CSS:

     capa (.cover) · abertura com foto sangrada (.hero) · quatro cartões
     (.cards) · doze etapas (.steps) · quem responde · índice (.idx) ·
     DOIS AMBIENTES POR PÁGINA (.duo) · a ferragem · folha de produto de cada
     marca (.prod + .faixa) · investimento por cenário (.tbl + .strip) ·
     decisão e garantia (.cmp) · condições (.cond + .sign) · contracapa

   ⛔ Na primeira versão eu inventei layouts (.amb, .idxc, .kpibar) em vez de
     usar os blocos do padrão. O Jonathan devolveu: *"vc nao esta montando a
     proposta conforme o padrao"* e *"monte no mesmo padrao do que foi enviado
     para a karylen"*. Esta versão corrige isso.

⭐ A ÚNICA ADAPTAÇÃO AO MATERIAL: este executivo não tem render de 3D, são 22
   pranchas técnicas. Então onde o caderno da Karylen punha foto, aqui entra a
   ELEVAÇÃO do executivo — e, como desenho técnico cortado não serve, as
   caixas de imagem ganham o modificador `.dw`, que troca `cover` por
   `contain` sobre fundo creme. O resto do CSS não muda uma linha.

[Jonathan 03/12/2026] prazo de 120 dias · pagamento conforme a proposta da
Karylen · RT de 5% (já dentro dos preços, vindo de itens.py).

Preços: projetos/jaqueline/itens.py   ·   Texto: projetos/jaqueline/texto.py
Imagens: recortes das elevações (ver IMG.md) + catálogo Häfele

  python3 build-proposta.py <dir-das-imagens> <saida.html>
"""
import base64, os, sys, importlib.util

AQUI   = os.path.dirname(os.path.abspath(__file__))
IMGDIR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, 'img')
SAIDA  = sys.argv[2] if len(sys.argv) > 2 else os.path.join(AQUI, 'proposta-jaqueline.html')


def _carrega(nome):
    spec = importlib.util.spec_from_file_location(nome, os.path.join(AQUI, nome + '.py'))
    m = importlib.util.module_from_spec(spec); sys.modules[nome] = m
    spec.loader.exec_module(m); return m


orc = _carrega('itens')
txt = _carrega('texto')
AMB = txt.AMB
ORDEM = list(AMB)

CLIENTE  = 'Jaqueline'
LOCAL    = 'Alphaville · Nova Lima/MG'
ARQ      = 'BEJO Arquitetura'
DATA     = 'Dezembro de 2026'
RODAPE   = 'VALVIC · JAQUELINE · ALPHAVILLE'
# ⭐ [Jonathan 03/12] prazo de 120 dias e "pagamento conforme a proposta da
#   karylen": 20% na assinatura e quatro parcelas de 20%.
#   ⚠ A ÚLTIMA PARCELA VENCE 30 DIAS DEPOIS DA ENTREGA, porque lá o prazo era
#     de 150 dias e aqui é de 120. Argumento de venda forte do lado do
#     cliente, 20% recebido depois de entregue do nosso. Se a preferência for
#     fechar dentro do prazo, a escada vira 30/60/90/120.
PRAZO    = '120 dias corridos'
PARCELAS = [('Entrada, na assinatura do contrato', '20%'),
            ('60 dias após a assinatura',  '20%'),
            ('90 dias após a assinatura',  '20%'),
            ('120 dias após a assinatura', '20%'),
            ('150 dias após a assinatura', '20%')]
CAPA, FIM = 'e22', 'e19'        # o closet fechado · o mesmo closet por dentro
HERO, QUEM = 'e14', 'e17'       # abertura: o quarto · quem responde: o closet
TIRA = [('e03', 'COZINHA'), ('e09', 'ESPAÇO GOURMET'), ('e22', 'CLOSET')]

# ── confere que proposta e orçamento falam dos mesmos móveis ────────────────
for amb, d in AMB.items():
    no_orc = [k for k in orc.MOVEIS if orc.AMB[k] == amb]
    no_txt = [n for n, _ in d['itens']]
    if no_orc != no_txt:
        raise SystemExit('⛔ %s\n   orçamento: %s\n   proposta : %s'
                         % (amb, no_orc, no_txt))

TOT_B, TOT_H = orc.T_BLUM, orc.T_HAF
DIF   = TOT_B - TOT_H
N_MOV = len(orc.MOVEIS)
N_GAV = sum(orc.FERR[k]['corr']  for k in orc.MOVEIS)
N_DOB = sum(orc.FERR[k]['dobr']  for k in orc.MOVEIS)
N_ART = sum(orc.FERR[k]['artic'] for k in orc.MOVEIS)
N_PUL = sum(orc.FERR[k]['puls']  for k in orc.MOVEIS)


def brl(v):
    return 'R$ ' + format(int(round(v)), ',d').replace(',', '.')


def b64(nome):
    with open(os.path.join(IMGDIR, nome + '.jpg'), 'rb') as f:
        return 'data:image/jpeg;base64,' + base64.b64encode(f.read()).decode()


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

/* ── .dw · DESENHO TÉCNICO ───────────────────────────────────────────────
   A ÚNICA adaptação do padrão a este projeto. O caderno da Karylen punha
   foto de render em .ph, .hero, .cover .ph e .strip div, todas com
   background-size:cover — e render cortado continua lendo bem. Aqui o que
   entra é ELEVAÇÃO DO EXECUTIVO, e desenho técnico cortado não serve para
   nada: some cota, some módulo, some a prova de que o orçamento saiu dali.
   Então a caixa recebe .dw e passa a conter o desenho inteiro sobre o creme
   da paleta. Nenhuma outra regra do padrão muda.                        */
 /* o .idx do padrão foi desenhado para 15 ambientes em duas colunas; com
    quatro ele vira uma coluna e a linha cresce na mesma proporção. */
.idx.larga{grid-template-columns:1fr}
.idx.larga .row{padding:16px 0;gap:14px}
.idx.larga .row .n{font-size:17px;width:26px}
.idx.larga .row .m{font-size:13px;width:66mm}
.idx.larga .row .d{font-size:9.4px;line-height:1.5}
/* ⭐ [Jonathan 03/12] "o corte das imagens nao ficou legal". O .strip do
   padrão é de três caixas iguais e bem horizontais — e as duas imagens da
   folha 09 não são: a da cozinha é QUADRADA (báscula em cima, dobradiça ao
   lado, gaveta embaixo: cortar na horizontal mata as três) e a do movimento
   é uma FAIXA. Então a folha 09 ganha um strip assimétrico: caixa quase
   quadrada para a primeira, faixa larga para a segunda, e cada arquivo foi
   recortado na proporção da sua caixa, não da caixa do padrão.           */
.strip.dois{grid-template-columns:74mm 1fr;height:62mm;gap:7mm}
.strip.dois div{background-position:center}
.tbl.big td{padding:13px 0;font-size:11px}
.tbl.big tr.tt td{padding-top:15px;font-size:13px;border-top:1.5px solid var(--ink);
     border-bottom:0}
.tbl.big tr.tt td.r{font-size:15px}
.tbl.inv td{padding:4px 0;font-size:8.6px}
.tbl.inv tr.sec td{padding-top:9px;font-size:10px;border-bottom:1.5px solid var(--gold)}
.tbl.inv td.it{padding-left:5mm;color:var(--muted);font-size:8.4px}
.tbl.inv td.it+td.r{font-weight:400}
.dw{background-size:contain !important;background-repeat:no-repeat;
    background-position:center;background-color:#FAF7F1}
.duo .ph.dw{background-position:center 42%}
.strip div.dw{background-color:#F0EADF}
"""


def page(inner, cls='', foot=True, n=None):
    f = ('<div class="foot"><span>%s</span><span>%s</span></div>' % (RODAPE, n or '')) if foot else ''
    return '<div class="page %s">%s%s</div>\n' % (cls, inner, f)


def hero(img, lbl, h='46%'):
    return ('<div class="hero dw" style="height:%s;background-image:url(\'%s\')">'
            '<div class="lbl">%s</div></div>') % (h, b64(img), lbl)


P = []

# 01 · capa ──────────────────────────────────────────────────────────────────
P.append(page("""<div class="cover">
 <div class="txt">
  <div class="brand">VALVIC MARCENARIA</div>
  <h1>Jaqueline</h1>
  <div class="sub">Quatro ambientes de um projeto executivo,<br>do primeiro desenho ao dia da
  instalação.</div>
  <div class="grid">
   <div><div class="k">PROJETO</div><div class="v">%s</div></div>
   <div><div class="k">LOCAL</div><div class="v">%s</div></div>
   <div><div class="k">CENÁRIOS</div><div class="v"><b>Blum</b> · Häfele</div></div>
   <div><div class="k">DATA</div><div class="v">%s</div></div>
  </div>
  <div class="tag">PROPOSTA DE MARCENARIA &nbsp;·&nbsp; VALVIC · VARGAS DECOR</div>
 </div>
 <div class="ph dw" style="background-image:url('%s')"></div>
</div>""" % (ARQ, LOCAL, DATA, b64(CAPA)), foot=False))

# 02 · o que este projeto pede ───────────────────────────────────────────────
P.append(page(hero(HERO, 'QUARTO DO CASAL · ELEVAÇÃO 02 DO EXECUTIVO') + """
<div style="position:absolute;left:18mm;right:18mm;top:100mm;bottom:17mm">
 <div class="eyebrow ln">O QUE ESTE PROJETO PEDE</div>
 <h1 style="margin-top:8mm">Quatro ambientes. Uma empresa só.</h1>
 <p class="lead" style="margin-top:7mm;max-width:215mm">Cozinha, espaço gourmet, quarto do casal e
 closet, num executivo só da %s — e, dentro dele, mais ofícios do que marcenaria: doze folhas de
 vidro reflecta bronze com perfil metálico, espelho prata com LED embutido, pé metálico sob medida
 e iluminação em perfil em três ambientes. Uma só empresa respondendo por tudo o que está nestas
 folhas: um contrato, uma data, um nome para chamar.</p>
 <div class="note alerta" style="position:absolute;left:0;right:0;bottom:0">
  <h4>O QUE FOI ORÇADO — LEIA ANTES DOS NÚMEROS</h4>
  <p>As imagens deste caderno <b>são as próprias elevações do executivo da %s</b>, recortadas das
  pranchas. Não há render de 3D neste projeto, e não faria falta: <b>o orçamento foi levantado peça
  a peça sobre o detalhamento</b>, prancha por prancha, cota por cota — cada chapa, cada ferragem,
  cada metro de fita e cada serviço de vidro e de espelho entrando pelo nome. É o detalhamento que
  está precificado aqui, e é ele que será executado.</p>
 </div>
</div>""" % (ARQ, ARQ), n='02'))

# 03 · a empresa ─────────────────────────────────────────────────────────────
P.append(page("""<div class="pad">
 <div class="eyebrow ln">A VALVIC</div>
 <h1 style="margin-top:7mm">Fábrica própria, equipe própria, uma responsável.</h1>
 <p class="lead" style="margin-top:7mm">Um projeto como este raramente se perde na marcenaria. Ele
 se perde na costura entre os ofícios, quando cada um chega com contrato próprio, prazo próprio e
 medida própria: o vidraceiro atrasa, o serralheiro vem com a cota de antes, a marmoraria aparece
 depois da instalação — e alguém tem de decidir quem espera quem. Esse alguém costuma ser o dono
 da casa. Aqui não há essa costura para fazer: os ofícios que esta proposta reúne entram no mesmo
 escopo, no mesmo contrato e na mesma data.</p>
 <div class="cards" style="margin-top:10mm">
  <div class="c"><div class="n">01</div><h3>O projeto pede mais que marcenaria.</h3>
   <p>O detalhamento da %s pede vidro reflecta bronze com perfil metálico, espelho prata, pé
   metálico sob medida e iluminação embutida — e nada disso é marcenaria. Tudo o que este caderno
   lista entra no nosso escopo e sai no mesmo contrato: uma só especificação, uma só medição, uma
   só data.</p></div>
  <div class="c"><div class="n">02</div><h3>A peça sai daqui conferida.</h3>
   <p>Detalhamento, programação, usinagem, montagem e conferência acontecem dentro da nossa
   fábrica. Cada módulo é montado aqui antes de ser embalado: porta regulada, gaveta corrida,
   acabamento visto de perto, com luz e com tempo. O que chega na obra chega para ser instalado,
   não para ser resolvido.</p></div>
  <div class="c"><div class="n">03</div><h3>Uma arquiteta responsável pelo projeto.</h3>
   <p>Do orçamento aprovado à entrega, o projeto tem uma arquiteta nossa como responsável. É ela
   quem lê o executivo prancha por prancha, leva as decisões técnicas até você, está na medição no
   local e segue as peças pela fábrica até o dia da instalação.</p></div>
  <div class="c"><div class="n">04</div><h3>O executivo de marcenaria é nosso.</h3>
   <p>Antes de cortar, a Valvic desenha. O projeto de interiores diz o que o ambiente precisa ser;
   o nosso executivo de marcenaria diz como cada móvel se constrói — estrutura, ferragem, sentido
   de abertura, passagem de fiação, folga de instalação. Ele é aprovado por você e pela %s, e é
   isso que a fábrica executa.</p></div>
 </div>
 <div class="note" style="position:absolute;left:0;right:0;bottom:0">
  <p>Quatro ambientes, %d móveis, uma só empresa respondendo por tudo. Na próxima folha, o caminho
  que o projeto percorre — etapa por etapa, até o dia em que ele está em uso.</p>
 </div>
</div>""" % (ARQ, ARQ, N_MOV), n='03'))

# 04 · as doze etapas ────────────────────────────────────────────────────────
ETAPAS = [
 ('PARTIDA', 'da decisão ao contrato', [
  ('DECISÃO', 'Aprovação', 'Escopo, padrão de MDF e cenário de ferragem definidos. Nada entra em '
   'produção sem essa decisão.', 'Escopo fechado, ambiente por ambiente.'),
  ('REGISTRO', 'Contrato', 'Contrato assinado, prazos e responsabilidades registrados. Tudo o que '
   'foi dito fica escrito.', 'Contrato e cronograma com datas.')]),
 ('ENGENHARIA', 'da obra ao arquivo de máquina', [
  ('PAREDE', 'Medição técnica', 'Nossa equipe mede a obra no local. O detalhamento passa a '
   'conversar com a parede real.', 'Medidas da obra construída, não do desenho.'),
  ('DESENHO', 'Detalhamento', 'Fechamos com você e com a %s cada decisão de execução antes de '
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
   'porta da sua casa. O móvel não troca de mão no caminho.',
   'Móvel embalado e carregado por quem o montou.'),
  ('PRUMO', 'Instalação', 'Equipe própria instala, nivela e regula. A obra recebe móvel pronto, '
   'não peça solta.', 'Móveis no lugar, nivelados e regulados.'),
  ('TESTE', 'Vistoria técnica', 'Com você, abrimos tudo: cada porta, cada gaveta, cada luz. Nada '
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
  <p style="max-width:95mm;padding-bottom:4px">Da sua decisão até o projeto pronto são doze
  etapas — e nenhuma delas muda de dono.</p>
 </div>
 <div class="steps">%s</div>
</div>""" % cols, n='04'))

# 05 · quem responde ─────────────────────────────────────────────────────────
P.append(page("""<div style="display:flex;height:100%%">
 <div style="width:46%%;padding:16mm 11mm 14mm 18mm;display:flex;flex-direction:column">
  <div class="eyebrow ln">QUEM RESPONDE</div>
  <h1 style="margin-top:8mm;font-size:28px">Uma arquiteta responsável, do começo ao fim</h1>
  <p class="lead" style="margin-top:7mm">Do orçamento aprovado à entrega, o seu projeto tem uma
  arquiteta responsável. É ela que está na obra no dia da medição, detalha a execução junto com a
  %s, confere o móvel montado na fábrica e está na sua casa no dia da instalação.</p>
  <p style="margin-top:5mm">Você não explica o seu projeto duas vezes. Fala sempre com a mesma
  pessoa — e essa pessoa conhece o projeto inteiro, não um ambiente dele.</p>
  <div class="note" style="margin-top:auto">
   <h4>O QUE ISSO MUDA NA PRÁTICA</h4>
   <p>Quando uma das doze folhas de vidro do closet chega com 3 mm a mais, não é você que
   descobre. Quando a pedra atrasa e a caixaria da cozinha depende dela, a data se reorganiza
   dentro da nossa casa, não na sua.</p>
  </div>
  <div style="display:flex;justify-content:space-between;font-size:7.5px;letter-spacing:.2em;
       color:#A8A49C;margin-top:7mm">
   <span>%s</span><span>05</span></div>
 </div>
 <div class="dw" style="width:54%%;background-size:contain;background-repeat:no-repeat;
      background-position:center;background-color:#FAF7F1;position:relative;
      background-image:url('%s')">
  <div style="position:absolute;left:0;bottom:11mm;background:rgba(36,31,27,.88);color:#EDE7DC;
       font-size:8px;letter-spacing:.2em;padding:7px 16px;font-weight:700">PLANTA DO CLOSET</div>
 </div>
</div>""" % (ARQ, RODAPE, b64(QUEM)), foot=False))

# 06 · índice dos ambientes ──────────────────────────────────────────────────
rows = ''
for n, a in enumerate(ORDEM, 1):
    d = AMB[a]
    # ⭐ com só quatro ambientes, listar o material deixava a linha rala: aqui
    #   a coluna da direita traz os MÓVEIS, que é o que o cliente quer ver
    #   antes de virar a folha.
    mv = ' &nbsp;·&nbsp; '.join(nome for nome, _ in d['itens'])
    rows += ('<div class="row"><span class="n">%02d</span><span class="m">%s'
             '<div style="font-size:7.5px;font-weight:400;color:#9A968E;margin-top:3px">'
             '%d móveis</div></span><span class="d">%s</span></div>') % (
        n, d['nome'], len(d['itens']), mv)
P.append(page("""<div class="pad">
 <div class="eyebrow ln">OS AMBIENTES</div>
 <h1 style="margin-top:8mm">Quatro ambientes,<br>%d móveis.</h1>
 <p style="margin-top:6mm">Dois ambientes por folha, com o que a Valvic executa ali e o que entra
 no mesmo contrato. Cada móvel listado foi levantado sobre o detalhamento executivo.</p>
 <div class="idx larga" style="margin-top:9mm">%s</div>
 <div class="note" style="position:absolute;left:0;right:0;bottom:0">
  <h4>O QUE NÃO ESTÁ NESTE ESCOPO</h4>
  <p><b>Pedra</b> — os tampos de cozinha, gourmet e closet saem da marmoraria, e a marcenaria
  entrega a caixaria nivelada e pronta para recebê-los. <b>Eletrodomésticos</b> — forno,
  microondas, lava-louça e cooktop; o nicho é nosso, o aparelho não. <b>Elétrica</b> — fonte,
  driver, circuito e interruptor da iluminação; a fita, o perfil e a usinagem são nossos.</p>
 </div>
</div>""" % (N_MOV, rows), n='06'))

# 07 e 08 · dois ambientes por página ────────────────────────────────────────
def bloco(n, a, pg, lado):
    d = AMB[a]
    lis = ''.join('<li><b>%s.</b> %s</li>' % (nome, desc) for nome, desc in d['itens'])
    rod = ('<div class="pgl">%s</div><div class="pg"></div>' % RODAPE) if lado == 0 else \
          ('<div class="pg">%s</div>' % pg)
    return """<section>
 <div class="ph dw" style="background-image:url('%s')"><div class="lbl">%s</div></div>
 <div class="in">
  <div class="num">%02d</div>
  <div class="eyebrow" style="letter-spacing:.3em;font-size:7.5px">AMBIENTE</div>
  <h1>%s</h1>
  <ul>%s</ul>
  <div class="note"><h4>%s</h4><p>%s</p></div>
  <div class="mat">%s</div>
 </div>%s</section>""" % (b64(d['img']), d['lbl'], n, d['nome'], lis,
                          d['nota'][0], d['nota'][1], d['mat'], rod)


def solo(n, a, pg):
    d = AMB[a]
    lis = ''.join('<li><b>%s.</b> %s</li>' % (nome, desc) for nome, desc in d['itens'])
    return """<div class="solo">
 <div class="ph dw" style="background-image:url('%s')"><div class="lbl">%s</div></div>
 <div class="col">
  <div class="num">%02d</div>
  <div class="eyebrow" style="letter-spacing:.3em">AMBIENTE</div>
  <h1>%s</h1>
  <ul>%s</ul>
  <div class="note" style="margin-top:6mm"><h4>%s</h4><p>%s</p></div>
  <div class="mat">%s</div>
  <div class="cfoot"><span>%s</span><span>%s</span></div>
 </div>
</div>""" % (b64(d['img']), d['lbl'], n, d['nome'], lis, d['nota'][0], d['nota'][1],
             d['mat'], RODAPE, pg)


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

# 09 · a ferragem ────────────────────────────────────────────────────────────
# ⭐ [Jonathan 03/12] "na pagina 9 retire os quantitativos de ferragens, e
#   insira as imagens na composicao". Os números saíram — eles já estão no
#   levantamento interno e, numa folha de venda, contar dobradiça desvia do
#   argumento. No lugar entram três imagens de uso, no bloco .strip do padrão.
P.append(page("""<div class="pad">
 <div class="eyebrow ln">A FERRAGEM — O QUE NINGUÉM VÊ E TODO MUNDO USA</div>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:11mm;margin-top:7mm">
  <div>
   <h1>A parte do móvel que você só descobre no terceiro ano.</h1>
   <p class="lead" style="margin-top:7mm">Chapa, cor e puxador você confere no dia da entrega.
   Dobradiça, corrediça e articulador, não: essas você só descobre no terceiro ano, quando a porta
   começa a cair, a gaveta a raspar ou a báscula a não parar mais onde você deixou.</p>
   <p style="margin-top:5mm">É por isso que a ferragem tem folha própria neste caderno — e dois
   cenários abertos, para você decidir com a informação na mão. <b>O que muda entre eles é a
   dobradiça e a corrediça de gaveta</b>; nas duas folhas seguintes, cada cenário com o que tem
   atrás de si.</p>
  </div>
  <div>
   <p>A comparação entre os dois é <b>série contra série</b>, pelo mesmo tipo de ensaio: ciclos de
   abrir e fechar na dobradiça, pela norma europeia. Comparar marca com marca não diz nada, porque
   cada fabricante tem linha de entrada e linha de topo, e o ensaio muda muito de uma para a
   outra. Nos dois cenários deste projeto entram as séries de topo de cada fabricante.</p>
   <p style="margin-top:5mm">E o conjunto não é híbrido: <b>ou o projeto inteiro sai com ferragem
   de uma, ou sai com ferragem da outra</b>. A única exceção está declarada: o <b>articulador</b>
   do basculante da cozinha e da tampa da penteadeira, e o <b>fecho toque</b> das portas da
   cozinha, seguem Blum nos dois cenários — a Häfele não tem equivalente cotado para eles, e não
   inventamos preço.</p>
  </div>
 </div>
 <div class="cols3" style="margin-top:8mm">
  <div><div class="eyebrow">A DOBRADIÇA</div>
   <p style="margin-top:4mm">Trabalha toda vez que uma porta abre. Quando cansa, a porta deixa de
   fechar sozinha e começa a desalinhar — e nenhuma regulagem resolve de vez. Nas doze folhas de
   vidro do closet, trocá-la é trabalho de vidraceiro, não de chave de fenda.</p></div>
  <div><div class="eyebrow">A CORREDIÇA</div>
   <p style="margin-top:4mm">Carrega o peso da gaveta cheia. Este é um projeto <b>dominado por
   gaveta</b>, da gaveta dupla da cozinha ao porta-joias da penteadeira. Quando ela cansa, a
   gaveta raspa, trava no meio do curso e para de sair inteira.</p></div>
  <div><div class="eyebrow">O ARTICULADOR</div>
   <p style="margin-top:4mm">Segura a frente basculante no ar, com você embaixo dela — no
   basculante da cozinha e na tampa em vidro da penteadeira. Quando cansa, a porta deixa de parar
   onde você deixou.</p></div>
 </div>
 <div class="strip dois">%s</div>
</div>""" % ''.join(
    '<div style="background-image:url(\'%s\')"><span>%s</span></div>' % (b64(i), t)
    for i, t in (('ferragem/blum-cozinha',   'A PORTA, A BÁSCULA E A GAVETA EM USO'),
                 ('ferragem/blum-movimento', 'O FECHAMENTO AMORTECIDO'))), n='09'))

# 10 · Blum · a folha de produto ─────────────────────────────────────────────
P.append(page("""<div class="badge">O CENÁRIO RECOMENDADO</div>
<div class="pad">
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:9mm">
  <div>
   <div class="eyebrow ln">O CENÁRIO QUE A VALVIC RECOMENDA</div>
   <h1 style="margin-top:6mm;font-size:30px"><b style="font-weight:700">Blum</b>. É aqui que a
   Valvic não abre mão.</h1>
  </div>
  <p class="lead" style="padding-top:10mm">Cada porta, cada gaveta e cada frente basculante deste
  projeto se move sobre uma destas peças. Neste cenário, <b>todas são Blum</b> — a austríaca,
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
   <div class="ims"><div style="background-image:url('%s')"></div></div>
   <div class="cat">DOBRADIÇA</div>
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
   <div class="ims"><div style="background-image:url('%s')"></div></div>
   <div class="cat">CORREDIÇA DE GAVETA</div>
   <div class="nm">Blum Movento com Blumotion</div>
   <ul>
    <li><b>Oculta sob a gaveta</b>: a lateral fica limpa, sem trilho de metal à vista.</li>
    <li>Extração total: a gaveta sai inteira e mostra o fundo — e é isso que faz o porta-joias de
    30 nichos da penteadeira funcionar de verdade.</li>
    <li><b>Curso mais macio e maior capacidade de carga</b> — é o que se sente num gavetão cheio,
    que é onde ferragem fraca aparece primeiro.</li>
    <li>São <b>%d caixas de gaveta</b> neste projeto, da cozinha ao closet.</li>
   </ul>
  </div>
  <div>
   <div class="ims"><div style="background-image:url('%s')"></div></div>
   <div class="cat">ARTICULADOR E FECHO TOQUE</div>
   <div class="nm">Blum AVENTOS e TIP-ON</div>
   <ul>
    <li><b>AVENTOS</b>: a frente inteira sobe e fica onde você deixou. É a peça que recebe o peso
    da porta todos os dias, com você embaixo dela. Dimensionada pela altura e pelo peso de cada
    folha, pela tabela do fabricante.</li>
    <li><b>TIP-ON</b>: abertura por toque cem por cento mecânica. Sem motor, sem bateria e sem
    nada para ligar na tomada.</li>
    <li>Neste projeto são <b>%d articuladores</b> e <b>%d fechos toque</b> — e <b>eles seguem Blum
    nos dois cenários</b>.</li>
   </ul>
  </div>
 </div>
 <div class="note" style="margin-top:6mm">
  <p>Ferragem <b>Blum</b> não entra num projeto por acidente: ela entra por decisão de quem monta o
  móvel. Quando uma marcenaria especifica Blum sem o cliente exigir, está dizendo onde escolheu não
  abrir mão. As três peças acima são as que se movem em cada porta, cada gaveta e cada frente
  basculante deste projeto.</p>
 </div>
</div>""" % (b64('ferragem/blum-dobradica'), b64('ferragem/blum-corredica'), N_GAV,
             b64('ferragem/blum-articulador'), N_ART, N_PUL), n='10'))

# 11 · Häfele · a folha de produto ───────────────────────────────────────────
P.append(page("""<div class="pad">
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:9mm">
  <div>
   <div class="eyebrow ln">O SEGUNDO CENÁRIO — REFERÊNCIA EUROPEIA</div>
   <h1 style="margin-top:6mm;font-size:30px"><b style="font-weight:700">Häfele</b>. Alemã, de 1923,
   e sem meio-termo.</h1>
  </div>
  <p class="lead" style="padding-top:10mm">Neste cenário a <b>dobradiça e a corrediça de gaveta
  passam a ser Häfele</b>. É ferragem que a Valvic especifica sem ressalva técnica e assina do
  mesmo jeito — com o prazo de garantia que essa linha sustenta.</p>
 </div>
 <div style="display:grid;grid-template-columns:52mm 1fr;gap:9mm;margin-top:7mm;
      border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:6mm 0">
  <div class="kpi"><div class="n" style="font-size:30px">10 anos</div>
   <div class="l">DE GARANTIA · LINHA HÄFELE</div></div>
  <p>A Häfele é alemã, de Nagold, e fornece ferragem de móvel no mundo inteiro desde 1923. As
  linhas que entram neste cenário são as de topo do catálogo dela, com <b>amortecimento dentro da
  própria peça</b>, carga declarada por norma e montagem e regulagem sem ferramenta. O ensaio de
  durabilidade da dobradiça segue a norma europeia <b>EN 15570</b> — a mesma família de ensaio do
  outro cenário, o que torna a comparação justa. <b>Obs.:</b> o número de ciclos da linha exata que
  a Valvic compra sai da ficha técnica do fabricante e será anexado ao contrato; por isso ele não
  está cravado nesta folha.</p>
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
   <div class="cat">O QUE NÃO MUDA</div><div class="nm">Báscula e fecho toque</div>
   <ul>
    <li>O <b>articulador</b> do basculante da cozinha e da tampa da penteadeira segue <b>Blum</b>,
    assim como o <b>fecho toque</b> das portas da cozinha.</li>
    <li>A casa não tem equivalente Häfele cotado para essas duas peças, e <b>não inventamos
    preço</b>: está declarado aqui e na folha anterior.</li>
    <li>São <b>%d articuladores</b> e <b>%d fechos toque</b> — tudo o mais é Häfele.</li>
   </ul>
  </div>
 </div>
 <div class="note" style="margin-top:6mm">
  <p>As imagens desta folha são do catálogo da própria <b>Häfele</b>. É um cenário honesto:
  ferragem europeia séria, a mesma mão de obra, a mesma arquiteta dedicada, a mesma fábrica. A
  diferença entre ele e o cenário <b>Blum</b> está na margem de ensaio que cada dobradiça tem atrás
  de si, e no prazo de garantia que cada uma sustenta. A Valvic assina os dois.</p>
 </div>
</div>""" % (b64('ferragem/hafele3'), b64('ferragem/hafele1'), b64('ferragem/hafele2'),
             b64('ferragem/hafele4'), N_ART, N_PUL), n='11'))

# 12 · investimento — UMA folha com os dois cenários ─────────────────────────
# ⭐ [Jonathan 03/12] "considere os valores apenas pelos ambientes, nao pelos
#   itens. mescle a pagina 12 e 13". O caderno da Karylen tinha uma folha por
#   cenário porque eram 15 ambientes; com quatro, os dois cabem lado a lado na
#   mesma tabela — e comparar fica mais fácil, que é o ponto da folha.
TIRAHTML = ''.join('<div class="dw" style="background-image:url(\'%s\')"><span>%s</span></div>'
                   % (b64(i), t) for i, t in TIRA)
rows = ''
for n, k in enumerate(ORDEM, 1):
    itens = [m for m in orc.MOVEIS if orc.AMB[m] == k]
    rows += ('<tr><td style="width:12mm;color:#A8A49C;font-family:Georgia,serif">%02d</td>'
             '<td><b>%s</b><div style="font-size:8px;color:#9A968E;margin-top:3px">%d móveis'
             '</div></td><td class="r">%s</td>'
             '<td class="r" style="background:none;font-weight:400;color:var(--muted)">%s</td>'
             '</tr>') % (
        n, AMB[k]['nome'], len(itens),
        brl(sum(orc.PV_BLUM[m] for m in itens)), brl(sum(orc.PV_HAF[m] for m in itens)))
P.append(page("""<div class="badge">O CENÁRIO RECOMENDADO · BLUM</div>
<div class="pad">
 <div class="eyebrow ln">O INVESTIMENTO</div>
 <h1 style="margin-top:7mm">Os dois cenários, ambiente a ambiente.</h1>
 <div style="display:grid;grid-template-columns:1fr 76mm;gap:10mm;margin-top:8mm">
  <div>
   <table class="tbl big">
    <tr><th></th><th>AMBIENTE</th><th class="r">CENÁRIO BLUM</th>
        <th class="r" style="background:none">CENÁRIO HÄFELE</th></tr>
    %s
    <tr class="tt"><td></td><td><b>TOTAL DA PROPOSTA</b></td>
     <td class="r">%s</td>
     <td class="r" style="background:none;color:var(--muted)">%s</td></tr>
   </table>
   <div class="note" style="margin-top:8mm">
    <h4>POR QUE A DIFERENÇA NÃO É SÓ A FERRAGEM</h4>
    <p>Os dois cenários não são o mesmo orçamento com outra peça dentro. São <b>duas linhas do
    mesmo projeto</b>, cada uma com a sua garantia e a sua condição comercial — por isso ambientes
    que quase não levam ferragem de movimento, como o quarto, também aparecem com valores
    diferentes. O desenho, o padrão de MDF, a fábrica e a equipe são os mesmos nos dois.</p>
   </div>
  </div>
  <div>
   <div class="note"><h4>O QUE ESTÁ INCLUSO</h4><p>Projeto executivo de marcenaria, medição no
   local, material, usinagem, ferragens, o vidro reflecta bronze e o espelho com os seus perfis, a
   fita e o perfil de LED, o pé metálico das mesas de cabeceira, embalagem, montagem e instalação
   por equipe própria — num só contrato, com uma só data e uma só arquiteta responsável.</p></div>
   <div class="note" style="margin-top:5mm"><h4>GARANTIA</h4><p>Cinco anos sobre a marcenaria nos
   dois cenários. Sobre a ferragem, <b>trinta anos</b> na linha Blum e <b>dez</b> na Häfele.
   Instalação e regulagem, 2 anos. Vidro, espelho e metal, 1 ano.</p></div>
   <div style="border-top:1px solid #1C1916;margin-top:6mm;padding-top:6mm">
    <div class="eyebrow" style="color:#8E8A82">TOTAL · CENÁRIO BLUM</div>
    <div class="tot">%s</div>
    <div class="eyebrow" style="color:#8E8A82;margin-top:6mm">TOTAL · CENÁRIO HÄFELE</div>
    <div class="tot" style="font-size:22px;color:var(--muted)">%s</div>
    <p style="font-size:9px;margin-top:6px">Quatro ambientes · %d móveis · %d caixas de gaveta</p>
   </div>
  </div>
 </div>
 <div class="strip">%s</div>
</div>""" % (rows, brl(TOT_B), brl(TOT_H), brl(TOT_B), brl(TOT_H), N_MOV, N_GAV, TIRAHTML),
             n='12'))

# 13 · a decisão e a garantia ────────────────────────────────────────────────
linhas_cmp = [
    ('Garantia sobre a ferragem', '30 anos', '10 anos', True),
    ('Garantia sobre a marcenaria', '5 anos', '5 anos', False),
    ('Ciclos de ensaio na dobradiça', '200.000', 'ficha técnica', False),
    ('Dobradiça', 'CLIP top BLUMOTION', 'Metalla', False),
    ('Corrediça de gaveta', 'MOVENTO', 'Matrix Box', False),
    ('Articulador e fecho toque', 'AVENTOS · TIP-ON', 'AVENTOS · TIP-ON', False),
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
   <p style="margin-top:9px;font-size:9.5px">A Valvic dá garantia sobre a marcenaria, e o prazo da
   ferragem acompanha o cenário contratado. Quem responde é a casa que desenhou, produziu e
   instalou o móvel: você não fala com fabricante nenhum — abre um chamado com a Valvic, e a Valvic
   responde.</p>
   <p style="margin-top:6px;font-size:9.5px"><b>Cobre</b> defeito de fabricação e de montagem:
   estrutura, colagem, fita, usinagem e a ferragem de movimento que esta proposta nomeia.
   Instalação e regulagem têm dois anos. O termo é assinado na entrega, com o número de cada
   ambiente desta proposta.</p>
   <p style="margin-top:6px;font-size:9.5px"><b>Não cobre</b> mau uso, excesso de carga, umidade
   por vazamento ou obra, nem peça trocada por terceiro. As doze folhas de vidro reflecta bronze, o
   espelho da penteadeira, os perfis metálicos e o pé metálico das mesas de cabeceira seguem a
   garantia do próprio fornecedor — a instalação e a interlocução são nossas.</p>
   <div class="note" style="margin-top:6mm">
    <h4>POR QUE O PRAZO ACOMPANHA A FERRAGEM</h4>
    <p>É a ferragem de movimento que define quanto tempo o móvel continua funcionando como no dia
    da entrega. A caixa, a chapa e a usinagem são as mesmas nos dois cenários; o que muda é quantos
    anos a porta continua fechando sozinha e a gaveta correndo macia.</p>
   </div>
  </div>
 </div>
 <div class="note" style="position:absolute;left:0;right:0;bottom:0">
  <h4>A RECOMENDAÇÃO DA CASA</h4>
  <p>São duas linhas do mesmo projeto. O escopo é idêntico nas duas, ambiente por ambiente, móvel
  por móvel: mesmo desenho, mesmo padrão de MDF, mesma usinagem, mesma fábrica, mesma equipe e a
  mesma arquiteta responsável. O que muda é a <b>dobradiça e a corrediça de gaveta</b> — e a
  condição comercial de cada linha, que acompanha a garantia: trinta anos contra dez. Num projeto
  com <b>%d caixas de gaveta</b>, a corrediça é a peça que mais trabalha e a que decide se o móvel
  envelhece bem. A Valvic assina as duas; recomenda a primeira.</p>
 </div>
</div>""" % (tr, brl(TOT_B), brl(TOT_H), N_GAV), n='13'))

# 14 · condições ─────────────────────────────────────────────────────────────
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
    <p>Cinco anos sobre a marcenaria nos dois. Sobre a ferragem, <b>trinta anos</b> no cenário Blum
    e <b>dez</b> no Häfele. Instalação e regulagem, dois anos. Termo assinado na entrega.</p></div>
   <div class="b"><div class="eyebrow">O QUE FOI ORÇADO</div>
    <div class="v">O detalhamento executivo</div>
    <p>O levantamento foi feito peça a peça sobre as 22 pranchas da %s. Não há render de 3D neste
    projeto: as imagens deste caderno são as próprias elevações do executivo.</p></div>
   <div class="b"><div class="eyebrow">PADRÃO DE MDF</div><div class="v">Melamínico Fosco</div>
    <p>O executivo traz o padrão como <b>a definir com a cliente</b>. Esta proposta está orçada no
    Melamínico Fosco; a escolha da cor acontece dentro dessa linha, sem alterar o valor. Padrão de
    outra linha é reorçado.</p></div>
  </div>
  <div>
   <div class="eyebrow">FORMAS DE PAGAMENTO</div>
   <table class="pay" style="margin-top:10px">%s</table>
   <p style="font-size:8.6px;letter-spacing:.04em;margin-top:9px;color:#9A968E">Todas as parcelas
   por transferência bancária. Com prazo de %s, <b>a última parcela vence com o móvel já instalado
   e vistoriado</b>.</p>
   <div class="note" style="margin-top:9mm"><h4>UM INTERLOCUTOR</h4>
    <p>Da aprovação à entrega, você trata com a arquiteta responsável pelo projeto. Um contrato,
    uma data, um nome para chamar.</p></div>
  </div>
  <div class="fora">
   <div class="eyebrow" style="margin-bottom:10px">O QUE NÃO ESTÁ NESTA PROPOSTA</div>
   <h3>Pedra</h3><p>Granito, quartzito e qualquer bancada, sóculo ou tampo em pedra — na cozinha,
   no gourmet e na penteadeira — não entram no escopo da Valvic. A caixaria sai nivelada e pronta
   para recebê-los, e a data é coordenada por nós.</p>
   <h3>Eletrodomésticos, cuba e metais</h3><p>Forno, microondas, lava-louça, cooktop, coifa,
   geladeira, cubas, torneiras e metais. O nicho e o ponto de cada um são nossos; o equipamento,
   não.</p>
   <h3>Obra civil e instalações</h3><p>Alvenaria, elétrica, hidráulica, pintura de parede, forro e
   piso. Fonte, driver, circuito, tomada e interruptor da iluminação são da elétrica; a fita, o
   perfil e a usinagem são nossos.</p>
   <h3>Decoração</h3><p>Mobiliário solto, cortinas, tapetes, objetos e quadros.</p>
   <h3>Frete</h3><p>A ser confirmado conforme o número de viagens até Alphaville.</p>
  </div>
 </div>
 <div class="sign"><div>%s</div><div>Valvic Marcenaria · Vargas Decor LTDA</div></div>
</div>""" % (PRAZO, ARQ, pay, PRAZO, CLIENTE), n='14'))

# 15 · contracapa ────────────────────────────────────────────────────────────
P.append(page("""<div class="cover">
 <div class="txt">
  <div class="brand">VALVIC MARCENARIA</div>
  <h1 style="font-size:40px">Um contrato.<br>Uma data.<br>Um nome<br>para chamar.</h1>
  <div class="sub">Obrigada pela confiança em pôr este projeto<br>na nossa mão.</div>
  <div class="grid">
   <div><div class="k">PROPOSTA</div><div class="v">%s · Alphaville</div></div>
   <div><div class="k">VALIDADE</div><div class="v">30 dias</div></div>
   <div><div class="k">CENÁRIO RECOMENDADO</div><div class="v">Blum · %s</div></div>
   <div><div class="k">SEGUNDO CENÁRIO</div><div class="v">Häfele · %s</div></div>
  </div>
  <div class="tag">VALVIC · VARGAS DECOR LTDA &nbsp;·&nbsp; %s</div>
 </div>
 <div class="ph dw" style="background-image:url('%s')"></div>
</div>""" % (CLIENTE, brl(TOT_B), brl(TOT_H), DATA, b64(FIM)), foot=False))

html = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
        '<title>Proposta Valvic · Jaqueline · Alphaville</title><style>%s</style></head><body>%s'
        '</body></html>') % (CSS.replace('%HERO%', '46%'), ''.join(P))
with open(SAIDA, 'w', encoding='utf-8') as f:
    f.write(html)
print('%s · %d páginas · %.1f MB' % (SAIDA, len(P), len(html) / 1e6))
print('BLUM %s · HÄFELE %s · diferença %s' % (brl(TOT_B), brl(TOT_H), brl(DIF)))
