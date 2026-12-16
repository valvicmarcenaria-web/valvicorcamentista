# -*- coding: utf-8 -*-
"""LUCIENE E BRUNO — ESPAÇO DE CONVIVÊNCIA  [16/12/2026]

Fonte: Caderno Técnico "Luciene e Bruno · Espaço de Convivência", escritório
RENNAN REIS Arquitetura, Cenografia e Interiores · PROJETO EXECUTIVO ·
V.00 de 04/11/2026 · 30 páginas, das quais 5 pranchas A0:
    01/05  plantas técnicas · quadro de esquadrias · pintura e revestimento
    02/05  detalhes · elevação técnica elétrica
    03/05  elevações técnicas · detalhe de MARMORARIA
    04/05  elevações técnicas · detalhe de paginação
    05/05  PLANTA TÉCNICA · DETALHE DE MARCENARIA  ← a folha que manda aqui

⭐ A FOLHA 05/05 É O CONTRATO. Ela traz o quadro M01 a M11 — onze móveis,
   cotados, com material declarado peça a peça. Não há o que adivinhar de
   escopo: o que está no quadro é marcenaria, o que não está, não é.

   Área do pavimento: ± 80,33 m² · reforma de garagem/porão em espaço de
   convivência (cozinha, sala de jantar, sala, escritório, lavabo, depósito,
   espaço gourmet e área externa).

■ MATERIAL DECLARADO NA PRANCHA
    aparente  ·  MDF FREIJÓ PURO — DURATEX
    interno   ·  MDF BRANCO TX
    puxador   ·  áreas SECAS   — cava 45° usinada no próprio MDF, com fita
                                 de borda do mesmo padrão (DET. 1:1)
                 áreas MOLHADAS — puxador em cava METÁLICA de 45° (DET. 1:1)

⛔ O QUE NÃO É ESCOPO DA MARCENARIA — e está escrito na prancha como de
   outro ofício:
    · TODA a pedra: bancadas em Granito Preto São Gabriel escovado, bancada
      orgânica em Quartzito Mont Blanc, sóculos, soleiras, rodabancas e
      revestimento da escada em Granito Cinza Castelo  → regra 19 da casa
    · churrasqueira pré-moldada revestida em porcelanato Lagoon Villagres
    · cobogó cerâmico e muxarabi
    · esquadrias de alumínio linha Suprema/Gold com vidro temperado
      (as cinco portas de correr de alumínio e as cinco janelas)
    · pergolado de vidro incolor com estrutura de alumínio pintado
    · revestimentos, pintura, gesso, forro, impermeabilização
    · elétrica, hidráulica, caixa de gordura DN100 e o bombeamento de
      esgoto que a NOTA da folha 05/05 exige
    · mobiliário solto e decoração: mesas bistrô, banquetas, cadeiras,
      puffs, jardineiras, tapete, espelho orgânico
    · eletrodomésticos (cooktop 5 bocas, forno, geladeira 380L), cubas e
      metais

★ = preço arbitrado por mim, não veio da Base de Custos. Listado no fim.
"""
import importlib.util, math, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('motor_mc', P/'motor_mc.py')
M = importlib.util.module_from_spec(spec); sys.modules['motor_mc'] = M
spec.loader.exec_module(M)

br = lambda v: f'{v:,.0f}'.replace(',', '.')

# ── bases de custo ──────────────────────────────────────────────────────────
CH_M2, APROV = 2.75*1.85, 0.80
BTX = 'Branco TX'
FRJ = 'Freijó Puro Duratex'

# ⭐⭐ CHAPA DE GIRO × CHAPA COMPRADA PARA O PROJETO (regra fixada na Casa RM)
#   Branco TX está sempre em estoque: o projeto pequeno sai da sobra e paga-se
#   o m². O Freijó Puro é comprado para ESTE projeto: paga-se a chapa inteira.
GIRO = {BTX}
PRECO = {
    BTX: {6: 190.0, 15: 260.0, 18: 330.0},      # Base de Custos
    # ⚠ "Freijó Puro" da Duratex não está na Base pelo nome. O `chapas.md` o
    #   classifica como ESPECIAL/NOBRE, ao lado da lâmina natural — mas ele é
    #   melamínico de catálogo, não lâmina. Entra ao preço do Melamínico
    #   Fosco, que é o piso dessa família. CONFIRMAR NA COMPRA.
    FRJ: {6: 300.0, 15: 500.0, 18: 600.0},
}
FITA_M  = 3.0 + 2.5                 # fita cor + filetagem na máquina
FITA_BR = 2.0 + 2.5                 # fita branca + filetagem
CORTE_CH, CORTE_PC = 2.0, 2.5       # regra 10 da casa
CONS = 0.06                         # consumíveis

# ── ferragem (Base de Custos) ───────────────────────────────────────────────
#   O projeto NÃO especifica marca de ferragem em lugar nenhum. Rodo dois
#   cenários, como no [656] Ceará: um de linha e um Blum.
FER_HAF = {'dobr': 20.0,    # Dobradiça Häfele
           'corr': 70.0,    # Corrediça Oculta Hardt (com amortecimento)
           'pist': 30.0}    # Pistão COM amortecimento
