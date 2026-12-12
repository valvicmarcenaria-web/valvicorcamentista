# -*- coding: utf-8 -*-
"""RAQUEL FRANCO — quarto e banheiro — levantamento de INSUMOS, sem preço  [12/12/2026]
Fonte: projeto de FABRICAÇÃO Valvic (resp. técnica Lucas), assinado pela cliente em 09/12/2026:
  · raquel-quarto.pdf (7 folhas A3, dez/2026): capa, título, render (03), Vista A (05), Vista B (06), Vista C (07), termo.
  · raquel-banheiro.pdf (6 folhas A3, nov/2026): capa, título, planta + Vistas A (03/04), Vista B (05), termo.
Projeto em MILÍMETROS, escala 1:25; aqui tudo em CM. "≈" = medida tirada pela escala do desenho (ver a leitura).
Leitura folha por folha e mapeamento projeto → pedido em _leitura-raquel.md.

Cores (legendas das folhas):
  · Quarto: MDF Noce Amêndoa (linha Essencial) Duratex — escrivaninha; MDF Cancún Sudati — prateleiras, gaveteiro,
    mesa de cabeceira e meia parede; MDF Lume Guararapes — aéreos, painéis da persiana e revestimento do nicho do
    canto; MDF Sal Rosa Arauco — filete da meia parede; "MDF CRU" — estrutura da cama (vai estofada).
  · Banheiro: "MDF LUME GUARARAPES ULTRA" — lançado como Lume (o pedido diz Lume; a versão Ultra está em Dúvidas).
⭐ [Jonathan 12/12/2026] "não deixe de considerar a CHAPA FLEXÍVEL para o canto curvo": toda face curva sai em
   'MDF flexível <cor> 6' (o projeto não dá espessura: 6 é premissa) com o desenvolvimento do arco
   (raio × π/2 por canto de 90° + 2 cm de folga) × a altura, mais as cambotas (gabaritos) em Branco TX 15.
⭐ [Jonathan 12/12/2026] "metragem de tecido e espuma, a espuma é D33 de 45 mm" — estofado() em cada face estofada.
⛔ FORA: roupeiro (excluído em contrato), puxadores de porcelana Nanda Devi (fornecimento da cliente), laca (nenhuma
   peça é laqueada), pedra (bancada do lavatório), cuba e metais, vidro do espelho do banheiro (não está claro que é
   nosso — Dúvidas), iluminação (arandelas, pendente, luminária), interruptores/tomadas e pontos elétricos (só a caixa
   de tomadas embutida da escrivaninha é insumo nosso), tinta, cortina/persiana, colchão.
"""
from base import *
import math

# ── cores do projeto ─────────────────────────────────────────────────────
NA18 = 'MDF Noce Amêndoa Duratex 18'
CA18, CA15 = 'MDF Cancún Sudati 18', 'MDF Cancún Sudati 15'
LU18, LU15, LU6 = 'MDF Lume Guararapes 18', 'MDF Lume Guararapes 15', 'MDF Lume Guararapes 6'
SR18 = 'MDF Sal Rosa Arauco 18'
# ⭐ [Jonathan 12/12/2026] "nós vamos utilizar MDF branco na cama, não vamos utilizar MDF cru" — no máximo 2 chapas
CRU18, CRU15 = BR18, BR15
# chapa flexível (canto curvo) — espessura 6 é premissa: o projeto não especifica
FX_NA = 'MDF flexível Noce Amêndoa Duratex 6'
FX_CA = 'MDF flexível Cancún Sudati 6'
FX_LU = 'MDF flexível Lume Guararapes 6'

Q, B = 'Quarto', 'Banheiro'


# ── helpers deste projeto ────────────────────────────────────────────────
def arco(r, graus=90):
    """Desenvolvimento do arco de um canto curvo: raio × π/2 por 90°, mais 2 cm de folga."""
    return round(r * math.pi / 2 * graus / 90 + 2, 1)


def flexivel(it, nome, r, alt, q, mat):
    """Face curva em chapa flexível: (arco do canto) × altura da face. Sem fita: as bordas morrem nas peças vizinhas."""
    P(it, f'{nome} · chapa flexível (r ≈ {r:g} → arco {arco(r):g})', arco(r), alt, q, mat, 0)


