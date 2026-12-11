# -*- coding: utf-8 -*-
"""Proposta do [656] Apartamento Ceará · Bruno e Ana Lúcia — A4 paisagem, HTML.

⭐⭐ ESTE ARQUIVO SEGUE PÁGINA A PÁGINA O CADERNO DA KARYLEN, que é o padrão da
   casa, pelo caminho já validado na proposta da Jaqueline. Mesmos blocos,
   mesma ordem, mesmas classes de CSS:

     capa (.cover) · abertura com foto sangrada (.hero) · quatro cartões
     (.cards) · doze etapas (.steps) · quem responde · índice (.idx) ·
     DOIS AMBIENTES POR PÁGINA (.duo) · a ferragem · folha de produto
     (.prod + .faixa) · investimento (.tbl + .strip) · decisão e garantia
     (.cmp) · condições (.cond + .sign) · contracapa

   ⛔ Não se inventa layout aqui. Na Jaqueline eu inventei (.amb, .idxc,
     .kpibar) e o Jonathan devolveu: *"vc nao esta montando a proposta
     conforme o padrao"*.

⭐ A DIFERENÇA PARA A JAQUELINE: aquele executivo não tinha render, e as
   imagens eram elevações com a classe `.dw`. Estas 22 pranchas TÊM RENDER 3D
   em quase todos os ambientes — a foto entra sangrada, como no caderno
   original. Só o CLOSET não tem render: lá entra a elevação, com `.dw`.

[Jonathan 11/12/2026] "pode montar a proposta · 120 a 150 dias de entrega ·
pagamento: Entrada de 20% mais 4 de 20% 60/90/120/150 · monte apenas na Blum."

Preços: projetos/656-ceara/itens.py (cenário BLUM, MC 40%, RT de 10% já dentro)
Texto:  projetos/656-ceara/texto.py
Imagens: renders recortados das 22 pranchas (ver scratchpad/recorta.sh)

  python3 build-proposta.py <dir-das-imagens> <saida.html>
"""
import base64, os, re, sys, importlib.util

AQUI   = os.path.dirname(os.path.abspath(__file__))
IMGDIR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, 'img')
SAIDA  = sys.argv[2] if len(sys.argv) > 2 else os.path.join(AQUI, 'proposta-jaqueline.html')


def _carrega(nome):
    spec = importlib.util.spec_from_file_location(nome, os.path.join(AQUI, nome + '.py'))
    m = importlib.util.module_from_spec(spec); sys.modules[nome] = m
    spec.loader.exec_module(m); return m


orc = _carrega('itens')
txt = _carrega('texto')
# ⭐ [Jonathan 11/12] escopo reduzido a sete ambientes (ver ESCOPO em itens.py).
#   O texto.py mantém os doze; a proposta leva só os que o orçamento tem.
AMB   = {k: v for k, v in txt.AMB.items() if k in orc.ESCOPO}
ORDEM = [a for a in orc.ESCOPO if a in AMB]

CLIENTE  = 'Bruno e Ana Lúcia'
LOCAL    = 'Funcionários · Belo Horizonte/MG'
ARQ      = 'Dubal Arquitetura e Design'
DATA     = 'Dezembro de 2026'
RODAPE   = 'VALVIC · APARTAMENTO CEARÁ · BRUNO E ANA LÚCIA'
# ⭐ [Jonathan 11/12/2026] "120 a 150 dias de entrega · Entrada de 20% mais 4
#   de 20% 60/90/120/150."
#   ⚠ A ÚLTIMA PARCELA PODE VENCER DEPOIS DA ENTREGA: o prazo é de 120 a 150
#     dias e a quinta parcela cai aos 150. Se a obra fechar em 120, são 20%
#     recebidos um mês depois de entregue. Argumento forte do lado do cliente;
#     do nosso, é caixa depois do custo todo gasto. Está assim porque foi
#     pedido assim.
PRAZO    = '120 a 150 dias corridos'
PARCELAS = [('Entrada, na assinatura do contrato', '20%'),
            ('60 dias após a assinatura',  '20%'),
            ('90 dias após a assinatura',  '20%'),
            ('120 dias após a assinatura', '20%'),
            ('150 dias após a assinatura', '20%')]
CAPA, FIM = 'sui4', 'gab1'      # a divisória ripada · o quarto do Gabriel
HERO = 'est2'                   # abertura: o estar íntimo
TIRA = [('est3', 'ESTAR ÍNTIMO'), ('esc1', 'ESCRITÓRIO'),
        ('gus1', 'QUARTO DO GUSTAVO')]

# ── confere que proposta e orçamento falam dos mesmos móveis ────────────────
for amb, d in AMB.items():
    no_orc = [k for k in orc.MOVEIS if orc.AMB[k] == amb]
    no_txt = [n for n, _ in d['itens']]
    if no_orc != no_txt:
        raise SystemExit('⛔ %s\n   orçamento: %s\n   proposta : %s'
                         % (amb, no_orc, no_txt))

# ⭐ [Jonathan 11/12] "monte apenas na Blum". O motor calcula os dois cenários;
#   a proposta leva um só.
# ⛔ E LEVA A MC DE 40%, que é a grade pedida — não o padrão de 35% do motor,
#   que é o do cenário Häfele. Recalculado aqui, explicitamente, para a
#   proposta não depender de qual foi a última constante mexida no itens.py.
MC_PROPOSTA = 0.40
# ⛔ o acréscimo por ITEM (AJUSTE_ITEM) entra aqui também — recalcular o preço
#   sem ele fazia a proposta sair R$ 4.000 abaixo do que o motor diz.
orc.PV_BLUM = {k: round(orc.C_BLUM['cdi'][k]/(orc.BASE - MC_PROPOSTA)/10)*10
                  + orc.AJUSTE_ITEM.get(k, 0.0)
               for k in orc.MOVEIS}
