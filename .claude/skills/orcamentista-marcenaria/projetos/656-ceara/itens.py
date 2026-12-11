# -*- coding: utf-8 -*-
"""[656] APARTAMENTO CEARÁ · Bruno e Ana Lúcia — levantamento peça a peça
   [10/12/2026]

Fonte: 22 pranchas A2 da DUBAL ARQUITETURA E DESIGN, rev. R04, lidas uma a uma.
Dossiê: `projetos/2026-656-apto-ceara-bruno-ana-lucia.md`.

⭐ PREMISSAS FIXADAS PELO JONATHAN [10/12/2026]
   · profundidade: peça a peça, as 22 pranchas
   · MC alvo 40% nos dois cenários
⭐ REVISÃO 02 [Jonathan 10/12/2026] — "coloque a hafele, com 35%"
   · cenário fechado: HÄFELE. O Blum fica no motor como referência de upgrade.
   · MC alvo: 35%. ⚠ É o PISO DA CASA (MC_PISO), não o meio da faixa ideal.
     Qualquer desconto a partir daqui fura o piso.
   · dois cenários de ferragem: Blum e Häfele
   · RT de 10%, sem comissão de vendedor  →  base 76,09%

⛔ O QUE NÃO É ESCOPO
  · PEDRA — regra 19 da casa. Bancadas de cozinha, banhos e serviço saem da
    marmoraria. A caixaria sai pronta para receber.
  · eletros: cooktop, coifa, forno, microondas, lava-louça, geladeira.
  · tapeçaria do banco do canto alemão (espuma e tecido) e do banco do Gabriel.
  · vidro canelado da cristaleira com perfil cromado — vidraceiro.
  · louças, metais, revestimento, pintura, forro e elétrica.
  · QUARTO DE SERVIÇO — a folha 6 só traz armário existente mantido.

⚠⚠ AS DUAS RESSALVAS QUE A PRANCHA OBRIGA
  1. O MDF do item 30 (a maior estante da casa, 365,5 cm) está escrito
     "A DEFINIR" na legenda. Aqui entra ao preço do Melamínico Fosco. É PISO.
  2. O item 31 pede casar veio, tom e acabamento com marcenaria antiga em
     madeira natural. Não é garantível com MDF de catálogo.

⚠ ONZE PADRÕES DE MDF num só apartamento. O custo de chapa NÃO é calculado por
  área total: é calculado **por cor e por espessura, com chapa inteira**
  (`ceil`), porque não se compra meia chapa de uma cor usada uma vez. A sobra
  morta aparece no número, em vez de sumir numa média.

★ = preço arbitrado por mim, não veio da Base de Custos. Listado no fim.
"""
import importlib.util, math, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('motor_mc', P/'motor_mc.py')
M = importlib.util.module_from_spec(spec); sys.modules['motor_mc'] = M
spec.loader.exec_module(M)

br  = lambda v: f'{v:,.0f}'.replace(',', '.')
br1 = lambda v: f'{v:,.1f}'.replace(',', 'X').replace('.', ',').replace('X', '.')

# ── bases de custo ──────────────────────────────────────────────────────────
CH_M2, APROV = 2.75*1.85, 0.80          # chapa cheia e aproveitamento da casa
PRECO  = {6: 300.0, 15: 500.0, 18: 600.0}   # MDF Melamínico Fosco (PISO)
BTX    = 'Branco TX'
PRECO_BTX = {6: 190.0, 15: 260.0, 18: 330.0}    # Base de Custos, dados/materiais.json

# ⭐ A CAIXARIA VAI EM BRANCO TX, como a casa faz. A Base de Custos registra o
#   uso de cada espessura: 6 mm "fundos", 15 mm "estrutura/caixaria", 18 mm
#   "portas". A cor nobre da prancha fica no que APARECE — portas, frentes,
#   prateleiras e fundos de nicho aberto, painéis, ripas, rodapés, rodatetos,
#   testeiras e tampos. Foi assim no Eliuton 2ª fase (213 dos 264 m² em
#   Branco TX) e é o que separa um orçamento real de um orçamento caro à toa.
INTERNO = {
    'Fundo', 'Fundo falso · saída de ar', 'Lateral e divisória', 'Lateral',
    'Base', 'Base e tampo', 'Base, tampo e horizontal', 'Base, tampo e maleiro',
    'Travessa superior', 'Travessa e apoio', 'Horizontal estrutural', 'Maleiro',
    'Prateleira interna', 'Prateleira de sapatos', 'Tampo e horizontal',
    'Gaveta · lateral', 'Gaveta · frente e fundo', 'Gaveta · fundo',
    'Montante · faces', 'Montante da escrivaninha', 'Montante do painel',
    'Montante interno', 'Apoio do tampo', 'Sarrafo de fixação', 'Base · divisória',
    'Caixa do banco', 'Nicho E3 · caixa', 'Tampo de assento',
    'Fundo da escrivaninha',
    'Retorno E1 · lateral', 'Retorno E1 · horizontal',
    'Módulo E2 · lateral', 'Módulo E2 · horizontal',
    'Coluna E4 · lateral', 'Coluna E4 · horizontal',
}
# ⭐ Móveis em que o INTERNO É A FACHADA: closet e estantes abertas. Nesses
#   não há caixaria escondida — tudo vai na cor da prancha.
ABERTO = {'Item 05 · Closet ELA', 'Item 06 · Closet ELE',
          'Item 14 · Estante de nichos do canto alemão',
          'Item 20 · Painéis com nichos'}
FITA_M = 3.0 + 2.5                      # fita cor 22 mm + filetagem na máquina
CORTE_CH, CORTE_PC = 2.0, 2.5           # regra 10 da casa
CONS   = 0.06                           # consumíveis sobre chapa + fita + corte

# ⚠ As linhas Essencial, Velluto e Thera são TEXTURIZADAS. A Base de Custos não
#   tem preço de texturizado — o mesmo furo registrado no Eliuton 2ª fase e na
#   Nádia & Maurílio. Entram aqui ao piso do Fosco; o relatório abre a
#   sensibilidade de +10/20/30% sobre a chapa.
TEXTURIZADA = {'Azul Profundo Essencial', 'Gianduia Natural Velluto',
               'Hibisco Essencial', 'Carvalho Brun Thera', 'Berneck Nude Vel'}

# ── ferragem: o que muda entre os cenários ──────────────────────────────────
#   dobradiça  Blum Clip Top Blumotion 50  ×  Häfele Metalla 35
#   corrediça  Blum Movento        400/par ×  Häfele Matrix Box 150/par
#   oculta     a prancha do CLOSET crava Blum. No cenário Häfele vira Matrix
#              Box — substituição DECLARADA, não silenciosa.
# ⛔ articulador e pulsador NÃO mudam: a casa não tem Häfele Free Flap nem
#   push-to-open Häfele cotados. Não se inventa preço.
FER = {
    'dobr':  dict(blum= 50.0, haf= 35.0),
    'corr':  dict(blum=400.0, haf=150.0),
    'artic': dict(blum=390.0, haf=390.0),   # Blum Aventos HK-S
    'puls':  dict(blum=100.0, haf=100.0),   # Blum TIP-ON
}
FER_FIXA = {
    'cava':    50.0,    # cava 35° usinada, por peça — Base de Custos
    'puxador': 90.0,    # ★ Zen Beetle base Granada champagne / Coin Kids / Sorento
    'cabide':  60.0,    # cabideiro oval inox
    'corr_pes':40.0,    # corrediça telescópica Häfele (gaveta interna, os dois cenários)
}

# ── terceiros ───────────────────────────────────────────────────────────────
ESPELHO_M2 = 600.0    # espelho prata — Base de Custos
VIDRO_MIN  = 280.0    # piso por folha pequena (ref. Kenia & Fábio 12/06/2026)
VIDRO_10   = 500.0    # ★ prateleira em vidro temperado 10 mm, lapidado
LED_M      = 150.0    # LED COB: fita + perfil + usinagem, por metro
PALHA_PT   = 280.0    # ★ porta com moldura usinada + tela tipo palha aplicada
SUP_TV     = 350.0    # ★ reforço metálico de apoio da TV dentro da estante
PERFIL_M   = 120.0    # ★ perfil de alumínio slim (bronze/natural), por metro

PCS, FERR, TER, LED = {}, {}, {}, {}
AMB, COR = {}, {}     # móvel -> ambiente · móvel -> cor principal


def mov(nome, ambiente, cor):
    PCS.setdefault(nome, []); TER.setdefault(nome, 0.0); LED.setdefault(nome, 0.0)
    FERR.setdefault(nome, dict.fromkeys(list(FER) + list(FER_FIXA), 0))
    AMB[nome], COR[nome] = ambiente, cor


def a(k, esp, desc, c, l, q=1, fc=2, cor=None):
    """peça: espessura, descrição, comprimento, largura, quantidade, nº de
    bordas com fita (0 = nenhuma, 1 = uma longa, 2 = duas longas, 4 = tudo),
    cor (None = a cor principal do móvel)."""
    if cor is None and desc in INTERNO and k not in ABERTO:
        cor = BTX
    PCS[k].append((esp, desc, c, l, q, fc, cor or COR[k]))


def f(k, **kw):
    for key, v in kw.items(): FERR[k][key] += v