def cambota(it, nome, r, q):
    """Cambota/gabarito em MDF 15 Branco que dá a forma e segura a chapa flexível (enchimento do canto)."""
    P(it, f'{nome} · cambota de MDF (enchimento do canto curvo, r ≈ {r:g})', r + 3, r + 3, q, BR15, 0)


def perim_arred(w, h, r, k):
    """Perímetro (m) de uma peça w × h com k cantos arredondados de raio r — a fita acompanha a curva."""
    return round((2 * (w + h) - k * (2 * r - math.pi * r / 2)) / 100, 2)


def gaveta(it, n, l, a, prof, frente, nome, larg_int=None, alt_caixa=None):
    """Gaveta: frente na cor + caixa completa (2 laterais, testa e traseira em Branco 15, fundo Branco 6) + 1 par de
    corrediças por gaveta. Nomes da caixa sem a palavra 'frente' (o conferir conta frentes pelo nome)."""
    li = (larg_int - 2.6) if larg_int else l - 6.6
    ac = alt_caixa or a - 5
    P(it, f'{nome} · frente', l, a, n, frente)
    P(it, f'{nome} · caixa: lateral', prof - 5, ac, 2 * n, BR15, (prof - 5) / 100)
    P(it, f'{nome} · caixa: testa e traseira', li, ac, 2 * n, BR15, li / 100)
    P(it, f'{nome} · caixa: fundo', li + 1, prof - 6, n, BR6, 0)
    F(it, f'Corrediça · {nome.lower()}', n, 'Corrediça Hettich')


# ══════════════════════════════════════════════════════════════════════════
#  QUARTO  (pé-direito 2,62 = meia parede 85,2 + filete 1,8 + 175)
# ══════════════════════════════════════════════════════════════════════════

