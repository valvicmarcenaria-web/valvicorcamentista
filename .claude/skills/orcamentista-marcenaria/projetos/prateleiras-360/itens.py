# -*- coding: utf-8 -*-
"""TRÊS PRATELEIRAS DE 3,60 m COM LED  [15/12/2026]

Fonte: desenho cotado enviado pelo Jonathan + as medidas por escrito:
  "Medidas de cada Prateleira: 3,60m comprimento · 30cm largura · 5cm espessura.
   A prateleira terá fita de Led por baixo. Precisa de uma cava embaixo pra
   encaixe da fita."

O desenho mostra TRÊS prateleiras iguais sobre TRÊS montantes verticais,
num conjunto de 360 de largura por 79 de altura.

⚠⚠ AS COTAS DO DESENHO NÃO FECHAM — vale dizer antes de orçar:
  · horizontais: 51 + 3 + 148 + 5 + 148 + 5 + 5 = 365, e a cota geral diz 360.
  · verticais: 3 prateleiras de 5 mais dois vãos de 35 = 85, e a cota geral
    diz 79. Para fechar em 79, os vãos são de 32, não de 35.
  Adotadas as COTAS GERAIS (360 e 79), que são as que o cliente vê. Confirmar.

⭐⭐ O ACHADO QUE RESOLVE A EMENDA
  A prateleira tem 3,60 m e a chapa da casa tem 2,75 m: emenda OBRIGATÓRIA.
  Das três posições de montante, só a do meio (202 cm) parte a peça em dois
  pedaços que cabem na chapa — 204,5 e 155,5. E a emenda fica ESCONDIDA ATRÁS
  DO MONTANTE.
  ⛔ Isso importa porque o LED é rasante por baixo: luz rasante denuncia
    emenda no meio do vão. Atrás do montante, ela some.

⛔ O QUE PRECISA SER DEFINIDO (ver o fim do relatório)
  · de quem é o projeto — não há cliente nem ambiente informados.
  · os MONTANTES são de MDF ou METÁLICOS? No desenho são escuros e finos.
    Orçado em MDF; o adicional em metal está calculado à parte.
  · o acabamento do MDF.
  · como o conjunto se fixa: parede, piso-teto ou embutido?

★ = preço arbitrado por mim. Listado no fim.
"""
import importlib.util, math, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('motor_mc', P/'motor_mc.py')
M = importlib.util.module_from_spec(spec); sys.modules['motor_mc'] = M
spec.loader.exec_module(M)
br = lambda v: f'{v:,.0f}'.replace(',', '.')

# ── geometria ───────────────────────────────────────────────────────────────
N_PRAT   = 3
COMP     = 360.0      # comprimento de cada prateleira
LARG     = 30.0       # largura (profundidade)
ESP      = 5.0        # espessura do conjunto montado
ALT      = 79.0       # altura total do conjunto
MONT     = [(51.0, 3.0), (202.0, 5.0), (355.0, 5.0)]   # posição e largura

# ── bases de custo ──────────────────────────────────────────────────────────
CH_M2, APROV = 2.75*1.85, 0.80
COR, BTX = 'Melamínico Fosco amadeirado', 'Branco TX'
PRECO = {COR: {15: 500.0, 18: 600.0}, BTX: {15: 260.0, 18: 330.0}}
FITA_M   = 3.0 + 2.5
CORTE_CH, CORTE_PC = 2.0, 2.5
CONS     = 0.06
# ⚠ O LED da Base (R$ 150/m) é fita + PERFIL DE ALUMÍNIO + usinagem. O pedido
#   fala em CAVA para encaixe da fita, que é outra coisa: sem perfil, a fita
#   entra no próprio rasgo do MDF. Orçado COM perfil, que é o que dura e o que
#   não deixa o ponto de luz aparecer; o relatório abre o quanto cai sem ele.
# ★ sem perfil: fita + fonte + a cava usinada
LED_M      = 150.0
LED_M_CAVA = 90.0
# ★ a emenda de topo de uma peça de 3,60: usinagem de encaixe, cavilha e
#   colagem em prensa, por emenda
EMENDA   = 85.0
# ★ se os montantes forem METAL: metalon 30 × 50 pintado, com sapata e solda,
#   por metro linear
METAL_M  = 190.0

PCS, TER = [], 0.0

def a(esp, desc, c, l, q=1, fc=2, cor=COR):
    PCS.append((esp, desc, c, l, q, fc, cor))

# ── a prateleira: caixa de 5 cm ─────────────────────────────────────────────
# tampo 18 + enchimento 15 + fundo 18 = 51 mm ≈ 5 cm.
# A peça de 3,60 sai em DOIS pedaços, com a emenda atrás do montante do meio.
for n in range(N_PRAT):
    for face in ('Tampo', 'Fundo'):
        a(18, f'{face} · trecho maior',  204.5, LARG, 1, 1)
        a(18, f'{face} · trecho menor',  155.5, LARG, 1, 1)
    a(18, 'Testeira frontal',            COMP, ESP, 1, 2)
    a(18, 'Testeira traseira',           COMP, ESP, 1, 2)
    a(18, 'Testeira lateral',            LARG, ESP, 2, 4)
    # enchimento interno, em Branco TX: não aparece
    a(15, 'Longarina de enchimento',     COMP, 4, 2, 0, BTX)
    a(15, 'Travessa de enchimento',    LARG-4, 4, 9, 0, BTX)

