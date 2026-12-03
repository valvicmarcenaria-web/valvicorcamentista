# -*- coding: utf-8 -*-
"""Monta a proposta da Jaqueline · Alphaville/MG em HTML (A4 paisagem).

Mesmo layout da proposta do ICA que a casa já usa: fundo escuro #241F1B, ouro
#9C7A3C, creme de tabela #F5EEDF, títulos em serifa e corpo em sans. Nenhum
dado de outro cliente entra aqui — só o formato.

⭐ O QUE É DIFERENTE NESTA PROPOSTA
   O executivo da BEJO não tem render em 3D: são 22 pranchas técnicas. Então as
   folhas de ambiente trazem a PRÓPRIA ELEVAÇÃO do executivo, recortada, que é
   exatamente o que foi orçado. É mais honesto do que uma imagem de catálogo, e
   diz ao cliente o que a concorrência não vai conseguir dizer.

   ⛔ As folhas das marcas NÃO levam desenho do projeto do cliente — essa foi a
   correção que o Jonathan pediu na proposta anterior.

Preços: projetos/jaqueline/itens.py   ·   Texto: projetos/jaqueline/texto.py
Imagens: recortes das elevações do executivo (ver IMG.md)

  python3 build-proposta.py <dir-das-imagens> <saida.html>
"""
import base64, os, sys, importlib.util

AQUI   = os.path.dirname(os.path.abspath(__file__))
IMGDIR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, 'img')
SAIDA  = sys.argv[2] if len(sys.argv) > 2 else os.path.join(AQUI, 'proposta-jaqueline.html')


def _carrega(nome):
    spec = importlib.util.spec_from_file_location(nome, os.path.join(AQUI, nome + '.py'))
    m = importlib.util.module_from_spec(spec); sys.modules[nome] = m
    spec.loader.exec_module(m); return m


orc = _carrega('itens')
txt = _carrega('texto')
AMB = txt.AMB

CLIENTE  = 'Jaqueline'
LOCAL    = 'Alphaville · Nova Lima/MG'
ARQ      = 'BEJO Arquitetura'
DATA     = 'Dezembro de 2026'
RODAPE   = 'VALVIC · JAQUELINE · ALPHAVILLE'
# ⭐ [Jonathan 03/12/2026] prazo de 120 dias e "pagamento conforme a proposta
#   da karylen": sinal de 20% na assinatura mais quatro parcelas de 20% em
#   60/90/120/150 dias.
#   ⚠ A ÚLTIMA PARCELA VENCE 30 DIAS DEPOIS DA ENTREGA, porque lá o prazo era
#     de 150 dias e aqui é de 120. É um argumento de venda forte — o cliente
#     paga a quinta parcela com o móvel já instalado e vistoriado — mas é
#     também 20% do contrato recebido depois de entregue. Se o Jonathan
#     preferir fechar no prazo, a escada vira 30/60/90/120.
PRAZO    = '120 dias corridos'
PARCELAS = [('Entrada, na assinatura do contrato', '20%'),
            ('60 dias após a assinatura',  '20%'),
            ('90 dias após a assinatura',  '20%'),
            ('120 dias após a assinatura', '20%'),
            ('150 dias após a assinatura', '20%')]
CAPA, FIM = 'e22', 'e19'   # capa: o closet fechado · contracapa: o mesmo closet por dentro

# ── confere que proposta e orçamento falam dos mesmos móveis ────────────────
for amb, d in AMB.items():
    no_orc = [k for k in orc.MOVEIS if orc.AMB[k] == amb]
    no_txt = [n for n, _ in d['itens']]
    if no_orc != no_txt:
        raise SystemExit('⛔ %s\n   orçamento: %s\n   proposta : %s'
                         % (amb, no_orc, no_txt))

TOT_B, TOT_H = orc.T_BLUM, orc.T_HAF
DIF = TOT_B - TOT_H
N_MOV = len(orc.MOVEIS)
N_CHAPA = sum(orc.C_BLUM['chapas'].values())
N_PECA  = sum(orc.C_BLUM['npc'].values())
N_GAV   = sum(orc.FERR[k]['corr'] for k in orc.MOVEIS)


def brl(v):
    return 'R$ ' + format(int(round(v)), ',d').replace(',', '.')


def b64(nome):
    with open(os.path.join(IMGDIR, nome + '.jpg'), 'rb') as f:
        return 'data:image/jpeg;base64,' + base64.b64encode(f.read()).decode()


