# -*- coding: utf-8 -*-
"""Proposta da CASA RM — UMA folha A4 paisagem, HTML.

⭐ [Jonathan 14/12/2026] "pode gerar a proposta de uma pagina · pagamento de
   50% + 50% · entrega em 90 dias."

⭐⭐ UMA FOLHA NÃO É O CADERNO DA CASA, E NÃO DEVE FINGIR QUE É. O caderno da
   Karylen tem quinze folhas porque o projeto pede quinze; dois móveis cabem
   numa. O que se mantém é a PALETA, a TIPOGRAFIA e os blocos que sobrevivem
   ao corte — a faixa escura de identificação, o par de ambientes, a tabela
   de investimento e o bloco de condições com assinatura.
   Foi o mesmo caminho da proposta da Sophia, que saiu em duas folhas.

⛔ As imagens são DESENHO TÉCNICO, não render: as duas pranchas da Casa RM
   não têm 3D. Por isso as caixas vão com `contain` sobre creme — render
   cortado lê bem, elevação cortada perde cota e módulo.

⭐ [Jonathan 17/12/2026] "vamos tirar a lavanderia e acrescentar esse espelho ·
   custo de 1.950" — sai o retrofit da lavanderia, entra o espelho do hall
   (moldura preta, cantos arredondados) a R$ 1.950, valor dado por ele.
   O desenho que ele mandou tem cota: o espelho entra redesenhado em SVG, limpo.

Preços: sapateira em projetos/casa-rm/itens.py · espelho fixo, dado pelo Jonathan
  python3 build-proposta.py <dir-das-imagens> <saida.html>
"""
import base64, os, sys, importlib.util

AQUI   = os.path.dirname(os.path.abspath(__file__))
IMGDIR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, 'img')
SAIDA  = sys.argv[2] if len(sys.argv) > 2 else os.path.join(AQUI, 'proposta-casa-rm.html')

spec = importlib.util.spec_from_file_location('itens', os.path.join(AQUI, 'itens.py'))
orc  = importlib.util.module_from_spec(spec); sys.modules['itens'] = orc
spec.loader.exec_module(orc)

CLIENTE = 'Casa RM'
DATA    = 'Dezembro de 2026'
PRAZO   = '90 dias corridos'
# ⭐ [Jonathan 14/12] "pagamento de 50% + 50%". A segunda metade vence com o
#   móvel instalado — é o que torna o 50/50 defensável dos dois lados.
PARCELAS = [('Na assinatura do contrato', '50%'),
            ('Na entrega, com o móvel instalado e vistoriado', '50%')]

K_HALL = 'Sapateira suspensa do hall'
PV     = dict(orc.PV)
PV.pop('Troca das frentes e dos gavetões')          # a lavanderia saiu [17/12]
K_ESP  = 'Espelho do hall'
PV[K_ESP] = 1950.0                                  # [Jonathan 17/12] valor fixo
# ⛔ A sapateira fica no preço aprovado em 14/12. O motor_mc.py deste branch ainda
#   usa embalagem de 2% (o certo é 3%, fixado em 19/11) e a recalcularia a R$ 6.310.
PV[K_HALL] = 6370.0
TOTAL  = sum(PV.values())

brl = lambda v: 'R$ ' + format(int(round(v)), ',d').replace(',', '.')


ESPELHO_SVG = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 330 120">'
  '<defs><linearGradient id="g" x1="0" x2="1">'
  '<stop offset="0" stop-color="#c9c9c7"/><stop offset=".28" stop-color="#f2f2f0"/>'
  '<stop offset=".45" stop-color="#b9b9b6"/><stop offset=".7" stop-color="#ebebe9"/>'
  '<stop offset="1" stop-color="#bdbdba"/></linearGradient></defs>'
  '<rect x="85" y="113" width="160" height="7" fill="#5a4636"/>'
  '<rect x="131" y="4" width="68" height="92" rx="13" fill="url(#g)" '
  'stroke="#1c1916" stroke-width="2.2"/></svg>')


def b64(nome):
    if nome == 'espelho':
        return 'data:image/svg+xml;base64,' + base64.b64encode(ESPELHO_SVG.encode()).decode()
    with open(os.path.join(IMGDIR, nome + '.jpg'), 'rb') as f:
        return 'data:image/jpeg;base64,' + base64.b64encode(f.read()).decode()


