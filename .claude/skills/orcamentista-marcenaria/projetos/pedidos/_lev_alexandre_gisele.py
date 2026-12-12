# -*- coding: utf-8 -*-
"""ALEXANDRE E GISELE (Cond. Retiro do Chalé) — levantamento de insumos, sem preço  [12/12/2026]
Fonte: Ionah Pinho arquitetura & interiores — 3 folhas A4 só imagem (lidas a 300 dpi, giradas e recortadas):
  · MARCENARIA_ARM PISCINA 01 R01 (bancada gourmet: planta da bancada e planta do armário, esc. 1/25)
  · MARCENARIA_ARM PISCINA 02 R01 (bancada gourmet: cortes aa e bb + detalhe do puxador perfil cava)
  · MARCENARIA_ARM LAVANDERIA R00 (planta, planta interna e vista frontal, esc. 1/25)
Escopo vendido: ../alexandre-gisele/escopo-producao-alexandre-gisele.html (2 itens, linha Hettich).
Leitura completa em _leitura-alexandre-gisele.md. Projeto em cm.

Cores (rótulos do projeto e escopo):
  · Gourmet: frentes MDF Cafelatte Matt Arauco; caixaria e interno MDF Frapê Matt Arauco.
  · Lavanderia: tudo MDF Frapê Matt Arauco, externo e interno.
  ⚠ EXCEÇÃO À REGRA 21 NESTE PROJETO: o escopo vendido define o interno em Frapê Matt (não Branco TX) —
    caixaria, prateleiras, caixas de gaveta e fundos em Frapê Matt. Fundos em Frapê Matt 6 (⚠ Dúvida 1:
    confirmar se a Arauco tem o Frapê Matt em 6 mm).
Espessuras: o executivo desenha laterais e divisórias com 2 (18 mm) e elas sustentam o granito → montantes em
  Frapê 18; base, travessas e caixas de gaveta em Frapê 15; prateleiras > 70 cm em 18; fundos em 6.
Puxador: perfil cava de alumínio bronze no topo de TODAS as frentes (detalhe "Utilizar modelo puxador"):
  o perfil ocupa ~3 cm da faixa de cada frente → altura da frente em MDF = faixa cotada − 3.
⛔ FORA: bancadas, tanques, frontões e o "apoio vertical da bancada em pedra" (granito Branco Siena — pedra não é
  nossa), cubas, metais, churrasqueira e meia parede existentes, sóculo de 10 (alvenaria recuada ~10, hachura
  cinza das paredes nos cortes — obra; ver Dúvida 3).
"""
from base import *

CL18 = 'MDF Cafelatte Matt Arauco 18'
FM15, FM18, FM6 = 'MDF Frapê Matt Arauco 15', 'MDF Frapê Matt Arauco 18', 'MDF Frapê Matt Arauco 6'


# ── helpers deste projeto ────────────────────────────────────────────────
def perfil_cava(it, larg, nome):
    """Perfil puxador cava em alumínio bronze, no topo da frente: metros = largura da frente."""
    F(it, f'Perfil puxador cava bronze (m) · {nome}', round(larg / 100, 3), 'Perfil puxador cava bronze')  # ⚠ chave nova


def fita3(c, l):
    """Frente com o perfil cava no topo: fita nas duas laterais e na base (o topo morre no perfil)."""
    return (2 * c + l) / 100


def gaveta(it, n, l, a, vao, prof, frente, nome, alt_caixa=None):
    """Gaveta/gavetão: frente na cor (fita em 3 arestas) + caixa em Frapê Matt 15 (laterais, testa e traseira)
    + fundo Frapê Matt 6 + 1 par de corrediças Hettich ocultas de extração total + perfil cava na largura."""
    ac = alt_caixa or a - 5
    li = vao - 6                                   # testa e traseira entre as laterais da caixa (folga das corrediças)
    P(it, f'{nome} · frente', a, l, n, frente, fita3(a, l))
    P(it, f'{nome} · caixa: lateral', prof - 5, ac, 2 * n, FM15, (prof - 5) / 100)
    P(it, f'{nome} · caixa: testa e traseira', li, ac, 2 * n, FM15, li / 100)
    P(it, f'{nome} · caixa: fundo', li + 1, prof - 6, n, FM6, 0)
    F(it, f'Corrediça Hettich oculta, extração total · {nome.lower()}', n, 'Corrediça Hettich')
    for _ in range(n): perfil_cava(it, l, nome.lower())


