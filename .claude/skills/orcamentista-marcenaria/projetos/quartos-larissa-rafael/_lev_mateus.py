# -*- coding: utf-8 -*-
"""QUARTO MATEUS (Larissa e Rafael) — levantamento de material, sem preço  [11/12/2026]
Fonte: A Urbanística, arq. Paloma Fabíula R. Silva — caderno do Quarto Mateus, 19 folhas (pranchas 01/18 a 18/18,
nov–dez/2025). Leitura completa, folha por folha, em _leitura-mateus.md. "≈" = medida estimada (ver Dúvidas).
Cores (legendas e memorial, folha 19): MDF Duratex Carvalho Hanover e MDF Duratex Azul Astral.
  · Roupeiro: portas e rodapé Azul Astral; faixa ripada, puxadores de MDF, nicho lateral, face da coluna oculta
    e faixa superior em Carvalho; INTERIOR (caixa, divisórias, horizontais, prateleiras, gavetas internas,
    sapateiras, fundos) em Branco TX.
    ⭐ [Jonathan 11/12/2026] "a quantidade de chapas Branco TX está errada, só os roupeiros gastam mais que isso" —
    interior de armário fechado (atrás de porta ou gaveta) é Branco TX; cor só no que aparece fechado e em nicho aberto.
  · Nicho da cama e mesinha: Azul Astral (pés da mesinha em Carvalho). Cabeceira: estrutura Carvalho + linho.
  · Móvel TV: ripado, escrivaninha, rack e prateleiras em Carvalho (interior do rack e do gaveteiro em Branco TX);
    painel atrás da TV em Azul Astral.
  · Painel da porta mimetizada e forro de MDF: Carvalho.
Peças de 5 cm (nicho da cama, nicho lateral do roupeiro): caixa oca — duas faces de 15 na cor + tira de 5 na
aresta aparente + enchimento de MDF Branco (mesma construção de base.prat_grossa).
Ripado (detalhe "MARCENARIA - RIPADO", folha 6): ripa de 2 cm a cada 2 cm (vão de 2) sobre base; ripa tirada
da chapa de 18 em tiras de 2 cm, base em 18 na cor (aparece entre as ripas).
⛔ FORA (não é marcenaria): tinta, gesso (rebaixamento, cortineiro e o reforço para o forro de MDF), papel de
parede (3,22 × 1,25), spots, plafon, pendente, tapetes, cadeira, cortina, TV 43", ar-condicionado, cama (solta,
sem estrado nosso), rodapé existente, recortes de pontos elétricos são só mão de obra.
"""
from base import *

A = 'Quarto Mateus'


# ── helpers deste quarto ─────────────────────────────────────────────────
def oca5(it, nome, L, prof, q, face, tira=None, ench=BR15, tiras=1):
    """Peça de 5 cm do executivo = caixa oca: 2 faces de 15 na cor (as arestas ficam cobertas),
    tira de 5 na aresta aparente (fita nas duas bordas da tira) e enchimento de MDF entre as faces."""
    P(it, f'{nome} · face da peça de 5 cm', L, prof, 2 * q, face, 0)
    if tiras:
        P(it, f'{nome} · tira 5 da aresta aparente', L, 5, q * tiras, tira or face, 2 * L / 100)
    P(it, f'{nome} · enchimento', L, 10, q, ench, 0)


def gaveta(it, n, l, a, prof, frente, nome, larg_int=None, alt_caixa=None, pux='espaçado'):
    """Gaveta: frente na cor + caixa completa (2 laterais, testa e traseira em Branco 15, fundo Branco 6)
    + 1 par de corrediças. Nomes da caixa sem a palavra 'frente' (o conferir.py conta frentes pelo nome)."""
    li = (larg_int - 2.6) if larg_int else l - 6.6
    ac = alt_caixa or a - 5
    P(it, f'{nome} · frente', l, a, n, frente)
    P(it, f'{nome} · caixa: lateral', prof - 5, ac, 2 * n, BR15, (prof - 5) / 100)
    P(it, f'{nome} · caixa: testa e traseira', li, ac, 2 * n, BR15, li / 100)
    P(it, f'{nome} · caixa: fundo', li + 1, prof - 6, n, BR6, 0)
    F(it, f'Corrediça · {nome.lower()}', n, 'Corrediça Hettich')
    for _ in range(n): puxador(it, l, pux)


