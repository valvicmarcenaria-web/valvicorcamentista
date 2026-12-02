# -*- coding: utf-8 -*-
"""LADO ARQ · U7T06 — levantamento grupo B  [02/12/2026]
Sala de TV (A1), quarto e closet da suíte master (A0), banheiro da suíte master (A3).
Leitura completa em _leitura-B.md. "≈" = medida estimada pela escala (ver Dúvidas).
Observações das pranchas: amortecimento em todas as portas e gavetas; sala sem puxador (fecho-toque);
quarto/closet com cava no próprio MDF e cava em alumínio bronze nas portas Reflecta; banheiro com cava.
⚠ Peças acima de 275 (chapa 2,75): torres até o forro feitas em dois corpos (corpo + maleiro).
"""
from base import *

# ── cores do projeto (legendas das pranchas) ────────────────────────────
BS18 = 'MDF Branco Supremo Arauco 18'              # sala: painel da TV e rack
JQ18 = 'MDF Jequitibá Arauco 18'                   # sala: ripado, painel lateral; suíte: armários e cabeceira
JQ15 = 'MDF Jequitibá Arauco 15'                   # sala: prateleiras de 3 (2 × 15); interior do guarda-roupa Reflecta
PM18 = 'MDF Petra Magma Guararapes 18'             # suíte: faixa da cabeceira e painel do espelho (closet)
CA18 = 'MDF Canela Arauco 18'                      # banheiro suíte master: gaveteiro


def faixa(it, L, n, mat, alt=10, nome='Faixa de acabamento (topo/base)'):
    P(it, nome, L, alt, n, mat, L / 100)


def desemp(it, n): F(it, 'Desempenador de porta', n, 'Desempenador de porta')


def toque(it, n): F(it, 'Fecho toque', n, 'Fecho toque')


def bascula_toque(it, n, l, a, mat, nome='Basculante (abre para baixo)'):
    """Basculante sem puxador: dobradiças + pistão/amortecedor + fecho-toque."""
    P(it, nome, l, a, n, mat)
    F(it, 'Dobradiça', 2 * n, 'Dobradiça Hettich')
    F(it, 'Pistão a gás', 2 * n, 'Pistão com amortecimento')
    toque(it, n)


def painel_duplo(it, L, A, mat, nome, emenda=None):
    """Painel dupla face de 10: duas faces de 18 na cor + quadro/sarrafos internos em Branco.
    emenda = altura da faixa superior (friso esconde a emenda quando A > 275)."""
    import math
    for face in ('face A', 'face B'):
        if emenda:
            P(it, f'{nome} · {face} · faixa superior', L, emenda, 1, mat, 2 * L / 100)
            fl = math.ceil(L / 180)
            P(it, f'{nome} · {face} · corpo', A - emenda - 2, L / fl, fl, mat, 2 * (A - emenda) / 100)
        else:
            fl = math.ceil(L / 180)
            P(it, f'{nome} · {face}', A, L / fl, fl, mat, 2 * A / 100)
    P(it, f'{nome} · quadro e sarrafos internos', A, 6.4, math.ceil(L / 50) + 1, BR15, 0)


def torre(it, L, A, P_, ext, maleiro, ndiv=0, int_=BR15):
    """Armário até o forro em dois corpos: corpo inferior (A − maleiro) + maleiro, laterais na cor."""
    caixa(it, L, A - maleiro, P_, ext, ndiv=ndiv)
    caixa(it, L, maleiro, P_, ext, ndiv=ndiv)
    if int_ != BR15:  # forro interno na cor (fundo visível)
        P(it, 'Forro interno na cor', A - 4, L - 4, 1, int_, 0)


# ══ SALA DE TV ═══════════════════════════════════════════════════════════
it = item('Sala de TV', 'Painel da TV dupla face em Branco Supremo, friso a 60 do forro', '266 × 295 × 10')
painel_duplo(it, 266, 295, BS18, 'Painel TV', emenda=60)
F(it, 'Friso de 2 usinado, 2 faces (m)', 5.32, 'Cava usinada')
F(it, 'Fixação do painel no piso/forro (jogo)', 4, 'Fixação invisível')

