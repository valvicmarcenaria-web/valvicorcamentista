# -*- coding: utf-8 -*-
"""Pontos de atenção — CCT 2026/2027. Três folhas A4.

Editar os dados em dados-analise-cct-2026.py; o layout é aqui.

    python3 painel/gerar-analise-cct-2026.py > painel/analise-cct-2026.html
"""
import importlib.util, os

_d = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dados-analise-cct-2026.py')
_s = importlib.util.spec_from_file_location('dados_cct', _d)
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)


def brl(v):
    return 'R$ ' + f'{v:,.2f}'.replace(',', '@').replace('.', ',').replace('@', '.')


CSS = """
:root{ --navy:#0E2038; --navy2:#16314F; --gold:#C2A05A; --goldsoft:#d8bd80;
  --goldbg:#F6EDD6; --ink:#1b2733; --muted:#6c7785; --linha:#dfe4ea; --red:#B0413F;
  --amb:#8a6d2f; --ok:#2F7D4F; }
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

.ident{ display:grid; grid-template-columns:1.4fr 1.4fr 1fr 1fr; gap:4px; margin-bottom:6px }
.ident .c{ border:1px solid var(--linha); border-top:2px solid var(--gold);
  border-radius:2px; padding:3px 7px }
.ident .r{ font-size:6px; letter-spacing:1.1px; text-transform:uppercase; color:var(--muted) }
.ident .v{ font-size:8.6px; font-weight:700; color:var(--navy); margin-top:1px; line-height:1.25 }
.ident .v small{ display:block; font-weight:400; font-size:6.8px; color:var(--muted); margin-top:1px }

.cab{ background:var(--navy); color:#fff; border-radius:2px 2px 0 0; padding:3px 9px;
  display:flex; justify-content:space-between; align-items:center; margin-top:6px }
.cab .n{ font-size:8px; font-weight:700; letter-spacing:1.6px; text-transform:uppercase; color:var(--goldsoft) }
.cab .q{ font-size:6.5px; color:#b9c3cf; letter-spacing:.4px }

.flash{ border:1.5px solid var(--red); border-left:4px solid var(--red); border-radius:2px;
  background:#fbf4f4; padding:6px 10px; margin-bottom:2px }
.flash .t{ font-size:6.5px; font-weight:700; letter-spacing:1.5px; text-transform:uppercase;
  color:var(--red); margin-bottom:2px }
.flash .x{ font-size:8.6px; line-height:1.5; color:var(--ink) }

table.gp{ width:100%; border-collapse:collapse; font-size:8.3px }
table.gp td{ border-bottom:1px solid var(--linha); padding:4px 8px; vertical-align:middle }
table.gp tr:last-child td{ border-bottom:none }
.gp .g{ width:34px; text-align:center; font-family:'Cormorant Garamond',serif;
  font-size:17px; font-weight:700; color:var(--gold) }
.gp .p{ font-family:'JetBrains Mono',monospace; font-size:11px; font-weight:700;
  color:var(--navy); text-align:right; white-space:nowrap; width:82px }
.gp .q{ font-size:7.6px; line-height:1.45; color:var(--ink) }
table.gp tr.hi td{ background:var(--goldbg) }

.nota{ border-left:2px solid var(--gold); padding:3px 0 3px 8px; margin-top:5px;
  font-size:7.8px; line-height:1.45; color:var(--ink) }

table.rg{ width:100%; border-collapse:collapse; font-size:8.3px }
table.rg td{ border-bottom:1px solid var(--linha); padding:3px 8px; vertical-align:top }
table.rg tr:last-child td{ border-bottom:none }
.rg .t{ font-weight:700; color:var(--navy); width:92px; white-space:nowrap }
.rg .x{ font-size:7.8px; line-height:1.45; color:var(--ink) }
.rg .c{ font-family:'JetBrains Mono',monospace; font-size:6.4px; color:var(--muted);
  text-align:right; white-space:nowrap; width:42px; padding-top:4px }

.pt{ display:flex; gap:7px; padding:3.5px 0; border-bottom:1px solid var(--linha) }
.pt:last-child{ border-bottom:none }
.pt .nu{ flex:0 0 19px; height:19px; border-radius:2px; background:var(--red); color:#fff;
  font-family:'JetBrains Mono',monospace; font-size:8.5px; font-weight:700;
  display:flex; align-items:center; justify-content:center; margin-top:1px }
.pt.a .nu{ background:var(--amb) }
.pt .bd{ flex:1 }
.pt .t{ font-size:8.8px; font-weight:700; color:var(--red); line-height:1.3 }
.pt.a .t{ color:var(--amb) }
.pt .x{ font-size:7.9px; line-height:1.45; color:var(--ink); margin-top:1px }

table.fv{ width:100%; border-collapse:collapse; font-size:8.3px }
table.fv td{ border-bottom:1px solid var(--linha); padding:3.5px 8px; vertical-align:top }
table.fv tr:last-child td{ border-bottom:none }
.fv .t{ font-weight:700; color:var(--ok); width:120px; line-height:1.3 }
.fv .x{ font-size:7.8px; line-height:1.45; color:var(--ink) }
.fv .q{ font-size:6px; font-weight:700; letter-spacing:1px; text-transform:uppercase;
  color:var(--muted); text-align:right; white-space:nowrap; width:48px; padding-top:4px }

.cp{ border-left:3px solid var(--red); padding:2px 0 2px 8px; margin-bottom:5px }
.cp .t{ font-size:8.5px; font-weight:700; color:var(--navy); line-height:1.3 }
.cp .x{ font-size:7.8px; line-height:1.45; color:var(--ink); margin-top:1px }

ul.sp{ margin:4px 0 0; padding:0; list-style:none; columns:2; column-gap:14px }
ul.sp li{ font-size:7.9px; line-height:1.5; color:var(--ink); padding-left:11px;
  position:relative; break-inside:avoid }
ul.sp li:before{ content:'✓'; position:absolute; left:0; color:var(--ok); font-weight:700; font-size:7.5px }

table.ag{ width:100%; border-collapse:collapse; font-size:8.4px }
table.ag td{ border-bottom:1px solid var(--linha); padding:3.5px 7px; vertical-align:middle }
table.ag tr:last-child td{ border-bottom:none }
.ag .q{ font-weight:600; color:var(--navy) }
.ag .w{ font-size:7.2px; font-weight:700; color:var(--red); text-align:right;
  white-space:nowrap; width:30%; text-transform:uppercase; letter-spacing:.6px }
.cx{ display:inline-block; width:11px; height:11px; border:1.3px solid var(--navy); border-radius:2px }

.res{ margin-top:auto; background:var(--navy); color:#fff; border-radius:2px; padding:6px 10px }
.res .t{ font-size:6.5px; font-weight:700; letter-spacing:1.5px; text-transform:uppercase;
  color:var(--goldsoft); margin-bottom:2px }
.res .x{ font-size:8.3px; line-height:1.5; color:#e8edf3 }
.res .x b{ color:#fff }
.rodape{ margin-top:6px; border-top:1px solid var(--linha); padding-top:3px;
  display:flex; justify-content:space-between; font-size:6px; color:var(--muted);
  letter-spacing:.5px; text-transform:uppercase }
"""

