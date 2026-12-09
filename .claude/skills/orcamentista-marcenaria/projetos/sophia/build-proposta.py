# -*- coding: utf-8 -*-
"""Proposta da Sophia · Quarto — DUAS páginas A4 paisagem.

⭐ Mesma identidade do caderno da casa (a paleta, a serifa dos títulos, os
   eyebrows em caixa alta, a caixa creme de nota, a faixa escura), mas em
   FOLDER DE DUAS FOLHAS: três móveis não comportam um caderno de quinze.

     folha 1 · faixa escura de identificação · o render aprovado · o que é o
               projeto · os quatro itens com o que cada um leva
     folha 2 · o investimento · materiais e ferragem · prazo, pagamento,
               garantia e fronteiras · assinatura · tira de detalhes

[Jonathan 09/12/2026] corrediça telescópica Häfele · 60 dias de prazo ·
30% de entrada e o restante em até 5× no cartão sem juros · **mantendo o
preço**, que por isso vem travado de itens.py e não é recalculado aqui.

Imagens: recortes da própria prancha da Coletividade (render aprovado e
perspectivas do SketchUp).

  python3 build-proposta.py <dir-das-imagens> <saida.html>
"""
import base64, os, sys, importlib.util

AQUI   = os.path.dirname(os.path.abspath(__file__))
IMGDIR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, 'img')
SAIDA  = sys.argv[2] if len(sys.argv) > 2 else os.path.join(AQUI, 'proposta-sophia.html')
# ⭐ [Jonathan 09/12] versão com âncora: "um valor de 13.500 mas fechando no
#   valor da proposta apresentando como desconto especial".
#     python3 build-proposta.py img saida.html --ancora 13500
#   ⛔ O PREÇO QUE A CASA RECEBE NÃO MUDA: continua R$ 9.790, com a mesma MC.
#     A âncora é só a forma de apresentar. Por isso o desconto vem com MOTIVO
#     e PRAZO declarados — desconto sem razão desvaloriza o produto e vira
#     expectativa de mais desconto na conversa seguinte.
ANCORA = 0
if '--ancora' in sys.argv:
    ANCORA = int(sys.argv[sys.argv.index('--ancora') + 1])

spec = importlib.util.spec_from_file_location('itens', os.path.join(AQUI, 'itens.py'))
orc = importlib.util.module_from_spec(spec); sys.modules['itens'] = orc
spec.loader.exec_module(orc)

CLIENTE = 'Sophia'
AMBIENTE = 'Quarto'
ARQ     = 'Coletividade · Arquitetura Integrativa'
DATA    = 'Dezembro de 2026'
RODAPE  = 'VALVIC · SOPHIA · QUARTO'
PRAZO   = '60 dias corridos'
TOT     = orc.TOT
ENTRADA = round(TOT*0.30)
RESTO   = TOT - ENTRADA
PARCELA = RESTO/5

ITENS = [
 ('Painel ripado com LED', orc.PV['Painel ripado com LED'],
  '2,52 × 1,30 de painel em <b>21 ripas de 11 cm com 1 cm entre elas</b>, '
  'aplicadas uma a uma. Afastado 10 cm da parede para a cortina correr por '
  'trás, com <b>fita de LED oculta</b> na borda superior e o ponto preparado '
  'para a arandela, no eixo a 1,05 do piso.'),
 ('Prateleiras da parede lateral', orc.PV['Prateleiras da parede lateral'],
  'Duas prateleiras sobre <b>suporte oculto</b>, em duas camadas de 18 mm para '
  'chegar à espessura do projeto. A inferior a 1,61 do piso; a superior com '
  '32 cm de vão livre acima dela.'),
 ('Penteadeira', orc.PV['Penteadeira'],
  '1,22 × 45, tampo a 80 do piso sobre <b>pé de metalon dourado</b>. A gaveta '
  'é um <b>porta-joias de 27 nichos</b> — 21 de 10 × 10 e 6 de 18 × 24 — com '
  'divisória por divisória encaixada à mão.'),
 ('Gaveteiro com rodízios', orc.PV['Gaveteiro com rodízios'],
  '40 de largura e 68 de altura com os rodízios. <b>Três gavetas</b>, a '
  'inferior mais alta, com frentes em Titânio Trama e <b>puxador por recorte '
  'de 12 × 2</b> usinado na própria frente. Corre livre sob a penteadeira.'),
]