it = item('Sala de TV', 'Complemento ripado dupla face em Jequitibá (ripa 3 / vão 1)', '111 × 295 × 10')
P(it, 'Ripado · base (2 faces, emenda a 60 do forro)', 233, 111, 2, JQ18, 0)
P(it, 'Ripado · base faixa superior (2 faces)', 60, 111, 2, JQ18, 0)
ripado(it, 111, 295, JQ18, ripa=3, vao=1, base=False, nome='Ripado face sala')
ripado(it, 111, 295, JQ18, ripa=3, vao=1, base=False, nome='Ripado face escada')
P(it, 'Ripado · topo lateral (lateral lisa, Vista C)', 295, 10, 1, JQ18, 2.95)
P(it, 'Quadro e sarrafos internos', 295, 6.4, 4, BR15, 0)

it = item('Sala de TV', 'Rack suspenso com basculantes, um ripado vazado 1×1', '377 × 40 × 45')
caixa(it, 377, 40, 45, BS18, ndiv=3, base_ext=True, topo_ext=True)
prat(it, 1, 92, 45)
bascula_toque(it, 3, 92.5, 34, BS18)
P(it, 'Basculante ripado · quadro', 94, 34, 1, BS18)
ripado(it, 88, 28, BS18, ripa=1, vao=1, base=False, nome='Ripado vazado 1×1 do basculante')  # cor ≈ Branco Supremo
F(it, 'Dobradiça', 2, 'Dobradiça Hettich'); F(it, 'Pistão a gás', 2, 'Pistão com amortecimento'); toque(it, 1)
F(it, 'Fixação do rack suspenso (jogo)', 4, 'Fixação invisível')

it = item('Sala de TV', 'Painel lateral em Jequitibá com portinhola do quadro geral', '10 × 295 × 75')
P(it, 'Painel lateral · faces (emenda ≈ a 235)', 235, 75, 2, JQ18, 1.5)
P(it, 'Painel lateral · faces (faixa superior)', 60, 75, 2, JQ18, 1.5)
P(it, 'Painel lateral · testa', 295, 10, 1, JQ18, 2.95)
P(it, 'Quadro interno', 295, 6.4, 3, BR15, 0)
P(it, 'Portinhola de acesso ao quadro', 60, 50, 1, JQ18)
F(it, 'Dobradiça', 2, 'Dobradiça Hettich'); toque(it, 1)

it = item('Sala de TV', 'Prateleiras de 3 em Jequitibá entre painéis', '2 × 100 × 3 × 45')
P(it, 'Prateleira · duas faces de 15', 100, 45, 4, JQ15, 0)
P(it, 'Prateleira · frente', 100, 3, 2, JQ15, 2.0)
F(it, 'Fixação invisível', 4, 'Fixação invisível')

it = item('Sala de TV', 'Vidro temperado incolor 8 mm fixo (terceiro)', '100 × 295')
M2(it, 'Vidro temperado incolor 8 mm fixo', 100, 295, 1, 'Vidro temperado')

# ══ QUARTO DA SUÍTE MASTER ═══════════════════════════════════════════════
it = item('Quarto suíte master', 'Cabeceira iluminada: painéis Jequitibá e faixa Petra Magma', '326 × 295 × 10')
P(it, 'Painel Jequitibá (2 em cima, 2 embaixo)', 162, 110, 4, JQ18)
P(it, 'Retorno de 10 dos painéis (topo e base da faixa)', 326, 10, 2, JQ18, 3.26)
P(it, 'Faixa central Petra Magma', 163, 75, 2, PM18)
P(it, 'Sarrafos de fixação', 295, 10, 7, BR15, 0)
F(it, 'Friso de 2 central (m)', 2.95, 'Cava usinada')
F(it, 'LED embutido 4W 2700K, topo e base da faixa (m)', 6.52, 'LED conjunto')
F(it, 'Fonte de LED', 1, 'Fonte de LED')

it = item('Quarto suíte master', 'Armário vertical para vestidos longos', '70 × 295 × 60')
torre(it, 70, 280, 60, JQ18, 75)
faixa(it, 70, 1, JQ18, alt=10)
giro(it, 1, 65, 70, JQ18, pux='')
giro(it, 1, 65, 210, JQ18, pux='')
F(it, 'Puxador cava vertical no MDF (m)', 1.4, 'Cava usinada')
interno(it, 60, prof=58, cab=1, gav=[(29, 60), (29, 60)])   # cabideiro em acabamento bronze