FER_BLU = {'dobr': 50.0,    # Blum Clip Top Blumotion
           'corr': 400.0,   # Blum Movento
           'pist': 30.0}    # pistão segue o mesmo (Blum HK-xs seria 250)

SUP_OCULTO  = 30.0          # Base · suporte oculto de prateleira, de 40 em 40
CAVA45      = 50.0          # Base · cava usinada, por peça (áreas SECAS)
PERFIL_CAVA = 100.0/3.0     # Base · perfil cava RM213, barra de 3 m → R$/m
RODIZIO     = 30.0          # Base · rodízio, faixa 8 a 30 (adotado o topo)
RO82_TOP    = 400.0         # Base · deslizante RO82 Top com amortecimento
DESEMPENADOR = 60.0         # Base · padrão em TODA porta deslizante
METALON_BR  = 100.0         # Base · perfil de metalon, barra de 3 m

# ★ serralheria: a Base tem o PERFIL (R$ 100 a barra de 3 m) e o mínimo de
#   serviço (R$ 300), mas não o metro fabricado, pintado e instalado. Os dois
#   valores abaixo são meus, e a prancha pede tinta eletrostática PRETA.
METALON_LEVE = 120.0   # ★ tubo 20×20, estrutura de prateleira, por metro
METALON_MESA = 190.0   # ★ tubo 30×50, estrutura de mesa — mesma referência
                       #   adotada nas prateleiras de 3,60 m (15/12/2026)
# ★ conjunto de cremalheira (2 trilhos + 6 suportes) — item OPCIONAL, ver fim
CREMALHEIRA = 450.0

PCS, FERR, TER = {}, {}, {}
AMB = {}

def mov(nome, ambiente):
    PCS.setdefault(nome, []); TER.setdefault(nome, 0.0)
    FERR.setdefault(nome, {}); AMB[nome] = ambiente

# fc = como a peça recebe fita:
#   0 nenhuma · 1 só o comprimento · 2 os dois comprimentos
#   3 frente + duas laterais (prateleira e lateral aparente, costas na parede)
#   4 perímetro inteiro (porta e frente de gaveta)
def a(k, esp, desc, c, l, q=1, fc=2, cor=FRJ):
    PCS[k].append((esp, desc, c, l, q, fc, cor))

def f(k, **kw):
    for key, v in kw.items(): FERR[k][key] = FERR[k].get(key, 0) + v

def ter(k, v): TER[k] += v

# ⭐⭐ A PRATELEIRA DE 3 cm DA PRANCHA
#   M01, M02 (tampo), M04, M09 e M10 são cotadas com 3 cm de espessura.
#   Não existe melamínico de 30 mm: sai de DUAS CHAPAS DE 15 COLADAS, que
#   dão exatamente 30 mm e aguentam o vão. A alternativa seria 25 mm com
#   fita de 25 — mas o Melamínico Fosco não tem 25 na Base, então 15+15 é a
#   única construção que FECHA pela Base. CONFIRMAR COM O ARQUITETO.
def prat(k, desc, c, l, q=1, fc=1, cor=FRJ):
    """prateleira de 3 cm = duas faces de 15 mm coladas"""
    a(k, 15, desc, c, l, 2*q, fc, cor)


# ════════════════════════════════════════════════════════════════════════════
# M01 · DEPÓSITO — prateleiras em três níveis
#   Duas pernas: 183 (143+40) e 344,5 (40+264,5+40) · profundidade 40 ·
#   espessura 3 · vãos de 67 entre níveis. Sem montante aparente no desenho:
#   apoio em SUPORTE OCULTO, de 40 em 40 cm (regra da Base).
#   ⚠ 344,5 não cabe na chapa de 275: sai em dois trechos de 172,25.
# ════════════════════════════════════════════════════════════════════════════
K = 'M01 · Prateleiras do depósito'; mov(K, '01 Depósito')
NIV, PROF01 = 3, 40.0
prat(K, 'Prateleira · perna de 1,83 m', 183.0,  PROF01, NIV, 3)
prat(K, 'Prateleira · perna de 3,44 m', 172.25, PROF01, 2*NIV, 3)
ML01 = NIV*(1.83 + 3.445)
ter(K, math.ceil(ML01/0.40)*SUP_OCULTO)


# ════════════════════════════════════════════════════════════════════════════
# M02 · ESCRITÓRIO — mesa em L + gaveteiro com rodízios
#   Tampo de madeira de 3 cm sobre ESTRUTURA EM METALON pintado.
#   Perna A 253 × 56 · perna B 180 × 56 · altura 75 (72 + 3 de tampo).
#   Gaveteiro 45,5 × 36 × 65 + 5 de rodízio, 3 gavetas de 20,47.
# ════════════════════════════════════════════════════════════════════════════
K = 'M02 · Mesa em L e gaveteiro do escritório'; mov(K, '02 Escritório')
prat(K, 'Tampo · perna de 2,53 m', 253.0, 56.0, 1, 3)
prat(K, 'Tampo · perna de 1,80 m', 180.0, 56.0, 1, 3)
a(K, 15, 'Gaveteiro · lateral',        65.0, 36.0, 2, 1)
a(K, 15, 'Gaveteiro · tampo e base',   42.0, 36.0, 2, 1)
a(K,  6, 'Gaveteiro · fundo',          45.5, 65.0, 1, 0, BTX)
a(K, 18, 'Gaveteiro · frente de gaveta', 45.5, 20.47, 3, 4)
a(K, 15, 'Gaveta · lateral',           33.0, 15.0, 6, 1, BTX)
a(K, 15, 'Gaveta · frente e fundo',    39.0, 15.0, 6, 1, BTX)
a(K,  6, 'Gaveta · fundo',             39.0, 33.0, 3, 0, BTX)
f(K, corr=3)
ter(K, 4*RODIZIO)
ter(K, 3*CAVA45)                       # área seca · cava usinada
# estrutura da mesa: dois pórticos + travessa longitudinal nas duas pernas
ML02 = 2*(0.72*2 + 0.56) + (2.53 + 1.80)
ter(K, ML02*METALON_MESA)              # ★