CSS = """
*{margin:0;padding:0;box-sizing:border-box}
:root{--dark:#241F1B;--gold:#9C7A3C;--goldlt:#C6A567;--cream:#F5EEDF;
      --soft:#FAF7F1;--ink:#1C1916;--muted:#565351;--line:#E4E0D8}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:Arial,Helvetica,sans-serif;color:var(--ink);background:#555}
@page{size:297mm 210mm;margin:0}
.page{width:297mm;height:210mm;position:relative;overflow:hidden;background:#fff;
      page-break-after:always;break-after:page}
.page:last-child{page-break-after:auto}
.pad{position:absolute;left:18mm;right:18mm;top:14mm;bottom:17mm}
.eyebrow{font-size:8.5px;letter-spacing:.24em;text-transform:uppercase;color:var(--gold);
         font-weight:700}
.eyebrow.ln::after{content:"";display:block;width:30px;height:2px;background:var(--gold);
         margin-top:8px}
h1{font-family:Georgia,'Times New Roman',serif;font-weight:400;font-size:33px;
   line-height:1.14;color:var(--ink);letter-spacing:-.01em}
h2{font-family:Georgia,'Times New Roman',serif;font-weight:400;font-size:20px;line-height:1.25}
p{font-size:10.5px;line-height:1.68;color:var(--muted)}
.lead{font-size:10.5px;line-height:1.72;color:#3A3733}
.badge{position:absolute;top:0;right:0;background:var(--gold);color:#fff;font-size:8px;
       font-weight:700;letter-spacing:.2em;padding:9px 24px;z-index:3}
.foot{position:absolute;left:18mm;right:18mm;bottom:9mm;display:flex;
      justify-content:space-between;font-size:7.5px;letter-spacing:.2em;color:#A8A49C}
.note{background:var(--soft);border-left:3px solid var(--gold);padding:14px 18px}
.note h4{font-size:8px;letter-spacing:.22em;color:var(--gold);font-weight:700;
         text-transform:uppercase;margin-bottom:7px}
.note p{font-size:9.5px;line-height:1.65}
.note.alerta{border-left-color:#8A2E22}
.note.alerta h4{color:#8A2E22}

/* capa */
.cover{display:flex;height:100%}
.cover .txt{width:44%;background:var(--dark);padding:17mm 14mm;display:flex;
            flex-direction:column}
.cover .txt .brand{font-size:9px;letter-spacing:.42em;color:var(--goldlt);font-weight:700}
.cover h1{color:#F6F1E7;font-size:46px;line-height:1.08;margin-top:16mm}
.cover .sub{color:#CFC8BC;font-size:10.5px;line-height:1.6;margin-top:7mm}
.cover .grid{margin-top:auto;border-top:1px solid #4A413A;padding-top:7mm;
             display:grid;grid-template-columns:1fr 1fr;gap:6mm 8mm}
.cover .grid .k{font-size:7.5px;letter-spacing:.22em;color:var(--goldlt);font-weight:700}
.cover .grid .v{font-size:10px;color:#EDE7DC;margin-top:4px}
.cover .tag{font-size:7.5px;letter-spacing:.22em;color:#7E756B;margin-top:7mm}
.cover .ph{width:56%;background-size:cover;background-position:center}

/* cartões numerados */
.cards{display:grid;grid-template-columns:repeat(4,1fr);gap:7mm}
.cards .c{border:1px solid var(--line);padding:13px 15px}
.cards .c .n{font-family:Georgia,serif;font-size:19px;color:var(--goldlt);line-height:1}
.cards .c h3{font-size:10px;font-weight:700;margin:7px 0 7px;line-height:1.35}
.cards .c p{font-size:8.6px;line-height:1.6}

/* doze etapas */
.steps{display:grid;grid-template-columns:repeat(4,1fr);border-top:1.5px solid var(--gold);
       padding-top:8mm}
.steps>div{padding:0 7mm;border-left:1px solid var(--line)}
.steps>div:first-child{border-left:0;padding-left:0}
.steps>div:last-child{padding-right:0}
.steps .t{font-size:8px;letter-spacing:.22em;color:var(--gold);font-weight:700;
       text-transform:uppercase}
.steps .s{font-size:8.5px;color:#9A968E;margin:3px 0 7mm}
.steps .e{margin-bottom:6mm;position:relative}
.steps .e .k{font-size:7.5px;letter-spacing:.2em;color:var(--gold);font-weight:700;
       text-transform:uppercase}
.steps .e .nn{position:absolute;right:0;top:-3px;font-family:Georgia,serif;font-size:19px;
       color:var(--goldlt);line-height:1}
.steps .e h3{font-size:10px;font-weight:700;margin:3px 0 4px}
.steps .e p{font-size:8.6px;line-height:1.55}
.steps .e .nb{font-size:8px;line-height:1.5;color:#9A968E;border-left:2px solid var(--line);
       padding-left:7px;margin-top:5px}

/* índice */
.idx{display:grid;grid-template-columns:1fr 1fr;gap:0 10mm}
.idx .row{display:flex;gap:10px;padding:7px 0;border-bottom:1px solid var(--line);
       align-items:baseline}
.idx .row .n{font-family:Georgia,serif;font-size:13px;color:var(--goldlt);width:20px;flex:none}
.idx .row .m{font-size:10px;font-weight:700;width:48mm;flex:none}
.idx .row .d{font-size:8.5px;color:#9A968E;text-align:right;flex:1;line-height:1.45}

/* dois ambientes por página */
.duo{position:absolute;left:0;right:0;top:0;bottom:0;display:grid;
     grid-template-columns:1fr 1fr;gap:0}
.duo>section{position:relative;overflow:hidden;padding:0 0 9mm}
.duo>section+section{border-left:1px solid var(--line)}
.duo .ph{height:88mm;background-size:cover;background-position:center;position:relative}
.duo .ph .lbl{position:absolute;left:0;bottom:0;background:rgba(36,31,27,.88);color:#EDE7DC;
     font-size:7px;letter-spacing:.18em;padding:6px 13px;font-weight:700}
.duo .in{padding:7mm 11mm 0 11mm}
.duo>section+section .in{padding-left:11mm}
.duo .num{font-family:Georgia,serif;font-size:17px;color:var(--gold);line-height:1}
.duo h1{font-size:21px;margin:5px 0 5mm}
.duo ul{list-style:none}
.duo li{border-bottom:1px solid var(--line);padding:4px 0 4px 11px;position:relative;
     font-size:8px;line-height:1.46;color:var(--muted)}
.duo li:last-child{border-bottom:0}
.duo li::before{content:"";position:absolute;left:0;top:8px;width:3px;height:3px;
     background:var(--goldlt)}
.duo li b{color:var(--ink);font-weight:700}
.duo .note{margin-top:4mm;padding:9px 12px}
.duo .note h4{font-size:7px;margin-bottom:5px}
.duo .note p{font-size:7.6px;line-height:1.5}
.duo .mat{font-size:6.6px;letter-spacing:.14em;color:#A8A49C;line-height:1.65;
     margin-top:4mm;text-transform:uppercase}
.duo.tight .ph{height:76mm}
.duo.tight li{font-size:7.2px;line-height:1.38;padding:3px 0 3px 10px}
.duo.tight li::before{top:7px;width:3px;height:3px}
.duo.tight h1{font-size:19px;margin:4px 0 4mm}
.duo.tight .note{margin-top:3mm;padding:8px 11px}
.duo.tight .note p{font-size:7.1px;line-height:1.45}
.duo.tight .mat{font-size:6.2px;margin-top:3mm}
.duo .pg{position:absolute;right:11mm;bottom:3mm;font-size:7.5px;letter-spacing:.2em;
     color:#A8A49C}
.duo .pgl{position:absolute;left:11mm;bottom:3mm;font-size:7.5px;letter-spacing:.2em;
     color:#A8A49C}
.solo{display:flex;height:100%}
.solo .ph{width:57%;background-size:cover;background-position:center;position:relative}
.solo .ph .lbl{position:absolute;left:0;bottom:11mm;background:rgba(36,31,27,.88);color:#EDE7DC;
     font-size:8px;letter-spacing:.2em;padding:7px 16px;font-weight:700}
.solo .col{width:43%;padding:14mm 13mm 8mm 11mm;display:flex;flex-direction:column;
     overflow:hidden;position:relative}
.solo .num{font-family:Georgia,serif;font-size:21px;color:var(--gold);line-height:1}
.solo h1{font-size:26px;margin:6px 0 8mm}
.solo ul{list-style:none;flex:1}
.solo li{border-bottom:1px solid var(--line);padding:6px 0 6px 13px;position:relative;
     font-size:9px;line-height:1.55;color:var(--muted)}
.solo li:last-child{border-bottom:0}
.solo li::before{content:"";position:absolute;left:0;top:11px;width:4px;height:4px;
     background:var(--goldlt)}
.solo li b{color:var(--ink);font-weight:700}
.solo .mat{font-size:7px;letter-spacing:.15em;color:#A8A49C;line-height:1.7;margin-top:6mm;
     text-transform:uppercase}
.solo .cfoot{display:flex;justify-content:space-between;font-size:7.5px;letter-spacing:.2em;
     color:#A8A49C;margin-top:5mm;padding-top:4mm;border-top:1px solid var(--line)}

/* tabelas */
table{border-collapse:collapse;width:100%}
.tbl th{font-size:7.5px;letter-spacing:.2em;color:#8E8A82;font-weight:700;text-align:left;
        padding:0 0 7px;text-transform:uppercase}
.tbl th.r,.tbl td.r{text-align:right}
.tbl td{font-size:9.5px;padding:7px 0;border-bottom:1px solid var(--line);color:var(--ink)}
.tbl td.r{font-weight:700;background:var(--cream);padding-right:10px}
.tbl th.r{background:var(--cream);padding-right:10px;padding-top:7px}
.pay td{font-size:9.5px;padding:9px 0;border-bottom:1px solid var(--line);color:var(--ink)}
.pay td.r{text-align:right;color:var(--gold);font-weight:700}
.tot{font-family:Georgia,serif;font-size:28px;color:var(--ink);margin-top:3px}
.cmp td,.cmp th{padding:10px 12px;font-size:10px;border-bottom:1px solid var(--line)}
.cmp th{font-size:7.5px;letter-spacing:.2em;color:#8E8A82;font-weight:700;text-align:center}
.cmp .k{color:var(--muted);font-size:9.5px}
.cmp .a{background:var(--cream);text-align:center;font-weight:700}
.cmp .b{text-align:center}
.cmp .big{font-family:Georgia,serif;font-size:17px;font-weight:400}
.cmp .inv{font-family:Georgia,serif;font-size:17px;border-bottom:0;padding-top:14px}

/* blocos de condição */
.cond .b{border-bottom:1px solid var(--line);padding-bottom:5mm;margin-bottom:5mm}
.cond .b:last-child{border-bottom:0}
.cond .b .v{font-size:13px;color:var(--ink);margin:5px 0 4px}
.cond .b p{font-size:8.6px;line-height:1.6}
.fora h3{font-size:10px;font-weight:700;margin-bottom:4px}
.fora p{font-size:8.6px;line-height:1.6;margin-bottom:5mm}
.sign{position:absolute;left:0;right:0;bottom:0;display:grid;grid-template-columns:1fr 1fr;
      gap:16mm}
.sign div{border-top:1px solid var(--ink);padding-top:4mm;font-size:9.5px}

/* kpi e colunas */
.cols2{display:grid;grid-template-columns:1fr 1fr;gap:9mm}
.cols3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:9mm}
.kpi .n{font-family:Georgia,serif;font-size:38px;line-height:1;color:var(--ink)}
.kpi .l{font-size:7.5px;letter-spacing:.2em;color:var(--gold);font-weight:700;margin-top:6px;
        text-transform:uppercase}
/* folha de produto: tres colunas com imagem */
.prod{display:grid;grid-template-columns:1fr 1fr 1fr;gap:9mm;margin-top:6mm}
.prod .ims{display:flex;gap:3mm;height:43mm}
.prod .ims div{flex:1;background-size:cover;background-position:center;position:relative}
.prod .ims div span{position:absolute;right:5px;bottom:5px;color:#fff;font-size:7px;
     letter-spacing:.1em;text-shadow:0 1px 3px rgba(0,0,0,.6)}
.prod .cat{font-size:7.5px;letter-spacing:.22em;color:var(--gold);font-weight:700;
     text-transform:uppercase;margin-top:4.5mm}
.prod .nm{font-family:Georgia,serif;font-size:14px;margin:3px 0 3.5mm}
.prod ul{list-style:none}
.prod li{position:relative;padding:0 0 3mm 12px;font-size:8.2px;line-height:1.5;
     color:var(--muted)}
.prod li::before{content:"";position:absolute;left:0;top:6px;width:4px;height:4px;
     border:1px solid var(--goldlt);border-radius:50%}
.prod li b{color:var(--ink);font-weight:700}
.faixa{background:var(--dark);color:#EDE7DC;padding:5.5mm 9mm;display:grid;
     grid-template-columns:52mm 1fr;gap:9mm;align-items:start}
.faixa .kn{font-family:Georgia,serif;font-size:27px;color:var(--goldlt);line-height:1}
.faixa .kl{font-size:7.5px;letter-spacing:.2em;color:var(--goldlt);font-weight:700;
     margin-top:6px;text-transform:uppercase}
.faixa p{color:#CFC8BC;font-size:9px;line-height:1.6}
.faixa b{color:#F6F1E7}
.strip{position:absolute;left:0;right:0;bottom:0;display:grid;
       grid-template-columns:repeat(3,1fr);gap:6mm;height:40mm}
.strip div{background-size:cover;background-position:center;position:relative}
.strip div span{position:absolute;left:0;bottom:0;background:rgba(36,31,27,.85);color:#EDE7DC;
       font-size:7px;letter-spacing:.18em;padding:5px 11px;font-weight:700}

/* ── desenho técnico: cabe inteiro, nunca cortado ───────────────────────── */
.cover .ph.dw{background-color:#FAF7F1;background-size:contain;
     background-repeat:no-repeat;background-position:center}
.amb{position:absolute;left:0;right:0;top:0;bottom:0;display:flex;flex-direction:column}
.amb .dw{height:101mm;background-color:#FAF7F1;background-size:contain;
     background-repeat:no-repeat;background-position:center;position:relative;
     border-bottom:1px solid var(--line);flex:none}
.amb .dw .lbl{position:absolute;left:0;bottom:0;background:rgba(36,31,27,.88);
     color:#EDE7DC;font-size:7.5px;letter-spacing:.2em;padding:7px 16px;font-weight:700}
.amb .in{padding:8mm 18mm 0;flex:1;overflow:hidden}
.amb .num{font-family:Georgia,serif;font-size:17px;color:var(--gold);line-height:1}
.amb h1{font-size:26px;margin:4px 0 0}
.amb ul{list-style:none;margin-top:7mm}
.amb li{border-bottom:1px solid var(--line);padding:7px 0 7px 13px;position:relative;
     font-size:9.2px;line-height:1.62;color:var(--muted)}
.amb li:last-child{border-bottom:0}
.amb li::before{content:"";position:absolute;left:0;top:13px;width:3px;height:3px;
     background:var(--goldlt)}
.amb li b{color:var(--ink);font-weight:700}
.amb .mat{font-size:6.8px;letter-spacing:.15em;color:#A8A49C;line-height:1.7;
     margin-top:6mm;text-transform:uppercase}

/* barra de números da folha de abertura */
.kpibar{display:grid;grid-template-columns:repeat(5,1fr);gap:6mm;
     border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:8mm 0}
.kpibar .n{font-family:Georgia,serif;font-size:36px;line-height:1;color:var(--ink)}
.kpibar .l{font-size:7px;letter-spacing:.2em;color:var(--gold);font-weight:700;
     margin-top:5px;text-transform:uppercase}

/* investimento aberto móvel a móvel */
.tbl.inv td{padding:2.6px 0;font-size:8.4px}
.tbl.inv tr.sec td{padding-top:7px;padding-bottom:4px;font-size:10px;
     border-bottom:1.5px solid var(--gold)}
.tbl.inv tr.sec td:first-child{font-family:Georgia,serif;color:var(--goldlt)}
.tbl.inv td.it{padding-left:11mm;color:var(--muted)}
.tbl.inv tr.sub td{font-size:7.4px;letter-spacing:.06em;color:#9A968E;
     text-transform:uppercase;border-bottom:0;padding-bottom:5px}
.tbl.inv tr.sub td.r{color:var(--ink)}
.tbl.inv tr.tt td{padding-top:8px;font-size:11px;border-top:1.5px solid var(--ink);
     border-bottom:0}
.tbl.inv tr.tt td.r{font-size:12.5px}

/* quadro de ferragem por ambiente */
.ferq table{border-collapse:collapse;width:100%}
.ferq th{font-size:7px;letter-spacing:.2em;color:#8E8A82;font-weight:700;text-align:left;
     padding:0 0 7px;text-transform:uppercase;border-bottom:1px solid var(--line)}
.ferq th.c,.ferq td.c{text-align:center}
.ferq td{font-size:9.5px;padding:6px 0;border-bottom:1px solid var(--line);color:var(--muted)}
.ferq td.c{font-weight:700;color:var(--ink)}

/* folha de ambiente: cabeçalho, duas colunas de móveis, nota e materiais */
.amb .hd{display:flex;justify-content:space-between;align-items:flex-end}
.amb .bd{display:grid;grid-template-columns:1.25fr 1fr;gap:11mm;margin-top:8mm}
.amb .bd ul{margin-top:0}
.amb .note{padding:12px 15px}
.amb .note h4{font-size:7.5px;margin-bottom:6px}
.amb .note p{font-size:8.4px;line-height:1.6}
.amb .mat{margin-top:5mm}

/* índice em quatro cartões */
.idxc{display:grid;grid-template-columns:repeat(4,1fr);gap:7mm}
.idxc .ic{border-top:2px solid var(--gold);padding-top:6mm}
.idxc .ic .n{font-family:Georgia,serif;font-size:19px;color:var(--goldlt);line-height:1}
.idxc .ic h3{font-size:16px;font-weight:400;font-family:Georgia,serif;margin:5px 0 4mm}
.idxc .ic .ch{font-size:8.8px;line-height:1.6;color:var(--muted);
     padding-bottom:5mm;border-bottom:1px solid var(--line);min-height:20mm}
.idxc .ic ul{list-style:none;margin-top:4mm}
.idxc .ic li{font-size:9px;line-height:1.5;color:var(--ink);padding:0 0 4.5mm 11px;
     position:relative}
.idxc .ic li::before{content:"";position:absolute;left:0;top:5px;width:3px;height:3px;
     background:var(--goldlt)}
.idxc .ic .ft{font-size:7px;letter-spacing:.22em;color:var(--gold);font-weight:700;
     text-transform:uppercase;margin-top:3mm;padding-top:3mm;border-top:1px solid var(--line)}

/* índice de quatro ambientes: uma coluna, linha larga */
.idxw .row{display:flex;gap:12px;padding:9px 0;border-bottom:1px solid var(--line);
     align-items:baseline}
.idxw .row .n{font-family:Georgia,serif;font-size:15px;color:var(--goldlt);
     width:24px;flex:none}
.idxw .row .m{font-size:12px;font-weight:700;width:60mm;flex:none}
.idxw .row .d{font-size:9px;color:#9A968E;text-align:right;flex:1;line-height:1.5}
"""


