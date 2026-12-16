# -*- coding: utf-8 -*-
"""Proposta de Luciene e Bruno · Espaço de Convivência — A4 paisagem, HTML.

⭐⭐ SEGUE PÁGINA A PÁGINA O PADRÃO DA CASA (caderno da Karylen), pelo mesmo
   caminho validado na Jaqueline e no [656] Ceará. Mesmos blocos, mesma
   ordem, mesmas classes de CSS:

     capa (.cover) · abertura com foto sangrada (.hero) · quatro cartões
     (.cards) · doze etapas (.steps) · índice (.idx) · DOIS AMBIENTES POR
     PÁGINA (.duo) · a ferragem (.strip) · folha de produto (.prod + .faixa)
     · investimento (.tbl + .strip) · decisão e garantia (.cmp) · condições
     (.cond + .sign) · contracapa

   ⛔ Não se inventa layout aqui. Na Jaqueline eu inventei (.amb, .idxc,
     .kpibar) e o Jonathan devolveu: "vc nao esta montando a proposta
     conforme o padrao".

⭐ O caderno da Rennan Reis tem 15 renders 3D. Onde há render, a foto entra
   sangrada. O DEPÓSITO é o único ambiente sem render: lá entra a elevação
   técnica da folha 03/05, com a classe .dw.

[Jonathan 16/12/2026]
  "escritorio, cozinha e gourmet suba 10% na mc"
  "considere RT de 10% + 5% de vendedor"
  "monte a proposta na padrão completo da empresa, apenas hafele."
  "pagamento: 40% entrada + 3 parcelas de 20% (60/90/120)"
  "prazo: 120 dias · validade da proposta 7 dias."

Preços: projetos/luciene-bruno/itens.py (HÄFELE · RT 10% + vendedor 5% ·
        MC 50% no escritório, cozinha e gourmet, 40% nos demais)
Texto:  projetos/luciene-bruno/texto.py
Imagens: renders das páginas 10 a 24 do caderno + a elevação do depósito

  python3 build-proposta.py <dir-das-imagens> <saida.html>
"""
import base64, os, re, sys, importlib.util

AQUI   = os.path.dirname(os.path.abspath(__file__))
IMGDIR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, 'img')
SAIDA  = sys.argv[2] if len(sys.argv) > 2 else os.path.join(
    AQUI, 'proposta-luciene-bruno.html')


def _carrega(nome):
    spec = importlib.util.spec_from_file_location(nome, os.path.join(AQUI, nome + '.py'))
    m = importlib.util.module_from_spec(spec); sys.modules[nome] = m
    spec.loader.exec_module(m); return m


_argv = sys.argv[:]; sys.argv = [sys.argv[0]]
orc = _carrega('itens'); sys.argv = _argv
txt = _carrega('texto')

CLIENTE = 'Luciene e Bruno'
LOCAL   = 'Belo Horizonte/MG'
ARQ     = 'Rennan Reis Arquitetura'
DATA    = 'Dezembro de 2026'
RODAPE  = 'VALVIC · ESPAÇO DE CONVIVÊNCIA · LUCIENE E BRUNO'
PRAZO   = '120 dias corridos'
VALID   = '7 dias corridos'

# ⭐ [Jonathan 16/12/2026] "unifique a sala com espaço gourmet". A sala
#   deixa de ter folha própria: os três móveis saem juntos, num bloco .solo
#   do padrão — uma folha inteira para uma prateleira não se sustentava ao
#   lado de um escritório de R$ 27.270.
#   A ordem é pelo peso do investimento. A folha do meio é a .solo; as
#   outras quatro saem em dois .duo.
ORDEM = ['02 Escritório', '05 Cozinha', '06 Espaço gourmet',
         '01 Depósito', '03 Lavabo']
SOLO  = '06 Espaço gourmet'
AMB   = txt.AMB
# os móveis de cada folha: o ambiente unificado soma os do ambiente absorvido
UNI = orc.UNIFICA                       # {'04 Sala': '06 Espaço gourmet'}
def moveis_da_folha(a):
    absorvidos = [x for x, destino in UNI.items() if destino == a]
    return ([k for k in orc.MOVEIS if orc.AMB[k] == a]
            + [k for x in absorvidos for k in orc.MOVEIS if orc.AMB[k] == x])

CAPA, HERO, FIM = 'coz1', 'jan1', 'sup1'
TIRA = [('esc2', 'ESCRITÓRIO'), ('gou1', 'ESPAÇO GOURMET'), ('sal1', 'SALA')]

# ── confere que proposta e orçamento falam dos mesmos móveis ────────────────
#   A trava é pelo CÓDIGO (M01, M02, … P2), que é como a prancha nomeia cada
#   peça — não pelo nome por extenso, que na proposta é escrito para ser lido
#   dentro da folha do ambiente ("Mesa em L e gaveteiro", e não "…do
#   escritório", que a folha já diz no título).
cod = lambda s: s.split(' · ')[0].strip()
for amb, d in AMB.items():
    no_orc = [cod(k) for k in moveis_da_folha(amb)]
    no_txt = [cod(n) for n, _ in d['itens']]
    if no_orc != no_txt:
        raise SystemExit('⛔ %s\n   orçamento: %s\n   proposta : %s'
                         % (amb, no_orc, no_txt))
if sorted(ORDEM) != sorted(AMB):
    raise SystemExit('⛔ ORDEM não cobre os ambientes: %s' % sorted(AMB))
# nenhum móvel pode ficar de fora de alguma folha
_cob = [k for a in ORDEM for k in moveis_da_folha(a)]
if sorted(_cob) != sorted(orc.MOVEIS):
    raise SystemExit('⛔ móvel sem folha: %s'
                     % sorted(set(orc.MOVEIS) - set(_cob)))

