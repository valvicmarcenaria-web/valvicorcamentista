# -*- coding: utf-8 -*-
"""Checklist de materiais + termo de responsabilidade — Lennon Fernandes Gonçalves.

Duas folhas A4: folha 1 é o checklist de materiais enviados, assinado na entrega;
folha 2 é o termo de responsabilidade pelos materiais e pelo serviço.

Editar os dados em dados-termo-lennon.py; o layout é aqui.

    python3 painel/gerar-termo-lennon.py > painel/termo-lennon.html
"""
import importlib.util, os

_d = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dados-termo-lennon.py')
_s = importlib.util.spec_from_file_location('dados_lennon', _d)
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)

NITENS = len(_m.MATERIAIS)

CSS = """
:root{ --navy:#0E2038; --navy2:#16314F; --gold:#C2A05A; --goldsoft:#d8bd80;
  --goldbg:#F6EDD6; --ink:#1b2733; --muted:#6c7785; --linha:#dfe4ea; --red:#B0413F; }
@page{ size:A4 portrait; margin:0 }
*{ box-sizing:border-box }
body{ margin:0; background:#8a8f96; font-family:'Inter',system-ui,sans-serif; color:var(--ink) }
.sheet{ width:210mm; height:297mm; margin:0 auto 6mm; background:#fff; position:relative;
  padding:11mm 12mm 9mm; display:flex; flex-direction:column;
  page-break-after:always; overflow:hidden }
.sheet:last-child{ page-break-after:auto; margin-bottom:0 }
@media print{ body{ background:#fff } .sheet{ margin:0; box-shadow:none } }

.topo{ display:flex; justify-content:space-between; align-items:flex-end;
  border-bottom:2px solid var(--navy); padding-bottom:5px; margin-bottom:9px }
.marca{ font-family:'Cormorant Garamond',serif; font-size:24px; font-weight:700;
  color:var(--navy); letter-spacing:.5px; line-height:1 }
.marca small{ display:block; font-family:'Inter',sans-serif; font-size:7px; font-weight:600;
  letter-spacing:2.4px; text-transform:uppercase; color:var(--gold); margin-top:3px }
.doc{ text-align:right }
.doc h1{ margin:0; font-family:'Cormorant Garamond',serif; font-size:19px; font-weight:600; color:var(--navy) }
.doc .m{ font-size:7.5px; color:var(--muted); letter-spacing:.4px; margin-top:2px }
.doc .f{ font-size:7px; font-weight:700; letter-spacing:1.6px; text-transform:uppercase;
  color:var(--gold); margin-top:3px }

.ident{ display:grid; gap:5px; margin-bottom:9px }
.ident.q4{ grid-template-columns:1.7fr 1fr 1.3fr 1fr }
.ident.q2{ grid-template-columns:1fr 1fr }
.ident .c{ border:1px solid var(--linha); border-top:2px solid var(--gold);
  border-radius:2px; padding:5px 8px }
.ident .r{ font-size:6.5px; letter-spacing:1.2px; text-transform:uppercase; color:var(--muted) }
.ident .v{ font-size:10px; font-weight:700; color:var(--navy); margin-top:2px }
.ident .v small{ display:block; font-weight:400; font-size:7.5px; color:var(--muted);
  letter-spacing:.2px; margin-top:1px }
.ident .v.b{ font-weight:400; color:#c3cad3; letter-spacing:1px }

.nota{ background:var(--goldbg); border-left:3px solid var(--gold); padding:5px 9px;
  font-size:8.3px; line-height:1.5; color:var(--navy2); margin-bottom:9px }
.nota .et{ display:block; font-size:6.5px; font-weight:700; letter-spacing:1.5px;
  text-transform:uppercase; color:var(--gold); margin-bottom:2px }

.cab{ background:var(--navy); color:#fff; border-radius:2px 2px 0 0; padding:4px 9px;
  display:flex; justify-content:space-between; align-items:center; margin-top:8px }
.cab .n{ font-size:8.5px; font-weight:700; letter-spacing:1.7px; text-transform:uppercase; color:var(--goldsoft) }
.cab .q{ font-size:7px; color:#b9c3cf; letter-spacing:.5px }

table.tb{ width:100%; border-collapse:collapse; font-size:9.5px }
table.tb th{ background:var(--navy2); color:var(--goldsoft); font-size:6.5px; font-weight:600;
  letter-spacing:.8px; text-transform:uppercase; padding:4px 7px; text-align:left }
table.tb td{ border-bottom:1px solid var(--linha); padding:5px 7px; vertical-align:middle }
table.tb tr.it:nth-child(even) td{ background:#fafbfc }
.cx{ display:inline-block; width:13px; height:13px; border:1.4px solid var(--navy); border-radius:2px }
.it b{ font-weight:600; color:var(--navy) }
.esp{ font-size:7.5px; color:var(--muted); display:block; margin-top:1px }
.qt{ font-family:'JetBrains Mono',monospace; font-size:9.5px; font-weight:700; color:var(--navy) }
.nu{ font-family:'JetBrains Mono',monospace; font-size:8px; color:var(--muted) }
.pt i{ display:block; border-bottom:1px dotted #b6bfc9; height:12px }

ol.cl{ margin:7px 0 0; padding-left:0; list-style:none; counter-reset:c }
ol.cl li{ counter-increment:c; position:relative; padding-left:27px; margin-bottom:9px;
  font-size:9.8px; line-height:1.55; color:var(--ink) }
ol.cl li::before{ content:counter(c); position:absolute; left:0; top:1px;
  width:18px; height:18px; border-radius:2px; background:var(--navy); color:var(--goldsoft);
  font-family:'JetBrains Mono',monospace; font-size:9px; font-weight:700;
  display:flex; align-items:center; justify-content:center }
ol.cl .t{ font-weight:700; color:var(--navy) }

.decl{ border:1px solid var(--linha); border-left:3px solid var(--navy); border-radius:2px;
  padding:7px 10px; margin-top:11px; font-size:9.2px; line-height:1.5; color:var(--navy2) }
.campos{ display:grid; grid-template-columns:1fr 1fr 1fr; gap:6px; margin-top:9px }
.campos .c{ border:1px solid var(--linha); border-radius:2px; padding:5px 8px }
.campos .r{ font-size:6.5px; letter-spacing:1.2px; text-transform:uppercase; color:var(--muted) }
.campos .v{ font-size:10px; color:#c3cad3; letter-spacing:1px; margin-top:3px }

.fim{ margin-top:auto; padding-top:11px; display:grid; grid-template-columns:1fr 1fr; gap:24px }
.fim > div{ border-top:1px solid var(--ink); padding-top:4px; text-align:center }
.fim .n{ font-size:8.5px; font-weight:700; color:var(--navy) }
.fim .s{ font-size:7px; color:var(--muted); margin-top:1px }
.test{ margin-top:13px; display:grid; grid-template-columns:1fr 1fr; gap:24px }
.test > div{ border-top:1px solid #9aa4b0; padding-top:4px; text-align:center }
.test .n{ font-size:7.5px; font-weight:600; color:var(--muted); letter-spacing:.5px }
.local{ margin-top:11px; font-size:8.3px; color:var(--ink) }
.rodape{ margin-top:9px; border-top:1px solid var(--linha); padding-top:4px;
  display:flex; justify-content:space-between; font-size:6.5px; color:var(--muted);
  letter-spacing:.5px; text-transform:uppercase }
"""