# ══ 1 · ESCRIVANINHA ══════════════════════════════════════════════════════
# Vistas A e B (folhas 05 e 06) + render (03). Bancada em L em Noce Amêndoa, "reforçada com metalon":
#   braço A (parede A, dos aéreos): 219,6 desde a face do painel da janela × 50,4 de fundo ≈ (escala);
#   braço B (parede da janela): avança 80 além do braço A (cota 800) × 44,9 de fundo ≈;
#   frentes de gaveta de 10 (cota "100"); pela escala a bancada tem ≈ 13,6 = tampo 1,8 + frentes 10 + base 1,8
#   (Dúvida); fundo da bancada a 65 do piso.
#   4 gavetas: 3 no braço A (≈ 49 cada) e 1 no braço B (≈ 55). Caixa de tomadas embutida na ponta do braço B.
#   Porta-lápis integrado (recorte no tampo) na ponta do braço B.
#   Cantos curvos (render): ponta do braço A com canto arredondado r ≈ 15; ponta do braço B r ≈ 5.
#   "Nicho" do pedido = nicho aberto do canto (rótulos "Nicho"/"NICHO" nas vistas A e B): revestimento Lume na
#   parede A, canto côncavo curvo para o painel da janela e 4 prateleiras fixas em Cancún; abaixo da bancada o
#   mesmo revestimento Lume desce até o piso no canto (atrás do gaveteiro).
it = item(Q, 'Escrivaninha', '219,6 + 80 (em L) × 13,6 × 50,4 / 44,9 ≈ · nicho do canto 47 × 183')
P(it, 'Escrivaninha · tampo · braço A (parede dos aéreos)', 219.6, 50.4, 1, NA18, 1.75)
P(it, 'Escrivaninha · tampo · braço B (parede da janela)', 80, 44.9, 1, NA18, 0.80)
P(it, 'Escrivaninha · base inferior aparente · braço A', 219.6, 50.4, 1, NA18, 1.75)
P(it, 'Escrivaninha · base inferior aparente · braço B', 80, 44.9, 1, NA18, 0.80)
gaveta(it, 3, 49, 10, 45, NA18, 'Escrivaninha · gaveta do braço A')
gaveta(it, 1, 55, 10, 40, NA18, 'Escrivaninha · gaveta do braço B')
P(it, 'Escrivaninha · testeira fixa 10 · ponta do braço A (até o canto curvo)', 12.7, 10, 1, NA18, 0.25)
P(it, 'Escrivaninha · testeira fixa 10 · ponta do braço B (recorte para lápis)', 20, 10, 1, NA18, 0.20)
P(it, 'Escrivaninha · cabeceira reta 13,6 · ponta do braço A (lado da entrada do quarto)', 35.4, 13.6, 1, NA18)
P(it, 'Escrivaninha · cabeceira reta 13,6 · ponta do braço B (lado da janela, caixa de tomadas)', 39.9, 13.6, 1, NA18)
# ⭐ canto curvo → chapa flexível na altura total da bancada
flexivel(it, 'Escrivaninha · canto arredondado da ponta do braço A', 15, 13.6, 1, FX_NA)
flexivel(it, 'Escrivaninha · canto arredondado da ponta do braço B', 5, 13.6, 1, FX_NA)
cambota(it, 'Escrivaninha · canto da ponta do braço A', 15, 2)
cambota(it, 'Escrivaninha · canto da ponta do braço B', 5, 2)
# estrutura interna: travessa traseira de fixação e montantes de apoio das corrediças (o metalon é o reforço)
P(it, 'Escrivaninha · travessa traseira de fixação · braço A', 219.6, 10, 1, BR15, 0)
P(it, 'Escrivaninha · travessa traseira de fixação · braço B', 80, 10, 1, BR15, 0)
P(it, 'Escrivaninha · montante interno de apoio das corrediças', 45, 10, 6, BR15, 0)
F(it, 'Metalon 20 × 30 de reforço da bancada (m) · quadro dos dois braços', 9.1, 'Metalon (m)')   # ⚠ chave nova
F(it, 'Caixa de tomadas embutida', 1, 'Caixa de tomadas embutida')   # ⚠ chave nova
F(it, 'Usinagem do recorte para lápis no tampo (ponta do braço B)', 1, 'Usinagem de recorte')   # ⚠ chave nova (serviço)
# nicho do canto, acima da bancada (desde o tampo, a 78,6, até o teto: 183)
P(it, 'Escrivaninha · nicho do canto · revestimento Lume na parede A (trecho reto)', 183, 37, 1, LU18, 1.83)
P(it, 'Escrivaninha · nicho do canto · sarrafo de fixação do revestimento', 183, 10, 2, BR15, 0)
flexivel(it, 'Escrivaninha · nicho do canto · canto côncavo (parede A ↔ painel da janela)', 10, 183, 1, FX_LU)
cambota(it, 'Escrivaninha · nicho do canto · canto côncavo', 10, 5)
P(it, 'Escrivaninha · nicho do canto · prateleira fixa Cancún 44,5 × 42 (canto frontal arredondado)', 44.5, 42, 4,
  CA18, perim_arred(44.5, 42, 10, 1) - 0.87)                 # fita só nas duas frentes livres
F(it, 'Fixação invisível · prateleiras do nicho do canto (2 por prateleira)', 8, 'Fixação invisível')
# abaixo da bancada, no canto: revestimento Lume do piso ao fundo da bancada (65)
P(it, 'Escrivaninha · revestimento Lume sob a bancada · parede da janela (trecho reto)', 72, 65, 1, LU18, 0.65)
P(it, 'Escrivaninha · revestimento Lume sob a bancada · parede A (trecho reto)', 41, 65, 1, LU18, 0.65)
P(it, 'Escrivaninha · sarrafo de fixação do revestimento sob a bancada', 65, 10, 4, BR15, 0)
flexivel(it, 'Escrivaninha · canto côncavo sob a bancada', 10, 65, 1, FX_LU)
cambota(it, 'Escrivaninha · canto côncavo sob a bancada', 10, 2)
piso(it, 1.13)                                               # os dois revestimentos sob a bancada tocam o piso

