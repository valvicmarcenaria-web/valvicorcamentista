# -*- coding: utf-8 -*-
"""QUARTO MANUELA (Larissa e Rafael) — levantamento de material, sem preço  [11/12/2026]

Fonte: A Urbanística, arq. Paloma Fabíula Rodrigues Silva — "Projeto_Executivo_Quarto_Manuela_
Larissa_e_Rafael_05-11-2025.pdf" (20 folhas A4 retrato, carimbo out/2025, pranchas 01/19 a 19/19).
Leitura móvel por móvel, premissas e dúvidas em _leitura-manuela.md. "≈" = medida estimada pela escala.

Cores do executivo: MDF Guararapes Rosa Milkshake (RM) e MDF Guararapes Bilbao (BB).
⚠ A Elevação A (folha 5) troca as cores do painel do rack; a perspectiva (folha 14), a vista frontal
  (folha 15) e o render (folha 1) dizem painel ROSA e arco ripado BILBAO — seguido o que dizem os três.
⛔ FORA: tinta, papel de parede, gesso e fita de LED do gesso (2,75 m), plafon, spots, pendente,
  cortina, tapete, cadeira, TV 42", ar-condicionado, cama (box solto), mapa-múndi (memorial: DECORAÇÃO).
"""
from base import *

AMB = 'Quarto Manuela'


# ── helpers deste quarto ─────────────────────────────────────────────────
def ripas(it, nome, A, n, mat, fita=None):
    """Ripa de 2 cm tirada da chapa de 18 (seção 2 × 1,8), fita nas duas arestas longas.
    Detalhe "MARCENARIA - RIPADO" (folha 7): ripa 2, vão 2, sobre chapa de fundo."""
    P(it, nome, A, 2, n, mat, 2 * A / 100 if fita is None else fita)
    F(it, f'{nome} · usinagem (un)', n, 'Usinagem de ripa')


def rodape(it, L, prof, mat, nome, lat=1):
    """Rodapé de 7 recuado 5 da frente (vista lateral e perspectivas): frente e retorno aparente
    na cor, travessas internas em Branco (MDF tirado da chapa — regra 1, nada de pinus)."""
    P(it, f'{nome} · frente recuada', L - 2, 7, 1, mat, (L - 2) / 100)
    if lat: P(it, f'{nome} · retorno lateral aparente', prof - 7, 7, lat, mat, (prof - 7) / 100)
    P(it, f'{nome} · travessa interna', prof - 9, 7, max(2, round(L / 60) + 1), BR15, 0)


def gav(it, n, l, a, prof, frente, nome, sufixo=''):
    """Gaveta = base.gavetas() com os nomes da caixa sem a palavra "frente" (o conferir.py conta frente
    de gaveta pelo nome). Mesmas medidas: caixa em Branco 15, fundo Branco 6, uma corrediça por gaveta.
    Puxador NÃO sai daqui: cada móvel lança o seu (Slim, recorte, cava)."""
    li = l - 6.6
    P(it, f'{nome} · frente{sufixo}', l, a, n, frente)
    P(it, f'{nome} · lateral da caixa', prof - 5, a - 5, 2 * n, BR15, (prof - 5) / 100)
    P(it, f'{nome} · dianteira e traseira da caixa', li, a - 5, 2 * n, BR15, li / 100)
    P(it, f'{nome} · fundo da caixa', li + 1, prof - 6, n, BR6, 0)
    F(it, f'Corrediça · {nome.lower()}', n, 'Corrediça Hettich')


def sap(it, n, larg, prof, mat, nome):
    """= base.sapateira() (deslizante em corrediça, sem suporte — regra 18), com o móvel no nome (regra 11)."""
    P(it, nome, larg, prof, n, mat, larg / 100)
    F(it, f'Corrediça · {nome.lower()}', n, 'Corrediça Hettich')


def cnc(it, nome, n=1):
    F(it, nome, n, 'Recorte em CNC')                     # ⚠ chave nova, a cotar


def fecho(it, n=1):
    F(it, 'Fecho toque', n, 'Fecho toque')               # ⚠ chave nova, a cotar