def ter(k, v): TER[k] += v
def led(k, m): LED[k] += m


def gaveta(k, n, larg, prof, alt=15, esp_f=18, frente=None, h_frente=None,
           cor_frente=None):
    """n CAIXAS de gaveta. `frente` é o nº de FRENTES visíveis (a gaveta dupla
    tem 2 caixas e 1 frente). Cada caixa leva 1 par de corrediça."""
    nf = n if frente is None else frente
    if nf:
        a(k, esp_f, 'Frente de gaveta', larg, h_frente or alt+10, nf, 4, cor_frente)
    a(k, 15, 'Gaveta · lateral',        prof-6, alt, 2*n, 1)
    a(k, 15, 'Gaveta · frente e fundo', larg-8, alt, 2*n, 1)
    a(k,  6, 'Gaveta · fundo',          larg-8, prof-8, n, 0)
    f(k, corr=n)


def ripado(k, extensao, altura, passo=5, larg_ripa=4, cor=None):
    """Painel ripado: uma ripa a cada `passo` cm. Devolve o nº de ripas.
    ⚠ c = a ALTURA da ripa (é o lado comprido, o que leva fita)."""
    n = int(round(extensao/passo))
    a(k, 18, f'Ripa {larg_ripa} cm ({n} un)', altura, larg_ripa, n, 2, cor)
    return n


def caixao(k, larg, alt, prof, n_montantes, cor=None):
    """Estante de montante estrutural tipo caixão (10 cm), como o DET.01 do
    Estar Íntimo e o DET.02 da Sala. Cada montante = 2 chapas de 15 + testeira
    de 18. Devolve a largura útil somada dos vãos."""
    a(k, 15, 'Montante · faces',     alt, prof, 2*n_montantes, 1, cor)
    a(k, 18, 'Montante · testeira',  alt, 10,   n_montantes,   2, cor)
    a(k, 15, 'Base e tampo',         larg, prof, 2, 1, cor)
    # ⛔ o FUNDO não sai daqui: numa estante aberta ele é fachada, e cada
    #   estante declara o seu na cor que a prancha manda.
    return larg - n_montantes*10


def porta_espelho(k, larg, alt, n):
    """Porta de giro em espelho prata com perfil de alumínio slim. O espelho e
    o perfil vêm PRONTOS do vidraceiro; a dobradiça e a instalação são nossas.
    Entra como terceiro dentro do móvel — o volume aqui não chega ao patamar
    que justificou cascata de revenda no closet da Jaqueline."""
    m2  = larg/100*alt/100*n
    per = 2*(larg+alt)/100*n
    ter(k, max(m2*ESPELHO_M2, n*VIDRO_MIN) + per*PERFIL_M)


# ════════════════════════════════════════════════════════════════════════════
# 01 · COZINHA  — folhas 1 a 3 · 19,40 m² · PD 277 · forro 238
#   MDF Duratex Azul Profundo linha Essencial · banco em Nogueira Caiena
#   E1 284×277 · E2 611×277 · E3 378×238 · E4 353×238 · E5 611×277 · E6 284×277
# ════════════════════════════════════════════════════════════════════════════
AZ, NOG = 'Azul Profundo Essencial', 'Nogueira Caiena'

K = 'Item 16 · Armário inferior sob bancada'; mov(K, '01 Cozinha', AZ)
# E2: 283 de bancada · E1: 141 de módulos — 424 de frente, 63 de caixa sobre
# sóculo de 24, profundidade 60. 4 gavetões + 4 gavetas na legenda.
for larg, nmod in ((283, 5), (141, 3)):
    a(K, 15, 'Lateral e divisória',   63, 60, nmod, 1)
    a(K, 15, 'Base',               larg-4, 60, 1, 1)
    a(K, 15, 'Travessa superior',  larg-4, 10, 2, 1)
    a(K,  6, 'Fundo',                larg, 63, 1, 0)
    a(K, 18, 'Sóculo',               larg, 24, 1, 1)
a(K, 18, 'Porta de abrir',         44.5, 63, 4, 4)
a(K, 15, 'Prateleira interna',     42.7, 58, 4, 1)
gaveta(K, 4, 60, 60, alt=18, h_frente=31)     # 4 gavetões
gaveta(K, 4, 60, 60, alt=12, h_frente=16)     # 4 gavetas
f(K, dobr=8, puxador=12)

K = 'Item 17 · Armário superior sobre bancada'; mov(K, '01 Cozinha', AZ)
# E2: 345 × 105 (100 útil) · E1: 46 × 105 · mais 2 nichos abertos de 49.
# Profundidade 35, suspenso.
for larg, nmod in ((345, 5), (46, 2)):
    a(K, 15, 'Lateral e divisória',  105, 35, nmod, 1)
    a(K, 15, 'Base e tampo',       larg-4, 35, 2, 1)
    a(K,  6, 'Fundo',                larg, 105, 1, 0)
a(K, 15, 'Prateleira interna',     63.2, 33, 5, 1)
a(K, 18, 'Porta de abrir',         41.8, 105, 6, 4)
a(K, 15, 'Nicho aberto · fundo',     49, 105, 2, 1)
f(K, dobr=12, puxador=6)

K = 'Item 13 · Torre de forno e microondas'; mov(K, '01 Cozinha', AZ)
# E6: 94 de largura (47 + 47) × 277 × 60. Forno, microondas e gavetão.
# Fundo falso para saída de ar · DET.09 rodateto com grelha.
a(K, 15, 'Lateral e divisória',     267, 60, 3, 1)
a(K, 15, 'Horizontal estrutural',    45, 60, 6, 1)
a(K,  6, 'Fundo',                    94, 267, 1, 0)
a(K,  6, 'Fundo falso · saída de ar', 94, 120, 1, 0)
a(K, 18, 'Rodapé',                   94, 10, 1, 1)
a(K, 18, 'Porta de abrir',           45, 110, 2, 4)
a(K, 18, 'Rodateto com grelha',      94, 12, 1, 4)
gaveta(K, 2, 90, 60, alt=20, h_frente=30)
f(K, dobr=4, puxador=4)

K = 'Item 12 · Armário com nicho central'; mov(K, '01 Cozinha', AZ)
# E4: 157 de largura (141 de módulos) × 238 · E5: 46,5 + 46. Profundidade 40.
# Portas com borda de 5 cm e miolo em vidro canelado ou MDF.
# ⛔ o nicho central é em GRANITO — marmoraria. A caixaria sai pronta.
a(K, 15, 'Lateral e divisória',     238, 40, 4, 1)
a(K, 15, 'Base, tampo e horizontal', 153, 40, 4, 1)
a(K,  6, 'Fundo',                   157, 238, 1, 0)
a(K, 15, 'Prateleira',             45.5, 38, 6, 1)
a(K, 18, 'Porta · moldura 5 cm',   46.5, 95, 2, 4)
a(K, 18, 'Porta · moldura 5 cm',     46, 95, 2, 4)
a(K, 18, 'Porta inferior',         49.5, 70, 3, 4)
f(K, dobr=14, puxador=7)
ter(K, 2*VIDRO_MIN)                 # 2 miolos em vidro canelado — vidraceiro

K = 'Item 15 · Cristaleira'; mov(K, '01 Cozinha', AZ)
# E2: 168 de largura (160 útil) × 238 (223 útil) · E3: módulo de 65 com
# 4 prateleiras de 44 de profundidade.
# ⛔ as portas são de VIDRO CANELADO com perfil de alumínio cromado — vidraceiro.
a(K, 15, 'Lateral e divisória',     223, 45, 4, 1)
a(K, 15, 'Base, tampo e horizontal', 164, 45, 4, 1)
a(K,  6, 'Fundo',                   168, 223, 1, 0)
a(K, 15, 'Prateleira',               52, 44, 8, 1)
a(K, 18, 'Rodapé',                  168, 12, 1, 1)
f(K, dobr=8, puxador=4)
ter(K, 4*VIDRO_MIN + 4*2*(0.41+1.50)*PERFIL_M)   # 4 folhas + perfil cromado

K = 'Item 14 · Estante de nichos do canto alemão'; mov(K, '01 Cozinha', AZ)
# E5: 216 de extensão · E3: 20 de profundidade × 128 de altura, 4 nichos de 30.
a(K, 15, 'Lateral e divisória',     128, 20, 4, 1)
a(K, 15, 'Divisória horizontal',     68, 20, 9, 1)
a(K,  6, 'Fundo',                   216, 128, 1, 0)
a(K, 18, 'Testeira à vista',        216, 4, 2, 2)

K = 'Item 18 · Armário da geladeira'; mov(K, '01 Cozinha', AZ)
# E2: 98 de largura × 277 × 70. 2 portas de giro na parte superior (75 de
# altura) com DETALHE ALMOFADADO. ⛔ a geladeira é do cliente.
a(K, 15, 'Lateral',                 267, 70, 2, 1)
a(K, 15, 'Tampo e horizontal',       94, 70, 3, 1)
a(K,  6, 'Fundo',                    98, 267, 1, 0)
a(K, 18, 'Porta superior almofadada', 47, 75, 2, 4)
a(K, 18, 'Moldura da almofada',      47, 5, 4, 4)
a(K, 18, 'Moldura da almofada',      65, 5, 4, 4)
a(K, 15, 'Painel lateral à vista',  267, 70, 1, 1)
f(K, dobr=4, puxador=2)