def ripas(L, ripa=2, vao=2):
    """Ripas de `ripa` cm a cada `vao` cm numa largura L (regra do brief: n = int(L // (ripa + vão)) + 1)."""
    return int(L // (ripa + vao)) + 1


# ══ 1 · ROUPEIRO ═════════════════════════════════════════════════════════
# Folhas 9, 10 e 11 (+ planta f. 2, Elevação A f. 5, gesso f. 3). 290 × 266 × 60:
#   frente: 20 (nicho lateral) + 6 portas de 40,83 (245) + 25 (face fixa da coluna oculta);
#   altura: rodapé 10 + corpo 251 + faixa superior 5 = 266 (até o gesso);
#   corpo sem portas: 18 | 2 | 2 | 78,67 | 2 | 79,67 | 2 | 78,67 | 2 | 23 | 2 = 290; vão interno 247.
it = item(A, 'Roupeiro 6 portas Azul Astral, faixa de 3 básculas ripadas em Carvalho, nicho lateral iluminado',
          '290 × 266 × 60')
# corpo — interior em Branco TX [Jonathan 11/12/2026] (o executivo rotula Carvalho na folha 11; vale a regra da casa)
P(it, 'Roupeiro · lateral esquerda do corpo (encosta nas costas do nicho lateral)', 251, 58, 1, BR15, 2.51)
P(it, 'Roupeiro · divisória entre módulos', 247.4, 57, 2, BR15, 2.47)
P(it, 'Roupeiro · lateral direita do módulo 3', 251, 58, 1, BR15, 2.51)
P(it, 'Roupeiro · lateral de encosto na parede direita (fecha a coluna oculta de 23)', 251, 58, 1, BR15, 0)
P(it, 'Roupeiro · teto do corpo', 266.4, 58, 1, BR15, 2.66)
P(it, 'Roupeiro · base do corpo', 266.4, 58, 1, BR15, 2.66)
P(it, 'Roupeiro · fundo do módulo 1 (esquerdo)', 249, 80.5, 1, BR6, 0)
P(it, 'Roupeiro · fundo do módulo 2 (central)', 249, 81.5, 1, BR6, 0)
P(it, 'Roupeiro · fundo do módulo 3 (direito)', 249, 80.5, 1, BR6, 0)
# coluna de 23 atrás da ponta do nicho da cama: perspectiva f. 9 rotula a face de Carvalho; sem prateleiras (⚠ Dúvida 2)
P(it, 'Roupeiro · face fixa de 25 da coluna oculta (atrás da ponta do nicho da cama)', 251, 25, 1, CH18)
# horizontais fixas (fecham bloco — regra 18, sem suporte) e prateleiras soltas (com suporte)
prat(it, 2, 78.67, 58, BR18, False, 'Roupeiro · horizontal fixa no topo das folhas (sob o maleiro) · módulos 1 e 3')
prat(it, 1, 79.67, 58, BR18, False, 'Roupeiro · horizontal fixa no topo das folhas (sob o maleiro) · módulo 2')
prat(it, 1, 78.67, 58, BR18, False, 'Roupeiro · horizontal fixa sobre o gaveteiro · módulo 1')
prat(it, 2, 79.67, 58, BR18, False, 'Roupeiro · horizontal fixa (topo e pé da divisória dos nichos) · módulo 2')
P(it, 'Roupeiro · divisória vertical dos nichos de 38,83 · módulo 2', 90, 55, 1, BR15, 0.90)
prat(it, 4, 78.67, 58, BR18, True, 'Roupeiro · prateleira solta 78,67 (mód. 1: 1 · mód. 3: 3)')
prat(it, 4, 38.83, 58, BR15, True, 'Roupeiro · prateleira solta 38,83 dos nichos · módulo 2')
F(it, 'Cabideiro · módulos 1 e 3 (vão de 90)', 2, 'Cabideiro')
# gaveteiro (módulo 1: 4 × 20) e calçados (módulo 2: 4 × 18,5) — frentes internas em Branco TX, como o interior
gaveta(it, 4, 78.67, 20, 55, BR15, 'Roupeiro · gaveta interna', larg_int=78.67)
P(it, 'Roupeiro · sapateira deslizante (4 × 18,5) · módulo 2', 77, 50, 4, BR15, 0.77)
F(it, 'Corrediça · sapateiras deslizantes', 4, 'Corrediça Hettich')
# frentes
P(it, 'Roupeiro · porta de giro Azul Astral 40,83 × 200', 200, 40.83, 6, AZ18)
F(it, 'Dobradiça · portas do roupeiro (4 por folha de 200)', ndob(200) * 6, 'Dobradiça Hettich')
P(it, 'Roupeiro · puxador de MDF Carvalho 3 × 120 aplicado (1 por folha, aos pares nas juntas)', 120, 3, 6, CH18)
P(it, 'Roupeiro · báscula da faixa ripada (folha base) 81,67 × 51', 51, 81.67, 3, CH18)
F(it, 'Articulador Blum HK-xs (conjunto) · faixa ripada', 3, 'Articulador Blum HK-xs')
n_r = ripas(81.67)                                                   # 21 por folha
P(it, 'Roupeiro · ripa 2 cm da faixa superior (51 de altura)', 51, 2, 3 * n_r, CH18, 2 * 51 / 100)
F(it, 'Usinagem de ripa · faixa superior do roupeiro', 3 * n_r, 'Usinagem de ripa')
# acabamentos: faixa de 5 até o gesso e rodapé de 10 (290 > chapa → emenda na junta das folhas 3 e 4, a 142,5)
P(it, 'Roupeiro · faixa superior 5 até o gesso · frente, trecho esquerdo', 142.5, 5, 1, CH18, 1.43)
P(it, 'Roupeiro · faixa superior 5 até o gesso · frente, trecho direito', 147.5, 5, 1, CH18, 1.48)
P(it, 'Roupeiro · faixa superior 5 · retorno na lateral esquerda', 60, 5, 1, CH18, 0.60)
P(it, 'Roupeiro · travessa de fixação da faixa superior', 55, 5, 5, BR15, 0)
P(it, 'Roupeiro · rodapé 10 Azul Astral · frente, trecho esquerdo', 142.5, 10, 1, AZ18, 1.43)
P(it, 'Roupeiro · rodapé 10 Azul Astral · frente, trecho direito', 147.5, 10, 1, AZ18, 1.48)
P(it, 'Roupeiro · rodapé 10 · retorno na lateral esquerda', 60, 10, 1, AZ18, 0.60)
P(it, 'Roupeiro · travessa do rodapé', 55, 10, 5, BR15, 0)
piso(it, 2.90)
# nicho lateral embutido (lado da porta do quarto): 18 de fundo × 60 (5 + 50 + 5) × 251,
# 5 nichos de 44,2 entre 6 horizontais de 5 cm, LED na face superior de cada nicho (folhas 9, 10 e 11)
P(it, 'Roupeiro · nicho lateral · costas (separa o nicho do corpo)', 251, 58, 1, CH15, 0)
P(it, 'Roupeiro · nicho lateral · montante da frente · face frontal 20 aparente', 251, 20, 1, CH18)
P(it, 'Roupeiro · nicho lateral · montante da frente · face interna', 251, 18, 1, CH15, 0)
P(it, 'Roupeiro · nicho lateral · montante da frente · tira 5 aparente', 251, 5, 1, CH15, 2 * 2.51)
P(it, 'Roupeiro · nicho lateral · montante da frente · enchimento', 251, 10, 1, BR15, 0)
oca5(it, 'Roupeiro · nicho lateral · montante do fundo (contra a parede)', 251, 18, 1, CH15)
oca5(it, 'Roupeiro · nicho lateral · horizontal de 5 cm (50 × 18)', 50, 18, 6, CH15)
F(it, 'Cava para fita de LED · nicho lateral (5 × 0,50)', 2.50, 'Cava usinada')
led(it, 2.50)                                                        # memorial: Nicho Roupeiro 2,50 m — bate

# ══ 2 · NICHO DA CAMA ════════════════════════════════════════════════════
# Folha 14 (+ Elevação B f. 6, gesso f. 3): 218 × 166 × 25, tudo Azul Astral, todas as peças de 5 cm.
# Caixa 161 (5 + 47 + 5 + 47 + 5 + 47 + 5) + faixa de 5 até o gesso = 166; assenta na cabeceira (100 → 266).
# Linha de cima 48,25 | 48,25 | 101,5 · linha de baixo 101,5 | 48,25 | 48,25 · 8 nichos.
it = item(A, 'Nicho da cama em Azul Astral, peças de 5 cm, 8 nichos com LED', '218 × 166 × 25')
oca5(it, 'Nicho cama · lateral', 161, 24, 2, AZ15)
oca5(it, 'Nicho cama · topo', 208, 24, 1, AZ15)
oca5(it, 'Nicho cama · base', 208, 24, 1, AZ15)
oca5(it, 'Nicho cama · horizontal 48,25', 48.25, 24, 2, AZ15)
oca5(it, 'Nicho cama · horizontal 101,5', 101.5, 24, 2, AZ15)
oca5(it, 'Nicho cama · vertical 99', 99, 24, 2, AZ15)
oca5(it, 'Nicho cama · vertical central 151', 151, 24, 1, AZ15)
P(it, 'Nicho cama · fundo Azul Astral', 217, 160, 1, AZ6, 0)
P(it, 'Nicho cama · faixa superior 5 até o gesso · frente', 218, 5, 1, AZ18, 0.10)
P(it, 'Nicho cama · faixa superior 5 · retorno nas pontas', 25, 5, 2, AZ18, 0.05)
F(it, 'Cava para fita de LED · face superior de cada nicho', 4.95, 'Cava usinada')
led(it, 4.95)                                                        # memorial 4,95 m · vistas 4,925 m — bate

# ══ 3 · CABECEIRA ════════════════════════════════════════════════════════
# Folha 16 (+ Elevação B): 218 × 100 × 28 = estrutura de Carvalho 25 + estofado 3; faixa de 10 em Carvalho
# embaixo; estofado 90 em 11 módulos (18 + 10 × 20). Memorial: linho cinza claro, 11 módulos de 20 × 90.
it = item(A, 'Cabeceira estofada em linho cinza claro, 11 módulos, estrutura em Carvalho', '218 × 100 × 28')
P(it, 'Cabeceira · tampo Carvalho', 218, 25, 1, CH18, (218 + 2 * 25) / 100)
P(it, 'Cabeceira · lateral Carvalho', 98.2, 25, 2, CH18, 0.98)
P(it, 'Cabeceira · faixa inferior 10 em Carvalho (sob o estofado)', 214.4, 10, 1, CH18, 2.14)
P(it, 'Cabeceira · travessa de estrutura (prende os módulos e fixa na parede)', 214.4, 10, 4, BR15, 0)
P(it, 'Cabeceira · base de MDF do módulo estofado 20 × 90', 90, 20, 10, BR15, 0)
P(it, 'Cabeceira · base de MDF do módulo estofado 18 × 90', 90, 18, 1, BR15, 0)
M2(it, 'Estofado em linho cinza claro · 11 módulos (10 × 20 + 1 × 18) × 90', 218, 90, 1, 'Estofado')
piso(it, 2.18)

# ══ 4 · MESINHA DE CABECEIRA (uma só — planta f. 2) ══════════════════════
# Folha 17: 40 × 45 × 45 (corpo 37 + pés 8; prof. 43 + frente 2). Azul Astral, 2 gavetas de 18,5 com frente
# ripada e Puxador Slim Prata; pés em MDF Carvalho. A vista "sem gavetas" é o interior da MESMA mesinha.
it = item(A, 'Mesinha de cabeceira Azul Astral, 2 gavetas com frente ripada, pés em Carvalho', '40 × 45 × 45')
P(it, 'Mesinha · tampo', 43, 40, 1, AZ18, (2 * 43 + 40) / 100)
P(it, 'Mesinha · lateral', 35, 43, 2, AZ18, (35 + 43) / 100)
P(it, 'Mesinha · base', 36.4, 43, 1, AZ15, 0.36)
P(it, 'Mesinha · horizontal fixa entre as gavetas', 36.4, 41, 1, BR15, 0.36)
P(it, 'Mesinha · fundo', 39, 36, 1, BR6, 0)
gaveta(it, 2, 40, 18.5, 40, AZ18, 'Mesinha · gaveta', larg_int=36)
n_r = ripas(40)                                                      # 11 por frente
P(it, 'Mesinha · ripa 2 cm aplicada nas frentes (18,5)', 18.5, 2, 2 * n_r, AZ18, 2 * 18.5 / 100)
F(it, 'Usinagem de ripa · frentes da mesinha', 2 * n_r, 'Usinagem de ripa')
slim(it, 2)
P(it, 'Mesinha · pé de MDF Carvalho 2 × 2 × 8', 8, 2, 4, CH18, 0.16)

# ══ 5 · MÓVEL TV — painéis de parede e prateleiras ═══════════════════════
# Folhas 12 e 13 (+ Elevações D, C e A): 275 × 263 = ripado 120 (do canto da janela) + painel Azul 155 (do
# tampo do rack, a 75, até 263 = 188). Prateleiras de 2 × 20: 255 a 165 do piso e 155 a 205, LED embaixo.
it = item(A, 'Móvel TV · painel ripado em Carvalho (120) + painel Azul Astral (155) + 2 prateleiras iluminadas',
          '275 × 263')
P(it, 'Painel ripado da TV · base de Carvalho atrás das ripas', 263, 120, 1, CH18, 0)
n_r = ripas(120)                                                     # 31
P(it, 'Painel ripado da TV · ripa 2 cm', 263, 2, n_r, CH18, 2 * 2.63)
F(it, 'Usinagem de ripa · painel da TV', n_r, 'Usinagem de ripa')
P(it, 'Painel ripado da TV · sarrafo de fixação', 263, 10, 3, BR15, 0)
piso(it, 1.20)
P(it, 'Painel Azul Astral atrás da TV (do rack ao forro)', 188, 155, 1, AZ18, (188 + 155) / 100)
P(it, 'Painel Azul Astral · sarrafo de fixação', 188, 10, 4, BR15, 0)
P(it, 'Prateleira iluminada 255 (fixa, flutuante)', 255, 20, 1, CH18, (255 + 2 * 20) / 100)
P(it, 'Prateleira iluminada 155 (fixa, flutuante)', 155, 20, 1, CH18, (155 + 2 * 20) / 100)
F(it, 'Fixação invisível · prateleiras flutuantes (5 na de 255 + 3 na de 155)', 8, 'Fixação invisível')
F(it, 'Alma de aço · prateleiras fixas acima de 1,20 m (255 e 155) — regra 4', 2, 'Alma de aço')
led(it, 4.10)                                                        # ⚠ vistas 2,55 + 1,55 = 4,10 m · memorial 5,50 m (Dúvida 1)

# ══ 6 · MÓVEL TV — escrivaninha ══════════════════════════════════════════
# Folha 13: 2 | 96 | 2 a partir de 20 do canto; tampo 2 a 75; gaveteiro de 8 sob o tampo com 2 gavetas
# (≈48 × 8) e "Puxador Cava"; vão livre embaixo (o ripado aparece). Prof. 48 + 2 do ripado = 50 (f. 12).
it = item(A, 'Móvel TV · escrivaninha em Carvalho com 2 gavetas (puxador cava)', '100 × 75 × 50')
P(it, 'Escrivaninha · lateral', 73, 48, 2, CH18, 0.73)
P(it, 'Escrivaninha · tampo', 100, 48, 1, CH18, (100 + 2 * 48) / 100)
P(it, 'Escrivaninha · base do gaveteiro (aparente por baixo)', 96.4, 46, 1, CH15, 0.96)
P(it, 'Escrivaninha · divisória entre as gavetas', 46, 6.5, 1, BR15, 0.07)
P(it, 'Escrivaninha · travessa traseira do gaveteiro', 96.4, 8, 1, BR15, 0)
gaveta(it, 2, 47.8, 8, 45, CH18, 'Escrivaninha · gaveta', larg_int=47.3, alt_caixa=5, pux='cava')
piso(it, 0.96)                                                       # as duas laterais tocam o piso (2 × 48)

# ══ 7 · MÓVEL TV — rack ══════════════════════════════════════════════════
# Folha 13: 155 × 75 × 35 = 4 portas de 38,75 × 65 (2 pares) + rodapé 10 recuado 5; Puxador Slim Prata
# na borda superior de cada porta (perspectiva f. 12). Interior sem rótulo → premissa: Carvalho.
it = item(A, 'Móvel TV · rack em Carvalho, 4 portas com Puxador Slim Prata, rodapé recuado', '155 × 75 × 35')
P(it, 'Rack · tampo', 155, 33, 1, CH18, (155 + 33) / 100)
P(it, 'Rack · lateral aparente (lado do espelho)', 63, 33, 1, CH18, (63 + 33) / 100)
P(it, 'Rack · lateral de encosto (junto à escrivaninha)', 63, 33, 1, BR15, 0.63)
P(it, 'Rack · base', 151.4, 33, 1, BR15, 1.51)
P(it, 'Rack · divisória central (dobradiças dos pares)', 61.2, 32, 1, BR15, 0.61)
P(it, 'Rack · fundo', 152, 62, 1, BR6, 0)
prat(it, 2, 74.8, 33, BR18, True, 'Rack · prateleira solta (1 por vão, premissa)')
P(it, 'Rack · porta de giro 38,75 × 65', 65, 38.75, 4, CH18)
F(it, 'Dobradiça · portas do rack', ndob(65) * 4, 'Dobradiça Hettich')
slim(it, 4)
P(it, 'Rack · rodapé recuado 5 · frente', 150, 10, 1, CH18, 1.50)
P(it, 'Rack · rodapé recuado · retorno lateral', 28, 10, 1, CH18, 0.28)
P(it, 'Rack · travessa do rodapé', 25, 10, 3, BR15, 0)
piso(it, 1.55)

# ══ 8 · PAINEL RIPADO COM PORTA MIMETIZADA ═══════════════════════════════
# Folha 15 (+ Elevação B f. 6): 122 × 264 em Carvalho, ripas de 2 a cada 2; porta de 60 × 210 a 54 da ponta do
# nicho da cama (54 | 60 | 8). Ripas na largura toda (31): 14 à esquerda + 2 à direita (264), 15 na folha (210)
# e 15 sobre o vão (54).
it = item(A, 'Painel ripado em Carvalho com porta mimetizada (parede da cabeceira, ao lado da mesinha)',
          '122 × 264 · porta 60 × 210')
P(it, 'Painel da porta mimetizada · base fixa à esquerda (54)', 264, 54, 1, CH18, 2.10)
P(it, 'Painel da porta mimetizada · base fixa à direita (8)', 264, 8, 1, CH18, 2.10)
P(it, 'Painel da porta mimetizada · base fixa sobre o vão (60 × 54)', 54, 60, 1, CH18, 0.60)
P(it, 'Porta mimetizada · folha de giro em Carvalho', 210, 60, 1, CH18)
F(it, 'Dobradiça · porta mimetizada', ndob(210), 'Dobradiça Hettich')
F(it, 'Fecho toque · porta mimetizada (sem puxador)', 1, 'Fecho toque')      # ⚠ chave nova, a cotar (mesma chave do _lev_manuela)
P(it, 'Porta mimetizada · requadro do vão em MDF, lateral (premissa)', 210, 10, 2, CH18, 2.10)
P(it, 'Porta mimetizada · requadro do vão em MDF, superior (premissa)', 60, 10, 1, CH18, 0.60)
P(it, 'Painel da porta mimetizada · ripa 2 cm nas partes fixas (264)', 264, 2, 16, CH18, 2 * 2.64)
P(it, 'Porta mimetizada · ripa 2 cm na folha (210)', 210, 2, 15, CH18, 2 * 2.10)
P(it, 'Painel da porta mimetizada · ripa 2 cm sobre o vão (54)', 54, 2, 15, CH18, 2 * 0.54)
F(it, 'Usinagem de ripa · painel e porta mimetizada', 16 + 15 + 15, 'Usinagem de ripa')
P(it, 'Painel da porta mimetizada · sarrafo de fixação', 264, 10, 3, BR15, 0)
piso(it, 0.62)                                                       # 54 + 8 fixos tocam o piso (a folha não)

# ══ 9 · FORRO DE MDF (rebaixamento) ══════════════════════════════════════
# Folha 18 (+ gesso f. 3, Elevação D): 394 × 100 × 2 em Carvalho, fixado no gesso a 264 (gesso a 266),
# faixa junto à janela antes do cortineiro. 394 > chapa → 2 placas, emenda a 160 (entre o 1º e o 2º spot).
it = item(A, 'Forro de MDF Carvalho fixado no gesso (rebaixamento junto à janela)', '394 × 100 × 2')
P(it, 'Forro de MDF · placa 1 (emenda a 160 da parede da TV)', 160, 100, 1, CH18, 2 * 1.60)
P(it, 'Forro de MDF · placa 2', 234, 100, 1, CH18, 2 * 2.34)
F(it, 'Furo de serra-copo no forro (3 spots de 9 cm + 1 pendente)', 4, 'Furo de serra-copo')  # ⚠ chave nova, a cotar

# ══ 10 · ESPELHO ═════════════════════════════════════════════════════════
# Elevação D (f. 8) + planta: espelho oval (pílula) 55 × 165, base a 43 do piso, a 20 do rack, sobre o papel
# de parede, na parede da porta. Espelho é nosso [Jonathan, agosto/2026].
it = item(A, 'Espelho oval (formato pílula) na parede junto à porta', '55 × 165 (base a 43 do piso)')
M2(it, 'Espelho prata oval 55 × 165', 165, 55, 1, 'Espelho prata')
F(it, 'Recorte de espelho oval', 1, 'Recorte de espelho')            # ⚠ chave nova, a cotar