# ══ 1 · GUARDA-ROUPA (folhas 9, 10 e 11; planta folha 2; Elevação D folha 8) ══════════════
# 295 × 267 × 60: corpo de 4 portas (2 + 102 + 2 + 102 + 2 = 210) + maleiro com báscula sobre a
# porta do quarto (2 + 81 + 2 = 85, caixa de 42 entre 220 e 262). Altura 7 rodapé + 255 + 5 testeira.
# Por fora Rosa Milkshake; INTERIOR em Branco TX [Jonathan 11/12/2026] "a quantidade de chapas Branco TX está errada, só os roupeiros gastam mais que isso"
# (o executivo rotula o interior em Rosa; vale a regra da casa: interior de armário fechado é Branco TX); puxador das
# portas em MDF Bilbao aplicado; báscula com "puxador estilo cava". Profundidade 60 (planta).
it = item(AMB, 'Guarda-roupa: 4 portas de abrir + maleiro basculante sobre a porta, Rosa Milkshake, '
               'puxador MDF Bilbao, 10 gavetas, 4 sapateiras, 3 cabideiros', '295 × 267 × 60')
# corpo de 210
P(it, 'Guarda-roupa · lateral aparente (lado da porta do quarto, até o gesso)', 260, 60, 1, RM18, (260 + 60) / 100)
P(it, 'Guarda-roupa · lateral contra a parede C', 255, 58, 1, BR15, 2.55)
P(it, 'Guarda-roupa · divisória central col. 1 | col. 2', 251, 57, 1, BR15, 2.51)
P(it, 'Guarda-roupa · base do corpo', 206, 58, 1, BR15, 2.06)
P(it, 'Guarda-roupa · teto do corpo', 206, 58, 1, BR15, 2.06)
P(it, 'Guarda-roupa · fundo do corpo (um por coluna)', 253, 104, 2, BR6, 0)
# coluna 1 (102): nicho 38 · prateleira · nicho 32 · horizontal · cabideiro 95 · horizontal · gaveteiro 49,5 + sapateira 50,5
prat(it, 1, 102, 58, BR18, nome='Guarda-roupa col. 1 · prateleira solta entre os nichos 38 e 32')
P(it, 'Guarda-roupa col. 1 · horizontal fixa sobre o cabideiro (sem suporte)', 102, 56, 1, BR18, 1.02)
P(it, 'Guarda-roupa col. 1 · horizontal fixa sobre o bloco de baixo (sem suporte)', 102, 56, 1, BR18, 1.02)
P(it, 'Guarda-roupa col. 1 · divisória gaveteiro | sapateira (80)', 80, 56, 1, BR15, 0.80)
gav(it, 4, 49.5, 20, 55, BR15, 'Guarda-roupa col. 1 · gaveta interna 49,5 × 20')
sap(it, 4, 50.5, 50, BR15, 'Guarda-roupa col. 1 · sapateira deslizante 50,5')
# coluna 2 (102): nicho 72 · horizontal · (50,5: cabideiro 137 + 2 gavetas) | (49,5: cabideiro 95 + horizontal + 4 gavetas)
P(it, 'Guarda-roupa col. 2 · horizontal fixa sob o nicho de 72 (sem suporte)', 102, 56, 1, BR18, 1.02)
P(it, 'Guarda-roupa col. 2 · divisória 50,5 | 49,5 (177)', 177, 56, 1, BR15, 1.77)
P(it, 'Guarda-roupa col. 2 dir. · horizontal fixa sobre o gaveteiro (sem suporte)', 49.5, 56, 1, BR15, 0.495)
gav(it, 2, 50.5, 20, 55, BR15, 'Guarda-roupa col. 2 esq. · gaveta interna 50,5 × 20')
gav(it, 4, 49.5, 20, 55, BR15, 'Guarda-roupa col. 2 dir. · gaveta interna 49,5 × 20')
F(it, 'Guarda-roupa · recorte de puxador 15 × 3 nas 10 frentes internas (m)', round(10 * 0.15, 2), 'Cava usinada')
F(it, 'Guarda-roupa · cabideiros (102 · 50,5 · 49,5)', 3, 'Cabideiro')
# portas
P(it, 'Guarda-roupa · porta de abrir 52,5 × 255', 255, 52.5, 4, RM18)
F(it, 'Guarda-roupa · dobradiças das portas (5 por porta de 255)', 4 * ndob(255), 'Dobradiça Hettich')
P(it, 'Guarda-roupa · puxador MDF Bilbao 3 × 120 aplicado na borda da porta', 120, 3, 4, BB18)
# maleiro sobre a porta (85 × 42 de caixa, 220 a 262 do piso)
P(it, 'Guarda-roupa maleiro · lateral junto ao corpo', 42, 58, 1, BR15, (42 + 58) / 100)
P(it, 'Guarda-roupa maleiro · lateral contra a parede A', 42, 58, 1, BR15, (42 + 58) / 100)
P(it, 'Guarda-roupa maleiro · base aparente (vista de quem passa na porta)', 81, 58, 1, RM18, 0.81)
P(it, 'Guarda-roupa maleiro · teto', 81, 58, 1, BR15, 0.81)
P(it, 'Guarda-roupa maleiro · fundo', 83, 40, 1, BR6, 0)
P(it, 'Guarda-roupa maleiro · báscula 85 × 44', 44, 85, 1, RM18)
F(it, 'Guarda-roupa maleiro · articulador da báscula', 1, 'Articulador Blum HK-xs')
puxador(it, 85, 'cava')                                       # "puxador estilo cava" na borda da báscula
# acabamentos
P(it, 'Guarda-roupa · testeira superior 5 cm · trecho do corpo (emenda na junção com o maleiro)', 210, 5, 1, RM18, 2.10)
P(it, 'Guarda-roupa · testeira superior 5 cm · trecho do maleiro', 85, 5, 1, RM18, 0.85)
P(it, 'Guarda-roupa maleiro · enchimento contra a parede A (folga 300 − 295)', 49, 5, 1, RM18, (49 + 5) / 100)
rodape(it, 210, 60, RM18, 'Guarda-roupa · rodapé 7')
piso(it, 2.10)