K = 'Item 19 · Banco do canto alemão'; mov(K, '01 Cozinha', NOG)
# Base em Nogueira Caiena, em L ≈ 216 + 130, assento a 45, profundidade 45.
# ⛔ espuma D33 e tecido Doratelli são da TAPEÇARIA.
for larg in (216, 130):
    a(K, 18, 'Frente do banco',    larg, 40, 1, 4)
    a(K, 15, 'Travessa e apoio',   larg-4, 45, 2, 1)
    a(K, 15, 'Montante interno',     40, 45, 3, 1)
    a(K, 15, 'Tampo de assento',   larg-4, 45, 1, 1)
    a(K, 18, 'Rodapé recuado',     larg, 5, 1, 1)

K = 'P1 · Porta de correr em marcenaria'; mov(K, '01 Cozinha', AZ)
# Vão 80 × 210, abertura 70 × 205 · DET.01.
a(K, 18, 'Folha de correr',          80, 210, 1, 4)
a(K, 18, 'Testeira do trilho',      100, 12, 1, 4)
f(K, puxador=1)
ter(K, 420.0)                       # ★ kit de correr embutido para folha de MDF


# ════════════════════════════════════════════════════════════════════════════
# 02 · ÁREA DE SERVIÇO — folhas 4 e 5 · 8,28 m² · PD 276
#   MDF Duratex Gianduia Natural linha Velluto
#   E1 425 · E2 187 · E3 425 · E4 215
# ════════════════════════════════════════════════════════════════════════════
GIA = 'Gianduia Natural Velluto'

K = 'Item 08 · Armário sob a bancada'; mov(K, '02 Área de serviço', GIA)
# E2: 187 de frente × 63 × 55, com nichos para máquina de lavar e tanque.
a(K, 15, 'Lateral e divisória',      63, 55, 4, 1)
a(K, 15, 'Base',                    183, 55, 1, 1)
a(K, 15, 'Travessa superior',       183, 10, 2, 1)
a(K,  6, 'Fundo',                   187, 63, 1, 0)
a(K, 18, 'Sóculo',                  187, 10, 1, 1)
a(K, 18, 'Porta de abrir',           44, 63, 2, 4)
a(K, 15, 'Prateleira interna',     42.2, 53, 2, 1)
f(K, dobr=4, puxador=2)

K = 'Item 09 · Armário com cabideiro e gavetões'; mov(K, '02 Área de serviço', GIA)
# E4: 215 de frente · duas alturas na legenda, 147 (cabideiro) + 71 (gavetões),
# profundidade 55.
a(K, 15, 'Lateral e divisória',     218, 55, 3, 1)
a(K, 15, 'Base, tampo e horizontal', 211, 55, 3, 1)
a(K,  6, 'Fundo',                   215, 218, 1, 0)
a(K, 18, 'Rodapé',                  215, 10, 1, 1)
a(K, 18, 'Porta de abrir',        53.25, 147, 4, 4)
a(K, 15, 'Prateleira interna',    103.5, 53, 2, 1)
gaveta(K, 2, 103.5, 55, alt=20, h_frente=34)
f(K, dobr=8, cabide=2, puxador=6)

K = 'Item 10 · Prateleiras'; mov(K, '02 Área de serviço', GIA)
# Prateleiras soltas nas paredes longas (E1/E3), em Gianduia Natural Velluto.
a(K, 18, 'Prateleira',              100, 30, 4, 4)
a(K, 18, 'Mão-francesa em MDF',      28, 25, 8, 4)


# ════════════════════════════════════════════════════════════════════════════
# 04 · BANHO MASTER — folha 7 · 8,63 m² · PD 240 · MDF Berneck Nude
#   E1 198 · E4 209 · E5 337
# ════════════════════════════════════════════════════════════════════════════
NUD = 'Berneck Nude'

K = 'Item 01 · Armário sob a bancada'; mov(K, '04 Banho master', NUD)
# E1: 198 de frente × 60 de caixa × 45. ⛔ a bancada é de PEDRA — marmoraria.
a(K, 15, 'Lateral e divisória',      60, 45, 4, 1)
a(K, 15, 'Base',                    194, 45, 1, 1)
a(K, 15, 'Travessa superior',       194, 10, 2, 1)
a(K,  6, 'Fundo',                   198, 60, 1, 0)
a(K, 18, 'Sóculo',                  198, 10, 1, 1)
a(K, 18, 'Porta de abrir',           46, 60, 2, 4)
gaveta(K, 2, 94, 45, alt=16, h_frente=29)
f(K, dobr=4, puxador=4)

K = 'Item 02 · Espelheira'; mov(K, '04 Banho master', NUD)
# E1: 198 de frente × 90 × 15. Portas em ESPELHO PRATA com perfil de alumínio
# SLIM BRONZE e PUXADOR DE TRESPASSE (o puxador é o próprio perfil).
a(K, 15, 'Lateral e divisória',      90, 15, 4, 1)
a(K, 15, 'Base e tampo',            194, 15, 2, 1)
a(K,  6, 'Fundo',                   198, 90, 1, 0)
a(K, 15, 'Prateleira interna',       62, 14, 3, 1)
porta_espelho(K, 64, 90, 3)
f(K, dobr=6)


# ════════════════════════════════════════════════════════════════════════════
# 05 · CLOSET SUÍTE — folha 8 · 6,58 m² · PD 276 · planta 313 × 210
#   MDF Berneck Nude
# ⭐⭐ A prancha CRAVA corrediça OCULTA BLUM e puxador embutido Zen Smart.
#    No cenário Häfele a oculta vira Matrix Box — substituição DECLARADA.
# ════════════════════════════════════════════════════════════════════════════
CX_C, PROF_C, ROD_C = 266, 60, 10      # caixa, profundidade e rodapé do closet


def parede_closet(k, modulos, gavetas_em, prateleiras_em, cabides, sapatos):
    """Uma parede de closet de 313 × 276 × 60."""
    larg = sum(modulos) + 1.8*(len(modulos)+1)
    a(k, 15, 'Lateral e divisória',  CX_C, PROF_C, len(modulos)+1, 1)
    a(k, 15, 'Base e tampo',       larg-3.6, PROF_C, 2, 1)
    for m in modulos:
        a(k, 15, 'Maleiro',             m, PROF_C, 1, 1)
    a(k,  6, 'Fundo',                larg, CX_C, 1, 0)
    a(k, 18, 'Rodapé',               larg, ROD_C, 1, 1)
    for m, n in prateleiras_em:
        a(k, 15, 'Prateleira',          m, PROF_C-2, n, 1)
    for m, n in sapatos:
        a(k, 15, 'Prateleira de sapatos', m, PROF_C-2, n, 1)
    if gavetas_em:
        m, n = gavetas_em
        gaveta(k, n, m, PROF_C, alt=18, h_frente=22.5)
    f(k, cabide=cabides)
    return larg


K = 'Item 05 · Closet ELA'; mov(K, '05 Closet suíte', NUD)
# 313 de parede = 4 módulos. 8 gavetas, 6 sapateiros, maleiro em todos.
parede_closet(K, [78, 78, 78, 71.8], gavetas_em=(78, 8),
              prateleiras_em=[(71.8, 4)], cabides=4, sapatos=[(78, 6)])
f(K, puxador=8)                 # ⭐ Zen Smart embutido — cava não, puxador sim

K = 'Item 06 · Closet ELE'; mov(K, '05 Closet suíte', NUD)
# 313 de parede = 4 módulos. 8 gavetas, 6 sapateiros, maleiro em todos.
parede_closet(K, [78, 78, 78, 71.8], gavetas_em=(78, 8),
              prateleiras_em=[(71.8, 4)], cabides=4, sapatos=[(78, 6)])
f(K, puxador=8)

K = 'Item 07 · Módulo central com portas de espelho'; mov(K, '05 Closet suíte', NUD)
# ≈ 90 de largura no fundo do closet × 240 × 35, com PORTAS DE GIRO EM ESPELHO
# PRATA e perfil de alumínio SLIM.
a(K, 15, 'Lateral e divisória',     240, 35, 3, 1)
a(K, 15, 'Base, tampo e horizontal', 86, 35, 3, 1)
a(K,  6, 'Fundo',                    90, 240, 1, 0)
a(K, 15, 'Prateleira interna',       86, 33, 4, 1)
porta_espelho(K, 45, 240, 2)
f(K, dobr=6)


# ════════════════════════════════════════════════════════════════════════════
# 06 · SUÍTE MASTER — folhas 9 e 10 · 17,79 m² · PD 262
#   Um único item: EST4, estante/divisória RIPADA em Nogueira Caiena.
# ⛔ escrivaninha, mesa Condesa e cama são MOBILIÁRIO SOLTO.
# ⚠ a "boiserie" da suíte está em ACABAMENTO DE PAREDE — pintor/gesseiro.
#   Se for MDF, muda o escopo do ambiente. PENDÊNCIA com a Dubal.
# ════════════════════════════════════════════════════════════════════════════
K = 'EST4 · Estante divisória ripada'; mov(K, '06 Suíte master', NOG)
# ≈ 155 de extensão × 262 de altura, ripada, com PRATELEIRAS DE VIDRO DE 1 cm.
a(K, 15, 'Montante estrutural',     262, 30, 4, 1)
a(K, 15, 'Base e tampo',            151, 30, 2, 1)
a(K,  6, 'Fundo do ripado',         155, 262, 1, 0)
ripado(K, 155, 262)
a(K, 18, 'Rodapé',                  155, 10, 1, 1)
ter(K, 4*(1.00*0.25)*VIDRO_10)      # 4 prateleiras de vidro temperado 10 mm