# ════════════════════════════════════════════════════════════════════════════
# M03 · ESCRITÓRIO — aéreos em L
#   Corpo A 222,6 × 80 × 30 · Corpo B 122 × 80 × 30 · lateral aparente de 30.
#   NOVE portas BÁSCULA (símbolo de abertura para cima na elevação), em duas
#   faixas de 40 de altura, e dois nichos abertos.
# ════════════════════════════════════════════════════════════════════════════
K = 'M03 · Aéreos do escritório'; mov(K, '02 Escritório')
PR03 = 30.0
# — corpo A
a(K, 18, 'Lateral aparente',          80.0, PR03, 1, 3)
a(K, 15, 'Lateral interna',           80.0, PR03, 1, 1, BTX)
a(K, 15, 'Tampo e base · corpo A',   222.6, PR03, 2, 1, BTX)
a(K, 15, 'Divisória horizontal · A', 222.6, PR03, 1, 1, BTX)
a(K, 15, 'Divisória vertical · A',    40.0, PR03, 6, 1, BTX)
a(K,  6, 'Fundo · corpo A',          222.6, 80.0, 1, 0, BTX)
a(K, 18, 'Báscula de 20',             20.0, 40.0, 1, 4)
a(K, 18, 'Báscula de 81',             81.23, 40.0, 1, 4)
a(K, 18, 'Báscula de 53',             53.25, 40.0, 4, 4)
# — corpo B
a(K, 18, 'Lateral aparente · B',      80.0, PR03, 1, 3)
a(K, 15, 'Lateral interna · B',       80.0, PR03, 1, 1, BTX)
a(K, 15, 'Tampo e base · corpo B',   122.0, PR03, 2, 1, BTX)
a(K, 15, 'Divisória horizontal · B', 122.0, PR03, 1, 1, BTX)
a(K, 15, 'Divisória vertical · B',    40.0, PR03, 2, 1, BTX)
a(K, 15, 'Prateleira do nicho · B',   43.3, PR03, 1, 1, BTX)
a(K,  6, 'Fundo · corpo B',          122.0, 80.0, 1, 0, BTX)
a(K, 18, 'Báscula de 43',             43.3, 40.0, 1, 4)
a(K, 18, 'Báscula de 56',             56.0, 36.4, 2, 4)
N_BASC = 9
f(K, pist=N_BASC, dobr=2*N_BASC)
ter(K, N_BASC*CAVA45)                  # área seca · cava usinada


# ════════════════════════════════════════════════════════════════════════════
# M04 · COZINHA — estrutura de prateleiras sob a bancada orgânica da ilha
#   Metalon pintado de preto · 140 × 36,5 × 51 · duas prateleiras em MDF
#   Freijó de 3 cm, de 67 cada, entre três montantes.
# ════════════════════════════════════════════════════════════════════════════
K = 'M04 · Prateleiras da ilha'; mov(K, '05 Cozinha')
prat(K, 'Prateleira da ilha', 67.0, 32.5, 2, 3)
ML04 = 2*(1.40 + 0.51) + 1*0.51 + 4*0.365     # quadro + montante + travessas
ter(K, ML04*METALON_LEVE)              # ★


# ════════════════════════════════════════════════════════════════════════════
# M05 · COZINHA — prateleiras sobre a bancada
#   Metalon pintado de preto · 194 de largura · 28 de profundidade ·
#   duas prateleiras em MDF Freijó de 3 cm (65 e 127).
# ════════════════════════════════════════════════════════════════════════════
K = 'M05 · Prateleiras sobre a bancada'; mov(K, '05 Cozinha')
prat(K, 'Prateleira inferior', 194.0, 28.0, 1, 3)
prat(K, 'Prateleira superior', 127.0, 24.0, 1, 3)
ML05 = 2*1.94 + 1.27 + 3*0.52 + 4*0.28
ter(K, ML05*METALON_LEVE)              # ★