# ══ 2 · PAINEL RIPADO COM PORTA MIMETIZADA (folha 6; Elevação C folha 7; detalhe do ripado) ═══
# 120 × 267 na parede C, canto da janela: 7 fixo + porta 60 + 53 fixo (cota 54); 20 junto à janela
# vai ao gesso (267), os 100 restantes param no painel de teto de MDF (265). Porta 60 × 210 sobre o
# vão existente 60x210; bandeira de 55–57 sobre a porta. Ripas 2 × 2 a cada 2 (30 ripas na largura).
it = item(AMB, 'Painel ripado Bilbao com porta mimetizada (porta 60 × 210) e ar-condicionado sobre o ripado',
          '120 × 267 · porta 60 × 210')
P(it, 'Painel da porta · base fixa de 7 (piso ao gesso)', 267, 7, 1, BB18, 0)
P(it, 'Painel da porta · base fixa de 53 à direita da porta (piso ao teto de MDF)', 265, 53, 1, BB18, 2.65)
P(it, 'Painel da porta · base da bandeira sobre a porta', 56, 60, 1, BB18, 0.60)
P(it, 'Porta mimetizada · folha 60 × 210 (base do ripado)', 210, 60, 1, BB18)
F(it, 'Porta mimetizada · dobradiças', ndob(210), 'Dobradiça Hettich')
fecho(it, 1)                                                  # porta sem puxador desenhado: abre no toque
ripas(it, 'Painel da porta · ripas da faixa de 7', 267, 2, BB18)
ripas(it, 'Painel da porta · ripas do trecho fixo de 53', 265, 13, BB18)
ripas(it, 'Porta mimetizada · ripas sobre a folha', 210, 15, BB18)
ripas(it, 'Painel da porta · ripas da bandeira', 56, 15, BB18)
P(it, 'Painel da porta · sarrafo de fixação (MDF)', 265, 10, 2, BR15, 0)
P(it, 'Painel da porta · sarrafo de fixação da bandeira (MDF)', 60, 10, 1, BR15, 0)
piso(it, 0.60)                                                # 7 + 53 fixos; a folha da porta não leva