# ════════════════════════════════════════════════════════════════════════════
# 07 · ESCRITÓRIO / HÓSPEDES — folhas 11 e 12 · 19,66 m² · PD 260
#   MDF Hibisco linha Essencial + Carvalho Brun linha Thera
#   E1 544 · E2 472 · E3 544 · E4 320,5
# ════════════════════════════════════════════════════════════════════════════
HIB, BRU = 'Hibisco Essencial', 'Carvalho Brun Thera'

K = 'Item 20 · Painéis com nichos'; mov(K, '07 Escritório', HIB)
# E3: 460 de extensão (85 de coluna | 375 de painel com moldura) × 260 ·
# E4: retorno de 50 × 212 · DET.04 rodateto de painel · DET.05 friso de 10.
a(K, 18, 'Painel central',          229, 216, 1, 4, BRU)
a(K, 18, 'Moldura do painel',       229, 5, 2, 4, BRU)
a(K, 18, 'Moldura do painel',       216, 5, 2, 4, BRU)
for larg in (85, 88):               # as duas colunas de nichos
    a(K, 15, 'Coluna · lateral',    260, 30, 2, 1)
    a(K, 15, 'Coluna · prateleira', larg-3, 30, 5, 1)
    a(K,  6, 'Coluna · fundo',      larg, 260, 1, 0)
a(K, 18, 'Retorno E4 · painel',      50, 212, 1, 4)
a(K, 18, 'Rodateto de painel',      510, 4, 1, 2)
a(K, 18, 'Friso de painel',         510, 10, 1, 2)

K = 'Item 21 · Painel da escrivaninha'; mov(K, '07 Escritório', BRU)
# E1: 380 de extensão × 260 — três colunas de 124,5 | 125 | 124,5 em faixas de
# 41,5, escrivaninha central de 248 com tampo a 75 e 4 gavetas de 66 ·
# E4: retorno de 40 × 240 · DET.01 frente de gaveta de 60 × 18 com CAVA.
a(K,  6, 'Fundo do painel',         380, 197, 1, 0)
a(K, 15, 'Montante do painel',      197, 25, 4, 1)
a(K, 15, 'Divisória horizontal',  124.5, 25, 12, 1)
a(K, 18, 'Testeira dos nichos',   124.5, 4, 12, 2)
a(K, 18, 'Tampo da escrivaninha',   248, 63, 1, 4)
a(K, 15, 'Apoio do tampo',           63, 10, 2, 1)
a(K, 18, 'Retorno E4 · painel',      40, 240, 1, 4)
gaveta(K, 4, 66, 55, alt=15, h_frente=18)
f(K, cava=4)                        # DET.01 — a cava é usinada na frente

K = 'Item 22 · Troca de portas do armário'; mov(K, '07 Escritório', BRU)
# ⭐⭐ [Jonathan 11/12/2026] "no escritório o armário da elevação 2 vamos apenas
#   fazer as trocas de portas e dobradiças." O CORPO FICA: laterais, fundo,
#   prateleiras, maleiros, base, tampo, rodapé e rodateto saem do escopo.
#
# A elevação 2 (472 de frente) mostra as folhas em DUAS ALTURAS, 167,5 em cima
# e 83 embaixo — não folhas inteiriças de 250:
#     202   = 4 módulos de 50  →  4 × 167,5 + 4 × 83  =  8 folhas
#      64,5 = A PORTA DO BANHEIRO integrada (212 de altura)
#     205,5 = 3 módulos de 47  →  3 × 167,5 + 3 × 83  =  6 folhas
#             + coluna de 62 em 6 divisões de 43/45   =  6 folhas
#   E1: retorno de 61,5 — 1 folha de 129 e 2 de 41,5  =  3 folhas
#                                            TOTAL    = 23 folhas + a do banho
a(K, 18, 'Porta superior',           50, 167.5, 4, 4)
a(K, 18, 'Porta inferior',           50, 83,    4, 4)
a(K, 18, 'Porta superior',           47, 167.5, 3, 4)
a(K, 18, 'Porta inferior',           47, 83,    3, 4)
a(K, 18, 'Porta da coluna lateral',  62, 43,    6, 4)
a(K, 18, 'Retorno E1 · porta',     61.5, 129,   1, 4)
a(K, 18, 'Retorno E1 · porta',     61.5, 41.5,  2, 4)
# ⭐ a porta do banheiro integrada: folha mais alta, dobradiça reforçada e
#   alinhamento de veio com as portas vizinhas. Não é "mais uma porta".
a(K, 18, 'PORTA DE BANHEIRO integrada', 64.5, 212, 1, 4)
f(K, dobr=58, puxador=24)
ter(K, 2*180.0)        # ★ medição e ajuste de folga em corpo existente
# ⚠ Furação nova em corpo antigo: o gabarito da dobradiça velha quase nunca
#   coincide. Está no ★ da medição, mas se o corpo estiver fora de esquadro a
#   regulagem é maior do que o orçado. CONFERIR NO LOCAL.


# ════════════════════════════════════════════════════════════════════════════
# 08 · BANHO SEMI SUÍTE — folha 13 · 3,81 m² · PD 236
#   MDF Wengue Valencia Berneck
# ════════════════════════════════════════════════════════════════════════════
WEN = 'Wengue Valencia'

K = 'Item 03 · Armário sob a bancada'; mov(K, '08 Banho semi suíte', WEN)
# E1: 118 de marcenaria (bancada de 120) · E2: 59 (bancada de 60), 2 prateleiras.
for larg, nmod in ((118, 3), (59, 2)):
    a(K, 15, 'Lateral e divisória',  58, 45, nmod, 1)
    a(K, 15, 'Base',              larg-4, 45, 1, 1)
    a(K, 15, 'Travessa superior', larg-4, 10, 1, 1)
    a(K,  6, 'Fundo',               larg, 58, 1, 0)
    a(K, 18, 'Sóculo',              larg, 10, 1, 1)
a(K, 18, 'Porta de abrir',         56.5, 58, 2, 4)
a(K, 18, 'Porta de abrir',           55, 58, 1, 4)
a(K, 15, 'Prateleira interna',     54.7, 43, 2, 1)
f(K, dobr=6, puxador=3)

K = 'Item 04 · Espelheira'; mov(K, '08 Banho semi suíte', WEN)
# E1: 118 × 80 × 15. Portas em espelho prata, perfil de alumínio BRONZE,
# puxador de trespasse. Prever passagem elétrica para as luminárias.
a(K, 15, 'Lateral e divisória',      80, 15, 3, 1)
a(K, 15, 'Base e tampo',            114, 15, 2, 1)
a(K,  6, 'Fundo',                   118, 80, 1, 0)
a(K, 15, 'Prateleira interna',       56, 14, 2, 1)
porta_espelho(K, 57, 80, 2)
f(K, dobr=4)


# ════════════════════════════════════════════════════════════════════════════
# 09 · QUARTO GABRIEL (S. Suíte 02) — folhas 14 e 15 · 11,46 m² · PD 260
#   MDF Duratex Off White Suave (item 24) + Noce Amêndoa (item 25)
# ════════════════════════════════════════════════════════════════════════════
OFW, NOC = 'Off White Suave', 'Noce Amêndoa'

K = 'Item 24 · Armário em L'; mov(K, '09 Quarto Gabriel', OFW)
# E2: 302 de frente — 1 coluna de 6 NICHOS ABERTOS de 36,5 × 42 + 2 PORTAS DE
# ABRIR de 80,5 × 166 + 8 GAVETAS (2 colunas × 4, 21 de altura) ·
# E1: retorno de 65 com 4 gavetas e porta de 164 · profundidade 60 ·
# DET.04 rodateto H=5 recuo 2 · DET.05 rodapé H=5 recuo 2.
a(K, 15, 'Lateral e divisória',     249, 60, 4, 1)
a(K, 15, 'Base e tampo',            298, 60, 2, 1)
a(K,  6, 'Fundo',                   302, 249, 1, 0)
a(K, 18, 'Rodapé',                  302, 5, 1, 1)
a(K, 18, 'Rodateto',                302, 5, 1, 2)
a(K, 18, 'Nicho · divisória',      36.5, 60, 5, 1)
a(K, 18, 'Nicho · testeira',       36.5, 4, 6, 2)
a(K, 18, 'Porta de abrir',         80.5, 166, 2, 4)
a(K, 15, 'Prateleira interna',     78.7, 58, 4, 1)
gaveta(K, 8, 80.5, 60, alt=16, h_frente=21)
# retorno da E1
a(K, 15, 'Retorno E1 · lateral',    249, 60, 2, 1)
a(K, 15, 'Retorno E1 · horizontal',  61, 60, 2, 1)
a(K, 18, 'Retorno E1 · porta',       65, 164, 1, 4)
gaveta(K, 4, 61, 60, alt=16, h_frente=21)
f(K, dobr=8, puxador=15, cabide=2)   # ⭐ puxador Zen Coin Kids cor menta

