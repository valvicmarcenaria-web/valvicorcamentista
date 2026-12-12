# -*- coding: utf-8 -*-
"""PEDIDOS (Raquel, Sandra, Attos, Alexandre e Gisele) — base do levantamento de insumos  [12/12/2026]
Cada ambiente mora num módulo `_lev_<ambiente>.py`, que faz `from base import *` e chama item(), P(), F()...
⛔ Cores: as constantes abaixo são as da casa; cada módulo acrescenta as cores do projeto que ler
   (ex.: K = 'MDF <Padrão> <Fabricante?> 18'), sempre no formato 'MDF <nome> <espessura>'.
"""
ITENS = []
AM15, AM18 = 'MDF Areia Matt 15', 'MDF Areia Matt 18'
CH15, CH18 = 'MDF Carvalho Hanover 15', 'MDF Carvalho Hanover 18'
TI18 = 'MDF Titânio 18'
FR15, FR18 = 'MDF Frapê 15', 'MDF Frapê 18'
VJ15 = 'MDF Verde Jade 15'
BR15, BR18, BR6 = 'MDF Branco TX 15', 'MDF Branco TX 18', 'MDF Branco TX 6'


def item(amb, movel, medida, linha=True):
    d = dict(amb=amb, movel=movel, medida=medida, pecas=[], ferr=[], m2=[])
    ITENS.append(d); return d


def P(it, nome, c, l, q, k, fita=None):
    if fita is None: fita = 2 * (c + l) / 100          # padrão: as quatro arestas
    it['pecas'].append((nome, c, l, q, k, fita))


def F(it, nome, q, k): it['ferr'].append((nome, q, k))
def M2(it, nome, c, l, q, k): it['m2'].append((nome, c, l, q, k))


def ndob(a): return 2 if a <= 90 else 3 if a <= 160 else 4 if a <= 200 else 5


def puxador(it, larg, tipo):
    """chanfrado e cava: usinagem por metro de frente · espaçado: nada (é a folga)"""
    if tipo in ('chanfrado', 'cava'):
        F(it, f'Puxador {tipo} usinado (m)', round(larg / 100, 2), 'Cava usinada')


def caixa(it, L, A, P_, ext, ndiv=0, base_ext=False, topo_ext=False, lat_ext=2, fundo=True):
    """Caixaria: laterais aparentes na cor, divisórias, base e teto em Branco."""
    P(it, 'Lateral aparente', A, P_, lat_ext, ext, (A + P_) / 100) if lat_ext else None
    if lat_ext < 2: P(it, 'Lateral de encosto', A, P_, 2 - lat_ext, BR15, A / 100)
    if ndiv: P(it, 'Divisória', A - 3, P_ - 1, ndiv, BR15, (A - 3) / 100)
    P(it, 'Base', L - 3, P_, 1, ext if base_ext else BR15, (L - 3) / 100)
    P(it, 'Teto', L - 3, P_, 1, ext if topo_ext else BR15, (L - 3) / 100)
    if fundo: P(it, 'Fundo', L - 2, A - 2, 1, BR6, 0)


def giro(it, n, l, a, mat, pux='chanfrado'):
    P(it, 'Porta de giro', a, l, n, mat)
    F(it, 'Dobradiça', ndob(a) * n, 'Dobradiça Hettich')
    for _ in range(n): puxador(it, l, pux)


def gavetas(it, n, l, a, prof, frente, pux='chanfrado', nome='Gaveta'):
    li = l - 6.6
    P(it, f'{nome} · frente', l, a, n, frente)
    P(it, f'{nome} · lateral da caixa', prof - 5, a - 5, 2 * n, BR15, (prof - 5) / 100)
    P(it, f'{nome} · frente e traseira', li, a - 5, 2 * n, BR15, li / 100)
    P(it, f'{nome} · fundo', li + 1, prof - 6, n, BR6, 0)
    F(it, f'Corrediça · {nome.lower()}', n, 'Corrediça Hettich')
    for _ in range(n): puxador(it, l, pux)


def bascula_baixo(it, l, a, mat):
    P(it, 'Báscula (abre para baixo)', l, a, 1, mat)
    F(it, 'Dobradiça', 2, 'Dobradiça Hettich'); F(it, 'Pistão a gás', 2, 'Pistão com amortecimento')
    puxador(it, l, 'chanfrado')


