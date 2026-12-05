# -*- coding: utf-8 -*-
"""Sugestão de programação — Ronald e Jomar, 07 a 11/12. Uma folha A4.

Editar os dados em dados-prog-ronald-07-11-12.py; o layout é aqui.

    python3 painel/gerar-prog-ronald-07-11-12.py > painel/prog-ronald-07-11-12.html
"""
import importlib.util, os

_d = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dados-prog-ronald-07-11-12.py')
_s = importlib.util.spec_from_file_location('dados_prog', _d)
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)

NTAR = sum(len(d[3]) for d in _m.DIAS)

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
  color:var(--gold); margin-top:2px }

.ident{ display:grid; grid-template-columns:1.2fr 1fr 1.5fr 1fr; gap:4px; margin-bottom:6px }
.ident .c{ border:1px solid var(--linha); border-top:2px solid var(--gold);
  border-radius:2px; padding:3px 7px }
.ident .r{ font-size:6px; letter-spacing:1.1px; text-transform:uppercase; color:var(--muted) }
.ident .v{ font-size:9.5px; font-weight:700; color:var(--navy); margin-top:1px }
.ident .v small{ display:block; font-weight:400; font-size:7px; color:var(--muted); margin-top:1px }

.cab{ background:var(--navy); color:#fff; border-radius:2px 2px 0 0; padding:3px 9px;
  display:flex; justify-content:space-between; align-items:center; margin-top:6px }