# ══ 2 · PRATELEIRA ═════════════════════════════════════════════════════════
# Vista A (folha 05): prateleira de 1400 × 30 sob os aéreos; fundo ≈ 25 pela Vista B. Cancún.
# 30 de espessura = duas chapas de 15 coladas (fita de 35 só numa delas). Flutuante: fixação invisível.
it = item(Q, 'Prateleira', '140 × 3 × 25 ≈')
P(it, 'Prateleira fixa flutuante 1,40 · lâmina superior (fita de 35 na frente e nas pontas)', 140, 25, 1, CA15, 1.90)
P(it, 'Prateleira fixa flutuante 1,40 · lâmina inferior colada (sem fita)', 140, 25, 1, CA15, 0)
F(it, 'Fixação invisível · prateleira de 1,40', 3, 'Fixação invisível')
F(it, 'Alma de aço · prateleira de 1,40 (regra 4, > 1,20)', 1, 'Alma de aço')

# ══ 3 · ARMÁRIO AÉREO MAIOR ════════════════════════════════════════════════
# Vista A: "Conjunto de 3 nichos aéreos com acabamento em meia esquadria, sem tamponamento. Portas com cantos
# arredondados e nichos internos com formato quadrado." Maior: 1000 × 350, 2 portas; fundo ≈ 27 (Vista B).
# Cantos arredondados r ≈ 9 (escala): casco em Lume 18 nos trechos retos + 4 cantos em chapa flexível com
# cambotas na frente e no fundo; o "nicho interno quadrado" fecha o canto por dentro com duas tiras de Branco 15.
def aereo(it, nome, L, A, Pf, nportas, r=9):
    pc = Pf - 1.8                                            # profundidade do casco (a porta sobrepõe)
    P(it, f'{nome} · teto e base (trecho reto)', L - 2 * r, pc, 2, LU18, (L - 2 * r) / 100)
    P(it, f'{nome} · lateral aparente (trecho reto)', A - 2 * r, pc, 2, LU18, (A - 2 * r) / 100)
    flexivel(it, f'{nome} · 4 cantos arredondados do casco', r, pc, 4, FX_LU)
    cambota(it, f'{nome} · cantos (frente e fundo)', r, 8)
    P(it, f'{nome} · fechamento interno do canto (nicho quadrado) · enchimento', r, pc, 8, BR15, 0)
    P(it, f'{nome} · fundo', L - 2 * r + 2, A - 2 * r + 2, 1, BR6, 0)
    w = L / nportas
    k = 2 if nportas == 2 else 4                             # cantos arredondados por folha
    P(it, f'{nome} · porta de giro {w:g} × {A:g} com cantos arredondados', A, w, nportas, LU18,
      perim_arred(w, A, r, k))
    F(it, f'Dobradiça · {nome.lower()}', ndob(A) * nportas, 'Dobradiça Hettich')
    F(it, f'Puxador passante (peça comprada) · {nome.lower()}', nportas, 'Puxador')


it = item(Q, 'Armário aéreo maior', '100 × 35 × 27 ≈')
aereo(it, 'Aéreo maior', 100, 35, 27, 2)

# ══ 4 · ARMÁRIO AÉREO MENOR · 2 UN ════════════════════════════════════════
it = item(Q, 'Armário aéreo menor · 2 un', '65 × 35 × 27 ≈ (cada)')
for i in (1, 2):
    aereo(it, f'Aéreo menor {i}', 65, 35, 27, 1)