def brl(v):
    return 'R$ ' + format(int(round(v)), ',d').replace(',', '.')


def brl2(v):
    return 'R$ ' + f'{v:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')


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


/* ── FOLDER DE DUAS FOLHAS ───────────────────────────────────────────────
   Três móveis não comportam o caderno de quinze folhas, mas a identidade é
   a mesma: paleta, serifa nos títulos, eyebrow em caixa alta, caixa creme
   de nota, faixa escura. Só a arquitetura da página é outra.          */
.topo{background:var(--dark);color:#EDE7DC;padding:9mm 18mm;display:flex;
      justify-content:space-between;align-items:flex-end}
.topo .brand{font-size:8px;letter-spacing:.42em;color:var(--goldlt);font-weight:700}
.topo h1{color:#F6F1E7;font-size:30px;margin-top:4mm;line-height:1.1}
.topo .meta{display:flex;gap:14mm;text-align:right}
.topo .meta .k{font-size:7px;letter-spacing:.22em;color:var(--goldlt);font-weight:700}
.topo .meta .v{font-size:9.5px;color:#EDE7DC;margin-top:4px}

.corpo{position:absolute;left:0;right:0;top:41mm;bottom:13mm;display:grid;
       grid-template-columns:104mm 1fr}
.corpo .ph{background-size:cover;background-position:center;position:relative}
.corpo .ph .lbl{position:absolute;left:0;bottom:0;background:rgba(36,31,27,.88);
       color:#EDE7DC;font-size:7px;letter-spacing:.2em;padding:6px 13px;font-weight:700}
.corpo .col{padding:10mm 18mm 0 12mm;overflow:hidden}

.itens{margin-top:7mm;border-top:1.5px solid var(--gold)}
.itens .it{display:grid;grid-template-columns:11mm 1fr;gap:4mm;
       padding:4.5mm 0;border-bottom:1px solid var(--line);align-items:baseline}
.itens .it .n{font-family:Georgia,serif;font-size:15px;color:var(--goldlt);line-height:1}
.itens .it h3{font-size:10.5px;font-weight:700;margin-bottom:3px}
.itens .it p{font-size:8.2px;line-height:1.52}
.itens .it .vl{text-align:right;font-size:11px;font-weight:700;color:var(--ink)}

.pad2{position:absolute;left:18mm;right:18mm;top:13mm;bottom:13mm}
.g3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10mm;
     height:136mm;overflow:hidden}
.g3 .cond .b{padding-bottom:3.5mm;margin-bottom:3.5mm}
.g3 .cond .b .v{font-size:12px;margin:4px 0 3px}
.g3 .cond .b p{font-size:8.2px;line-height:1.55}
.g3 .fora h3{font-size:9.5px;margin-bottom:3px}
.g3 .fora p{font-size:8.2px;line-height:1.55;margin-bottom:3.5mm}
.g3 h2{font-family:Georgia,serif;font-weight:400;font-size:22px;line-height:1.2}
.escopo{list-style:none;margin-top:6mm;border-top:1.5px solid var(--gold)}
.escopo li{position:relative;padding:4px 0 4px 13px;font-size:9.6px;
       color:var(--ink);border-bottom:1px solid var(--line)}
.escopo li::before{content:"";position:absolute;left:0;top:10px;width:4px;height:4px;
       background:var(--goldlt)}
.total{border-top:1px solid var(--ink);margin-top:6mm;padding-top:5mm}
.total .tot{font-family:Georgia,serif;font-size:32px;color:var(--ink);margin-top:3px}
.total p{font-size:8.6px;margin-top:5px}
/* ── versão com âncora ─────────────────────────────────────────────────── */
.total.ancora{border-top:2px solid var(--gold)}
.total.ancora .linha{display:flex;justify-content:space-between;align-items:center}
.total.ancora .de{font-family:Georgia,serif;font-size:19px;color:#A8A49C;
       text-decoration:line-through;margin-top:2px}
.total.ancora .selo{background:var(--dark);color:var(--goldlt);font-family:Georgia,serif;
       font-size:17px;padding:6px 11px;line-height:1}
.total.ancora .tot{font-size:30px}
.total.ancora p{font-size:8.2px;line-height:1.5}
.total.ancora .tot{color:var(--gold)}
.total.ancora .eco{font-size:9px;font-weight:700;color:var(--ink);margin-top:3px}
.cond .b .rot{font-size:7px;letter-spacing:.22em;color:var(--gold);font-weight:700;
       text-transform:uppercase}
.strip{position:absolute;left:0;right:0;bottom:16mm;height:28mm;display:block}
.strip div{height:100%;background-size:cover;background-position:center}
.sign{position:absolute;left:0;right:0;bottom:0;display:grid;
      grid-template-columns:1fr 1fr;gap:16mm}
.sign div{border-top:1px solid var(--ink);padding-top:3mm;font-size:9px}
"""

# ⭐ [Jonathan 09/12] "tire os valores de cada item, deixe apenas o valor
#   total". O preço aparece UMA vez, grande, na folha 2 — e o cliente lê o
#   escopo inteiro antes de chegar nele.
linhas = ''.join(
    '<div class="it"><div class="n">%02d</div><div class="tx"><h3>%s</h3><p>%s</p></div></div>'
    % (i, n, d) for i, (n, _, d) in enumerate(ITENS, 1))

escopo = ''.join('<li>%s</li>' % n for n, _, _ in ITENS)

P1 = """<div class="page">
 <div class="topo">
  <div><div class="brand">VALVIC MARCENARIA</div>
   <h1>%s · %s</h1></div>
  <div class="meta">
   <div><div class="k">PROJETO</div><div class="v">%s</div></div>
   <div><div class="k">DATA</div><div class="v">%s</div></div>
  </div>
 </div>
 <div class="corpo">
  <div class="ph" style="background-image:url('%s')"><div class="lbl">RENDERIZAÇÃO APROVADA</div></div>
  <div class="col">
   <div class="eyebrow ln">O QUE ESTE QUARTO PEDE</div>
   <p class="lead" style="margin-top:5mm">Quatro peças que conversam entre si: um
   <b>painel ripado</b> que corre a parede inteira e recebe a luz, duas prateleiras
   flutuantes, uma <b>penteadeira</b> com a gaveta compartimentada e um
   <b>gaveteiro sobre rodízios</b> que some embaixo dela.</p>
   <p style="margin-top:4mm">O orçamento saiu <b>peça a peça sobre a prancha da %s</b>,
   cota por cota — não por estimativa. Onde a prancha deixou medida em aberto, a
   folha seguinte diz exatamente qual, e o que adotamos.</p>
   <div class="itens">%s</div>
  </div>
 </div>
 <div class="foot"><span>%s</span><span>01 / 02</span></div>
</div>""" % (CLIENTE, AMBIENTE, ARQ, DATA, b64('quarto'), ARQ, linhas, RODAPE)

if ANCORA:
    eco = ANCORA - TOT
    BLOCO_TOTAL = """<div class="total ancora">
     <div class="linha"><div>
      <div class="eyebrow" style="color:#8E8A82">INVESTIMENTO DO PROJETO</div>
      <div class="de">%s</div></div>
      <div class="selo">−%.0f%%</div>
     </div>
     <div class="eyebrow" style="margin-top:4mm">CONDIÇÃO ESPECIAL DE FECHAMENTO</div>
     <div class="tot">%s</div>
     <div class="eco">%s de desconto sobre o investimento do projeto</div>
     <p>Os quatro itens acima, num só contrato e com uma só data. Esta condição
     vale para <b>fechamento dentro da validade desta proposta</b>, com a entrada
     na assinatura do contrato.</p>
    </div>""" % (brl(ANCORA), eco/ANCORA*100, brl(TOT), brl(eco))
else:
    BLOCO_TOTAL = """<div class="total">
     <div class="eyebrow" style="color:#8E8A82">INVESTIMENTO TOTAL</div>
     <div class="tot">%s</div>
     <p>Os quatro itens acima, num só contrato e com uma só data.</p>
    </div>""" % brl(TOT)

P2 = """<div class="page">
 <div class="pad2">
  <div class="eyebrow ln">O INVESTIMENTO</div>
  <div class="g3" style="margin-top:6mm">
   <div>
    <h2>Quatro peças,<br>um só contrato.</h2>
    <ul class="escopo">%s</ul>
    %s
    <div class="note" style="margin-top:6mm">
     <h4>O QUE ESTÁ INCLUSO</h4>
     <p>Projeto executivo de marcenaria, medição no local, material, usinagem,
     ferragens, o suporte oculto das prateleiras, o pé de metalon dourado, a fita e
     o perfil de LED, embalagem, transporte, montagem e instalação por equipe
     própria.</p>
    </div>
   </div>
   <div>
    <div class="eyebrow">MATERIAIS E FERRAGEM</div>
    <div class="cond" style="margin-top:5mm">
     <div class="b"><div class="rot">ESTRUTURA E RIPADO</div>
      <div class="v">MDF amadeirado · Carvalho Natural</div>
      <p>Guararapes, 18 mm, conforme a prancha.</p></div>
     <div class="b"><div class="rot">FRENTES DO GAVETEIRO</div>
      <div class="v">MDF Titânio Trama</div>
      <p>Duratex, 18 mm.</p></div>
     <div class="b"><div class="rot">CORREDIÇA</div>
      <div class="v">Telescópica Häfele</div>
      <p>Nas quatro gavetas: a da penteadeira e as três do gaveteiro. Alemã,
      com amortecimento e extração total.</p></div>
     <div class="b"><div class="rot">ILUMINAÇÃO</div>
      <div class="v">Fita de LED em perfil</div>
      <p>2,52 m oculta atrás do ripado. Fita, perfil e usinagem são nossos; fonte,
      driver e circuito são da elétrica.</p></div>
    </div>
    <div class="note" style="margin-top:5mm">
     <h4>MEDIDAS QUE A PRANCHA DEIXOU EM ABERTO</h4>
     <p>As <b>prateleiras</b> (adotadas 60 × 20), a <b>profundidade do gaveteiro</b>
     (adotada 45) e a <b>seção do pé de metalon</b>. As três fecham na medição no
     local, antes de qualquer corte.</p>
    </div>
   </div>
   <div>
    <div class="eyebrow">CONDIÇÕES</div>
    <div class="cond" style="margin-top:5mm">
     <div class="b"><div class="rot">PRAZO DE ENTREGA</div><div class="v">%s</div>
      <p>Contados da aprovação do detalhamento de execução. A medição no local
      entra antes e tem data própria.</p></div>
     <div class="b"><div class="rot">PAGAMENTO</div>
      <div class="v">30%% de entrada</div>
      <p><b>%s</b> na assinatura do contrato, e o restante em <b>até 5× no cartão,
      sem juros</b> — %s de %s.</p></div>
     <div class="b"><div class="rot">GARANTIA</div><div class="v">5 anos</div>
      <p>Sobre a marcenaria. <b>10 anos</b> sobre a ferragem Häfele; instalação e
      regulagem, 2 anos; metal, rodízio e LED, 1 ano.</p></div>
     <div class="b"><div class="rot">VALIDADE</div><div class="v">30 dias</div>
      <p>Depois disso, chapa e ferragem são reconferidas.</p></div>
    </div>
    <div class="fora">
     <div class="eyebrow" style="margin-bottom:8px">O QUE NÃO ESTÁ INCLUSO</div>
     <h3>Arandela e elétrica</h3><p>A luminária, o ponto, o circuito e o
     interruptor — e a fonte e o driver do LED. O painel sai com o furo e a
     passagem prontos.</p>
     <h3>Decoração</h3><p>Cama, cadeira, espelho da penteadeira, tapete e cortina.</p>
    </div>
   </div>
  </div>
  <div class="strip">%s</div>
  <div class="sign"><div>%s · CONTRATANTE</div>
   <div>Valvic Marcenaria · Vargas Decor LTDA</div></div>
 </div>
 <div class="foot"><span>%s</span><span>02 / 02</span></div>
</div>""" % (escopo, BLOCO_TOTAL, PRAZO, brl(ENTRADA), '5 parcelas', brl2(PARCELA),
             '<div style="background-image:url(\'%s\')"></div>' % b64('detalhes'),
             CLIENTE, RODAPE)

html = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
        '<title>Proposta Valvic · Sophia · Quarto</title><style>%s</style>'
        '</head><body>%s%s</body></html>') % (CSS, P1, P2)
with open(SAIDA, 'w', encoding='utf-8') as f:
    f.write(html)
print('%s · 2 páginas · %.1f MB' % (SAIDA, len(html)/1e6))
print('TOTAL %s   ·   entrada %s + 5 × %s' % (brl(TOT), brl(ENTRADA), brl2(PARCELA)))
if ANCORA:
    print('ÂNCORA %s  →  desconto de %s (%.1f%%)'
          % (brl(ANCORA), brl(ANCORA-TOT), (ANCORA-TOT)/ANCORA*100))