def page(inner, cls='', foot=True, n=None):
    f = ('<div class="foot"><span>%s</span><span>%s</span></div>' % (RODAPE, n or '')) if foot else ''
    return '<div class="page %s">%s%s</div>\n' % (cls, inner, f)


P = []

# 01 · capa ──────────────────────────────────────────────────────────────────
P.append(page("""<div class="cover">
 <div class="txt">
  <div class="brand">VALVIC MARCENARIA</div>
  <h1>Jaqueline</h1>
  <div class="sub">Quatro ambientes, quinze móveis,<br>levantados prancha por prancha.</div>
  <div class="grid">
   <div><div class="k">PROJETO</div><div class="v">%s</div></div>
   <div><div class="k">LOCAL</div><div class="v">%s</div></div>
   <div><div class="k">CENÁRIOS</div><div class="v"><b>Blum</b> · Häfele</div></div>
   <div><div class="k">DATA</div><div class="v">%s</div></div>
  </div>
  <div class="tag">PROPOSTA DE MARCENARIA &nbsp;·&nbsp; VALVIC · VARGAS DECOR</div>
 </div>
 <div class="ph dw" style="background-image:url('%s')"></div>
</div>""" % (ARQ, LOCAL, DATA, b64(CAPA)), foot=False))

# 02 · o que este projeto pede ───────────────────────────────────────────────
P.append(page("""<div class="pad">
 <div class="eyebrow ln">O QUE ESTE PROJETO PEDE</div>
 <h1 style="margin-top:8mm">Quatro ambientes. Uma empresa só.</h1>
 <div class="cols2" style="margin-top:7mm">
  <p class="lead">Cozinha, espaço gourmet, quarto do casal e closet, num executivo só da
  %s — e, dentro dele, mais ofícios do que marcenaria: <b>doze folhas de vidro reflecta
  bronze</b> com perfil metálico, <b>espelho prata com LED embutido</b>, <b>pé metálico sob
  medida</b> e <b>iluminação em perfil</b> em três ambientes.</p>
  <p class="lead">Um projeto como este raramente se perde na marcenaria. Ele se perde na costura
  entre os ofícios, quando cada um chega com contrato próprio, prazo próprio e medida própria — e
  alguém tem de decidir quem espera quem. Esse alguém costuma ser o dono da casa. Aqui não há essa
  costura para fazer: <b>um contrato, uma data, um nome para chamar</b>.</p>
 </div>
 <div class="kpibar" style="margin-top:9mm">
  <div class="kpi"><div class="n">%d</div><div class="l">móveis</div></div>
  <div class="kpi"><div class="n">%d</div><div class="l">chapas de MDF</div></div>
  <div class="kpi"><div class="n">%d</div><div class="l">peças cortadas</div></div>
  <div class="kpi"><div class="n">%d</div><div class="l">caixas de gaveta</div></div>
  <div class="kpi"><div class="n">190</div><div class="l">ripas de 4 cm</div></div>
 </div>
 <div class="cols3" style="margin-top:9mm">
  <div><div class="eyebrow">MARCENARIA</div>
   <p style="margin-top:4mm;font-size:9.4px">Toda a caixaria, as frentes, as gavetas e o ripado, em <b>MDF
   Melamínico Fosco</b> de 18, 15 e 6 mm. São %d peças cortadas, furadas, fitadas e montadas na
   nossa fábrica antes de irem para a obra.</p></div>
  <div><div class="eyebrow">VIDRO, ESPELHO E METAL</div>
   <p style="margin-top:4mm;font-size:9.4px">As <b>doze folhas de reflecta bronze</b> do closet com perfil
   metálico, a tampa que abre para cima na penteadeira, o <b>espelho prata de 1,18 por 2,01</b> e
   o pé metálico das mesas de cabeceira. Tudo no mesmo contrato.</p></div>
  <div><div class="eyebrow">ILUMINAÇÃO</div>
   <p style="margin-top:4mm;font-size:9.4px">Quase <b>12 metros de LED em perfil</b>: 3000 K na cabeceira e no
   painel do quarto, 4000 K embutido no espelho da penteadeira. A fita, o perfil e a usinagem são
   nossos; o circuito é da elétrica.</p></div>
 </div>
 <h2 style="margin-top:11mm;max-width:200mm;color:#3A3733">E um só contrato, uma só data, uma só
 arquiteta responsável — do dia da medição ao dia em que você abre a primeira gaveta.</h2>
 <div class="note alerta" style="position:absolute;left:0;right:0;bottom:0">
  <h4>O QUE FOI ORÇADO — LEIA ANTES DOS NÚMEROS</h4>
  <p>As imagens deste caderno <b>são as próprias elevações do executivo da %s</b>, recortadas
  das pranchas. Não há render de 3D neste projeto, e não faria falta: <b>o orçamento foi levantado
  peça a peça sobre o detalhamento</b>, prancha por prancha, cota por cota — cada chapa, cada
  ferragem, cada metro de fita e cada serviço de vidro e de espelho entrando pelo nome. É o
  detalhamento que está precificado aqui, e é ele que será executado.</p>
 </div>
</div>""" % (ARQ, N_MOV, round(N_CHAPA), N_PECA, N_GAV, N_PECA, ARQ), n='02'))

