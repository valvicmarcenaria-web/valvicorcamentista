# -*- coding: utf-8 -*-
"""LADO ARQ · U7T06 — grupo D: quarto do filho 02 e banheiro do filho 02  [02/12/2026]
Fonte: pranchas executivas "MARCENARIA QUARTO FILHO 02" (A1, 02/02/2024) e
"MARCENARIA BANHEIRO FILHO 02" (A3, 03/02/2024), Lado Arquitetura. Leitura em _leitura-D.md.

Cores (legendas das pranchas):
  · Painel ripado ............ MDF Canela Arauco (melamina)
  · Rack e cabeceira ......... MDF Petra Magma Guararapes, interior Branco
  · Armários (roupeiros) ..... MDF Branco Supremo Arauco (melamina), interior Branco
  · Gaveteiro do banheiro .... MDF Tijolo Guararapes, interior Branco
Ferragem: HETTICH, amortecimento em todas as portas e gavetas (nota das pranchas).
⛔ Fora: bancada e cuba do banheiro (pedra/louça), metais, espelho retroiluminado do banheiro
   (aparece só no 3D), tomadas/interruptores, TV, box, mesas de cabeceira (só no 3D, ver dúvidas).
"""
from base import *

CA15, CA18 = 'MDF Canela Arauco 15', 'MDF Canela Arauco 18'
PM15, PM18 = 'MDF Petra Magma 15', 'MDF Petra Magma 18'
BS15, BS18 = 'MDF Branco Supremo 15', 'MDF Branco Supremo 18'
TJ15, TJ18 = 'MDF Tijolo 15', 'MDF Tijolo 18'


def peca_grossa(it, nome, c, l, q, mat, esp=5):
    """Peça engrossada (esp cm): duas faces de 15 na cor + fitas de topo na cor + enchimento Branco.
    Fita só nas arestas aparentes das fitas de topo (meia-esquadria)."""
    P(it, f'{nome} · faces', c, l, 2 * q, mat, 0)
    P(it, f'{nome} · fitas de topo ({esp} cm)', c, esp, 2 * q, mat, 2 * c / 100)
    P(it, f'{nome} · enchimento', c, 10, 2 * q, BR15, 0)


# ══ QUARTO DO FILHO 02 ═══════════════════════════════════════════════════
A = 'Quarto filho 02'

it = item(A, 'Painel ripado em Canela, do piso ao forro (parede da TV)', '320 × 295')
# ripa 4 / vão 1 (cota "4 1" na Vista B). Atrás do rack não há ripa: dois trechos,
# 229 acima do rack (66→295) e 20 abaixo (0→20) — assim nenhuma ripa passa de 275.
ripado(it, 320, 229, CA18, ripa=4, vao=1, base=False, nome='Ripado acima do rack')
ripado(it, 320, 20, CA18, ripa=4, vao=1, base=False, nome='Ripado abaixo do rack')
P(it, 'Fundo dos vãos (base do ripado, acima)', 229, 160, 2, CA15, 0)
P(it, 'Fundo dos vãos (base do ripado, abaixo)', 20, 320, 1, CA15, 0)
F(it, 'Perfil de alumínio na base (m)', 3.2, 'Perfil de proteção de piso')

it = item(A, 'Prateleira sobre o ripado', '200 × 4 × 25')
# ≈ cor: render mostra amadeirado claro, igual ao rack → Petra Magma (a confirmar)
prat_grossa(it, 1, 200, 25, PM15, led=False)

it = item(A, 'Rack suspenso em Petra Magma com 4 básculas e puxador vazado', '320 × 46 × 40')
caixa(it, 320, 46, 40, PM18, ndiv=3, base_ext=True, topo_ext=True)
P(it, 'Engrosso 3 cm · tampo e base', 320, 40, 2, PM15, 3.2)
P(it, 'Engrosso 3 cm · laterais', 46, 40, 2, PM15, 0.46)
for _ in range(4):
    bascula_baixo(it, 78, 40, PM18)          # puxador = rasgo vazado no topo da porta (usinagem)
