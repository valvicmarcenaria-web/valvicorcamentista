#!/usr/bin/env python3
# Planilha de APONTAMENTO DIARIO da CNC - Valvic (A4 retrato, 1 pagina).
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
_B=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.join(_B,"apontamento_diario_cnc.pdf")
LOGO=os.path.join(_B,"logo_clean.png")
W,H=A4
NAVY=colors.HexColor("#1F3A5F"); GREY=colors.HexColor("#666"); LINE=colors.HexColor("#b9b9b9")
AMBER=colors.HexColor("#B8860B"); GREEN=colors.HexColor("#3F7D51"); REDH=colors.HexColor("#9c3b35")
c=canvas.Canvas(OUT,pagesize=A4)
p=12*mm

def fline(x,y,x2,w=0.6,col=LINE):
    c.setStrokeColor(col); c.setLineWidth(w); c.line(x,y,x2,y)
def field(x,y,lab,x2,fs=8.2):
    c.setFont("Helvetica-Bold",fs); c.setFillColor(colors.black); c.drawString(x,y,lab)
    lx=x+c.stringWidth(lab,"Helvetica-Bold",fs)+2*mm; fline(lx,y-0.5,x2); return x2
def chk(x,y,txt,s=3.0*mm,fs=8):
    c.setLineWidth(0.9); c.setStrokeColor(colors.black); c.rect(x,y,s,s)
    c.setFont("Helvetica",fs); c.drawString(x+s+1.6,y+0.5,txt)
    return x+s+1.6+c.stringWidth(txt,"Helvetica",fs)+4*mm
def secao(y,titulo,col,sub=""):
    c.setFillColor(col); c.rect(p,y-5.6*mm,W-2*p,6*mm,fill=1,stroke=0)
    c.setFillColor(colors.white); c.setFont("Helvetica-Bold",9); c.drawString(p+2*mm,y-4*mm,titulo)
    if sub:
        c.setFont("Helvetica-Oblique",7.5); c.drawRightString(W-p-2*mm,y-4*mm,sub)
    c.setFillColor(colors.black); return y-10*mm

# ===== CABECALHO =====
img=ImageReader(LOGO); iw,ih=img.getSize(); lw=30*mm; lh=lw*ih/iw
c.drawImage(img,p,H-11*mm-lh,width=lw,height=lh,mask='auto')
c.setFillColor(NAVY); c.setFont("Helvetica-Bold",13); c.drawRightString(W-p,H-12*mm,"APONTAMENTO DIÁRIO — CNC")
c.setFillColor(GREY); c.setFont("Helvetica",8); c.drawRightString(W-p,H-16.5*mm,"Controle de produção da usinagem")
fline(p,H-20*mm,W-p,0.6,colors.HexColor("#cccccc"))

y=H-26*mm
field(p,y,"Data:",p+45*mm); field(p+50*mm,y,"Operador:",p+120*mm); field(p+125*mm,y,"Máquina:",W-p)
y-=7.5*mm
field(p,y,"Horário de início:",p+55*mm); field(p+60*mm,y,"Horário de término:",W-p)

# ===== SEÇÃO 1: VÉSPERA (planejamento) =====
y-=6*mm
y=secao(y,"1) PREENCHER NA VÉSPERA (planejamento do dia seguinte)",NAVY,"1 dia antes de iniciar")
# tabela: Cliente | Ambiente | Qtd chapas | Cores e espessuras
cols=[("Cliente",0.24),("Ambiente",0.20),("Qtd chapas",0.12),("Cores e espessuras das chapas",0.44)]
tw=W-2*p; xs=[p];
for _,fr in cols: xs.append(xs[-1]+fr*tw)
rowh=7.0*mm; nrows=7
# cabeçalho
c.setFillColor(colors.HexColor("#eceff3")); c.rect(p,y-rowh,tw,rowh,fill=1,stroke=0)
c.setFont("Helvetica-Bold",7.6); c.setFillColor(colors.black)
for i,(nm,_) in enumerate(cols): c.drawString(xs[i]+2*mm,y-rowh+2.2*mm,nm)
c.setStrokeColor(LINE); c.setLineWidth(0.5)
ytop=y; ybot=y-rowh-nrows*rowh
for r in range(nrows+1):
    yy=y-rowh-r*rowh; fline(p,yy,p+tw,0.5)
fline(p,ytop,p+tw,0.7);
for xv in xs: c.line(xv,ytop,xv,ybot)
c.line(p+tw,ytop,p+tw,ybot)
y=ybot-5*mm

# ===== SEÇÃO 2: APONTAMENTO DO DIA (manhã e fim) =====
y=secao(y,"2) APONTAMENTO DO DIA — o que foi cortado",GREEN,"manhã e fim do dia")
def bloco_turno(y,titulo):
    c.setFont("Helvetica-Bold",8.4); c.setFillColor(GREEN); c.drawString(p,y,titulo); c.setFillColor(colors.black)
    field(p+42*mm,y,"Qtd chapas cortadas:",W-p)
    y-=6.2*mm
    c.setFont("Helvetica",7.6); c.drawString(p,y,"Quais chapas (cliente / cor / espessura):")
    y-=5.6*mm
    for _ in range(2): fline(p,y,W-p); y-=5.6*mm
    return y
y=bloco_turno(y,"MANHÃ")
y-=1*mm
y=bloco_turno(y,"FIM DO DIA")
y-=0.5*mm
field(p,y,"TOTAL de chapas no dia:",p+95*mm); c.setFont("Helvetica-Bold",8.2); c.setFillColor(GREY)
c.drawString(p+100*mm,y,"(planejado x cortado)"); c.setFillColor(colors.black)

# ===== SEÇÃO 3: AVARIAS =====
y-=6*mm
y=secao(y,"3) AVARIAS / PEÇAS COM DEFEITO",REDH)
xx=chk(p,y-1*mm,"Não teve avaria"); chk(xx,y-1*mm,"Teve avaria (preencher abaixo)")
y-=8*mm
ac=[("Cliente / Peça",0.33),("Qual avaria",0.37),("Causa / observação",0.30)]
xs2=[p]
for _,fr in ac: xs2.append(xs2[-1]+fr*tw)
arowh=7.0*mm; anrows=3
c.setFillColor(colors.HexColor("#f3eceb")); c.rect(p,y-arowh,tw,arowh,fill=1,stroke=0)
c.setFont("Helvetica-Bold",7.6); c.setFillColor(colors.black)
for i,(nm,_) in enumerate(ac): c.drawString(xs2[i]+2*mm,y-arowh+2.2*mm,nm)
atop=y; abot=y-arowh-anrows*arowh
c.setStrokeColor(LINE)
for r in range(anrows+1): fline(p,y-arowh-r*arowh,p+tw,0.5)
fline(p,atop,p+tw,0.7)
for xv in xs2: c.line(xv,atop,xv,abot)
c.line(p+tw,atop,p+tw,abot)
y=abot-7*mm
field(p,y,"Visto do operador:",p+95*mm); field(p+100*mm,y,"Visto Deivison:",W-p)

c.setFont("Helvetica-Oblique",7); c.setFillColor(GREY)
c.drawString(p,10*mm,"Valvic Marcenaria · Apontamento diário da CNC · preencher véspera + manhã + fim do dia")
c.showPage(); c.save(); print("PDF:",OUT)
