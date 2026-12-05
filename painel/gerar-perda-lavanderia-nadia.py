# -*- coding: utf-8 -*-
"""Relatório de perda operacional — Lavanderia 1, obra Nádia. Uma folha A4.

Editar os dados em dados-perda-lavanderia-nadia.py; o layout é aqui.

    python3 painel/gerar-perda-lavanderia-nadia.py > painel/perda-lavanderia-nadia.html
"""
import importlib.util, os

_d = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dados-perda-lavanderia-nadia.py')
_s = importlib.util.spec_from_file_location('dados_perda', _d)
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)

def brl(v):
    return 'R$ ' + f'{v:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')

CSS = """
:root{ --navy:#0E2038; --navy2:#16314F; --gold:#C2A05A; --goldsoft:#d8bd80;
  --goldbg:#F6EDD6; --ink:#1b2733; --muted:#6c7785; --linha:#dfe4ea; --red:#B0413F; }
@page{ size:A4 portrait; margin:0 }
*{ box-sizing:border-box }
body{ margin:0; background:#8a8f96; font-family:'Inter',system-ui,sans-serif; color:var(--ink) }
.sheet{ width:210mm; height:297mm; margin:0 auto; background:#fff; position:relative;
  padding:8mm 10mm 6mm; display:flex; flex-direction:column;
  page-break-after:always; overflow:hidden }
.sheet:last-child{ page-break-after:auto }
@media print{ body{ background:#fff } .sheet{ margin:0; box-shadow:none } }

.topo{ display:flex; justify-content:space-between; align-items:flex-end;
  border-bottom:2px solid var(--navy); padding-bottom:4px; margin-bottom:7px }
.marca{ font-family:'Cormorant Garamond',serif; font-size:23px; font-weight:700;
  color:var(--navy); letter-spacing:.5px; line-height:1 }
.marca small{ display:block; font-family:'Inter',sans-serif; font-size:6.5px; font-weight:600;
  letter-spacing:2.4px; text-transform:uppercase; color:var(--gold); margin-top:3px }
.doc{ text-align:right }
.doc h1{ margin:0; font-family:'Cormorant Garamond',serif; font-size:18px; font-weight:600; color:var(--navy) }
.doc .m{ font-size:7px; color:var(--muted); letter-spacing:.4px; margin-top:2px }

.ident{ display:grid; grid-template-columns:1.2fr 1.1fr 1.2fr 1fr; gap:4px; margin-bottom:7px }
.ident .c{ border:1px solid var(--linha); border-top:2px solid var(--gold);
  border-radius:2px; padding:3px 7px }
.ident .r{ font-size:6px; letter-spacing:1.1px; text-transform:uppercase; color:var(--muted) }
.ident .v{ font-size:9.5px; font-weight:700; color:var(--navy); margin-top:1px }
.ident .v small{ display:block; font-weight:400; font-size:7px; color:var(--muted); margin-top:1px }

.cab{ background:var(--navy); color:#fff; border-radius:2px 2px 0 0; padding:3px 9px;
  display:flex; justify-content:space-between; align-items:center; margin-top:6px }
.cab .n{ font-size:8px; font-weight:700; letter-spacing:1.6px; text-transform:uppercase; color:var(--goldsoft) }
.cab .q{ font-size:6.5px; color:#b9c3cf; letter-spacing:.4px }

table.tl{ width:100%; border-collapse:collapse; font-size:8.2px }
table.tl th{ background:var(--navy2); color:var(--goldsoft); font-size:6px; font-weight:600;
  letter-spacing:.8px; text-transform:uppercase; padding:3px 7px; text-align:left }
table.tl td{ border-bottom:1px solid var(--linha); padding:2.5px 7px; vertical-align:top; line-height:1.35 }
table.tl tr:nth-child(even) td{ background:#fafbfc }
.dia{ font-family:'JetBrains Mono',monospace; font-size:7.5px; font-weight:700;
  color:var(--navy); text-align:center; line-height:1.3 }
.ocor{ color:var(--red) }

.fala{ display:grid; grid-template-columns:1fr 1fr; gap:6px; margin-top:6px }
.fala .q{ border-left:3px solid var(--gold); background:#fbf8f1; padding:4px 8px;
  font-size:7.8px; line-height:1.45; color:var(--navy2); font-style:italic }
.fala .q b{ font-style:normal }
.fala .a{ display:block; font-style:normal; font-size:6px; letter-spacing:1.2px;
  text-transform:uppercase; color:var(--gold); margin-top:3px; font-weight:700 }

.diag{ background:var(--goldbg); border-left:3px solid var(--gold); padding:4px 9px;
  font-size:8.2px; line-height:1.5; color:var(--navy2); margin-top:6px }

table.ct{ width:100%; border-collapse:collapse; font-size:8.6px }
table.ct td{ border-bottom:1px solid var(--linha); padding:2.5px 8px; vertical-align:middle }
table.ct .it{ font-weight:600; color:var(--navy) }
table.ct .de{ font-size:7.2px; color:var(--muted) }
table.ct .vl{ font-family:'JetBrains Mono',monospace; font-size:9.5px; font-weight:700;
  color:var(--navy); text-align:right; white-space:nowrap }
table.ct tr.hi td{ background:#eef2f6 }
table.ct tr.hi .it, table.ct tr.hi .vl{ color:var(--red) }
table.ct tr.tot td{ background:var(--navy) }
table.ct tr.tot .it{ color:#fff }
table.ct tr.tot .de{ color:#b9c3cf }
table.ct tr.tot .vl{ color:var(--goldsoft); font-size:11.5px }
.obsw{ font-size:7.4px; color:var(--muted); line-height:1.45; margin-top:4px; padding-left:2px }

.blocos{ margin-top:5px }
.bl{ border-left:2px solid var(--gold); padding:1px 0 1px 8px; margin-bottom:4px }
.bl .t{ font-size:8.4px; font-weight:700; color:var(--navy); margin-bottom:1px }
.bl .x{ font-size:7.9px; line-height:1.45; color:var(--ink) }
.bl.r{ border-left-color:var(--red) }
.bl.r .t{ color:var(--red) }

.cesar{ border:1.5px solid var(--red); border-radius:2px; padding:5px 9px; margin-top:5px;
  background:#fdf6f6 }
.cesar .t{ font-size:9px; font-weight:700; color:var(--red); margin-bottom:2px }
.cesar .x{ font-size:8.3px; line-height:1.5; color:var(--ink) }

.corr{ margin-top:auto; background:var(--navy); color:#fff; border-radius:2px; padding:6px 10px }
.corr .t{ font-size:7px; font-weight:700; letter-spacing:1.6px; text-transform:uppercase;
  color:var(--goldsoft); margin-bottom:3px }
.corr .x{ font-size:8.6px; line-height:1.5; color:#e8edf3 }
.corr .x b{ color:#fff }
.rodape{ margin-top:5px; border-top:1px solid var(--linha); padding-top:4px;
  display:flex; justify-content:space-between; font-size:6px; color:var(--muted);
  letter-spacing:.5px; text-transform:uppercase }
"""

