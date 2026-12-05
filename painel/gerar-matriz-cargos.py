# -*- coding: utf-8 -*-
import io

CSS = """
:root{--navy:#0E2038;--navy2:#16314F;--gold:#C2A05A;--goldsoft:#d8bd80;
      --goldbg:#F6EDD6;--ink:#1b2733;--muted:#6c7785;--line:#e3e7ec;--pale:#f5f7f9;
      --red:#B0413F;--redbg:#fef6f5;--green:#2F6B4F;--greenbg:#f2f8f4}
*{margin:0;padding:0;box-sizing:border-box}
@page{size:A3 landscape;margin:0}
body{font-family:'Inter',sans-serif;color:var(--ink);background:#8a8a8a}
.sheet{width:420mm;height:297mm;background:#fff;position:relative;overflow:hidden;
       page-break-after:always;display:flex;flex-direction:column}
.sheet:last-child{page-break-after:auto}
@media print{body{background:#fff}}
@media screen{.sheet{margin:10mm auto;box-shadow:0 3px 22px rgba(0,0,0,.35)}}
.rh{background:var(--navy);color:#fff;padding:6mm 12mm 5mm;display:flex;
    align-items:flex-end;justify-content:space-between}
.rh .kx{font-size:8pt;letter-spacing:.24em;text-transform:uppercase;color:var(--goldsoft);font-weight:700}
.rh .tt{font-family:'Cormorant Garamond',serif;font-size:27pt;font-weight:600;line-height:1.03;margin-top:1mm}
.rh .r{text-align:right;font-size:8.4pt;color:#9FB0C4;line-height:1.5}
.rh .r b{color:#fff;font-weight:700;font-size:10pt}
.rh .conf{display:block;width:fit-content;margin:1.6mm 0 0 auto;background:var(--red);color:#fff;font-size:7pt;
          font-weight:800;letter-spacing:.14em;padding:.8mm 2.4mm;border-radius:1mm}
.gold-rule{height:1.6mm;background:linear-gradient(90deg,var(--gold),var(--goldsoft))}
.body{flex:1;padding:5mm 12mm 3mm;display:flex;flex-direction:column;min-height:0}
.rf{background:var(--goldbg);padding:2.6mm 12mm;font-size:7.6pt;color:#7A5B17;
    display:flex;justify-content:space-between;align-items:center;font-weight:500}
.sec{font-family:'Cormorant Garamond',serif;font-size:15pt;font-weight:600;color:var(--navy);
     display:flex;align-items:center;gap:3mm;margin:0 0 2.6mm}
.sec .bar{width:7mm;height:1.2mm;background:var(--gold)}
.sec .hint{font-family:'Inter',sans-serif;font-size:8pt;color:var(--muted);font-weight:400}
/* ---- faixa de direcao ---- */
.dir{display:flex;gap:3mm;margin-bottom:2.4mm}
.dir .d{flex:1;border:.35mm solid var(--navy2);border-radius:1.2mm;overflow:hidden}
.dir .d .h{background:var(--navy);color:#fff;padding:1.6mm 3mm;font-size:10.5pt;font-weight:700;
           display:flex;justify-content:space-between;align-items:baseline}
.dir .d .h span{font-size:7.4pt;font-weight:700;letter-spacing:.1em;color:var(--goldsoft)}
.dir .d .c{padding:1.4mm 3mm;font-size:8.2pt;line-height:1.3;background:var(--pale)}
.dir .d .c b{color:var(--navy)}
/* ---- grade da matriz ---- */
.mx{width:100%;border-collapse:collapse;table-layout:fixed;flex:1}
.mx th.tr{background:var(--navy2);color:#fff;padding:2.2mm 1.6mm;text-align:center;
          border-right:.3mm solid #2a4a70;vertical-align:middle}
.mx th.tr .t{font-size:9pt;font-weight:700;letter-spacing:.06em;line-height:1.15}
.mx th.tr .s{font-size:6.8pt;color:#A9BACD;font-weight:500;margin-top:.5mm;line-height:1.2}
.mx th.nv{background:var(--navy);color:#fff;width:30mm;padding:2mm 2.4mm;text-align:left;vertical-align:middle}
.mx th.nv .n{font-size:7pt;letter-spacing:.14em;color:var(--goldsoft);font-weight:800}
.mx th.nv .t{font-size:9.4pt;font-weight:700;line-height:1.12;margin-top:.3mm}
.mx td{border:.3mm solid var(--line);vertical-align:top;padding:.6mm;background:#fff}
.mx td.nvc{background:var(--pale);border-left:0;padding:1.6mm 2.4mm;vertical-align:middle}
.mx td.nvc .n{font-size:6.8pt;letter-spacing:.14em;color:var(--muted);font-weight:800}
.mx td.nvc .t{font-size:9.6pt;font-weight:700;color:var(--navy);line-height:1.12;margin-top:.3mm}
.mx td.nvc .d{font-size:6.8pt;color:var(--muted);line-height:1.22;margin-top:.6mm}
.cg{border-radius:1.2mm;padding:.8mm 1.4mm;margin-bottom:.55mm;position:relative;overflow:hidden;
    border:.3mm solid var(--line);background:#fff}
.cg:last-child{margin-bottom:0}
.cg::before{content:'';position:absolute;left:0;top:0;bottom:0;width:1.2mm;background:var(--gold)}
.cg{padding-left:3mm}
.cg .nm{font-size:8.4pt;font-weight:800;color:var(--navy);line-height:1.08}
.cg .fn{font-size:6.8pt;color:var(--muted);line-height:1.18;margin-top:.3mm}
.cg .rm{font-size:7.2pt;font-weight:700;color:#4a5a6b;margin-top:.5mm;line-height:1.18}
.cg .vb{display:inline-block;font-size:6pt;font-weight:800;letter-spacing:.06em;padding:.3mm 1.1mm;
        border-radius:.7mm;margin-left:1mm;vertical-align:1px}
.vb.pj{background:#e8eef5;color:#24527f}
.vb.clt{background:#e9f2ec;color:#2F6B4F}
.vb.soc{background:var(--goldbg);color:#7A5B17}
.cg.vaga{background:#fbfcfd;border-style:dashed;border-color:#9fb0c4}
.cg.vaga::before{background:#9fb0c4}
.cg.vaga .nm{color:#4a5a6b}
.cg.novo::before{background:var(--green)}
.cg.novo{background:var(--greenbg);border-color:#bcd6c6;border-style:dashed}
.cg.alerta::before{background:var(--red)}
.cg.alerta{background:var(--redbg);border-color:#e8c9c7}
.cg .fl{position:absolute;right:1mm;top:.9mm;font-size:6pt;font-weight:800;letter-spacing:.06em;
        color:var(--red)}
.cg .st{display:inline-block;font-size:5.8pt;font-weight:800;letter-spacing:.1em;text-transform:uppercase;
        background:var(--green);color:#fff;padding:.25mm 1.1mm;border-radius:.7mm;margin-top:.5mm}
.cg .sv{background:#9fb0c4}
.vz{height:100%;min-height:5mm}
.leg{display:flex;gap:3mm;flex-wrap:wrap;margin-top:1.4mm;align-items:center}
.leg .i{display:flex;align-items:center;gap:1.2mm;font-size:7.6pt;font-weight:600}
.leg .sw{width:4.4mm;height:4.4mm;border-radius:.8mm;border:.3mm solid var(--line)}
.leg .lbl{font-size:7.4pt;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);font-weight:800}
/* ---- tabelas ---- */
.tb{width:100%;border-collapse:collapse}
.tb th{background:var(--navy2);color:#fff;font-size:7.4pt;font-weight:700;padding:1.7mm 1.5mm;
       border:.25mm solid #2a4a70;letter-spacing:.04em;text-align:left;vertical-align:bottom}
.tb th.c{text-align:center}
.tb th small{display:block;font-size:6.4pt;color:#A9BACD;font-weight:500;letter-spacing:0}
.tb td{border:.25mm solid var(--line);padding:1.3mm 1.5mm;font-size:8pt;line-height:1.2}
.tb td.c{text-align:center}
.tb td.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}

.tb tr.tot td{background:var(--goldbg);font-weight:800;color:#7A5B17;font-size:8.6pt}
.tb tr:nth-child(even) td{background:#fcfdfe}
.tb tr.grp td{background:var(--navy);color:#fff;font-size:7.4pt;font-weight:800;letter-spacing:.12em;
              text-transform:uppercase;padding:1.1mm 1.5mm}
.tb tr.tot:nth-child(even) td{background:var(--goldbg)}
.tb .ok{color:var(--green);font-weight:800}
.tb .bad{color:var(--red);font-weight:800}
.tb .mid{color:#8a6d3b;font-weight:800}
.pill{display:inline-block;font-size:6.4pt;font-weight:800;letter-spacing:.06em;padding:.4mm 1.4mm;
      border-radius:.8mm;text-transform:uppercase}
.p-pj{background:#e8eef5;color:#24527f}.p-clt{background:#e9f2ec;color:#2F6B4F}
/* ---- achados ---- */
.ach{display:flex;gap:3mm;flex-wrap:wrap;margin-top:2.6mm}
.ac{flex:1 1 calc(33.333% - 2mm);min-width:0;border:.3mm solid var(--line);
    border-left:1.3mm solid var(--red);border-radius:1mm;padding:1.6mm 2.2mm;background:var(--redbg)}
.ac .h{font-size:7.4pt;letter-spacing:.1em;text-transform:uppercase;color:var(--red);font-weight:800}
.ac .c{font-size:7.5pt;line-height:1.28;margin-top:.8mm}
.ac .c b{color:var(--navy)}
.ac.med{border-left-color:var(--gold);background:#fffdf7}
.ac.med .h{color:#7A5B17}
/* ---- fases do novo cargo ---- */
.fases{display:flex;gap:3.4mm;flex:0 0 auto;align-items:stretch}
.fa{flex:1;display:flex;flex-direction:column;border:.35mm solid var(--navy2);border-radius:1.4mm;
    overflow:hidden;min-width:0}
.fa>.h{background:var(--navy2);color:#fff;padding:2.4mm 3mm}
.fa>.h .f{font-size:6.8pt;letter-spacing:.18em;font-weight:800;color:var(--goldsoft)}
.fa>.h .t{font-size:11pt;font-weight:700;line-height:1.13;margin-top:.7mm}
.fa>.h .p{font-size:7.2pt;color:#A9BACD;margin-top:.7mm;font-weight:500}
.fa>.c{padding:2.6mm 3mm;flex:1;display:flex;flex-direction:column}
.fa .rem{background:var(--goldbg);border-radius:1mm;padding:1.8mm 2.2mm;margin-bottom:2.4mm}
.fa .rem .v{font-size:12.5pt;font-weight:800;color:#7A5B17;line-height:1.1}
.fa .rem .u{font-size:7pt;color:#8a6d3b;margin-top:.6mm;line-height:1.3}
.fa .bl{font-size:6.8pt;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);
        font-weight:800;margin:0 0 1.2mm}
.fa ul{list-style:none;margin:0 0 2.4mm}
.fa li{font-size:8pt;line-height:1.3;padding-left:3.2mm;position:relative;margin-bottom:1.1mm}
.fa li::before{content:'';position:absolute;left:0;top:1.5mm;width:1.5mm;height:1.5mm;
               border-radius:50%;background:var(--gold)}
.fa li b{color:var(--navy)}
.fa ul.cp li::before{background:#9fb0c4}
.fa ul.cp li{font-size:7.6pt;color:#4a5a6b}
.fa .gate{margin-top:auto;border-top:.3mm dashed var(--line);padding-top:2mm;font-size:7.6pt;
          line-height:1.3;color:#4a5a6b}
.fa .gate b{display:block;font-size:6.8pt;letter-spacing:.12em;text-transform:uppercase;
            color:var(--green);font-weight:800;margin-bottom:.8mm}
.nota{border:.3mm solid var(--line);border-left:1.3mm solid var(--gold);border-radius:1mm;
      padding:1.6mm 2.4mm;background:#fffdf7;margin-top:2mm;font-size:7.6pt;line-height:1.3}
.nota b{color:var(--navy)}
.nota .h{font-size:7.4pt;letter-spacing:.1em;text-transform:uppercase;color:#7A5B17;
         font-weight:800;margin-bottom:1mm}
"""