GP = '\n'.join(
    f'<tr{" class=hi" if g == "I" else ""}><td class="g">{g}</td>'
    f'<td class="p">{brl(p)}</td><td class="q">{q}</td></tr>' for g, p, q in _m.GRUPOS)

RG = '\n'.join(
    f'<tr><td class="t">{t}</td><td class="x">{x}</td><td class="c">cl. {c}</td></tr>'
    for t, x, c in _m.REGRAS)

AT = '\n'.join(
    f'<div class="pt{" a" if gr == "medio" else ""}"><div class="nu">{n}</div><div class="bd">'
    f'<div class="t">{t}</div><div class="x">{x}</div></div></div>'
    for n, t, gr, x in _m.ATENCAO)

FV = '\n'.join(
    f'<tr><td class="t">{t}</td><td class="x">{x}</td><td class="q">{q}</td></tr>'
    for t, x, q in _m.FAVORAVEIS)

CP = '\n'.join(f'<div class="cp"><div class="t">{t}</div><div class="x">{x}</div></div>'
               for t, x in _m.COMPLEXO)

SP = '\n'.join(f'<li>{s}</li>' for s in _m.SIMPLES)

AG = '\n'.join(
    f'<tr><td style="width:18px"><span class="cx"></span></td>'
    f'<td class="q">{q}</td><td class="w">{p}</td></tr>' for q, p in _m.AGORA)