K = 'Item 25 · Escrivaninha, banco e painel da janela'; mov(K, '09 Quarto Gabriel', NOC)
# E4: 302 de frente — BANCO COM NICHO de 95 × 32 (60 de profundidade, SUPORTE
# METÁLICO na parede, encosto em marcenaria) + BANCADA DE ESCRIVANINHA de 190
# em 4 módulos de 46,5 + PAINEL SUPERIOR de 188 envolvendo a janela, com
# REBAIXO PARA PERFIL DE LED LINEAR EMBUTIDO · E3: nicho de 60 × 37 ·
# DET.08 friso de 1,5 de altura e 1 de recuo.
a(K, 18, 'Tampo da escrivaninha',   190, 60, 1, 4)
a(K, 15, 'Montante da escrivaninha', 72, 60, 5, 1)
a(K,  6, 'Fundo da escrivaninha',   190, 72, 1, 0)
a(K, 18, 'Assento do banco',         95, 60, 1, 4)
a(K, 18, 'Frente do nicho do banco', 95, 32, 1, 4)
a(K, 15, 'Caixa do banco',           58, 32, 2, 1)
a(K, 18, 'Encosto do banco',         95, 40, 1, 4)
a(K, 18, 'Painel superior da janela', 188, 60, 1, 4)
a(K, 15, 'Painel lateral da janela', 188, 30, 2, 1)
a(K, 18, 'Nicho E3 · frente',        60, 37, 1, 4)
a(K, 15, 'Nicho E3 · caixa',         37, 30, 2, 1)
a(K, 18, 'Friso 1,5 × 1',           302, 2, 3, 2)
a(K, 18, 'Rodateto da escrivaninha', 302, 3, 1, 2)
a(K, 18, 'Rodapé recuado',          302, 5, 1, 1)
led(K, 1.9)                          # perfil de LED linear no rebaixo
ter(K, 2*180.0)                      # ★ suporte metálico de fixação do banco


# ════════════════════════════════════════════════════════════════════════════
# 10 · QUARTO GUSTAVO (S. Suíte 01) — folhas 16 e 17 · 11,38 m² · PD 262
#   Item 26: Noce Amêndoa (estrutura) + Ocre Solar (fundo e nicho central)
#   Item 27: Off White Suave
# ⭐ DET.03: além do Zen Coin Kids Giallo há PUXADOR CAVA USINADO (4 × 4).
# ════════════════════════════════════════════════════════════════════════════
OCR = 'Ocre Solar'

K = 'Item 26 · Composição em U com nicho central'; mov(K, '10 Quarto Gustavo', NOC)
# E1: 222 de frente — armários superiores de portas de abrir, módulos laterais
# com prateleiras e nichos abertos, nicho central · E2: módulo estreito junto à
# porta · E4: coluna de 50 × 247 · profundidade 38/40.
a(K, 15, 'Lateral e divisória',     247, 38, 5, 1)
a(K, 15, 'Base, tampo e horizontal', 218, 38, 6, 1)
a(K,  6, 'Fundo dos nichos',        222, 247, 1, 0, OCR)
a(K,  6, 'Revestimento do nicho central', 80, 90, 3, 4, OCR)
a(K, 18, 'Porta superior de abrir',  54, 50, 4, 4)
a(K, 15, 'Prateleira',               54, 36, 8, 1)
a(K, 18, 'Testeira dos nichos',     222, 4, 3, 2)
a(K, 18, 'Bancada central',         130, 50, 1, 4)
# módulo da E2 (junto à porta) e coluna da E4
a(K, 15, 'Módulo E2 · lateral',     215, 38, 2, 1)
a(K, 15, 'Módulo E2 · horizontal',   50, 38, 4, 1)
a(K, 18, 'Módulo E2 · porta',        50, 50, 1, 4)
a(K,  6, 'Módulo E2 · fundo',        54, 215, 1, 0, OCR)
a(K, 15, 'Coluna E4 · lateral',     247, 38, 2, 1)
a(K, 15, 'Coluna E4 · horizontal',   50, 38, 4, 1)
a(K, 18, 'Coluna E4 · porta',        50, 50, 1, 4)
a(K,  6, 'Coluna E4 · fundo',        54, 247, 1, 0, OCR)
a(K, 18, 'Rodapé',                  322, 5, 1, 1)
f(K, dobr=12, puxador=6, cava=6)     # Zen Coin Kids Giallo + cava do DET.03

K = 'Item 27 · Armário de portas e gavetas'; mov(K, '10 Quarto Gustavo', OFW)
# E2: 210 de frente × 260 × 65 — 4 PORTAS DE ABRIR de 48,5 × 170 + 8 GAVETAS
# inferiores (2 colunas × 4, 20 de altura). Dobradiças com amortecedor ·
# DET.01 rodateto · DET.02 rodapé.
a(K, 15, 'Lateral e divisória',     249, 65, 4, 1)
a(K, 15, 'Base, tampo e maleiro',   206, 65, 2, 1)
a(K, 15, 'Maleiro',                  99, 65, 2, 1)
a(K,  6, 'Fundo',                   210, 249, 1, 0)
a(K, 18, 'Rodapé',                  210, 5, 1, 1)
a(K, 18, 'Rodateto',                210, 6, 1, 2)
a(K, 18, 'Porta de abrir',         48.5, 170, 4, 4)
a(K, 15, 'Prateleira interna',     46.7, 63, 4, 1)
gaveta(K, 8, 99, 65, alt=16, h_frente=20)
f(K, dobr=8, puxador=12, cabide=2)


# ════════════════════════════════════════════════════════════════════════════
# 11 · ESTAR ÍNTIMO — folhas 18 e 19 · 16,62 m² · PD 263
#   Estrutura em MDF Berneck Nude Vel · fundo dos nichos em Nogueira Caiena
# ⚠⚠ TELA TIPO PALHA em 8 portas — não está na Base de Custos.
# ════════════════════════════════════════════════════════════════════════════
NUV = 'Berneck Nude Vel'

K = 'Item 28 · Estante com portas de palha'; mov(K, '11 Estar íntimo', NUV)
# 298 × 260 × 40 — 3 módulos de 86 entre montantes de 10 (DET.01: 3+4+3),
# 6 níveis de prateleiras (24/29/29/22/29/29/35 = 198 de altura útil),
# base com 6 PORTAS DE ABRIR de 43 × 60 com TELA TIPO PALHA (DET.02:
# moldura de 5, vão interno 32,5 × 49) · rodapé de 8 recuado (DET.03).
caixao(K, 298, 260, 40, 4)
a(K, 15, 'Prateleira',               86, 38, 18, 1)
a(K,  6, 'Fundo dos nichos',        298, 260, 1, 0, NOG)
a(K, 18, 'Rodapé',                  298, 8, 1, 1)
a(K, 18, 'Porta · moldura vertical', 60, 5, 12, 4)
a(K, 18, 'Porta · moldura horizontal', 33, 5, 12, 4)
a(K, 15, 'Base · divisória',         60, 38, 3, 1)
ter(K, 6*PALHA_PT)
f(K, dobr=12, puxador=6)

K = 'Item 29 · Estante com vão de TV'; mov(K, '11 Estar íntimo', NUV)
# 185 × 260 × 40 — 2 módulos de 77,5 entre montantes de 10, VÃO CENTRAL DE TV
# de ≈155 × 87 com SUPORTE ESTRUTURAL POSTERIOR, 2 portas inferiores de
# 77,5 × 60 com tela palha, FIXAÇÕES OCULTAS.
caixao(K, 185, 260, 40, 3)
a(K, 15, 'Prateleira',             77.5, 38, 8, 1)
a(K,  6, 'Fundo dos nichos',        185, 260, 1, 0, NOG)
a(K, 18, 'Rodapé',                  185, 8, 1, 1)
a(K, 18, 'Moldura do vão da TV',    155, 5, 2, 4)
a(K, 18, 'Moldura do vão da TV',     87, 5, 2, 4)
a(K, 18, 'Porta · moldura vertical', 60, 5, 4, 4)
a(K, 18, 'Porta · moldura horizontal', 67.5, 5, 4, 4)
ter(K, 2*PALHA_PT + SUP_TV)
f(K, dobr=4, puxador=2)


# ════════════════════════════════════════════════════════════════════════════
# 12 · SALA ESTAR / JANTAR — folhas 20 e 21 · 49,22 m² · PD 263
# ⛔⛔ O MDF DO ITEM 30 ESTÁ "A DEFINIR" NA LEGENDA DA PRANCHA.
#     Entra aqui ao preço do Melamínico Fosco. É PISO, não preço fechado.
# ════════════════════════════════════════════════════════════════════════════
ADF = 'A DEFINIR (compatível com o existente)'