def topo(kx, tt, meta, conf=True):
    c = '<div class="conf">CONFIDENCIAL · NÃO CIRCULAR</div>' if conf else ''
    return (f'<div class="rh"><div><div class="kx">{kx}</div><div class="tt">{tt}</div></div>'
            f'<div class="r"><b>VALVIC MARCENARIA</b><br>Vargas Decor Ltda<br>{meta}{c}</div></div>'
            f'<div class="gold-rule"></div>')

def rodape(a, b):
    return f'<div class="rf"><span>{a}</span><span>{b}</span></div>'

def card(nm, fn, rm, vinc=None, kind='', flag='', selo='', selocls=''):
    vb = f'<span class="vb {vinc[0]}">{vinc[1]}</span>' if vinc else ''
    fl = f'<div class="fl">{flag}</div>' if flag else ''
    sl = f'<div class="st {selocls}">{selo}</div>' if selo else ''
    rmh = f'<div class="rm">{rm}{vb}</div>' if rm else ''
    return (f'<div class="cg {kind}">{fl}<div class="nm">{nm}</div>'
            f'<div class="fn">{fn}</div>{rmh}{sl}</div>')

TRILHAS = [
 ("Comercial, Adm.<br>&amp; Suprimentos", "Vendas · Financeiro · Compras · Almoxarifado"),
 ("Projeto &amp; Programação", "Arquitetura · Projeto executivo · Liberação de corte"),
 ("Marcenaria", "Fabricação · Montagem · Obra"),
 ("Tecnologia &amp; Máquinas", "CNC · Coladeira · Manutenção"),
 ("Acabamento &amp; Qualidade", "Fitas · Laminação · Conferência"),
]