# 03 · a empresa ─────────────────────────────────────────────────────────────
P.append(page("""<div class="pad">
 <div class="eyebrow ln">A VALVIC</div>
 <h1 style="margin-top:7mm">Fábrica própria, equipe própria, uma responsável</h1>
 <p class="lead" style="margin-top:6mm">Tudo o que este caderno lista entra no mesmo escopo, no
 mesmo contrato e na mesma data. Um interlocutor, uma data, uma responsabilidade.</p>
 <div class="cards" style="margin-top:9mm">
  <div class="c"><div class="n">01</div><h3>O projeto pede mais que marcenaria.</h3>
   <p>O executivo da %s pede vidro reflecta bronze com perfil metálico, espelho prata, pé
   metálico sob medida e iluminação em perfil — e nada disso é marcenaria. Tudo entra no nosso
   escopo e sai no mesmo contrato: uma só especificação, uma só medição, uma só data.</p></div>
  <div class="c"><div class="n">02</div><h3>A peça sai daqui conferida.</h3>
   <p>Detalhamento, programação, usinagem, montagem e conferência acontecem dentro da nossa
   fábrica. Cada módulo é montado aqui antes de ser embalado: porta regulada, gaveta corrida,
   acabamento visto de perto, com luz e com tempo. O que chega na obra chega para ser instalado,
   não para ser resolvido.</p></div>
  <div class="c"><div class="n">03</div><h3>Uma arquiteta responsável pelo projeto.</h3>
   <p>Do orçamento aprovado à entrega, o projeto tem uma arquiteta nossa como responsável. É ela
   quem lê o executivo prancha por prancha, leva as decisões técnicas até você, está na medição no
   local e segue as peças pela fábrica até o dia da instalação.</p></div>
  <div class="c"><div class="n">04</div><h3>O executivo de marcenaria é nosso.</h3>
   <p>Antes de cortar, a Valvic desenha. O projeto de interiores diz o que o ambiente precisa ser;
   o nosso executivo de marcenaria diz como cada móvel se constrói — estrutura, ferragem, sentido
   de abertura, passagem de fiação, folga de instalação. Ele é aprovado por você e pela %s, e
   é isso que a fábrica executa.</p></div>
 </div>
 <div class="note" style="position:absolute;left:0;right:0;bottom:0">
  <p>Na próxima folha, o caminho que o projeto percorre — etapa por etapa, até o dia em que ele
  está em uso.</p>
 </div>
</div>""" % (ARQ, ARQ), n='03'))

