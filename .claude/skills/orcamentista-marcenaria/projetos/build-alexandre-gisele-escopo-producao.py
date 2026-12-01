# -*- coding: utf-8 -*-
"""ALEXANDRE E GISELE — ESCOPO DE PRODUÇÃO (o escopo de venda sem valores)  [01/12/2026]

⭐ [Jonathan, 01/12/2026] sobre o `Valvic_Escopo_Venda_Gisele.pdf`: "mantenha apenas informações
   técnicas que influenciam a produção, sem valores".
⭐ SAEM: preço, número do orçamento, pagamento, garantia, a troca de valor pela cor, o endereço de
   cadastro e quem assina o contrato.
⭐ FICAM: obra, projeto e pranchas, prazos de medição e de entrega, os pontos de atenção, os itens
   com medida e ferragem, a estrutura, o que não fabricamos e o que falta definir.
⭐ Documento INTERNO, para a gestão e a produção: leva medida e especificação, nunca preço.
"""
import pathlib, subprocess, os, re, html

P = pathlib.Path(__file__).resolve().parent
E = lambda t: html.escape(str(t))

CLIENTE = 'Alexandre e Gisele'
OBRA = 'Alameda das Braúnas, 929 · Cond. Retiro do Chalé'
PROJETO = 'Arq. Ionah Pinho · Bancada gourmet Rev. 01 (out/26) · Lavanderia Rev. 00 (nov/26)'
LOCAL = 'Alexandre e Gisele · Reforma residência · Cond. Retiro do Chalé'
RODAPE = 'ESCOPO DE PRODUÇÃO · RETIRO DO CHALÉ · ALEXANDRE E GISELE'
ASSINATURA = '26/11/2026'

LEITURA = ('Leia cruzando com as pranchas da Arq. Ionah Pinho (MARCENARIA_ARM PISCINA 01 e 02 R01; '
           'MARCENARIA_ARM LAVANDERIA R00). <b>Onde esta lista divergir do projeto, não libere a produção:</b> '
           'registre e devolva ao comercial. Alteração de projeto só vale por escrito.')
ATENCAO = [
 ('Lavanderia toda em Frapê', 'Lavanderia inteira em <b>Frapê Matt, externo e interno</b>, definido com a cliente em '
  '26/11. A chamada da prancha ainda diz Cafelatte — <b>vale o Frapê</b>.'),
 ('Entrega conjunta', 'A lavanderia é fabricada e instalada <b>junto com o gourmet, na mesma data</b>. Não separar as cargas.'),
 ('Pedra é de terceiro', 'Bancadas de granito Branco Siena (gourmet e tanques), meia parede e apoio vertical em pedra são '
  'da marmoraria. Alinhar com ela a sequência: medição dos armários × instalação da pedra.'),
]
ITENS = [
 ('GOURMET', '01 · Armário em L sob a bancada gourmet', 'Ao lado da churrasqueira existente.', True),
 ('GOURMET', 'Medidas gerais', 'Em L: lado da meia parede 186 cm × 50 cm de profundidade; lado da cuba 165 cm × 60 cm. '
  'Altura do móvel 65 cm + sóculo 10 cm (85 cm com a pedra). Tudo confere na medição.', False),
 ('GOURMET', 'Gaveteiro (corte aa)', 'Módulo de 80 cm: dois gavetões de 25 cm + uma gaveta de 15 cm, corrediça oculta '
  'Hettich com amortecimento.', False),
 ('GOURMET', 'Canto do L', 'Portas de giro do canto com dobradiça 180° (módulo de 46 cm no corte aa e 25 + 50 cm no '
  'corte bb), prateleira interna.', False),
 ('GOURMET', 'Gavetão superior', 'Gavetão no módulo de 60 cm junto à meia parede, com prateleira abaixo (prancha 02, '
  'corte aa). Conferir interferência com o sifão da cuba.', False),
 ('GOURMET', 'Sob a cuba', 'Módulo de 90 cm: gaveta superior e porta basculante sob a cuba (32,5 + 32,5 cm). Recorte '
  'para sifão e registro.', False),
 ('GOURMET', 'Acabamento', 'Frentes MDF Cafelatte Matt (Arauco); caixaria e interno Frapê Matt (Arauco). Puxador cava '
  'com perfil de alumínio bronze em todas as frentes. Sóculo 10 cm.', False),
 ('LAVANDERIA', '02 · Armário sob a bancada da lavanderia', 'Fabricado e instalado junto com o gourmet.', True),
 ('LAVANDERIA', 'Medidas gerais', '166 cm × 60 cm (58 cm de caixa) · altura 68 cm + sóculo 10 cm (83 cm com a pedra). '
  'Dois módulos de 80 cm.', False),
 ('LAVANDERIA', 'Portas e interno', 'Quatro portas de giro de 41,5 cm, dobradiça Hettich com amortecimento · prateleira '
  'interna removível em cada módulo · passagem para o sifão dos dois tanques.', False),
 ('LAVANDERIA', 'Acabamento', 'Inteiro em MDF Frapê Matt (Arauco), externo e interno. Mesmo puxador cava com perfil '
  'bronze do gourmet.', False),
]
FERRAGENS = ('<b>Linha Hettich</b> · corrediça oculta com amortecimento e extração total nos gavetões e gavetas · '
             'dobradiça com amortecimento nas portas de giro · dobradiça 180° nas portas de canto do gourmet · '
             'articulador para a báscula sob a cuba · puxador cava com perfil de alumínio bronze (modelo da prancha: '
             'acaba a borda e fecha a lateral da frente).')
