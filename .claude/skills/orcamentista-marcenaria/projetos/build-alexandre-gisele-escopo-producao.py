# -*- coding: utf-8 -*-
"""ALEXANDRE E GISELE — ESCOPO DE PRODUÇÃO, EM UMA PÁGINA  [01/12/2026]

⭐ [Jonathan, 01/12/2026] 1ª rodada: "mantenha apenas informações técnicas que influenciam a produção, sem valores".
⭐ [Jonathan, 01/12/2026] 2ª rodada — o que o documento TEM de ter, e só isso: "cliente, arquiteto, projeto,
   linha, prazo, itens sem descrever minuciosamente, puxadores conforme projeto".
⛔ Sem preço, pagamento, garantia, medidas detalhadas, ferragem peça a peça, fora do escopo ou lista a definir.
"""
import pathlib, subprocess, os, re, html

P = pathlib.Path(__file__).resolve().parent
E = lambda t: html.escape(str(t))

CLIENTE = 'Alexandre e Gisele'
ARQUITETO = 'Arq. Ionah Pinho'
PROJETO = 'Bancada gourmet Rev. 01 (out/26) · Lavanderia Rev. 00 (nov/26)'
PRANCHAS = 'MARCENARIA_ARM PISCINA 01 e 02 R01 · MARCENARIA_ARM LAVANDERIA R00'
LINHA = 'Hettich'
LOCAL = 'Alexandre e Gisele · Cond. Retiro do Chalé'
RODAPE = 'ESCOPO DE PRODUÇÃO · RETIRO DO CHALÉ · ALEXANDRE E GISELE'
PRAZOS = [('Medição técnica', 'Até 7 dias corridos após a assinatura', 'Contrato assinado em 26/11/2026.'),
          ('Entrega', '60 dias corridos da medição', 'Gourmet e lavanderia na mesma entrega.')]