orc.T_BLUM  = sum(orc.PV_BLUM.values()) + sum(orc.AJUSTE.values())
TOT_B = orc.T_BLUM
N_MOV = len(orc.MOVEIS)
N_AMB = len(orc.AMBS)
N_GAV = sum(orc.FERR[k]['corr']  for k in orc.MOVEIS)
N_DOB = sum(orc.FERR[k]['dobr']  for k in orc.MOVEIS)
N_ART = sum(orc.FERR[k]['artic'] for k in orc.MOVEIS)
N_PUL = sum(orc.FERR[k]['puls']  for k in orc.MOVEIS)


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

/* abertura com foto sangrada no topo */
.hero{position:absolute;left:0;right:0;top:0;height:%HERO%;background-size:cover;
      background-position:center}
.hero .lbl{position:absolute;left:0;bottom:0;background:rgba(36,31,27,.88);color:#EDE7DC;
      font-size:8px;letter-spacing:.2em;padding:8px 18px;font-weight:700}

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
 /* ⭐ [Jonathan 11/12] "ajuste o layout com 4 ambientes em cada pagina".
    O bloco não muda: é o mesmo .duo, com duas linhas em vez de uma. Cada
    célula perde a nota e a descrição longa — o que cabe em meia folha é o
    nome do móvel, e a descrição de cada um segue no levantamento. */
.duo.quad{grid-template-rows:1fr 1fr}
.duo.quad>section{padding:0 0 4mm;border-left:0}
.duo.quad>section:nth-child(even){border-left:1px solid var(--line)}
.duo.quad>section:nth-child(n+3){border-top:1px solid var(--line);padding-bottom:13mm}
.duo.quad .ph{height:40mm}
.duo.quad .ph .lbl{font-size:6.2px;padding:4px 9px;letter-spacing:.16em}
.duo.quad .in{padding:5mm 9mm 0 9mm}
.cmp.una td.a,.cmp.una th:nth-child(2){width:52%}
 /* sub-linha da tabela de investimento: o ambiente que abre item a item */
.tbl tr.sub td{font-size:8.6px;color:#8E8A82;padding-top:4px;padding-bottom:4px;
               border-bottom:1px solid var(--line)}
.tbl tr.sub td:nth-child(2){padding-left:7mm;position:relative}
.tbl tr.sub td:nth-child(2)::before{content:"";position:absolute;left:3mm;top:11px;
               width:9px;height:1px;background:var(--goldlt)}