PJ=('pj','PJ'); CLT=('clt','CLT')

NIVEIS = [
 ("Nível 2", "Gestão ou Especialista", "Coordena área e pessoas · ou é a referência máxima da técnica",[
   [card("Gestor da Unidade de Serviços","Encabeça a frente comercial de prestação de serviços","~R$ 5.000 + % da unidade",None,"novo",selo="★ novo · fase 4")],
   [card("Bruna","Gestora de Projetos · arquiteta","R$ 4.000 + 0,5%",PJ)],
   [card("Deivison","Gestor de Produção","R$ 4.500 + 1,0%",PJ)],
   [],
   [card("Especialista em Acabamento e Qualidade","Lâmina natural · fitas de cava · define o padrão da casa","a definir",None,"vaga",selo="vaga mantida",selocls="sv")]]),

 ("Nível 3", "Sênior", "Referência técnica · ensina e forma",[
   [card("Karla","Próximo degrau da trilha dela","R$ 3.000 + bônus a definir",CLT,"vaga",selo="degrau de evolução",selocls="sv"),
    card("Coordenador de Suprimentos","Coordena o almoxarife · estrutura o piloto de serviços","R$ 4.000",None,"novo",selo="★ novo · fase 3"),
    card("Analista de Suprimentos e Logística","Logística consolidada · levantamento para orçamento","R$ 3.200",None,"novo",selo="★ novo · fase 2")],
   [card("Lorrana","Projetista","R$ 4.800 + 1,0%",PJ),
    card("Lucas","Projetista","R$ 4.800 + 1,0%",PJ),
    card("Conferencista de Projeto","Coordena a programação · confere antes do corte","a definir",None,"vaga",selo="vaga futura",selocls="sv")],
   [card("Marceneiro Sênior","Lidera e treina de 3 a 6 ajudantes","R$ 4.800 + 2,5%",PJ,"vaga",flag="VAGO")],
   [card("Joelson","Operador de Máquinas · CNC e coladeira","R$ 3.800 + R$ 2,00/chapa",PJ)],
   [card("Sênior de Acabamento","Referência de acabamento · forma os níveis abaixo","faixa sugerida R$ 4.200–4.800",None,"vaga",selo="a criar",selocls="sv")]]),

 ("Nível 4", "Pleno", "Autonomia operacional · lidera 1 a 3",[
   [card("Karla","Gestora Adm., Financeiro e Operacional","R$ 2.500 + R$ 1.050 ben.",CLT,"alerta",flag="⚠"),
    card("Analista de Suprimentos e Almoxarifado","Implanta almoxarifado, estoque, sistema e logística","R$ 2.500 + R$ 500 VR + VT",CLT,"novo",selo="★ novo · fase 1 · entrada")],
   [],
   [card("Cezar","Marceneiro Pleno · lidera 1 ajudante","R$ 4.000 + 2,5%",PJ),
    card("Ramon","Marceneiro · não lidera","R$ 4.000 + 2,0%",PJ,"alerta",flag="⚠")],
   [],
   [card("Acabamento Pleno","Fitas complexas · conferência autônoma","faixa sugerida R$ 3.500–4.000",None,"vaga",selo="a criar",selocls="sv")]]),

 ("Nível 5", "Júnior", "Autonomia parcial · supervisionado",[
   [],
   [card("Lorrayne","Desenhista / Projetista em formação","R$ 1.800 + R$ 300 VR + VT",CLT)],
   [card("Marceneiro Júnior","Lidera 1 ajudante","R$ 3.000–3.500 + 1,0%",PJ,"vaga",flag="VAGO")],
   [],
   [card("Acabamento Júnior","Laminação · acabamento fino com autonomia parcial","faixa sugerida R$ 2.800–3.200",None,"vaga",selo="a criar",selocls="sv")]]),

 ("Nível 6", "Meio oficial / Assistente", "Executa com orientação",[
   [],
   [],
   [card("Davi","Meio oficial · forte em acabamento, aprendendo a liderar","R$ 2.500 + ben.",CLT,"alerta",flag="⚠ nível"),
    card("Jomar","Meio oficial · conhecimento técnico mediano","R$ 2.000 + ben.",CLT,"alerta",flag="⚠ nível")],
   [],
   [card("Meio Oficial de Acabamento","Fitas e laminação sob orientação","faixa sugerida R$ 2.000–2.500",None,"vaga",selo="a criar",selocls="sv")]]),

 ("Nível 7", "Entrada", "Aprendizado · ponto de partida · salário mínimo",[
   [card("Almoxarife","Ferramentas, EPI, controle de uso e recebimento","salário mínimo + ben.",CLT,"novo",selo="★ novo · entra na fase 3")],
   [],
   [card("Wallace","Ajudante 2","R$ 1.900 + ben.",CLT,"alerta",flag="⚠ piso"),
    card("Alex","Ajudante 1","R$ 1.720 + ben.",CLT,"alerta",flag="⚠ piso")],
   [],
   [card("Auxiliar de Acabamento","Fitas básicas · apoio na conferência · embalagem","salário mínimo + ben.",None,"vaga",selo="a criar",selocls="sv")]]),
]