# ════════════════════════════════════════════════════════════════════════════
# M06 · COZINHA — balcão inferior de 3,00 m
#   300 de largura · 80 de corpo + 10 de rodapé · 58 de profundidade.
#   Porta tempero de 17,3 (altura 83) · nicho de forno de 90,2 ·
#   3 gavetas de 41,25 × 24,8 · 2 portas de 36,3 com prateleira (83,7) ·
#   2 gavetas de 50,75 × 37,2.  Interior em Branco TX.
#   ⚠ A profundidade não está cotada na prancha. Adotados 58 (bancada de 60).
# ════════════════════════════════════════════════════════════════════════════
K = 'M06 · Balcão da cozinha'; mov(K, '05 Cozinha')
PR06 = 58.0
a(K, 15, 'Lateral',               80.0, PR06, 2, 1, BTX)
a(K, 15, 'Tampo e base',         150.0, PR06, 4, 1, BTX)   # 300 em 2 peças
a(K, 15, 'Divisória vertical',    80.0, PR06, 5, 1, BTX)
a(K, 15, 'Prateleira interna',    83.7, PR06, 1, 1, BTX)
a(K, 15, 'Rodapé',               150.0, 10.0, 2, 1, BTX)
a(K,  6, 'Fundo',                150.0, 80.0, 2, 0, BTX)
a(K, 18, 'Porta tempero',         17.3, 83.0, 1, 4)
a(K, 18, 'Porta de 36',           36.3, 74.4, 2, 4)
a(K, 18, 'Frente de gaveta de 25', 41.25, 24.8, 3, 4)
a(K, 18, 'Frente de gaveta de 37', 50.75, 37.2, 2, 4)
for larg, alt, n in ((41.25, 24.8, 3), (50.75, 37.2, 2)):
    a(K, 15, f'Gaveta de {alt:.0f} · lateral', PR06-6, alt-4, 2*n, 1, BTX)
    a(K, 15, f'Gaveta de {alt:.0f} · frente e fundo', larg-5, alt-4, 2*n, 1, BTX)
    a(K,  6, f'Gaveta de {alt:.0f} · fundo', larg-5, PR06-6, n, 0, BTX)
f(K, dobr=6, corr=5)
ter(K, (0.173 + 2*0.363 + 3*0.4125 + 2*0.5075)*PERFIL_CAVA)   # área molhada


# ════════════════════════════════════════════════════════════════════════════
# M07 · ESPAÇO GOURMET — balcão com porta ripada
#   95,61 × 80 de corpo + 10 de base × 60 de profundidade.
#   1 porta RIPADA de 45 (frisos verticais) · 1 porta lisa de 45,2 com
#   prateleira interna.  Interior em Branco TX.
# ════════════════════════════════════════════════════════════════════════════
K = 'M07 · Balcão ripado do gourmet'; mov(K, '06 Espaço gourmet')
PR07 = 60.0
a(K, 15, 'Lateral',            80.0, PR07, 2, 1, BTX)
a(K, 15, 'Tampo e base',      95.61, PR07, 2, 1, BTX)
a(K, 15, 'Divisória vertical', 80.0, PR07, 1, 1, BTX)
a(K, 15, 'Prateleira interna', 45.2, PR07, 1, 1, BTX)
a(K, 15, 'Rodapé',            95.61, 10.0, 1, 1, BTX)
a(K,  6, 'Fundo',             95.61, 80.0, 1, 0, BTX)
a(K, 18, 'Porta lisa',         45.2, 74.4, 1, 4)
a(K, 18, 'Porta ripada · base', 45.0, 74.4, 1, 4)
# o ripado: ripas de 15 mm sobre a base, ~3 cm de módulo
N_RIPAS = 15
a(K, 15, 'Ripa vertical',       2.6, 74.4, N_RIPAS, 0)
ter(K, 2*N_RIPAS*0.744*2.5)            # filetagem de ripa (Base, 2,50/m)
ter(K, METALON_BR)                     # 2 perfis contra empeno (Base) · 1 barra
f(K, dobr=4)
ter(K, (0.45 + 0.452)*PERFIL_CAVA)     # área molhada


# ════════════════════════════════════════════════════════════════════════════
# M08 · ESPAÇO GOURMET — balcão da churrasqueira
#   127 × 80 de corpo + 11,5 de base × 66 de profundidade · 3 portas.
# ════════════════════════════════════════════════════════════════════════════
K = 'M08 · Balcão da churrasqueira'; mov(K, '06 Espaço gourmet')
PR08 = 66.0
a(K, 15, 'Lateral',            80.0, PR08, 2, 1, BTX)
a(K, 15, 'Tampo e base',      127.0, PR08, 2, 1, BTX)
a(K, 15, 'Divisória vertical', 80.0, PR08, 2, 1, BTX)
a(K, 15, 'Rodapé',            127.0, 11.5, 1, 1, BTX)
a(K,  6, 'Fundo',             127.0, 80.0, 1, 0, BTX)
a(K, 18, 'Porta',              40.1, 74.4, 3, 4)
f(K, dobr=6)
ter(K, 3*0.401*PERFIL_CAVA)            # área molhada


# ════════════════════════════════════════════════════════════════════════════
# M09 · SALA — prateleira
#   87 × 26 × 3 de espessura.
# ════════════════════════════════════════════════════════════════════════════
K = 'M09 · Prateleira da sala'; mov(K, '04 Sala')
prat(K, 'Prateleira', 87.0, 26.0, 1, 3)
ter(K, math.ceil(0.87/0.40)*SUP_OCULTO)


# ════════════════════════════════════════════════════════════════════════════
# M10 · LAVABO — prateleira sob a bancada
#   131,9 × 40 × 3 de espessura.
# ════════════════════════════════════════════════════════════════════════════
K = 'M10 · Prateleira do lavabo'; mov(K, '03 Lavabo')
prat(K, 'Prateleira', 131.9, 40.0, 1, 3)
ter(K, math.ceil(1.319/0.40)*SUP_OCULTO)