ESTRUTURA = ('MDF Arauco · <b>Cafelatte Matt</b> nas frentes do gourmet · <b>Frapê Matt</b> em caixaria e interno do '
             'gourmet e na lavanderia inteira (externo e interno) · caixaria 15 mm, fundos 6 mm, portas, frentes e '
             'prateleiras com vão acima de 70 cm em 18 mm · fita de borda no padrão de cada face · sóculo 10 cm. '
             '<b>Área molhada:</b> vedar bordas junto à cuba e aos tanques.')
FORA = ('<b>Pedra:</b> bancadas de granito Branco Siena (gourmet e lavanderia), meia parede e apoio vertical da bancada — '
        'marmoraria. <b>Metais e obra:</b> cuba, tanques, torneiras e metais, a churrasqueira existente, elétrica, '
        'hidráulica, iluminação, gesso e pintura. <b>Eletrodomésticos:</b> máquina e secadora da lavanderia.')
DEFINIR = [
 ('Cor da lavanderia', 'Definida: Frapê Matt externo e interno. Pedir à arquiteta a correção da chamada na prancha, '
  'que ainda indica Cafelatte.', '26/11/2026'),
 ('Executivo de marcenaria', 'O executivo é da Valvic e precisa ser aprovado pela cliente e pela Arq. Ionah Pinho antes do corte.', None),
 ('Pedra × marcenaria', 'Combinar com a marmoraria se a pedra entra antes ou depois dos armários, e o apoio vertical da '
  'bancada gourmet (em pedra) junto ao gaveteiro.', None),
 ('Hidráulica sob a cuba e tanques', 'Posição dos sifões, registros e esgoto na medição: define recortes do módulo da '
  'báscula e das prateleiras da lavanderia.', None),
 ('Dobradiça 180° no canto', 'Confirmar o modelo Hettich e o giro livre das portas de canto com o gaveteiro e o gavetão ao lado.', None),
 ('Medidas que fecham na medição', 'Comprimentos dos dois lados do L, altura sob a pedra (prancha: 75 cm do piso à pedra no '
  'gourmet; 78 cm na lavanderia), folga para a churrasqueira e vão entre paredes da lavanderia (166 cm).', None),
]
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
.lei{margin-top:2.6mm;border:1px solid var(--line);border-left:3px solid var(--gold);padding:2mm 3.4mm;font-size:7.2pt;color:var(--soft)}
.lei b{color:var(--ink)}
.att{margin-top:2.6mm;border:1.5px solid var(--gold);border-radius:3px;background:var(--paper);padding:2mm 3.4mm}
.att .e{font-size:5.8pt;letter-spacing:.24em;text-transform:uppercase;color:var(--gold);font-weight:700;margin-bottom:1.2mm}
.att .l{display:grid;grid-template-columns:34mm 1fr;gap:3mm;padding:1.1mm 0;border-top:1px solid var(--line);font-size:7.2pt;color:var(--soft)}
.att .l:first-of-type{border-top:none}
.att .l b{color:var(--ink)}
.prz{display:grid;grid-template-columns:1fr 1fr;gap:2.4mm;margin-top:2.6mm}
.prz>div{background:var(--navy);color:#fff;border-radius:3px;padding:2.4mm 4mm}
.prz .k{color:var(--gold-lt)}
.prz .v{font-family:'Cormorant Garamond',Georgia,serif;font-size:15pt;font-weight:700;line-height:1.1;margin-top:.8mm}
.prz .s{font-size:6.8pt;color:#D5D9E0;margin-top:.6mm}
.page>.ft:last-child{margin-top:auto}
tr.cab td{background:var(--cream)!important;font-weight:700}
"""
BOX = '<span class="box"></span>'
DATA_V = '___/___/______'
itens = ''.join((f'<tr class="cab"><td class="amb">{E(a)}</td><td colspan="2">{E(i)} <span style="font-weight:400;color:var(--soft)">· {E(s)}</span></td>'
                 f'<td class="ok">{BOX}</td></tr>') if cab else
                (f'<tr><td class="amb">{E(a)}</td><td class="it">{E(i)}</td><td class="sp">{E(s)}</td>'
                 f'<td class="ok">{BOX}</td></tr>') for a, i, s, cab in ITENS)
att = ''.join(f'<div class="l"><b>{E(k)}</b><div>{d}</div></div>' for k, d in ATENCAO)
defs = ''.join(f'<tr><td class="ok">{BOX}</td><td class="it">{E(k)}</td><td class="sp">{E(d)}</td>'
               f'<td class="def">{E(q) if q else DATA_V}</td></tr>' for k, d, q in DEFINIR)
n_amb = len({a for a, *_ in ITENS}); n_it = sum(1 for *_, c in ITENS if c)

def cab(folha):
    return (f'<div class="hd"><div class="lg">valvic<small>MARCENARIA</small></div>'
            f'<div class="r"><div class="t">Escopo de Produção</div><div class="s">{E(LOCAL)} · folha {folha} de 2</div></div></div>')
FT = f'<div class="ft"><span>Valvic Marcenaria · Vargas Decor LTDA</span><span>{E(RODAPE)}</span></div>'

HTML = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<title>Escopo de Produção · {E(CLIENTE)}</title>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;600;700&family=DM+Sans:wght@400;500;600;700&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<div class="page">
 {cab(1)}
 <div class="cards">
  <div><div class="k">Cliente</div><div class="v">{E(CLIENTE)}</div></div>
  <div><div class="k">Obra</div><div class="v">{E(OBRA)}</div></div>
  <div><div class="k">Projeto</div><div class="v">{E(PROJETO)}</div></div>
  <div><div class="k">Escopo</div><div class="v">{n_it} itens em {n_amb} ambientes · linha Hettich</div></div>
 </div>
 <div class="lei">{LEITURA}</div>
 <div class="att"><div class="e">Atenção · antes de cortar</div>{att}</div>
 <div class="prz">
  <div><div class="k">Medição técnica</div><div class="v">Até 7 dias corridos após a assinatura</div>
   <div class="s">Contrato assinado em {ASSINATURA}.</div></div>
  <div><div class="k">Entrega geral</div><div class="v">60 dias corridos da medição</div>
   <div class="s">Contados da medição — não da assinatura. Gourmet e lavanderia juntos.</div></div>
 </div>
 <div class="sec">1 · <b>Os {n_it} itens contratados</b>, ambiente por ambiente</div>
 <table><tr><th>Ambiente</th><th>Item</th><th>Especificação</th><th class="ok">OK</th></tr>{itens}</table>
 {FT}
</div>
<div class="page">
 {cab(2)}
 <div class="sec">2 · Ferragens, estrutura e o que não fabricamos</div>
 <div class="bl"><span class="h">Ferragens.</span> {FERRAGENS}</div>
 <div class="bl"><span class="h">Estrutura e chapas.</span> {ESTRUTURA}</div>
 <div class="bl"><span class="h">Não fabricamos.</span> {FORA}</div>
 <div class="sec">3 · A definir e a alinhar antes de liberar a produção</div>
 <table><tr><th class="ok">✓</th><th>O que</th><th>Condição</th><th>Definido em</th></tr>{defs}</table>
 <div class="sig">
  <div><div class="h">Comercial</div><div class="d">Repassado em ___/___/______</div></div>
  <div><div class="h">Gestão</div><div class="d">Recebido e conferido em ___/___/______</div></div>
  <div><div class="h">Produção</div><div class="d">Liberado em ___/___/______</div></div>
 </div>
 {FT}
</div>
</body></html>"""

# ── as travas ───────────────────────────────────────────────────────────
_t = re.sub(r'<[^>]+>', ' ', HTML.split('<body>')[1])
for _p in ('R$', 'Pagamento', 'Garantia', 'Orçamento 235', '8.300', '7.500', '4.150', 'Maestro', 'não assina', 'Alvim'):
    assert _p not in _t, f'⛔ não é informação de produção: {_p}'
assert not [c for c in '⭐⛔⚠' if c in _t], '⛔ marcação interna'
R = P / 'alexandre-gisele'
OUT = R / 'escopo-producao-alexandre-gisele.html'
OUT.write_text(HTML, encoding='utf-8')
PDF = R / 'Valvic_Escopo_Producao_Gisele.pdf'
subprocess.run(['node', str(P / 'render-pdf.js'), str(OUT), str(PDF)], check=True,
               env=dict(os.environ, NODE_PATH='/opt/node22/lib/node_modules'))
npg = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', str(PDF)], capture_output=True, text=True).stdout).group(1))
assert npg == 2, f'⛔ saiu com {npg} folhas'
print(f'{PDF.name} · {npg} folhas · {n_it} itens · {len(DEFINIR)} pontos a definir')