# ══ 3 · PAINEL DE MDF FIXADO NO GESSO (folha 12; rebaixamento folha 4; Elevações A e C) ═══════
# 100 × 300, Bilbao, H = 265, de parede a parede (A até C), sobre a escrivaninha e ao lado do
# cortineiro; 3 spots 10 × 10 (a 76,5 / 150 / 223,5). Maior que a chapa: emenda a 185 da parede A,
# entre o 2º e o 3º spot. Reforço no gesso é do gesseiro (nota da folha 4).
it = item(AMB, 'Painel de MDF Bilbao fixado no gesso (teto), com recorte de 3 spots', '100 × 300 (H 265)')
P(it, 'Painel de teto · trecho 1 (parede A até a emenda)', 185, 100, 1, BB18, 2 * 1.85)
P(it, 'Painel de teto · trecho 2 (emenda até a parede C)', 115, 100, 1, BB18, 2 * 1.15)
F(it, 'Painel de teto · recorte para spot embutido 10 × 10', 3, 'Recorte para spot')   # ⚠ chave nova, a cotar

# ══ 4 · CABECEIRA (folha 12; Elevação C folha 7; memorial folha 19) ════════════════════════
# Três arcos em Bilbao "com bordas salientes (moldura) e miolo rebaixado", moldura de 10:
#   arco 1  50 × 110 (miolo 30 × 90) · arco 2  50 × 100 (miolo 30 × 80, cota "40" lida como erro)
#   arco 3 100 × 135 (miolo 80 × 115). Largura total 200, sobre o rodapé existente (7).
# Regra 15 (moldura da mesma cor): base lisa + chapa usinada vazada, mesma medida e quantidade.
# LED: memorial "Cabeceira 315 cm" = os três semicírculos (78,5 + 78,5 + 157 = 314), luz por trás.
it = item(AMB, 'Cabeceira em 3 arcos Bilbao com moldura saliente (provençal) e LED por trás',
          '200 × 135 (arcos 50 × 110 · 50 × 100 · 100 × 135)')
for n, L, A, fe, fi in ((1, 50, 110, 2.49, 2.27), (2, 50, 100, 2.29, 2.07), (3, 100, 135, 3.27, 3.56)):
    P(it, f'Cabeceira arco {n} ({L} × {A}) · base lisa', A, L, 1, BB18, fe)
    P(it, f'Cabeceira arco {n} ({L} × {A}) · chapa usinada (moldura 10, miolo vazado)', A, L, 1, BB18, fe + fi)
F(it, 'Cabeceira · usinagem de moldura (folha)', 3, 'Usinagem de moldura')
P(it, 'Cabeceira · sarrafo espaçador atrás dos arcos (2 por arco, afasta da parede p/ a luz)', 85, 8, 6, BR15, 0)
led(it, 3.15)

# ══ 5 · MESINHA DE CABECEIRA (folha 13; planta folha 2: uma só, à direita da cama) ═══════════
# 50 × 50 × 40 (caixa 38 + frente ripada 2): corpo 40 sobre pés de 10 em Bilbao, 2 gavetas de 20
# com frente ripada Rosa (13 ripas 2 × 2 por frente), puxador Slim Prata no topo de cada gaveta.
# Vista sem gavetas: 2 + 46 + 2 × 2 + 17 + 2 + 17 + 2; horizontal interna e fundo em Branco TX (regra da casa).
it = item(AMB, 'Mesinha de cabeceira, 2 gavetas com frente ripada Rosa, pés Bilbao, puxador Slim Prata',
          '50 × 50 × 40')
P(it, 'Mesinha · tampo', 50, 38, 1, RM18)
P(it, 'Mesinha · lateral', 38, 38, 2, RM18, (38 + 38) / 100)
P(it, 'Mesinha · base (aparente por baixo)', 46.4, 38, 1, RM18, 0.46)
P(it, 'Mesinha · horizontal fixa entre as gavetas (sem suporte)', 46.4, 37, 1, BR15, 0.46)
P(it, 'Mesinha · fundo', 46.4, 38, 1, BR6, 0)
gav(it, 2, 50, 20, 36, RM18, 'Mesinha · gaveta 50 × 20', sufixo=' (base do ripado)')
slim(it, 2)
ripas(it, 'Mesinha · ripas das frentes (13 em cada uma das 2)', 20, 26, RM18)
P(it, 'Mesinha · pé cônico em MDF Bilbao 10 × 4', 10, 4, 4, BB18)

