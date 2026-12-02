# -*- coding: utf-8 -*-
"""LADO ARQ · U7T06 — levantamento grupo C  [02/12/2026]
Quarto e closet da filha (A0), banheiro da filha (A3), quarto do filho 01 (A1), banheiro do filho 01 (A3).
Leitura completa em _leitura-C.md. "≈" = medida estimada pela escala (ver Dúvidas).
Observações das pranchas: amortecimento em todas as portas e gavetas; puxador cava no próprio MDF.
"""
from base import *

# ── cores do projeto (legendas das pranchas) ────────────────────────────
RM18 = 'MDF Rosa Milkshake Guararapes 18'          # cabeceira e ripado da filha; armário banho filha
PM18 = 'MDF Petra Magma Guararapes 18'             # faixa da cabeceira filha; rack, cabeceira e prateleira do filho 01
BS18 = 'MDF Branco Supremo Arauco 18'              # armários (portas e laterais aparentes) quartos filha e filho 01
BS15 = 'MDF Branco Supremo Arauco 15'
BU18 = 'MDF Búfalo Arauco 18'                      # armário banho filho 01
CA18 = 'MDF Canela Arauco 18'                      # painel ripado do filho 01


def faixa(it, L, n, mat, alt=10, nome='Faixa de acabamento (topo/base)'):
    """Faixas frontais de acabamento (requadro de 10 no topo e na base dos armários até o forro)."""
    P(it, nome, L, alt, n, mat, L / 100)


def desemp(it, n): F(it, 'Desempenador de porta', n, 'Desempenador de porta')


# ══ QUARTO E CLOSET DA FILHA ════════════════════════════════════════════
it = item('Quarto e closet filha', 'Guarda-roupa do closet, 3 portas de correr (central espelhada)', '379 × 295 × 60')
caixa(it, 379, 275, 60, BS18, ndiv=3, lat_ext=0)                         # parede a parede
P(it, 'Divisória parcial (nichos | cabideiro)', 120, 58, 1, BR15, 1.2)
faixa(it, 379, 2, BS18)
P(it, 'Maleiro (prateleira corrida)', 375, 58, 1, BR18, 3.75)
prat(it, 2, 60, 58)                                                       # nichos do módulo 1
prat(it, 2, 122, 58)                                                      # tampo dos gaveteiros 122 e 121
prat(it, 2, 60, 58)                                                       # nichos sob o cabideiro roupa longa
F(it, 'Cabideiro (60, 121, 60 roupa longa)', 3, 'Cabideiro')
gavetas(it, 3, 122, 26, 55, BR15, pux='espaçado', nome='Gaveta interna 122')
gavetas(it, 3, 121, 26, 55, BR15, pux='espaçado', nome='Gaveta interna 121')
gavetas(it, 8, 60, 15, 55, BR15, pux='espaçado', nome='Gaveta sapateira')
P(it, 'Porta de correr', 275, 123, 3, BS18)
M2(it, 'Espelho cristal colado na porta central', 113, 265, 1, 'Espelho colado')
F(it, 'Puxador cava no MDF (100 cm/porta)', 3.0, 'Cava usinada')
F(it, 'Sistema de correr 3 folhas', 1, 'Sistema de correr 3 folhas')
desemp(it, 3)