# ── os montantes: caixa com a mesma profundidade da prateleira ──────────────
for pos, larg in MONT:
    a(18, f'Montante {pos:.0f} · face',  ALT, LARG, 2, 1)
    a(18, f'Montante {pos:.0f} · testeira', ALT, larg, 2, 2)

# ── terceiros e usinagem ────────────────────────────────────────────────────
TER += N_PRAT*COMP/100*LED_M          # LED por baixo de cada prateleira
TER += N_PRAT*2*EMENDA                # ★ 2 emendas por prateleira (tampo e fundo)


# ════════════════════════════════════════════════════════════════════════════
# CUSTO
# ════════════════════════════════════════════════════════════════════════════
def custos():
    area, fita, npc = {}, 0.0, 0
    for esp, d, c, l, q, fc, cor in PCS:
        area[(cor, esp)] = area.get((cor, esp), 0.0) + c/100*l/100*q
        npc += q
        fita += (c/100*q if fc == 1 else 2*c/100*q if fc == 2
                 else 2*(c+l)/100*q if fc == 4 else 0.0)
    chapas   = {ce: math.ceil(m2/(CH_M2*APROV)) for ce, m2 in area.items()}
    custo_ce = {ce: n*PRECO[ce[0]][ce[1]] for ce, n in chapas.items()}
    ch    = sum(custo_ce.values())
    corte = sum(area.values())/(CH_M2*APROV)*CORTE_CH + npc*CORTE_PC
    mat   = (ch + fita*FITA_M + corte)*(1 + CONS)
    return dict(area=area, chapas=chapas, custo_ce=custo_ce, ch=ch, fita=fita,
                corte=corte, npc=npc, at=sum(area.values()),
                CD=(mat + TER)*(1 + M.EMBALAGEM), mat=mat)


# ⚠ PREMISSAS NÃO FIXADAS — adotadas as da casa:
#     MC alvo 40% · SEM RT · SEM comissão de vendedor  →  base 84,88%
RT_ON, VEND_ON = False, False
BASE    = M.base(parcelas=0, rt=RT_ON, vendedor=VEND_ON)
MC_ALVO = 0.40
C       = custos()
preco   = lambda cd, mc=None: round(cd/(BASE - (mc or MC_ALVO))/10)*10
TOTAL   = preco(C['CD'])
# o adicional se os montantes forem metálicos, em vez de MDF
M_MDF   = sum(c/100*l/100*q*PRECO[cor][esp]/(CH_M2*APROV)
              for esp, d, c, l, q, fc, cor in PCS if d.startswith('Montante'))
M_METAL = sum(ALT/100*METAL_M for _ in MONT)