ITENS = [
 ('GOURMET', 'Armário em L sob a bancada gourmet',
  'Gaveteiro, portas de canto, gavetão e báscula sob a cuba · frentes Cafelatte Matt, caixaria e interno Frapê Matt (Arauco).'),
 ('LAVANDERIA', 'Armário sob a bancada da lavanderia',
  'Portas de giro com prateleira interna · todo em Frapê Matt (Arauco), externo e interno.'),
]
PUXADOR = 'Conforme projeto: puxador cava com perfil de alumínio bronze, em todas as frentes dos dois armários.'
CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
:root{--navy:#14233B;--gold:#B8913F;--gold-lt:#E2C98E;--ink:#1B1F27;--soft:#4A515E;--mut:#8A909B;
      --line:#DADDE2;--cream:#F6EEDB;--paper:#FFFDF8}
body{font-family:'DM Sans',system-ui,sans-serif;color:var(--ink);font-size:7.6pt;line-height:1.45}
.page{width:210mm;height:297mm;padding:9mm 12mm 7mm;display:flex;flex-direction:column;overflow:hidden}
.hd{display:flex;justify-content:space-between;align-items:flex-end;padding-bottom:2.6mm;
    border-bottom:2px solid var(--navy)}
.hd .lg{font-family:'Cormorant Garamond',Georgia,serif;font-size:21pt;font-weight:700;line-height:.9}
.hd .lg small{display:block;font-family:'DM Sans',sans-serif;font-size:5.6pt;letter-spacing:.42em;
    color:var(--gold);font-weight:700;margin-top:1.6mm}
.hd .r{text-align:right}
.hd .r .t{font-family:'Cormorant Garamond',Georgia,serif;font-size:16pt;font-weight:700;line-height:1}
.hd .r .s{font-size:6.4pt;color:var(--mut);margin-top:1.2mm}
.cards{display:grid;grid-template-columns:repeat(4,1fr);gap:2.4mm;margin-top:3.2mm}
.cards>div{border:1px solid var(--line);border-radius:2px;padding:2mm 2.6mm}
.k{font-size:5.4pt;letter-spacing:.2em;text-transform:uppercase;color:var(--mut);font-weight:600}
.cards .v{font-size:7.6pt;font-weight:700;margin-top:.8mm;line-height:1.3}
.prazo{margin-top:2.8mm;background:var(--navy);color:#fff;border-radius:3px;padding:2.8mm 5mm;
       display:flex;align-items:center;gap:7mm}
.prazo .k{color:var(--gold-lt);font-size:6.4pt;letter-spacing:.24em;white-space:nowrap}
.prazo .d{font-family:'Cormorant Garamond',Georgia,serif;font-size:30pt;font-weight:700;line-height:1;
          color:#fff;white-space:nowrap}
.prazo .t{font-size:7.6pt;color:#D5D9E0;line-height:1.5;border-left:1px solid rgba(255,255,255,.25);
          padding-left:6mm}
.prazo .t b{color:#fff}
.info{display:grid;grid-template-columns:.6fr 1.2fr 1.2fr;gap:2.4mm;margin-top:2.6mm}
.info>div{border:1px solid var(--line);border-left:3px solid var(--navy);padding:1.8mm 3mm}
.info .v{font-size:7.4pt;margin-top:.7mm}
.sec{margin-top:2.8mm;background:var(--navy);color:#fff;padding:1.8mm 3mm;font-size:6.6pt;
     letter-spacing:.24em;text-transform:uppercase;font-weight:600}
.sec b{color:var(--gold-lt);font-weight:600}
table{width:100%;border-collapse:collapse}
th{background:var(--navy);color:var(--gold-lt);font-size:5.4pt;letter-spacing:.2em;text-transform:uppercase;
   text-align:left;padding:1.4mm 2.4mm;font-weight:600}
td{padding:1.25mm 2.4mm;border-bottom:1px solid var(--line);vertical-align:top;font-size:7.2pt}
tr:nth-child(even) td{background:#F7F8FA}
td.amb{font-family:'DM Mono',ui-monospace,monospace;font-size:6.4pt;letter-spacing:.06em;white-space:nowrap}
td.it{font-weight:700;width:44mm}
td.sp{color:var(--soft)}
td.ok,th.ok{width:9mm;text-align:center}
td.n{width:7mm;font-family:'DM Mono',ui-monospace,monospace;color:var(--gold)}
td.dt,th.dt{width:26mm;white-space:nowrap}
td.dt{color:var(--mut)}
td.def{width:30mm;color:var(--mut);white-space:nowrap}
tr.fim td{background:var(--cream)!important;font-weight:700;border-bottom:none}
tr.fim td.dd{color:var(--ink);font-size:8.4pt}
tr.fim td.dt:not(.dd){font-weight:400}
.cr{table-layout:fixed}
.cr td.dt{font-size:6.6pt}
.box{width:3.2mm;height:3.2mm;border:1.2px solid var(--ink);border-radius:.6mm;display:inline-block}
.fer{display:flex;gap:2.4mm;margin-top:2.2mm}
.fer>div{flex:1;border:1px solid var(--line);border-left:3px solid var(--navy);padding:2mm 3.4mm;
         display:flex;align-items:baseline;gap:3mm}
.fer .v{font-family:'Cormorant Garamond',Georgia,serif;font-size:14pt;font-weight:700;line-height:1}
.bl{margin-top:2.2mm;border:1px solid var(--line);border-left:3px solid var(--navy);padding:2.2mm 3.4mm;
    font-size:7.2pt;color:var(--soft)}
.bl b{color:var(--ink)}
.bl .h{color:var(--ink);font-weight:700}
.at{margin-top:2.2mm;border:1.5px solid var(--gold);border-radius:3px;background:var(--paper);
    padding:2.2mm 3.4mm;font-size:7.2pt;color:var(--soft);display:grid;grid-template-columns:auto 1fr;
    gap:4mm;align-items:center}
.at .e{font-size:5.6pt;letter-spacing:.24em;text-transform:uppercase;color:var(--gold);font-weight:700;
       white-space:nowrap}
.at b{color:var(--ink)}
.sig{display:grid;grid-template-columns:repeat(3,1fr);gap:9mm;margin-top:auto;padding-top:4mm}
.sig>div{border-top:1px solid var(--ink);padding-top:1.4mm;text-align:center}
.sig .h{font-weight:700;font-size:7.4pt}
.sig .d{font-size:6.6pt;color:var(--soft)}
.ft{display:flex;justify-content:space-between;border-top:1px solid var(--line);margin-top:2.6mm;
    padding-top:2mm;font-size:5.6pt;letter-spacing:.14em;color:var(--mut);text-transform:uppercase}
"""

CSS += """
.page{height:auto;min-height:297mm}
.prz{display:grid;grid-template-columns:1fr 1fr;gap:2.4mm;margin-top:2.8mm}
.prz>div{background:var(--navy);color:#fff;border-radius:3px;padding:2.8mm 4.4mm}
.prz .k{color:var(--gold-lt)}
.prz .v{font-family:'Cormorant Garamond',Georgia,serif;font-size:17pt;font-weight:700;line-height:1.1;margin-top:.8mm}
.prz .s{font-size:7pt;color:#D5D9E0;margin-top:.8mm}
.pux{margin-top:2.4mm;border:1px solid var(--line);border-left:3px solid var(--gold);padding:2.6mm 3.6mm;font-size:8pt}
.pux b{display:block;font-size:5.6pt;letter-spacing:.22em;text-transform:uppercase;color:var(--gold);margin-bottom:.8mm}
td{font-size:7.8pt;padding:2.2mm 2.4mm}
.ft{margin-top:auto}
"""
BOX = '<span class="box"></span>'
cards = [('Cliente', CLIENTE), ('Arquiteto', ARQUITETO), ('Projeto', PROJETO), ('Linha', LINHA)]
cards = ''.join(f'<div><div class="k">{E(k)}</div><div class="v">{E(v)}</div></div>' for k, v in cards)
prz = ''.join(f'<div><div class="k">{E(k)}</div><div class="v">{E(v)}</div><div class="s">{E(s)}</div></div>' for k, v, s in PRAZOS)
itens = ''.join(f'<tr><td class="amb">{E(a)}</td><td class="it">{E(i)}</td><td class="sp">{E(s)}</td><td class="ok">{BOX}</td></tr>'
                for a, i, s in ITENS)
HTML = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<title>Escopo de Produção · {E(CLIENTE)}</title>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;600;700&family=DM+Sans:wght@400;500;600;700&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<div class="page">
 <div class="hd"><div class="lg">valvic<small>MARCENARIA</small></div>
  <div class="r"><div class="t">Escopo de Produção</div><div class="s">{E(LOCAL)} · folha 1 de 1</div></div></div>
 <div class="cards">{cards}</div>
 <div class="bl" style="margin-top:2.4mm"><span class="h">Pranchas.</span> {E(PRANCHAS)}</div>
 <div class="sec">Prazo</div>
 <div class="prz">{prz}</div>
 <div class="sec">Os {len(ITENS)} itens</div>
 <table><tr><th>Ambiente</th><th>Item</th><th>Especificação</th><th class="ok">OK</th></tr>{itens}</table>
 <div class="pux"><b>Puxadores</b>{E(PUXADOR)}</div>
 <div class="ft"><span>Valvic Marcenaria · Vargas Decor LTDA</span><span>{E(RODAPE)}</span></div>
</div>
</body></html>"""

# ── as travas ───────────────────────────────────────────────────────────
_t = re.sub(r'<[^>]+>', ' ', HTML.split('<body>')[1])
for _p in ('R$', 'Pagamento', 'Garantia', 'Orçamento', 'Maestro', 'não assina', 'Alvim', ' cm', 'A definir', 'Fora do escopo'):
    assert _p not in _t, f'⛔ fora do que o documento leva: {_p}'
assert not [c for c in '⭐⛔⚠' if c in _t], '⛔ marcação interna'
R = P / 'alexandre-gisele'
OUT = R / 'escopo-producao-alexandre-gisele.html'
OUT.write_text(HTML, encoding='utf-8')
PDF = R / 'Valvic_Escopo_Producao_Gisele.pdf'
subprocess.run(['node', str(P / 'render-pdf.js'), str(OUT), str(PDF)], check=True,
               env=dict(os.environ, NODE_PATH='/opt/node22/lib/node_modules'))
npg = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', str(PDF)], capture_output=True, text=True).stdout).group(1))
assert npg == 1, f'⛔ saiu com {npg} folhas'
print(f'{PDF.name} · 1 folha · {len(ITENS)} itens')
