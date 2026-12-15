# -*- coding: utf-8 -*-
"""Proposta de WILLIAM E LAYANA — 3 folhas A4 paisagem, HTML.

⭐⭐ ESTA PROPOSTA NÃO NASCEU AQUI. Ela foi feita em outra conversa e chegou
   como PDF em 15/12/2026, quando o Jonathan pediu para acrescentar 10% de RT.
   O build foi RECONSTRUÍDO a partir do PDF — texto, layout e paleta —, para
   que o reajuste saísse no mesmo documento em vez de num aviso solto.
   ⚠ Reconstrução: se o arquivo original aparecer, ele manda.

⭐ [Jonathan 15/12/2026] "preciso acrescentar 10% de Rt no valor".
   Ver `projetos/2026-william-layana.md` para as três contas possíveis.
   Adotado o REPASSE, que é a política da casa para encargo que entra depois:
   o acréscimo segura a margem em REAIS, não em percentual.

     R$ 15.758,00  ->  R$ 17.580,00   (+11,6%)

Preço, prazo e texto: do PDF original. Só os valores mudaram.
  python3 build-proposta.py <saida.html>
"""
import sys, os

SAIDA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), 'proposta-william-layana.html')

# ── o reajuste ──────────────────────────────────────────────────────────────
TOTAL   = 17580.00          # era 15.758,00
ENTRADA, SALDO, NPARC = 0.40, 0.60, 5
brl = lambda v: 'R$ ' + f'{v:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
V_ENT, V_SAL = TOTAL*ENTRADA, TOTAL*SALDO
V_PARC = V_SAL/NPARC

ETAPAS = [
    ('01', 'Medição técnica', 'Nossa equipe mede a obra pronta para receber a '
     'marcenaria, parede por parede.'),
    ('02', 'Projeto executivo', 'Detalhamos cada peça — estrutura, fixação, '
     'recortes e luz — sobre o projeto de interiores.'),
    ('03', 'Aprovação', 'Vocês e a designer aprovam o executivo antes de '
     'qualquer corte.'),
    ('04', 'Produção na fábrica', 'Corte, usinagem e fita de borda em máquinas '
     'industriais, na nossa fábrica.'),
    ('05', 'Montagem e conferência', 'Cada painel é recortado, conferido e '
     'testado com a luz aqui antes de ser embalado.'),
    ('06', 'Instalação e entrega', 'Equipe própria instala, regula e entrega '
     'com o termo de garantia assinado.'),
]

ITENS = [
    ('L01', 'QUARTO LUÍSA', 'O tampo novo',
     'Tampo em MDF Quartzo assentado sobre o móvel existente, que permanece: a '
     'peça ganha a superfície nova sem ser trocada.', 'QUARTZO'),
    ('L02', 'QUARTO LUÍSA', 'O painel da TV',
     'Painel em Sal Rosa de contorno curvo, com a base em ondas e a luz indireta '
     'em volta, sobre o painel em Quartzo que desce até o piso. A passagem dos '
     'cabos da TV fica escondida.', 'SAL ROSA ARAUCO · QUARTZO · LED 3000K'),
    ('M01', 'QUARTO MARIA GABRIELA', 'O painel da cama',
     'Painel em Sal Rosa em L que emoldura o papel de parede, com o canto '
     'arredondado, a luz indireta na borda e os frisos alinhados às emendas. Já '
     'sai com o ponto da arandela.', 'SAL ROSA ARAUCO · LED 3000K'),
    ('M02', 'QUARTO MARIA GABRIELA', 'O cortineiro',
     'Em Sal Rosa, com a frente recortada em ondas, no mesmo desenho das '
     'prateleiras.', 'SAL ROSA ARAUCO'),
    ('M03', 'QUARTO MARIA GABRIELA', 'O painel com prateleiras',
     'Painel em Sal Rosa ao lado da porta, com a luz indireta no topo e as '
     'prateleiras de frente em ondas, fixadas sem suporte aparente.',
     'SAL ROSA ARAUCO · LED 3000K'),
]