# ══ 5 · PAINEL DA PERSIANA ════════════════════════════════════════════════
# Vista B: 518 | 1737 (vão da janela) | 515. Os dois painéis da parede da janela saem ≈ 10 da parede (Vista A:
# faixa Lume de ≈ 10 ao lado da janela), formando o "vão recuado para a persiana descer".
#   esquerdo: 51,8 × 175 (de 87 até o teto), canto superior do lado da janela arredondado (render, r ≈ 6), canto
#             côncavo curvo para a parede esquerda (render + sombreado das Vistas B e C, r ≈ 10) e revestimento
#             Lume na parede esquerda até ≈ 48 da janela (Vista C);
#   direito:  51,5 × 183 (do tampo da escrivaninha até o teto); o canto côncavo e o revestimento da parede A
#             desse lado estão no nicho da escrivaninha.
it = item(Q, 'Painel da persiana', '51,8 + 51,5 × 175 / 183 × 10 (caixas dos dois lados da janela)')
P(it, 'Painel persiana esq. · face na parede da janela (trecho reto)', 175, 41.8, 1, LU18, 2.17)
P(it, 'Painel persiana esq. · retorno de 10 do lado da janela', 175, 10, 1, LU18, 1.75)
P(it, 'Painel persiana esq. · tampa inferior de 10 (a 87, sobre a meia parede)', 51.8, 10, 1, LU18, 0.52)
P(it, 'Painel persiana esq. · sarrafo da caixa de 10 (vertical)', 175, 8.2, 3, BR15, 0)
P(it, 'Painel persiana esq. · sarrafo da caixa de 10 (horizontal)', 41.8, 8.2, 2, BR15, 0)
flexivel(it, 'Painel persiana esq. · canto superior arredondado (lado da janela), retorno de 10', 6, 10, 1, FX_LU)
cambota(it, 'Painel persiana esq. · canto superior arredondado', 6, 2)
P(it, 'Painel persiana esq. · revestimento Lume na parede esquerda (trecho reto)', 175, 38, 1, LU18, 1.75)
P(it, 'Painel persiana esq. · sarrafo de fixação do revestimento da parede esquerda', 175, 10, 2, BR15, 0)
flexivel(it, 'Painel persiana esq. · canto côncavo (parede esquerda ↔ parede da janela)', 10, 175, 1, FX_LU)
cambota(it, 'Painel persiana esq. · canto côncavo', 10, 5)
P(it, 'Painel persiana dir. · face na parede da janela (trecho reto)', 183, 36, 1, LU18, 1.83)
P(it, 'Painel persiana dir. · retorno de 10 do lado da janela', 183, 10, 1, LU18, 1.83)
P(it, 'Painel persiana dir. · sarrafo da caixa de 10 (vertical)', 183, 8.2, 3, BR15, 0)
P(it, 'Painel persiana dir. · sarrafo da caixa de 10 (horizontal)', 36, 8.2, 2, BR15, 0)

# ══ 6 · GAVETEIRO ═════════════════════════════════════════════════════════
# Vista A: 500 de largura, 4 "GAV", "Gaveteiro com rodízio"; Vista B: 568 de altura (+ rodízio) × 450 de fundo.
# Os dois cantos verticais da frente são curvos (sombreado da Vista A: frentes planas de ≈ 33,8 entre duas curvas
# de ≈ 8; na Vista B a curva acaba a ≈ 8 da frente). Frentes de 13,3 (4 × 13,3 = 53,2 entre tampo e base).
# As corrediças vão em laterais internas no alinhamento da abertura de 33,8.
it = item(Q, 'Gaveteiro', '50 × 56,8 × 45 (+ rodízios)')
P(it, 'Gaveteiro · tampo com cantos da frente arredondados', 50, 45, 1, CA18, perim_arred(50, 45, 8, 2))
P(it, 'Gaveteiro · base (recebe os rodízios)', 50, 45, 1, BR18, 0)
P(it, 'Gaveteiro · lateral aparente (trecho reto)', 53.2, 37, 2, CA18, 0.53)
P(it, 'Gaveteiro · fundo (costas aparentes, o gaveteiro é móvel)', 46.4, 53.2, 1, CA15, 0)
flexivel(it, 'Gaveteiro · 2 cantos verticais curvos da frente', 8, 53.2, 2, FX_CA)
cambota(it, 'Gaveteiro · cantos curvos (meia altura)', 8, 2)
P(it, 'Gaveteiro · lateral interna de apoio das corrediças', 53.2, 43, 2, BR15, 0.53)
P(it, 'Gaveteiro · enchimento entre lateral interna e lateral aparente', 53.2, 6, 2, BR15, 0)
gaveta(it, 4, 33.8, 13.3, 43, CA18, 'Gaveteiro · gaveta', larg_int=30.8)
F(it, 'Rodízio de silicone com trava', 4, 'Rodízio com trava')