prat(it, 1, 76, 38)
F(it, 'Fixação do suspenso (jogo)', 3, 'Fixação invisível')
F(it, 'Passa-fio', 2, 'Passa-fio')  # ⚠ chave nova, a cotar

it = item(A, 'Cabeceira em Petra Magma com LED no topo', '320 × 110 × 10')
painel(it, 320, 110, PM18, 'Cabeceira · face')
P(it, 'Cabeceira · topo (fechamento com rasgo do LED)', 320, 10, 1, PM18, 3.2)
P(it, 'Cabeceira · laterais', 110, 10, 2, PM18, 2.2)
led(it, 3.2)                                   # fita 4 W 2700 K (detalhe do Corte AA)

it = item(A, 'Mesa home-office engrossada 5 cm, tampo de vidro', '250 × 75 × 60')
peca_grossa(it, 'Tampo', 250, 60, 1, BS15)
peca_grossa(it, 'Laterais (pés-painel)', 70, 60, 2, BS15)
M2(it, 'Tampo de vidro incolor sobre a mesa', 250, 60, 1, 'Vidro temperado')
F(it, 'Passa-fio no tampo', 1, 'Passa-fio')  # ⚠ chave nova, a cotar
F(it, 'Pés emborrachados (jogo)', 1, 'Pé emborrachado')  # ⚠ chave nova, a cotar

it = item(A, 'Roupeiro parede D: 4 portas de giro (2 com espelho), nichos e sapateiras', '270 × 295 × 50')
caixa(it, 270, 275, 50, BS18, ndiv=2, lat_ext=1)
P(it, 'Requadro lateral 5 cm', 295, 5, 1, BS18, 2.95)
P(it, 'Faixa superior até o forro', 270, 10, 1, BS18, 2.7)
P(it, 'Sóculo recuado', 270, 10, 1, BS18, 2.7)
giro(it, 4, 66, 275, BS18, pux='')
F(it, 'Puxador cava vertical 100 cm (m)', 4.0, 'Cava usinada')
M2(it, 'Espelho cristal aplicado em 2 portas (requadro 5)', 56, 265, 2, 'Espelho colado')
interno(it, 265, 50, prat=1)                   # maleiro
prat(it, 6, 65, 50)                            # 2 colunas laterais × 3 prateleiras (4 nichos cada)
interno(it, 130, 50, prat=2)                   # coluna central: 2 nichos
gavetas(it, 4, 130, 15, 48, BR15, pux='espaçado', nome='Gaveta sapateira')

it = item(A, 'Roupeiro parede C: 3 portas de giro, cabideiros e 9 gavetas', '245 × 295 × 60')
caixa(it, 245, 275, 60, BS18, ndiv=2, lat_ext=1)
P(it, 'Requadro lateral 5 cm', 295, 5, 1, BS18, 2.95)
P(it, 'Faixa superior até o forro', 245, 10, 1, BS18, 2.45)
P(it, 'Sóculo recuado', 245, 10, 1, BS18, 2.45)
giro(it, 3, 80, 275, BS18, pux='')
F(it, 'Puxador cava vertical 100 cm (m)', 3.0, 'Cava usinada')
interno(it, 240, 60, prat=1, cab=3)            # maleiro + 3 cabideiros
gavetas(it, 3, 78, 26, 55, BR15, pux='espaçado')
gavetas(it, 6, 79, 26, 55, BR15, pux='espaçado')
P(it, 'Prateleira sobre as gavetas', 79, 58, 3, BR15, 0.79)

# ══ BANHEIRO DO FILHO 02 ═════════════════════════════════════════════════
B = 'Banheiro filho 02'

it = item(B, 'Gaveteiro suspenso em Tijolo sob a bancada (2 gavetas cava)', '120 × 25 × 50')
caixa(it, 120, 25, 50, TJ18, ndiv=1, base_ext=True, topo_ext=True)
gavetas(it, 2, 59, 25, 45, TJ18, pux='cava')
F(it, 'Fixação do suspenso (jogo)', 2, 'Fixação invisível')