# ⛔ A PROPOSTA RECALCULA O PREÇO EXPLICITAMENTE, para não depender de qual
#   foi a última constante mexida no itens.py. Mesma trava do Ceará.
#   ⛔ E A PARTIR DE 16/12 QUATRO AMBIENTES TÊM PREÇO DECLARADO pelo
#     Jonathan (sala, depósito, escritório e cozinha). Preço declarado não se
#     recalcula: ele vem do motor, que o rateia entre os móveis do ambiente.
BASE  = orc.M.base(parcelas=0, rt=0.10, vendedor=0.05)      # 71,69%
MC    = {'02 Escritório': 0.50, '05 Cozinha': 0.50, '06 Espaço gourmet': 0.50}
MC_PAD = 0.40
C     = orc.custos(orc.FER_HAF)
PV    = {k: round(C['cdi'][k]/(BASE - MC.get(orc.AMB[k], MC_PAD))/10)*10
         for k in orc.MOVEIS}
for amb, alvo in orc.PRECO_AMB.items():
    PV.update(orc._rateia(alvo, [k for k in orc.MOVEIS if orc.AMB[k] == amb]))
if PV != orc.PV:
    raise SystemExit('⛔ a proposta e o motor discordam do preço:\n   %s'
                     % {k: (PV[k], orc.PV[k]) for k in PV if PV[k] != orc.PV[k]})
TOTAL = sum(PV.values())

PARCELAS = [('Entrada, na assinatura do contrato',  '40%', TOTAL*0.40),
            ('60 dias após a assinatura',           '20%', TOTAL*0.20),
            ('90 dias após a assinatura',           '20%', TOTAL*0.20),
            ('120 dias após a assinatura',          '20%', TOTAL*0.20)]

N_MOV = len(orc.MOVEIS)
N_AMB = len(ORDEM)
N_GAV = sum(orc.FERR[k].get('corr', 0) for k in orc.MOVEIS)
N_DOB = sum(orc.FERR[k].get('dobr', 0) for k in orc.MOVEIS)
N_PIS = sum(orc.FERR[k].get('pist', 0) for k in orc.MOVEIS)
# ⛔ 39 é o número de DOBRADIÇAS, não de portas — porta alta leva três. As
#   portas são as peças de 18 mm cuja descrição é porta ou báscula.
N_PORTAS = sum(q for k in orc.MOVEIS for esp, d, c, l, q, fc, cor in orc.PCS[k]
               if esp == 18 and ('orta' in d or 'áscula' in d)
               and 'Folha' not in d)
N_CHAPAS = int(round(sum(orc.custos(orc.FER_HAF)['chapas'].values())))
OPC_CD, OPC_PV = orc.opcional_cremalheira()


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

.hero{position:absolute;left:0;right:0;top:0;height:%HERO%;background-size:cover;
      background-position:center}
.hero .lbl{position:absolute;left:0;bottom:0;background:rgba(36,31,27,.88);color:#EDE7DC;
      font-size:8px;letter-spacing:.2em;padding:8px 18px;font-weight:700}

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

.cards{display:grid;grid-template-columns:repeat(4,1fr);gap:7mm}
.cards .c{border:1px solid var(--line);padding:13px 15px}
.cards .c .n{font-family:Georgia,serif;font-size:19px;color:var(--goldlt);line-height:1}
.cards .c h3{font-size:10px;font-weight:700;margin:7px 0 7px;line-height:1.35}
.cards .c p{font-size:8.6px;line-height:1.6}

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

.idx{display:grid;grid-template-columns:1fr 1fr;gap:0 10mm}
.idx .row{display:flex;gap:10px;padding:9px 0;border-bottom:1px solid var(--line);
       align-items:baseline}
