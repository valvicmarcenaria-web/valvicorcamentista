# -*- coding: utf-8 -*-
"""Pontos de atenção — contrato DinaBox. Duas folhas A4.

Editar os dados em dados-analise-contrato-dinabox.py; o layout é aqui.

    python3 painel/gerar-analise-contrato-dinabox.py > painel/analise-contrato-dinabox.html
"""
import importlib.util, os

_d = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dados-analise-contrato-dinabox.py')
_s = importlib.util.spec_from_file_location('dados_ct', _d)
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)

CSS = """
:root{ --navy:#0E2038; --navy2:#16314F; --gold:#C2A05A; --goldsoft:#d8bd80;
  --goldbg:#F6EDD6; --ink:#1b2733; --muted:#6c7785; --linha:#dfe4ea; --red:#B0413F;
  --amb:#8a6d2f; }
@page{ size:A4 portrait; margin:0 }
*{ box-sizing:border-box }
body{ margin:0; background:#8a8f96; font-family:'Inter',system-ui,sans-serif; color:var(--ink) }
.sheet{ width:210mm; height:297mm; margin:0 auto 6mm; background:#fff; position:relative;
  padding:9mm 10mm 7mm; display:flex; flex-direction:column;
  page-break-after:always; overflow:hidden }
.sheet:last-child{ page-break-after:auto; margin-bottom:0 }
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

.ident{ display:grid; grid-template-columns:1.5fr 1.3fr 1fr 1fr; gap:4px; margin-bottom:6px }
.ident .c{ border:1px solid var(--linha); border-top:2px solid var(--gold);
  border-radius:2px; padding:3px 7px }
.ident .r{ font-size:6px; letter-spacing:1.1px; text-transform:uppercase; color:var(--muted) }
.ident .v{ font-size:9px; font-weight:700; color:var(--navy); margin-top:1px }
.ident .v small{ display:block; font-weight:400; font-size:6.8px; color:var(--muted); margin-top:1px }

.cab{ background:var(--navy); color:#fff; border-radius:2px 2px 0 0; padding:3px 9px;
  display:flex; justify-content:space-between; align-items:center; margin-top:6px }
.cab .n{ font-size:8px; font-weight:700; letter-spacing:1.6px; text-transform:uppercase; color:var(--goldsoft) }
.cab .q{ font-size:6.5px; color:#b9c3cf; letter-spacing:.4px }

table.nm{ width:100%; border-collapse:collapse; font-size:8.4px }
table.nm td{ border-bottom:1px solid var(--linha); padding:3px 8px; vertical-align:middle }
table.nm tr:last-child td{ border-bottom:none }
.nm .r{ font-weight:600; color:var(--navy); width:30% }
.nm .v{ font-family:'JetBrains Mono',monospace; font-size:10px; font-weight:700;
  color:var(--navy); text-align:right; white-space:nowrap; width:18% }
.nm .d{ font-size:7.4px; color:var(--muted) }
table.nm tr.hi td{ background:#eef2f6 }
table.nm tr.hi .v{ color:var(--red) }

.pt{ display:flex; gap:7px; padding:3px 0 3px 0; border-bottom:1px solid var(--linha) }
.pt:last-child{ border-bottom:none }
.pt .nu{ flex:0 0 19px; height:19px; border-radius:2px; background:var(--red); color:#fff;
  font-family:'JetBrains Mono',monospace; font-size:8.5px; font-weight:700;
  display:flex; align-items:center; justify-content:center; margin-top:1px }
.pt.a .nu{ background:var(--amb) }
.pt .bd{ flex:1 }
.pt .t{ font-size:8.8px; font-weight:700; color:var(--red); line-height:1.3 }
.pt.a .t{ color:var(--amb) }
.pt .x{ font-size:7.9px; line-height:1.45; color:var(--ink); margin-top:1px }
.pt .cl{ font-family:'JetBrains Mono',monospace; font-size:6.2px; color:var(--muted);
  letter-spacing:.4px; white-space:nowrap; margin-left:6px }

.op{ border-left:2px solid var(--gold); padding:1px 0 1px 8px; margin-bottom:4px }
.op .t{ font-size:8.3px; font-weight:700; color:var(--navy) }
.op .x{ font-size:7.8px; line-height:1.45; color:var(--ink) }

table.pd{ width:100%; border-collapse:collapse; font-size:8.4px }
table.pd td{ border-bottom:1px solid var(--linha); padding:3px 7px; vertical-align:middle }
table.pd tr:last-child td{ border-bottom:none }
.pd .q{ font-weight:600; color:var(--navy) }
.pd .w{ font-size:7.3px; color:var(--muted); text-align:right; width:36% }
.cx{ display:inline-block; width:11px; height:11px; border:1.3px solid var(--navy); border-radius:2px }

.res{ margin-top:auto; background:var(--navy); color:#fff; border-radius:2px; padding:6px 10px }
.res .t{ font-size:6.5px; font-weight:700; letter-spacing:1.5px; text-transform:uppercase;
  color:var(--goldsoft); margin-bottom:2px }
.res .x{ font-size:8.4px; line-height:1.5; color:#e8edf3 }
.res .x b{ color:#fff }
.rodape{ margin-top:6px; border-top:1px solid var(--linha); padding-top:3px;
  display:flex; justify-content:space-between; font-size:6px; color:var(--muted);
  letter-spacing:.5px; text-transform:uppercase }
"""