if __name__ == '__main__':
    W = 88
    print('═'*W)
    print('TRÊS PRATELEIRAS DE 3,60 m COM LED POR BAIXO')
    print(f'{N_PRAT} prateleiras de {COMP:.0f} × {LARG:.0f} × {ESP:.0f} · '
          f'{len(MONT)} montantes · conjunto de {COMP:.0f} × {ALT:.0f}')
    print(f'base {BASE*100:.2f}% · SEM RT · MC alvo {MC_ALVO:.0%}')
    print('═'*W)

    print('\n■ CHAPA\n')
    print(f'  {"padrão":<32}{"esp":>5}{"m²":>9}{"chapas":>8}{"perda":>8}{"R$":>9}')
    print('  ' + '-'*(32+5+9+8+8+9))
    for ce in sorted(C['area'], key=lambda x: -C['custo_ce'][x]):
        cor, esp = ce; m2, n = C['area'][ce], C['chapas'][ce]
        print(f'  {cor[:32]:<32}{esp:>4}mm{m2:>9.2f}{n:>8}'
              f'{1-m2/(n*CH_M2):>7.0%}{br(C["custo_ce"][ce]):>9}')
    print('  ' + '-'*(32+5+9+8+8+9))
    print(f'  {"TOTAL":<37}{C["at"]:>9.2f}{sum(C["chapas"].values()):>8}'
          f'{"":>8}{br(C["ch"]):>9}')

    print('\n■ O CUSTO\n')
    for t, v in (('chapa', C['ch']), (f'fita · {C["fita"]:.1f} m', C['fita']*FITA_M),
                 (f'corte · {C["npc"]} peças', C['corte']),
                 (f'consumíveis {CONS:.0%}', C['mat']/(1+CONS)*CONS),
                 (f'LED · {N_PRAT*COMP/100:.1f} m a R$ {LED_M:.0f}/m',
                  N_PRAT*COMP/100*LED_M),
                 (f'★ emendas · {N_PRAT*2} a R$ {EMENDA:.0f}', N_PRAT*2*EMENDA),
                 (f'embalagem {M.EMBALAGEM:.0%}',
                  (C['mat']+TER)*M.EMBALAGEM)):
        print(f'  {t:<40}{br(v):>10}')
    print('  ' + '-'*50)
    print(f'  {"CUSTO DIRETO":<40}{br(C["CD"]):>10}')
    print(f'\n  {"PREÇO · MC 40%":<40}{br(TOTAL):>10}')
    print(f'  {"por prateleira":<40}{br(TOTAL/N_PRAT):>10}')

    print('\n■ O LED: COM PERFIL OU SÓ NA CAVA?\n')
    print(f'  O pedido fala em "cava embaixo pra encaixe da fita". A Base de')
    print(f'  Custos cota o LED a R$ {LED_M:.0f}/m COM perfil de alumínio.')
    dl  = N_PRAT*COMP/100*(LED_M - LED_M_CAVA)
    cd3 = C['CD'] - dl*(1+M.EMBALAGEM)
    print(f'\n  com perfil de alumínio (adotado) ...... {br(TOTAL):>8}')
    print(f'  ★ só a cava, fita e fonte ............. {br(preco(cd3)):>8}'
          f'   (−{1-preco(cd3)/TOTAL:.0%})')
    print(f'\n  ⚠ Sem perfil a fita fica exposta no rasgo: pega poeira, e o ponto')
    print(f'    de luz aparece quando se olha de baixo. Com {N_PRAT*COMP/100:.1f} m de')
    print(f'    LED rasante, essa diferença se vê.')

    print('\n■ SE OS MONTANTES FOREM METÁLICOS\n')
    print(f'  os 3 montantes em MDF custam .......... {br(M_MDF):>8}')
    print(f'  ★ em metalon 30×50 pintado ............ {br(M_METAL):>8}')
    cd2 = C['CD'] + (M_METAL - M_MDF)*(1+CONS)*(1+M.EMBALAGEM)
    print(f'  diferença no custo .................... {br(cd2-C["CD"]):>8}')
    print(f'  PREÇO com montante metálico ........... {br(preco(cd2)):>8}'
          f'   (+{preco(cd2)/TOTAL-1:.0%})')

    print('\n■ SENSIBILIDADE\n')
    print(f'  {"":<20}{"MC 35%":>12}{"MC 38%":>12}{"MC 40%":>12}')
    print('  ' + '-'*(20+12+12+12))
    for nome, rt in (('sem RT (adotado)', False), ('com RT de 10%', 0.10)):
        b = M.base(parcelas=0, rt=rt, vendedor=False)
        print(f'  {nome:<20}' + ''.join(
            f'{br(round(C["CD"]/(b-m)/10)*10):>12}' for m in (0.35, 0.38, 0.40))
            + ('  ←' if rt is False else ''))

    print('\n■ O QUE PRECISA SER DEFINIDO\n')
    for i, t in enumerate((
        'DE QUEM É O PROJETO? Não há cliente, ambiente nem obra no desenho.',
        'OS MONTANTES SÃO DE MDF OU DE METAL? No desenho são escuros e finos.\n'
        '     Orçado em MDF; o adicional em metal está acima.',
        'O ACABAMENTO DO MDF — orçado no Melamínico Fosco amadeirado, que é o\n'
        '     que a textura do desenho sugere.',
        'AS COTAS DO DESENHO NÃO FECHAM: as horizontais somam 365 contra 360,\n'
        '     e as verticais 85 contra 79. Adotadas as cotas gerais.',
        'COMO O CONJUNTO SE FIXA? Parede, piso-teto ou embutido? Uma prateleira\n'
        '     de 3,60 m carregada pede âncora dimensionada — e isso muda o preço.',
        'A EMENDA fica atrás do montante do meio, e é a única posição em que os\n'
        '     dois pedaços cabem na chapa. Se o montante sair do lugar, a emenda\n'
        '     aparece no meio do vão, com o LED rasante por cima dela.',
        'RT, prazo, pagamento, frete e montagem.'), 1):
        print(f'  {i}. {t}')

    print('\n■ ★ PREÇOS ARBITRADOS\n')
    print(f'  ★ emenda de topo com encaixe e prensa, por emenda .... R$ {br(EMENDA):>5}')
    print(f'  ★ metalon 30×50 pintado com sapata, por metro ........ R$ {br(METAL_M):>5}')
    print(f'  ★ LED sem perfil — fita, fonte e a cava, por metro ... R$ {br(LED_M_CAVA):>5}')

    print(f'\n{"═"*W}')
    print(f'  PREÇO R$ {br(TOTAL)}  ·  custo direto R$ {br(C["CD"])}  ·  '
          f'MC {M.mc(TOTAL, C["CD"], 0, RT_ON, VEND_ON):.1%}')
    print('═'*W)