# ════════════════════════════════════════════════════════════════════════════
# M11 · COZINHA — balcão da ilha
#   170 × 79 de corpo + 10 de base × 40 de profundidade · 2 portas.
#   É o corpo sob a bancada orgânica em quartzito — a PEDRA não é nossa.
# ════════════════════════════════════════════════════════════════════════════
K = 'M11 · Balcão da ilha'; mov(K, '05 Cozinha')
PR11 = 40.0
a(K, 15, 'Lateral',            79.0, PR11, 2, 1, BTX)
a(K, 15, 'Tampo e base',      170.0, PR11, 2, 1, BTX)
a(K, 15, 'Divisória vertical', 79.0, PR11, 1, 1, BTX)
a(K, 15, 'Prateleira interna', 82.0, PR11, 1, 1, BTX)
a(K, 15, 'Rodapé',            170.0, 10.0, 1, 1, BTX)
a(K, 18, 'Costa aparente',    170.0, 79.0, 1, 4)   # a ilha é vista dos 2 lados
a(K, 18, 'Porta de 119',      119.0, 75.4, 1, 4)
a(K, 18, 'Porta de 47',        47.0, 75.4, 1, 4)
f(K, dobr=5)
ter(K, (1.19 + 0.47)*PERFIL_CAVA)      # área molhada


# ════════════════════════════════════════════════════════════════════════════
# P2 · LAVABO — porta de correr em MDF
#   Quadro de esquadrias, folha 01/05: "PORTA DE CORRER EM MDF ULTRA |
#   FREIJÓ PURO | DURATEX | 35MM — 70×207cm/h — 1 un."
#   ⭐ É A ÚNICA PORTA DE PASSAGEM DA OBRA QUE É NOSSA: as outras cinco são
#     de alumínio linha Suprema/Gold com vidro temperado.
#   35 mm sai de duas chapas de 18 coladas (36 mm). ⚠ MDF ULTRA é a linha de
#   resistência à umidade: custa acima do melamínico comum e não tem linha
#   própria na Base. Entra ao preço do Fosco 18. CONFIRMAR NA COMPRA.
# ════════════════════════════════════════════════════════════════════════════
K = 'P2 · Porta de correr do lavabo'; mov(K, '03 Lavabo')
a(K, 18, 'Folha · face', 70.0, 207.0, 2, 4)
f(K)
ter(K, RO82_TOP + DESEMPENADOR)
ter(K, 2.07*PERFIL_CAVA)               # puxador cava na altura da folha


# ════════════════════════════════════════════════════════════════════════════
# CUSTO
# ════════════════════════════════════════════════════════════════════════════
MOVEIS = list(PCS)
AMBS   = sorted(set(AMB.values()))


def custos(fer_tab):
    area_ce, a_mov = {}, {k: {} for k in MOVEIS}
    fita = {k: {'br': 0.0, 'cor': 0.0} for k in MOVEIS}
    npc  = dict.fromkeys(MOVEIS, 0)
    for k in MOVEIS:
        for esp, d, c, l, q, fc, cor in PCS[k]:
            m2  = c/100*l/100*q
            key = (cor, esp)
            area_ce[key]  = area_ce.get(key, 0.0) + m2
            a_mov[k][key] = a_mov[k].get(key, 0.0) + m2
            npc[k] += q
            m = (c/100*q if fc == 1 else 2*c/100*q if fc == 2
                 else (c + 2*l)/100*q if fc == 3
                 else 2*(c+l)/100*q if fc == 4 else 0.0)
            fita[k]['br' if cor == BTX else 'cor'] += m

    chapas, custo_ce = {}, {}
    for ce, m2 in area_ce.items():
        cor, esp = ce
        n = m2/(CH_M2*APROV)
        chapas[ce]   = n if cor in GIRO else math.ceil(n)
        custo_ce[ce] = chapas[ce]*PRECO[cor][esp]

    ch, corte, fer, cdi, fit = {}, {}, {}, {}, {}
    for k in MOVEIS:
        ch[k]    = sum(custo_ce[ce]*m2/area_ce[ce] for ce, m2 in a_mov[k].items())
        corte[k] = (sum(a_mov[k].values())/(CH_M2*APROV)*CORTE_CH
                    + npc[k]*CORTE_PC)
        fer[k]   = sum(FERR[k].get(x, 0)*fer_tab[x] for x in fer_tab)
        fit[k]   = fita[k]['br']*FITA_BR + fita[k]['cor']*FITA_M
        material = (ch[k] + fit[k] + corte[k])*(1 + CONS)
        cdi[k]   = (material + fer[k] + TER[k])*(1 + M.EMBALAGEM)
    return dict(area_ce=area_ce, chapas=chapas, custo_ce=custo_ce, ch=ch,
                fita=fit, corte=corte, fer=fer, cdi=cdi, npc=npc,
                at=sum(area_ce.values()), CD=sum(cdi.values()))