def prat(it, n, vao, prof, k=BR15, suporte=True, nome='Prateleira', fita=None):
    """Prateleira solta: regra 2 (R$ 6,50 o conjunto de 4 suportes, POR PRATELEIRA) e regra 4
    (alma de aço acima de 1,20 m) saem daqui, sem declarar. Fixa cavilhada / que forma nicho: suporte=False."""
    P(it, nome, vao - 0.4, prof - 3, n, k, vao / 100 if fita is None else fita)
    if suporte: F(it, f'{nome} · suporte (conjunto de 4)', n, 'Suporte de prateleira')
    if vao > 120: F(it, f'{nome} · alma de aço', n, 'Alma de aço')


def prat_grossa(it, n, L, prof, mat, led=True, invis=True):
    """Prateleira de 5 de espessura: duas faces de 15 + frente e topos, meia esquadria."""
    P(it, 'Prateleira grossa · face', L, prof, 2 * n, mat, 0)
    P(it, 'Prateleira grossa · frente e topos', L + 2 * prof, 5, n, mat, 2 * (L + 2 * prof) / 100)
    P(it, 'Prateleira grossa · enchimento', L, 10, n, BR15, 0)
    if invis: F(it, 'Fixação invisível (un)', n * max(2, round(L / 50)), 'Fixação invisível')
    if led:
        F(it, 'LED sob a prateleira (m)', round(n * L / 100, 2), 'LED conjunto')


def painel(it, L, A, mat, nome='Painel de parede'):
    """Painel na parede: chapa de 18 na cor + sarrafos de fixação a cada 60."""
    import math
    fl = math.ceil(L / 120)
    P(it, nome, A, L / fl, fl, mat, 2 * A / 100)
    P(it, 'Sarrafo de fixação', A, 10, math.ceil(L / 60) + 1, BR15, 0)
    F(it, 'Perfil de alumínio na base (m)', round(L / 100, 2), 'Perfil de proteção de piso')


def porta_passagem(it, l, a, mat, tipo):
    """Folha de passagem no painel: duas chapas de 18 (frente na cor, costas em
    Branco) + o kit. ⚠ PREMISSA: costas em Branco TX."""
    P(it, f'Porta {tipo} · face', a, l, 1, mat)
    P(it, f'Porta {tipo} · contraface', a, l, 1, BR18)
    F(it, 'Puxador cava (m)', round(a / 100 * 0.3, 2), 'Cava usinada')
    F(it, f'Kit de porta de {tipo} de passagem', 1,
      'Kit porta de correr de passagem' if tipo == 'correr' else 'Kit porta de giro embutida')


def soculo(it, L, prof):
    P(it, 'Sóculo · estrutura (frente é pedra)', L, 12, 2, BR15, 0)
    P(it, 'Sóculo · travessa', prof - 13, 12, max(2, round(L / 60) + 1), BR15, 0)


def gaveteiro_roupeiro(it, n, l, prof, mat, a=18):
    gavetas(it, n, l, a, prof, mat, pux='espaçado')




