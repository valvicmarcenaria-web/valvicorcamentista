# -*- coding: utf-8 -*-
"""LADO ARQ · U7T06 — levantamento grupo A  [02/12/2026]
Cozinha e sala do pavimento 1 (A0), despensa (A3), lavabo interno (A3), lavanderia (A3), gourmet (A1).
Leitura completa em _leitura-A.md. "≈" = medida estimada pela escala (ver Dúvidas).
Observações das pranchas: amortecimento em todas as portas e gavetas; puxador cava;
portas reflecta bronze com fecho toque; interior dos armários reflecta em Frapê.
⛔ Pedra (bancadas, sóculos em pedra, envelopamento das ilhas), eletros, cubas, metais e chopeira: FORA.
"""
from base import *

# ── cores do projeto (legendas das pranchas) ────────────────────────────
FA18 = 'MDF Frapê Arauco 18'                   # cozinha e adega: armários (portas, laterais aparentes)
FA15 = 'MDF Frapê Arauco 15'                   # interior dos armários reflecta / prateleiras da adega
JQ18 = 'MDF Jequitibá Arauco 18'               # cozinha/sala: ripado, mesa, brises, acabamentos; despensa
JQ15 = 'MDF Jequitibá Arauco 15'
PM18 = 'MDF Petra Magma Guararapes 18'         # sala: painel de parede e fundo dos nichos da adega
BU18 = 'MDF Búfalo Arauco 18'                  # lavabo interno e gourmet
BS18 = 'MDF Branco Supremo Arauco 18'          # lavanderia


def prat3(it, n, L, prof, mat, nome='Prateleira 3 cm (duas faces de 15)'):
    """Prateleira de 3 cm: duas chapas de 15 coladas, fita na frente e topos."""
    P(it, nome, L, prof, 2 * n, mat, (L + 2 * prof) / 100)


def chapa5(it, nome, c, l, q, mat, nucleo=BR15):
    """Peça de ~5 cm (mesa/brise/quadro): duas faces de 18 na cor + núcleo de 15."""
    P(it, f'{nome} · faces', c, l, 2 * q, mat, 2 * (c + l) / 100)
    P(it, f'{nome} · núcleo', c, l, q, nucleo, 0)


def grade(it, n): F(it, 'Grade de ventilação cromada', n, 'Grade de ventilação cromada')   # ⚠ chave nova, a cotar


def fecho(it, n): F(it, 'Fecho toque', n, 'Fecho toque')


# ══ COZINHA (pav. 1) ═════════════════════════════════════════════════════
it = item('Cozinha', 'Aéreo sobre a geladeira, 2 portas', '93 × 100 × ≈65')
caixa(it, 93, 100, 65, FA18, base_ext=True)
giro(it, 2, 46, 95, FA18, pux='cava')
prat(it, 1, 89, 65)

it = item('Cozinha', 'Acabamento lateral do nicho da geladeira (3 cm)', '≈70 × 185 × 3')
P(it, 'Lateral 3 cm (duas faces de 15)', 185, 70, 2, FA15, (185 + 70) / 100)

it = item('Cozinha', 'Aéreo sobre a janela, 4 básculas reflecta bronze, interior Frapê, LED', '257 × 87 × ≈45')
caixa(it, 257, 87, 45, FA18, ndiv=1, base_ext=True)
P(it, 'Forro interno em Frapê (reflecta)', 253, 83, 1, FA15, 0)
P(it, 'Prateleira em Frapê com LED embutido', 126, 42, 2, FA15, 1.26)
M2(it, 'Báscula reflecta bronze com quadro de alumínio', 126, 40, 4, 'Porta de vidro reflecta bronze')
F(it, 'Dobradiça (báscula)', 8, 'Dobradiça Hettich')
F(it, 'Pistão a gás (báscula)', 8, 'Pistão com amortecimento')
fecho(it, 4)
led(it, round(2.53 + 2.53 + 2.57, 2))           # base superior + prateleira + sob o aéreo

