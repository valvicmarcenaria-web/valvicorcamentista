# -*- coding: utf-8 -*-
"""Proposta das TRÊS PRATELEIRAS DE 3,60 m — UMA folha A4 paisagem.

⭐ [Jonathan 15/12/2026] "considere a venda em 7.900 · gere a proposta com uma
   pagina · 60 dias de entrega · 50% + 50% na entrega · validade 7 dias."

⛔⛔ O PREÇO É DECISÃO DO JONATHAN E ESTÁ ABAIXO DO PISO DA CASA.
   O levantamento fecha em R$ 11.450 com MC de 40%. A R$ 7.900:

     LED com perfil ✅ ADOTADO ............. MC 19,9%   margem R$ 1.568
     LED só na cava (oferecido, recusado) .. MC 28,3%   margem R$ 2.236

   O piso da casa é 35%, que pediria R$ 10.299. Está registrado aqui porque
   preço fechado não se mexe — o que muda é a MC lida, e ela precisa estar
   escrita em algum lugar.

⭐ [Jonathan 15/12/2026] "Manter o perfil." Ofereci a troca para a cava seca,
   que recuperaria 8,4 pontos de MC sem tocar no preço; ele optou pelo perfil
   de alumínio, que é o que entrega luz difusa sem ponto aparente num vão de
   3,60 m. A folha promete perfil e o preço o cobre. LEITURA FINAL:
   R$ 7.900 · custo direto R$ 5.137 · MC 19,9% · margem R$ 1.568.

Mesma estrutura de uma folha da proposta da Casa RM: paleta e tipografia da
casa, faixa escura de identificação, o item, o investimento e as condições.

  python3 build-proposta.py <saida.html>
"""
import base64, os, sys, importlib.util

AQUI  = os.path.dirname(os.path.abspath(__file__))
SAIDA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    AQUI, 'proposta-prateleiras.html')

sys.argv = [sys.argv[0]]
spec = importlib.util.spec_from_file_location('itens', os.path.join(AQUI, 'itens.py'))
orc  = importlib.util.module_from_spec(spec); sys.modules['itens'] = orc
spec.loader.exec_module(orc)

TOTAL   = 7900.00
PRAZO   = '60 dias corridos'
VALID   = '7 dias corridos'
brl = lambda v: 'R$ ' + f'{v:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
PARCELAS = [('Na assinatura do contrato', '50%', TOTAL*0.5),
            ('Na entrega, com as peças instaladas', '50%', TOTAL*0.5)]


def b64(nome):
    with open(os.path.join(AQUI, 'img', nome + '.jpg'), 'rb') as f:
        return 'data:image/jpeg;base64,' + base64.b64encode(f.read()).decode()


CSS = """
*{margin:0;padding:0;box-sizing:border-box}
:root{--dark:#241F1B;--gold:#9C7A3C;--goldlt:#C6A567;--cream:#F5EEDF;
      --soft:#FAF7F1;--ink:#1C1916;--muted:#565351;--line:#E4E0D8}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:Arial,Helvetica,sans-serif;color:var(--ink);background:#555}
@page{size:297mm 210mm;margin:0}
.page{width:297mm;height:210mm;position:relative;overflow:hidden;background:#fff}
h1,h2,.ser{font-family:Georgia,'Times New Roman',serif;font-weight:400;
           letter-spacing:-.01em}
p{line-height:1.6;color:var(--muted)}
.eyebrow{font-size:7.5px;letter-spacing:.24em;text-transform:uppercase;
         color:var(--gold);font-weight:700}
.top{background:var(--dark);color:#EDE7DC;padding:9mm 16mm 8mm;display:flex;
     justify-content:space-between;align-items:flex-end}
.top .brand{font-size:8px;letter-spacing:.3em;color:var(--goldlt);font-weight:700}
.top h1{font-size:25px;color:#fff;margin-top:5px}
.top .sub{font-size:9px;color:#B9B2A6;margin-top:6px}
.top .meta{display:flex;gap:11mm;text-align:right}
.top .meta .k{font-size:7px;letter-spacing:.2em;color:#8E887C;font-weight:700}
.top .meta .v{font-size:11px;color:#fff;margin-top:4px}
.body{position:absolute;left:16mm;right:16mm;top:42mm;bottom:9mm}
.g{display:grid;grid-template-columns:1fr 86mm;gap:11mm}
.ph{background:var(--soft);border:1px solid var(--line);height:52mm;
    background-size:contain;background-repeat:no-repeat;background-position:center}
.lbl{font-size:6.6px;letter-spacing:.18em;color:#9A968E;margin-top:3mm;font-weight:700}
.esc{border-top:1px solid var(--dark);padding-top:4mm;margin-top:6mm}
.esc h2{font-size:17px}
.esc p{font-size:8.8px;margin-top:3mm}
.lin{display:grid;grid-template-columns:repeat(3,1fr);gap:7mm;margin-top:6mm}
.lin .k{font-size:6.8px;letter-spacing:.18em;color:var(--gold);font-weight:700}
.lin .v{font-family:Georgia,serif;font-size:13px;margin-top:2mm}
.lin p{font-size:7.8px;margin-top:2mm}
.box{background:var(--dark);color:#EDE7DC;padding:8mm 9mm;border-radius:3mm}
.box .tot{font-family:Georgia,serif;font-size:33px;color:#fff;line-height:1;
          margin-top:3mm}
.box table{width:100%;border-collapse:collapse;margin-top:6mm;
           border-top:1px solid #4A423A}
.box td{font-size:8.6px;padding:3.5mm 0;border-bottom:1px solid #3A332C}
.box td.p{text-align:right;color:var(--goldlt);width:13mm}
.box td.v{text-align:right;color:var(--goldlt);font-weight:700;width:26mm}
.box .obs{font-size:7.2px;color:#9A9286;margin-top:3mm;line-height:1.6}
.fora{border-top:1px solid var(--dark);padding-top:4mm;margin-top:6mm}
.fora p{font-size:7.8px;margin-top:3mm}
.sign{display:flex;gap:9mm;margin-top:7mm}
.sign div{flex:1;border-top:1px solid var(--ink);padding-top:4px;font-size:7.2px;
          letter-spacing:.15em;color:#8E8A82}
.foot{position:absolute;left:16mm;right:16mm;bottom:3mm;display:flex;
      justify-content:space-between;font-size:6.6px;letter-spacing:.2em;color:#B5B1A9}
"""