# 04 · as doze etapas ────────────────────────────────────────────────────────
ETAPAS = [
 ('PARTIDA', 'da decisão ao contrato', [
  ('DECISÃO', 'Aprovação', 'Escopo, padrão de MDF e cenário de ferragem definidos. Nada entra em '
   'produção sem essa decisão.', 'Escopo fechado, ambiente por ambiente.'),
  ('REGISTRO', 'Contrato', 'Contrato assinado, prazos e responsabilidades registrados. Tudo o que '
   'foi dito fica escrito.', 'Contrato e cronograma com datas.')]),
 ('ENGENHARIA', 'da obra ao arquivo de máquina', [
  ('PAREDE', 'Medição técnica', 'Nossa equipe mede a obra no local. O detalhamento passa a '
   'conversar com a parede real.', 'Medidas da obra construída, não do desenho.'),
  ('DESENHO', 'Detalhamento', 'Fechamos com você e com a %s cada decisão de execução antes de '
   'cortar nada.' % ARQ, 'Nenhuma decisão de execução em aberto.'),
  ('ARQUIVO', 'Programação', 'O detalhamento vira arquivo de máquina. O erro é corrigido na tela, '
   'não na chapa.', 'Plano de corte e usinagem programado.')]),
 ('FÁBRICA', 'onde o móvel nasce e é testado', [
  ('CORTE', 'Usinagem', 'Corte, furação, fresa e acabamento de borda. Tudo acontece dentro da '
   'nossa fábrica.', 'Peças prontas e identificadas, uma por uma.'),
  ('ENCAIXE', 'Montagem em fábrica', 'O móvel é montado aqui antes de ir para a obra. Problema de '
   'encaixe morre aqui.', 'Móvel montado e testado antes de sair.'),
  ('CHECKLIST', 'Conferência', 'Peça por peça contra o projeto: medida, cor, ferragem, sentido de '
   'abertura, luz.', 'Checklist assinado antes do carregamento.')]),
 ('ENTREGA', 'da nossa fábrica à sua casa', [
  ('CARGA', 'Transporte', 'Embalagem, carregamento e transporte são nossos, da nossa fábrica até a '
   'porta da sua casa. O móvel não troca de mão no caminho.',
   'Móvel embalado e carregado por quem o montou.'),
  ('PRUMO', 'Instalação', 'Equipe própria instala, nivela e regula. A obra recebe móvel pronto, '
   'não peça solta.', 'Móveis no lugar, nivelados e regulados.'),
  ('TESTE', 'Vistoria técnica', 'Com você, abrimos tudo: cada porta, cada gaveta, cada luz. Nada '
   'passa sem testar.', 'Ajustes finais feitos na sua frente.'),
  ('CASA', 'Entrega final', 'Ambiente limpo, móvel em uso e termo de garantia na sua mão. O '
   'projeto virou casa.', 'Termo de garantia emitido e assinado.')]),
]
cols, k = '', 0
for titulo, sub, etapas in ETAPAS:
    c = '<div><div class="t">%s</div><div class="s">%s</div>' % (titulo, sub)
    for key, nome, texto, nota in etapas:
        k += 1
        c += ('<div class="e"><div class="k">%s</div><div class="nn">%02d</div><h3>%s</h3>'
              '<p>%s</p><div class="nb">%s</div></div>') % (key, k, nome, texto, nota)
    cols += c + '</div>'
P.append(page("""<div class="pad">
 <div class="eyebrow ln">O CAMINHO DO SEU PROJETO</div>
 <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:7mm;
      margin-bottom:7mm">
  <h1>Doze etapas, um só responsável</h1>
  <p style="max-width:95mm;padding-bottom:4px">Da sua decisão até o projeto pronto são doze
  etapas — e nenhuma delas muda de dono.</p>
 </div>
 <div class="steps">%s</div>
</div>""" % cols, n='04'))

# 05 · índice ────────────────────────────────────────────────────────────────
blocos, nn = '', 0
for amb, d in AMB.items():
    nn += 1
    ks = [k for k in orc.MOVEIS if orc.AMB[k] == amb]
    mv = ''.join('<li>%s</li>' % n for n, _ in d['itens'])
    blocos += ("""<div class="ic"><div class="n">%02d</div><h3>%s</h3>
      <div class="ch">%s</div><ul>%s</ul>
      <div class="ft">%d móveis</div></div>""") % (nn, d['nome'], d['chamada'], mv, len(ks))
P.append(page("""<div class="pad">
 <div class="eyebrow ln">O QUE ESTÁ NESTE CADERNO</div>
 <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:7mm;
      margin-bottom:8mm">
  <h1>Quatro ambientes, %d móveis</h1>
  <p style="max-width:98mm;padding-bottom:4px">Cada folha a seguir traz a elevação do executivo,
  o que executamos ali e os materiais que entram.</p>
 </div>
 <div class="idxc">%s</div>
 <div class="note" style="position:absolute;left:0;right:0;bottom:0">
  <h4>O QUE NÃO ESTÁ NESTE ESCOPO</h4>
  <p><b>Pedra</b> — os tampos de cozinha, gourmet e closet saem da marmoraria, e a marcenaria
  entrega a caixaria pronta para recebê-los. <b>Eletrodomésticos</b> — forno, microondas,
  lava-louça e cooktop; o nicho é nosso, o aparelho não. <b>Elétrica</b> — fonte, driver, circuito
  e interruptor da iluminação; a fita, o perfil e a usinagem são nossos.</p>
 </div>
</div>""" % (N_MOV, blocos), n='05'))

# 06 a 09 · os quatro ambientes ──────────────────────────────────────────────
pg = 5
for amb, d in AMB.items():
    pg += 1
    lis = ''.join('<li><b>%s.</b> %s</li>' % (n.split(' · ')[-1], t) for n, t in d['itens'])
    P.append(page("""<div class="amb">
 <div class="dw" style="background-image:url('%s')"><div class="lbl">%s</div></div>
 <div class="in">
  <div class="hd" style="margin-top:1mm">
   <div><div class="num">%02d</div><h1>%s</h1></div>
   <p style="max-width:118mm;padding-bottom:3px">%s</p>
  </div>
  <div class="bd">
   <ul>%s</ul>
   <div>
    <div class="note"><h4>%s</h4><p>%s</p></div>
    <div class="mat">%s</div>
   </div>
  </div>
 </div>
</div>""" % (b64(d['img']), d['lbl'], pg-5, d['nome'], d['chamada'], lis,
             d['nota'][0], d['nota'][1], d['mat']), n='%02d' % pg))