.cab .n{ font-size:8px; font-weight:700; letter-spacing:1.6px; text-transform:uppercase; color:var(--goldsoft) }
.cab .q{ font-size:6.5px; color:#b9c3cf; letter-spacing:.4px }

table.pg{ width:100%; border-collapse:collapse; font-size:8.4px }
table.pg th{ background:var(--navy2); color:var(--goldsoft); font-size:6px; font-weight:600;
  letter-spacing:.8px; text-transform:uppercase; padding:3px 7px; text-align:left }
table.pg td{ border-bottom:1px solid var(--linha); padding:3px 7px; vertical-align:top; line-height:1.4 }
table.pg tr.alt td{ background:#fafbfc }
.dia{ font-family:'JetBrains Mono',monospace; font-size:8px; font-weight:700;
  color:var(--navy); line-height:1.3; white-space:nowrap }
.dia small{ display:block; font-weight:400; font-size:7px; color:var(--muted) }
.ob{ font-size:8px; font-weight:700; letter-spacing:.9px; text-transform:uppercase; color:var(--navy) }
ul.tk{ margin:0; padding-left:11px }
ul.tk li{ margin-bottom:1.5px }
.cx{ display:inline-block; width:11px; height:11px; border:1.3px solid var(--navy); border-radius:2px }
.pt i{ display:block; border-bottom:1px dotted #b6bfc9; height:10px }

table.lv{ width:100%; border-collapse:collapse; font-size:8.3px }
table.lv td{ border-bottom:1px solid var(--linha); padding:3px 7px; vertical-align:middle }
table.lv tr:last-child td{ border-bottom:none }
.lv .m{ font-weight:600; color:var(--navy) }
.lv .p{ color:var(--muted); font-size:7.3px }
.lv .w{ font-family:'JetBrains Mono',monospace; font-size:7.3px; color:var(--red); text-align:right }

.rk{ border-left:2.5px solid var(--red); padding:2px 0 2px 8px; margin-bottom:4px }
.rk.m{ border-left-color:var(--gold) }
.rk .t{ font-size:8.3px; font-weight:700; color:var(--red) }
.rk.m .t{ color:#8a6d2f }
.rk .x{ font-size:7.9px; line-height:1.45; color:var(--ink) }
.rk .g{ font-family:'JetBrains Mono',monospace; font-size:6px; letter-spacing:.8px;
  text-transform:uppercase; color:#fff; background:var(--red); padding:0 4px;
  border-radius:2px; margin-left:4px; vertical-align:2px }
.rk.m .g{ background:var(--gold) }

table.dc{ width:100%; border-collapse:collapse; font-size:8.5px }
table.dc td{ border-bottom:1px solid var(--linha); padding:3.5px 7px; vertical-align:middle }
table.dc tr:last-child td{ border-bottom:none }
.dc .q{ font-weight:600; color:var(--navy) }
.dc .pz{ font-family:'JetBrains Mono',monospace; font-size:7.6px; font-weight:700;
  color:var(--red); text-align:right; white-space:nowrap }

.obs{ border:1px solid var(--linha); border-top:2px solid var(--gold); border-radius:2px;
  padding:5px 9px; margin-top:6px }
.obs .t{ font-size:6.5px; font-weight:700; letter-spacing:1.5px; text-transform:uppercase;
  color:var(--navy); margin-bottom:4px }
.obs i{ display:block; border-bottom:1px dotted #b6bfc9; height:15px }
.nota{ margin-top:auto; background:var(--navy); color:#fff; border-radius:2px; padding:6px 10px }
.nota .t{ font-size:6.5px; font-weight:700; letter-spacing:1.5px; text-transform:uppercase;
  color:var(--goldsoft); margin-bottom:2px }
.nota .x{ font-size:8.4px; line-height:1.5; color:#e8edf3 }
.nota .x b{ color:#fff }
.fim{ margin-top:9px; display:grid; grid-template-columns:1fr 1fr; gap:22px }
.fim > div{ border-top:1px solid var(--ink); padding-top:4px; text-align:center }
.fim .n{ font-size:8.3px; font-weight:700; color:var(--navy) }
.fim .s{ font-size:6.8px; color:var(--muted) }
.rodape{ margin-top:6px; border-top:1px solid var(--linha); padding-top:3px;
  display:flex; justify-content:space-between; font-size:6px; color:var(--muted);
  letter-spacing:.5px; text-transform:uppercase }
"""

linhas = []
for i, (dia, data, obra, tarefas) in enumerate(_m.DIAS):
    alt = ' class="alt"' if i % 2 else ''
    lis = '\n'.join(f'<li>{t}</li>' for t in tarefas)
    linhas.append(
        f'<tr{alt}><td style="width:52px" class="dia">{dia}<small>{data}</small></td>'
        f'<td style="width:86px"><span class="ob">{obra}</span></td>'
        f'<td><ul class="tk">{lis}</ul></td>'
        f'<td style="width:26px;text-align:center"><span class="cx"></span></td>'
        f'<td style="width:92px" class="pt"><i></i></td></tr>')
PROG = '\n'.join(linhas)

LEV = '\n'.join(
    f'<tr><td style="width:20px"><span class="cx"></span></td>'
    f'<td class="m" style="width:38%">{m}</td><td class="p">{p}</td>'
    f'<td class="w" style="width:30%">{q}</td></tr>' for m, p, q in _m.ANTES_DE_SAIR)

RK = '\n'.join(
    f'<div class="rk{" m" if g=="medio" else ""}"><div class="t">{t}'
    f'<span class="g">{"risco alto" if g=="alto" else "atenção"}</span></div>'
    f'<div class="x">{x}</div></div>' for t, g, x in _m.RISCOS)

DC = '\n'.join(
    f'<tr><td style="width:20px"><span class="cx"></span></td>'
    f'<td class="q">{q}</td><td class="pz" style="width:30%">{p}</td></tr>'
    for q, p in _m.DECISOES)

HTML = '''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>Sugestão de programação — Ronald e Jomar · 07 a 11/12</title>
__FONTES__
<style>__CSS__</style>
</head>
<body>

<div class="sheet">
  <div class="topo">
    <div class="marca">valvic<small>Marcenaria</small></div>
    <div class="doc"><h1>Sugestão de Programação — __EQUIPE__</h1>
      <div class="m">Semana de __SEMANA__ · emitido em __EMISSAO__</div>
      <div class="f">Proposta para validação do __PARA__</div></div>
  </div>

  <div class="ident">
    <div class="c"><div class="r">Equipe</div>
      <div class="v">__EQUIPE__<small>veículo: __VEICULO__</small></div></div>
    <div class="c"><div class="r">Semana</div>
      <div class="v">__SEMANA__<small>__NTAR__ tarefas</small></div></div>
    <div class="c"><div class="r">Obras na rota</div>
      <div class="v" style="font-size:8.5px">Leonardo · Ana Carolina · Pampulha<small>Andrea · Rejane · Nádia</small></div></div>
    <div class="c"><div class="r">Situação</div>
      <div class="v" style="color:#B0413F">Aguarda validação<small>terça sem confirmação</small></div></div>
  </div>

  <div class="cab"><span class="n">1 · A semana proposta</span>
    <span class="q">marcar o que valida · escrever o ajuste ao lado</span></div>
  <table class="pg">
    <tr><th style="width:52px">Dia</th><th style="width:86px">Obra</th><th>O que fazer</th>
      <th style="width:26px">OK</th><th style="width:92px">Ajuste do Deivison</th></tr>
__PROG__
  </table>

  <div class="cab"><span class="n">2 · Antes de sair da fábrica</span>
    <span class="q">sem isso a ida não resolve</span></div>
  <table class="lv">
__LEV__
  </table>

  <div class="cab"><span class="n">3 · O que pode quebrar a semana</span>
    <span class="q">por ordem de risco</span></div>
  <div style="margin-top:4px">
__RK__
  </div>

  <div class="cab"><span class="n">4 · O que preciso de você</span>
    <span class="q">decisões com prazo</span></div>
  <table class="dc">
__DC__
  </table>

  <div class="obs">
    <div class="t">Devolutiva do Deivison — o que muda, o que entra, o que sai</div>
    <i></i><i></i><i></i><i></i><i></i>
  </div>

  <div class="nota">
    <div class="t">Um ponto fora da rota do Ronald</div>
    <div class="x">__NOTA__</div>
  </div>

  <div class="fim">
    <div><div class="n">Jonathan Vargas</div><div class="s">Proposta emitida em __EMISSAO__</div></div>
    <div><div class="n">__PARA__</div><div class="s">Gestor de produção · validado em ___/___/______</div></div>
  </div>

  <div class="rodape"><span>Valvic Marcenaria · Vargas Decor Ltda</span>
    <span>Sugestão de programação · __EQUIPE__ · __SEMANA__</span></div>
</div>

</body>
</html>'''

print(HTML
  .replace('__CSS__', CSS)
  .replace('__PROG__', PROG).replace('__LEV__', LEV).replace('__RK__', RK).replace('__DC__', DC)
  .replace('__NOTA__', _m.NOTA_NADIA).replace('__NTAR__', str(NTAR))
  .replace('__EQUIPE__', _m.EQUIPE).replace('__VEICULO__', _m.VEICULO)
  .replace('__SEMANA__', _m.SEMANA).replace('__PARA__', _m.PARA)
  .replace('__EMISSAO__', _m.EMISSAO))
