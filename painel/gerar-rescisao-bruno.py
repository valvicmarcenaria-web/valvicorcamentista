# -*- coding: utf-8 -*-
"""Simulação de rescisão — Bruno. Uma folha A4.

Editar os dados em dados-rescisao-bruno.py; o layout é aqui.

    python3 painel/gerar-rescisao-bruno.py > painel/rescisao-bruno.html
"""
import importlib.util, os

_d = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dados-rescisao-bruno.py')
_s = importlib.util.spec_from_file_location('dados_resc', _d)
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)

def brl(v):
    return 'R$ ' + f'{v:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')

CSS = """
:root{ --navy:#0E2038; --navy2:#16314F; --gold:#C2A05A; --goldsoft:#d8bd80;
  --goldbg:#F6EDD6; --ink:#1b2733; --muted:#6c7785; --linha:#dfe4ea; --red:#B0413F;
  --ok:#2F7D4F; }
@page{ size:A4 portrait; margin:0 }
*{ box-sizing:border-box }
body{ margin:0; background:#8a8f96; font-family:'Inter',system-ui,sans-serif; color:var(--ink) }
.sheet{ width:210mm; height:297mm; margin:0 auto; background:#fff; position:relative;
  padding:9mm 10mm 7mm; display:flex; flex-direction:column;
  page-break-after:always; overflow:hidden }
.sheet:last-child{ page-break-after:auto }
@media print{ body{ background:#fff } .sheet{ margin:0; box-shadow:none } }

.topo{ display:flex; justify-content:space-between; align-items:flex-end;
  border-bottom:2px solid var(--navy); padding-bottom:4px; margin-bottom:6px }
.marca{ font-family:'Cormorant Garamond',serif; font-size:23px; font-weight:700;
  color:var(--navy); letter-spacing:.5px; line-height:1 }
.marca small{ display:block; font-family:'Inter',sans-serif; font-size:6.5px; font-weight:600;
  letter-spacing:2.4px; text-transform:uppercase; color:var(--gold); margin-top:3px }
.doc{ text-align:right }
.doc h1{ margin:0; font-family:'Cormorant Garamond',serif; font-size:18px; font-weight:600; color:var(--navy) }
.doc .m{ font-size:7px; color:var(--muted); letter-spacing:.4px; margin-top:2px }
.doc .f{ font-size:6.5px; font-weight:700; letter-spacing:1.5px; text-transform:uppercase;
  color:var(--red); margin-top:2px }

.ident{ display:grid; grid-template-columns:1.6fr 1fr 1fr 1fr; gap:4px; margin-bottom:6px }
.ident .c{ border:1px solid var(--linha); border-top:2px solid var(--gold);
  border-radius:2px; padding:3px 7px }
.ident .r{ font-size:6px; letter-spacing:1.1px; text-transform:uppercase; color:var(--muted) }
.ident .v{ font-size:9.5px; font-weight:700; color:var(--navy); margin-top:1px }
.ident .v small{ display:block; font-weight:400; font-size:6.8px; color:var(--muted); margin-top:1px }

.cab{ background:var(--navy); color:#fff; border-radius:2px 2px 0 0; padding:3px 9px;
  display:flex; justify-content:space-between; align-items:center; margin-top:6px }
.cab .n{ font-size:8px; font-weight:700; letter-spacing:1.6px; text-transform:uppercase; color:var(--goldsoft) }
.cab .q{ font-size:6.5px; color:#b9c3cf; letter-spacing:.4px }

.diag{ background:var(--goldbg); border-left:3px solid var(--gold); padding:3px 9px;
  font-size:8.2px; line-height:1.5; color:var(--navy2); margin-top:6px }

table.vb{ width:100%; border-collapse:collapse; font-size:8.6px }
table.vb td{ border-bottom:1px solid var(--linha); padding:2px 8px; vertical-align:middle }
.vb .it{ font-weight:600; color:var(--navy) }
.vb .me{ font-size:7.2px; color:var(--muted) }
.vb .vl{ font-family:'JetBrains Mono',monospace; font-size:9.5px; font-weight:700;
  color:var(--navy); text-align:right; white-space:nowrap; width:20% }
table.vb tr.sub td{ background:#eef2f6 }
table.vb tr.sub .it, table.vb tr.sub .vl{ color:var(--navy2) }
table.vb tr.tot td{ background:var(--navy) }
table.vb tr.tot .it{ color:#fff }
table.vb tr.tot .me{ color:#b9c3cf }
table.vb tr.tot .vl{ color:var(--goldsoft); font-size:11.5px }
table.vb tr.red td{ background:var(--red) }
table.vb tr.red .it{ color:#fff }
table.vb tr.red .me{ color:#f3d9d9 }
table.vb tr.red .vl{ color:#fff; font-size:12.5px }

.duo{ display:grid; grid-template-columns:1fr 1fr; gap:8px; margin-top:6px }
.bx{ border:1px solid var(--linha); border-top:2px solid var(--gold); border-radius:2px;
  padding:3px 8px }
.bx .t{ font-size:6.5px; font-weight:700; letter-spacing:1.4px; text-transform:uppercase;
  color:var(--navy); margin-bottom:3px }
table.sm{ width:100%; border-collapse:collapse; font-size:7.9px }
table.sm td{ border-bottom:1px solid var(--linha); padding:2px 3px; vertical-align:middle }
table.sm tr:last-child td{ border-bottom:none }
.sm .n{ color:var(--ink) }
.sm .b{ font-size:7px; color:var(--muted); text-align:right }
.sm .v{ font-family:'JetBrains Mono',monospace; font-size:8.2px; font-weight:700;
  color:var(--navy); text-align:right; white-space:nowrap }
.sm tr.s td{ border-top:1px solid var(--navy); border-bottom:none; padding-top:3px }
.sm tr.s .n{ font-weight:700; color:var(--navy) }
.sm tr.s .v{ color:var(--red) }

.cf{ border-left:2px solid var(--gold); padding:0 0 0 8px; margin-bottom:2.5px }
.cf .t{ font-size:8.2px; font-weight:700; color:var(--navy) }
.cf .x{ font-size:7.8px; line-height:1.42; color:var(--ink) }

.prazo{ margin-top:auto; background:var(--red); color:#fff; border-radius:2px; padding:5px 10px }
.prazo .t{ font-size:6.5px; font-weight:700; letter-spacing:1.5px; text-transform:uppercase;
  color:#f3d9d9; margin-bottom:2px }
.prazo .x{ font-size:8.5px; line-height:1.5; color:#fff }
.rodape{ margin-top:6px; border-top:1px solid var(--linha); padding-top:3px;
  display:flex; justify-content:space-between; font-size:6px; color:var(--muted);
  letter-spacing:.5px; text-transform:uppercase }
"""