HTML = '''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>Pontos de atenção — CCT 2026/2027</title>
__FONTES__
<style>__CSS__</style>
</head>
<body>

<div class="sheet">
  <div class="topo">
    <div class="marca">valvic<small>Marcenaria</small></div>
    <div class="doc"><h1>Pontos de Atenção — CCT 2026/2027</h1>
      <div class="m">Leitura integral das 23 páginas e do termo aditivo · emitido em __EMISSAO__</div>
      <div class="f">Folha 1 de 2 · o que a convenção determina e o que joga a favor</div></div>
  </div>

  <div class="ident">
    <div class="c"><div class="r">Sindicato patronal</div>
      <div class="v">SINDIMOV-MG<small>Indústrias do Mobiliário</small></div></div>
    <div class="c"><div class="r">Sindicato profissional</div>
      <div class="v">SINDMAR-MG<small>Oficiais Marceneiros de BH</small></div></div>
    <div class="c"><div class="r">Vigência</div>
      <div class="v">__VIGENCIA__<small>assinada em 20/07/2026</small></div></div>
    <div class="c"><div class="r">Data-base</div>
      <div class="v">__DATABASE__<small>reajuste de 7%</small></div></div>
  </div>

  <div class="flash">
    <div class="t">O ponto que muda a pergunta</div>
    <div class="x">__ALERTA__</div>
  </div>

  <div class="cab"><span class="n">1 · Salários base por grupo</span>
    <span class="q">cláusulas 4ª e 5ª · pisos vigentes de 01/07/2026 a 30/06/2027</span></div>
  <table class="gp">
__GP__
  </table>
  <div class="nota">__MAQUINISTA__</div>

  <div class="cab"><span class="n">2 · Jornada, reajuste e rotina</span>
    <span class="q">o que a convenção obriga, autoriza e flexibiliza</span></div>
  <table class="rg">
__RG__
  </table>

  <div class="cab"><span class="n">3 · O que a convenção joga a favor</span>
    <span class="q">pontos que reduzem custo ou destravam a operação</span></div>
  <table class="fv">
__FV__
  </table>

  <div class="res">
    <div class="t">A conta da hora extra e o recesso de 22/12 a 05/01</div>
    <div class="x">No Grupo I a hora normal é <b>R$ 12,43</b> (piso ÷ 220); com os 65% da convenção,
      a hora extra vai a <b>R$ 20,52</b>, contra R$ 18,65 pela CLT. Do Grupo I para o Grupo II a
      diferença é de <b>R$ 785,96 por mês por pessoa</b>; para o Grupo III, <b>R$ 916,68</b> — é a
      classificação de cada função, e não o reajuste, que define o impacto na folha. Já o recesso
      são <b>9 dias úteis</b>, ou <b>79,2 horas</b> por colaborador CLT na escala de 8h48: com o
      banco de 1 ano da cláusula 46ª, a reposição vira <b>1h12 por dia ao longo de 66 dias
      úteis</b> — ou cerca de 10 sábados — em vez de um aperto concentrado.</div>
  </div>

  <div class="rodape"><span>Valvic Marcenaria · Vargas Decor Ltda</span>
    <span>Pontos de atenção · CCT SINDIMOV-MG × SINDMAR-MG 2026/2027 · __EMISSAO__</span></div>
</div>

<div class="sheet">
  <div class="topo">
    <div class="marca">valvic<small>Marcenaria</small></div>
    <div class="doc"><h1>Pontos de Atenção — CCT 2026/2027</h1>
      <div class="m">Leitura integral das 23 páginas e do termo aditivo · emitido em __EMISSAO__</div>
      <div class="f">Folha 2 de 2 · o que exige atenção e o que fazer agora</div></div>
  </div>

  <div class="cab"><span class="n">4 · Pontos de atenção</span>
    <span class="q">vermelho = resolver agora · âmbar = planejar</span></div>
  <div style="margin-top:3px">
__AT__
  </div>

  <div class="cab"><span class="n">5 · O que é complexo ajustar</span>
    <span class="q">exige decisão, não só execução</span></div>
  <div style="margin-top:5px">
__CP__
  </div>

  <div class="cab"><span class="n">6 · O que já está atendido ou é simples</span>
    <span class="q">a Valvic já pratica, ou resolve com um procedimento</span></div>
  <ul class="sp">
__SP__
  </ul>

  <div class="cab"><span class="n">7 · O que fazer agora</span>
    <span class="q">marcar o que foi concluído</span></div>
  <table class="ag">
__AG__
  </table>

  <div class="res">
    <div class="t">Ressalva</div>
    <div class="x">__RESSALVA__</div>
  </div>

  <div class="rodape"><span>Valvic Marcenaria · Vargas Decor Ltda</span>
    <span>Pontos de atenção · CCT SINDIMOV-MG × SINDMAR-MG 2026/2027 · __EMISSAO__</span></div>
</div>

</body>
</html>'''

print(HTML
      .replace('__CSS__', CSS)
      .replace('__GP__', GP).replace('__RG__', RG).replace('__AT__', AT)
      .replace('__FV__', FV).replace('__CP__', CP).replace('__SP__', SP)
      .replace('__AG__', AG)
      .replace('__ALERTA__', _m.ALERTA_TOPO).replace('__MAQUINISTA__', _m.MAQUINISTA)
      .replace('__RESSALVA__', _m.RESSALVA)
      .replace('__VIGENCIA__', _m.VIGENCIA).replace('__DATABASE__', _m.DATA_BASE)
      .replace('__EMISSAO__', _m.EMISSAO))