# ⭐⭐ [Jonathan 11/12/2026] "sala de estar/jantar vamos considerar apenas a
#   porta com painel entre estar intimo e sala de jantar."
#   SAEM DO ESCOPO o item 30 (estante de 365,5 com espelho) e o item 31
#   (complementação da marcenaria existente). Com eles saem, de quebra, as
#   duas piores pendências do projeto: o "MDF A DEFINIR" e a continuidade de
#   veio com a madeira antiga.
#
# O que fica está desenhado na ELEVAÇÃO 2 DO ESTAR ÍNTIMO (folha 19), não na
# prancha da sala: conjunto de 135 de largura × 260 de altura —
#     folha de correr de 100 × 210 (a seta da elevação marca o correr)
#     painel lateral fixo de 35 × 210
#     bandeira superior de 135 × 50
# ⚠ ESTA PORTA NÃO TEM NÚMERO DE ITEM na legenda de nenhuma das duas pranchas.
#   O acabamento precisa ser confirmado com a Dubal.
# ⭐⭐ [Jonathan 11/12] "preciso que o painel com a porta entre sala de jantar e
#   tv esteja com os valores separados". São duas peças com naturezas
#   diferentes: a FOLHA é esquadria (leva trilho, puxador e regulagem) e o
#   PAINEL é marcenaria de parede. Separadas, dá para tirar uma sem a outra.
K = 'Porta de correr · estar íntimo × sala de jantar'
mov(K, '12 Sala estar/jantar', ADF)
a(K, 18, 'Folha de correr',         100, 210, 1, 4)
a(K, 18, 'Testeira do trilho',      135, 12,  1, 4)
f(K, puxador=1)
ter(K, 420.0)                   # ★ kit de correr embutido para folha de MDF

K = 'Painel da porta · estar íntimo × sala de jantar'
mov(K, '12 Sala estar/jantar', ADF)
a(K, 18, 'Painel lateral fixo',      35, 210, 1, 4)
a(K, 18, 'Bandeira superior',       135, 50,  1, 4)
a(K, 15, 'Montante de acabamento',  260, 12,  2, 1)


# ════════════════════════════════════════════════════════════════════════════
# 13 · CIRCULAÇÃO — folha 22 · 6,36 m² · PD 276 (laje)
# ⭐ NÃO SÃO ARMÁRIOS NOVOS: é TROCA DAS PORTAS de dois armários existentes.
#   O corpo, as prateleiras e as ferragens internas ficam.
# ⚠ A folha 22 NÃO TEM COTA DE MARCENARIA. As frentes abaixo foram medidas na
#   escala 1:25 da planta. A própria prancha manda CONFERIR MEDIDAS NO LOCAL.
# ⚠ Item 33: a prancha pergunta, em vermelho, SE É DE CORRER OU DE ABRIR.
#   Orçado aqui como DE ABRIR. Se for de correr, o preço muda.
# ════════════════════════════════════════════════════════════════════════════
SIM = 'Similar ao existente (a confirmar)'

K = 'Item 32 · Novas portas do armário maior'; mov(K, '13 Circulação', SIM)
# ≈ 250 de frente × ≈ 230 de altura — 5 portas de giro de ≈ 50 × 230.
a(K, 18, 'Porta de giro',            50, 230, 5, 4)
f(K, dobr=15, puxador=5)
ter(K, 180.0)                   # ★ visita de medição e ajuste em corpo existente

K = 'Item 33 · Novas portas do segundo armário'; mov(K, '13 Circulação', SIM)
# ≈ 195 de frente × ≈ 230 de altura — 4 portas de ≈ 48 × 230.
a(K, 18, 'Porta de giro',            48, 230, 4, 4)
f(K, dobr=12, puxador=4)
ter(K, 180.0)                   # ★ visita de medição e ajuste em corpo existente


# ════════════════════════════════════════════════════════════════════════════
# CUSTO
# ════════════════════════════════════════════════════════════════════════════
# ⭐⭐ [Jonathan 11/12/2026] ESCOPO REDUZIDO — "considere apenas esses itens:
#   lavabo, sala de estar e jantar, estar íntimo, circulação, suíte master,
#   escritório, quarto Gabriel e quarto Gustavo".
#   ⛔ O LAVABO NÃO EXISTE nas 22 pranchas: a planta-chave traz Hóspede, as
#     duas semissuítes, a suíte master, o estar íntimo, a sala, a cozinha e o
#     serviço. Os dois banhos com marcenaria são o Master e o Semi Suíte.
#     Confirmado com o Jonathan em 11/12: "de fato nao existe o lavabo".
#   ⭐ O LEVANTAMENTO DOS CINCO AMBIENTES QUE SAÍRAM CONTINUA AQUI, inteiro.
#     Devolver qualquer um deles é acrescentar uma linha nesta lista — não é
#     refazer levantamento.
ESCOPO = ['06 Suíte master', '07 Escritório', '09 Quarto Gabriel',
          '10 Quarto Gustavo', '11 Estar íntimo', '12 Sala estar/jantar',
          '13 Circulação']
FORA   = ['01 Cozinha', '02 Área de serviço', '04 Banho master',
          '05 Closet suíte', '08 Banho semi suíte']

MOVEIS = [k for k in PCS if AMB[k] in ESCOPO]
AMBS   = sorted(set(AMB[k] for k in MOVEIS))


def custos(cen, fator_textura=0.0):
    """cen = 'blum' ou 'haf'. `fator_textura` encarece a chapa dos padrões
    texturizados (0,10 = 10% acima do Fosco), para a sensibilidade.

    ⭐ A CHAPA É CONTADA INTEIRA, POR COR E POR ESPESSURA. Não se compra meia
      chapa de Ocre Solar. Com onze padrões no mesmo apartamento, é aqui que
      a sobra morta aparece em vez de sumir numa média de aproveitamento.
    """
    area_ce = {}                               # (cor, esp) -> m²
    a_mov   = {k: {} for k in MOVEIS}
    fita    = dict.fromkeys(MOVEIS, 0.0)
    npc     = dict.fromkeys(MOVEIS, 0)
    for k in MOVEIS:
        for esp, d, c, l, q, fc, cor in PCS[k]:
            m2  = c/100*l/100*q
            key = (cor, esp)
            area_ce[key]  = area_ce.get(key, 0.0) + m2
            a_mov[k][key] = a_mov[k].get(key, 0.0) + m2
            npc[k] += q
            if   fc == 1: fita[k] += c/100*q
            elif fc == 2: fita[k] += 2*c/100*q
            elif fc == 4: fita[k] += 2*(c+l)/100*q

    chapas   = {ce: math.ceil(m2/(CH_M2*APROV)) for ce, m2 in area_ce.items()}
    preco_ce = {ce: (PRECO_BTX[ce[1]] if ce[0] == BTX else
                     PRECO[ce[1]]*(1 + (fator_textura if ce[0] in TEXTURIZADA else 0.0)))
                for ce in area_ce}
    custo_ce = {ce: n*preco_ce[ce] for ce, n in chapas.items()}

    ch, corte, fer, cdi = {}, {}, {}, {}
    for k in MOVEIS:
        ch[k]    = sum(custo_ce[ce]*m2/area_ce[ce] for ce, m2 in a_mov[k].items())
        n_ch     = sum(a_mov[k].values())/(CH_M2*APROV)
        corte[k] = n_ch*CORTE_CH + npc[k]*CORTE_PC
        fer[k]   = (sum(FERR[k][x]*FER[x][cen] for x in FER)
                  + sum(FERR[k][x]*FER_FIXA[x] for x in FER_FIXA))
        material = (ch[k] + fita[k]*FITA_M + corte[k])*(1 + CONS)
        cdi[k]   = (material + fer[k] + TER[k] + LED[k]*LED_M)*(1 + M.EMBALAGEM)
    return dict(area_ce=area_ce, chapas=chapas, custo_ce=custo_ce, ch=ch,
                fita=fita, corte=corte, fer=fer, cdi=cdi, npc=npc,
                at=sum(area_ce.values()), CD=sum(cdi.values()))


# ⭐ [Jonathan 10/12/2026] RT de 10%, sem comissão de vendedor.
#     sem RT e sem vendedor ... 84,88%
#     RT de 10%, sem vendedor . 76,09%   ← o que vale aqui
#
# ⭐⭐ REVISÃO 02 — "coloque a hafele, com 35%".
#   Com MC alvo de 35% sobram 41,09 pontos para o custo: preço = 2,43 × custo.
#   (com 40% eram 36,09 pontos e 2,77 × custo)
# ⚠ 35% É O PISO DA CASA — `motor_mc.MC_PISO`. A faixa ideal é 35 a 40%.
#   Entregar no piso significa que NÃO HÁ FOLGA PARA DESCONTO: cada ponto
#   abaixo daqui sai do resultado do projeto, não da gordura.
RT_ON, VEND_ON = 0.10, False
BASE     = M.base(parcelas=0, rt=RT_ON, vendedor=VEND_ON)
MC_ALVO  = 0.35
CENARIO  = 'haf'                 # o cenário fechado com o cliente
MC_ANT   = 0.40                  # a MC da revisão 01, para a leitura do delta

# ⭐ Cenário e MC pela linha de comando, para não editar constante a cada
#   pergunta — mesmo padrão do `--ancora` da proposta da Sophia:
#       python3 itens.py                        → o fechado: Häfele, MC 35%
#       python3 itens.py --cenario blum --mc 40 → Blum, MC 40%
#   O PADRÃO NÃO MUDA. Trocar o fechado é mexer nas duas linhas acima.
if '--mc' in sys.argv:
    MC_ALVO = float(sys.argv[sys.argv.index('--mc')+1].replace(',', '.'))/100