# 10 · a ferragem — abertura, sem desenho do cliente ─────────────────────────
_lin = ''
for amb, d in AMB.items():
    ks = [k for k in orc.MOVEIS if orc.AMB[k] == amb]
    g = sum(orc.FERR[k]['corr'] for k in ks)
    db = sum(orc.FERR[k]['dobr'] for k in ks)
    _lin += ('<tr><td>%s</td><td class="c">%s</td><td class="c">%s</td>'
             '<td class="c">%s</td><td class="c">%s</td></tr>') % (
        d['nome'], g or '—', db or '—',
        sum(orc.FERR[k]['artic'] for k in ks) or '—',
        sum(orc.FERR[k]['cabide'] for k in ks) or '—')
FERQ = ('<table><tr><th>ONDE A FERRAGEM ESTÁ</th><th class="c">CAIXAS DE GAVETA</th>'
        '<th class="c">DOBRADIÇAS</th><th class="c">ARTICULADORES</th>'
        '<th class="c">CABIDEIROS</th></tr>%s</table>') % _lin
P.append(page("""<div class="pad">
 <div class="eyebrow ln">A DECISÃO QUE SOBRA</div>
 <h1 style="margin-top:7mm">Uma escolha, e ela não é de desenho</h1>
 <p class="lead" style="margin-top:6mm;max-width:215mm">O desenho está fechado, os padrões estão
 fechados, a fábrica e a equipe são as mesmas. O que sobra para decidir é a <b>ferragem de
 movimento</b> — a peça que você vai acionar dezenas de vezes por dia e nunca vai olhar. Ela não
 muda uma linha do projeto. Muda quantos anos o móvel abre e fecha do jeito que abriu no primeiro
 dia.</p>
 <div class="faixa" style="margin-top:8mm">
  <div><div class="kn">%d</div><div class="kl">caixas de gaveta</div></div>
  <p>Este é um projeto <b>dominado por gaveta</b>. São %d caixas sobre corrediça, da gaveta dupla
  da cozinha ao porta-joias da penteadeira. A corrediça é, de longe, a ferragem que mais trabalha
  aqui — e é ela que carrega a maior parte da diferença entre os dois cenários.</p>
 </div>
 <div class="cols3" style="margin-top:8mm">
  <div><div class="eyebrow">A DOBRADIÇA</div>
   <p style="margin-top:4mm">São <b>%d</b>, contando as três de cada folha de vidro do closet.
   Quando cansa, a porta desalinha, bate e para de fechar rente. O conserto é trocar — e trocar
   dobradiça de porta de vidro é trabalho de vidraceiro, não de chave de fenda.</p></div>
  <div><div class="eyebrow">A CORREDIÇA</div>
   <p style="margin-top:4mm">São <b>%d pares</b>. Quando cansa, a gaveta cai no fim do curso,
   range e deixa de fechar sozinha. Numa cozinha e num gourmet com essa quantidade de gaveta, é a
   ferragem que decide se o móvel envelhece bem.</p></div>
  <div><div class="eyebrow">O ARTICULADOR E O FECHO TOQUE</div>
   <p style="margin-top:4mm">São <b>2 articuladores</b> e <b>2 fechos toque</b>: o basculante da
   cozinha e a tampa em vidro da penteadeira. <b>Ficam Blum nos dois cenários</b> — a Häfele não
   tem equivalente cotado para eles, e não inventamos preço.</p></div>
 </div>
 <div class="ferq" style="margin-top:8mm">%s</div>
 <div class="note" style="position:absolute;left:0;right:0;bottom:0">
  <p>Nas duas folhas seguintes, o que cada marca é e o que ela entrega. A Valvic assina as duas, e
  recomenda a primeira.</p>
 </div>
</div>""" % (N_GAV, N_GAV, sum(orc.FERR[k]['dobr'] for k in orc.MOVEIS), N_GAV, FERQ), n='10'))

# 11 · Blum ──────────────────────────────────────────────────────────────────
P.append(page("""<div class="pad">
 <div class="eyebrow ln">PRIMEIRO CENÁRIO · RECOMENDADO</div>
 <h1 style="margin-top:6mm;font-size:30px"><b style="font-weight:700">Blum</b>. Austríaca, de 1952,
 e a referência do setor.</h1>
 <p class="lead" style="margin-top:5mm;max-width:215mm">A Blum fabrica em Höchst, na Áustria, e é
 a ferragem que a indústria usa como régua. O que a diferencia não é o catálogo: é o
 <b>amortecimento calibrado</b> e o <b>ensaio de 200.000 ciclos</b> — abrir e fechar duzentas mil
 vezes antes de o produto ir ao mercado. Em uso doméstico normal, isso é a vida inteira do móvel.</p>
 <div class="prod">
  <div><div class="cat">DOBRADIÇA</div><div class="nm">CLIP top BLUMOTION</div>
   <ul><li><b>200.000 ciclos</b> ensaiados pelo fabricante</li>
       <li>amortecimento <b>dentro</b> do corpo da dobradiça, sem peça aparente</li>
       <li>regulagem em três eixos, sem desmontar a porta</li>
       <li>clipe de engate rápido: a porta sai e volta sem ferramenta</li></ul></div>
  <div><div class="cat">SISTEMA DE GAVETA</div><div class="nm">MOVENTO</div>
   <ul><li>corrediça <b>oculta</b>, de extração total</li>
       <li>o fechamento é calibrado pelo <b>peso real</b> da gaveta</li>
       <li>trilho de aço com rolamento — a gaveta não cai no fim do curso</li>
       <li>é o que sustenta as <b>%d caixas</b> deste projeto</li></ul></div>
  <div><div class="cat">BÁSCULA E FECHO TOQUE</div><div class="nm">AVENTOS e TIP-ON</div>
   <ul><li>AVENTOS: o basculante da cozinha para em qualquer ângulo</li>
       <li>TIP-ON: abertura por toque, sem puxador, nas portas de fecho toque</li>
       <li><b>estes dois são Blum nos dois cenários</b> — veja a folha anterior</li></ul></div>
 </div>
 <div class="faixa" style="margin-top:7mm">
  <div><div class="kn">200.000</div><div class="kl">ciclos ensaiados</div></div>
  <p>É o número que a Blum publica e que a concorrência cita. Em uma gaveta de cozinha aberta
  <b>vinte vezes por dia</b>, duzentas mil aberturas são <b>mais de vinte e sete anos</b>. É por
  isso que a garantia que acompanha este cenário é de <b>30 anos</b> sobre a ferragem.</p>
 </div>
 <div class="cols3" style="margin-top:8mm">
  <div><div class="eyebrow">O QUE VOCÊ SENTE TODO DIA</div>
   <p style="margin-top:4mm">A gaveta sai inteira e volta sozinha nos últimos cinco centímetros,
   sem bater. A porta de 2,67 do closet para onde você soltou. É um movimento que não chama
   atenção — e é justamente por isso que ele funciona.</p></div>
  <div><div class="eyebrow">O QUE ACONTECE QUANDO CANSA</div>
   <p style="margin-top:4mm">Nenhuma ferragem é eterna. A diferença é <b>quando</b>. Dobradiça
   cansada desalinha a porta e ela passa a bater; corrediça cansada deixa a gaveta cair no fim do
   curso. Em um projeto com 40 caixas de gaveta, isso não acontece em um módulo só.</p></div>
  <div><div class="eyebrow">POR QUE RECOMENDAMOS</div>
   <p style="margin-top:4mm">Porque a parte cara deste projeto — a chapa, o ripado, o vidro, o
   espelho, a mão de obra — dura décadas. A ferragem é a peça mais barata do conjunto e a
   primeira a entregar. <b>Não vale economizar nela.</b></p></div>
 </div>
 <div class="note" style="position:absolute;left:0;right:0;bottom:0">
  <p>Produtos nomeados: <b>CLIP top BLUMOTION</b>, <b>MOVENTO</b>, <b>AVENTOS</b> e <b>TIP-ON</b>.
  A linha exata de cada módulo é definida no detalhamento executivo da marcenaria e anexada ao
  contrato.</p>
 </div>
</div>""" % N_GAV, n='11'))

