# -*- coding: utf-8 -*-
"""SANDRA DUARTE — Sala de TV: rack e painel de TV · levantamento de insumos, sem preço  [12/12/2026]
Fonte: executivo AJUSTADO de 19/11/2026 (Valvic Marcenaria, resp. técnica Bruna Castro, "HACK PAINEL",
2 folhas A3, escala 1/25, medidas em CM). Leitura completa em _leitura-sandra.md. "≈" = medida estimada.
⛔ O orçamento de outubro (prancha da arq. Junia Ordones, corte-sandra-rack.py) NÃO foi usado para medida:
   só para entender o produto e para a comparação no fim da leitura.

Cores (legenda da folha 01 e "materiais usados" da folha 02): MDF Guararapes Linha Metalic, cor Champagne.
  · Peças de 3 cm (laterais, divisória, base, fundo do corpo, prateleira suspensa, painel) = DUAS CHAPAS DE 15
    COLADAS. Premissa da casa (já usada neste projeto em outubro): onde uma face NÃO aparece (face de baixo da
    base, face de trás do fundo, face do painel contra a parede) a camada oculta vai em Branco TX; a camada
    aparente em Metalic Champagne. As portas são de VIDRO reflecta: o interior do corpo aparece através delas
    (e o nicho é aberto) — por isso o interior fica em Metalic, e não em Branco TX (regra 21 não se aplica a
    vitrine; ver Dúvida 4).
  · Peças de 1,8 (fundo interno elevado, calços laterais do vão das portas, frente e laterais do rodapé recuado):
    Metalic 18, como a prancha cota. Partes ocultas do rodapé (traseira, chapa dos rodízios, nicho do driver)
    em Branco TX 15 (caixaria interna da casa).
  · Fita: borda de peça de 3 cm leva UMA fita larga (35 mm) — os metros vão na camada da frente; a camada de
    trás fica com fita 0.
⛔ FORA: pontos elétricos e recortes (mão de obra), driver/fonte do LED (regra 20 — a prancha só deixa
   "espaço para driver"), retirada de painel existente, pintura do metalon (fica embutido, não aparece).
"""
from base import *

A = 'Sala de TV'
# ⭐ [Jonathan 12/12/2026] "não tem branco TX em nada, será apenas metallic suede. Pode considerar 2 chapas."
#   Todas as camadas (aparente e oculta) e as peças de 1,8 vão no mesmo MDF; a compra é fixada em 2 chapas.
MC15 = 'MDF Metallic Suede 15'
MC18 = MC15
BR15 = MC15
CHAPAS = {MC15: 2}


def dupla(it, nome, c, l, q, frente, tras, fita):
    """Peça de 3 cm = duas chapas de 15 coladas. A fita (uma só, larga) vai na camada da frente."""
    P(it, f'{nome} · camada 1 (face aparente)', c, l, q, frente, fita)
    P(it, f'{nome} · camada 2 ({"face aparente" if tras == frente else "face oculta"})', c, l, q, tras, 0)


# ══ 1 · RACK DE TV ════════════════════════════════════════════════════════
# Folha 01: planta interna (04), planta de baixo (05), elevação 01, elevação 01-interno, corte AA, planta /
# elevação / perspectiva da estrutura de metalon. 138 × 83 × 35 (L × A × P).
#   Largura (planta interna):  3 | 17 nicho | 3 | 1,8 | 108,4 | 1,8 | 3 = 138  (portas 56 + 56 = 112)
#   Altura:  rodapé recuado 9,5 + folga 0,5 = 10 | base 3 | fundo interno 1,8 | 26,5 | vidro 0,8 | 26,5 |
#            tampo de vidro 1,5 (= 70) | 10 livres | prateleira suspensa 3 (= 83).
#   Lateral esquerda 10 → 68,5 (o tampo de vidro passa por cima, bisotado na lateral esquerda);
#   lateral direita 10 → 83 (73 — recebe o metalon e segura a prateleira suspensa).
#   Profundidade (planta interna / corte): fundo 3 | interior 30,2 | porta 1,8 = 35.
it = item(A, 'Rack de TV', '138 × 83 × 35')
dupla(it, 'Rack · lateral esquerda 3 cm (sob o tampo de vidro)', 58.5, 35, 1, MC15, MC15, 0.59)
dupla(it, 'Rack · lateral direita 3 cm (sobe a 83, metalon embutido)', 73, 35, 1, MC15, MC15, 1.08)
dupla(it, 'Rack · divisória 3 cm entre o nicho e o vão envidraçado', 55.5, 32, 1, MC15, MC15, 0.56)
dupla(it, 'Rack · base do corpo 3 cm (face de baixo oculta)', 132, 35, 1, MC15, BR15, 1.32)
dupla(it, 'Rack · fundo do corpo 3 cm (aparente pelo vidro e pelo nicho; trás contra o painel)',
      132, 55.5, 1, MC15, BR15, 0)