ITENS = '\n'.join(
    f'<tr class="it"><td style="width:26px"><span class="cx"></span></td>'
    f'<td style="width:20px" class="nu">{i:02d}</td>'
    f'<td><b>{it}</b>{f"<span class=esp>{esp}</span>" if esp else ""}</td>'
    f'<td style="width:72px" class="qt">{qt}</td>'
    f'<td style="width:96px" class="pt"><i></i></td></tr>'
    for i, (it, esp, qt) in enumerate(_m.MATERIAIS, 1))

def _vazias(n):
    return '\n'.join(
        '<tr class="it"><td style="width:26px"><span class="cx"></span></td>'
        '<td class="pt" colspan="2"><i></i></td>'
        '<td style="width:72px" class="pt"><i></i></td>'
        '<td style="width:96px" class="pt"><i></i></td></tr>'
        for _ in range(n))

EXTRA = _vazias(_m.LINHAS_EXTRA)
SOBRA = _vazias(_m.LINHAS_SOBRA)

CLAUS = '\n'.join(
    f'<li><span class="t">{t}.</span> {x}</li>' for t, x in _m.CLAUSULAS)

HTML = '''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>Materiais e termo de responsabilidade — Lennon Fernandes Gonçalves</title>
__FONTES__
<style>__CSS__</style>
</head>
<body>

<!-- ───────────────────────── FOLHA 1 · CHECKLIST ───────────────────────── -->
<div class="sheet">
  <div class="topo">
    <div class="marca">valvic<small>Marcenaria</small></div>
    <div class="doc"><h1>Checklist de Materiais Enviados</h1>
      <div class="m">Conferir item a item no ato da entrega · emitido em __EMISSAO__</div>
      <div class="f">Folha 1 de 2</div></div>
  </div>

  <div class="ident q4">
    <div class="c"><div class="r">Prestador de serviço</div>
      <div class="v">__PRESTADOR__<small>CPF __CPF__</small></div></div>
    <div class="c"><div class="r">Projeto</div>
      <div class="v">__CLIENTE__<small>projeto nº __NPROJETO__</small></div></div>
    <div class="c"><div class="r">Ambiente</div>
      <div class="v">__AMBIENTE__<small>__AMB_FICHA__</small></div></div>
    <div class="c"><div class="r">Data da entrega</div><div class="v b">___/___/______</div></div>
  </div>

  <div class="nota"><span class="et">Item pendente de envio</span>__PENDENTE__</div>

  <div class="cab"><span class="n">Materiais entregues · __NITENS__ itens</span>
    <span class="q">marcar ao conferir · anotar divergência na coluna da direita</span></div>
  <table class="tb">
    <tr><th style="width:26px">✓</th><th style="width:20px">#</th><th>Material</th>
      <th style="width:72px">Quantidade</th><th style="width:96px">Divergência</th></tr>
__ITENS__
  </table>

  <div class="cab"><span class="n">Material acrescentado na entrega</span>
    <span class="q">o que for enviado além da lista entra aqui</span></div>
  <table class="tb">
    <tr><th style="width:26px">✓</th><th colspan="2">Material</th>
      <th style="width:72px">Quantidade</th><th style="width:96px">Observação</th></tr>
__EXTRA__
  </table>

  <div class="cab"><span class="n">Devolução de sobras</span>
    <span class="q">preencher na entrega do serviço · cláusula 5 do termo</span></div>
  <table class="tb">
    <tr><th style="width:26px">✓</th><th colspan="2">Material devolvido</th>
      <th style="width:72px">Quantidade</th><th style="width:96px">Recebido por</th></tr>
__SOBRA__
  </table>

  <div class="fim">
    <div><div class="n">Valvic Marcenaria</div><div class="s">Quem entregou · __EMPRESA_CURTA__</div></div>
    <div><div class="n">__PRESTADOR__</div><div class="s">Recebi os materiais acima, conferidos item a item</div></div>
  </div>

  <div class="rodape"><span>Valvic Marcenaria · Vargas Decor Ltda · CNPJ __CNPJ__</span>
    <span>Checklist de materiais · __AMBIENTE__ · __CLIENTE__</span></div>
</div>

<!-- ───────────────────────── FOLHA 2 · TERMO ───────────────────────── -->
<div class="sheet">
  <div class="topo">
    <div class="marca">valvic<small>Marcenaria</small></div>
    <div class="doc"><h1>Termo de Responsabilidade</h1>
      <div class="m">Materiais recebidos e serviço prestado · emitido em __EMISSAO__</div>
      <div class="f">Folha 2 de 2</div></div>
  </div>

  <div class="ident q2">
    <div class="c"><div class="r">Contratante</div>
      <div class="v">__EMPRESA__<small>CNPJ __CNPJ__</small></div></div>
    <div class="c"><div class="r">Prestador de serviço</div>
      <div class="v">__PRESTADOR__<small>CPF __CPF__</small></div></div>
  </div>

  <div class="cab"><span class="n">Cláusulas</span>
    <span class="q">leia antes de assinar</span></div>
  <ol class="cl">
__CLAUS__
  </ol>

  <div class="decl">__DECLARACAO__</div>

  <div class="campos">
    <div class="c"><div class="r">Data de entrega dos materiais</div><div class="v">___/___/______</div></div>
    <div class="c"><div class="r">Prazo de conclusão do serviço</div><div class="v">___/___/______</div></div>
    <div class="c"><div class="r">Valor combinado do serviço</div><div class="v">R$ _______________</div></div>
  </div>

  <div class="local">Belo Horizonte, ______ de ___________________ de __________.</div>

  <div class="fim">
    <div><div class="n">__EMPRESA_CURTA__</div><div class="s">CNPJ __CNPJ__ · contratante</div></div>
    <div><div class="n">__PRESTADOR__</div><div class="s">CPF __CPF__ · prestador de serviço</div></div>
  </div>
  <div class="test">
    <div><div class="n">Testemunha · nome e CPF</div></div>
    <div><div class="n">Testemunha · nome e CPF</div></div>
  </div>

  <div class="rodape"><span>Valvic Marcenaria · Vargas Decor Ltda</span>
    <span>Termo de responsabilidade · __AMBIENTE__ · __CLIENTE__ · __EMISSAO__</span></div>
</div>

</body>
</html>'''

out = (HTML
  .replace('__CSS__', CSS)
  .replace('__ITENS__', ITENS).replace('__EXTRA__', EXTRA).replace('__SOBRA__', SOBRA)
  .replace('__CLAUS__', CLAUS).replace('__DECLARACAO__', _m.DECLARACAO)
  .replace('__NITENS__', str(NITENS)).replace('__PENDENTE__', _m.PENDENTE)
  .replace('__EMPRESA_CURTA__', 'Vargas Decor Ltda')
  .replace('__EMPRESA__', _m.EMPRESA).replace('__CNPJ__', _m.CNPJ)
  .replace('__PRESTADOR__', _m.PRESTADOR).replace('__CPF__', _m.CPF)
  .replace('__CLIENTE__', _m.CLIENTE).replace('__NPROJETO__', _m.NPROJETO)
  .replace('__AMBIENTE__', _m.AMBIENTE).replace('__AMB_FICHA__', _m.AMB_FICHA)
  .replace('__EMISSAO__', _m.EMISSAO))

print(out)