if '--cenario' in sys.argv:
    CENARIO = sys.argv[sys.argv.index('--cenario')+1].lower()[:4]
    CENARIO = 'blum' if CENARIO.startswith('b') else 'haf'
FECHADO  = (CENARIO, MC_ALVO) == ('haf', 0.35)
NOME_CEN = 'BLUM' if CENARIO == 'blum' else 'HÄFELE'
C_HAF, C_BLUM = custos('haf'), custos('blum')

# ⭐ [Jonathan 11/12] "acrescente mais 4 mil no painel da porta" — acréscimo
#   de preço no MÓVEL, não no ambiente. Mesma natureza dos de cima: entra
#   inteiro na margem, porque não há custo novo atrás dele.
AJUSTE_ITEM = {'Painel da porta · estar íntimo × sala de jantar': 4000.0}

preco = lambda custo: round(custo/(BASE - MC_ALVO)/10)*10
PV_HAF  = {k: preco(C_HAF ['cdi'][k]) + AJUSTE_ITEM.get(k, 0.0) for k in MOVEIS}
PV_BLUM = {k: preco(C_BLUM['cdi'][k]) + AJUSTE_ITEM.get(k, 0.0) for k in MOVEIS}

# ⭐⭐ [Jonathan 11/12/2026] "banho semi suite, acrescente mais 2 mil — suite
#   master acrescente 4 mil."
#   É acréscimo de PREÇO sobre o ambiente, não de custo: entra inteiro na
#   margem. O relatório abre a MC de cada um antes e depois, porque uma
#   reserva que vira margem e uma reserva que vai pagar escopo ainda não
#   levantado são coisas diferentes — e só o Jonathan sabe qual é.
#   ⚠ Na suíte master há a boiserie em aberto (pintor ou marcenaria?). Se os
#     4 mil são para ela, NÃO são margem: são custo que ainda não foi medido.
AJUSTE = {'08 Banho semi suíte': 2000.0,
          '06 Suíte master':     4000.0}


T_HAF  = sum(PV_HAF.values())  + sum(AJUSTE.values())
T_BLUM = sum(PV_BLUM.values()) + sum(AJUSTE.values())


def por_ambiente(PV):
    d = dict.fromkeys(AMBS, 0.0)
    for k in MOVEIS: d[AMB[k]] += PV[k]
    for amb, v in AJUSTE.items(): d[amb] = d.get(amb, 0.0) + v
    return d