# ══ 7 · MESA DE CABECEIRA ═════════════════════════════════════════════════
# Vista B: caixa suspensa na meia parede, ao lado do pé da cabeceira lateral da cama: 399 × ≈ 19 (com o recorte
# ondulado no alto), 1 "GAV."; fundo ≈ 25 (não cotado). Cancún. A frente da gaveta fecha a frente toda.
it = item(Q, 'Mesa de cabeceira', '39,9 × 19 × 25 ≈')
P(it, 'Mesa de cabeceira · tampo', 39.9, 25, 1, CA18, 0.90)
P(it, 'Mesa de cabeceira · base aparente (suspensa)', 39.9, 25, 1, CA18, 0.90)
P(it, 'Mesa de cabeceira · lateral aparente', 15.4, 25, 2, CA18, 0.40)
P(it, 'Mesa de cabeceira · costas de fixação na parede', 36.3, 15.4, 1, BR15, 0)
gaveta(it, 1, 39.9, 19, 23, CA18, 'Mesa de cabeceira · gaveta', larg_int=36.3, alt_caixa=11)
F(it, 'Usinagem do recorte ondulado da frente da gaveta', 1, 'Usinagem de recorte')   # ⚠ chave nova (serviço)

# ══ 8 · CAMA COM CABECEIRA ESTOFADA ═══════════════════════════════════════
# Vista C (folha 07) + Vista B + render: cama de solteiro encostada na parede esquerda, "Estrutura da cama e
# cabeceira com revestimento estofado em tecido", estrutura em "MDF CRU".
#   base 193 × 93 × 47 (rodapé recuado 2,8 + 23,2 + 21);
#   cabeceira longa (na parede) 193 × 109,9 (crista da onda), 5 de espessura;
#   cabeceira lateral (lado da janela) 93 × 109,9, 5 de espessura, a 17,5 da parede da janela.
# Faces estofadas: as duas cabeceiras acima da base (63 de altura visível) e as duas faces aparentes da base
# (lateral longa e pé). O verso da cabeceira lateral leva só tecido.
# Sem face curva: a onda das cabeceiras é recorte no plano da chapa e vai coberta pelo estofado → sem flexível.
it = item(Q, 'Cama com cabeceira estofada', '198 × 110 × 98 (base 193 × 47 × 93)')
P(it, 'Cama · base estofada · lateral longa', 193, 44.2, 2, CRU18, 0)
P(it, 'Cama · base estofada · cabeceira e pé da caixa', 89.4, 44.2, 2, CRU18, 0)
P(it, 'Cama · base estofada · travessa interna de travamento', 89.4, 20, 2, CRU15, 0)
P(it, 'Cama · base estofada · sarrafo de apoio do estrado (comprido)', 189.4, 7, 2, CRU15, 0)
P(it, 'Cama · base estofada · sarrafo de apoio do estrado (curto)', 85.8, 7, 2, CRU15, 0)
P(it, 'Cama · base estofada · rodapé recuado 2,8 (comprido)', 185, 2.8, 2, CRU15, 0)
P(it, 'Cama · base estofada · rodapé recuado 2,8 (curto)', 85, 2.8, 2, CRU15, 0)
P(it, 'Cama · cabeceira longa · base de MDF do estofado (recorte ondulado)', 193, 110, 1, CRU18, 0)
P(it, 'Cama · cabeceira lateral · base de MDF do estofado (recorte ondulado)', 93, 110, 1, CRU18, 0)
estofado(it, 193, 63, 1, 'Cama · cabeceira longa (face acima da base)')
estofado(it, 93, 63, 1, 'Cama · cabeceira lateral, face interna (acima da base)')
estofado(it, 193, 47, 1, 'Cama · base, lateral longa aparente')
estofado(it, 93, 47, 1, 'Cama · base, pé')
F(it, 'Cama · cabeceira lateral, verso só em tecido, sem espuma (m linear, rolo de 1,40)', 1.43, 'Tecido do estofado')
F(it, 'Estrado em metalon', 1, 'Estrado em metalon')