PV = '\n'.join(
    f'<tr><td><span class="it">{i}</span><br><span class="me">{m}</span></td>'
    f'<td class="vl">{brl(v)}</td></tr>' for i, m, v in _m.PROVENTOS)
PV += (f'\n<tr class="sub"><td><span class="it">TOTAL BRUTO</span></td>'
       f'<td class="vl">{brl(_m.BRUTO)}</td></tr>')

DS = '\n'.join(
    f'<tr><td><span class="it">{i}</span><br><span class="me">{m}</span></td>'
    f'<td class="vl">{brl(v)}</td></tr>' for i, m, v in _m.DESCONTOS)
DS += (f'\n<tr class="sub"><td><span class="it">TOTAL DE DESCONTOS</span></td>'
       f'<td class="vl">{brl(_m.DESC_TOTAL)}</td></tr>'
       f'\n<tr class="tot"><td><span class="it">LÍQUIDO AO BRUNO</span>'
       f'<br><span class="me">o que ele recebe em mãos</span></td>'
       f'<td class="vl">{brl(_m.LIQUIDO)}</td></tr>')

def _sm(linhas, rotulo, soma):
    r = '\n'.join(f'<tr><td class="n">{n}</td><td class="b">{b}</td>'
                  f'<td class="v">{brl(v)}</td></tr>' for n, b, v in linhas)
    r += (f'\n<tr class="s"><td class="n">{rotulo}</td><td class="b"></td>'
          f'<td class="v">{brl(soma)}</td></tr>')
    return r

FD = _sm(_m.FGTS_DEP, 'Já depositado', _m.FGTS_JA)
FR = _sm(_m.FGTS_RESC, 'A depositar agora', _m.FGTS_NOVO)

CT = '\n'.join(
    f'<tr class="{"red" if hi else ""}"><td><span class="it">{i}</span>'
    f'<br><span class="me">{m}</span></td><td class="vl">{brl(v)}</td></tr>'
    for i, m, v, hi in _m.CUSTO)