pay = ''.join('<tr><td>%s</td><td class="p">%s</td><td class="v">%s</td></tr>'
              % (q, p, brl(v)) for q, p, v in PARCELAS)

html = """<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<title>Proposta Valvic · Prateleiras</title><style>%s</style></head><body>
<div class="page">
 <div class="top">
  <div><div class="brand">VALVIC MARCENARIA</div>
   <h1>Três prateleiras de 3,60 m, com luz</h1>
   <div class="sub">Do desenho à instalação, com a luz testada antes de sair
   da fábrica.</div></div>
  <div class="meta">
   <div><div class="k">PRAZO</div><div class="v">%s</div></div>
   <div><div class="k">VALIDADE</div><div class="v">%s</div></div>
   <div><div class="k">INVESTIMENTO</div><div class="v">%s</div></div>
  </div>
 </div>

 <div class="body">
  <div class="g">
   <div>
    <div class="ph" style="background-image:url('%s')"></div>
    <div class="lbl">O CONJUNTO · 3,60 DE LARGURA POR 79 DE ALTURA</div>

    <div class="esc">
     <div class="eyebrow">O QUE ESTÁ CONTRATADO</div>
     <h2>Três prateleiras iguais, sobre três montantes.</h2>
     <p>Cada prateleira com <b>3,60 m de comprimento, 30 cm de largura e 5 cm
     de espessura</b>, executada em caixa — não é chapa aparente: a peça é
     montada para que os 5 cm sejam maciços à vista e leves no apoio. Os três
     montantes verticais sustentam o conjunto nas posições do desenho.</p>
     <p><b>A fita de LED corre por baixo de cada prateleira</b>, embutida em
     cava usinada com perfil de alumínio. São <b>10,8 metros de luz</b> ao
     todo, com fonte, testados aqui antes de a peça ser embalada.</p>
    </div>

    <div class="lin">
     <div><div class="k">A EMENDA</div>
      <div class="v">Atrás do montante</div>
      <p>A peça de 3,60 m não sai de uma chapa só. A emenda fica escondida
      atrás do montante central — e não no meio do vão, onde a luz rasante a
      denunciaria.</p></div>
     <div><div class="k">A LUZ</div>
      <div class="v">Em perfil de alumínio</div>
      <p>A fita vai dentro do perfil, não solta no rasgo: a luz sai difusa,
      sem ponto aparente quando se olha de baixo, e não acumula poeira.</p></div>
     <div><div class="k">GARANTIA</div>
      <div class="v">5 anos</div>
      <p>Sobre a marcenaria. Instalação e regulagem, 2 anos. A fita e a fonte
      seguem a garantia do fabricante, e a interlocução é nossa.</p></div>
    </div>
   </div>

   <div>
    <div class="box">
     <div class="eyebrow">O CONJUNTO COMPLETO</div>
     <div class="tot">%s</div>
     <table>%s</table>
     <div class="obs">Por transferência ou PIX. A segunda metade vence com as
     peças instaladas e a luz ligada.</div>
    </div>

    <div class="fora">
     <div class="eyebrow">O QUE NÃO ESTÁ NESTA PROPOSTA</div>
     <p><b>O ponto de energia e o interruptor</b> da iluminação — a fita, o
     perfil, a fonte e a usinagem são nossos; o circuito é da elétrica.</p>
     <p><b>Alvenaria, pintura e reforço de parede.</b> A fixação é dimensionada
     na medição técnica; se a parede exigir reforço estrutural, ele é
     contratado à parte.</p>
     <p><b>Frete</b>, a confirmar pelo número de viagens.</p>
    </div>

    <div class="esc" style="margin-top:6mm">
     <div class="eyebrow">ANTES DE PRODUZIR</div>
     <p>A <b>medição técnica no local</b> entra antes do corte e tem data
     própria. O prazo de %s conta a partir dela.</p>
    </div>

    <div class="sign"><div>Cliente</div>
     <div>Valvic · Vargas Decor LTDA</div></div>
   </div>
  </div>
 </div>
 <div class="foot"><span>VALVIC MARCENARIA · VARGAS DECOR LTDA</span>
  <span>PROPOSTA · TRÊS PRATELEIRAS COM LED · DEZEMBRO DE 2026</span></div>
</div>
</body></html>""" % (CSS, PRAZO, VALID, brl(TOTAL), b64('desenho'),
                     brl(TOTAL), pay, PRAZO)

with open(SAIDA, 'w', encoding='utf-8') as f:
    f.write(html)

mc = orc.M.mc(TOTAL, orc.C['CD'], 0, False, False)
print('%s · %.2f MB' % (SAIDA, len(html)/1e6))
print('PREÇO %s · custo direto R$ %.0f · MC %.1f%%  (piso da casa: %.0f%%)'
      % (brl(TOTAL), orc.C['CD'], mc*100, orc.M.MC_PISO*100))