.idx .row .n{font-family:Georgia,serif;font-size:13px;color:var(--goldlt);width:20px;flex:none}
.idx .row .m{width:36mm;font-size:9.5px;font-weight:700;flex:none}
.idx .row .d{font-size:8px;color:#9A968E;text-align:right;flex:1;line-height:1.4}

.duo{position:absolute;left:0;right:0;top:0;bottom:0;display:grid;
     grid-template-columns:1fr 1fr;gap:0}
.duo>section{position:relative;overflow:hidden;padding:0 0 9mm}
.duo>section+section{border-left:1px solid var(--line)}
.duo .ph{height:88mm;background-size:cover;background-position:center;position:relative}
.duo .ph .lbl{position:absolute;left:0;bottom:0;background:rgba(36,31,27,.88);color:#EDE7DC;
     font-size:7px;letter-spacing:.18em;padding:6px 13px;font-weight:700}
.duo .in{padding:7mm 11mm 0 11mm}
.duo .num{font-family:Georgia,serif;font-size:17px;color:var(--gold);line-height:1}
.duo h1{font-size:21px;margin:5px 0 5mm}
.duo ul{list-style:none}
.duo li{border-bottom:1px solid var(--line);padding:4px 0 4px 11px;position:relative;
     font-size:8px;line-height:1.46;color:var(--muted)}
.duo li:last-child{border-bottom:0}
.duo li::before{content:"";position:absolute;left:0;top:8px;width:3px;height:3px;
     background:var(--goldlt)}
.duo li b{color:var(--ink);font-weight:700}
.duo li .it{font-family:Georgia,serif;color:var(--goldlt);font-size:8px;margin-right:5px}
.duo .cham{font-size:8.4px;line-height:1.5;color:var(--muted);margin-bottom:4mm;
     font-style:italic}
.duo .note{margin-top:4mm;padding:9px 12px}
.duo .note h4{font-size:7px;margin-bottom:5px}
.duo .note p{font-size:7.6px;line-height:1.5}
.duo .mat{font-size:6.6px;letter-spacing:.14em;color:#A8A49C;line-height:1.65;
     margin-top:4mm;text-transform:uppercase}
.duo .pg{position:absolute;right:11mm;bottom:3mm;font-size:7.5px;letter-spacing:.2em;
     color:#A8A49C}

/* um ambiente por folha — foto grande à esquerda, coluna à direita */
.solo{display:flex;height:100%}
.solo .ph{width:57%;background-size:cover;background-position:center;position:relative}
.solo .ph .lbl{position:absolute;left:0;bottom:11mm;background:rgba(36,31,27,.88);color:#EDE7DC;
     font-size:8px;letter-spacing:.2em;padding:7px 16px;font-weight:700}
.solo .col{width:43%;padding:14mm 13mm 8mm 11mm;display:flex;flex-direction:column;
     overflow:hidden;position:relative}
.solo .num{font-family:Georgia,serif;font-size:21px;color:var(--gold);line-height:1}
.solo h1{font-size:26px;margin:6px 0 4mm}
.solo .cham{font-size:9px;line-height:1.5;color:var(--muted);margin-bottom:5mm;
     font-style:italic}
.solo ul{list-style:none;flex:1}
.solo li{border-bottom:1px solid var(--line);padding:6px 0 6px 13px;position:relative;
     font-size:8.6px;line-height:1.5;color:var(--muted)}
.solo li:last-child{border-bottom:0}
.solo li::before{content:"";position:absolute;left:0;top:11px;width:4px;height:4px;
     background:var(--goldlt)}
.solo li b{color:var(--ink);font-weight:700}
.solo li .it{font-family:Georgia,serif;color:var(--goldlt);font-size:8.6px;margin-right:5px}
.solo .note{margin-top:4mm;padding:10px 13px}
.solo .note h4{font-size:7px;margin-bottom:5px}
.solo .note p{font-size:7.8px;line-height:1.5}
.solo .mat{font-size:6.6px;letter-spacing:.14em;color:#A8A49C;line-height:1.65;margin-top:5mm;
     text-transform:uppercase}
.solo .cfoot{display:flex;justify-content:space-between;font-size:7.5px;letter-spacing:.2em;
     color:#A8A49C;margin-top:4mm;padding-top:3mm;border-top:1px solid var(--line)}

table{border-collapse:collapse;width:100%}
.tbl th{font-size:7.5px;letter-spacing:.2em;color:#8E8A82;font-weight:700;text-align:left;
        padding:0 0 7px;text-transform:uppercase}
.tbl th.r,.tbl td.r{text-align:right}
.tbl td{font-size:9.5px;padding:7px 0;border-bottom:1px solid var(--line);color:var(--ink)}
.tbl td.r{font-weight:700;background:var(--cream);padding-right:10px}
.tbl th.r{background:var(--cream);padding-right:10px;padding-top:7px}
.tbl.big td{padding:13px 0;font-size:11px}
.tbl.big tr.tt td{padding-top:15px;font-size:13px;border-top:1.5px solid var(--ink);
     border-bottom:0}
.tbl.big tr.tt td.r{font-size:15px}
.tbl tr.opc td{font-size:8.6px;color:#8E8A82;padding-top:11px;border-bottom:0}
.tbl tr.opc td.r{background:none;font-weight:400;color:#8E8A82}
.pay td{font-size:9.5px;padding:9px 0;border-bottom:1px solid var(--line);color:var(--ink)}
.pay td.r{text-align:right;color:var(--gold);font-weight:700}
.pay td.q{text-align:right;color:#9A968E;font-size:8.6px}
.tot{font-family:Georgia,serif;font-size:28px;color:var(--ink);margin-top:3px}
.cmp td,.cmp th{padding:10px 12px;font-size:10px;border-bottom:1px solid var(--line)}
.cmp th{font-size:7.5px;letter-spacing:.2em;color:#8E8A82;font-weight:700;text-align:center}
.cmp .k{color:var(--muted);font-size:9.5px}
.cmp .a{background:var(--cream);text-align:center;font-weight:700}
.cmp .big{font-family:Georgia,serif;font-size:17px;font-weight:400}
.cmp.una td.a,.cmp.una th:nth-child(2){width:52%}

.cond .b{border-bottom:1px solid var(--line);padding-bottom:5mm;margin-bottom:5mm}
.cond .b:last-child{border-bottom:0}
.cond .b .v{font-size:13px;color:var(--ink);margin:5px 0 4px}
.cond .b p{font-size:8.6px;line-height:1.6}
.fora h3{font-size:10px;font-weight:700;margin-bottom:4px}
.fora p{font-size:8.6px;line-height:1.6;margin-bottom:5mm}
.sign{position:absolute;left:0;right:0;bottom:0;display:grid;grid-template-columns:1fr 1fr;
      gap:16mm}
.sign div{border-top:1px solid var(--ink);padding-top:4mm;font-size:9.5px}

.cols3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:9mm}
.prod{display:grid;grid-template-columns:1fr 1fr 1fr;gap:9mm;margin-top:6mm}
.prod .ims{display:flex;gap:3mm;height:43mm}
.prod .ims div{flex:1;background-size:cover;background-position:center;position:relative}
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
.strip.dois{grid-template-columns:1fr 1fr;height:56mm;gap:7mm}

/* ── .dw · DESENHO TÉCNICO ───────────────────────────────────────────────
   O depósito é o único ambiente sem render no caderno. Render cortado
   continua lendo bem; elevação cortada perde cota e perde a prova de que o
   orçamento saiu dali. Então a caixa recebe .dw e passa a conter o desenho
   inteiro sobre o creme da paleta. Nenhuma outra regra do padrão muda.   */
.dw{background-size:contain !important;background-repeat:no-repeat;
    background-position:center;background-color:#FAF7F1}
"""


def page(inner, cls='', foot=True, n=None):
    f = ('<div class="foot"><span>%s</span><span>%s</span></div>' % (RODAPE, n or '')) if foot else ''
    return '<div class="page %s">%s%s</div>\n' % (cls, inner, f)


def hero(img, lbl, h='46%'):
    return ('<div class="hero" style="height:%s;background-image:url(\'%s\')">'
            '<div class="lbl">%s</div></div>') % (h, b64(img), lbl)


P = []

# 01 · capa ──────────────────────────────────────────────────────────────────
P.append(page("""<div class="cover">
 <div class="txt">
  <div class="brand">VALVIC MARCENARIA</div>
  <h1>Luciene<br>e Bruno</h1>
  <div class="sub">Doze móveis de um projeto executivo,<br>do primeiro desenho ao dia da
  instalação.</div>
  <div class="grid">
   <div><div class="k">PROJETO</div><div class="v">%s</div></div>
   <div><div class="k">LOCAL</div><div class="v">%s</div></div>
   <div><div class="k">FERRAGEM</div><div class="v"><b>Häfele</b></div></div>
   <div><div class="k">DATA</div><div class="v">%s</div></div>
  </div>
  <div class="tag">PROPOSTA DE MARCENARIA &nbsp;·&nbsp; VALVIC · VARGAS DECOR</div>
 </div>
 <div class="ph" style="background-image:url('%s')"></div>
</div>""" % (ARQ, LOCAL, DATA, b64(CAPA)), foot=False))

# 02 · o que este projeto pede ───────────────────────────────────────────────
P.append(page(hero(HERO, 'SALA DE JANTAR · IMAGEM DO PROJETO EXECUTIVO') + """
<div style="position:absolute;left:18mm;right:18mm;top:100mm;bottom:17mm">
 <div class="eyebrow ln">O QUE ESTE PROJETO PEDE</div>
 <h1 style="margin-top:8mm">Uma garagem vira a casa inteira.</h1>
 <p class="lead" style="margin-top:7mm;max-width:215mm">O caderno da %s transforma um porão de
 garagem em espaço de convivência: cozinha, sala de jantar, estar, escritório, lavabo, depósito e
 um gourmet sob pergolado. São <b>%d móveis</b>, e entre eles mais ofícios do que
 marcenaria de chapa — estrutura de metalon pintado, porta ripada com perfil interno, porta de
 correr em MDF e prateleira flutuante de 3,44 m. Uma só empresa respondendo por tudo o que está
 nestas folhas: um contrato, uma data, um nome para chamar.</p>
 <div class="note alerta" style="position:absolute;left:0;right:0;bottom:0">
  <h4>O QUE FOI ORÇADO — LEIA ANTES DOS NÚMEROS</h4>
  <p>As imagens deste caderno <b>saíram das próprias pranchas da %s</b>. E o preço não veio delas:
  <b>o orçamento foi levantado peça a peça sobre a folha 05/05</b>, o detalhamento de marcenaria,
  móvel por móvel e cota por cota — cada chapa por cor e por espessura, cada ferragem, cada metro
  de fita e cada serviço de serralheria entrando pelo nome. São <b>%d chapas e %d peças</b>. É o
  detalhamento que está precificado aqui, e é ele que será executado.</p>
 </div>
</div>""" % (ARQ, N_MOV, ARQ, N_CHAPAS, sum(C['npc'].values())), n='02'))

# 03 · a empresa ─────────────────────────────────────────────────────────────
P.append(page("""<div class="pad">
 <div class="eyebrow ln">A VALVIC</div>
 <h1 style="margin-top:7mm">Fábrica própria, equipe própria, uma responsável.</h1>
 <p class="lead" style="margin-top:7mm">Um projeto como este raramente se perde na marcenaria. Ele
 se perde na costura entre os ofícios, quando cada um chega com contrato próprio, prazo próprio e
 medida própria: o serralheiro vem com a cota de antes, a marmoraria aparece depois da instalação,
 o vidraceiro atrasa — e alguém tem de decidir quem espera quem. Esse alguém costuma ser o dono da
 casa. Aqui não há essa costura para fazer: os ofícios que esta proposta reúne entram no mesmo
 escopo, no mesmo contrato e na mesma data.</p>
 <div class="cards" style="margin-top:10mm">
  <div class="c"><div class="n">01</div><h3>O projeto pede mais que marcenaria.</h3>
   <p>A folha 05/05 pede estrutura de metalon com pintura eletrostática preta em três móveis,
   porta ripada com perfil interno contra empeno e uma porta de correr em MDF de 35 mm — e nada
   disso é marcenaria de chapa. Tudo o que este caderno lista entra no nosso escopo e sai no mesmo
   contrato: uma só especificação, uma só medição, uma só data.</p></div>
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
  <p>Doze móveis, uma só empresa respondendo por tudo. Na próxima folha, o caminho
  que o projeto percorre — etapa por etapa, até o dia em que ele está em uso.</p>
 </div>
</div>""" % ARQ, n='03'))

# 04 · as doze etapas ────────────────────────────────────────────────────────
ETAPAS = [
 ('PARTIDA', 'da decisão ao contrato', [
  ('DECISÃO', 'Aprovação', 'Escopo, padrão de MDF e linha de ferragem definidos. Nada entra em '
   'produção sem essa decisão.', 'Escopo fechado, ambiente por ambiente.'),
  ('REGISTRO', 'Contrato', 'Contrato assinado, prazos e responsabilidades registrados. Tudo o que '
   'foi dito fica escrito.', 'Contrato e cronograma com datas.')]),
 ('ENGENHARIA', 'da obra ao arquivo de máquina', [
  ('PAREDE', 'Medição técnica', 'Nossa equipe mede a obra no local. O detalhamento passa a '
   'conversar com a parede real — e esta é uma reforma, onde isso pesa mais.',
   'Medidas da obra construída, não do desenho.'),
  ('DESENHO', 'Detalhamento', 'Fechamos com você e com a %s cada decisão de execução antes de '
   'cortar nada.' % ARQ, 'Nenhuma decisão de execução em aberto.'),
  ('ARQUIVO', 'Programação', 'O detalhamento vira arquivo de máquina. O erro é corrigido na tela, '
   'não na chapa.', 'Plano de corte e usinagem programado.')]),
 ('FÁBRICA', 'onde o móvel nasce e é testado', [
  ('CORTE', 'Usinagem', 'Corte, furação, fresa e acabamento de borda. Tudo acontece dentro da '
   'nossa fábrica.', 'Peças prontas e identificadas, uma por uma.'),
  ('ENCAIXE', 'Montagem em fábrica', 'O móvel é montado aqui antes de ir para a obra. Problema de '
   'encaixe morre aqui.', 'Móvel montado e testado antes de sair.'),
  ('CHECKLIST', 'Conferência', 'Peça por peça contra o projeto: medida, cor, ferragem e sentido '
   'de abertura.', 'Checklist assinado antes do carregamento.')]),
 ('ENTREGA', 'da nossa fábrica à sua casa', [
  ('CARGA', 'Transporte', 'Embalagem, carregamento e transporte são nossos, da nossa fábrica até a '
   'porta da sua casa. O móvel não troca de mão no caminho.',
   'Móvel embalado e carregado por quem o montou.'),
  ('PRUMO', 'Instalação', 'Equipe própria instala, nivela e regula. A obra recebe móvel pronto, '
   'não peça solta.', 'Móveis no lugar, nivelados e regulados.'),
  ('TESTE', 'Vistoria técnica', 'Com você, abrimos tudo: cada porta, cada gaveta, cada báscula. '
   'Nada passa sem testar.', 'Ajustes finais feitos na sua frente.'),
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

# 05 · índice dos ambientes ──────────────────────────────────────────────────
rows = ''
for n, a in enumerate(ORDEM, 1):
    d = AMB[a]
    rows += ('<div class="row"><span class="n">%02d</span><span class="m">%s'
             '<div style="font-size:7.5px;font-weight:400;color:#9A968E;margin-top:3px">'
             '%d %s</div></span><span class="d">%s</span></div>') % (
        n, d['nome'], len(d['itens']),
        'móvel' if len(d['itens']) == 1 else 'móveis', d['chamada'])
P.append(page("""<div class="pad">
 <div class="eyebrow ln">OS AMBIENTES</div>
 <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:6mm">
  <h1>Cinco ambientes,<br>%d móveis.</h1>
  <p style="max-width:118mm;text-align:right">Uma folha por ambiente, com o que a Valvic executa
  ali e o que entra no mesmo contrato. Cada móvel foi levantado sobre a folha 05/05 do executivo.
  <b>A pedra, a churrasqueira, as esquadrias de alumínio e as instalações não entram no
  escopo</b> — a caixaria sai nivelada e pronta para recebê-las.</p>
 </div>
 <div class="idx" style="margin-top:8mm">%s</div>
</div>""" % (N_MOV, rows), n='05'))

# 06 a 08 · DOIS ambientes por página ────────────────────────────────────────
def _lista(d):
    lis = ''
    for nome, desc in d['itens']:
        num, _, mov = nome.partition(' · ')
        m = re.fullmatch(r'(?:Item\s+)?(M\d+|P\d+|\d+)', num)
        if m: tag = '<span class="it">%s</span>' % m.group(1)
        else: tag, mov = '', nome
        lis += '<li>%s<b>%s.</b> %s</li>' % (tag, mov, ' '.join(desc.split()))
    return lis


def _notas(d, chaves=('nota', 'nota2')):
    return ''.join('<div class="note"><h4>%s</h4><p>%s</p></div>' % d[c]
                   for c in chaves if d.get(c))


def bloco(n, a):
    d = AMB[a]
    return """<section>
 <div class="ph%s" style="background-image:url('%s')"><div class="lbl">%s</div></div>
 <div class="in">
  <div class="num">%02d</div>
  <h1>%s</h1>
  <div class="cham">%s</div>
  <ul>%s</ul>
  %s
  <div class="mat">%s</div>
 </div></section>""" % (' dw' if d.get('dw') else '', b64(d['img']), d['lbl'], n,
                        d['nome'], d['chamada'], _lista(d), _notas(d, ('nota',)),
                        d['mat'])


def solo(n, a, pg):
    """⭐ o bloco .solo do padrão: um ambiente ocupa a folha inteira."""
    d = AMB[a]
    return """<div class="solo">
 <div class="ph%s" style="background-image:url('%s')"><div class="lbl">%s</div></div>
 <div class="col">
  <div class="num">%02d</div>
  <h1>%s</h1>
  <div class="cham">%s</div>
  <ul>%s</ul>
  %s
  <div class="mat">%s</div>
  <div class="cfoot"><span>%s</span><span>%s</span></div>
 </div></div>""" % (' dw' if d.get('dw') else '', b64(d['img']), d['lbl'], n,
                    d['nome'], d['chamada'], _lista(d), _notas(d), d['mat'],
                    RODAPE, pg)


# ⭐ cinco folhas de ambiente em três páginas: .duo · .solo · .duo
FOLHAS, i, pg = [], 0, 6
while i < len(ORDEM):
    if ORDEM[i] == SOLO:
        P.append(page(solo(i + 1, ORDEM[i], '%02d' % pg), foot=False))
        i += 1
    else:
        par = [a for a in ORDEM[i:i + 2] if a != SOLO]
        P.append(page('<div class="duo">%s</div>'
                      % ''.join(bloco(i + j + 1, a) for j, a in enumerate(par)),
                      n='%02d' % pg))
        i += len(par)
    pg += 1

# 09 · a ferragem ────────────────────────────────────────────────────────────
P.append(page("""<div class="pad">
 <div class="eyebrow ln">A FERRAGEM — O QUE NINGUÉM VÊ E TODO MUNDO USA</div>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:11mm;margin-top:7mm">
  <div>
   <h1>A parte do móvel que você só descobre no terceiro ano.</h1>
   <p class="lead" style="margin-top:7mm">Chapa, cor e puxador você confere no dia da entrega.
   Dobradiça, corrediça e pistão, não: essas você só descobre no terceiro ano, quando a porta
   começa a cair, a gaveta a raspar ou a báscula a não parar mais onde você deixou.</p>
   <p style="margin-top:5mm">É por isso que a ferragem tem folha própria neste caderno, com a
   linha de cada peça escrita pelo nome. <b>O executivo da %s não especifica marca de ferragem em
   lugar nenhum</b> — a escolha é de quem monta o móvel, e esta proposta diz qual foi.</p>
  </div>
  <div>
   <p>Quando uma proposta diz "ferragem de primeira linha", ela não disse nada: todo fabricante
   tem linha de entrada e linha de topo. Por isso a ferragem deste projeto está <b>nomeada</b>, e
   não descrita por adjetivo.</p>
   <p style="margin-top:5mm">E o conjunto não é híbrido: <b>o projeto inteiro sai com a mesma
   linha</b>, do depósito ao gourmet. São <b>%d dobradiças</b>, <b>%d caixas de gaveta</b> e
   <b>%d pistões de báscula</b> — num projeto desse tamanho, misturar série é o que faz um
   ambiente envelhecer antes dos outros.</p>
  </div>
 </div>
 <div class="cols3" style="margin-top:8mm">
  <div><div class="eyebrow">A DOBRADIÇA</div>
   <p style="margin-top:4mm">Trabalha toda vez que uma porta abre. Quando cansa, a porta deixa de
   fechar sozinha e começa a desalinhar — e nenhuma regulagem resolve de vez. São <b>%d</b> neste
   projeto, e <b>18 delas vão nas nove básculas do escritório</b>, que abrem sobre a cabeça de
   quem trabalha.</p></div>
  <div><div class="eyebrow">A CORREDIÇA</div>
   <p style="margin-top:4mm">Carrega o peso da gaveta cheia. São <b>%d caixas</b>: cinco no balcão
   de 3 m da cozinha e três no gaveteiro móvel do escritório. Quando ela cansa, a gaveta raspa,
   trava no meio do curso e para de sair inteira.</p></div>
  <div><div class="eyebrow">O PISTÃO DA BÁSCULA</div>
   <p style="margin-top:4mm">É o que segura a porta aberta no ar. São <b>%d</b>, todos no aéreo do
   escritório. Pistão fraco deixa a porta cair sozinha depois de alguns meses — e numa porta que
   abre sobre a cabeça, isso não é um defeito de conforto.</p></div>
 </div>
 <div class="strip dois">%s</div>
</div>""" % (ARQ, N_DOB, N_GAV, N_PIS, N_DOB, N_GAV, N_PIS, ''.join(
    '<div style="background-image:url(\'%s\')"><span>%s</span></div>' % (b64(i), t)
    for i, t in (('det/det1', 'AS CINCO GAVETAS DO BALCÃO DE 3 m'),
                 ('det/det2', 'AS NOVE BÁSCULAS DO ESCRITÓRIO')))), n='09'))

# 10 · Häfele · a folha de produto ───────────────────────────────────────────
P.append(page("""<div class="badge">A LINHA DESTA PROPOSTA</div>
<div class="pad">
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:9mm">
  <div>
   <div class="eyebrow ln">A LINHA DE FERRAGEM</div>
   <h1 style="margin-top:6mm;font-size:30px"><b style="font-weight:700">Häfele</b>. A escolha da
   Valvic quando o projeto não manda.</h1>
  </div>
  <p class="lead" style="padding-top:10mm">Cada porta e cada gaveta deste projeto se movem sobre
  uma destas peças. O executivo não especifica marca — <b>esta proposta especifica</b>, e o
  projeto inteiro sai na mesma linha.</p>
 </div>
 <div class="faixa" style="margin-top:7mm">
  <div><div class="kn">1923</div><div class="kl">HÄFELE · ALEMÃ E FAMILIAR DESDE</div></div>
  <p><b>Fundada em Nagold, no sul da Alemanha, e familiar até hoje.</b> A Häfele fabrica ferragem
  de móvel há mais de um século e opera em mais de cinquenta países, com estrutura própria no
  Brasil. Para você isso tem um efeito prático e nada abstrato: <b>peça de reposição e assistência
  não dependem de importação a cada chamado</b>. Ferragem que não se repõe vira móvel trocado.</p>
 </div>
 <div class="prod">
  <div>
   <div class="ims"><div style="background-image:url('%s')"></div></div>
   <div class="cat">DOBRADIÇA</div>
   <div class="nm">Häfele</div>
   <ul>
    <li><b>Regulagem nos três eixos</b>, que permite realinhar a frente anos depois sem desmontar
    nada — e numa reforma, onde a parede nunca está perfeita, isso se usa.</li>
    <li>Calço de encaixe: a porta sai e volta sem ferramenta, para limpar ou pintar atrás.</li>
    <li>Vão nas <b>%d portas</b> do projeto, do depósito ao gourmet — são %d unidades,
    porque porta alta leva três.</li>
   </ul>
  </div>
  <div>
   <div class="ims"><div style="background-image:url('%s')"></div></div>
   <div class="cat">CORREDIÇA DE GAVETA</div>
   <div class="nm">Hardt · oculta, com amortecimento</div>
   <ul>
    <li><b>Oculta sob a gaveta</b>: a lateral fica limpa, sem trilho de metal à vista. Nas gavetas
    do balcão de 3 m, que abrem na altura dos olhos de quem está sentado, isso aparece.</li>
    <li><b>Fechamento amortecido</b>: a gaveta não bate no fim do curso — e é a batida repetida
    que desregula o móvel ao longo dos anos.</li>
    <li>São <b>%d caixas de gaveta</b> neste projeto.</li>
   </ul>
  </div>
  <div>
   <div class="ims"><div style="background-image:url('%s')"></div></div>
   <div class="cat">O PISTÃO, EM TODA BÁSCULA</div>
   <div class="nm">Pistão com amortecimento</div>
   <ul>
    <li><b>Vai nas %d básculas do escritório</b>, sem exceção. A porta sobe, fica onde você
    deixou e desce devagar.</li>
    <li>É mecânico — sem motor, sem bateria, sem nada para ligar na tomada. Não há o que
    manter.</li>
    <li>O aéreo tem <b>80 cm de altura em duas faixas de 40</b>, logo acima da bancada: é o
    pistão que permite que ali não haja uma única porta de giro.</li>
   </ul>
  </div>
 </div>
 <div class="note" style="margin-top:6mm">
  <p>A ferragem é a peça que mais trabalha no móvel e a que menos aparece na proposta. Quando uma
  marcenaria a nomeia sem o cliente exigir, está dizendo onde escolheu não abrir mão. As três
  peças acima são as que se movem em cada porta e cada gaveta deste projeto — e as que continuam
  se movendo no décimo ano.</p>
 </div>
</div>""" % (b64('det/det2'), N_PORTAS, N_DOB,
             b64('det/det1'), N_GAV,
             b64('det/det3'), N_PIS), n='10'))

# 11 · investimento — ambiente a ambiente ────────────────────────────────────
TIRAHTML = ''.join('<div style="background-image:url(\'%s\')"><span>%s</span></div>'
                   % (b64(i), t) for i, t in TIRA)
rows = ''
for n, k in enumerate(ORDEM, 1):
    itens = moveis_da_folha(k)
    rows += ('<tr><td style="width:10mm;color:#A8A49C;font-family:Georgia,serif">%02d</td>'
             '<td><b>%s</b></td>'
             '<td class="r" style="background:none;font-weight:400;color:#9A968E;'
             'font-size:9px">%d</td>'
             '<td class="r">%s</td></tr>') % (
        n, AMB[k]['nome'], len(itens), brl(sum(PV[m] for m in itens)))
P.append(page("""<div class="pad">
 <div class="eyebrow ln">O INVESTIMENTO</div>
 <h1 style="margin-top:6mm">Ambiente a ambiente.</h1>
 <div style="display:grid;grid-template-columns:1fr 74mm;gap:10mm;margin-top:7mm">
  <div>
   <table class="tbl big">
    <tr><th></th><th>AMBIENTE</th><th class="r" style="background:none">MÓVEIS</th>
        <th class="r">INVESTIMENTO</th></tr>
    %s
    <tr class="tt"><td></td><td><b>TOTAL DA PROPOSTA</b></td>
     <td class="r" style="background:none;color:var(--muted)">%d</td>
     <td class="r">%s</td></tr>
    <tr class="opc"><td></td>
     <td>OPCIONAL &nbsp;·&nbsp; duas cremalheiras com três prateleiras em MDF Freijó, na sala.
     Estão na <b>lista de especificação</b> da folha 01/05, não no quadro de marcenaria.</td>
     <td></td><td class="r">%s</td></tr>
   </table>
  </div>
  <div>
   <div class="note"><h4>O QUE ESTÁ INCLUSO</h4><p>Projeto executivo de marcenaria, medição no
   local, material, usinagem, ferragens Häfele, <b>a serralheria de metalon com pintura
   eletrostática preta</b> das três estruturas de prateleira e da mesa, o sistema deslizante
   amortecido da porta do lavabo, os suportes ocultos das prateleiras, embalagem, montagem e
   instalação por equipe própria — num só contrato, com uma só data e uma só responsável.</p></div>
   <div class="note" style="margin-top:5mm"><h4>GARANTIA</h4><p>Cinco anos sobre a marcenaria.
   Instalação e regulagem, 2 anos. A ferragem segue a garantia do fabricante, e a interlocução é
   nossa.</p></div>
   <div style="border-top:1px solid #1C1916;margin-top:6mm;padding-top:6mm">
    <div class="eyebrow" style="color:#8E8A82">TOTAL · FERRAGEM HÄFELE</div>
    <div class="tot">%s</div>
    <p style="font-size:9px;margin-top:6px">%d ambientes · %d móveis · %d peças</p>
   </div>
  </div>
 </div>
 <div class="strip">%s</div>
</div>""" % (rows, N_MOV, brl(TOTAL), brl(OPC_PV), brl(TOTAL), N_AMB, N_MOV,
             sum(C['npc'].values()), TIRAHTML), n='11'))

# 12 · a decisão e a garantia ────────────────────────────────────────────────
linhas_cmp = [
    ('Quem responde pelo móvel',          'A Valvic, uma só',   True),
    ('Garantia sobre a marcenaria',       '5 anos',             True),
    ('Instalação e regulagem',            '2 anos',             False),
    ('Fábrica',                           'Própria',            False),
    ('Equipe de montagem',                'Própria',            False),
    ('Medição no local antes de cortar',  'Sempre',             False),
    ('Serralheria de metalon',            'No mesmo contrato',  False),
    ('Linha de ferragem',                 'Häfele, em tudo',    False),
    ('Prazo de execução',                 PRAZO,                False),
]
tr = ''.join('<tr><td class="k">%s</td><td class="a%s">%s</td></tr>'
             % (k, ' big' if big else '', v) for k, v, big in linhas_cmp)
P.append(page("""<div class="pad">
 <div class="eyebrow ln">A DECISÃO E A GARANTIA</div>
 <h1 style="margin-top:7mm">O que está contratado,<br>escrito pelo nome.</h1>
 <div style="display:grid;grid-template-columns:1fr 72mm;gap:10mm;margin-top:7mm">
  <table class="cmp una">
   <tr><th style="text-align:left;border-bottom:1px solid #1C1916"></th>
       <th style="background:var(--cream);border-bottom:1px solid #1C1916">ESTA PROPOSTA</th></tr>
   %s
  </table>
  <div>
   <div class="eyebrow">A GARANTIA · O QUE ESTÁ ESCRITO NO TERMO</div>
   <p style="margin-top:9px;font-size:9.5px">Quem responde é a casa que desenhou, produziu e
   instalou o móvel: você não fala com fabricante nenhum — abre um chamado com a Valvic, e a
   Valvic responde.</p>
   <p style="margin-top:6px;font-size:9.5px"><b>Cobre</b> defeito de fabricação e de montagem:
   estrutura, colagem, fita, usinagem e a ferragem de movimento que esta proposta nomeia.
   Instalação e regulagem têm dois anos. O termo é assinado na entrega, com o número de cada
   ambiente deste caderno.</p>
   <p style="margin-top:6px;font-size:9.5px"><b>Não cobre</b> mau uso, excesso de carga, umidade
   por vazamento ou obra, nem peça trocada por terceiro. A serralheria de metalon segue a mesma
   garantia da marcenaria; a ferragem segue a do fabricante, com a interlocução conosco.</p>
   <div class="note" style="margin-top:6mm">
    <h4>É UMA REFORMA, E ISSO MUDA UMA COISA</h4>
    <p>O espaço existe: tem pilar, viga e pé-direito de 2,34 m já construídos. <b>A medição
    técnica no local entra antes do corte</b> e tem data própria no cronograma — parede de obra
    antiga raramente está no esquadro do desenho, e é melhor descobrir isso na fita métrica do que
    na instalação.</p>
   </div>
  </div>
 </div>
 <div class="note" style="position:absolute;left:0;right:0;bottom:0">
  <h4>O QUE A PEDRA NÃO FAZ, E A MARCENARIA FAZ</h4>
  <p>Três móveis deste projeto existem para receber pedra: o balcão de 3 m, o corpo da ilha e os
  dois balcões do gourmet. <b>A pedra é da marmoraria</b> — a folha 03/05 tem seção própria para
  ela. O que sai daqui é a caixaria que a sustenta, <b>nivelada e no esquadro</b>, porque bancada
  assentada sobre caixaria torta trinca no primeiro ano. É a parte invisível do trabalho, e é a
  que decide se a pedra dura.</p>
 </div>
</div>""" % tr, n='12'))

# 13 · condições ─────────────────────────────────────────────────────────────
pay = ''.join('<tr><td>%s</td><td class="q">%s</td><td class="r">%s</td></tr>'
              % (q, pc, brl(v)) for q, pc, v in PARCELAS)
P.append(page("""<div class="pad">
 <div class="eyebrow ln">CONDIÇÕES</div>
 <h1 style="margin-top:7mm">Prazo, pagamento e fronteiras.</h1>
 <div style="display:grid;grid-template-columns:1fr 1fr 76mm;gap:10mm;margin-top:9mm">
  <div class="cond">
   <div class="b"><div class="eyebrow">VALIDADE DESTA PROPOSTA</div><div class="v">%s</div>
    <p>Preço de material e de ferragem importada reajusta com câmbio.</p></div>
   <div class="b"><div class="eyebrow">PRAZO DE EXECUÇÃO</div><div class="v">%s</div>
    <p>Contados da aprovação do detalhamento de execução, não da assinatura. A medição técnica
    entra antes e tem data própria no cronograma.</p></div>
   <div class="b"><div class="eyebrow">GARANTIA</div><div class="v">5 anos</div>
    <p>Cinco anos sobre a marcenaria. Instalação e regulagem, dois anos. Termo assinado na
    entrega.</p></div>
   <div class="b"><div class="eyebrow">O QUE FOI ORÇADO</div>
    <div class="v">A folha 05/05 do executivo</div>
    <p>O levantamento foi feito peça a peça sobre o <b>detalhamento de marcenaria</b> do caderno
    da %s, móvel por móvel e cota por cota. As imagens saíram das mesmas pranchas.</p></div>
   <div class="b"><div class="eyebrow">PADRÃO DE MDF</div>
    <div class="v">Freijó Puro, da Duratex</div>
    <p>Como manda a prancha, em todas as faces aparentes, com <b>interior em MDF Branco TX</b>.
    O puxador é <b>cava de 45°</b> — usinada no próprio MDF nas áreas secas, em perfil metálico
    nas áreas molhadas, como os dois detalhes em escala 1:1 da folha 05/05.</p></div>
  </div>
  <div>
   <div class="eyebrow">FORMAS DE PAGAMENTO</div>
   <table class="pay" style="margin-top:10px">%s</table>
   <p style="font-size:8.6px;letter-spacing:.04em;margin-top:9px;color:#9A968E">Todas as parcelas
   por transferência bancária ou PIX. Com prazo de %s, <b>a última parcela vence com o móvel já
   instalado e vistoriado</b>.</p>
   <div class="note" style="margin-top:9mm"><h4>UM INTERLOCUTOR</h4>
    <p>Da aprovação à entrega, você trata com a arquiteta responsável pelo projeto. Um contrato,
    uma data, um nome para chamar.</p></div>
  </div>
  <div class="fora">
   <div class="eyebrow" style="margin-bottom:10px">O QUE NÃO ESTÁ NESTA PROPOSTA</div>
   <h3>Pedra</h3><p>Bancadas em granito e em quartzito, sóculos, soleiras, rodabancas e o
   revestimento da escada. <b>Saem da marmoraria</b>, com seção própria na folha 03/05. A caixaria
   vai nivelada e pronta para recebê-las.</p>
   <h3>Churrasqueira e cobogó</h3><p>A churrasqueira pré-moldada, o porcelanato que a reveste e o
   cobogó cerâmico são de outro fornecedor.</p>
   <h3>Esquadrias de alumínio</h3><p>As cinco portas de correr e as cinco janelas em alumínio com
   vidro temperado, e o pergolado. <b>A porta de correr do lavabo, em MDF, é nossa</b> e está
   nesta proposta.</p>
   <h3>Obra civil e instalações</h3><p>Alvenaria, impermeabilização, pintura, gesso, forro, piso,
   revestimento, elétrica e hidráulica — inclusive a caixa de gordura e o bombeamento de esgoto
   que a folha 05/05 exige.</p>
   <h3>Eletrodomésticos e metais</h3><p>Cooktop, forno, geladeira, cubas e metais são do cliente.
   O nicho e o recorte da caixaria são nossos.</p>
   <h3>Decoração</h3><p>Mobiliário solto, mesas bistrô, banquetas, cadeiras, puffs, jardineiras,
   tapete e o espelho orgânico do lavabo.</p>
   <h3>Frete</h3><p>A ser confirmado conforme o número de viagens.</p>
  </div>
 </div>
 <div class="sign"><div>%s</div><div>Valvic Marcenaria · Vargas Decor LTDA</div></div>
</div>""" % (VALID, PRAZO, ARQ, pay, PRAZO, CLIENTE), n='13'))

# 14 · contracapa ────────────────────────────────────────────────────────────
P.append(page("""<div class="cover">
 <div class="txt">
  <div class="brand">VALVIC MARCENARIA</div>
  <h1 style="font-size:40px">Um contrato.<br>Uma data.<br>Um nome<br>para chamar.</h1>
  <div class="sub">Obrigada pela confiança em pôr este projeto<br>na nossa mão.</div>
  <div class="grid">
   <div><div class="k">PROPOSTA</div><div class="v">%s</div></div>
   <div><div class="k">VALIDADE</div><div class="v">%s</div></div>
   <div><div class="k">FERRAGEM</div><div class="v">Häfele</div></div>
   <div><div class="k">INVESTIMENTO</div><div class="v">%s</div></div>
  </div>
  <div class="tag">VALVIC · VARGAS DECOR LTDA &nbsp;·&nbsp; %s</div>
 </div>
 <div class="ph" style="background-image:url('%s')"></div>
</div>""" % (CLIENTE, VALID, brl(TOTAL), DATA, b64(FIM)), foot=False))

html = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
        '<title>Proposta Valvic · Espaço de Convivência · Luciene e Bruno</title>'
        '<style>%s</style></head><body>%s</body></html>') % (
    CSS.replace('%HERO%', '46%'), ''.join(P))
with open(SAIDA, 'w', encoding='utf-8') as f:
    f.write(html)
print('%s · %d páginas · %.1f MB' % (SAIDA, len(P), len(html) / 1e6))
print('HÄFELE %s · %d ambientes · %d móveis · base %.2f%% · MC conferida %.1f%%'
      % (brl(TOTAL), N_AMB, N_MOV, BASE*100,
         orc.M.mc(TOTAL, C['CD'], 0, 0.10, 0.05)*100))