it = item('Cozinha', 'Aéreo lateral, 2 portas, LED abaixo', '103 × 140 × ≈45')
caixa(it, 103, 140, 45, FA18, ndiv=0, base_ext=True)
giro(it, 2, 52, 135, FA18, pux='cava')
prat(it, 2, 99, 45)
led(it, 1.03)

it = item('Cozinha', 'Torre quente (micro + forno), porta superior e 3 gavetas', '70 × 295 × 70')
caixa(it, 70, 285, 68, FA18, ndiv=0)
P(it, 'Travessas dos nichos de eletro', 64, 66, 4, BR15, 0.64)
giro(it, 1, 70, 90, FA18, pux='cava')
prat(it, 1, 66, 66)
gavetas(it, 3, 70, 25, 60, FA18, pux='cava')
P(it, 'Rodapé recuado 10 em Frapê', 70, 10, 1, FA18, 0.7)
grade(it, 3)

it = item('Cozinha', 'Armário da pia, 3 portas', '138 × 75 × ≈65')
caixa(it, 138, 75, 65, FA18, lat_ext=1)
giro(it, 3, 45, 75, FA18, pux='cava')
prat(it, 1, 134, 65)
soculo(it, 138, 65)

it = item('Cozinha', 'Armário inferior direito, 2 portas e 3 gavetas', '166 × 75 × ≈65')
caixa(it, 166, 75, 65, FA18, ndiv=1, lat_ext=1)
giro(it, 2, 48, 75, FA18, pux='cava')
prat(it, 1, 94, 65)
gavetas(it, 3, 70, 25, 60, FA18, pux='cava')
soculo(it, 166, 65)

it = item('Cozinha', 'Ilha do cooktop: 4 gavetões, gaveta lixeira e porta', '290 × 75 × 60')
caixa(it, 290, 75, 60, FA18, ndiv=3, lat_ext=0)          # laterais em pedra
P(it, 'Lateral de encosto', 75, 60, 2, BR15, 0.75)
gavetas(it, 4, 93, 38, 55, FA18, pux='cava', nome='Gavetão')
gavetas(it, 1, 50, 75, 55, FA18, pux='cava', nome='Gaveta lixeira')
F(it, 'Lixeira embutida (kit)', 1, 'Lixeira embutida')   # ⚠ chave nova, a cotar
giro(it, 1, 50, 75, FA18, pux='cava')
prat(it, 1, 46, 60)
soculo(it, 290, 60)

it = item('Cozinha', 'Mesa em Jequitibá encostada na ilha, tampo e pés de 5 cm', '300 × 85 × 50')
chapa5(it, 'Tampo 5 cm', 300, 50, 1, JQ18)
chapa5(it, 'Pé lateral 5 cm', 80, 50, 2, JQ18)

it = item('Cozinha', 'Estante cristaleira: portas reflecta, básculas, gavetões', '308 × 295 × 55')
caixa(it, 308, 285, 55, FA18, ndiv=4)
P(it, 'Travessas horizontais (5 cm aparentes)', 304, 55, 2, FA18, 6.08)
P(it, 'Forro interno da cristaleira em Frapê', 298, 115, 1, FA15, 0)
P(it, 'Rodapé 10', 308, 10, 1, FA18, 3.08)
giro(it, 2, 60, 80, FA18, pux='cava')
P(it, 'Báscula superior 37', 186, 37, 1, FA18); P(it, 'Báscula superior 43', 186, 43, 1, FA18)
F(it, 'Dobradiça (básculas)', 4, 'Dobradiça Hettich'); F(it, 'Pistão a gás', 4, 'Pistão com amortecimento')
F(it, 'Puxador cava das básculas (m)', 3.72, 'Cava usinada')
prat(it, 3, 186, 55); prat(it, 2, 60, 55)                  # vãos superiores
M2(it, 'Porta reflecta bronze com quadro de alumínio', 60, 115, 5, 'Porta de vidro reflecta bronze')
F(it, 'Dobradiça (porta de vidro)', 15, 'Dobradiça Hettich')
fecho(it, 5)
F(it, 'Prateleira de vidro (≈298 × 50)', 3, 'Prateleira de vidro')
giro(it, 2, 60, 75, FA18, pux='cava')
prat(it, 2, 60, 55)                                        # vãos laterais de baixo
gavetas(it, 4, 93, 38, 50, FA18, pux='cava', nome='Gavetão')
led(it, 2.98)