AMBIENTES = [
    ('01', 'Sapateira', 'HALL · SAPATEIRA SUSPENSA', 'hall', PV[K_HALL],
     'Móvel novo, suspenso, com <b>portas básculas</b> de frisos '
     'verticais e puxador cava. <b>Cantos arredondados</b> nas duas '
     'extremidades e tampo em cor contrastante.',
     'MDF GUARARAPES ERVA MATE · TAMPO EM MDF DURATEX NOGUEIRA CAIENA · '
     'PUXADOR CAVA USINADO'),
    ('02', 'Espelho', 'HALL · ESPELHO COM MOLDURA', 'espelho', PV[K_ESP],
     'Espelho com <b>moldura preta fina</b> e <b>cantos arredondados</b>, '
     'completando a composição do hall junto com a sapateira.',
     'ESPELHO PRATA · MOLDURA PRETA · CANTOS ARREDONDADOS'),
]

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
:root{--dark:#241F1B;--gold:#9C7A3C;--goldlt:#C6A567;--cream:#F5EEDF;
      --soft:#FAF7F1;--ink:#1C1916;--muted:#565351;--line:#E4E0D8}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:Arial,Helvetica,sans-serif;color:var(--ink);background:#555}
@page{size:297mm 210mm;margin:0}
.page{width:297mm;height:210mm;position:relative;overflow:hidden;background:#fff}
h1{font-family:Georgia,'Times New Roman',serif;font-weight:400;letter-spacing:-.01em}
h2{font-family:Georgia,'Times New Roman',serif;font-weight:400}
p{line-height:1.6;color:var(--muted)}
.eyebrow{font-size:7.5px;letter-spacing:.24em;text-transform:uppercase;
         color:var(--gold);font-weight:700}

/* faixa escura de identificação */
.top{background:var(--dark);color:#EDE7DC;padding:9mm 16mm 8mm;display:flex;
     justify-content:space-between;align-items:flex-end}
.top .brand{font-size:8px;letter-spacing:.3em;color:var(--goldlt);font-weight:700}
.top h1{font-size:26px;color:#fff;margin-top:5px}
.top .sub{font-size:9px;color:#B9B2A6;margin-top:6px;line-height:1.5}
.top .meta{display:flex;gap:11mm;text-align:right}
.top .meta .k{font-size:7px;letter-spacing:.2em;color:#8E887C;font-weight:700}
.top .meta .v{font-size:11px;color:#fff;margin-top:4px}

.body{position:absolute;left:16mm;right:16mm;top:42mm;bottom:9mm}

/* os dois ambientes */
.duo{display:grid;grid-template-columns:1fr 1fr;gap:9mm}
.amb{border-top:1px solid var(--dark);padding-top:5mm}
.amb .hd{display:flex;justify-content:space-between;align-items:baseline}
.amb .num{font-family:Georgia,serif;font-size:15px;color:var(--goldlt)}
.amb h2{font-size:17px;margin-top:2px}
.amb .val{font-family:Georgia,serif;font-size:17px;color:var(--ink)}
.ph{height:47mm;margin-top:4mm;background-size:contain;background-repeat:no-repeat;
    background-position:center;background-color:var(--soft);border:1px solid var(--line)}
.amb .lbl{font-size:6.6px;letter-spacing:.18em;color:#9A968E;margin-top:3mm;
          font-weight:700}
.amb p{font-size:8.6px;margin-top:3.5mm}
.amb .mat{font-size:6.2px;letter-spacing:.13em;color:#A8A49C;line-height:1.6;
          margin-top:4mm;border-top:1px solid var(--line);padding-top:3mm}

/* a faixa de fechamento */
.fim{position:absolute;left:0;right:0;bottom:0;display:grid;
     grid-template-columns:1fr 1fr 1fr;gap:9mm}
.fim .col{border-top:1px solid var(--dark);padding-top:5mm}
.fim .bx{background:var(--cream);padding:5mm 6mm;margin-top:4mm}
.tot{font-family:Georgia,serif;font-size:31px;line-height:1;margin-top:3mm}
.pay{width:100%;border-collapse:collapse;margin-top:4mm}
.pay td{font-size:8.4px;padding:5px 0;border-bottom:1px solid var(--line);
        color:var(--muted)}
.pay td.r{text-align:right;font-weight:700;color:var(--ink);font-size:9.5px}
.fim p{font-size:8.2px;margin-top:3mm}
.fim .k{font-size:9.5px;font-weight:700;color:var(--ink);margin-top:4mm}
.sign{display:flex;gap:10mm;margin-top:7mm}
.sign div{flex:1;border-top:1px solid var(--ink);padding-top:4px;font-size:7.4px;
          letter-spacing:.16em;color:#8E8A82}
.foot{position:absolute;left:16mm;right:16mm;bottom:3mm;display:flex;
      justify-content:space-between;font-size:6.6px;letter-spacing:.2em;color:#B5B1A9}
"""

ambs = ''.join("""<div class="amb">
 <div class="hd"><div><div class="num">%s</div><h2>%s</h2></div>
  <div class="val">%s</div></div>
 <div class="ph" style="background-image:url('%s')"></div>
 <div class="lbl">%s</div>
 <p>%s</p>
 <div class="mat">%s</div>
</div>""" % (n, nome, brl(v), b64(img), lbl, txt, mat)
    for n, nome, lbl, img, v, txt, mat in AMBIENTES)

pay = ''.join('<tr><td>%s</td><td class="r">%s</td></tr>' % (q, p)
              for q, p in PARCELAS)

html = """<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<title>Proposta Valvic · Casa RM</title><style>%s</style></head><body>
<div class="page">
 <div class="top">
  <div>
   <div class="brand">VALVIC MARCENARIA</div>
   <h1>%s</h1>
   <div class="sub">O hall — do detalhamento ao dia da instalação.</div>
  </div>
  <div class="meta">
   <div><div class="k">PRAZO</div><div class="v">%s</div></div>
   <div><div class="k">DATA</div><div class="v">%s</div></div>
   <div><div class="k">INVESTIMENTO</div><div class="v">%s</div></div>
  </div>
 </div>

 <div class="body">
  <div class="duo">%s</div>

  <div class="fim">
   <div class="col">
    <div class="eyebrow">O INVESTIMENTO</div>
    <div class="tot">%s</div>
    <table class="pay">%s</table>
    <p>Preço válido por <b>30 dias</b>. Material e ferragem importada
    reajustam com câmbio.</p>
   </div>

   <div class="col">
    <div class="eyebrow">PRAZO E GARANTIA</div>
    <div class="k">%s</div>
    <p>Contados da aprovação do detalhamento, não da assinatura. A
    <b>medição no local</b> entra antes e tem data própria.</p>
    <div class="k">5 anos de garantia</div>
    <p>Sobre a marcenaria: estrutura, colagem, fita e usinagem. Instalação e
    regulagem, 2 anos. A ferragem segue a garantia do fabricante, e a
    interlocução é nossa.</p>
   </div>

   <div class="col">
    <div class="eyebrow">O QUE NÃO ESTÁ NESTA PROPOSTA</div>
    <p><b>Obra civil e elétrica</b>, inclusive o ponto de luz do hall.
    <b>Frete</b>, a confirmar pelo número de viagens.</p>
    <p><b>A ART de execução</b> conforme a NBR 16280, que o detalhamento
    exige, é contratada à parte.</p>
    <div class="sign"><div>%s</div><div>Valvic · Vargas Decor LTDA</div></div>
   </div>
  </div>
 </div>
 <div class="foot"><span>VALVIC MARCENARIA · VARGAS DECOR LTDA</span>
  <span>PROPOSTA · %s · %s</span></div>
</div>
</body></html>""" % (CSS, CLIENTE, PRAZO, DATA, brl(TOTAL), ambs,
                     brl(TOTAL), pay, PRAZO, CLIENTE, CLIENTE.upper(), DATA.upper())

with open(SAIDA, 'w', encoding='utf-8') as f:
    f.write(html)
print('%s · %.1f MB' % (SAIDA, len(html)/1e6))
print('SAPATEIRA %s · ESPELHO %s · TOTAL %s'
      % (brl(PV[K_HALL]), brl(PV[K_ESP]), brl(TOTAL)))