# ══ 6 · PAINEL DO RACK COM ARCO RIPADO (folhas 14, 15, 17, 18; Elevação A folha 5) ══════════════
# 190 × 192 sobre o rack (75 a 267), 4 de espessura: chapa Rosa na frente com o arco vazado
# (26 + 138 + 26; arco 138 × 156, raio 69) e, atrás, base de Bilbao em arco + ripas 2 × 2 Bilbao
# (35 ripas de 99 a 156, média 140,5 — conta feita ripa a ripa). Chapa Rosa > chapa: emenda
# horizontal a 7 do gesso. Fita na borda esquerda e no contorno do arco (aparece entre as ripas).
it = item(AMB, 'Painel de parede do rack em Rosa Milkshake com arco ripado Bilbao (TV 42" fora)',
          '190 × 192 × 4 · arco 138 × 156')
P(it, 'Painel do rack · chapa Rosa com o arco vazado', 190, 185, 1, RM18, round(1.85 + 3.91, 2))
P(it, 'Painel do rack · faixa superior (emenda horizontal a 7 do gesso)', 190, 7, 1, RM18, 0.07)
cnc(it, 'Painel do rack · recorte do arco em CNC')
P(it, 'Arco ripado · base em Bilbao recortada em arco', 156, 138, 1, BB18, 0)
ripas(it, 'Arco ripado · ripas (35, de 99 a 156, média 140,5)', 140.5, 35, BB18, fita=round(2 * 1.405 + 0.02, 2))
# enchimento de 18 (iguala a base de Bilbao do arco): tirado da SOBRA do Rosa 18 — não abre chapa de Branco 18
P(it, 'Painel do rack · enchimento de 18 atrás da chapa Rosa, fora do arco (sobra do Rosa 18)', 192, 10, 3, RM18, 0)
P(it, 'Painel do rack · enchimento de 18 acima do arco (sobra do Rosa 18)', 138, 10, 1, RM18, 0)
P(it, 'Painel do rack · enchimento da borda esquerda (aparente)', 192, 10, 1, RM18, 1.92)

# ══ 7 · RACK (folhas 14, 15, 17, 18) ═══════════════════════════════════════════════════════
# 190 × 75 × 35: 2 + 92 + 2 + 92 + 2; 7 rodapé recuado 5 + 2 + 64 + 2. Esquerda: 3 sapateiras
# (deslizantes, decisão de agosto); direita: nicho livre 92 × 64. 4 portas de abrir 47,5 × 68,
# puxador no topo das portas (desenho e render: Slim Prata — premissa). Interior (atrás das portas) em Branco TX.
it = item(AMB, 'Rack sob a TV, 4 portas de abrir, 3 sapateiras deslizantes e nicho, Rosa Milkshake',
          '190 × 75 × 35')
P(it, 'Rack · tampo', 190, 33, 1, RM18, (190 + 33) / 100)
P(it, 'Rack · lateral esquerda aparente', 66, 33, 1, RM18, (66 + 33) / 100)
P(it, 'Rack · lateral direita (encostada na escrivaninha)', 66, 33, 1, BR15, 0.66)
P(it, 'Rack · base', 186, 33, 1, BR15, 1.86)
P(it, 'Rack · divisória central', 64, 31, 1, BR15, 0.64)
P(it, 'Rack · fundo', 186, 66, 1, BR6, 0)
sap(it, 3, 92, 30, BR18, 'Rack · sapateira deslizante 92')    # 92 > 70: em 18
P(it, 'Rack · porta de abrir 47,5 × 68', 68, 47.5, 4, RM18)
F(it, 'Rack · dobradiças', 4 * ndob(68), 'Dobradiça Hettich')
slim(it, 4)
rodape(it, 190, 35, RM18, 'Rack · rodapé 7')
piso(it, 1.90)