def folha_matriz():
    th = ''.join(f'<th class="tr"><div class="t">{t}</div><div class="s">{s}</div></th>'
                 for t,s in TRILHAS)
    linhas=''
    for nvn, nvt, nvd, cels in NIVEIS:
        tds=''
        for c in cels:
            tds += '<td>' + (''.join(c) if c else '<div class="vz"></div>') + '</td>'
        linhas += (f'<tr><td class="nvc"><div class="n">{nvn}</div><div class="t">{nvt}</div>'
                   f'<div class="d">{nvd}</div></td>{tds}</tr>')
    dir_ = ''.join(
      f'<div class="d"><div class="h">{n}<span>{p}</span></div><div class="c">{d}</div></div>'
      for n,p,d in [
        ("Jonathan","SÓCIO-DIRETOR","<b>Comercial e Financeiro</b> · R$ 10.000 pró-labore"),
        ("Paulo","SÓCIO-DIRETOR","<b>Engenharia de Produto e Produção</b> · R$ 10.000 pró-labore"),
        ("Walton","SÓCIO","<b>Investimento, expansão e direção estratégica</b>")])
    leg = ('<div class="leg"><span class="lbl">Legenda</span>'
      '<div class="i"><span class="sw" style="background:#fff;border-left:1.2mm solid #C2A05A"></span>Posição ocupada</div>'
      '<div class="i"><span class="sw" style="background:#fbfcfd;border:.3mm dashed #9fb0c4"></span>Vaga aberta ou planejada</div>'
      '<div class="i"><span class="sw" style="background:#f2f8f4;border:.3mm dashed #bcd6c6"></span>★ Cargo novo desta versão</div>'
      '<div class="i"><span class="sw" style="background:#fef6f5;border-left:1.2mm solid #B0413F"></span>⚠ Distorção a corrigir — ver folha 2</div>'
      '<div class="i"><span class="pill p-pj">PJ</span></div>'
      '<div class="i"><span class="pill p-clt">CLT</span></div></div>')
    return (f'<section class="sheet">{topo("Matriz de cargos e funções · v3","Trilhas de crescimento · dezembro 2026","Folha 1 de 4 · o quadro")}'
            f'<div class="body"><div class="sec"><span class="bar"></span>Direção e sociedade</div>'
            f'<div class="dir">{dir_}</div>'
            f'<div class="sec"><span class="bar"></span>Trilhas de crescimento'
            f'<span class="hint">· 5 trilhas · 6 níveis · 13 posições ocupadas · 2 vagas abertas hoje · 1 cargo novo em 4 fases · trilha de acabamento criada com 6 degraus</span></div>'
            f'<table class="mx"><thead><tr><th class="nv"><div class="n">Nível</div>'
            f'<div class="t">Trilha →</div></th>{th}</tr></thead><tbody>{linhas}</tbody></table>'
            f'{leg}</div>{rodape("Matriz de cargos e funções · v3 · substitui a Matriz de Crescimento v2 (jun/2026)","Valvic Marcenaria · dezembro de 2026")}</section>')

# ---------- FOLHA 2 · remuneracao vs mercado ----------
# (pessoa, cargo, fixo, vinculo, equivCLT, mercado, fonte, desvio%, classe)
MERC = [
 ("grp","Gestão e administração"),
 ("Karla","Gestora Adm., Financeiro e Operacional",2500,"CLT",2500,4532,"Comprador · BH · CAGED out/26",-45,"bad"),
 ("Bruna","Gestora de Projetos · arquiteta",4000,"PJ",3008,None,"não levantado",None,""),
 ("Deivison","Gestor de Produção",4500,"PJ",3383,None,"não levantado",None,""),
 ("grp","Projeto e programação"),
 ("Lorrana","Projetista",4800,"PJ",3609,2644,"Projetista de móveis · BH · CAGED",36,"mid"),
 ("Lucas","Projetista",4800,"PJ",3609,2644,"Projetista de móveis · BH · CAGED",36,"mid"),
 ("Lorrayne","Desenhista / Projetista em formação",1800,"CLT",1800,2198,"Mediana de admissão · CAGED",-18,"bad"),
 ("grp","Marcenaria"),
 ("— vaga —","Marceneiro Sênior",4800,"PJ",3609,2919,"Marceneiro · MG · Indeed (157 sal.)",24,"mid"),
 ("Cezar","Marceneiro Pleno",4000,"PJ",3008,2919,"Marceneiro · MG · Indeed",3,"ok"),
 ("Ramon","Marceneiro",4000,"PJ",3008,2919,"Marceneiro · MG · Indeed",3,"ok"),
 ("— vaga —","Marceneiro Júnior (ponto médio 3.250)",3250,"PJ",2444,2919,"Marceneiro · MG · Indeed",-16,"bad"),
 ("Davi","Meio oficial",2500,"CLT",2500,2299,"Marceneiro de móveis · BH · CAGED",9,"ok"),
 ("Jomar","Meio oficial",2000,"CLT",2000,2299,"Marceneiro de móveis · BH · CAGED",-13,"bad"),
 ("Wallace","Ajudante 2",1900,"CLT",1900,2034,"Aux. de marceneiro · referência CBO",-7,"bad"),
 ("Alex","Ajudante 1",1720,"CLT",1720,2034,"Aux. de marceneiro · referência CBO",-15,"bad"),
 ("grp","Tecnologia e máquinas"),
 ("Joelson","Operador de Máquinas · CNC e coladeira",3800,"PJ",2857,3006,"Operador CNC · BH · Indeed",-5,"ok"),
]

