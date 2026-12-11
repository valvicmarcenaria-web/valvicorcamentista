#!/bin/bash
# Recorta os renders 3D das pranchas do Ceará para a proposta.
#
# As coordenadas vêm da leitura das 22 pranchas: a detecção automática funciona
# em prancha isolada, mas funde renders empilhados e confunde elevação colorida
# com foto. Com 12 ambientes, medir é mais rápido e mais seguro do que ajustar
# limiar.
#
#   nome  prancha  LARGxALT+X+Y  [colunas linhas]
set -u
P=/tmp/claude-0/-home-user-valvicorcamentista/7882701a-ab48-5bc5-bc38-040da97b2b38/scratchpad/d656/png
O=/tmp/claude-0/-home-user-valvicorcamentista/7882701a-ab48-5bc5-bc38-040da97b2b38/scratchpad/d656/renders
rm -rf "$O"; mkdir -p "$O"

corta () {   # nome  prancha  geometria  [cols linhas]
  local nome=$1 pr=$2 geo=$3 cols=${4:-1} lins=${5:-1}
  local L=${geo%%x*} resto=${geo#*x}
  local A=${resto%%+*}; resto=${resto#*+}
  local X=${resto%%+*} Y=${resto##*+}
  local lw=$(( L / cols )) lh=$(( A / lins )) n=0
  for ((i=0;i<lins;i++)); do for ((j=0;j<cols;j++)); do
    n=$((n+1))
    convert "$P/$pr.jpg" -crop ${lw}x${lh}+$((X+j*lw))+$((Y+i*lh)) +repage \
            -shave 5x5 -resize 1500x -quality 88 "$O/${nome}${n}.jpg"
  done; done
  echo "  $nome  ${n} imagem(ns) de ${lw}x${lh}"
}

corta cozinha    p01-cozinha       514x833+1103+800    1 3
corta servico    p04-servico       385x657+1087+735    1 2
corta banhomst   p07-banhomaster   410x230+2060+860    1 1
corta suite      p09-suite         882x514+1199+79     2 2
corta escrit     p11-escritorio    520x920+1460+480    1 3
corta banhosemi  p13-banhosemi     434x434+1647+319    1 1
corta gabriel1   p14-gabriel       530x290+1519+127    1 1
corta gabriel2   p14-gabriel       529x290+1519+431    1 1
corta gabriel3   p14-gabriel       529x290+1519+735    1 1
corta gustavo    p16-gustavo       514x914+1471+111    1 3
corta estarint   p18-estarintimo   770x430+1030+90     2 2
corta sala       p20-estarjantar   881x514+1119+1039   2 2
corta salaexist  p20-estarjantar   393x196+1608+1056   1 1
corta circul     p22-circulacao    1100x530+1190+540   3 1

# ⛔ O CLOSET (folha 8) NÃO TEM RENDER — só elevações. Entra a elevação, e na
#   proposta ela vai com a classe .dw (contain sobre fundo creme), do mesmo
#   jeito que foi feito na proposta da Jaqueline: render cortado lê bem, mas
#   elevação técnica cortada perde cota e módulo.
corta closetel   p08-closet        658x514+895+143     1 1
corta closetel2  p08-closet        658x498+143+895     1 1
