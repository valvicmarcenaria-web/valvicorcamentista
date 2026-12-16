# -*- coding: utf-8 -*-
"""PROPOSTA DE UMA PÁGINA — duas portas pivotantes com marco [Jonathan, 16/12/2026]:
  "monte uma proposta de uma pagina orcando duas portas pivotantes de 100X210 cada,
   com puxadores em cava usinada no mdf. fechadura nao inclusa. Investimento: R$ 7.600
   prazo: 60 dias corridos pagamento: 50% + 50% em mdf melaminico fosco."

  Fotos: obras prontas da Valvic com porta e marco, tiradas do Drive (pasta
  img-portas-pivotantes/, já reduzidas). Nenhuma foto com cota.
⛔ Uma folha só · sem formação de preço (margem, custo, desconto) · medida só na
   linha de especificação, nunca no texto descritivo.
uso: python3 build-portas-pivotantes.py
"""
import os, re, base64, pathlib, subprocess, html
P = pathlib.Path(__file__).resolve().parent
OUT = P / 'portas-pivotantes'
IMGDIR = P / 'img-portas-pivotantes'
E = lambda t: html.escape(str(t))

C = dict(
    cliente='',                       # nome do cliente: não informado no pedido
    data='16 de dezembro de 2026',
    valor='R$ 7.600',
    prazo='60 dias corridos',
    pagto='50% + 50%',
    validade='5 dias',
)
FOTOS = sorted(IMGDIR.glob('*.jpg'))
IMG = ['data:image/jpeg;base64,' + base64.b64encode(f.read_bytes()).decode() for f in FOTOS]

band = ''.join(f'<div class="ph"><img src="{s}" alt=""></div>' for s in IMG)
para = f'<b>{E(C["cliente"])}</b><br>' if C['cliente'] else ''