ACHADOS = [
 ("1 · Numeração invertida entre as duas trilhas de base",
  "Na trilha de ajudante, <b>Ajudante 2 (Wallace, R$ 1.900) ganha mais que o Ajudante 1 (Alex, R$ 1.720)</b> — o número sobe com o nível. Na de meio oficial é o contrário: <b>Meio Oficial 2 (Jomar, R$ 2.000) ganha menos que o Meio Oficial 1 (Davi, R$ 2.500)</b>. Os salários refletem o que você descreveu; o rótulo é que está trocado.",""),
 ("2 · Marceneiro e Marceneiro Pleno com o mesmo fixo",
  "Cezar (Pleno) e Ramon (Marceneiro) recebem <b>os mesmos R$ 4.000</b>. A única diferença é 0,5% de comissão. O Cezar lidera e treina um ajudante; o Ramon não lidera ninguém. <b>A liderança está saindo de graça</b> e não há incentivo financeiro para subir de nível.",""),
 ("3 · O degrau para Sênior é fino demais",
  "A vaga de Marceneiro Sênior paga R$ 4.800 com <b>a mesma comissão de 2,5%</b> do Pleno. São R$ 800 a mais para sair de liderar 1 ajudante e passar a liderar de 3 a 6. <b>Ninguém assume cinco pessoas por R$ 800</b> — é por isso que a vaga continua aberta.",""),
 ("4 · A coordenação ganha menos que a execução sênior",
  "Lorrana e Lucas (R$ 4.800) ganham mais que o Deivison, Gestor de Produção (R$ 4.500), e muito mais que a Bruna, Gestora de Projetos (R$ 4.000) — que é quem coordena a área deles. <b>Subir para a gestão significa ganhar menos.</b> Isso trava a trilha vertical inteira.",""),
 ("5 · O título da Karla não bate com o nível dela",
  "Ela está no <b>nível 4 (Pleno)</b>, com R$ 2.500 + R$ 1.050 de benefício, mas carrega o título de <b>Gestora Adm., Financeiro e Operacional</b> — enquanto os gestores de verdade estão em R$ 4.000 e R$ 4.500 no nível 2. Ou o título desce para o nível, ou o nível sobe para o título; hoje a empresa cobra de gestora e paga de pleno. O degrau seguinte dela já está desenhado no nível 3 (R$ 3.000 + bônus a definir).",""), ("6 · A trilha obriga a virar PJ para crescer",
  "Ajudante e meio oficial são CLT; de Marceneiro Júnior para cima, tudo é PJ. Na prática, <b>promoção = perder a carteira</b>. Somado ao que o Ronald levantou, é o ponto mais sensível do quadro — e é exatamente o que a migração da folha 3 resolve.",""),
 ("7 · Wallace e Alex abaixo da referência de entrada",
  "R$ 1.900 e R$ 1.720 contra <b>R$ 2.034</b> da referência CBO de auxiliar de marceneiro. Isso é estatística, não piso legal: <b>o piso que obriga é o da convenção coletiva do sindicato da região</b> — precisa ser conferido, porque abaixo dele vira passivo.","med"),
 ("8 · O variável do Joelson segue outra lógica",
  "Todos recebem percentual sobre o ambiente; o Joelson recebe <b>R$ 2,00 por chapa cortada</b>. O ganho dele está preso ao volume cortado, não ao resultado do projeto — <b>premia cortar, não aproveitar</b>. Num negócio em que o aproveitamento de chapa é margem, isso puxa para o lado errado.","med"),
 ("9 · O salto da Lorrayne não tem degraus",
  "Ela entra em R$ 1.800 numa trilha cujo teto é R$ 4.800 — <b>167% de distância sem nenhum nível intermediário</b>. Ou se cria um degrau de Projetista Júnior, ou ela fica anos no mesmo lugar e sai.","med"),
]