def porta(it, nome, a, l, frente, dob_nome='Dobradiça Hettich'):
    P(it, nome, a, l, 1, frente, fita3(a, l))
    F(it, f'{dob_nome} · {nome.lower()}', ndob(a), 'Dobradiça Hettich')
    perfil_cava(it, l, nome.lower())


def frente_basculante_baixo(it, l, a, mat, nome):
    """Frente basculante que ABRE PARA BAIXO (dobradiça na base, apoiada na horizontal fixa) + 2 pistões com
    amortecimento. Não é a báscula de HK-xs (que abre para cima) — por isso não leva articulador.
    O projeto chama de "porta basculante"; aqui ela se chama "frente tombante" porque o conferir_um.py liga
    toda peça com "bascula" no nome ao HK-xs (ver a leitura)."""
    P(it, f'{nome} (abre para baixo)', a, l, 1, mat, fita3(a, l))
    F(it, f'Dobradiça Hettich · {nome.lower()}', 2, 'Dobradiça Hettich')
    F(it, f'Pistão com amortecimento · {nome.lower()}', 2, 'Pistão com amortecimento')
    perfil_cava(it, l, nome.lower())


# ══ GOURMET · ARMÁRIO EM L SOB A BANCADA GOURMET ═════════════════════════
# Folhas PISCINA 01 (planta do armário) e PISCINA 02 (cortes aa e bb). Bancada em L de granito:
#   braço da parede (churrasqueira) 165 × 60  = 2 | 88 (módulo da cuba) | 2 | 73 (canto)
#   braço da meia parede 186 × 50            = 60 | 46 (porta de canto) | 80 (gaveteiro); 106 | 2 | 76 | 2
# Altura 85 = pedra 10 + armário 65 + sóculo 10 (alvenaria recuada). Corpo com 58 de fundo no braço da parede e
# 48 no braço da meia parede (+ 2 da frente). Frentes sobrepostas: 90 | 25 no braço da parede, 46 | 80 no outro.
# Faixas de frente (com o perfil cava de ~3 no topo de cada uma): cuba 32,5 + 32,5; gaveteiro 15 + 25 + 25;
# portas de canto 65 → frentes em MDF de 29,5 / 12 / 22 / 62.
A = 'Gourmet'
H = 65
it = item(A, 'Armário em L sob a bancada gourmet', '165 + 186 (L) × 65 (+ sóculo 10 de alvenaria) × 60 / 50')

# — módulo da cuba (2 | 88 | 2, fundo 58): frente basculante sobre gavetão, horizontal fixa entre os dois
P(it, 'Módulo da cuba · lateral esquerda (encosta na churrasqueira)', H, 58, 1, FM18, H / 100)
P(it, 'Divisória entre o módulo da cuba e o canto', H, 58, 1, FM18, H / 100)
P(it, 'Módulo da cuba · base', 88, 58, 1, FM15, 0.88)
P(it, 'Módulo da cuba · travessa superior (frente e fundo, sob a pedra)', 88, 10, 2, FM15, 0)
P(it, 'Módulo da cuba · horizontal fixa (prateleira entre a frente tombante e o gavetão) · sem suporte',
  88, 55, 1, FM18, 0.88)
P(it, 'Módulo da cuba · fundo (recorte para a hidráulica)', 89, H - 1, 1, FM6, 0)
frente_basculante_baixo(it, 90, 29.5, CL18, 'Frente tombante da cuba')
gaveta(it, 1, 90, 29.5, 88, 58, CL18, 'Gavetão sob a cuba', alt_caixa=22)