it = item('Cozinha', 'Painel ripado 4×1 em Jequitibá com porta de correr integrada', '170 × 295 · porta 80 × 210')
painel(it, 90, 295, JQ18, 'Painel fixo (base do ripado)')
P(it, 'Painel acima da porta (base do ripado)', 80, 85, 1, JQ18, 1.6)
ripado(it, 170, 295, JQ18, ripa=4, vao=1, base=False, nome='Ripado 4×1')
porta_passagem(it, 80, 210, JQ18, 'correr')
P(it, 'Porta · contraface em Jequitibá (lado da sala)', 210, 80, 1, JQ18)
ripado(it, 80, 210, JQ18, ripa=4, vao=1, base=False, nome='Ripado da face posterior da porta')

it = item('Cozinha', 'Painéis de acabamento em Jequitibá (lateral, coluna e retorno)', '24 + 175 + 20 × 295')
P(it, 'Acabamento lateral da cristaleira', 295, 24, 1, JQ18, 2 * 2.95)
painel(it, 175, 295, JQ18, 'Painel de acabamento (vista E)')
P(it, 'Retorno da coluna (vista F)', 295, 20, 1, JQ18, 2 * 2.95)

# ══ SALA (pav. 1) ════════════════════════════════════════════════════════
it = item('Sala', 'Painel de parede em Petra Magma com retorno', '225 × 295 + retorno 23')
painel(it, 225, 295, PM18, 'Painel Petra Magma')
P(it, 'Retorno lateral', 295, 23, 1, PM18, 2 * 2.95)

it = item('Sala', 'Adega em Frapê: 14 prateleiras de garrafa iluminadas, 4 portas embaixo', '197 × 295 × 35')
caixa(it, 197, 295, 35, FA18, ndiv=1, base_ext=True, topo_ext=True)
P(it, 'Travessa entre adega e armário (5)', 187, 35, 1, FA18, 1.87)
P(it, 'Fundo dos nichos em Petra Magma', 205, 91, 2, PM18, 0)
prat3(it, 14, 91, 30, FA15, 'Prateleira de adega 3 cm com recortes de garrafa')
F(it, 'Usinagem dos recortes de garrafa (prateleira)', 14, 'Usinagem de recorte de adega')   # ⚠ chave nova, a cotar
giro(it, 4, 47, 80, FA18, pux='cava')
prat(it, 6, 91, 35)
led(it, round(14 * 0.91, 2))
F(it, 'Fonte de LED extra (adega 12,7 m)', 1, 'Fonte de LED')

it = item('Sala', 'Painel de brises fixos em Jequitibá + revestimento da coluna', '373 × 295 × 26 + coluna 58 × 26')
chapa5(it, 'Quadro superior e inferior', 373, 26, 2, JQ18)
chapa5(it, 'Brise 5 × 20', 285, 20, 24, JQ18)                 # ≈24 brises (5 cm, a cada 15)
F(it, 'Fixação de brise (pino, un)', 48, 'Pino de brise')
P(it, 'Revestimento da coluna · frente e fundo', 295, 58, 2, JQ18)
P(it, 'Revestimento da coluna · laterais', 295, 26, 2, JQ18)
P(it, 'Revestimento da coluna · contraplaca', 295, 52, 2, BR15, 0)