def folha_mercado():
    rows=''
    for r in MERC:
        if r[0]=="grp":
            rows+=f'<tr class="grp"><td colspan="7">{r[1]}</td></tr>'; continue
        p,c,fx,v,eq,mk,fo,dv,cl = r
        pill = f'<span class="pill p-{v.lower()}">{v}</span>'
        eqs = f'R$ {eq:,.0f}'.replace(',','.') if v=="PJ" else '—'
        mks = f'R$ {mk:,.0f}'.replace(',','.') if mk else '—'
        dvs = (f'<span class="{cl}">{dv:+d}%</span>' if dv is not None else '—')
        rows+=(f'<tr><td><b>{p}</b></td><td>{c}</td><td class="n">R$ {fx:,.0f}</td>'
               f'<td class="c">{pill}</td><td class="n">{eqs}</td><td class="n">{mks}</td>'
               f'<td class="c">{dvs}</td></tr>').replace(f'R$ {fx:,.0f}', f'R$ {fx:,.0f}'.replace(',','.'))
    cards=''.join(f'<div class="ac {cl}"><div class="h">{h}</div><div class="c">{c}</div></div>'
                  for h,c,cl in ACHADOS)
    nota=('<div class="nota"><div class="h">Como ler a coluna “equivalente CLT”</div>'
      'Comparar uma nota de PJ com um salário de carteira infla a diferença, porque a nota do PJ já '
      'embute o que na CLT seria encargo. Para ficar na mesma base, dividi o valor do PJ por <b>1,33</b> — '
      'o mesmo fator de encargos que a empresa já usa na aba de custo fixo. <b>Depois dessa correção, os '
      'marceneiros estão praticamente no mercado (+3%), e não 37% acima</b>; e a vaga de Marceneiro Júnior '
      'está <b>16% abaixo</b>, o que explica por que ela não é preenchida. '
      'Bruna e Deivison ficaram sem referência: não levantei dado de mercado para gestor de produção nem '
      'para arquiteta gestora de projetos — posso buscar se você quiser.</div>')
    return (f'<section class="sheet">{topo("Análise de remuneração","O quadro de hoje contra o mercado","Folha 2 de 4 · diagnóstico")}'
            f'<div class="body"><div class="sec"><span class="bar"></span>Posição de cada cargo frente ao mercado'
            f'<span class="hint">· CAGED e agregadores · MG e BH · out–nov/2026 · valores fixos, sem comissão e sem benefício</span></div>'
            f'<table class="tb"><thead><tr><th>Pessoa</th><th>Cargo</th><th class="c">Fixo hoje</th>'
            f'<th class="c">Vínculo</th><th class="c">Equivalente CLT<small>nota &divide; 1,33</small></th>'
            f'<th class="c">Mercado<small>referência</small></th><th class="c">Desvio</th></tr></thead>'
            f'<tbody>{rows}</tbody></table>{nota}'
            f'<div class="sec" style="margin-top:3mm"><span class="bar"></span>Nove falhas estruturais encontradas</div>'
            f'<div class="ach" style="margin-top:2mm">{cards}</div>'
            f'</div>{rodape("Análise de remuneração · fontes: CAGED/Salario.com.br, Indeed · nov–dez 2026","Valvic Marcenaria · dezembro de 2026")}</section>')

# ---------- FOLHA 3 · projecao PJ -> CLT ----------
PJS = [("Bruna","Gestora de Projetos",4000),("Deivison","Gestor de Produção",4500),
       ("Lorrana","Projetista",4800),("Lucas","Projetista",4800),
       ("Joelson","Operador de Máquinas",3800),("Cezar","Marceneiro Pleno",4000),
       ("Ramon","Marceneiro",4000)]
VAGAS_PJ = [("— vaga —","Marceneiro Sênior",4800),("— vaga —","Marceneiro Júnior · ponto médio",3250)]
F_ENC = 1.33

def br(v): return ('R$ ' + f'{v:,.0f}').replace(',','.')

ONDAS = [
 ("Onda 0 · já","Toda vaga nova entra CLT","R$ 0","de custo adicional hoje",
  "As duas vagas abertas — <b>Marceneiro Sênior e Marceneiro Júnior</b> — já saem em carteira. "
  "Não custa nada agora porque ninguém ocupa o posto, e <b>para de crescer o passivo</b> a cada contratação."),
 ("Onda 1 · 1º trimestre","Maior risco primeiro","+ R$ 2.325","por mês · Cezar, Ramon e Joelson",
  "São os três com jornada, subordinação e exclusividade mais evidentes — <b>os mais frágeis numa reclamação</b>. "
  "Migrar primeiro quem mais expõe a empresa, não quem é mais barato."),
 ("Onda 2 · 2º trimestre","Projeto e programação","+ R$ 1.892","por mês · Lorrana e Lucas",
  "Têm mais argumento de autonomia que a produção, então aguentam esperar. "
  "Na migração, aproveite para <b>criar o degrau de Projetista Júnior</b> que falta na trilha da Lorrayne."),
 ("Onda 3 · 2º semestre","Gestão","+ R$ 1.674","por mês · Bruna e Deivison",
  "Por último, a camada de gestão — e junto com ela a <b>correção da inversão da folha 2</b>: "
  "não faz sentido migrar o Deivison mantendo-o abaixo dos projetistas que ele não coordena."),
]

def folha_ondas_html():
    cols=""
    for f,t,v,u,d in ONDAS:
        cols+=('<div class="fa"><div class="h"><div class="f">'+f+'</div><div class="t">'+t+'</div></div>'
               '<div class="c"><div class="rem"><div class="v">'+v+'</div><div class="u">'+u+'</div></div>'
               '<div style="font-size:8pt;line-height:1.32">'+d+'</div></div></div>')
    return cols