HTML = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><title>Proposta · Portas pivotantes</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700&display=swap">
<style>
:root{{--ink:#211E1A;--soft:#6B6559;--mut:#9C9587;--line:#E4DFD3;--accent:#8A6B45;--accent-soft:#F1EAE0;}}
@page{{size:A4;margin:0;}}
*{{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact;}}
body{{margin:0;font-family:'DM Sans','Liberation Sans',Arial,sans-serif;color:var(--ink);font-size:10pt;line-height:1.5;}}
.page{{position:relative;width:210mm;height:297mm;padding:16mm 18mm 14mm;overflow:hidden;background:#fff;}}
p{{margin:0;}}
.hd{{display:flex;justify-content:space-between;align-items:flex-start;border-bottom:1.5px solid var(--ink);padding-bottom:6mm;margin-bottom:7mm;}}
.brand{{font-size:15pt;font-weight:700;letter-spacing:.02em;}}
.brand .dot{{color:var(--accent);}}
.brand-sub{{font-size:7.6pt;letter-spacing:.3em;color:var(--mut);margin-top:2px;text-transform:uppercase;}}
.hd .meta{{text-align:right;font-size:8.6pt;color:var(--soft);line-height:1.7;}}
.hd .meta b{{color:var(--ink);}}
.eyebrow{{font-size:8pt;letter-spacing:.22em;text-transform:uppercase;color:var(--accent);font-weight:700;}}
.h1{{font-size:21pt;font-weight:700;line-height:1.15;margin:2mm 0 3mm;letter-spacing:-.01em;}}
.lead{{font-size:9.8pt;color:var(--soft);max-width:160mm;}}
.spec{{display:inline-block;margin-top:3mm;font-size:8pt;letter-spacing:.12em;text-transform:uppercase;
  color:var(--ink);font-weight:700;border:1px solid var(--line);border-radius:4px;padding:1.2mm 3mm;}}
.band{{display:flex;gap:2.5mm;height:74mm;margin:6mm 0 6mm;}}
.band .ph{{flex:1;min-width:0;border-radius:5px;overflow:hidden;}}
.band img{{width:100%;height:100%;object-fit:cover;display:block;}}
.scope{{display:flex;gap:7mm;margin-bottom:6mm;}}
.scope .it{{flex:1;border-top:2px solid var(--ink);padding-top:3mm;}}
.scope .it .k{{font-size:10.5pt;font-weight:700;}}
.scope .it .d{{font-size:8.5pt;color:var(--soft);margin-top:1.5mm;line-height:1.5;}}
.inv{{display:flex;gap:6mm;align-items:stretch;}}
.inv-box{{flex:1.15;border:1.5px solid var(--ink);border-radius:8px;padding:5mm 7mm;}}
.inv-box .t{{font-size:7.6pt;letter-spacing:.18em;text-transform:uppercase;color:var(--mut);font-weight:700;}}
.inv-box .big{{font-size:28pt;font-weight:700;margin:2mm 0 1.5mm;}}
.inv-box .cap{{font-size:8.4pt;color:var(--soft);line-height:1.5;}}
.terms{{flex:1;display:flex;flex-direction:column;gap:3mm;}}
.term{{flex:1;border:1px solid var(--line);border-radius:6px;padding:2.6mm 4.4mm;}}
.term .k{{font-size:7.2pt;letter-spacing:.14em;text-transform:uppercase;color:var(--mut);font-weight:700;}}
.term .v{{font-size:11.5pt;font-weight:700;margin-top:1px;}}
.term .s{{font-size:7.6pt;color:var(--soft);line-height:1.4;}}
.note{{margin-top:5mm;padding-top:2.6mm;border-top:1px solid var(--line);font-size:8.2pt;color:var(--soft);line-height:1.55;}}
.note b{{color:var(--ink);}}
.sig{{display:flex;gap:14mm;margin-top:9mm;}}
.sig .ln{{flex:1;border-top:1px solid var(--ink);padding-top:1.6mm;font-size:7.8pt;color:var(--soft);}}
.pfoot{{position:absolute;left:18mm;right:18mm;bottom:10mm;display:flex;justify-content:space-between;font-size:7.4pt;
  color:var(--mut);letter-spacing:.08em;padding-top:2.4mm;border-top:1px solid var(--line);}}
</style></head>
<body><div class="page">
 <div class="hd">
  <div><div class="brand">valvic<span class="dot">.</span></div><div class="brand-sub">Marcenaria</div></div>
  <div class="meta">{para}Portas pivotantes com marco<br>{E(C['data'])}</div>
 </div>

 <div class="eyebrow">Proposta</div>
 <div class="h1">Duas portas pivotantes,<br>do marco à instalação.</div>
 <p class="lead">Portas de passagem sob medida em MDF melamínico fosco, com marco no mesmo
  acabamento e puxador em cava usinado na própria folha: uma superfície limpa, sem ferragem
  aparente, que gira sobre o eixo e some na parede quando fechada.</p>
 <div class="spec">Duas folhas · 100 × 210 cm cada</div>

 <div class="band">{band}</div>

 <div class="scope">
  <div class="it"><div class="k">Folha pivotante</div>
   <div class="d">Em MDF melamínico fosco, frente e verso no mesmo acabamento, com sistema
   pivotante de piso e teto e reforço interno contra empeno.</div></div>
  <div class="it"><div class="k">Marco</div>
   <div class="d">Em MDF no mesmo padrão das folhas, ajustado ao vão na obra, para que porta e
   marco leiam como uma peça só.</div></div>
  <div class="it"><div class="k">Puxador em cava</div>
   <div class="d">Usinado na própria folha do MDF: a mão encontra a pega e o olho não vê
   ferragem.</div></div>
 </div>

 <div class="inv">
  <div class="inv-box">
   <div class="t">Investimento total</div>
   <div class="big">{E(C['valor'])}</div>
   <div class="cap">Folhas, marcos, sistema pivotante, usinagem das cavas, transporte, montagem
   e instalação pela equipe própria Valvic.</div>
  </div>
  <div class="terms">
   <div class="term"><div class="k">Pagamento</div><div class="v">{E(C['pagto'])}</div>
    <div class="s">Entrada na assinatura · saldo na entrega</div></div>
   <div class="term"><div class="k">Prazo</div><div class="v">{E(C['prazo'])}</div>
    <div class="s">A partir da medição técnica no local</div></div>
   <div class="term"><div class="k">Acabamento</div><div class="v">MDF melamínico fosco</div>
    <div class="s">Padrão escolhido na cartela antes da produção</div></div>
  </div>
 </div>

 <div class="note"><b>Não incluso:</b> fechadura, arremates de obra civil, pintura e
  revestimento de parede. Medidas confirmadas na medição técnica.
  <b>Validade desta proposta:</b> {E(C['validade'])}.</div>

 <div class="sig"><div class="ln">Cliente</div><div class="ln">Valvic Marcenaria · Vargas Decor LTDA</div></div>

 <div class="pfoot"><span>valvic. marcenaria</span><span>Portas pivotantes · {E(C['data'])}</span></div>
</div></body></html>"""

# ── as travas ──────────────────────────────────────────────────────────
texto = re.sub(r'<[^>]+>', ' ', re.sub(r'data:image/[a-z]+;base64,[A-Za-z0-9+/=]+', '', HTML))
for t in ('margem', 'custo', 'desconto', 'Margem', 'Custo', 'Desconto', 'RT '):
    assert t not in texto, f'⛔ formação de preço na proposta: {t}'
assert texto.count('cm') == 1, '⛔ medida fora da linha de especificação'
assert IMG, '⛔ sem fotos em img-portas-pivotantes/'

OUT.mkdir(exist_ok=True)
out = OUT / 'proposta-portas-pivotantes.html'
out.write_text(HTML, encoding='utf-8')
pdf = out.with_suffix('.pdf')
subprocess.run(['node', str(P / 'render-pdf.js'), str(out), str(pdf)], check=True,
               env=dict(os.environ, NODE_PATH='/opt/node22/lib/node_modules'))
print(f'{pdf.name} · {len(FOTOS)} fotos · {pdf.stat().st_size // 1024} kB')