it = item('Quarto suíte master', 'Sapateira vertical com 9 gavetas-sapateira', '60 × 295 × 55')
torre(it, 60, 280, 55, JQ18, 72)
faixa(it, 60, 1, JQ18, alt=10)
giro(it, 1, 50, 70, JQ18, pux='')
giro(it, 1, 50, 210, JQ18, pux='')
F(it, 'Puxador cava vertical no MDF (m)', 1.4, 'Cava usinada')
interno(it, 50, prof=55, sap=9)
P(it, 'Batente das sapateiras', 50, 5, 9, BR15, 0.5)

# ══ CLOSET DA SUÍTE MASTER ═══════════════════════════════════════════════
it = item('Closet suíte master', 'Guarda-roupa com 4 portas de correr Reflecta Bronze, interior Jequitibá', '547 × 295 × 65')
caixa(it, 547, 202, 65, JQ18, ndiv=3, lat_ext=0)                 # corpo inferior, parede a parede
caixa(it, 547, 78, 65, JQ18, ndiv=1, lat_ext=0)                  # maleiro
P(it, 'Forro interno em Jequitibá (fundos visíveis)', 268, 140, 4, JQ15, 0)
P(it, 'Base, teto e divisórias internas em Jequitibá (troca do Branco)', 202, 63, 6, JQ15, 12.1)
faixa(it, 547, 1, JQ18, alt=5, nome='Requadro superior de 5')
faixa(it, 547, 1, JQ18, alt=10, nome='Rodapé de 10')
P(it, 'Requadro lateral de 5', 295, 5, 2, JQ18, 5.9)
P(it, 'Prateleira divisória maleiro / corpo', 268, 63, 2, JQ18, 5.36)
# mód. 1: nichos (coluna 66: 2 prateleiras; coluna 65: 3 prateleiras) + divisória vertical 120
P(it, 'Divisória vertical dos nichos', 120, 63, 1, JQ18, 1.2)
P(it, 'Prateleiras dos nichos', 65, 62, 5, JQ18, 3.25)
F(it, 'Suporte de prateleira (jogo)', 5, 'Suporte de prateleira')
# gavetas: 9 de 133 × 28 (mód. 1, 2 e 3)
gavetas(it, 9, 133, 28, 60, JQ15, pux='espaçado', nome='Gaveta interna 133')
# mód. 4: gaveta de joias, nicho 25, 2 nichos 38
gavetas(it, 1, 133, 13, 55, JQ15, pux='espaçado', nome='Gaveta de joias')
P(it, 'Gaveta de joias · divisórias longitudinais (2)', 129, 9, 2, JQ15, 2.58)
P(it, 'Gaveta de joias · divisórias transversais (7 × 3 faixas)', 24, 9, 7, JQ15, 1.7)
P(it, 'Gaveta de joias · moldura do tampo', 133, 5, 2, JQ18, 2.66); P(it, 'Moldura do tampo · topos', 45, 5, 2, JQ18, 0.9)
M2(it, 'Tampo de vidro incolor da gaveta de joias', 123, 45, 1, 'Vidro temperado')
P(it, 'Prateleiras do mód. 4 (sob joias e nicho 25)', 133, 62, 2, JQ18, 2.66)
P(it, 'Divisória dos nichos de 38', 38, 62, 1, JQ18, 0.38)
F(it, 'Cabideiro bronze 133', 3, 'Cabideiro')
# portas
P(it, 'Porta de correr · moldura/base em MDF', 280, 134, 4, JQ18)
M2(it, 'Vidro Reflecta Bronze nas portas', 134, 280, 4, 'Porta de vidro reflecta bronze')
F(it, 'Puxador cava vertical em perfil de alumínio fosco bronze (m)', 11.2, 'Puxador cava alumínio bronze')  # ⚠ chave nova, a cotar
F(it, 'Sistema de correr (4 folhas pesadas)', 4, 'Sistema de correr Dominus')
desemp(it, 8)
# iluminação: perfil com difusor sob as prateleiras, 4W 2700K, sensores de abertura
F(it, 'Perfil LED com difusor 4W 2700K (m)', 13.9, 'LED conjunto')
F(it, 'Fonte de LED', 2, 'Fonte de LED')
F(it, 'Sensor de abertura de porta para LED', 4, 'Sensor de porta LED')  # ⚠ chave nova, a cotar