# ══ DESPENSA ═════════════════════════════════════════════════════════════
it = item('Despensa', 'Prateleiras em L de 3 cm em Jequitibá', '130 + 60 × 35 · 5 níveis')
prat3(it, 5, 130, 35, JQ15)
prat3(it, 5, 60, 35, JQ15)
F(it, 'Fixação invisível (un)', 20, 'Fixação invisível')

it = item('Despensa', 'Prateleira de apoio da mesa de costura', '130 × 3 × 25')
prat3(it, 1, 130, 25, JQ15)
F(it, 'Fixação invisível (un)', 3, 'Fixação invisível')

# ══ LAVABO INTERNO ═══════════════════════════════════════════════════════
it = item('Lavabo interno', 'Armário suspenso sob a bancada, báscula', '120 × 35 × 50')
caixa(it, 120, 35, 50, BU18, base_ext=True)
bascula_baixo(it, 118, 35, BU18)
F(it, 'Fixação do suspenso (jogo)', 1, 'Fixação invisível')

# ══ LAVANDERIA ═══════════════════════════════════════════════════════════
it = item('Lavanderia', 'Armário aéreo, 3 portas', '165 × 125 × 33')
caixa(it, 165, 123, 33, BS18, ndiv=0, base_ext=True)
giro(it, 3, 54, 123, BS18, pux='cava')
prat(it, 2, 161, 33)

it = item('Lavanderia', 'Armário sob o tanque, 2 portas', '85 × 70 × 60')
caixa(it, 85, 70, 60, BS18, lat_ext=1)
giro(it, 2, 42, 70, BS18, pux='cava')
prat(it, 1, 81, 60)
soculo(it, 85, 60)

it = item('Lavanderia', 'Compartimento do cesto de roupa, báscula', '105 × 70 × 60')
caixa(it, 105, 70, 60, BS18, lat_ext=1)
bascula_baixo(it, 103, 70, BS18)
F(it, 'Cesto aramado metálico basculante', 1, 'Cesto aramado basculante')   # ⚠ chave nova, a cotar
soculo(it, 105, 60)

it = item('Lavanderia', 'Cabideiro em metal cromado', '165')
F(it, 'Cabideiro metálico cromado 1,65 m', 1, 'Cabideiro')

# ══ GOURMET ══════════════════════════════════════════════════════════════
it = item('Gourmet', 'Bancada: armário rebaixado (churrasqueira), gaveteiro e armário da pia', '301 × 60/75 × 60')
caixa(it, 90, 60, 60, BU18, lat_ext=1)
giro(it, 2, 44, 60, BU18, pux='cava')
prat(it, 1, 86, 60)
caixa(it, 211, 75, 60, BU18, ndiv=1, lat_ext=1)
gavetas(it, 4, 52, 19, 55, BU18, pux='cava')
giro(it, 3, 52, 75, BU18, pux='cava')
prat(it, 1, 155, 60)
soculo(it, 301, 60)

it = item('Gourmet', 'Prateleiras em madeira natural com estrutura de alumínio preto', '2 × 166 × 3 × 35')
F(it, 'Prateleira em madeira natural 166 × 35 × 3 (mesma da mesa gourmet)', 2, 'Prateleira de madeira natural')   # ⚠ chave nova, a cotar
F(it, 'Estrutura em alumínio anodizado preto (3 montantes ≈125 + fixação)', 1, 'Serralheria metalon')

it = item('Gourmet', 'Ilha da chopeira: 4 portas, divisória e prateleira', '170 × 95 × 60')
caixa(it, 170, 95, 60, BU18, ndiv=1, lat_ext=0)          # envelopada em pedra
P(it, 'Lateral de encosto', 95, 60, 2, BR15, 0.95)
giro(it, 4, 42, 95, BU18, pux='cava')
prat(it, 1, 82, 60)
soculo(it, 170, 60)