# 12 · Häfele ────────────────────────────────────────────────────────────────
P.append(page("""<div class="pad">
 <div class="eyebrow ln">SEGUNDO CENÁRIO</div>
 <h1 style="margin-top:6mm;font-size:30px"><b style="font-weight:700">Häfele</b>. Alemã, de 1923,
 e ferragem de verdade.</h1>
 <p class="lead" style="margin-top:5mm;max-width:215mm">A Häfele é de Nagold, na Alemanha, e
 fornece ferragem de móvel no mundo inteiro desde 1923. É ferragem séria, com amortecimento, com
 extração total e com rede de assistência no Brasil. A diferença para a Blum não é entre
 <i>ferragem boa</i> e <i>ferragem ruim</i>: é de <b>quantos anos</b> o movimento continua sendo o
 do primeiro dia.</p>
 <div class="prod">
  <div><div class="cat">DOBRADIÇA</div><div class="nm">Häfele Metalla</div>
   <ul><li>amortecimento integrado, regulagem em três eixos</li>
       <li>engate rápido, como a concorrente</li>
       <li>linha madura, com peça de reposição no mercado brasileiro</li></ul></div>
  <div><div class="cat">SISTEMA DE GAVETA</div><div class="nm">Häfele Matrix Box</div>
   <ul><li>corrediça oculta de extração total, com amortecimento</li>
       <li>é aqui que mora a maior parte da diferença de preço entre os cenários</li>
       <li>sustenta as mesmas <b>%d caixas</b>, com a mesma geometria de móvel</li></ul></div>
  <div><div class="cat">O QUE NÃO MUDA</div><div class="nm">Báscula e fecho toque</div>
   <ul><li>o <b>articulador do basculante</b> e o da tampa da penteadeira seguem Blum</li>
       <li>o <b>fecho toque</b> das portas da cozinha segue Blum</li>
       <li>é um cenário honesto: dizemos o que muda e o que não muda</li></ul></div>
 </div>
 <div class="faixa" style="margin-top:7mm">
  <div><div class="kn">10</div><div class="kl">anos de garantia</div></div>
  <p>É a garantia que a Valvic assina neste cenário sobre a ferragem. <b>Não afirmamos número de
  ciclos para a Häfele</b>: o número da linha exata sai da ficha técnica do fabricante e será
  anexado ao contrato. Preferimos não publicar um número que não podemos sustentar.</p>
 </div>
 <div class="cols3" style="margin-top:8mm">
  <div><div class="eyebrow">O QUE VOCÊ GANHA</div>
   <p style="margin-top:4mm">O mesmo projeto, o mesmo padrão de MDF, a mesma fábrica e a mesma
   equipe, por <b>%s a menos</b>. Em móvel planejado, é raro conseguir uma diferença dessa
   ordem sem mexer no desenho — e aqui o desenho não muda uma linha.</p></div>
  <div><div class="eyebrow">DO QUE VOCÊ ABRE MÃO</div>
   <p style="margin-top:4mm">Dos <b>20 anos a mais de garantia</b> sobre a ferragem, e do número
   de ciclos publicado. A Häfele amortece, tem extração total e tem assistência — mas não publica
   o ensaio de 200.000 ciclos que a Blum publica.</p></div>
  <div><div class="eyebrow">QUANDO ESTE É O CENÁRIO CERTO</div>
   <p style="margin-top:4mm">Quando o orçamento precisa caber agora e o projeto não pode ser
   cortado. É melhor executar os quatro ambientes inteiros com ferragem Häfele do que executar
   dois com ferragem Blum e deixar o closet para depois.</p></div>
 </div>
 <div class="note" style="position:absolute;left:0;right:0;bottom:0">
  <p>Produtos nomeados: <b>Häfele Metalla</b> e <b>Häfele Matrix Box</b>. O desenho, os padrões de
  MDF, a fábrica, a equipe e a arquiteta responsável são <b>exatamente os mesmos</b> nos dois
  cenários.</p>
 </div>
</div>""" % (N_GAV, brl(DIF)), n='12'))

# 13 · o investimento ────────────────────────────────────────────────────────
rows = ''
nn = 0
for amb, d in AMB.items():
    nn += 1
    ks = [k for k in orc.MOVEIS if orc.AMB[k] == amb]
    rows += ('<tr class="sec"><td>%02d</td><td colspan="3"><b>%s</b></td></tr>') % (nn, d['nome'])
    for (nome, _), k in zip(d['itens'], ks):
        rows += ('<tr><td></td><td class="it">%s</td>'
                 '<td class="r">%s</td><td class="r">%s</td></tr>') % (
            nome, brl(orc.PV_BLUM[k]), brl(orc.PV_HAF[k]))
    rows += ('<tr class="sub"><td></td><td>subtotal · %s</td>'
             '<td class="r">%s</td><td class="r">%s</td></tr>') % (
        d['nome'], brl(sum(orc.PV_BLUM[k] for k in ks)),
        brl(sum(orc.PV_HAF[k] for k in ks)))
P.append(page("""<div class="pad">
 <div class="eyebrow ln">O INVESTIMENTO</div>
 <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:5mm;
      margin-bottom:5mm">
  <h1 style="font-size:28px">Móvel por móvel</h1>
  <p style="max-width:118mm;padding-bottom:3px;font-size:9.5px">Os dois cenários lado a lado,
  aberto peça por peça. Os valores incluem projeto executivo de marcenaria, medição, fabricação,
  transporte, instalação por equipe própria e vistoria técnica.</p>
 </div>
 <table class="tbl inv">
  <tr><th style="width:11mm"></th><th>MÓVEL</th><th class="r" style="width:33mm">BLUM</th>
      <th class="r" style="width:33mm">HÄFELE</th></tr>
  %s
  <tr class="tt"><td></td><td><b>TOTAL DA PROPOSTA</b></td>
   <td class="r">%s</td><td class="r">%s</td></tr>
 </table>
 <div class="note" style="position:absolute;left:0;right:0;bottom:0">
  <h4>POR QUE A DIFERENÇA NÃO É SÓ A FERRAGEM</h4>
  <p>Os dois cenários são <b>duas linhas do mesmo projeto</b>, cada uma com a sua garantia e a
  sua condição comercial — por isso móveis que não levam ferragem de movimento, como os painéis
  do quarto, também aparecem com valores diferentes. O desenho, o padrão de MDF, a fábrica e a
  equipe são os mesmos nos dois.</p>
 </div>
</div>""" % (rows, brl(TOT_B), brl(TOT_H)), n='13'))