DEFIN = [
    ('Iluminação', 'LED indireto 3000K com fonte, escondido atrás dos painéis.'),
    ('Curvas e ondas', 'Recortadas na máquina, com a borda acabada na cor.'),
    ('Frisos', 'Alinhados às emendas das chapas, como pede o projeto.'),
    ('Tampo', 'Sobre o móvel existente, que permanece como está.'),
    ('Fixação', 'Painéis afastados da parede, para a luz sair pelo contorno.'),
    ('Fora do escopo', 'A cabeceira estofada do quarto da Luísa.'),
]

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
:root{--dark:#241F1B;--gold:#9C7A3C;--goldlt:#C6A567;--cream:#F5EEDF;
      --soft:#FAF7F1;--ink:#1C1916;--muted:#565351;--line:#E4E0D8}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:Arial,Helvetica,sans-serif;color:var(--ink);background:#555}
@page{size:297mm 210mm;margin:0}
.page{width:297mm;height:210mm;position:relative;overflow:hidden;
      background:var(--soft);page-break-after:always;break-after:page}
.page:last-child{page-break-after:auto}
h1,h2,.ser{font-family:Georgia,'Times New Roman',serif;font-weight:400;
           letter-spacing:-.01em}
p{line-height:1.62;color:var(--muted)}
.eyebrow{font-size:7.5px;letter-spacing:.26em;text-transform:uppercase;
         color:var(--gold);font-weight:700}
.foot{position:absolute;left:16mm;right:16mm;bottom:9mm;display:flex;
      justify-content:space-between;font-size:7px;letter-spacing:.22em;
      color:#A8A49C}

/* ── folha 1 ─────────────────────────────────────────────── */
.capa{display:flex;height:100%}
.capa .esq{width:29%;background:var(--dark);color:#EDE7DC;padding:15mm 13mm 13mm;
           display:flex;flex-direction:column}
.capa .brand{font-size:7.5px;letter-spacing:.3em;color:var(--goldlt);font-weight:700}
.capa h1{font-size:34px;color:#fff;margin-top:14mm;line-height:1.14}
.capa .sub{font-size:9.5px;color:#C2BAAD;margin-top:7mm;line-height:1.6}
.capa .txt{font-size:8.6px;color:#A09889;margin-top:8mm;line-height:1.65}
.capa .meta{margin-top:auto;display:grid;grid-template-columns:1fr 1fr;gap:7mm 5mm}
.capa .meta .k{font-size:6.6px;letter-spacing:.2em;color:#7C7568;font-weight:700}
.capa .meta .v{font-size:9px;color:#EDE7DC;margin-top:4px}
.capa .dir{flex:1;padding:15mm 16mm 13mm}
.capa .dir h2{font-size:25px;margin-top:7mm;line-height:1.2}
.capa .dir .lead{font-size:9px;color:var(--muted);margin-top:6mm;max-width:150mm}
.etapas{display:grid;grid-template-columns:1fr 1fr;gap:7mm 11mm;margin-top:11mm}
.etapas .e{display:flex;gap:6mm;border-top:1px solid var(--line);padding-top:4mm}
.etapas .n{font-family:Georgia,serif;font-size:15px;color:var(--goldlt);flex:none}
.etapas h3{font-size:10px;font-weight:700}
.etapas p{font-size:8px;margin-top:3px}
.capa .idx{position:absolute;left:0;right:16mm;bottom:9mm;display:flex;gap:11mm;
           justify-content:flex-start;padding-left:calc(29% + 16mm);
           font-size:7px;letter-spacing:.14em;color:#A8A49C}

/* ── folha 2 ─────────────────────────────────────────────── */
.pad{position:absolute;left:16mm;right:16mm;top:14mm;bottom:16mm}
.g2{display:grid;grid-template-columns:1fr 62mm;gap:12mm;margin-top:7mm}
.cards{display:grid;grid-template-columns:1fr 1fr 1fr;gap:6mm 7mm}
.cd{border-top:1px solid var(--dark);padding-top:4mm}
.cd .cod{font-family:Georgia,serif;font-size:13px;color:var(--goldlt)}
.cd .amb{font-size:6.4px;letter-spacing:.2em;color:var(--gold);font-weight:700;
         margin-top:3px}
.cd h3{font-family:Georgia,serif;font-size:13.5px;font-weight:400;margin-top:3px}
.cd p{font-size:7.8px;margin-top:3mm}
.cd .mat{font-size:6px;letter-spacing:.14em;color:#A8A49C;margin-top:3mm;
         line-height:1.6}
.lado{background:var(--cream);padding:7mm 7mm 6mm}
.lado h3{font-family:Georgia,serif;font-size:14px;font-weight:400;margin-top:4mm}
.lado p{font-size:7.8px;margin-top:3mm}
.selo{margin-top:7mm;border-top:1px solid #D9D0BE;padding-top:5mm;display:flex;
      gap:5mm;align-items:center}
.selo .n{font-family:Georgia,serif;font-size:26px;color:var(--gold);line-height:1}
.selo .n span{display:block;font-family:Arial;font-size:5.6px;letter-spacing:.2em;
              color:var(--gold);margin-top:2px}
.selo .t{font-size:7.6px;color:var(--muted);line-height:1.55}
.defs{border:1px solid var(--line);padding:6mm 7mm;margin-top:7mm}
.defs .gr{display:grid;grid-template-columns:repeat(2,1fr);gap:3mm 11mm;margin-top:4mm}
.defs .r{display:flex;gap:6mm;font-size:7.6px;border-bottom:1px solid var(--line);
         padding-bottom:3mm}
.defs .r b{width:26mm;flex:none;color:var(--ink)}
.defs .r span{color:var(--muted);line-height:1.5}

/* ── folha 3 ─────────────────────────────────────────────── */
.g3{display:grid;grid-template-columns:1fr 112mm;gap:13mm;margin-top:7mm}
.lst .li{border-bottom:1px solid var(--line);padding:4mm 0}
.lst .li .c{font-size:7.4px;letter-spacing:.2em;color:var(--goldlt);font-weight:700}
.lst .li h3{font-family:Georgia,serif;font-size:14px;font-weight:400;margin-top:2px}
.lst .li .a{font-size:6.4px;letter-spacing:.2em;color:#A8A49C;margin-top:3px}
.box{background:var(--dark);color:#EDE7DC;padding:9mm 10mm;border-radius:3mm}
.box .tot{font-family:Georgia,serif;font-size:38px;color:#fff;line-height:1;
          margin-top:4mm}
.box table{width:100%;border-collapse:collapse;margin-top:7mm;
           border-top:1px solid #4A423A}
.box td{font-size:9px;padding:4mm 0;border-bottom:1px solid #3A332C}
.box td.p{text-align:right;color:var(--goldlt);width:16mm}
.box td.v{text-align:right;color:var(--goldlt);font-weight:700;width:28mm}
.box .obs{font-size:7.4px;color:#9A9286;margin-top:4mm;line-height:1.6}
.cnd{display:grid;grid-template-columns:1fr 1fr;gap:6mm 10mm;margin-top:7mm}
.cnd .k{font-size:9px;font-weight:400;font-family:Georgia,serif;font-size:14px;
        margin-top:2mm}
.cnd p{font-size:7.6px;margin-top:2mm}
.fora{border-top:1px solid var(--dark);padding-top:4mm;margin-top:7mm}
.fora p{font-size:7.8px;margin-top:3mm}
.sign{display:flex;gap:12mm;margin-top:9mm}
.sign div{flex:1;border-top:1px solid var(--ink);padding-top:4px;font-size:7.4px;
          letter-spacing:.14em;color:#8E8A82}
"""

etapas = ''.join('<div class="e"><div class="n">%s</div><div><h3>%s</h3>'
                 '<p>%s</p></div></div>' % e for e in ETAPAS)

cards = ''.join("""<div class="cd"><div class="cod">%s</div>
 <div class="amb">%s</div><h3>%s</h3><p>%s</p><div class="mat">%s</div></div>"""
                % c for c in ITENS)

defs = ''.join('<div class="r"><b>%s</b><span>%s</span></div>' % d for d in DEFIN)

lst = ''.join('<div class="li"><div class="c">%s</div><h3>%s</h3>'
              '<div class="a">%s</div></div>' % (c, nome, amb)
              for c, amb, nome, _, _ in ITENS)

P1 = """<div class="page"><div class="capa">
 <div class="esq">
  <div class="brand">VALVIC MARCENARIA</div>
  <h1>William<br>e Layana</h1>
  <div class="sub">A marcenaria do quarto da Luísa e do quarto da Maria
  Gabriela.</div>
  <div class="txt">Painéis em Sal Rosa de contornos curvos e luz indireta, o
  cortineiro e as prateleiras em ondas, e o tampo novo em Quartzo, no projeto da
  <b style="color:#D8D0C2">Vanessa Azevedo</b>. Uma só empresa responde por tudo
  o que está nestas folhas, da medição à instalação.</div>
  <div class="meta">
   <div><div class="k">PROJETO</div><div class="v">Vanessa Azevedo</div></div>
   <div><div class="k">OBRA</div><div class="v">Lagoa dos Ingleses</div></div>
   <div><div class="k">ACABAMENTO</div><div class="v">Sal Rosa · Quartzo</div></div>
   <div><div class="k">DATA</div><div class="v">Dezembro de 2026</div></div>
  </div>
 </div>
 <div class="dir">
  <div class="eyebrow">COMO TRABALHAMOS</div>
  <h2>Do projeto à casa pronta,<br>um só responsável.</h2>
  <p class="lead">Fábrica e equipe próprias. Nenhuma etapa muda de dono — e é por
  isso que podemos responder pela marcenaria por dez anos.</p>
  <div class="etapas">%s</div>
 </div>
 <div class="idx"><span>02 · Os itens contemplados, a luz e a garantia</span>
  <span>03 · Investimento, prazo e pagamento</span></div>
</div></div>""" % etapas

P2 = """<div class="page"><div class="pad">
 <div class="eyebrow">OS ITENS CONTEMPLADOS</div>
 <h1 style="font-size:27px;margin-top:5mm">Dois quartos, em Sal Rosa e luz.</h1>
 <div class="g2">
  <div class="cards">%s</div>
  <div class="lado">
   <div class="eyebrow">A LUZ E O ACABAMENTO</div>
   <h3>A luz que desenha o contorno das peças.</h3>
   <p>A fita de LED fica <b>escondida atrás dos painéis</b>, que ficam afastados
   da parede: a luz sai pela borda e desenha as curvas, sem ponto de luz
   aparente. Luz quente, de <b>3000K</b>, para quarto de criança.</p>
   <p>O Sal Rosa e o Quartzo são <b>MDF com acabamento de fábrica</b>: cor
   uniforme, resistentes ao uso e fáceis de limpar. As bordas recebem fita na
   mesma cor.</p>
   <div class="selo">
    <div class="n">10<span>ANOS</span></div>
    <div class="t"><b>Garantia Valvic.</b> Dez anos sobre a marcenaria.
    Instalação e regulagem, dois anos. Termo assinado na entrega.</div>
   </div>
  </div>
 </div>
 <div class="defs">
  <div class="eyebrow">DEFINIÇÕES CONSIDERADAS NESTA PROPOSTA</div>
  <p style="font-size:7.6px;margin-top:2mm">Pontos combinados na leitura do
  projeto; todos estão nos valores.</p>
  <div class="gr">%s</div>
 </div>
</div>
<div class="foot"><span>VALVIC · WILLIAM E LAYANA</span><span>02 / 03</span></div>
</div>""" % (cards, defs)

P3 = """<div class="page"><div class="pad">
 <div class="eyebrow">INVESTIMENTO E CONDIÇÕES</div>
 <h1 style="font-size:27px;margin-top:5mm">Os dois quartos.</h1>
 <div class="g3">
  <div>
   <div class="eyebrow" style="color:#A8A49C">ITENS CONTEMPLADOS</div>
   <div class="lst" style="margin-top:3mm">%s</div>
   <div class="fora">
    <div class="eyebrow">NÃO ESTÃO NESTA PROPOSTA</div>
    <p>A cabeceira estofada do quarto da Luísa, o papel de parede, as cortinas,
    as arandelas, a cama, a cômoda e os móveis existentes, os pontos elétricos,
    a pintura e qualquer item não descrito na página 2.</p>
   </div>
  </div>
  <div>
   <div class="box">
    <div class="eyebrow">O PROJETO COMPLETO</div>
    <div class="tot">%s</div>
    <table>
     <tr><td>Entrada, na assinatura do contrato</td>
         <td class="p">40%%</td><td class="v">%s</td></tr>
     <tr><td>Saldo, em até 5 vezes sem juros no cartão</td>
         <td class="p">60%%</td><td class="v">%s</td></tr>
    </table>
    <div class="obs">Entrada por transferência ou PIX. Saldo no cartão de
    crédito em 5 parcelas de %s, sem juros.</div>
   </div>
   <div class="cnd">
    <div><div class="eyebrow">PRAZO DE ENTREGA</div><div class="k">90 dias
     corridos</div><p>Contados a partir da medição técnica no local.</p></div>
    <div><div class="eyebrow">VALIDADE</div><div class="k">7 dias corridos</div>
     <p>A partir desta data.</p></div>
    <div><div class="eyebrow">GARANTIA</div><div class="k">10 anos</div>
     <p>Sobre a marcenaria. Instalação, dois anos.</p></div>
    <div><div class="eyebrow">INCLUSO</div><div class="k">Do projeto à
     instalação</div><p>Medição, executivo, material, LED com fonte, transporte,
     montagem e instalação.</p></div>
   </div>
   <div class="sign"><div>William e Layana</div>
    <div>Valvic Marcenaria · Vargas Decor LTDA</div></div>
  </div>
 </div>
</div>
<div class="foot"><span>VALVIC · WILLIAM E LAYANA</span><span>03 / 03</span></div>
</div>""" % (lst, brl(TOTAL), brl(V_ENT), brl(V_SAL), brl(V_PARC))

html = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
        '<title>Proposta · William e Layana</title><style>%s</style></head>'
        '<body>%s%s%s</body></html>') % (CSS, P1, P2, P3)

with open(SAIDA, 'w', encoding='utf-8') as f:
    f.write(html)
print('%s · %.2f MB' % (SAIDA, len(html)/1e6))
print('TOTAL %s · entrada %s · saldo %s · 5x de %s'
      % (brl(TOTAL), brl(V_ENT), brl(V_SAL), brl(V_PARC)))