# ══ 8 · ESCRIVANINHA COM ESTANTE DE NICHOS E ESPELHO ILUMINADO (folhas 14 a 18) ════════════════
# 100 × 267: mesa 50 de fundo (laterais 75 × 50, tampo a 75, 2 gavetas 48 × 10) + estante 20 de
# fundo e 192 de altura: laterais de 5 (caixa oca), 6 nichos 39 × 35 em caixas de Bilbao (43 × 39)
# num requadro Rosa (7 + 3 × 39 + 3 × 5 = 139), espelho iluminado 90 × 53 entre o tampo e os nichos.
# LED: memorial "Nicho 234" (6 × 39, fita + perfil) e "Espelho 90" (perfil sob os nichos).
it = item(AMB, 'Escrivaninha com 2 gavetas e estante de 6 nichos iluminados (interior Bilbao) e espelho iluminado',
          '100 × 267 × 50 (estante 20)')
# mesa
P(it, 'Escrivaninha · lateral (pé) 75 × 50', 75, 50, 2, RM18)
P(it, 'Escrivaninha · tampo', 96.4, 50, 1, RM18, 0.96)
P(it, 'Escrivaninha · travessa traseira sob o tampo', 96.4, 10, 1, BR15, 0)
P(it, 'Escrivaninha · divisória central do gaveteiro', 45, 10, 1, BR15, 0.10)
P(it, 'Escrivaninha · fundo do gaveteiro (aparente de quem senta)', 96.4, 45, 1, RM15, 0.96)
gav(it, 2, 48, 10, 45, RM18, 'Escrivaninha · gaveta 48 × 10')
slim(it, 2)
piso(it, 1.00)                                               # as duas laterais de 50 tocam o piso
# estante de nichos (sobre o tampo)
P(it, 'Estante · lateral oca 5 cm · face (2 por lateral; fita larga de 5 na frente)', 192, 20, 4, RM15, 0.96)
P(it, 'Estante · lateral oca 5 cm · travessa de enchimento (4 por lateral, sobra do Rosa 18)', 20, 8, 8, RM18, 0)
P(it, 'Estante · teto (sob o painel de teto, escondido atrás da faixa de 7 do requadro)', 90, 20, 1, RM15, 0)
P(it, 'Estante · base dos nichos (sobre o espelho, leva o perfil de LED do espelho)', 90, 20, 1, RM18, 0.90)
P(it, 'Estante · requadro frontal 90 × 139 com 6 vãos de 43 × 39', 139, 90, 1, RM18, 0.90)
cnc(it, 'Estante · recorte dos 6 vãos do requadro em CNC')
P(it, 'Nicho iluminado · teto e base da caixa em Bilbao', 43, 18, 12, BB18, 0.43)
P(it, 'Nicho iluminado · lateral da caixa em Bilbao', 35, 18, 12, BB18, 0.35)
P(it, 'Nicho iluminado · fundo da caixa em Bilbao', 43, 39, 6, BB6, 0)
P(it, 'Espelho iluminado · fundo de fixação (MDF)', 90, 53, 1, BR15, 0)
M2(it, 'Espelho iluminado da escrivaninha 90 × 53', 90, 53, 1, 'Espelho prata')
led(it, 2.34)                                                # nichos: 6 × 39 (memorial 234)
led(it, 0.90, fonte=False)                                   # espelho (memorial 90) — ver Dúvida 9

# ══ 9 · ESPELHO OVAL (Elevação C folha 7; memorial folha 20) ═════════════════════════════════
# Na parede da cabeceira, entre o arco 3 e o guarda-roupa (15 + 45 + 15), a 40 do piso, 140 de altura.
# Elevação: 140 × 45; memorial: 140 × 47 — lançado 47 (é a medida de compra).
it = item(AMB, 'Espelho oval na parede da cabeceira, junto ao guarda-roupa', '47 × 140 (a 40 do piso)')
M2(it, 'Espelho oval 140 × 47', 140, 47, 1, 'Espelho prata')
F(it, 'Recorte de espelho oval', 1, 'Recorte de espelho')     # ⚠ chave nova, a cotar
P(it, 'Espelho oval · fundo de fixação em MDF (recortado, recuado da borda)', 136, 43, 1, BR15, 0)