# — canto em L (73 × 58 ao longo da parede + 46 × 48 no braço): duas portas de giro independentes, 25 e 46,
#   cada uma articulada na divisória do módulo vizinho com dobradiça 180°; prateleira em L
P(it, 'Divisória entre o canto e o gaveteiro', H, 48, 1, FM18, H / 100)
P(it, 'Canto · base, trecho ao longo da parede', 73, 58, 1, FM15, 0.25)
P(it, 'Canto · base, trecho do braço da meia parede', 46, 48, 1, FM15, 0.46)
P(it, 'Canto · travessa superior frontal, trecho da porta de 25', 23, 10, 1, FM15, 0)
P(it, 'Canto · travessa superior frontal, trecho da porta de 46', 46, 10, 1, FM15, 0)
P(it, 'Canto · travessa superior de fundo na parede da churrasqueira', 73, 10, 1, FM15, 0)
P(it, 'Canto · travessa superior de fundo na meia parede', 104, 10, 1, FM15, 0)
P(it, 'Canto · fundo na parede da churrasqueira', 73, H - 1, 1, FM6, 0)
P(it, 'Canto · fundo na meia parede', 104, H - 1, 1, FM6, 0)
prat(it, 1, 73, 58, FM18, True, 'Prateleira em L do canto · trecho ao longo da parede')
prat(it, 1, 46, 48, FM18, True, 'Prateleira em L do canto · trecho do braço (emenda no trecho da parede)')
porta(it, 'Porta de giro do canto · 25 (braço da parede)', 62, 25, CL18, 'Dobradiça Hettich 180°')
porta(it, 'Porta de giro do canto · 46 (braço da meia parede)', 62, 46, CL18, 'Dobradiça Hettich 180°')

# — gaveteiro (106 | 2 | 76 | 2 de pedra, fundo 48): gaveta 15 + 2 gavetões 25, frentes de 80
P(it, 'Gaveteiro · lateral junto ao apoio de pedra (fixa as corrediças)', H, 48, 1, FM18, H / 100)
P(it, 'Gaveteiro · base', 74, 48, 1, FM15, 0.74)
P(it, 'Gaveteiro · travessa superior (frente e fundo, sob a pedra)', 74, 10, 2, FM15, 0)
P(it, 'Gaveteiro · fundo', 76, H - 1, 1, FM6, 0)
gaveta(it, 1, 80, 12, 74, 48, CL18, 'Gaveta do gaveteiro', alt_caixa=9)
gaveta(it, 2, 80, 22, 74, 48, CL18, 'Gavetão do gaveteiro', alt_caixa=18)


# ══ LAVANDERIA · ARMÁRIO SOB A BANCADA DA LAVANDERIA ═════════════════════
# Folha LAVANDERIA R00. 166 = 2 | 80 | 2 | 80 | 2 entre o lado livre (máquinas) e a parede; fundo 58 + porta 2.
# Altura 83 = pedra 5 + armário 68 + sóculo 10. 4 portas de giro de 41,5 (faixa 68 − 3 do perfil cava = 65),
# abrindo aos pares pelo meio (as das pontas na lateral, as do meio na divisória). Prateleira removível interna.
# Tudo em Frapê Matt (externo e interno).
A = 'Lavanderia'
H = 68
it = item(A, 'Armário sob a bancada da lavanderia', '166 × 68 (+ sóculo 10) × 60')
P(it, 'Lateral aparente esquerda (lado das máquinas)', H, 58, 1, FM18, (H + 58) / 100)
P(it, 'Divisória central (sob a pedra, entre os tanques)', H, 58, 1, FM18, H / 100)
P(it, 'Lateral direita (encosta na parede)', H, 58, 1, FM18, H / 100)
P(it, 'Base · um por módulo', 80, 58, 2, FM15, 0.80)
P(it, 'Travessa superior (frente e fundo, sob a pedra) · por módulo', 80, 10, 4, FM15, 0)
P(it, 'Fundo · um por módulo (recorte para a hidráulica dos tanques)', 81, H - 1, 2, FM6, 0)
prat(it, 2, 80, 58, FM18, True, 'Prateleira removível interna · uma por módulo')
for i in range(1, 5):
    porta(it, f'Porta de giro {i}', 65, 41.5, FM18)