TL = '\n'.join(
    f'<tr><td style="width:42px" class="dia">{d}</td><td style="width:38%">{p}</td>'
    f'<td class="ocor">{o}</td></tr>' for d, p, o in _m.LINHA_TEMPO)

CT = '\n'.join(
    f'<tr class="{"tot" if "TOTAL" in it else ("hi" if hi else "")}">'
    f'<td><span class="it">{it}</span><br><span class="de">{de}</span></td>'
    f'<td class="vl">{brl(v)}</td></tr>' for it, de, v, hi in _m.CONTA)

LE = '\n'.join(f'<div class="bl"><div class="t">{t}</div><div class="x">{x}</div></div>'
               for t, x in _m.LEITURAS)
EX = '\n'.join(f'<div class="bl r"><div class="t">{t}</div><div class="x">{x}</div></div>'
               for t, x in _m.EXPOSICAO)

HTML = '''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>Perda operacional — Lavanderia 1 · obra Nádia</title>
__FONTES__
<style>__CSS__</style>
</head>
<body>

<div class="sheet">
  <div class="topo">
    <div class="marca">valvic<small>Marcenaria</small></div>
    <div class="doc"><h1>Perda Operacional — Lavanderia 1 · Obra __OBRA__</h1>
      <div class="m">Análise de causa e custo · emitido em __EMISSAO__</div></div>
  </div>

  <div class="ident">
    <div class="c"><div class="r">Profissional</div>
      <div class="v">__PROFISSIONAL__<small>__VINCULO__</small></div></div>
    <div class="c"><div class="r">Obra</div>
      <div class="v">__OBRA__<small>projeto nº __NPROJETO__</small></div></div>
    <div class="c"><div class="r">Ambiente</div>
      <div class="v">__AMBIENTE__<small>__VALOR_AMB__ · __DIARIAS__</small></div></div>
    <div class="c"><div class="r">Período</div>
      <div class="v" style="font-size:8.5px">__PERIODO__</div></div>
  </div>

  <div class="cab"><span class="n">1 · Planejado contra o que aconteceu</span>
    <span class="q">programação da semana 01–04/12 · áudios de 05/12</span></div>
  <table class="tl">
    <tr><th style="width:42px">Dia</th><th style="width:38%">Planejado</th><th>O que aconteceu</th></tr>
__TL__
  </table>

  <div class="fala">
    <div class="q">__CIT1__<span class="a">César · áudio 09:33</span></div>
    <div class="q">__CIT2__<span class="a">César · áudio 09:33</span></div>
  </div>

  <div class="diag">__DIAG__</div>

  <div class="cab"><span class="n">2 · A conta</span>
    <span class="q">base: R$ 3.800,00 ÷ 22 dias úteis = R$ 172,73 por diária</span></div>
  <table class="ct">
__CT__
  </table>
  <div class="obsw">__NOTAW__</div>

  <div class="cesar"><div class="t">__CESART__</div><div class="x">__CESARX__</div></div>

  <div class="cab"><span class="n">3 · O que o número significa</span>
    <span class="q">três leituras do mesmo fato</span></div>
  <div class="blocos">
__LE__
  </div>

  <div class="cab"><span class="n">4 · O que ficou exposto</span>
    <span class="q">o efeito não para na lavanderia</span></div>
  <div class="blocos">
__EX__
  </div>

  <div class="cab"><span class="n">5 · O custo logístico</span>
    <span class="q">por que ele não entra duas vezes na conta</span></div>
  <div class="diag" style="margin-top:0;border-radius:0 0 2px 2px">__LOGIST__</div>

  <div class="corr">
    <div class="t">A correção — uma só</div>
    <div class="x">__CORR__</div>
  </div>

  <div class="rodape"><span>Valvic Marcenaria · Vargas Decor Ltda</span>
    <span>Perda operacional · lavanderia 1 · obra __OBRA__ · __EMISSAO__</span></div>
</div>

</body>
</html>'''

print(HTML
  .replace('__CSS__', CSS)
  .replace('__TL__', TL).replace('__CT__', CT).replace('__LE__', LE).replace('__EX__', EX)
  .replace('__CIT1__', _m.CITACAO_1).replace('__CIT2__', _m.CITACAO_2)
  .replace('__DIAG__', _m.DIAGNOSTICO).replace('__NOTAW__', _m.NOTA_WALLACE)
  .replace('__LOGIST__', _m.LOGISTICA).replace('__CORR__', _m.CORRECAO)
  .replace('__CESART__', _m.CESAR_TITULO).replace('__CESARX__', _m.CESAR_TEXTO)
  .replace('__PROFISSIONAL__', _m.PROFISSIONAL).replace('__VINCULO__', _m.VINCULO)
  .replace('__OBRA__', _m.OBRA).replace('__NPROJETO__', _m.NPROJETO)
  .replace('__AMBIENTE__', _m.AMBIENTE).replace('__VALOR_AMB__', _m.VALOR_AMB).replace('__DIARIAS__', _m.DIARIAS_TXT)
  .replace('__PERIODO__', _m.PERIODO).replace('__EMISSAO__', _m.EMISSAO))
