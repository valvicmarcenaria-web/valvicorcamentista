# -*- coding: utf-8 -*-
"""CASA RM — lavanderia e hall  [14/12/2026]

Fonte: duas pranchas A4 de DETALHAMENTO DE MARCENARIA, etapa PROJETO
DETALHADO, rev. R00 de 07/12/2026, desenhista Fernanda.
  · AP-RM-LAVAND-DET_MOB-R01 — armário sob bancada da lavanderia
  · DET_MOB-HALL-R00-01      — sapateira do hall

⛔ CLIENTE NOVO. Não é o [656] Ceará nem nenhum projeto já aberto na pasta.

⚠⚠ OS DOIS AMBIENTES TÊM NATUREZAS DIFERENTES, e isso é o que decide o preço:

  LAVANDERIA = RETROFIT. A prancha manda, em vermelho:
      "PREVER APROVEITAMENTO DO ARMÁRIO, COM TROCA DOS GAVETÕES EXISTENTES"
      "PREVER TROCA DAS FITAS DE BORDAS ONDE FOR NECESSÁRIO"
    O corpo FICA. Trocam-se as frentes, as caixas de gaveta, a ferragem e a
    fita onde precisar. Mesma natureza da circulação do Ceará.

  HALL = MÓVEL NOVO. Sapateira suspensa de 135 × 80 × 25, com cantos
    arredondados de raio 15 e quatro portas básculas com frisos verticais.

⛔ O QUE NÃO É ESCOPO
  · a BANCADA da lavanderia — a prancha diz "BANCADA EXECUTADA PELA OBRA".
  · a máquina de lavar, a cuba e os metais.
  · o carimbo exige ART DE EXECUÇÃO conforme NBR 16280 (norma de reforma).
    Isso é taxa de ART + responsável técnico — NÃO está no preço abaixo.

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
BTX  = 'Branco TX'
ERVA = 'Guararapes Erva Mate'
NOG  = 'Duratex Nogueira Caiena'
# ⭐⭐ QUEM ARREDONDA PARA CHAPA INTEIRA E QUEM NÃO
#   No Ceará, com 141 chapas, contar chapa inteira por cor é o certo: cada
#   padrão era comprado para aquele projeto. Aqui são DOIS MÓVEIS, e aplicar
#   a mesma regra ao Branco TX dava 79% de perda — uma chapa inteira de
#   R$ 330 para 0,90 m² de frente.
#   ⛔ Isso não é como a fábrica trabalha. BRANCO TX É CHAPA DE GIRO: está
#     sempre em estoque, e um projeto pequeno sai da sobra. Cobra-se o m².
#   ✅ As CORES ESPECIAIS (Erva Mate, Nogueira Caiena) são compradas para
#     este projeto, e aí sim a chapa inteira entra no custo.
GIRO = {BTX}
PRECO = {
    BTX:  {6: 190.0, 15: 260.0, 18: 330.0},     # Base de Custos
    # ⚠ "Erva Mate" da Guararapes e "Nogueira Caiena" da Duratex não estão na
    #   Base pelo nome. São melamínicos coloridos/amadeirados: entram ao preço
    #   do Melamínico Fosco, que é o piso dessa família. CONFIRMAR NA COMPRA.
    ERVA: {6: 300.0, 15: 500.0, 18: 600.0},
    NOG:  {6: 300.0, 15: 500.0, 18: 600.0},
}
FITA_M = 3.0 + 2.5                      # fita cor + filetagem
FITA_BR = 2.0 + 2.5                     # fita branca + filetagem
CORTE_CH, CORTE_PC = 2.0, 2.5           # regra 10 da casa
CONS = 0.06                             # consumíveis

# ── ferragem ────────────────────────────────────────────────────────────────
CORR_TEL   = 40.0     # corrediça telescópica — Base de Custos
PISTAO_AM  = 30.0     # pistão COM amortecimento — Base de Custos
DOBR_PAD   = 6.0      # dobradiça padrão — Base de Custos
# ★ o NEO45 é perfil de puxador da Neocomponente, embutido entre as frentes.
#   Não está na Base. Arbitrado por metro linear de perfil.
NEO45_M    = 55.0
# ★ canto arredondado de raio 15 em móvel de 25 de profundidade: não se
#   dobra MDF de 18 nesse raio. Sai em bloco usinado ou MDF flexível com
#   enchimento, e leva acabamento próprio. Por canto.
CANTO_R15  = 320.0
# ★ friso vertical usinado na face da porta, por porta
FRISO_PT   = 45.0
# ★ visita de medição e ajuste em corpo existente (como no Ceará)
MEDICAO    = 180.0

PCS, FERR, TER = {}, {}, {}
AMB = {}

def mov(nome, ambiente):
    PCS.setdefault(nome, []); TER.setdefault(nome, 0.0)
    FERR.setdefault(nome, {}); AMB[nome] = ambiente

def a(k, esp, desc, c, l, q=1, fc=2, cor=BTX):
    PCS[k].append((esp, desc, c, l, q, fc, cor))

def f(k, **kw):
    for key, v in kw.items(): FERR[k][key] = FERR[k].get(key, 0) + v

def ter(k, v): TER[k] += v


# ════════════════════════════════════════════════════════════════════════════
# 01 · LAVANDERIA — armário sob bancada · RETROFIT
#   134 de frente × 58 de profundidade × 85 de altura (75 de caixa + 10 de
#   rodapé). Interna e externamente em MDF BRANCO TX.
#   Frentes: 1 BÁSCULA e 1 GAVETA em cima (33,5 cada), 2 GAVETAS embaixo
#   (33,5 cada), em dois módulos de 67.
#   Puxador cava NEO45 (Neocomponente) e sistema de amortecimento.
# ⭐ O CORPO FICA. A prancha manda aproveitar o armário e trocar os gavetões.
# ════════════════════════════════════════════════════════════════════════════
K = 'Troca das frentes e dos gavetões'; mov(K, '01 Lavanderia')
a(K, 18, 'Frente da báscula',        67, 33.5, 1, 4)
a(K, 18, 'Frente de gaveta',         67, 33.5, 3, 4)
# as três caixas de gaveta novas — "troca dos gavetões existentes"
a(K, 15, 'Gaveta · lateral',         52, 15, 6, 1)
a(K, 15, 'Gaveta · frente e fundo',  59, 15, 6, 1)
a(K,  6, 'Gaveta · fundo',           59, 52, 3, 0)
f(K, corr=3, pistao=1, dobr=2)
ter(K, 2*1.34*NEO45_M)      # ★ perfil NEO45 nas duas linhas horizontais
ter(K, MEDICAO)             # ★ medir e ajustar em corpo existente
# ⚠ "trocar as fitas de borda onde for necessário" não tem quantidade na
#   prancha. Entra o perímetro das prateleiras e das laterais aparentes do
#   corpo que fica — estimado, a confirmar na medição.
ter(K, 6.0*FITA_BR)


# ════════════════════════════════════════════════════════════════════════════
# 02 · HALL — sapateira suspensa · MÓVEL NOVO
#   135 de largura × 80 de altura × 25 de profundidade, suspensa.
#   Corpo e portas em MDF GUARARAPES cor ERVA MATE · TAMPO em MDF DURATEX
#   cor NOGUEIRA CAIENA.
#   4 PORTAS BÁSCULAS de 52,5 × 39, com FRISOS VERTICAIS e puxador cava.
#   ⭐ CANTOS ARREDONDADOS R15 nas duas extremidades (planta).
# ════════════════════════════════════════════════════════════════════════════
K = 'Sapateira suspensa do hall'; mov(K, '02 Hall')
a(K, 18, 'Tampo',                   135, 25, 1, 4, NOG)
a(K, 18, 'Base',                    135, 25, 1, 4, ERVA)
a(K, 18, 'Lateral',                  25, 80, 2, 4, ERVA)
a(K, 18, 'Divisória vertical',       25, 78, 1, 1, ERVA)
a(K, 18, 'Divisória horizontal',    105, 25, 1, 1, ERVA)
a(K,  6, 'Fundo',                   135, 80, 1, 0, ERVA)
a(K, 18, 'Porta báscula',          52.5, 39, 4, 4, ERVA)
# o basculante de sapateira carrega a caixa do sapato junto com a frente
a(K, 18, 'Caixa da báscula · fundo', 50, 34, 4, 1, ERVA)
a(K, 18, 'Caixa da báscula · lateral', 23, 34, 8, 1, ERVA)
f(K, pistao=4, dobr=8)
ter(K, 2*CANTO_R15)         # ★ os dois cantos R15
ter(K, 4*FRISO_PT)          # ★ frisos verticais nas quatro portas


# ════════════════════════════════════════════════════════════════════════════
# CUSTO
# ════════════════════════════════════════════════════════════════════════════
MOVEIS = list(PCS)
AMBS   = sorted(set(AMB.values()))
FER    = {'corr': CORR_TEL, 'pistao': PISTAO_AM, 'dobr': DOBR_PAD}


def custos():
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
                 else 2*(c+l)/100*q if fc == 4 else 0.0)
            fita[k]['br' if cor == BTX else 'cor'] += m

    chapas, custo_ce = {}, {}
    for ce, m2 in area_ce.items():
        cor, esp = ce
        if cor in GIRO:                      # material de giro: paga-se o m²
            chapas[ce]   = m2/(CH_M2*APROV)
            custo_ce[ce] = chapas[ce]*PRECO[cor][esp]
        else:                                # cor comprada para o projeto
            chapas[ce]   = math.ceil(m2/(CH_M2*APROV))
            custo_ce[ce] = chapas[ce]*PRECO[cor][esp]

    ch, corte, fer, cdi, fit = {}, {}, {}, {}, {}
    for k in MOVEIS:
        ch[k]    = sum(custo_ce[ce]*m2/area_ce[ce] for ce, m2 in a_mov[k].items())
        corte[k] = (sum(a_mov[k].values())/(CH_M2*APROV)*CORTE_CH
                    + npc[k]*CORTE_PC)
        fer[k]   = sum(FERR[k].get(x, 0)*FER[x] for x in FER)
        fit[k]   = fita[k]['br']*FITA_BR + fita[k]['cor']*FITA_M
        material = (ch[k] + fit[k] + corte[k])*(1 + CONS)
        cdi[k]   = (material + fer[k] + TER[k])*(1 + M.EMBALAGEM)
    return dict(area_ce=area_ce, chapas=chapas, custo_ce=custo_ce, ch=ch,
                fita=fit, corte=corte, fer=fer, cdi=cdi, npc=npc,
                at=sum(area_ce.values()), CD=sum(cdi.values()))


# ⚠ PREMISSAS AINDA NÃO FIXADAS PELO JONATHAN — adotadas as da casa:
#     MC alvo 40% (faixa ideal 35 a 40%)
#     SEM RT e SEM comissão de vendedor  →  base 84,88%
#   Há arquiteta no projeto (a prancha é de escritório, desenhista Fernanda).
#   Se houver RT, o relatório abre a sensibilidade.
RT_ON, VEND_ON = False, False
BASE    = M.base(parcelas=0, rt=RT_ON, vendedor=VEND_ON)
MC_ALVO = 0.40
C = custos()
preco  = lambda custo, mc=None: round(custo/(BASE - (mc or MC_ALVO))/10)*10
PV     = {k: preco(C['cdi'][k]) for k in MOVEIS}
TOTAL  = sum(PV.values())


if __name__ == '__main__':
    W = 92
    print('═'*W)
    print('CASA RM — LAVANDERIA E HALL · LEVANTAMENTO PEÇA A PEÇA')
    print('Duas pranchas A4 · projeto detalhado · rev. R00 de 07/12/2026')
    print(f'base de encargos {BASE*100:.2f}% · SEM RT · SEM comissão de vendedor '
          f'· MC alvo {MC_ALVO:.0%}')
    print('═'*W)

    print('\n■ CHAPA POR COR E ESPESSURA — chapa INTEIRA, como se compra\n')
    print(f'  {"padrão":<28}{"esp":>5}{"m² líq.":>10}{"chapas":>8}{"perda":>8}{"R$":>9}')
    print('  ' + '-'*(28+5+10+8+8+9))
    tch = trs = tm2 = 0
    for ce in sorted(C['area_ce'], key=lambda x: -C['custo_ce'][x]):
        cor, esp = ce; m2, n = C['area_ce'][ce], C['chapas'][ce]
        tag = f'{n:>8.1f}' if cor in GIRO else f'{n:>8.0f}'
        pd_ = '  giro' if cor in GIRO else f'{1-m2/(n*CH_M2):>6.0%}'
        print(f'  {cor[:28]:<28}{esp:>4}mm{m2:>10.2f}{tag}'
              f'{pd_:>8}{br(C["custo_ce"][ce]):>9}')
        tch += n; trs += C['custo_ce'][ce]; tm2 += m2
    print('  ' + '-'*(28+5+10+8+8+9))
    print(f'  {"TOTAL":<33}{tm2:>10.2f}{tch:>8.1f}{"":>8}{br(trs):>9}')
    esp_ = [ce for ce in C['area_ce'] if ce[0] not in GIRO]
    nesp = sum(C['chapas'][ce] for ce in esp_)
    mesp = sum(C['area_ce'][ce] for ce in esp_)
    print(f'\n  ⚠ Das {tch:.0f} chapas, {nesp:.0f} são de COR ESPECIAL comprada '
          f'para este projeto,\n    e usam {mesp:.2f} m² dos {nesp*CH_M2:.2f} '
          f'que vêm na chapa ({1-mesp/(nesp*CH_M2):.0%} de sobra).')
    print(f'    O Branco TX sai do estoque e entra por m², não por chapa.')
    print(f'\n  ⭐ O PIOR CASO É O TAMPO: 0,34 m² de Nogueira Caiena consomem '
          f'uma chapa\n    inteira de R$ 600 — 93% vira sobra. '
          f'SE A CASA RM TIVER OUTRO MÓVEL\n    NESSA COR, juntar a compra '
          f'tira esse peso daqui.')

    print(f'\n■ ITEM A ITEM\n')
    print(f'  {"item":<40}{"chapa":>9}{"fita":>8}{"ferr.":>8}{"terc.":>9}'
          f'{"CUSTO":>9}{"PREÇO":>10}')
    print('  ' + '-'*(40+9+8+8+9+9+10))
    for k in MOVEIS:
        print(f'  {AMB[k][:3]} {k[:35]:<36}{br(C["ch"][k]):>9}{br(C["fita"][k]):>8}'
              f'{br(C["fer"][k]):>8}{br(TER[k]):>9}{br(C["cdi"][k]):>9}'
              f'{br(PV[k]):>10}')
    print('  ' + '-'*(40+9+8+8+9+9+10))
    print(f'  {"TOTAL":<40}{br(sum(C["ch"].values())):>9}'
          f'{br(sum(C["fita"].values())):>8}{br(sum(C["fer"].values())):>8}'
          f'{br(sum(TER.values())):>9}{br(C["CD"]):>9}{br(TOTAL):>10}')

    print(f'\n■ A NATUREZA DE CADA AMBIENTE\n')
    for k in MOVEIS:
        tipo = ('RETROFIT · o corpo fica' if '01' in AMB[k]
                else 'MÓVEL NOVO · do zero')
        print(f'  {AMB[k]:<16}{tipo:<26}{br(PV[k]):>9}')

    print(f'\n■ SENSIBILIDADE — MC e RT\n')
    print(f'  {"":<22}{"MC 35%":>12}{"MC 38%":>12}{"MC 40%":>12}')
    print('  ' + '-'*(22+12+12+12))
    for nome, rt in (('sem RT (adotado)', False), ('com RT de 10%', 0.10)):
        b = M.base(parcelas=0, rt=rt, vendedor=False)
        linha = [sum(round(C['cdi'][k]/(b - m)/10)*10 for k in MOVEIS)
                 for m in (0.35, 0.38, 0.40)]
        marca = ' ←' if rt is False else ''
        print(f'  {nome:<22}' + ''.join(f'{br(v):>12}' for v in linha) + marca)
    print(f'\n  ⚠ Há escritório de arquitetura no projeto. Se houver RT, ela não')
    print(f'    cabe dentro deste preço: a base cai de {M.base(rt=False,vendedor=False)*100:.2f}% '
          f'para {M.base(rt=0.10,vendedor=False)*100:.2f}%.')

    print(f'\n■ O QUE PRECISA SER DEFINIDO ANTES DE ENVIAR\n')
    for i, t in enumerate((
        'TEM RT? A prancha é de escritório, com desenhista. Sem saber, o preço\n'
        '     está sem RT — e RT não entra depois sem mexer no preço.',
        'MC alvo: adotei 40%, o topo da faixa ideal da casa.',
        'MDF GUARARAPES ERVA MATE e DURATEX NOGUEIRA CAIENA não estão na Base\n'
        '     pelo nome. Entram ao preço do Melamínico Fosco. CONFIRMAR NA COMPRA.',
        'O puxador NEO45 da Neocomponente precisa de cotação — arbitrei por metro.',
        'Os CANTOS R15 da sapateira: confirmar se é bloco usinado ou MDF\n'
        '     flexível com enchimento. Muda o custo e o prazo.',
        'A LAVANDERIA É RETROFIT. O preço pressupõe que o corpo está em\n'
        '     esquadro e aproveitável. MEDIÇÃO NO LOCAL ANTES DE FECHAR.',
        'ART de execução conforme NBR 16280, que o carimbo exige, NÃO está no\n'
        '     preço. É taxa de ART mais responsável técnico.',
        'Frete e montagem não estão no preço.'), 1):
        print(f'  {i}. {t}')

    print(f'\n■ ★ PREÇOS ARBITRADOS\n')
    for t, v in (('perfil de puxador NEO45 Neocomponente (m)', NEO45_M),
                 ('canto arredondado R15, por canto',          CANTO_R15),
                 ('frisos verticais usinados, por porta',      FRISO_PT),
                 ('visita de medição em corpo existente',      MEDICAO)):
        print(f'  ★ {t:<48} R$ {br(v):>7}')

    print(f'\n{"═"*W}')
    print(f'  LAVANDERIA R$ {br(PV["Troca das frentes e dos gavetões"]):>7}   '
          f'HALL R$ {br(PV["Sapateira suspensa do hall"]):>7}   '
          f'TOTAL R$ {br(TOTAL):>8}')
    print(f'  custo direto R$ {br(C["CD"])} · MC conferida '
          f'{M.mc(TOTAL, C["CD"], 0, RT_ON, VEND_ON):.1%} · {tch} chapas')
    print('═'*W)