it = item('Quarto e closet filha', 'Ilha: rouparia + penteadeira com espelho retroiluminado (lado closet)', '239 × 295 × 75')
caixa(it, 239, 295, 75, BS18, ndiv=1)
faixa(it, 239, 2, BS18)
# módulo esquerdo 145: armário superior de correr + nicho do espelho + penteadeira
P(it, 'Base do armário superior / teto do nicho', 145, 73, 1, BR18, 1.45)
prat(it, 1, 145, 73, BR18)
P(it, 'Porta de correr superior', 125, 72.5, 2, BS18)                     # ≈ 72/73 × ≈125
F(it, 'Puxador cava (portas de correr superiores, m)', 1.2, 'Cava usinada')
F(it, 'Sistema de correr leve (2 folhas)', 1, 'Sistema de correr leve')
P(it, 'Requadro do nicho do espelho (5 cm)', 145, 5, 2, BS18, 2.9)
P(it, 'Requadro do nicho · laterais', 75, 5, 2, BS18, 1.5)
M2(it, 'Espelho cristal retroiluminado', 135, 65, 1, 'Espelho colado')
P(it, 'Quadro de afastamento do espelho (p/ LED)', 135, 5, 2, BR15, 0)
led(it, 4.0)                                                              # fita 10W 4000K no contorno do espelho
P(it, 'Tampo da penteadeira', 145, 73, 1, BS18, 1.45 + 1.46)
gavetas(it, 2, 72, 13, 65, BS18, pux='cava', nome='Gaveta make')
# módulo direito 89: 2 portas de giro até o forro + 3 prateleiras
giro(it, 2, 40, 275, BS18, pux='cava')
prat(it, 3, 84, 73)
desemp(it, 2)

it = item('Quarto e closet filha', 'Cabeceira iluminada (lado quarto): Rosa Milkshake + faixa Petra Magma', '239 × 295 × 10')
P(it, 'Painel Rosa (frente)', 118, 110, 4, RM18)                          # 2 em cima, 2 embaixo, friso 2
P(it, 'Painel Rosa · retorno 10 (topo/base/faces junto à faixa)', 239, 10, 4, RM18, 4.78)
P(it, 'Retorno lateral 10 nas cabeceiras D/E', 110, 10, 4, RM18, 4.4)
P(it, 'Faixa central Petra Magma (recuada)', 239, 75, 1, PM18)
P(it, 'Sarrafos de fixação', 239, 7, 4, BR15, 0)
led(it, 4.78)                                                             # 2 fitas 4W 2700K embutidas (topo e base da faixa)

it = item('Quarto e closet filha', 'Rack suspenso com 2 basculantes', '180 × 40 × 40')
caixa(it, 180, 40, 40, BS18, ndiv=1, base_ext=True, topo_ext=True)
bascula_baixo(it, 90, 40, BS18); bascula_baixo(it, 90, 40, BS18)        # puxador vazado (usinado)
prat(it, 1, 89, 38)
F(it, 'Fixação do suspenso (jogo)', 2, 'Fixação invisível')

it = item('Quarto e closet filha', 'Painel ripado Rosa até o forro + continuação e prateleira', '180 + 115 × 295 · prat. 180 × 4 × 25')
ripado(it, 180, 295, RM18, ripa=4, vao=1, nome='Ripado da TV')
ripado(it, 115, 295, RM18, ripa=4, vao=1, nome='Ripado continuação (Vista G)')
P(it, 'Sarrafo de fixação', 295, 10, 7, BR15, 0)
prat_grossa(it, 1, 180, 25, BS15, led=False)                              # ≈ cor por hachura (branca)

# ══ BANHEIRO DA FILHA ═══════════════════════════════════════════════════
it = item('Banheiro filha', 'Armário suspenso sob a bancada, 2 gavetões', '150 × 25 × ≈50')
caixa(it, 150, 25, 50, RM18, ndiv=1, base_ext=True, topo_ext=True, lat_ext=1)
gavetas(it, 2, 74, 25, 45, RM18, pux='cava', nome='Gavetão')
F(it, 'Fixação do suspenso (jogo)', 2, 'Fixação invisível')
# fora: bancada em pedra com cuba de apoio e metais

# ══ QUARTO DO FILHO 01 ══════════════════════════════════════════════════
it = item('Quarto filho 01', 'Cabeceira iluminada em Petra Magma (parede inteira)', '760 × 110 × 10')
P(it, 'Painel frontal (159 / 159 / 250 / 186, frisos 2)', 110, 190, 4, PM18)
P(it, 'Retorno topo e laterais (10)', 380, 10, 2, PM18, 7.6)
P(it, 'Sarrafos de fixação', 760 / 4, 7, 8, BR15, 0)
led(it, 7.6)                                                              # fita 4W 2700K no topo