.tbl tr.sub td.r{background:var(--soft);font-weight:400;color:#6E6A64}
.duo.quad li .it{font-family:Georgia,serif;color:var(--goldlt);font-size:7.6px;
                 margin-right:5px}
.duo.quad .num{font-size:13px}
.duo.quad h1{font-size:15px;margin:3px 0 2mm}
.duo.quad .cham{font-size:7.6px;line-height:1.45;color:var(--muted);
                margin-bottom:3mm;font-style:italic}
.duo.quad li{font-size:7.1px;line-height:1.35;padding:3px 0 3px 9px}
.duo.quad li::before{top:7px;width:2.5px;height:2.5px}
.duo.quad .mat{font-size:5.8px;letter-spacing:.12em;margin-top:3mm;line-height:1.6}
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

/* ── .dw · DESENHO TÉCNICO ───────────────────────────────────────────────
   A ÚNICA adaptação do padrão a este projeto. O caderno da Karylen punha
   foto de render em .ph, .hero, .cover .ph e .strip div, todas com
   background-size:cover — e render cortado continua lendo bem. Aqui o que
   entra é ELEVAÇÃO DO EXECUTIVO, e desenho técnico cortado não serve para
   nada: some cota, some módulo, some a prova de que o orçamento saiu dali.
   Então a caixa recebe .dw e passa a conter o desenho inteiro sobre o creme
   da paleta. Nenhuma outra regra do padrão muda.                        */
 /* o .idx do padrão foi desenhado para 15 ambientes em DUAS COLUNAS. Com os
    doze deste projeto ele volta ao uso original — a classe .larga, de uma
    coluna, era a adaptação para os quatro ambientes da Jaqueline. */
.idx .row{padding:9px 0}
.idx .row .m{width:36mm;font-size:9.5px}
.idx .row .d{font-size:8px;line-height:1.4}
/* ⭐ [Jonathan 03/12] "o corte das imagens nao ficou legal". O .strip do
   padrão é de três caixas iguais e bem horizontais — e as duas imagens da
   folha 09 não são: a da cozinha é QUADRADA (báscula em cima, dobradiça ao
   lado, gaveta embaixo: cortar na horizontal mata as três) e a do movimento
   é uma FAIXA. Então a folha 09 ganha um strip assimétrico: caixa quase
   quadrada para a primeira, faixa larga para a segunda, e cada arquivo foi
   recortado na proporção da sua caixa, não da caixa do padrão.           */
.strip.dois{grid-template-columns:74mm 1fr;height:62mm;gap:7mm}
.strip.dois div{background-position:center}
.tbl.big td{padding:13px 0;font-size:11px}
.tbl.big tr.tt td{padding-top:15px;font-size:13px;border-top:1.5px solid var(--ink);
     border-bottom:0}
.tbl.big tr.tt td.r{font-size:15px}
.tbl.inv td{padding:4px 0;font-size:8.6px}
.tbl.inv tr.sec td{padding-top:9px;font-size:10px;border-bottom:1.5px solid var(--gold)}
.tbl.inv td.it{padding-left:5mm;color:var(--muted);font-size:8.4px}
.tbl.inv td.it+td.r{font-weight:400}
.dw{background-size:contain !important;background-repeat:no-repeat;
    background-position:center;background-color:#FAF7F1}
.duo .ph.dw{background-position:center 42%}
.strip div.dw{background-color:#F0EADF}
"""


def page(inner, cls='', foot=True, n=None):
    f = ('<div class="foot"><span>%s</span><span>%s</span></div>' % (RODAPE, n or '')) if foot else ''
    return '<div class="page %s">%s%s</div>\n' % (cls, inner, f)


def hero(img, lbl, h='46%', dw=''):
    return ('<div class="hero%s" style="height:%s;background-image:url(\'%s\')">'
            '<div class="lbl">%s</div></div>') % (dw, h, b64(img), lbl)


P = []

# 01 · capa ──────────────────────────────────────────────────────────────────
P.append(page("""<div class="cover">
 <div class="txt">
  <div class="brand">VALVIC MARCENARIA</div>
  <h1>Bruno e<br>Ana Lúcia</h1>
  <div class="sub">Sete ambientes de um projeto executivo,<br>do primeiro desenho ao dia da
  instalação.</div>
  <div class="grid">
   <div><div class="k">PROJETO</div><div class="v">%s</div></div>
   <div><div class="k">LOCAL</div><div class="v">%s</div></div>
   <div><div class="k">FERRAGEM</div><div class="v"><b>Blum</b></div></div>
   <div><div class="k">DATA</div><div class="v">%s</div></div>
  </div>
  <div class="tag">PROPOSTA DE MARCENARIA &nbsp;·&nbsp; VALVIC · VARGAS DECOR</div>
 </div>
 <div class="ph" style="background-image:url('%s')"></div>
</div>""" % (ARQ, LOCAL, DATA, b64(CAPA)), foot=False))

# 02 · o que este projeto pede ───────────────────────────────────────────────
P.append(page(hero(HERO, 'ESTAR ÍNTIMO · IMAGEM DO PROJETO EXECUTIVO') + """
<div style="position:absolute;left:18mm;right:18mm;top:100mm;bottom:17mm">
 <div class="eyebrow ln">O QUE ESTE PROJETO PEDE</div>
 <h1 style="margin-top:8mm">Sete ambientes. Uma empresa só.</h1>
 <p class="lead" style="margin-top:7mm;max-width:215mm">Suíte master, escritório e hóspedes, os
 quartos do Gabriel e do Gustavo, o estar íntimo, a passagem para a sala de jantar e a
 circulação — sete ambientes de um executivo só da %s. Dentro deles, mais ofícios do que
 marcenaria: tela de palha aplicada em porta, prateleira de vidro temperado, perfil de LED
 embutido, uma porta de correr embutida e duas trocas de porta em armário que já existe. Uma só
 empresa respondendo por tudo o que está nestas folhas: um contrato, uma data, um nome para
 chamar.</p>
 <div class="note alerta" style="position:absolute;left:0;right:0;bottom:0">
  <h4>O QUE FOI ORÇADO — LEIA ANTES DOS NÚMEROS</h4>
  <p>As imagens deste caderno <b>saíram das próprias pranchas da %s</b>. E o preço não veio delas:
  <b>o orçamento foi levantado peça a peça sobre o detalhamento</b>, folha por folha, cota por
  cota — cada chapa por cor e por espessura, cada ferragem, cada metro de fita e cada serviço de
  vidro e de espelho entrando pelo nome. São <b>%d móveis em %d ambientes</b>. É o detalhamento
  que está precificado aqui, e é ele que será executado.</p>
 </div>
</div>""" % (ARQ, ARQ, N_MOV, N_AMB), n='02'))

# 03 · a empresa ─────────────────────────────────────────────────────────────
P.append(page("""<div class="pad">
 <div class="eyebrow ln">A VALVIC</div>
 <h1 style="margin-top:7mm">Fábrica própria, equipe própria, uma responsável.</h1>
 <p class="lead" style="margin-top:7mm">Um projeto como este raramente se perde na marcenaria. Ele
 se perde na costura entre os ofícios, quando cada um chega com contrato próprio, prazo próprio e
 medida própria: o vidraceiro atrasa, o serralheiro vem com a cota de antes, a marmoraria aparece
 depois da instalação — e alguém tem de decidir quem espera quem. Esse alguém costuma ser o dono
 da casa. Aqui não há essa costura para fazer: os ofícios que esta proposta reúne entram no mesmo
 escopo, no mesmo contrato e na mesma data.</p>
 <div class="cards" style="margin-top:10mm">
  <div class="c"><div class="n">01</div><h3>O projeto pede mais que marcenaria.</h3>
   <p>O detalhamento da %s pede tela de palha aplicada em porta, prateleira de vidro temperado,
   iluminação em perfil embutido e uma porta de correr embutida — e nada disso é marcenaria de
   chapa. Tudo o que este caderno lista entra no nosso escopo e sai no mesmo contrato: uma só
   especificação, uma só medição, uma só data.</p></div>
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
   de abertura, passagem de fiação, folga de instalação. Ele é aprovado por você e pela %s, e é
   isso que a fábrica executa.</p></div>
 </div>
 <div class="note" style="position:absolute;left:0;right:0;bottom:0">
  <p>Sete ambientes, %d móveis, uma só empresa respondendo por tudo. Na próxima folha, o caminho
  que o projeto percorre — etapa por etapa, até o dia em que ele está em uso.</p>
 </div>
</div>""" % (ARQ, ARQ, N_MOV), n='03'))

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

# ⛔ [Jonathan 11/12] "pode tirar a pagina 5 tbm" — saiu a folha "quem
#   responde", que repetia o argumento do interlocutor único já feito nos
#   cartões da folha 03 e na caixa UM INTERLOCUTOR da folha de condições.
#   A constante QUEM deixou de ser usada.

# 05 · índice dos ambientes ──────────────────────────────────────────────────
rows = ''
for n, a in enumerate(ORDEM, 1):
    d = AMB[a]
    # ⭐ com só quatro ambientes, listar o material deixava a linha rala: aqui
    #   a coluna da direita traz os MÓVEIS, que é o que o cliente quer ver
    #   antes de virar a folha.
    # ⭐ com DOZE ambientes a linha do índice fica longa: aqui vai a chamada
    #   do ambiente, não a lista de móveis, que já está na folha de cada um.
    mv = d['chamada']
    rows += ('<div class="row"><span class="n">%02d</span><span class="m">%s'
             '<div style="font-size:7.5px;font-weight:400;color:#9A968E;margin-top:3px">'
             '%d móveis</div></span><span class="d">%s</span></div>') % (
        n, d['nome'], len(d['itens']), mv)
P.append(page("""<div class="pad">
 <div class="eyebrow ln">OS AMBIENTES</div>
 <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:6mm">
  <h1>Sete ambientes,<br>%d móveis.</h1>
  <p style="max-width:118mm;text-align:right">Quatro ambientes por folha, com o que a Valvic
  executa ali e o que entra no mesmo contrato. Cada móvel foi levantado sobre o detalhamento executivo.
  <b>A pedra, os eletrodomésticos e a elétrica não entram no escopo</b> — a caixaria sai nivelada
  e pronta para recebê-los.</p>
 </div>
 <div class="idx" style="margin-top:8mm">%s</div>
</div>""" % (N_MOV, rows), n='05'))

# 06 a 08 · QUATRO ambientes por página ──────────────────────────────────────
# ⭐ [Jonathan 11/12] "ajuste o layout com 4 ambientes em cada pagina".
#   Doze ambientes passam de seis folhas para três. O bloco é o mesmo .duo,
#   com duas linhas em vez de uma.
#   Em meia folha não cabe a nota do ambiente nem a descrição inteira de cada
#   móvel: a descrição entra CORTADA NA PRIMEIRA ORAÇÃO, que é o que explica
#   o móvel sem explicar o projeto. O resto volta na reunião.

def curto(desc, lim=96):
    """A primeira oração da descrição, sem deixar tag aberta."""
    t, fora, corte = desc.replace('\n', ' '), True, None
    for k, c in enumerate(t):
        if   c == '<': fora = False
        elif c == '>': fora = True
        elif c == '.' and fora and k > 28:
            corte = k + 1; break
    t = t[:corte] if corte else t
    if len(t) > lim + 40 and corte is None:
        t = t[:lim].rsplit(' ', 1)[0] + '…'
    # fecha o que tiver ficado aberto
    for tag in ('b', 'i'):
        if t.count('<%s>' % tag) > t.count('</%s>' % tag):
            t += '</%s>' % tag
    return ' '.join(t.split())


def bloco(n, a, pg, lado):
    d = AMB[a]
    # o número do item casa com a prancha; o nome é o que o cliente lê.
    # ⛔ nem todo móvel tem número: a porta da sala não está na legenda de
    #   nenhuma das duas pranchas, e partir o nome dela no " · " quebrava a
    #   linha ao meio.
    lis = ''
    for nome, desc in d['itens']:
        num, _, mov = nome.partition(' · ')
        m = re.fullmatch(r'(?:Item\s+)?(\d+|P\d|EST\d)', num)
        if m: tag = '<span class="it">%s</span>' % m.group(1)
        else: tag, mov = '', nome
        lis += '<li>%s<b>%s.</b> %s</li>' % (tag, mov, curto(desc))
    return """<section>
 <div class="ph%s" style="background-image:url('%s')"><div class="lbl">%s</div></div>
 <div class="in">
  <div class="num">%02d</div>
  <h1>%s</h1>
  <div class="cham">%s</div>
  <ul>%s</ul>
  <div class="mat">%s</div>
 </div></section>""" % (' dw' if d.get('dw') else '', b64(d['img']), d['lbl'], n,
                        d['nome'], d['chamada'], lis, d['mat'])


for i in range(0, len(ORDEM), 4):
    pg  = '%02d' % (6 + i // 4)
    qua = ORDEM[i:i + 4]
    P.append(page('<div class="duo quad">%s</div>'
                  % ''.join(bloco(i + j + 1, a, pg, j) for j, a in enumerate(qua)),
                  n=pg))

# 09 · a ferragem ────────────────────────────────────────────────────────────
# ⭐ [Jonathan 03/12] "na pagina 9 retire os quantitativos de ferragens, e
#   insira as imagens na composicao". Os números saíram — eles já estão no
#   levantamento interno e, numa folha de venda, contar dobradiça desvia do
#   argumento. No lugar entram três imagens de uso, no bloco .strip do padrão.
P.append(page("""<div class="pad">
 <div class="eyebrow ln">A FERRAGEM — O QUE NINGUÉM VÊ E TODO MUNDO USA</div>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:11mm;margin-top:7mm">
  <div>
   <h1>A parte do móvel que você só descobre no terceiro ano.</h1>
   <p class="lead" style="margin-top:7mm">Chapa, cor e puxador você confere no dia da entrega.
   Dobradiça, corrediça e articulador, não: essas você só descobre no terceiro ano, quando a porta
   começa a cair, a gaveta a raspar ou a báscula a não parar mais onde você deixou.</p>
   <p style="margin-top:5mm">É por isso que a ferragem tem folha própria neste caderno, com a
   série de cada peça escrita pelo nome, para você decidir com a informação na mão. <b>O que muda entre eles é a
   dobradiça e a corrediça de gaveta</b>; na folha seguinte, a linha escolhida com o que tem
   atrás de si.</p>
  </div>
  <div>
   <p>Quando uma proposta diz "ferragem de primeira linha", ela não disse nada: todo fabricante
   tem linha de entrada e linha de topo, e o ensaio de durabilidade muda muito de uma para a
   outra. Por isso a ferragem deste projeto está <b>nomeada por série</b>, e o número de ciclos
   do ensaio de cada peça está na folha seguinte.</p>
   <p style="margin-top:5mm">E o conjunto não é híbrido: <b>o projeto inteiro sai com a mesma
   linha</b>, da cozinha à circulação. São {GAV} caixas de gaveta e {DOB} dobradiças — num projeto
   desse tamanho, misturar série é o que faz um ambiente envelhecer antes dos outros.</p>
  </div>
 </div>
 <div class="cols3" style="margin-top:8mm">
  <div><div class="eyebrow">A DOBRADIÇA</div>
   <p style="margin-top:4mm">Trabalha toda vez que uma porta abre. Quando cansa, a porta deixa de
   fechar sozinha e começa a desalinhar — e nenhuma regulagem resolve de vez. São {DOB} neste
   projeto, e <b>58 delas vão nas portas novas do armário do escritório</b>, em corpo que já
   existe e precisa de furação nova.</p></div>
  <div><div class="eyebrow">A CORREDIÇA</div>
   <p style="margin-top:4mm">Carrega o peso da gaveta cheia. Este é um projeto <b>dominado por
   gaveta</b>: são {GAV} caixas, da cozinha aos dois quartos. Quando ela cansa, a gaveta raspa,
   trava no meio do curso e para de sair inteira.</p></div>
  <div><div class="eyebrow">A CORREDIÇA OCULTA DO CLOSET</div>
   <p style="margin-top:4mm">No closet a prancha <b>crava corrediça oculta</b>, e com razão: ali
   a gaveta fica aberta à vista o tempo todo, e trilho lateral aparecendo estraga o móvel. É o
   único ambiente em que o projeto manda na ferragem.</p></div>
 </div>
 <div class="strip dois">%s</div>
</div>""" % ''.join(
    '<div style="background-image:url(\'%s\')"><span>%s</span></div>' % (b64(i), t)
    for i, t in (('ferragem/blum-cozinha',   'A PORTA, A BÁSCULA E A GAVETA EM USO'),
                 ('ferragem/blum-movimento', 'O FECHAMENTO AMORTECIDO'))), n='09'))

# 10 · Blum · a folha de produto ─────────────────────────────────────────────
P.append(page("""<div class="badge">O CENÁRIO RECOMENDADO</div>
<div class="pad">
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:9mm">
  <div>
   <div class="eyebrow ln">O CENÁRIO QUE A VALVIC RECOMENDA</div>
   <h1 style="margin-top:6mm;font-size:30px"><b style="font-weight:700">Blum</b>. É aqui que a
   Valvic não abre mão.</h1>
  </div>
  <p class="lead" style="padding-top:10mm">Cada porta e cada gaveta deste projeto se movem sobre
  uma destas peças, e <b>todas são Blum</b> — a austríaca, familiar desde 1952, que fabrica a
  própria ferragem e publica os próprios ensaios de durabilidade.</p>
 </div>
 <div class="faixa" style="margin-top:7mm">
  <div><div class="kn">30 anos</div><div class="kl">DE GARANTIA · LINHA BLUM</div></div>
  <p><b>200.000 ciclos de ensaio na dobradiça.</b> São vinte anos abrindo a mesma porta mais de
  vinte vezes por dia. É o número que a Blum publica para os ensaios de durabilidade das suas
  dobradiças: ensaio de laboratório, sobre amostra, e não promessa de prazo. A Blum tem empresa
  própria no Brasil, em Embu das Artes — peça de reposição e assistência técnica não dependem de
  importação a cada chamado, e é isso que faz uma garantia de trinta anos ser sustentável.</p>
 </div>
 <div class="prod">
  <div>
   <div class="ims"><div style="background-image:url('%s')"></div></div>
   <div class="cat">DOBRADIÇA</div>
   <div class="nm">Blum Clip Top Blumotion</div>
   <ul>
    <li><b>Amortecimento dentro do corpo</b> da dobradiça: a porta faz o fim do curso devagar, não
    bate, e não tem amortecedor avulso aparecendo quando você abre.</li>
    <li><b>Clip de encaixe</b>: a porta sai e volta no calço com a mão, sem ferramenta.</li>
    <li>Regulagem nos três eixos, que permite realinhar a frente anos depois sem desmontar nada.</li>
    <li><b>200.000 ciclos</b> de abrir e fechar em ensaio de laboratório.</li>
   </ul>
  </div>
  <div>
   <div class="ims"><div style="background-image:url('%s')"></div></div>
   <div class="cat">CORREDIÇA DE GAVETA</div>
   <div class="nm">Blum Movento com Blumotion</div>
   <ul>
    <li><b>Oculta sob a gaveta</b>: a lateral fica limpa, sem trilho de metal à vista.</li>
    <li>Extração total: a gaveta sai inteira e mostra o fundo — e é isso que faz o porta-joias de
    as 16 gavetas do closet valerem o que custam.</li>
    <li><b>Curso mais macio e maior capacidade de carga</b> — é o que se sente num gavetão cheio,
    que é onde ferragem fraca aparece primeiro.</li>
    <li>São <b>{GAV} caixas de gaveta</b> neste projeto, da cozinha aos dois quartos.</li>
   </ul>
  </div>
  <div>
   <div class="ims"><div style="background-image:url('%s')"></div></div>
   <div class="cat">O AMORTECEDOR, EM TODA PORTA</div>
   <div class="nm">Blum BLUMOTION</div>
   <ul>
    <li><b>Vai em todas as {DOB} dobradiças deste projeto</b>, não só nas principais. A prancha
    pede amortecedor nos quartos e no escritório; aqui ele é padrão em tudo.</li>
    <li>A porta <b>para de bater</b>. Num apartamento com dois quartos de criança, isso não é
    conforto: é o que impede o móvel de se desregular sozinho ao longo dos anos.</li>
    <li>É mecânico — sem motor, sem bateria, sem nada para ligar na tomada. Não há o que
    manter.</li>
   </ul>
  </div>
 </div>
 <div class="note" style="margin-top:6mm">
  <p>Ferragem <b>Blum</b> não entra num projeto por acidente: ela entra por decisão de quem monta o
  móvel. Quando uma marcenaria especifica Blum sem o cliente exigir, está dizendo onde escolheu não
  abrir mão. As três peças acima são as que se movem em cada porta e cada gaveta deste projeto — e
  as que continuam se movendo no décimo ano.</p>
 </div>
</div>""" % (b64('ferragem/blum-dobradica'), b64('ferragem/blum-corredica'),
             b64('ferragem/blum-articulador')), n='10'))

# 11 · investimento — ambiente a ambiente ────────────────────────────────────
# ⭐ [Jonathan 11/12] "monte apenas na Blum". A folha do caderno da Karylen tinha
#   uma coluna por cenário; com um cenário só, a coluna vira o quantitativo de
#   móveis do ambiente — que é o que dá sentido ao número ao lado.
TIRAHTML = ''.join('<div style="background-image:url(\'%s\')"><span>%s</span></div>'
                   % (b64(i), t) for i, t in TIRA)
# Os ambientes desta lista abrem item a item, com o valor de cada peça.
# ⛔ NÃO É PARA ABRIR TODOS. A regra da casa, do projeto da Jaqueline, é
#   "considere os valores apenas pelos ambientes, nao pelos itens" — a folha
#   de investimento é por ambiente. Abrem só os que o Jonathan pediu:
#   a passagem da sala (11/12) e as duas estantes do estar íntimo (11/12).
ABRIR = ['11 Estar íntimo', '12 Sala estar/jantar']
rows = ''
for n, k in enumerate(ORDEM, 1):
    itens = [m for m in orc.MOVEIS if orc.AMB[m] == k]
    aj    = orc.AJUSTE.get(k, 0.0)
    rows += ('<tr><td style="width:10mm;color:#A8A49C;font-family:Georgia,serif">%02d</td>'
             '<td><b>%s</b></td>'
             '<td class="r" style="background:none;font-weight:400;color:#9A968E;'
             'font-size:9px">%d</td>'
             '<td class="r">%s</td></tr>') % (
        n, AMB[k]['nome'], len(itens),
        brl(sum(orc.PV_BLUM[m] for m in itens) + aj))
    if k in ABRIR:
        for m in itens:
            # ⛔ 'Item 28 · Estante com portas de palha' partido no ' · ' dava
            #   "Item 28", que não diz nada numa tabela de preço. Quando há
            #   número de item ele vira o prefixo discreto e o NOME fica.
            num, _, mov = m.partition(' · ')
            mm = re.fullmatch(r'(?:Item\s+)?(\d+|P\d|EST\d)', num)
            txt = ('<span style="font-family:Georgia,serif;color:var(--goldlt);'
                   'margin-right:6px">%s</span>%s' % (mm.group(1), mov)) if mm else num
            rows += ('<tr class="sub"><td></td><td>%s</td><td></td>'
                     '<td class="r">%s</td></tr>' % (txt, brl(orc.PV_BLUM[m])))
P.append(page("""<div class="pad">
 <div class="eyebrow ln">O INVESTIMENTO</div>
 <h1 style="margin-top:6mm">Ambiente a ambiente.</h1>
 <div style="display:grid;grid-template-columns:1fr 74mm;gap:10mm;margin-top:7mm">
  <div>
   <table class="tbl">
    <tr><th></th><th>AMBIENTE</th><th class="r" style="background:none">MÓVEIS</th>
        <th class="r">INVESTIMENTO</th></tr>
    %s
    <tr class="tt"><td></td><td><b>TOTAL DA PROPOSTA</b></td>
     <td class="r" style="background:none;color:var(--muted)">%d</td>
     <td class="r">%s</td></tr>
   </table>
  </div>
  <div>
   <div class="note"><h4>O QUE ESTÁ INCLUSO</h4><p>Projeto executivo de marcenaria, medição no
   local, material, usinagem, ferragens Blum, a tela de palha das portas do estar íntimo, as
   prateleiras de vidro temperado da suíte, o perfil de LED do quarto do Gabriel, o trilho
   embutido da passagem da sala, embalagem, montagem e instalação por equipe própria — num só
   contrato, com uma só data e uma só responsável.</p></div>
   <div class="note" style="margin-top:5mm"><h4>GARANTIA</h4><p>Cinco anos sobre a marcenaria e
   <b>trinta anos sobre a ferragem Blum</b>. Instalação e regulagem, 2 anos. Vidro, espelho e
   metal, 1 ano.</p></div>
   <div style="border-top:1px solid #1C1916;margin-top:6mm;padding-top:6mm">
    <div class="eyebrow" style="color:#8E8A82">TOTAL · FERRAGEM BLUM</div>
    <div class="tot">%s</div>
    <p style="font-size:9px;margin-top:6px">%d ambientes · %d móveis · %d caixas de gaveta</p>
   </div>
  </div>
 </div>
 <div class="strip">%s</div>
</div>""" % (rows, N_MOV, brl(TOT_B), brl(TOT_B), N_AMB, N_MOV, N_GAV, TIRAHTML), n='11'))

# 12 · a decisão e a garantia ────────────────────────────────────────────────
# ⭐ O bloco .cmp do padrão compara duas colunas. Sem o segundo cenário, a
#   comparação que importa passa a ser outra — e é a que o cliente de fato faz
#   quando pede três orçamentos.
linhas_cmp = [
    ('Quem responde pelo móvel',            'A Valvic, uma só',    True),
    ('Garantia sobre a ferragem',           '30 anos · Blum',      True),
    ('Garantia sobre a marcenaria',         '5 anos',              False),
    ('Instalação e regulagem',              '2 anos',              False),
    ('Fábrica',                             'Própria',             False),
    ('Equipe de montagem',                  'Própria',             False),
    ('Medição no local antes de cortar',    'Sempre',              False),
    ('Espelho, vidro e perfil de alumínio', 'No mesmo contrato',   False),
    ('Prazo de execução',                   PRAZO,                 False),
]
tr = ''.join('<tr><td class="k">%s</td><td class="a%s">%s</td></tr>'
             % (k, ' big' if big else '', v) for k, v, big in linhas_cmp)
P.append(page("""<div class="pad">
 <div class="eyebrow ln">A DECISÃO E A GARANTIA</div>
 <h1 style="margin-top:7mm">O que está contratado,<br>escrito pelo nome.</h1>
 <div style="display:grid;grid-template-columns:1fr 72mm;gap:10mm;margin-top:7mm">
  <table class="cmp una">
   <tr><th style="text-align:left;border-bottom:1px solid #1C1916"></th>
       <th style="background:var(--cream);border-bottom:1px solid #1C1916">ESTA PROPOSTA</th></tr>
   %s
  </table>
  <div>
   <div class="eyebrow">A GARANTIA · O QUE ESTÁ ESCRITO NO TERMO</div>
   <p style="margin-top:9px;font-size:9.5px">Quem responde é a casa que desenhou, produziu e
   instalou o móvel: você não fala com fabricante nenhum — abre um chamado com a Valvic, e a
   Valvic responde.</p>
   <p style="margin-top:6px;font-size:9.5px"><b>Cobre</b> defeito de fabricação e de montagem:
   estrutura, colagem, fita, usinagem e a ferragem de movimento que esta proposta nomeia.
   Instalação e regulagem têm dois anos. O termo é assinado na entrega, com o número de cada
   ambiente deste caderno.</p>
   <p style="margin-top:6px;font-size:9.5px"><b>Não cobre</b> mau uso, excesso de carga, umidade
   por vazamento ou obra, nem peça trocada por terceiro. As prateleiras de vidro, o trilho da
   passagem e a tela de palha seguem a garantia do próprio fornecedor — a instalação e a
   interlocução são nossas.</p>
   <div class="note" style="margin-top:6mm">
    <h4>DOIS AMBIENTES REAPROVEITAM O QUE JÁ EXISTE</h4>
    <p>Na circulação e no armário do escritório <b>o corpo fica</b>: trocamos as folhas e as
    dobradiças. É o trecho de melhor relação entre resultado e investimento do projeto — e exige
    <b>medição no local antes de cortar</b>, porque corpo antigo raramente está em esquadro.</p>
   </div>
  </div>
 </div>
 <div class="note" style="position:absolute;left:0;right:0;bottom:0">
  <h4>O QUE A FERRAGEM BLUM DECIDE</h4>
  <p>Chapa, cor e puxador você confere no dia da entrega. Dobradiça e corrediça, não: essas você
  descobre no terceiro ano, quando a porta começa a cair ou a gaveta a raspar. Num projeto com
  <b>%d caixas de gaveta</b> e <b>%d dobradiças</b>, a ferragem é a peça que mais trabalha e a que
  decide se o móvel envelhece bem. Por isso ela está nomeada, por série, nesta proposta — e não
  como "ferragem de primeira linha".</p>
 </div>
</div>""" % (tr, N_GAV, N_DOB), n='12'))

# 13 · condições ─────────────────────────────────────────────────────────────
pay = ''.join('<tr><td>%s</td><td class="r">%s</td></tr>' % (q, v) for q, v in PARCELAS)
P.append(page("""<div class="pad">
 <div class="eyebrow ln">CONDIÇÕES</div>
 <h1 style="margin-top:7mm">Prazo, pagamento e fronteiras.</h1>
 <div style="display:grid;grid-template-columns:1fr 1fr 76mm;gap:10mm;margin-top:9mm">
  <div class="cond">
   <div class="b"><div class="eyebrow">VALIDADE DESTA PROPOSTA</div><div class="v">30 dias</div>
    <p>Preço de material e ferragem importada reajusta com câmbio.</p></div>
   <div class="b"><div class="eyebrow">PRAZO DE EXECUÇÃO</div><div class="v">%s</div>
    <p>Contados da aprovação do detalhamento de execução, não da assinatura. A medição técnica
    entra antes e tem data própria no cronograma.</p></div>
   <div class="b"><div class="eyebrow">GARANTIA</div><div class="v">5 anos · 30 na ferragem</div>
    <p>Cinco anos sobre a marcenaria e <b>trinta sobre a ferragem Blum</b>. Instalação e
    regulagem, dois anos. Termo assinado na entrega.</p></div>
   <div class="b"><div class="eyebrow">O QUE FOI ORÇADO</div>
    <div class="v">O detalhamento executivo</div>
    <p>O levantamento foi feito peça a peça sobre as <b>22 pranchas</b> da %s, folha por folha e
    cota por cota. As imagens deste caderno saíram dessas mesmas pranchas.</p></div>
   <div class="b"><div class="eyebrow">PADRÃO DE MDF</div>
    <div class="v">Oito, mais o Branco TX</div>
    <p>O projeto especifica <b>onze padrões</b> — Duratex e Berneck — e esta proposta está orçada
    neles. <b>Dois pontos ficam em aberto</b>: a linha de alguns deles é texturizada, cujo preço
    confirmamos na compra, e o MDF da porta da sala a Dubal ainda vai definir.</p></div>
  </div>
  <div>
   <div class="eyebrow">FORMAS DE PAGAMENTO</div>
   <table class="pay" style="margin-top:10px">%s</table>
   <p style="font-size:8.6px;letter-spacing:.04em;margin-top:9px;color:#9A968E">Todas as parcelas
   por transferência bancária. Com prazo de %s, <b>a última parcela vence com o móvel já instalado
   e vistoriado</b>.</p>
   <div class="note" style="margin-top:9mm"><h4>UM INTERLOCUTOR</h4>
    <p>Da aprovação à entrega, você trata com a arquiteta responsável pelo projeto. Um contrato,
    uma data, um nome para chamar.</p></div>
  </div>
  <div class="fora">
   <div class="eyebrow" style="margin-bottom:10px">O QUE NÃO ESTÁ NESTA PROPOSTA</div>
   <h3>Os cinco ambientes que ficaram de fora</h3><p>Esta proposta cobre <b>sete dos doze
   ambientes</b> com marcenaria no executivo. <b>Cozinha, área de serviço, closet da suíte e os
   dois banhos não estão aqui</b> — foram levantados e podem ser orçados a qualquer momento, sem
   refazer trabalho.</p>
   <h3>A estante da sala</h3><p>Na sala estar/jantar entra <b>apenas a passagem</b> entre o
   jantar e o estar da TV. A estante de parede e a complementação da marcenaria existente não
   fazem parte deste escopo.</p>
   <h3>Pedra e eletrodomésticos</h3><p>Qualquer bancada, sóculo ou tampo em pedra sai da
   marmoraria; a caixaria vai nivelada e pronta para recebê-los. Televisão, equipamentos e metais
   são do cliente — o nicho e o reforço são nossos.</p>
   <h3>Obra civil e instalações</h3><p>Alvenaria, elétrica, hidráulica, pintura de parede, forro e
   piso. Fonte, driver, circuito, tomada e interruptor da iluminação são da elétrica; a fita, o
   perfil e a usinagem são nossos.</p>
   <h3>Tapeçaria</h3><p>A espuma e o tecido do <b>banco do quarto do Gabriel</b>. A caixaria é
   nossa; o estofamento, do tapeceiro.</p>
   <h3>Decoração</h3><p>Mobiliário solto, cortinas, tapetes, objetos e quadros. A escrivaninha, a
   mesa e a cama da suíte master são mobiliário solto.</p>
   <h3>Frete</h3><p>A ser confirmado conforme o número de viagens até Funcionários.</p>
  </div>
 </div>
 <div class="sign"><div>%s</div><div>Valvic Marcenaria · Vargas Decor LTDA</div></div>
</div>""" % (PRAZO, ARQ, pay, PRAZO, CLIENTE), n='13'))

# 14 · contracapa ────────────────────────────────────────────────────────────
P.append(page("""<div class="cover">
 <div class="txt">
  <div class="brand">VALVIC MARCENARIA</div>
  <h1 style="font-size:40px">Um contrato.<br>Uma data.<br>Um nome<br>para chamar.</h1>
  <div class="sub">Obrigada pela confiança em pôr este projeto<br>na nossa mão.</div>
  <div class="grid">
   <div><div class="k">PROPOSTA</div><div class="v">%s</div></div>
   <div><div class="k">VALIDADE</div><div class="v">30 dias</div></div>
   <div><div class="k">FERRAGEM</div><div class="v">Blum</div></div>
   <div><div class="k">INVESTIMENTO</div><div class="v">%s</div></div>
  </div>
  <div class="tag">VALVIC · VARGAS DECOR LTDA &nbsp;·&nbsp; %s</div>
 </div>
 <div class="ph" style="background-image:url('%s')"></div>
</div>""" % (CLIENTE, brl(TOT_B), DATA, b64(FIM)), foot=False))

html = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
        '<title>Proposta Valvic · Apartamento Ceará · Bruno e Ana Lúcia</title><style>%s</style></head><body>%s'
        '</body></html>') % (CSS.replace('%HERO%', '46%'), ''.join(P))
html = html.replace('{GAV}', '<b>%d</b>' % N_GAV).replace('{DOB}', '<b>%d</b>' % N_DOB)
with open(SAIDA, 'w', encoding='utf-8') as f:
    f.write(html)
print('%s · %d páginas · %.1f MB' % (SAIDA, len(P), len(html) / 1e6))
print('BLUM %s · %d ambientes · %d móveis' % (brl(TOT_B), N_AMB, N_MOV))