# ⭐⭐ PREMISSAS FIXADAS PELO JONATHAN [16/12/2026]
#   > "escritorio, cozinha e gourmet suba 10% na mc"
#   > "considere RT de 10% + 5% de vendedor"
#   > "monte a proposta na padrão completo da empresa, apenas hafele"
#
#   RT de 10% e comissão de vendedor de 5% → base de encargos 71,69%.
#   A MC sobe 10 PONTOS (40 → 50%) nos três ambientes que ele nomeou; os
#   outros três seguem nos 40% da casa.
RT_ON, VEND_ON = 0.10, 0.05
MC_AMB = {'02 Escritório': 0.50, '05 Cozinha': 0.50, '06 Espaço gourmet': 0.50}
BASE    = M.base(parcelas=0, rt=RT_ON, vendedor=VEND_ON)
MC_ALVO = 0.40
CEN = 'haf'
if '--cenario' in sys.argv:
    CEN = 'blum' if sys.argv[sys.argv.index('--cenario')+1].lower().startswith('b') else 'haf'
if '--mc' in sys.argv:
    MC_ALVO = float(sys.argv[sys.argv.index('--mc')+1])/100
if '--sem-rt' in sys.argv:
    RT_ON = False
    BASE = M.base(parcelas=0, rt=RT_ON, vendedor=VEND_ON)

FER_TAB  = FER_BLU if CEN == 'blum' else FER_HAF
NOME_CEN = 'BLUM' if CEN == 'blum' else 'HÄFELE / HARDT'
C = custos(FER_TAB)
preco = lambda custo, mc=None: round(custo/(BASE - (mc or MC_ALVO))/10)*10
mc_de = lambda k: MC_AMB.get(AMB[k], MC_ALVO)
PV_MC = {k: preco(C['cdi'][k], mc_de(k)) for k in MOVEIS}

# ⭐⭐ PREÇO DECLARADO POR AMBIENTE [Jonathan 16/12/2026]
#   > "unifique a sala com espaço gourmet e aumente a sala para 2.500"
#   > "reduza o deposito para 7.500 e destribua a diferenca entre
#   >  escritorio e cozinha"
#
#   ⛔ PREÇO DECLARADO NÃO SE MEXE (regra 21/10). O que muda é a MC LIDA —
#     e ela passa a ser saída, não entrada, nestes quatro ambientes.
#
#   A diferença do depósito (10.730 → 7.500 = R$ 3.230) foi distribuída
#   entre escritório e cozinha PROPORCIONALMENTE ao peso de cada um:
#     escritório 25.600 / 49.420 = 51,8%  →  +1.670  →  27.270
#     cozinha    23.820 / 49.420 = 48,2%  →  +1.560  →  25.380
#   O aumento da sala (570 → 2.500) NÃO é compensado: o total sobe R$ 1.930.
PRECO_AMB = {
    '04 Sala':       2500.0,
    '01 Depósito':   7500.0,
    '02 Escritório': 27270.0,
    '05 Cozinha':    25380.0,
}
# ⭐ a sala sai na MESMA FOLHA e na MESMA LINHA do gourmet, na proposta.
#   O levantamento mantém os dois ambientes separados — quem agrupa é a
#   proposta, que é onde a decisão comercial mora.
UNIFICA = {'04 Sala': '06 Espaço gourmet'}


def _rateia(total, ks):
    """distribui um preço declarado entre os móveis do ambiente, na
    proporção do custo direto de cada um, arredondando à dezena."""
    cd = {k: C['cdi'][k] for k in ks}
    soma = sum(cd.values())
    pv = {k: round(total*cd[k]/soma/10)*10 for k in ks}
    maior = max(ks, key=lambda k: cd[k])
    pv[maior] += total - sum(pv.values())      # o resto fica no maior
    return pv


PV = dict(PV_MC)
for amb, alvo in PRECO_AMB.items():
    PV.update(_rateia(alvo, [k for k in MOVEIS if AMB[k] == amb]))
TOTAL = sum(PV.values())

# ── OPCIONAL fora do quadro M01–M11 ─────────────────────────────────────────
#   A folha 01/05 especifica "Cremalheira com 3 Prateleiras Revestidas com
#   MDF Freijó Puro - Duratex (2 Unid.)" na sala. NÃO está no quadro de
#   marcenaria — está na lista de especificação, junto com as cadeiras e o
#   cooktop. As prateleiras são MDF Freijó e poderiam cair para nós; os
#   trilhos são sistema de prateleira pronto. Fica como OPCIONAL.
def opcional_cremalheira():
    m2  = 2 * 3 * (1.50*0.25) * 2          # 2 conj × 3 prat × 2 faces de 15
    ch_ = math.ceil(m2/(CH_M2*APROV))*PRECO[FRJ][15]
    fit_ = 2*3*2*(1.50 + 2*0.25)*FITA_M
    cor_ = m2/(CH_M2*APROV)*CORTE_CH + 12*CORTE_PC
    mat = (ch_ + fit_ + cor_)*(1 + CONS)
    cd  = (mat + 2*CREMALHEIRA)*(1 + M.EMBALAGEM)
    return cd, preco(cd, MC_ALVO)        # a sala ficou nos 40%