NM = '\n'.join(
    f'<tr{" class=hi" if "1º ano" in r else ""}><td class="r">{r}</td>'
    f'<td class="v">{v}</td><td class="d">{d}</td></tr>' for r, v, d in _m.NUMEROS)

def _pontos(lista, amber=False):
    cl = ' a' if amber else ''
    return '\n'.join(
        f'<div class="pt{cl}"><div class="nu">{n}</div><div class="bd">'
        f'<div class="t">{t}<span class="cl">cl. {c}</span></div>'
        f'<div class="x">{x}</div></div></div>' for n, t, x, c in lista)

CR = _pontos(_m.CRITICOS)
AL = _pontos(_m.ALTOS, amber=True)
OP = '\n'.join(f'<div class="op"><div class="t">{t}</div><div class="x">{x}</div></div>'
               for t, x in _m.OPERACIONAIS)
PD = '\n'.join(
    f'<tr><td style="width:18px"><span class="cx"></span></td>'
    f'<td class="q">{q}</td><td class="w">{p}</td></tr>' for q, p in _m.PEDIR)

HTML = '''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>Pontos de atenção — contrato DinaBox</title>
__FONTES__
<style>__CSS__</style>
</head>
<body>

<div class="sheet">
  <div class="topo">
    <div class="marca">valvic<small>Marcenaria</small></div>
    <div class="doc"><h1>Pontos de Atenção — Contrato DinaBox</h1>
      <div class="m">Leitura integral das 24 páginas · emitido em __EMISSAO__</div>
      <div class="f">Folha 1 de 2 · os números e os 12 pontos de risco</div></div>
  </div>

  <div class="ident">
    <div class="c"><div class="r">Contratada</div>
      <div class="v">DinaBox<small>__CNPJDB__</small></div></div>
    <div class="c"><div class="r">Contratante</div>
      <div class="v">__CONTRATANTE__<small>repres.: __REPRES__</small></div></div>
    <div class="c"><div class="r">Contrato</div>
      <div class="v">ID __CONTRATO__<small>Plano PRO · 20 usuários</small></div></div>
    <div class="c"><div class="r">Fidelidade</div>
      <div class="v" style="color:#B0413F">12 meses<small>do aceite eletrônico</small></div></div>
  </div>

  <div class="cab"><span class="n">1 · O que está sendo contratado</span>
    <span class="q">Anexo I · proposta comercial acordada</span></div>
  <table class="nm">
__NM__
  </table>

  <div class="cab"><span class="n">2 · Pontos críticos</span>
    <span class="q">resolver antes do aceite — ele é irreversível</span></div>
  <div style="margin-top:3px">
__CR__
  </div>

  <div class="cab"><span class="n">3 · Riscos altos</span>
    <span class="q">entender e planejar antes de assinar</span></div>
  <div style="margin-top:3px">
__AL__
  </div>

  <div class="res">
    <div class="t">Ressalva</div>
    <div class="x">__RES__</div>
  </div>

  <div class="rodape"><span>Valvic Marcenaria · Vargas Decor Ltda</span>
    <span>Pontos de atenção · contrato DinaBox __CONTRATO__ · __EMISSAO__</span></div>
</div>

<div class="sheet">
  <div class="topo">
    <div class="marca">valvic<small>Marcenaria</small></div>
    <div class="doc"><h1>Pontos de Atenção — Contrato DinaBox</h1>
      <div class="m">Leitura integral das 24 páginas · emitido em __EMISSAO__</div>
      <div class="f">Folha 2 de 2 · operação, o que pedir e a conta</div></div>
  </div>

  <div class="cab"><span class="n">4 · Atenção operacional</span>
    <span class="q">não impede assinar, mas muda a rotina</span></div>
  <div style="margin-top:4px">
__OP__
  </div>

  <div class="cab"><span class="n">5 · O que pedir à DinaBox antes do aceite</span>
    <span class="q">marcar o que foi conseguido</span></div>
  <table class="pd">
__PD__
  </table>

  <div class="res">
    <div class="t">O número que importa</div>
    <div class="x">O compromisso do primeiro ano é de <b>R$ 30.780,00</b> e não se desfaz sem multa.
      Com o custo fixo da casa em R$ 108.942,70 por mês, a plataforma é <b>2,4% de um mês de custo
      fixo por ano</b> — não é o valor que pesa, é a <b>trava de 12 meses</b> somada à multa que
      ninguém sabe calcular. É isso que precisa estar claro antes de clicar em aceitar.</div>
  </div>

  <div class="rodape"><span>Valvic Marcenaria · Vargas Decor Ltda</span>
    <span>Pontos de atenção · contrato DinaBox __CONTRATO__ · __EMISSAO__</span></div>
</div>

</body>
</html>'''

print(HTML
  .replace('__CSS__', CSS)
  .replace('__NM__', NM).replace('__CR__', CR).replace('__AL__', AL)
  .replace('__OP__', OP).replace('__PD__', PD).replace('__RES__', _m.RESSALVA)
  .replace('__CNPJDB__', _m.CNPJ_DB).replace('__CONTRATANTE__', _m.CONTRATANTE)
  .replace('__REPRES__', _m.REPRES).replace('__CONTRATO__', _m.CONTRATO)
  .replace('__EMISSAO__', _m.EMISSAO))