def ripado(it, L, A, mat, ripa=3, vao=2, base=True, nome='Ripado'):
    """Ripas de MDF 18 sobre base: ripa de face `ripa`, vão `vao`."""
    n = int(L // (ripa + vao)) + 1
    if base: P(it, f'{nome} · base', A, L, 1, mat, 0)
    P(it, f'{nome} · ripas', A, ripa, n, mat, 2 * A / 100)
    F(it, f'{nome} · usinagem das ripas (un)', n, 'Usinagem de ripa')


def almofadar(it, n):
    F(it, 'Usinagem de frente almofadada (un)', n, 'Usinagem almofadada')


def pux(it, n, k='Puxador Zen Design'):
    F(it, 'Puxador (peça)', n, k)


def interno(it, larg, prof=57, prat=0, cab=0, gav=(), sap=0, sap_larg=None, calc=0, frente=None, k=BR15):
    if prat:
        P(it, 'Prateleira / maleiro', larg, prof, prat, BR18 if larg > 70 else k, larg / 100)
        F(it, 'Prateleira / maleiro · suporte', prat, 'Suporte de prateleira')
        if larg > 120: F(it, 'Prateleira / maleiro · alma de aço', prat, 'Alma de aço')
    if cab: F(it, 'Cabideiro metálico', cab, 'Cabideiro')
    for a, l in gav: gavetas(it, 1, l, a, prof - 2, frente or k, pux='espaçado')
    if sap:
        P(it, 'Sapateira', sap_larg or larg, prof - 12, sap, k, (sap_larg or larg) / 100)
        F(it, 'Corrediça · sapateira', sap, 'Corrediça Hettich')
    if calc: F(it, 'Calceiro', calc, 'Calceiro')


def pes(it, n=1): F(it, 'Pés de serralheria (jogo)', n, 'Pé metálico')


def led(it, m, fonte=None):
    """Fita de LED 110 V com perfil, por metro. ⭐ [Jonathan 11/12/2026] "LED não usamos fonte, a fita já é 110 V"
    — nunca lançar fonte (o argumento `fonte` fica só para não quebrar chamadas antigas)."""
    F(it, 'Fita de LED 110 V (m)', m, 'LED conjunto')


# ── helpers da casa (vindos dos quartos Larissa e Rafael) ────────────────────────────────────────────────
def bascula(it, l, a, mat, pux=None):
    """Báscula: articulador Blum HK-xs [Jonathan 04/08/2026], não pistão. Sem dobradiça (o HK-xs articula)."""
    P(it, 'Báscula', a, l, 1, mat)
    F(it, 'Articulador Blum HK-xs (conjunto)', 1, 'Articulador Blum HK-xs')
    if pux == 'slim': F(it, 'Puxador Slim Prata', 1, 'Puxador Slim Prata')
    elif pux in ('cava', 'chanfrado'): puxador(it, l, pux)


def slim(it, n):
    """Puxador Slim Prata APLICADO [Jonathan 04/08/2026] — não é cava usinada."""
    F(it, 'Puxador Slim Prata', n, 'Puxador Slim Prata')


def piso(it, metros):
    """Regra 6: perfil de proteção em todo painel/móvel que toca o piso, extensão linear da frente."""
    F(it, 'Perfil de proteção de piso (m)', round(metros, 2), 'Perfil de proteção de piso')


def sapateira(it, n, larg, prof, mat=None):
    """Sapateira DESLIZANTE em corrediça [Jonathan 04/08/2026] — não leva suporte de prateleira (regra 18)."""
    P(it, 'Sapateira deslizante', larg, prof, n, mat or BR15, larg / 100)
    F(it, 'Corrediça · sapateira', n, 'Corrediça Hettich')



# ── estofado em insumos [Jonathan 12/12/2026] ─────────────────────────────
#   "não deixe de considerar ... metragem de tecido e espuma, a espuma é D33 de 45mm"
TECIDO_LARG = 140.0     # cm · largura comercial do rolo (premissa da casa)
DOBRA = 10.0            # cm · o tecido dá a volta na espuma e grampeia atrás, em cada lado


def estofado(it, c, l, q=1, nome='Estofado'):
    """Face estofada de c × l cm: espuma D33 45 mm em m² e tecido em metro linear.
    O tecido é cortado em peças de (c + 2·(4,5 + dobra)) × (l + 2·(4,5 + dobra)), encaixadas no rolo de 1,40."""
    import math
    M2(it, f'{nome} · espuma D33 45 mm', c, l, q, 'Espuma D33 45 mm')
    tc, tl = c + 2 * (4.5 + DOBRA), l + 2 * (4.5 + DOBRA)
    # melhor encaixe no rolo: quantas peças cabem na largura, em cada orientação
    best = None
    for a, b_ in ((tc, tl), (tl, tc)):          # a = medida atravessada no rolo
        if a <= TECIDO_LARG:
            porfaixa = int(TECIDO_LARG // a)
            m = math.ceil(q / porfaixa) * b_ / 100
        else:                                   # peça maior que o rolo: emenda
            m = math.ceil(a / TECIDO_LARG) * q * b_ / 100
        best = m if best is None else min(best, m)
    F(it, f'{nome} · tecido (m linear, rolo de 1,40)', round(best * 1.10, 2), 'Tecido do estofado')