def folha_clt():
    def bloco(lst):
        out=''; t=[0,0,0,0,0]
        for p,c,x in lst:
            a = x/F_ENC          # CLT mesmo custo-empresa
            b = x*0.90           # CLT mesmo valor anual ao profissional
            cst = b*F_ENC        # custo-empresa nesse cenario
            d = cst-x
            t=[t[0]+x,t[1]+a,t[2]+b,t[3]+cst,t[4]+d]
            out+=(f'<tr><td><b>{p}</b></td><td>{c}</td><td class="n">{br(x)}</td>'
                  f'<td class="n">{br(a)}</td><td class="n"><b>{br(b)}</b></td>'
                  f'<td class="n">{br(cst)}</td><td class="n bad">+{br(d)}</td></tr>')
        return out,t
    r1,t1 = bloco(PJS)
    r2,t2 = bloco(VAGAS_PJ)
    tot=(f'<tr class="tot"><td colspan="2">Total · 7 PJ ocupados hoje</td>'
         f'<td class="n">{br(t1[0])}</td><td class="n">{br(t1[1])}</td>'
         f'<td class="n">{br(t1[2])}</td><td class="n">{br(t1[3])}</td>'
         f'<td class="n">+{br(t1[4])}</td></tr>')
    tot2=(f'<tr class="tot"><td colspan="2">Total · 2 vagas PJ ainda abertas</td>'
          f'<td class="n">{br(t2[0])}</td><td class="n">{br(t2[1])}</td>'
          f'<td class="n">{br(t2[2])}</td><td class="n">{br(t2[3])}</td>'
          f'<td class="n">+{br(t2[4])}</td></tr>')
    kpis=(f'<div class="ach" style="margin-top:0;margin-bottom:3mm">'
      f'<div class="ac med" style="flex:1 1 calc(33.333% - 2mm)"><div class="h">Cruzamento 1 · custo igual para a empresa</div>'
      f'<div class="c">Se o desembolso da empresa não pode subir, o salário CLT sai por <b>75% da nota de hoje</b>. '
      f'A folha dos sete fica em <b>{br(t1[1])}</b> de salário. <b>Ninguém aceita</b> — para o profissional é '
      f'perda de cerca de 10% no valor anual.</div></div>'
      f'<div class="ac" style="flex:1 1 calc(33.333% - 2mm);border-left-color:#2F6B4F;background:#f2f8f4">'
      f'<div class="h" style="color:#2F6B4F">Cruzamento 2 · valor anual igual para o profissional</div>'
      f'<div class="c">O CLT recebe <b>13,33 salários por ano</b> (12 + 13º + 1/3 de férias) contra 12 notas. '
      f'Salário = <b>90% da nota</b> mantém o bruto anual igual, e o FGTS entra como ganho extra. '
      f'Custo da folha vai de {br(t1[0])} para <b>{br(t1[3])}</b>.</div></div>'
      f'<div class="ac" style="flex:1 1 calc(33.333% - 2mm)"><div class="h">Cruzamento 3 · o líquido mensal — a armadilha</div>'
      f'<div class="c">Mesmo com o anual igual, o <b>líquido do mês cai cerca de 25%</b>: o MEI paga ~R$ 76 de imposto, '
      f'o CLT paga INSS e IRRF, e o 13º e as férias só chegam depois. <b>É aqui que a migração morre</b> se não for '
      f'explicada antes.</div></div></div>')
    nota=('<div class="nota"><div class="h">Três coisas que precisam do contador antes de qualquer proposta</div>'
      '<b>1. A comissão também vira salário.</b> Na CLT, comissão integra a remuneração para 13º, férias, FGTS e INSS. '
      'Hoje ela é paga a PJ sem encargo nenhum. <b>O aumento real de custo é maior que os +20% desta tabela</b> — não dá '
      'para dimensionar sem o histórico de comissão por pessoa. &nbsp;'
      '<b>2. O fator 1,33.</b> É o que a empresa já usa. No Simples Anexo II a CPP está dentro do DAS, então não há os 20% '
      'de INSS patronal à parte: o encargo real fica entre <b>27% e 33%</b>, conforme se provisione ou não a multa de 40% '
      'do FGTS. Confirmar o anexo muda a conta toda. &nbsp;'
      '<b>3. Passivo de pejotização.</b> Sete PJ com jornada, subordinação e exclusividade são sete reclamações possíveis. '
      'A migração reduz risco futuro, <b>mas não apaga o passado</b> — convém saber o tamanho antes de mexer.</div>')
    return (f'<section class="sheet">{topo("Projeção PJ → CLT","Quanto custa migrar a empresa inteira para carteira","Folha 3 de 4 · simulação")}'
            f'<div class="body"><div class="sec"><span class="bar"></span>Os três cruzamentos</div>{kpis}'
            f'<div class="sec"><span class="bar"></span>Pessoa a pessoa'
            f'<span class="hint">· valores mensais · fixo apenas, sem comissão · fator de encargo 1,33</span></div>'
            f'<table class="tb"><thead><tr><th>Pessoa</th><th>Cargo</th>'
            f'<th class="c">Nota PJ hoje<small>= custo-empresa</small></th>'
            f'<th class="c">Cenário A<small>CLT com o mesmo custo</small></th>'
            f'<th class="c">Cenário B<small>CLT com o mesmo valor anual</small></th>'
            f'<th class="c">Custo-empresa<small>no cenário B</small></th>'
            f'<th class="c">Δ custo<small>por mês</small></th></tr></thead>'
            f'<tbody>{r1}{tot}{r2}{tot2}</tbody></table>{nota}'
            f'<div class="sec" style="margin-top:4mm"><span class="bar"></span>Caminho recomendado<span class="hint">· migrar em ondas, não de uma vez — o caixa absorve e cada onda ensina a seguinte</span></div>'
            f'<div class="fases" style="flex:0 0 auto">{folha_ondas_html()}</div>'
            f'</div>{rodape("Projeção PJ → CLT · simulação para decisão · confirmar com a contabilidade","Valvic Marcenaria · dezembro de 2026")}</section>')

# ---------- FOLHA 4 · novo cargo ----------
COMP = {
 1:["Planilha em nível avançado e lançamento em sistema (CalcMe)",
    "Curva ABC, inventário rotativo e endereçamento de almoxarifado",
    "Leitura de nota fiscal e conferência fiscal de entrada",
    "Negociação com fornecedor e mapa de cotação",
    "Custo logístico, roteirização e consolidação de carga"],
 2:["Leitura de projeto executivo o bastante para levantar insumo",
    "Formação de custo de insumo para alimentar o orçamento",
    "Apuração da economia logística gerada, com número",
    "Rotina de reposição e ponto de pedido"],
 3:["Gestão de pessoas — primeira experiência coordenando alguém",
    "Nesting e aproveitamento de chapa junto com a programação",
    "Apuração de margem de contribuição por serviço",
    "Cálculo de capacidade produtiva e desenho de processo (POP)"],
 4:["Prospecção e gestão de carteira B2B no mercado moveleiro",
    "Contrato de prestação de serviço e condições comerciais",
    "Leitura de P&L da unidade — receita, custo, margem",
    "Formação da própria equipe"],
}