it = item('Closet suíte master', 'Ilha: rouparia de correr + mesa de maquiagem com espelho retroiluminado', '326 × 295 × 75')
P(it, 'Lateral externa (Vistas D/E) · faixas 110', 110, 85, 4, JQ18)
P(it, 'Lateral externa · faixa central 75', 75, 75, 2, JQ18)
P(it, 'Divisória central de 5 (2 chapas)', 280, 73, 2, BR15, 2.8)
P(it, 'Testa da divisória central', 280, 5, 1, JQ18, 2.8)
faixa(it, 326, 2, JQ18, alt=10)
# penteadeira 158: armário superior 158 × 140
caixa(it, 158, 140, 73, JQ18, lat_ext=0)
prat(it, 1, 158, 73, k=BR18)
P(it, 'Porta de correr superior', 140, 79, 2, JQ18)
F(it, 'Puxador cava no MDF (30/porta, m)', 0.6, 'Cava usinada')
F(it, 'Sistema de correr (2 folhas, armário superior)', 1, 'Sistema de correr leve')
# nicho do espelho 158 × 75
P(it, 'Nicho do espelho · fundo/requadro em Jequitibá', 158, 75, 1, JQ18, 0)
P(it, 'Requadro de 5 do espelho', 158, 5, 2, JQ18, 3.16); P(it, 'Requadro de 5 · laterais', 65, 5, 2, JQ18, 1.3)
M2(it, 'Espelho bronze retroiluminado (afastado ≈7)', 148, 65, 1, 'Espelho colado')
F(it, 'Fita LED 10W 4000K no contorno do espelho (m)', 4.3, 'LED conjunto')
F(it, 'Fonte de LED', 1, 'Fonte de LED')
# mesa de maquiagem
P(it, 'Tampo da mesa (2 de espessura: 18 + engrosso)', 158, 73, 1, JQ18)
P(it, 'Engrosso do tampo', 158, 8, 2, JQ18, 3.16)
gavetas(it, 2, 79, 13, 65, JQ18, pux='cava', nome='Gaveta makes')
P(it, 'Fundo do vão de pernas', 158, 65, 1, JQ18, 0)
# rouparia 152
caixa(it, 153, 275, 73, JQ18, lat_ext=0)
prat(it, 3, 153, 73, k=BR18)
P(it, 'Porta de correr da rouparia', 275, 76, 2, JQ18)
F(it, 'Puxador cava vertical no MDF (180/porta, m)', 3.6, 'Cava usinada')
F(it, 'Sistema de correr (2 folhas altas)', 2, 'Sistema de correr Dominus')
desemp(it, 4)

it = item('Closet suíte master', 'Painel em Petra Magma com espelho bronze', '135 × 295')
P(it, 'Painel Petra Magma · faixa superior', 135, 105, 1, PM18)
P(it, 'Painel Petra Magma · laterais do espelho', 171, 38, 2, PM18)
P(it, 'Painel Petra Magma · rodapé', 135, 15, 1, PM18)
P(it, 'Sarrafos de fixação', 295, 10, 4, BR15, 0)
F(it, 'Frisos de 2 (m)', 2.7, 'Cava usinada')
M2(it, 'Espelho bronze', 60, 171, 1, 'Espelho colado')

# ══ BANHEIRO DA SUÍTE MASTER ═════════════════════════════════════════════
it = item('Banheiro suíte master', 'Gaveteiro suspenso sob a bancada, 4 gavetas cava', '270 × 25 × 55')
caixa(it, 270, 25, 55, CA18, ndiv=3, base_ext=True)
gavetas(it, 4, 67, 25, 50, CA18, pux='cava')
F(it, 'Fixação do suspenso (jogo)', 3, 'Fixação invisível')