# ══ 9 · PAINEL DE MEIA PAREDE ═════════════════════════════════════════════
# Vistas A, B e C: Cancún do piso a 85,2 + filete de 1,8 em Sal Rosa (total 87), "sem perfil metálico" (pedido).
#   parede da janela: 194,7 (da parede esquerda ao revestimento Lume sob a bancada) + faixa atrás da bancada
#                     acima do tampo (31 × 6,6); filete corrido de 225,6;
#   parede A: 169,7 (do revestimento Lume sob a bancada até a ponta da escrivaninha); filete de 167,1;
#   parede esquerda: faixa de ≈ 13 entre a cabeceira lateral da cama e a parede da janela (Vista C).
# Chapa de 18 sobre sarrafos de MDF (sem pinus), painéis de até 120 (emenda na junta).
it = item(Q, 'Painel de meia parede', '194,7 + 169,7 + 13 × 87 (85,2 Cancún + 1,8 Sal Rosa)')
P(it, 'Meia parede · painel Cancún · parede da janela', 85.2, 194.7 / 2, 2, CA18, 2 * 0.852)
P(it, 'Meia parede · painel Cancún · parede da janela, faixa atrás da bancada', 31, 6.6, 1, CA18, 0.31)
P(it, 'Meia parede · painel Cancún · parede A', 85.2, 169.7 / 2, 2, CA18, 2 * 0.852)
P(it, 'Meia parede · painel Cancún · parede esquerda, entre a cama e a janela', 85.2, 13, 1, CA18, 0.85)
P(it, 'Meia parede · sarrafo de fixação', 85.2, 10, 5 + 4 + 1, BR15, 0)
P(it, 'Meia parede · filete Sal Rosa 1,8 · parede da janela', 225.6, 1.8, 1, SR18, 2.26)
P(it, 'Meia parede · filete Sal Rosa 1,8 · parede A', 167.1, 1.8, 1, SR18, 1.67)
P(it, 'Meia parede · filete Sal Rosa 1,8 · parede esquerda', 13, 1.8, 1, SR18, 0.13)
# sem perfil de proteção de piso: o pedido diz "sem perfil metálico" (Dúvida)


# ══════════════════════════════════════════════════════════════════════════
#  BANHEIRO  (folhas 03 a 05 de raquel-banheiro.pdf) — MDF Lume (o projeto diz "Lume Guararapes ULTRA")
# ══════════════════════════════════════════════════════════════════════════

# ══ 10 · GABINETE DO BANHEIRO ═════════════════════════════════════════════
# Planta + Vistas A interna/externa/superior + Vista B: 858 × 600 × 255, suspenso (≈ 17 do piso), sob a bancada de
# pedra (fora). 18 | 137 | 550 | 135 | 18. Colunas laterais com porta inteira e 2 prateleiras (+ horizontal fixa a 6,5
# do topo); centro com testeira fixa de 16,5 (frente da cuba) e 2 portas de 43,5 com 1 prateleira → 5 prateleiras.
# 4 portas, 8 dobradiças (desenhadas). Puxador de porcelana fornecido pela cliente (fora).
it = item(B, 'Gabinete do banheiro', '85,8 × 60 × 25,5')
P(it, 'Gabinete · lateral aparente', 60, 25.5, 2, LU18, 0.855)
P(it, 'Gabinete · base aparente (gabinete suspenso)', 82.2, 25.5, 1, LU18, 0.82)
P(it, 'Gabinete · travessa superior (sob a pedra)', 82.2, 10, 2, BR15, 0)
P(it, 'Gabinete · divisória entre colunas', 58.2, 24, 2, BR15, 0.58)
P(it, 'Gabinete · horizontal fixa a 6,5 do topo · colunas laterais', 13.6, 22, 2, BR15, 0.14)
prat(it, 2, 13.5, 25, BR15, True, 'Prateleira · coluna esquerda')
prat(it, 2, 13.7, 25, BR15, True, 'Prateleira · coluna direita')
prat(it, 1, 55, 25, BR15, True, 'Prateleira · centro')
P(it, 'Gabinete · fundo (com furo do sifão)', 84.2, 58, 1, BR6, 0)
P(it, 'Gabinete · testeira fixa 16,5 · frente da cuba', 55, 16.5, 1, LU18)
P(it, 'Gabinete · porta de giro das colunas laterais', 58.5, 13.6, 2, LU18)
P(it, 'Gabinete · porta de giro do centro', 43.5, 27.5, 2, LU18)
F(it, 'Dobradiça · gabinete (4 portas × 2)', 8, 'Dobradiça Hettich')