FASES = [
 ("Fase 1 · 1º ao 2º mês","Analista de Suprimentos<br>e Almoxarifado","Entra implantando. Nada existe ainda — ele constrói.",
  "R$ 2.500","+ R$ 500 VR + vale-transporte · CLT · sem variável",
  ["Implantar o <b>almoxarifado da fábrica nova</b> do zero: layout, endereçamento e curva ABC de ferragens",
   "Estruturar o <b>controle de estoque</b> e todos os lançamentos no sistema",
   "Assumir <b>compras e cotações</b> (mínimo três fornecedores), hoje com a Karla",
   "<b>Gestão de sobras</b>: inventário de retalho e política de reaproveitamento",
   "Conferência de recebimento e de nota fiscal",
   "Implantar o <b>planejamento logístico</b> — carretos, Uber, roteirização — buscando economia desde já"],
  "Almoxarifado em operação · curva ABC implantada · 100% dos insumos no sistema · economia logística já medida"),

 ("Fase 2 · 2º ao 4º mês","Analista de Suprimentos<br>e Logística","Passa de quem organiza para quem economiza.",
  "R$ 3.200","+ benefícios · CLT · sem variável nesta fase",
  ["<b>Consolidar a economia logística</b> e apresentá-la com número, mês a mês",
   "Começa a <b>levantar informação de insumo para orçamento</b> — apoio direto ao Jonathan na venda",
   "Rotina de reposição e ponto de pedido rodando sozinha",
   "Apoio logístico contínuo ao Deivison",
   "Coringa da produção: cobre o que travar"],
  "Economia logística comprovada em dois meses · três orçamentos levantados sem erro · estoque sem ruptura"),

 ("Fase 3 · 4º ao 6º mês","Coordenador de<br>Suprimentos","Começa a liderar e a desenhar a nova frente.",
  "R$ 4.000","+ benefícios · CLT · sem variável nesta fase",
  ["<b>Coordena o Almoxarife</b> — primeira pessoa sob ele: ferramentas, EPI, controle de uso e recebimento",
   "<b>Suporte ao corte e à programação</b>: nesting, aproveitamento de chapa e retalho",
   "Responde pelo <b>levantamento de insumo de todos os orçamentos</b>",
   "<b>Estrutura o piloto da prestação de serviço</b>: corte e filetagem para o mercado moveleiro",
   "<b>Propõe</b> a estruturação de precificação, capacidade e prazo do serviço — a definição é da diretoria",
   "Apura a margem real do piloto"],
  "Piloto rodando com margem apurada · almoxarife formado e autônomo · proposta de precificação entregue"),

 ("Fase 4 · a partir do 12º mês","Gestor da<br>Unidade de Serviços","A frente comercial nova, com ele à frente.",
  "~R$ 5.000","+ percentual sobre a margem da unidade",
  ["Encabeça a <b>frente comercial de prestação de serviços</b> ao mercado moveleiro",
   "Responde por <b>receita, margem e carteira</b> da unidade",
   "Estrutura a equipe própria da unidade",
   "<b>O percentual é definido no fim da fase 3</b>, com dados reais de margem — não antes"],
  "Marco de virada: a unidade se paga e passa a contribuir com a margem da empresa"),
]

def folha_cargo():
    cols=''
    for n,(f,t,p,v,u,itens,gate) in enumerate(FASES,1):
        lis=''.join(f'<li>{i}</li>' for i in itens)
        cps=''.join(f'<li>{i}</li>' for i in COMP[n])
        cols+=(f'<div class="fa"><div class="h"><div class="f">{f}</div><div class="t">{t}</div>'
               f'<div class="p">{p}</div></div><div class="c">'
               f'<div class="rem"><div class="v">{v}</div><div class="u">{u}</div></div>'
               f'<div class="bl">O que entrega</div><ul>{lis}</ul>'
               f'<div class="bl">O que precisa dominar</div><ul class="cp">{cps}</ul>'
               f'<div class="gate"><b>Porta para a fase seguinte</b>{gate}</div></div></div>')
    nota=('<div class="nota"><div class="h">Por que esses valores, e o que ficou em aberto</div>'
      '<b>A entrada em R$ 2.500 + R$ 500 de VR + vale-transporte</b> coloca ele na mesma faixa da Karla (nível 4) — '
      'coerente para a equipe e leve para o caixa agora. A escada sobe a cada fase e chega em <b>~R$ 5.000 + percentual</b> '
      'na fase 4, que é quando ele vira gestor de unidade. <b>Nenhum bônus é prometido nas fases 1, 2 e 3</b>: a única '
      'parcela variável aparece na fase 4, atrelada à margem. &nbsp;'
      '<b>Sobre o percentual:</b> não prometa um número que você ainda não pode calcular. Prometa a <b>regra</b> — '
      'percentual sobre a margem de contribuição da unidade, definido ao fim do piloto com dados reais, e registrado '
      'por escrito desde já. Regra escrita vale mais que número chutado e protege os dois lados. &nbsp;'
      '<b>⚠ Janela em aberto:</b> a fase 3 fecha no 6º mês e a fase 4 só abre no 12º. <b>Faltam seis meses sem degrau '
      'definido</b> — ou a fase 3 se estende até lá como período de consolidação, ou é preciso nomear o que acontece '
      'nesse intervalo. Decidir isso antes da proposta. &nbsp;'
      '<b>Antes da proposta:</b> escreva a fronteira com a Karla. Compras, cotação e carreto são dela hoje — sem isso '
      'no papel, os dois vão se atropelar na primeira semana.</div>')

    return (f'<section class="sheet">{topo("Cargo novo · trilha de evolução","Do almoxarifado à nova frente comercial","Folha 4 de 4 · proposta")}'
            f'<div class="body"><div class="sec"><span class="bar"></span>Quatro fases, cada uma com porta de saída'
            f'<span class="hint">· entra implantando o almoxarifado · sai gerindo a unidade de prestação de serviços</span></div>'
            f'<div class="fases">{cols}</div>{nota}'
            f'</div>{rodape("Cargo novo · Suprimentos → Unidade de Serviços · proposta para discussão","Valvic Marcenaria · dezembro de 2026")}</section>')

HTML = ('<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8">'
 '<title>Matriz de Cargos e Funções v3 — Valvic Marcenaria</title>'
 '<link rel="preconnect" href="https://fonts.googleapis.com">'
 '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
 '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700'
 '&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">'
 f'<style>{CSS}</style></head><body>'
 + folha_matriz() + folha_mercado() + folha_clt() + folha_cargo() +
 '</body></html>')

io.open('matriz-cargos-funcoes-v3.html','w',encoding='utf-8').write(HTML)
print('gerado: matriz-cargos-funcoes-v3.html')