it = item('Quarto filho 01', 'Mesa home-office de 5 cm em U, tampo de vidro incolor', '250 × 75 × 60')
P(it, 'Tampo e pés · duas faces', 250, 60, 2, BS18, 0)                    # ⚠ cor não especificada (hachura = Branco Supremo)
P(it, 'Pés · duas faces', 75, 60, 4, BS18, 0)
P(it, 'Bordas de 5 (meia-esquadria)', 400, 5, 2, BS18, 8)
P(it, 'Enchimento', 250, 10, 3, BR15, 0)
M2(it, 'Tampo de vidro incolor sobre a mesa', 250, 60, 1, 'Vidro temperado')
F(it, 'Passa-fio', 1, 'Cava usinada')

it = item('Quarto filho 01', 'Rack suspenso Petra Magma, 4 basculantes', '320 × 40 × 40')
caixa(it, 320, 40, 40, PM18, ndiv=3, base_ext=True, topo_ext=True)
for _ in range(4): bascula_baixo(it, 78, 34, PM18)                        # puxador vazado
prat(it, 1, 76, 38)
F(it, 'Fixação do suspenso (jogo)', 3, 'Fixação invisível')

it = item('Quarto filho 01', 'Painel ripado Canela até o forro + prateleira Petra Magma', '320 × 295 · prat. 200 × 4 × 25')
ripado(it, 320, 295, CA18, ripa=4, vao=1, nome='Painel ripado')
P(it, 'Sarrafo de fixação', 295, 10, 7, BR15, 0)
prat_grossa(it, 1, 200, 25, PM18, led=False)

it = item('Quarto filho 01', 'Guarda-roupa em L · trecho D (4 portas de giro, 2 espelhadas)', '270 × 295 × 50')
caixa(it, 270, 275, 50, BS18, ndiv=2, lat_ext=1)
faixa(it, 270, 2, BS18)
P(it, 'Maleiro', 265, 48, 1, BR18, 2.65)
prat(it, 6, 65, 48)                                                       # nichos laterais (4 + 4)
prat(it, 2, 130, 48, BR18)                                                # nichos centrais
gavetas(it, 4, 130, 15, 45, BR15, pux='espaçado', nome='Gaveta sapateira')
giro(it, 4, 66, 285, BS18, pux='cava')
M2(it, 'Espelho cristal colado nas portas centrais', 56, 275, 2, 'Espelho colado')
desemp(it, 4)

it = item('Quarto filho 01', 'Guarda-roupa em L · trecho C (3 portas de giro) + canto morto', '245 × 295 × 60')
caixa(it, 245, 275, 60, BS18, ndiv=2, lat_ext=1)
faixa(it, 245, 2, BS18)
P(it, 'Maleiro', 240, 58, 1, BR18, 2.4)
prat(it, 3, 79, 58)
F(it, 'Cabideiro', 3, 'Cabideiro')
gavetas(it, 9, 79, 26, 55, BR15, pux='espaçado', nome='Gaveta interna')
giro(it, 3, 80, 285, BS18, pux='cava')
desemp(it, 3)
P(it, 'Fechamento do canto morto (L)', 275, 60, 1, BS18, 2.75)

# ══ BANHEIRO DO FILHO 01 ════════════════════════════════════════════════
it = item('Banheiro filho 01', 'Armário suspenso sob a bancada, 2 gavetões', '120 × 25 × ≈50')
caixa(it, 120, 25, 50, BU18, ndiv=1, base_ext=True, topo_ext=True, lat_ext=1)
gavetas(it, 2, 59, 25, 45, BU18, pux='cava', nome='Gavetão')
F(it, 'Fixação do suspenso (jogo)', 2, 'Fixação invisível')
# fora: bancada em pedra com cuba de apoio e metais