# ══ 11 · NICHO DO BANHEIRO ════════════════════════════════════════════════
# Vista B (externa e interna) + Vista A + planta: coluna de 264 × 1665 sobre a bancada, no canto à esquerda do
# espelho, ≈ 14,5 de fundo (planta, escala). São DOIS módulos empilhados (o "36" do meio = duas chapas de 18):
#   · módulo de baixo (aberto, 4 nichos: 168 | 168 | 100 | 130 | 160) → Nicho do banheiro, com o "ponto elétrico
#     reposicionado para utilização" num dos nichos (elétrica, fora);
#   · módulo de cima (porta de 814, puxador passante, 3 prateleiras) → Acabamento do espelho (item 12).
it = item(B, 'Nicho do banheiro', '26,4 × 84,9 × 14,5 ≈ (módulo de baixo da coluna)')
P(it, 'Nicho banheiro · lateral aparente', 84.9, 14.5, 2, LU18, 0.849 + 0.145)
P(it, 'Nicho banheiro · base (sobre a bancada)', 22.8, 14.5, 1, LU18, 0.23)
P(it, 'Nicho banheiro · teto (meia divisória de 36)', 22.8, 14.5, 1, LU18, 0.23)
P(it, 'Nicho banheiro · horizontal fixa que forma os nichos (sem suporte)', 22.8, 13.9, 4, LU18, 0.23)
P(it, 'Nicho banheiro · fundo do nicho aberto (aparece)', 24.6, 83.1, 1, LU6, 0)

# ══ 12 · ACABAMENTO DO ESPELHO · 2 UN ═════════════════════════════════════
# Módulo de cima da coluna (Vista B): 264 × ≈ 816 × 14,5, porta de 814 com puxador passante, 3 prateleiras
# internas (4 vãos de 177). O projeto mostra UMA coluna (o outro lado do espelho é o vidro do box) — Dúvida.
# Interior fechado → Branco TX (regra 21).
it = item(B, 'Acabamento do espelho · 2 un', '26,4 × 81,6 × 14,5 ≈ (projeto: 1 un)')
P(it, 'Acabamento espelho · lateral aparente', 81.6, 14.5, 2, LU18, 0.816 + 0.145)
P(it, 'Acabamento espelho · teto do corpo (no forro, interior fechado)', 22.8, 14.5, 1, BR18, 0)
P(it, 'Acabamento espelho · base do corpo (metade do 36 do meio, interior fechado)', 22.8, 14.5, 1, BR18, 0)
prat(it, 3, 22.8, 14.5, BR15, True, 'Prateleira · acabamento do espelho')
P(it, 'Acabamento espelho · fundo', 24.6, 79.8, 1, BR6, 0)
P(it, 'Acabamento espelho · porta de giro 26,4 × 81,4', 81.4, 26.4, 1, LU18)
F(it, 'Dobradiça · acabamento do espelho', ndob(81.4), 'Dobradiça Hettich')
F(it, 'Puxador passante (peça comprada) · acabamento do espelho', 1, 'Puxador')


# ══ FERRAGENS DE FIXAÇÃO DOS MÓVEIS SUSPENSOS ═════════════════════════════
# ⭐ [Jonathan 12/12/2026] "não deixe de considerar as ferragens em todos".
#   ⚠ PREMISSA: um par de suspensores por módulo suspenso de até 1 m (o gabinete do banheiro lido como suspenso).
_MEUS = [i for i in ITENS if i['amb'] in (Q, B)]
for _nome, _pares in (('Armário aéreo maior', 1), ('Armário aéreo menor · 2 un', 2), ('Mesa de cabeceira', 1),
                      ('Gabinete do banheiro', 1), ('Acabamento do espelho · 2 un', 1)):
    F(next(i for i in _MEUS if i['movel'] == _nome), 'Suspensor de armário (par)', _pares, 'Suspensor de armário')