CF = '\n'.join(f'<div class="cf"><div class="t">{t}</div><div class="x">{x}</div></div>'
               for t, x in _m.CONFERIR)

HTML = '''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>Simulação de rescisão — Bruno</title>
__FONTES__
<style>__CSS__</style>
</head>
<body>

<div class="sheet">
  <div class="topo">
    <div class="marca">valvic<small>Marcenaria</small></div>
    <div class="doc"><h1>Simulação de Rescisão — __COLAB__</h1>
      <div class="m">__MODALIDADE__ · emitido em __EMISSAO__</div>
      <div class="f">Simulação · o cálculo que vale é o do contador</div></div>
  </div>

  <div class="ident">
    <div class="c"><div class="r">Colaborador</div>
      <div class="v" style="font-size:8.5px">__COLAB__<small>salário de __SALARIO__</small></div></div>
    <div class="c"><div class="r">Admissão</div><div class="v">__ADM__</div></div>
    <div class="c"><div class="r">Desligamento</div><div class="v">__DES__</div></div>
    <div class="c"><div class="r">Tempo de casa</div>
      <div class="v">2 meses e 26 dias<small>com a projeção: 3m e 25d</small></div></div>
  </div>

  <div class="cab"><span class="n">1 · A projeção do aviso muda a conta</span>
    <span class="q">por que o 13º e as férias são 4/12, e não 3/12</span></div>
  <div class="diag" style="margin-top:0;border-radius:0 0 2px 2px">__PROJ__</div>

  <div class="cab"><span class="n">2 · Proventos</span>
    <span class="q">o que entra no termo de rescisão</span></div>
  <table class="vb">
__PV__
  </table>

  <div class="cab"><span class="n">3 · Descontos e líquido</span>
    <span class="q">o INSS é retido dele e repassado pela empresa</span></div>
  <table class="vb">
__DS__
  </table>

  <div class="cab"><span class="n">4 · FGTS e a multa de 40%</span>
    <span class="q">a multa incide sobre todo o depositado no contrato</span></div>
  <div class="duo">
    <div class="bx"><div class="t">Depósitos durante o contrato</div>
      <table class="sm">__FD__</table></div>
    <div class="bx"><div class="t">Depósitos da rescisão</div>
      <table class="sm">__FR__</table></div>
  </div>
  <table class="vb" style="margin-top:5px">
    <tr class="sub"><td><span class="it">SALDO TOTAL DO FGTS</span>
      <br><span class="me">R$ 437,33 já depositados + R$ 266,67 da rescisão</span></td>
      <td class="vl">__FGTSTOT__</td></tr>
    <tr class="sub"><td><span class="it">MULTA DE 40%</span>
      <br><span class="me">vai para a conta do FGTS dele, não para a empresa</span></td>
      <td class="vl" style="color:#B0413F">__MULTA__</td></tr>
  </table>

  <div class="cab"><span class="n">5 · O custo para a empresa</span>
    <span class="q">o que sai do caixa</span></div>
  <table class="vb">
__CT__
  </table>

  <div class="cab"><span class="n">6 · O que confirmar com o contador</span>
    <span class="q">pode mudar o número para cima</span></div>
  <div style="margin-top:4px">
__CF__
  </div>

  <div class="prazo">
    <div class="t">O prazo</div>
    <div class="x">__PRAZO__</div>
  </div>

  <div class="rodape"><span>Valvic Marcenaria · Vargas Decor Ltda</span>
    <span>Simulação de rescisão · __COLAB__ · __EMISSAO__</span></div>
</div>

</body>
</html>'''

print(HTML
  .replace('__CSS__', CSS)
  .replace('__PV__', PV).replace('__DS__', DS).replace('__FD__', FD).replace('__FR__', FR)
  .replace('__CT__', CT).replace('__CF__', CF)
  .replace('__PROJ__', _m.PROJECAO).replace('__PRAZO__', _m.PRAZO)
  .replace('__FGTSTOT__', brl(_m.FGTS_TOT)).replace('__MULTA__', brl(_m.MULTA))
  .replace('__COLAB__', _m.COLABORADOR).replace('__MODALIDADE__', _m.MODALIDADE)
  .replace('__SALARIO__', _m.SALARIO).replace('__ADM__', _m.ADMISSAO)
  .replace('__DES__', _m.DESLIGAMENTO).replace('__EMISSAO__', _m.EMISSAO))