# 14 · a decisão e a garantia ────────────────────────────────────────────────
P.append(page("""<div class="pad">
 <div class="eyebrow ln">A DECISÃO</div>
 <h1 style="margin-top:6mm">Os dois lado a lado</h1>
 <div class="cols2" style="margin-top:7mm">
  <table class="cmp">
   <tr><th></th><th>BLUM</th><th>HÄFELE</th></tr>
   <tr><td class="k">Dobradiça</td><td class="a">CLIP top BLUMOTION</td><td class="b">Metalla</td></tr>
   <tr><td class="k">Corrediça de gaveta</td><td class="a">MOVENTO</td><td class="b">Matrix Box</td></tr>
   <tr><td class="k">Báscula e fecho toque</td><td class="a">AVENTOS · TIP-ON</td>
       <td class="b">AVENTOS · TIP-ON</td></tr>
   <tr><td class="k">Ciclos publicados</td><td class="a">200.000</td>
       <td class="b">ficha técnica</td></tr>
   <tr><td class="k">Garantia da ferragem</td><td class="a big">30 anos</td>
       <td class="b big">10 anos</td></tr>
   <tr><td class="k">Desenho e padrões</td><td class="a">os mesmos</td><td class="b">os mesmos</td></tr>
   <tr><td class="k">Fábrica e equipe</td><td class="a">as mesmas</td><td class="b">as mesmas</td></tr>
   <tr><td class="k"><b>Investimento</b></td><td class="a inv">%s</td><td class="b inv">%s</td></tr>
  </table>
  <div>
   <div class="eyebrow">O TERMO DE GARANTIA</div>
   <h2 style="margin-top:4mm">O que a Valvic assina</h2>
   <div class="cond" style="margin-top:5mm">
    <div class="b"><div class="eyebrow">MARCENARIA</div><div class="v">5 anos</div>
     <p>Estrutura, montagem, acabamento de borda e instalação, contra defeito de fabricação.</p></div>
    <div class="b"><div class="eyebrow">FERRAGEM</div><div class="v">30 anos · Blum &nbsp;|&nbsp; 10 anos · Häfele</div>
     <p>Dobradiça, corrediça, articulador e fecho toque, no cenário contratado.</p></div>
    <div class="b"><div class="eyebrow">VIDRO, ESPELHO E METAL</div><div class="v">1 ano</div>
     <p>As doze folhas de reflecta bronze, o espelho da penteadeira, os perfis metálicos e o pé
     metálico das mesas de cabeceira, pela garantia do fornecedor, com a Valvic como interlocutora.</p></div>
   </div>
   <div class="note" style="margin-top:4mm">
    <h4>A RECOMENDAÇÃO DA VALVIC</h4>
    <p>Recomendamos o <b>cenário Blum</b>. Num projeto com <b>%d caixas de gaveta</b>, a corrediça
    é a peça que mais trabalha e a que decide se o móvel envelhece bem. A Valvic assina os dois —
    e executa os dois com o mesmo cuidado.</p>
   </div>
  </div>
 </div>
</div>""" % (brl(TOT_B), brl(TOT_H), N_GAV), n='14'))

# 15 · condições ─────────────────────────────────────────────────────────────
pay = ''.join('<tr><td>%s</td><td class="r">%s</td></tr>' % (t, p) for t, p in PARCELAS)
P.append(page("""<div class="pad">
 <div class="eyebrow ln">CONDIÇÕES</div>
 <h1 style="margin-top:6mm">Prazo, pagamento e o que fica de fora</h1>
 <div class="cols3" style="margin-top:8mm">
  <div class="cond">
   <div class="b"><div class="eyebrow">PRAZO DE ENTREGA</div><div class="v">%s</div>
    <p>Contados da assinatura do contrato e da aprovação do executivo de marcenaria. A medição no
    local acontece na primeira semana.</p></div>
   <div class="b"><div class="eyebrow">VALIDADE DESTA PROPOSTA</div><div class="v">30 dias</div>
    <p>Depois disso, os preços de chapa, ferragem e vidro são reconferidos antes de qualquer
    compromisso.</p></div>
   <div class="b"><div class="eyebrow">PADRÃO DE MDF</div><div class="v">Melamínico Fosco</div>
    <p>O executivo da %s traz o padrão como <b>a definir com a cliente</b>. Esta proposta está
    orçada no <b>Melamínico Fosco</b>; a escolha da cor acontece dentro dessa linha, sem alterar o
    valor. Padrão de outra linha é reorçado.</p></div>
  </div>
  <div>
   <div class="eyebrow">PAGAMENTO</div>
   <table class="pay" style="margin-top:5mm">%s</table>
   <div class="note" style="margin-top:6mm">
    <h4>O QUE ESTÁ INCLUÍDO</h4>
    <p>Projeto executivo de marcenaria, medição no local, fabricação em nossa fábrica, toda a
    ferragem do cenário contratado, o vidro reflecta bronze e o espelho com os seus perfis, a
    fita e o perfil de LED, o pé metálico das mesas de cabeceira, embalagem, transporte,
    instalação por equipe própria e vistoria técnica com você.</p>
   </div>
  </div>
  <div class="fora">
   <div class="eyebrow ln">O QUE NÃO ESTÁ INCLUÍDO</div>
   <div style="margin-top:5mm">
    <h3>Pedra</h3>
    <p>Os tampos de cozinha, do gourmet e da penteadeira saem da marmoraria. A marcenaria entrega
    a caixaria nivelada e pronta para recebê-los, e coordena a data.</p>
    <h3>Eletrodomésticos e cuba</h3>
    <p>Forno, microondas, lava-louça, cooktop, coifa e cuba. Os nichos estão dimensionados no
    executivo e são nossos; os aparelhos, não.</p>
    <h3>Elétrica e hidráulica</h3>
    <p>Fonte, driver, circuito, tomada e interruptor da iluminação; ponto de água e de esgoto. A
    fita de LED, o perfil e a usinagem são nossos.</p>
    <h3>Alvenaria, pintura e piso</h3>
    <p>Qualquer ajuste de parede, forro ou piso necessário para receber a marcenaria.</p>
   </div>
  </div>
 </div>
 <div class="sign" style="bottom:0">
  <div>%s &nbsp;·&nbsp; CONTRATANTE</div>
  <div>VALVIC MARCENARIA &nbsp;·&nbsp; VARGAS DECOR LTDA</div>
 </div>
</div>""" % (PRAZO, ARQ, pay, CLIENTE), n='15'))

# 16 · contracapa ────────────────────────────────────────────────────────────
P.append(page("""<div class="cover">
 <div class="ph dw" style="background-image:url('%s')"></div>
 <div class="txt" style="width:44%%">
  <div class="brand">VALVIC MARCENARIA</div>
  <h1 style="font-size:34px">Obrigada,<br>Jaqueline.</h1>
  <div class="sub">Quatro ambientes, %d móveis e um executivo lido prancha por prancha. Quando
  você decidir o cenário, a medição no local é o primeiro passo — e ela acontece na primeira
  semana.</div>
  <div class="grid">
   <div><div class="k">PRAZO</div><div class="v">%s</div></div>
   <div><div class="k">VALIDADE</div><div class="v">30 dias</div></div>
   <div><div class="k">RECOMENDADO</div><div class="v">Blum · %s</div></div>
   <div><div class="k">SEGUNDO CENÁRIO</div><div class="v">Häfele · %s</div></div>
  </div>
  <div class="tag">VALVIC · VARGAS DECOR LTDA &nbsp;·&nbsp; BELO HORIZONTE · MG</div>
 </div>
</div>""" % (b64(FIM), N_MOV, PRAZO, brl(TOT_B), brl(TOT_H)), foot=False))

html = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
        '<title>Proposta Valvic · Jaqueline · Alphaville</title>'
        '<style>%s</style></head><body>\n%s</body></html>' % (CSS, ''.join(P)))
with open(SAIDA, 'w', encoding='utf-8') as f:
    f.write(html)
print('%s  ·  %d páginas  ·  %.1f MB' % (SAIDA, len(P), len(html)/1e6))
print('   Blum %s   ·   Häfele %s' % (brl(TOT_B), brl(TOT_H)))