dupla(it, 'Prateleira suspensa fixa 3 cm (sobre o metalon, 10 acima do tampo)', 56, 35, 1, MC15, MC15, 0.91)
# 1,8 — fundo interno elevado (deixa à vista, atrás, o perfil de canto do LED) e calços do vão das portas
P(it, 'Rack · fundo interno elevado 1,8 · vão envidraçado (aparente pelo vidro)', 112, 24.2, 1, MC18, 1.12)
P(it, 'Rack · fundo interno elevado 1,8 · nicho (aparente)', 17, 26, 1, MC18, 0.17)
P(it, 'Rack · calço lateral 1,8 do vão envidraçado (recebe dobradiças e pinos)', 53.7, 30.2, 2, MC18, 0.54)
# rodapé recuado sobre rodízios (planta de baixo): 118 × 28 × 9,5, recuado 10 dos lados e 5 da frente,
#   folga 0,5 do piso, nicho de 20 × 8 na traseira para o driver (a 32 do início do rodapé)
P(it, 'Rodapé recuado (base sobre rodízios) · frente 1,8 aparente', 118, 9.5, 1, MC18, 0.19)
P(it, 'Rodapé recuado (base sobre rodízios) · lateral 1,8 aparente', 24.4, 9.5, 2, MC18, 0)
P(it, 'Rodapé recuado (base sobre rodízios) · traseira, trecho de 32', 32, 9.5, 1, BR15, 0)
P(it, 'Rodapé recuado (base sobre rodízios) · traseira, trecho de 66', 66, 9.5, 1, BR15, 0)
P(it, 'Rodapé recuado (base sobre rodízios) · nicho do driver: frente (20 + 2 × 1,8)', 23.6, 9.5, 1, BR15, 0)
P(it, 'Rodapé recuado (base sobre rodízios) · nicho do driver: lateral', 8, 9.5, 2, BR15, 0)
P(it, 'Rodapé recuado (base sobre rodízios) · chapa inferior dos rodízios', 114.4, 24.4, 1, BR15, 0)
F(it, 'Rodízio giratório oculto de embutir · 4 no rodapé (planta de baixo)', 4, 'Rodízio giratório oculto')  # ⚠ chave nova
# estrutura de metalon 2×2 embutida (planta, elevação e perspectiva da estrutura):
#   2 × 59 + 35 no plano da prateleira, 2 montantes de 73 na lateral direita, 35 embaixo, na base = 3,34 m
F(it, 'Metalon 20×20 embutido · estrutura da prateleira suspensa (2×59 + 35 + 2×73 + 35) (m)', 3.34,
  'Metalon 20×20')                                                                    # ⚠ chave nova
# vidro reflecta champagne (vidraceiro): tampo, prateleiras e portas
M2(it, 'Vidro reflecta champagne 15 mm · tampo 135 × 35, bisotado na frente e na lateral esquerda, '
       'lapidado no resto (vidraceiro)', 135, 35, 1, 'Vidro reflecta champagne 15 mm bisotado')
M2(it, 'Vidro reflecta champagne 8 mm · prateleira do vão das portas 108 × 25, lapidada (vidraceiro)',
   108, 25, 1, 'Vidro reflecta champagne 8 mm')
M2(it, 'Vidro reflecta champagne 8 mm · prateleira do nicho 16,6 × 25, lapidada (vidraceiro)',
   16.6, 25, 1, 'Vidro reflecta champagne 8 mm')
F(it, 'Pino de prateleira champagne · 4 por prateleira de vidro (2 prateleiras)', 8, 'Pino de prateleira')  # ⚠ chave nova
# 2 portas de giro de vidro em perfil extrafino, 56 × 55,5 cada (embutidas entre a divisória e a lateral)
M2(it, 'Vidro reflecta champagne 4 mm · folha de porta de giro 56 × 55,5 em perfil extrafino (⚠ espessura '
       'não cotada — Dúvida 2)', 56, 55.5, 2, 'Vidro reflecta champagne 4 mm')
F(it, 'Perfil extrafino de alumínio champagne · quadro das 2 portas de vidro, 2 × (2 × 56 + 2 × 55,5) (m)',
  4.46, 'Perfil extrafino para porta de vidro')                                       # ⚠ chave nova
F(it, 'Dobradiça para porta de vidro em perfil de alumínio · 2 por folha de 55,5', 4, 'Dobradiça para vidro')  # ⚠ chave nova
F(it, 'Puxador Slim Luna Rometal champagne 15 cm · 1 por folha (a prancha desenha 1 no encontro — Dúvida 3)',
  2, 'Puxador')
# LED: perfil metálico de canto 45° (16 × 16) com fita 3000K 7 W, no canto de trás, sobre a base, nos dois vãos
F(it, 'Fita de LED 110 V 3000K em perfil de canto 45° · nicho 17 + vão das portas 108,4 (m)', 1.26, 'LED conjunto')
# ⛔ sem driver/fonte (regra 20) — a prancha deixa "espaço para driver" no rodapé: registrado na leitura.
# ⛔ sem perfil de piso: o rack anda sobre rodízios, o rodapé fica a 0,5 do piso.

# ══ 2 · PAINEL DE TV ══════════════════════════════════════════════════════
# Elevação 01 e corte AA: 143,2 × 229 (lado direito) / 222,7 (lado esquerdo: recorte de 54,9 × 6,3 no alto),
# espessura 3 (= 2 × 15) afastado 1 da parede, APOIADO NO RODAPÉ existente (base a 10 do piso — não toca o
# piso). Liso, dois frisos de 6 mm em perfil laqueado [decisão comercial 19/10], de ponta a ponta:
# a 32,1 do topo esquerdo (38,4 do direito) e a 83 do piso, na altura do topo do rack.
it = item(A, 'Painel de TV', '143,2 × 229 × 3')
P(it, 'Painel · camada da frente Metalic 15 (recorte de 54,9 × 6,3 no canto superior esquerdo)',
  229, 143.2, 1, MC15, round((229 + 222.7 + 88.3 + 54.9 + 6.3) / 100, 2))
P(it, 'Painel · camada de trás Branco TX 15 (contra a parede, oculta)', 229, 143.2, 1, BR15, 0)
P(it, 'Painel · sarrafo de fixação (afastamento da parede, sobre o rodapé)', 229, 10, 4, BR15, 0)
F(it, 'Perfil de friso laqueado · 2 frisos de 6 mm × 143,2 (m)', 2.86, 'Perfil de friso laqueado')  # ⚠ chave nova
# ⛔ sem perfil de piso: o painel apoia no rodapé, a 10 do piso.