if __name__ == '__main__':
    W = 108
    print('═'*W)
    print('[656] APARTAMENTO CEARÁ · BRUNO E ANA LÚCIA — LEVANTAMENTO PEÇA A PEÇA')
    print('Dubal Arquitetura e Design · rev. R04 · 22 pranchas A2 · 13 ambientes')
    print(f'base de encargos {BASE*100:.2f}% · RT de {RT_ON*100:.0f}% · '
          f'SEM comissão de vendedor')
    print(f'⭐ {"CENÁRIO FECHADO" if FECHADO else "SIMULAÇÃO"}: {NOME_CEN} · '
          f'MC alvo {MC_ALVO:.0%}'
          + (f' (= o PISO da casa; a faixa ideal é {M.MC_IDEAL[0]:.0%} a '
             f'{M.MC_IDEAL[1]:.0%})' if MC_ALVO <= M.MC_PISO else
             f' (faixa ideal da casa: {M.MC_IDEAL[0]:.0%} a {M.MC_IDEAL[1]:.0%})'))
    if not FECHADO:
        print('   ⚠ O fechado com o cliente segue HÄFELE a 35%. Isto é uma '
              'simulação pedida.')
    print('═'*W)

    # ── 1. chapas por cor ───────────────────────────────────────────────────
    print('\n■ CHAPA POR COR E ESPESSURA — chapa INTEIRA, como se compra\n')
    print(f'  {"padrão de MDF":<42}{"esp":>5}{"m² líq.":>10}{"chapas":>8}'
          f'{"m² pagos":>10}{"perda":>8}{"R$":>11}')
    print('  ' + '-'*(42+5+10+8+10+8+11))
    tot_ch, tot_rs, tot_m2 = 0, 0.0, 0.0
    for ce in sorted(C_HAF['area_ce'], key=lambda x: (-C_HAF['custo_ce'][x], x)):
        cor, esp = ce
        m2, n    = C_HAF['area_ce'][ce], C_HAF['chapas'][ce]
        pagos    = n*CH_M2
        tx       = f'{cor}{" ✦" if cor in TEXTURIZADA else ""}'
        print(f'  {tx[:42]:<42}{esp:>4}mm{m2:>10.2f}{n:>8}{pagos:>10.2f}'
              f'{1-m2/pagos:>7.0%}{br(C_HAF["custo_ce"][ce]):>11}')
        tot_ch += n; tot_rs += C_HAF['custo_ce'][ce]; tot_m2 += m2
    print('  ' + '-'*(42+5+10+8+10+8+11))
    print(f'  {"TOTAL":<47}{tot_m2:>10.2f}{tot_ch:>8}{tot_ch*CH_M2:>10.2f}'
          f'{1-tot_m2/(tot_ch*CH_M2):>7.0%}{br(tot_rs):>11}')
    print(f'\n  ⚠ Perda real de {1-tot_m2/(tot_ch*CH_M2):.0%} contra os 20% do '
          f'aproveitamento padrão da casa.')
    print(f'    São {tot_ch} chapas em {len(C_HAF["chapas"])} grupos de cor × espessura.')
    print(f'    ✦ = padrão TEXTURIZADO, sem preço na Base — entra ao piso do Fosco.')

    # ── 2. item a item ──────────────────────────────────────────────────────
    print(f'\n■ ITEM A ITEM — custo direto e preço\n')
    print(f'  {"item":<48}{"chapa":>9}{"ferr.haf":>10}{"ferr.blum":>10}'
          f'{"CD haf":>9}{"CD blum":>9}{"PV haf":>10}{"PV blum":>10}')
    print('  ' + '-'*(48+9+10+10+9+9+10+10))
    amb_ant = None
    for k in MOVEIS:
        if AMB[k] != amb_ant:
            amb_ant = AMB[k]
            print(f'  \033[1m{amb_ant}\033[0m')
        print(f'    {k[:46]:<46}{br(C_HAF["ch"][k]):>9}'
              f'{br(C_HAF["fer"][k]):>10}{br(C_BLUM["fer"][k]):>10}'
              f'{br(C_HAF["cdi"][k]):>9}{br(C_BLUM["cdi"][k]):>9}'
              f'{br(PV_HAF[k]):>10}{br(PV_BLUM[k]):>10}')
    print('  ' + '-'*(48+9+10+10+9+9+10+10))
    for amb, v in AJUSTE.items():
        print(f'  \033[1m{amb}\033[0m')
        print(f'    {"★ acréscimo de preço pedido pelo Jonathan":<46}'
              f'{"—":>9}{"—":>10}{"—":>10}{"—":>9}{"—":>9}'
              f'{br(v):>10}{br(v):>10}')
    print(f'  {"TOTAL":<48}{br(sum(C_HAF["ch"].values())):>9}'
          f'{br(sum(C_HAF["fer"].values())):>10}{br(sum(C_BLUM["fer"].values())):>10}'
          f'{br(C_HAF["CD"]):>9}{br(C_BLUM["CD"]):>9}'
          f'{br(T_HAF):>10}{br(T_BLUM):>10}')

    # ── 3. por ambiente ─────────────────────────────────────────────────────
    AH, AB = por_ambiente(PV_HAF), por_ambiente(PV_BLUM)
    print(f'\n■ POR AMBIENTE\n')
    print(f'  {"ambiente":<34}{"HÄFELE":>14}{"BLUM":>14}{"Δ":>12}{"Δ %":>8}'
          f'{"% do total":>12}')
    print('  ' + '-'*(34+14+14+12+8+12))
    for amb in AMBS:
        print(f'  {amb:<34}{br(AH[amb]):>14}{br(AB[amb]):>14}'
              f'{br(AB[amb]-AH[amb]):>12}{AB[amb]/AH[amb]-1:>8.0%}'
              f'{AB[amb]/T_BLUM:>12.0%}')
    print('  ' + '-'*(34+14+14+12+8+12))
    print(f'  {"TOTAL":<34}{br(T_HAF):>14}{br(T_BLUM):>14}'
          f'{br(T_BLUM-T_HAF):>12}{T_BLUM/T_HAF-1:>8.0%}{1:>12.0%}')

    # ── 4. de onde vem a diferença ──────────────────────────────────────────
    d_fer = sum(C_BLUM['fer'].values()) - sum(C_HAF['fer'].values())
    d_cd  = C_BLUM['CD'] - C_HAF['CD']
    print(f'\n■ DE ONDE VEM A DIFERENÇA ENTRE OS DOIS CENÁRIOS\n')
    print(f'  ferragem a mais, em custo .............. R$ {br(d_fer):>9}')
    print(f'  consumível, embalagem e erro sobre ela . R$ {br(d_cd-d_fer):>9}')
    print(f'  custo direto a mais .................... R$ {br(d_cd):>9}')
    print(f'  margem e encargos sobre o custo a mais . R$ {br(T_BLUM-T_HAF-d_cd):>9}')
    print(f'  {"-"*52}')
    print(f'  diferença de PREÇO ..................... R$ {br(T_BLUM-T_HAF):>9}'
          f'   ({T_BLUM/T_HAF-1:.0%})')
    print(f'\n  ⭐ Com a MC alvo igual nos dois cenários, {d_cd/(T_BLUM-T_HAF):.0%} da '
          f'diferença é ferragem\n     de verdade. O resto é a cascata correndo '
          f'sobre ela — e é honesto dizer isso.')

    # ── 5. sensibilidade do texturizado ─────────────────────────────────────
    print(f'\n■ SENSIBILIDADE — e se o MDF texturizado custar acima do Fosco?\n')
    print(f'  {"texturizado acima do Fosco":<34}{"HÄFELE":>14}{"BLUM":>14}{"Δ s/ piso":>14}')
    print('  ' + '-'*(34+14+14+14))
    for ft in (0.0, 0.10, 0.20, 0.30):
        ch_, cb_ = custos('haf', ft), custos('blum', ft)
        th = sum(preco(ch_['cdi'][k]) for k in MOVEIS)
        tb = sum(preco(cb_['cdi'][k]) for k in MOVEIS)
        tag = '0% (adotado — PISO)' if ft == 0 else f'{ft:.0%}'
        print(f'  {tag:<34}{br(th):>14}{br(tb):>14}{br(tb-T_BLUM):>14}')
    print(f'\n  ⚠ Seis dos onze padrões são de linha texturizada (Essencial,')
    print(f'    Velluto, Thera, Nude Vel). A Base de Custos não tem preço para')
    print(f'    nenhuma delas. Os números acima são PISO, não teto.')

    # ── 6. ressalvas ────────────────────────────────────────────────────────
    print(f'\n■ O QUE PRECISA VOLTAR PARA A DUBAL ANTES DE FECHAR\n')
    for i, t in enumerate((
        'A PORTA COM PAINEL não tem número de item na legenda de nenhuma das '
        'duas\n     pranchas — está só desenhada na E2 do Estar Íntimo. '
        'Acabamento a confirmar.',
        'Itens 32, 33 e 22 · TRÊS TROCAS DE PORTA EM CORPO EXISTENTE. A folha 22 '
        'não\n     tem cota, e furação nova em corpo antigo raramente aproveita '
        'o gabarito\n     da dobradiça velha. MEDIÇÃO NO LOCAL ANTES DE FECHAR.',
        'Item 33 · de correr ou de abrir? A prancha pergunta, em vermelho.',
        'Suíte master · a "boiserie" é do pintor ou é marcenaria em MDF? '
        'Se os\n     R$ 4.000 acrescentados forem para ela, são CUSTO, não margem.',
        'Estar íntimo · a tela tipo palha de 8 portas precisa de cotação.',
        'Closet · a prancha crava corrediça oculta Blum; no cenário Häfele vira\n'
        '     Matrix Box. Substituição declarada, não silenciosa.',
        'Frete e montagem não estão no preço.'), 1):
        print(f'  {i}. {t}')

    # ── 7. estrelas ─────────────────────────────────────────────────────────
    print(f'\n■ ★ PREÇOS ARBITRADOS — não vieram da Base de Custos\n')
    for t, v in (('porta com moldura usinada + tela tipo palha aplicada', PALHA_PT),
                 ('prateleira em vidro temperado 10 mm lapidado (m²)',    VIDRO_10),
                 ('perfil de alumínio slim bronze/natural (m)',           PERFIL_M),
                 ('reforço metálico de apoio da TV na estante',           SUP_TV),
                 ('suporte metálico de fixação do banco do Gabriel (un)', 180.0),
                 ('kit de correr embutido para folha de MDF',             420.0),
                 ('visita de medição em corpo existente (circulação)',    180.0),
                 ('visita de compatibilização de padrão (item 31)',       350.0),
                 ('puxador Zen (Beetle / Coin Kids / Sorento / Smart)',    90.0)):
        print(f'  ★ {t:<58} R$ {br(v):>7}')

    # ── 8. aferição ─────────────────────────────────────────────────────────
    AREA_M2 = 179.19      # soma dos 12 ambientes com escopo (sem o q. de serviço)
    print(f'\n■ AFERIÇÃO — as duas réguas de bolso do setor\n')
    print(f'  {"régua":<40}{"HÄFELE":>14}{"BLUM":>14}{"faixa usual":>21}')
    print('  ' + '-'*(40+14+14+21))
    print(f'  {"preço por chapa de MDF":<40}{br(T_HAF/tot_ch):>14}'
          f'{br(T_BLUM/tot_ch):>14}{"2.000 a 3.000":>21}')
    print(f'  {"preço por m² de ambiente atendido":<40}{br(T_HAF/AREA_M2):>14}'
          f'{br(T_BLUM/AREA_M2):>14}{"1.500 a 3.000":>21}')
    print(f'  {"MC conferida sobre o preço fechado":<40}'
          f'{M.mc(T_HAF, C_HAF["CD"], 0, RT_ON, VEND_ON):>14.1%}'
          f'{M.mc(T_BLUM, C_BLUM["CD"], 0, RT_ON, VEND_ON):>14.1%}'
          f'{"35% piso · 40% alvo":>21}')
    TC, CDC = (T_BLUM, C_BLUM['CD']) if CENARIO == 'blum' else (T_HAF, C_HAF['CD'])
    if MC_ALVO <= M.MC_PISO:
        print(f'\n  ⚠ A {MC_ALVO:.0%} o projeto encosta no PISO das duas réguas, '
              f'não no meio:')
        print(f'    R$ {br(TC/tot_ch)} por chapa contra um piso de 2.000, e '
              f'R$ {br(TC/AREA_M2)} por m²')
        print(f'    contra um piso de 1.500. Não é preço caro — é preço de piso.')
    else:
        print(f'\n  As duas réguas caem dentro da faixa nos dois cenários. '
              f'O número grande vem\n  do tamanho do projeto, não de margem '
              f'fora de lugar.')

    # ── 9. a folga para desconto ────────────────────────────────────────────
    print(f'\n■ ATÉ ONDE DÁ PARA DESCONTAR — {NOME_CEN} · MC {MC_ALVO:.0%}\n')
    print(f'  {"preço de tabela":<30} R$ {br(TC):>9}   MC '
          f'{M.mc(TC, CDC, 0, RT_ON, VEND_ON):>5.1%}')
    for d in (0.03, 0.05, 0.07, 0.10):
        pd_  = TC*(1-d)
        mc_  = M.mc(pd_, CDC, 0, RT_ON, VEND_ON)
        print(f'  {"desconto de %.0f%%" % (d*100):<30} R$ {br(pd_):>9}   '
              f'MC {mc_:>5.1%}'
              f'{"   ⛔ abaixo do piso de 35%" if mc_ < M.MC_PISO else ""}')
    # preço que ainda entrega a MC de piso, sobre o CUSTO — o acréscimo de
    # preço não tem custo atrás, então ele inteiro é folga.
    folga = TC - CDC/(BASE - M.MC_PISO)
    print(f'\n  Folga até o piso de {M.MC_PISO:.0%}: '
          + (f'R$ {br(folga)} ({folga/TC:.1%} do preço) — '
             f'dá para fechar em R$ {br(TC-folga)}.' if folga >= 1 else
             '⛔ NENHUMA. O preço já ESTÁ no piso.'))

    # ── 10. as combinações apuradas ─────────────────────────────────────────
    print(f'\n■ AS QUATRO COMBINAÇÕES APURADAS — já com o acréscimo de '
          f'R$ {br(sum(AJUSTE.values()))}\n')
    print(f'  {"":<22}{"MC 35%":>14}{"MC 40%":>14}')
    print('  ' + '-'*(22+14+14))
    for nome, C in (('HÄFELE', C_HAF), ('BLUM', C_BLUM)):
        linha = [sum(round(C['cdi'][k]/(BASE - m)/10)*10 for k in MOVEIS)
                 + sum(AJUSTE.values()) for m in (0.35, 0.40)]
        marca = ['', '']
        for i, m in enumerate((0.35, 0.40)):
            if (nome == NOME_CEN) and abs(m - MC_ALVO) < 1e-9: marca[i] = ' ←'
        print(f'  {nome:<22}{br(linha[0]):>12}{marca[0]:<2}'
              f'{br(linha[1]):>12}{marca[1]:<2}')

    print(f'\n{"═"*W}')
    print(f'  ⭐ {NOME_CEN} · MC {MC_ALVO:.0%}  →  R$ {br(TC):>9}       '
          f'(o outro cenário: R$ {br(T_HAF if CENARIO == "blum" else T_BLUM)})')
    print(f'  {len(MOVEIS)} itens · {len(AMBS)} ambientes em escopo '
          f'({len(FORA)} fora, levantados e guardados) · {tot_ch} chapas · '
          f'{tot_m2:.0f} m² líquidos · {NOME_CEN} · MC {MC_ALVO:.0%}')
    print('═'*W)