if __name__ == '__main__':
    W = 96
    print('═'*W)
    print('LUCIENE E BRUNO — ESPAÇO DE CONVIVÊNCIA · LEVANTAMENTO PEÇA A PEÇA')
    print('Caderno Técnico Rennan Reis · projeto executivo V.00 · 04/11/2026 ·'
          ' 5 pranchas A0')
    print(f'cenário de ferragem: {NOME_CEN} · base de encargos {BASE*100:.2f}% '
          f'· RT {RT_ON:.0%} · vendedor {VEND_ON:.0%}')
    print(f'MC: {MC_ALVO:.0%} na casa · '
          + ' · '.join(f'{a.split(chr(32),1)[1]} {m:.0%}'
                       for a, m in MC_AMB.items()))
    print('═'*W)

    print('\n■ CHAPA POR COR E ESPESSURA\n')
    print(f'  {"padrão":<26}{"esp":>6}{"m² líq.":>10}{"chapas":>8}{"perda":>8}{"R$":>10}')
    print('  ' + '-'*(26+6+10+8+8+10))
    tch = trs = tm2 = 0
    for ce in sorted(C['area_ce'], key=lambda x: -C['custo_ce'][x]):
        cor, esp = ce; m2, n = C['area_ce'][ce], C['chapas'][ce]
        tag = f'{n:>8.1f}' if cor in GIRO else f'{n:>8.0f}'
        pd_ = '  giro' if cor in GIRO else f'{1-m2/(n*CH_M2):>6.0%}'
        print(f'  {cor[:26]:<26}{esp:>5}mm{m2:>10.2f}{tag}{pd_:>8}'
              f'{br(C["custo_ce"][ce]):>10}')
        tch += n; trs += C['custo_ce'][ce]; tm2 += m2
    print('  ' + '-'*(26+6+10+8+8+10))
    print(f'  {"TOTAL":<32}{tm2:>10.2f}{tch:>8.1f}{"":>8}{br(trs):>10}')
    esp_ = [ce for ce in C['area_ce'] if ce[0] not in GIRO]
    nesp = sum(C['chapas'][ce] for ce in esp_)
    mesp = sum(C['area_ce'][ce] for ce in esp_)
    print(f'\n  ⚠ {nesp:.0f} chapas de FREIJÓ PURO são compradas para este '
          f'projeto e usam\n    {mesp:.2f} m² dos {nesp*CH_M2:.2f} que vêm na '
          f'chapa ({1-mesp/(nesp*CH_M2):.0%} de sobra). O Branco TX sai do '
          f'estoque\n    e entra por m².')

    print(f'\n■ MÓVEL A MÓVEL\n')
    print(f'  {"móvel":<42}{"chapa":>8}{"fita":>8}{"ferr.":>8}{"terc.":>9}'
          f'{"CUSTO":>9}{"MC":>5}{"PREÇO":>10}')
    print('  ' + '-'*(42+8+8+8+9+9+5+10))
    for k in MOVEIS:
        print(f'  {k[:41]:<42}{br(C["ch"][k]):>8}{br(C["fita"][k]):>8}'
              f'{br(C["fer"][k]):>8}{br(TER[k]):>9}{br(C["cdi"][k]):>9}'
              f'{mc_de(k):>5.0%}{br(PV[k]):>10}')
    print('  ' + '-'*(42+8+8+8+9+9+5+10))
    print(f'  {"TOTAL":<42}{br(sum(C["ch"].values())):>8}'
          f'{br(sum(C["fita"].values())):>8}{br(sum(C["fer"].values())):>8}'
          f'{br(sum(TER.values())):>9}{br(C["CD"]):>9}'
          f'{M.mc(TOTAL, C["CD"], 0, RT_ON, VEND_ON):>5.0%}{br(TOTAL):>10}')

    print(f'\n■ POR AMBIENTE\n')
    for amb in AMBS:
        ks = [k for k in MOVEIS if AMB[k] == amb]
        v  = sum(PV[k] for k in ks)
        print(f'  {amb:<24}{len(ks)} móvel(is)   MC {MC_AMB.get(amb, MC_ALVO):.0%}'
              f'{br(v):>10}   {v/TOTAL:>5.1%}')
    print(f'  {"TOTAL":<24}{len(MOVEIS)} móveis{"":>9}{br(TOTAL):>10}')

    print(f'\n■ ⛔ PREÇO DECLARADO PELO JONATHAN — a MC vira saída\n')
    print(f'  {"ambiente":<26}{"pelo MC":>11}{"declarado":>12}{"custo":>9}'
          f'{"MC lida":>10}')
    print('  ' + '-'*(26+11+12+9+10))
    for amb in AMBS:
        ks = [k for k in MOVEIS if AMB[k] == amb]
        pmc = sum(PV_MC[k] for k in ks); pde = sum(PV[k] for k in ks)
        cdz = sum(C['cdi'][k] for k in ks)
        mcl = BASE - cdz/pde
        flag = ' ⛔' if mcl < M.MC_PISO else ''
        print(f'  {amb:<26}{br(pmc):>11}{br(pde):>12}{br(cdz):>9}'
              f'{mcl:>9.1%}{flag}')
    print('  ' + '-'*(26+11+12+9+10))
    print(f'  {"TOTAL":<26}{br(sum(PV_MC.values())):>11}{br(TOTAL):>12}'
          f'{br(C["CD"]):>9}{M.mc(TOTAL, C["CD"], 0, RT_ON, VEND_ON):>9.1%}')
    print(f'\n  ⚠ O DEPÓSITO A R$ 7.500 FICA COM MC DE '
          f'{BASE - sum(C["cdi"][k] for k in MOVEIS if AMB[k]=="01 Depósito")/7500:.1%}, '
          f'abaixo do piso de {M.MC_PISO:.0%}.')
    print(f'    O preço é decisão do Jonathan; a MC lida é o que eu reporto.')
    print(f'  ⚠ A sala sobe de 570 para 2.500 SEM compensação: o total vai de')
    print(f'    {br(sum(PV_MC.values()))} para {br(TOTAL)} (+{br(TOTAL-sum(PV_MC.values()))}).')

    print(f'\n■ O QUE O ACRÉSCIMO DE MC FEZ\n')
    cc = custos(FER_HAF)
    t40 = sum(round(cc['cdi'][k]/(BASE - 0.40)/10)*10 for k in MOVEIS)
    print(f'  {"todos os ambientes a MC 40%":<44}{br(t40):>12}')
    print(f'  {"escritório, cozinha e gourmet a MC 50%":<44}{br(TOTAL):>12}  ←')
    print(f'  {"diferença":<44}{br(TOTAL-t40):>12}   {TOTAL/t40-1:>+5.1%}')
    print(f'\n  ⚠ A base caiu de 76,09% (só RT) para {BASE*100:.2f}% com os 5% de')
    print(f'    vendedor. Sozinho, isso já encareceria o projeto — o acréscimo')
    print(f'    de MC vem POR CIMA disso.')

    print(f'\n■ SENSIBILIDADE — e se a ferragem for Blum\n')
    cb = custos(FER_BLU)
    tb = sum(round(cb['cdi'][k]/(BASE - mc_de(k))/10)*10 for k in MOVEIS)
    print(f'  {"Häfele/Hardt (adotado)":<44}{br(TOTAL):>12}  ←')
    print(f'  {"Blum":<44}{br(tb):>12}   {tb/TOTAL-1:>+5.1%}')

    cd_op, pv_op = opcional_cremalheira()
    print(f'\n■ OPCIONAL — fora do quadro M01 a M11\n')
    print(f'  Cremalheira com 3 prateleiras em MDF Freijó (2 conjuntos)'
          f'{br(pv_op):>14}')
    print(f'  Está na lista de ESPECIFICAÇÃO da folha 01/05, junto com as')
    print(f'  cadeiras e o cooktop — não no quadro de marcenaria.')

    print(f'\n■ O QUE PRECISA SER DEFINIDO ANTES DE ENVIAR\n')
    for i, t in enumerate((
        'TEM RT? Há escritório de arquitetura com carimbo e CAU nas cinco\n'
        '     pranchas, e o caderno é executivo completo. Adotei RT de 10%.\n'
        '     RT não entra depois sem mexer no preço.',
        'MARCA DE FERRAGEM. A prancha não especifica nenhuma. Adotei\n'
        '     Häfele/Hardt; a tabela acima abre o Blum.',
        'MDF FREIJÓ PURO DURATEX entra ao preço do Melamínico Fosco\n'
        '     (300/500/600). O chapas.md o classifica como especial/nobre.\n'
        '     CONFIRMAR O CUSTO REAL DE COMPRA — é 90% da chapa do projeto.',
        'A PRATELEIRA DE 3 cm (M01, M02, M04, M05, M09, M10): montei como\n'
        '     duas chapas de 15 coladas. Se for 25 mm maciço, o custo cai.',
        'PROFUNDIDADE DO M06 não está cotada. Adotei 58.',
        'OS 40 SUPORTES OCULTOS DO M01 são a linha mais pesada do depósito.\n'
        '     O desenho mostra prateleira flutuante, sem montante. Se puder\n'
        '     haver montante aparente ou mão-francesa, o custo cai muito.',
        'A SERRALHERIA (M02, M04, M05) é nossa pela regra da casa — ela\n'
        '     estrutura o móvel. Mas o metro fabricado e pintado é preço meu.\n'
        '     COTAR com o serralheiro antes de fechar.',
        'A PORTA P2 é MDF ULTRA (resistente à umidade), que não tem linha\n'
        '     na Base. Entrou ao preço do Fosco 18.',
        'PEDRA, CHURRASQUEIRA, COBOGÓ, ESQUADRIA DE ALUMÍNIO E PERGOLADO\n'
        '     NÃO ESTÃO NESTE PREÇO — estão nomeados na prancha como de\n'
        '     outro ofício.',
        'Frete, montagem e medição no local não estão no preço.'), 1):
        print(f'  {i}. {t}')

    print(f'\n■ ★ PREÇOS ARBITRADOS\n')
    for t, v in (('metalon 20×20 pintado, fabricado e instalado (m)', METALON_LEVE),
                 ('metalon 30×50 da mesa do escritório (m)',          METALON_MESA),
                 ('conjunto de cremalheira, 2 trilhos + 6 suportes',  CREMALHEIRA)):
        print(f'  ★ {t:<52} R$ {br(v):>7}')

    print(f'\n{"═"*W}')
    print(f'  TOTAL R$ {br(TOTAL)}  ·  custo direto R$ {br(C["CD"])}  ·  '
          f'MC conferida {M.mc(TOTAL, C["CD"], 0, RT_ON, VEND_ON):.1%}')
    print(f'  {len(MOVEIS)} móveis · {tch:.0f} chapas · {tm2:.1f} m² de MDF · '
          f'{sum(C["npc"].values())} peças')
    print('═'*W)
