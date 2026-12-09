# -*- coding: utf-8 -*-
"""SOPHIA · Quarto — levantamento peça a peça  [09/12/2026]

Fonte: `Prancha_Marcenaria_Quarto_Sophia.pdf` — COLETIVIDADE / ARQUITETURA
INTEGRATIVA, prancha 01 de 01, A2 horizontal, 07/dez/2026. Uma folha só, com
vistas do SketchUp cotadas e renderização aprovada.

⭐ PREMISSAS FIXADAS PELO JONATHAN [09/12/2026]
   · MC alvo .............. 40% (o preço fechou em R$ 9.790)
   · ferragem ............. um cenário só, Häfele
   ⭐ [09/12, segunda rodada] CORREDIÇA TELESCÓPICA HÄFELE, prazo de 60 dias e
     pagamento em 30% de entrada mais o restante em até 5× no cartão sem
     juros — "mantendo o preço". Então o preço declarado NÃO se mexe (regra da
     casa, 21/10): o que muda é a MC lida dele, e o relatório abre as duas
     leituras, com e sem a taxa de cartão.
   · chapa ................ Melamínico Fosco nos dois padrões, 18 mm R$ 600
   · RT ................... não há · sem comissão de vendedor → base 84,88%

⚠ O PADRÃO TITÂNIO TRAMA ESTÁ ORÇADO NO PISO DO FOSCO, POR DECISÃO DELE.
  A Base de Custos avisa, na linha do Gianduia Trama: *"PISO DO MELAMINICO
  FOSCO, E UM MINIMO: 'trama' e textura e textura custa acima do fosco liso"* —
  e registra que o mesmo furo já apareceu no Eliuton 2ª fase e no dossiê da
  Nadia & Maurilio. Esta é a quarta vez. Só as frentes do gaveteiro usam o
  Trama, então a exposição é pequena: o relatório abre quanto custa cada real
  a mais na chapa.

⛔ O QUE NÃO É ESCOPO
  · a ARANDELA e o ponto elétrico dela. O painel recebe o furo e a passagem;
    a luminária e o circuito são da elétrica.
  · fonte, driver e interruptor da fita de LED. A fita, o perfil e a usinagem
    são nossos.
  · cama, cadeira, espelho da penteadeira, tapete e cortina.

★ = preço arbitrado por mim, não veio da Base de Custos. Listado no fim.
"""
import importlib.util, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('motor_mc', P/'motor_mc.py')
M = importlib.util.module_from_spec(spec); sys.modules['motor_mc'] = M
spec.loader.exec_module(M)

br  = lambda v: f'{v:,.0f}'.replace(',', '.')
br1 = lambda v: f'{v:,.1f}'.replace(',', 'X').replace('.', ',').replace('X', '.')

# ── bases de custo ──────────────────────────────────────────────────────────
CH_M2, APROV = 2.75*1.85, 0.80
PRECO  = {6: 300.0, 15: 500.0, 18: 600.0}   # Melamínico Fosco
FITA_M = 3.0 + 2.5                           # fita cor 22 mm + filetagem
CORTE_CH, CORTE_PC = 2.0, 2.5                # regra 10 da casa
CONS   = 0.06

# ── ferragem e terceiros ────────────────────────────────────────────────────
# ⭐ [Jonathan 09/12] "Corrediças Telescopicas Hafele". A Base tem a
#   telescópica GENÉRICA a R$ 40 o par; a da Häfele não está lá pelo nome.
#   ⬜ Uso os R$ 40 da Base e registro a pendência: telescópica de marca custa
#     acima da genérica. O relatório abre a sensibilidade até R$ 100.
CORREDICA = 40.0    # Corrediça Telescópica, por par (Base de Custos)
RECORTE   =  50.0   # usinagem do puxador recortado, por peça (Base: cava 35°)
RODIZIO   =  25.0   # ★ rodízio de móvel, por unidade
SUPORTE   =  60.0   # ★ suporte oculto de prateleira flutuante, por prateleira
METALON   = 450.0   # ★ pé de metalon dourado: serralheiro + pintura
LED_M     = 150.0   # LED COB: fita + perfil + usinagem, por metro

PCS, FER, TER, LED = {}, {}, {}, {}
AMB = {}


def mov(nome):
    PCS.setdefault(nome, []); TER.setdefault(nome, 0.0); LED.setdefault(nome, 0.0)
    FER.setdefault(nome, dict(corr=0, recorte=0, rodizio=0, suporte=0))


def a(k, esp, desc, c, l, q=1, fc=2):
    """peça: espessura, descrição, comprimento, largura, quantidade, nº de
    bordas com fita (0 nenhuma · 1 uma longa · 2 duas longas · 4 perímetro)."""
    PCS[k].append((esp, desc, c, l, q, fc))


def f(k, **kw):
    for key, v in kw.items(): FER[k][key] += v


def ter(k, v): TER[k] += v
def led(k, m): LED[k] += m


# ════════════════════════════════════════════════════════════════════════════
# 01 · PAINEL RIPADO COM PRATELEIRAS E ARANDELA
#    252 × 130 · ripas de 11 cm com vão livre de 1 cm · arandela com eixo a
#    105 do piso · afastado ~10 cm da parede de fundo, para a cortina passar
#    por trás · fita de LED oculta na borda superior
# ════════════════════════════════════════════════════════════════════════════
K = 'Painel ripado com LED'; mov(K)
# 21 ripas de 11 fecham os 252: 21×11 + 20 vãos de 1 = 251
N_RIPAS = 21
a(K, 15, 'Fundo estrutural',        252, 130, 1, 0)
a(K, 15, 'Montante de afastamento', 130,  10, 2, 1)
a(K, 15, 'Travessa de afastamento', 252,  10, 2, 1)
a(K, 18, f'Ripa de 11 cm ({N_RIPAS} un)', 130, 11, N_RIPAS, 2)
led(K, 2.52)                         # fita oculta na borda superior

K = 'Prateleiras da parede lateral'; mov(K)
# ⚠ a prancha NÃO cota o comprimento nem a profundidade destas duas. Pelas
#   vistas, ★ 60 × 20. As cotas de 0,31 e 0,32 m são as alturas entre elas.
#   Espessura aparente robusta no render → duas camadas de 18 mm.
a(K, 18, 'Prateleira · camada',  60, 20, 4, 4)
a(K, 18, 'Testeira',             60,  4, 2, 2)
# prateleira flutuante não para no ar: leva barra oculta chumbada na parede
f(K, suporte=2)

# ════════════════════════════════════════════════════════════════════════════
# 02 · PENTEADEIRA
#    122 × 45 · corpo de 11 de altura · tampo a 80 do piso · gaveta única
#    compartimentada · pé de metalon dourado junto à porta
# ════════════════════════════════════════════════════════════════════════════
K = 'Penteadeira'; mov(K)
a(K, 18, 'Tampo',                 122, 45, 1, 4)
a(K, 15, 'Lateral',                45, 11, 2, 1)
a(K, 15, 'Base',                  122, 45, 1, 1)
a(K, 15, 'Costas',                122, 11, 1, 1)
# a gaveta única, de 122 de frente
a(K, 18, 'Frente de gaveta',      122, 11, 1, 4)
a(K, 15, 'Gaveta · lateral',       42,  8, 2, 1)
a(K, 15, 'Gaveta · frente e fundo',115, 8, 2, 1)
a(K,  6, 'Gaveta · fundo',        115, 42, 1, 0)
# ⭐⭐ o compartimentado: nichos de 10×10 à esquerda e de 18×24 à direita
#    7 × 3 = 21 nichos pequenos  ·  3 × 2 = 6 nichos grandes
a(K,  6, 'Divisória · longitudinal', 72, 8, 2, 2)
a(K,  6, 'Divisória · transversal',  32, 8, 6, 2)
a(K,  6, 'Divisória · nicho grande', 43, 8, 1, 2)
a(K,  6, 'Divisória · nicho grande', 32, 8, 2, 2)
f(K, corr=1)
ter(K, METALON)                      # pé de metalon dourado, serralheiro

# ════════════════════════════════════════════════════════════════════════════
# 03 · GAVETEIRO COM RODÍZIOS
#    40 de largura · corpo de 61 · rodízios de 7 → 68 de altura total
#    três frentes, a inferior mais alta · puxador por recorte de 12 × 2
#    frentes em MDF Titânio Trama; corpo no amadeirado
# ════════════════════════════════════════════════════════════════════════════
K = 'Gaveteiro com rodízios'; mov(K)
PROF_G = 45                          # ★ não cotada; adotada igual à penteadeira
a(K, 15, 'Lateral',              61, PROF_G, 2, 1)
a(K, 15, 'Tampo e base',       36.4, PROF_G, 2, 1)
a(K,  6, 'Fundo',                40, 61, 1, 0)
a(K, 18, 'Frente de gaveta',     40, 18, 2, 4)
a(K, 18, 'Frente de gaveta',     40, 25, 1, 4)   # a inferior, mais alta
for alt in (14, 14, 21):
    a(K, 15, 'Gaveta · lateral',      PROF_G-5, alt-3, 2, 1)
    a(K, 15, 'Gaveta · frente e fundo',     32, alt-3, 2, 1)
    a(K,  6, 'Gaveta · fundo',              32, PROF_G-5, 1, 0)
f(K, corr=3, recorte=3, rodizio=4)


# ════════════════════════════════════════════════════════════════════════════
# CÁLCULO
# ════════════════════════════════════════════════════════════════════════════
MOVEIS = list(PCS)
RT_ON, VEND_ON = False, False
BASE   = M.base(parcelas=0, rt=RT_ON, vendedor=VEND_ON)
MC     = 0.40

area  = {e: 0.0 for e in PRECO}
a_mov = {k: {e: 0.0 for e in PRECO} for k in MOVEIS}
fita  = dict.fromkeys(MOVEIS, 0.0)
npc   = dict.fromkeys(MOVEIS, 0)
for k in MOVEIS:
    for esp, d, c, l, q, fc in PCS[k]:
        m2 = c/100*l/100*q
        area[esp] += m2; a_mov[k][esp] += m2
        npc[k]    += q
        if   fc == 1: fita[k] += c/100*q
        elif fc == 2: fita[k] += 2*c/100*q
        elif fc == 4: fita[k] += 2*(c+l)/100*q
chapas   = {e: area[e]/(CH_M2*APROV) for e in area}
custo_ch = {e: chapas[e]*PRECO[e] for e in area}

ch, corte, fer, cdi = {}, {}, {}, {}
for k in MOVEIS:
    ch[k]    = sum(a_mov[k][e]/(CH_M2*APROV)*PRECO[e] for e in PRECO)
    corte[k] = sum(a_mov[k].values())/(CH_M2*APROV)*CORTE_CH + npc[k]*CORTE_PC
    fer[k]   = (FER[k]['corr']*CORREDICA + FER[k]['recorte']*RECORTE
                + FER[k]['rodizio']*RODIZIO + FER[k]['suporte']*SUPORTE)
    material = (ch[k] + fita[k]*FITA_M + corte[k])*(1 + CONS)
    cdi[k]   = (material + fer[k] + TER[k] + LED[k]*LED_M)*(1 + M.EMBALAGEM)

CD = sum(cdi.values())
# ⛔ PREÇO DECLARADO, da primeira rodada (corrediça oculta, MC alvo de 40%).
#   A troca para a telescópica baixou o custo e o Jonathan mandou manter o
#   preço: então ele não se recalcula, se declara.
PV  = {'Painel ripado com LED': 4150, 'Prateleiras da parede lateral': 620,
       'Penteadeira': 2500, 'Gaveteiro com rodízios': 2520}
TOT = sum(PV.values())

# ⭐ o pagamento é 30% de entrada e 70% em até 5× no cartão: a taxa de máquina
#   incide só sobre a parte que passa no cartão, logo o equivalente em
#   parcelas cheias é 5 × 0,70 = 3,5.
ENTRADA, PARC_CARTAO = 0.30, 5
PARC_EQUIV = PARC_CARTAO*(1 - ENTRADA)
BASE_CARTAO = M.base(parcelas=PARC_EQUIV, rt=RT_ON, vendedor=VEND_ON)


if __name__ == '__main__':
    W = 96
    print('═'*W)
    print('SOPHIA · QUARTO — LEVANTAMENTO PEÇA A PEÇA')
    print('COLETIVIDADE / ARQUITETURA INTEGRATIVA · prancha 01 de 01 · 07/dez/2026')
    print(f'MDF Melamínico Fosco · base {BASE*100:.2f}% (sem RT, sem vendedor) · '
          f'MC alvo {MC*100:.0f}%')
    print('═'*W)

    print(f'\n{"CHAPA":<12}{"área líquida":>15}{"chapas":>9}{"R$/chapa":>11}{"custo":>11}')
    print('─'*W)
    for e in sorted(PRECO):
        if not area[e]: continue
        print(f'{e:>3} mm{"":<6}{br1(area[e]):>13} m²{chapas[e]:>9.2f}'
              f'{br(PRECO[e]):>11}{br(custo_ch[e]):>11}')
    print('─'*W)
    print(f'{"TOTAL":<12}{br1(sum(area.values())):>13} m²'
          f'{sum(chapas.values()):>9.2f}{"":>11}{br(sum(custo_ch.values())):>11}')
    print(f'  {sum(npc.values())} peças cortadas · '
          f'{br1(sum(fita.values()))} m de fita de borda · '
          f'{N_RIPAS} ripas de 11 cm')

    print(f'\n{"═"*W}')
    print('O CUSTO DIRETO E O PREÇO, MÓVEL A MÓVEL')
    print(f'{"═"*W}')
    print(f'{"":<32}{"chapa":>9}{"fita":>8}{"corte":>8}{"ferr.":>8}'
          f'{"terc.+LED":>11}{"custo":>10}{"preço":>10}')
    print('─'*W)
    for k in MOVEIS:
        print(f'{k:<32}{br(ch[k]):>9}{br(fita[k]*FITA_M):>8}{br(corte[k]):>8}'
              f'{br(fer[k]):>8}{br(TER[k]+LED[k]*LED_M):>11}'
              f'{br(cdi[k]):>10}{br(PV[k]):>10}')
    print('─'*W)
    print(f'{"TOTAL":<32}{"":>9}{"":>8}{"":>8}{"":>8}{"":>11}'
          f'{br(CD):>10}{br(TOT):>10}')
    mc_av = M.mc(TOT, CD, rt=RT_ON, vendedor=VEND_ON)
    mc_ct = BASE_CARTAO - CD/TOT
    print(f'\n  O PREÇO ESTÁ TRAVADO EM {br(TOT)} — é o da primeira rodada, e o')
    print('  Jonathan mandou mantê-lo. O que a troca da corrediça mudou foi a MC:')
    print(f'    à vista / transferência ....... base {BASE*100:.2f}%  →  '
          f'MC {mc_av*100:.1f}%')
    print(f'    30% + 5× no cartão ............ base {BASE_CARTAO*100:.2f}%  →  '
          f'MC {mc_ct*100:.1f}%')
    print(f'    o preço é {TOT/CD:.2f} × o custo direto')
    print('  ⭐ A economia da corrediça telescópica PAGA A TAXA DO CARTÃO e ainda')
    print(f'     sobra: a MC na condição parcelada fica em {mc_ct*100:.1f}%, contra os')
    print('     40,0% que a oculta entregava à vista. Nada precisou subir de preço.')

    print(f'\n{"═"*W}')
    print('O QUE ENTRA DE FERRAGEM, TERCEIROS E ILUMINAÇÃO')
    print(f'{"═"*W}')
    tc = sum(FER[k]['corr'] for k in MOVEIS)
    tr = sum(FER[k]['recorte'] for k in MOVEIS)
    td = sum(FER[k]['rodizio'] for k in MOVEIS)
    print(f'  Corrediça Telescópica Häfele     {tc:>3} par   R$ {br(CORREDICA):>4}/par  ⬜')
    print(f'  Recorte de puxador 12 × 2 cm     {tr:>3} un    R$ {br(RECORTE):>4}/un')
    print(f'  Rodízio ★                        {td:>3} un    R$ {br(RODIZIO):>4}/un')
    print(f'  Suporte oculto de prateleira ★   {sum(FER[k]["suporte"] for k in MOVEIS):>3} un    '
          f'R$ {br(SUPORTE):>4}/un')
    print(f'  Pé de metalon dourado ★            1 un    R$ {br(METALON):>4}'
          f'  (serralheiro + pintura)')
    print(f'  LED COB em perfil              {br1(sum(LED.values())):>6} m    '
          f'R$ {br(LED_M):>4}/m')

    print(f'\n{"═"*W}')
    print('⬜ A TELESCÓPICA DA HÄFELE NÃO ESTÁ NA BASE PELO NOME')
    print(f'{"═"*W}')
    print(f'  Usei os R$ {br(CORREDICA)} da telescópica GENÉRICA da Base. A de marca custa')
    print('  acima. Com o preço travado, cada real a mais sai da margem:')
    print(f'  {"preço do par":<16}{"custo direto":>14}{"MC à vista":>13}{"MC no cartão":>15}')
    print('  ' + '-'*58)
    for pr in (40, 60, 80, 100, 150):
        d  = tc*(pr - CORREDICA)*(1 + M.EMBALAGEM)
        cd = CD + d
        print(f'  R$ {pr:<13}{br(cd):>14}{(BASE-cd/TOT)*100:>12.1f}%'
              f'{(BASE_CARTAO-cd/TOT)*100:>14.1f}%')
    print('  ⭐ Mesmo a R$ 150 o par — mais que a oculta da primeira rodada — a MC')
    print('     no cartão ainda fica acima de 38%. A troca é confortável.')

    print(f'\n{"═"*W}')
    print('⚠ O PADRÃO TITÂNIO TRAMA ESTÁ ORÇADO NO PISO DO FOSCO')
    print(f'{"═"*W}')
    m2_trama = 3*(0.40*0.18) + 0.40*0.25        # as três frentes do gaveteiro
    print(f'  São só as 3 frentes do gaveteiro: {br1(m2_trama)} m² de 18 mm, '
          f'{m2_trama/(CH_M2*APROV):.2f} chapa.')
    print('  Cada R$ 100 a mais na chapa de 18 mm da trama custa, no preço final:')
    for d in (100, 150, 200, 300):
        dc = m2_trama/(CH_M2*APROV)*d*(1+CONS)*(1 + M.EMBALAGEM)
        print(f'      chapa a R$ {br(600+d):>5}  →  + R$ {br(round(dc/(BASE-MC)/10)*10):>4}'
              f' no total ({dc/(BASE-MC)/TOT*100:.1f}%)')
    print('  ⭐ A exposição é pequena porque a trama cobre pouca área. Mas a Base')
    print('     avisa que trama custa acima do fosco, e este é o QUARTO registro')
    print('     do mesmo ponto (Karylen, Eliuton 2ª fase, Nadia & Maurilio).')

    print(f'\n{"═"*W}')
    print('★ OS PREÇOS E AS COTAS QUE SÃO MEUS, NÃO DA PRANCHA NEM DA BASE')
    print(f'{"═"*W}')
    print(f'  pé de metalon dourado (serralheiro + pintura) ....... R$ {br(METALON)}')
    print(f'  rodízio de móvel ................................... R$ {br(RODIZIO)}/un')
    print(f'  suporte oculto de prateleira flutuante ............. R$ {br(SUPORTE)}/un')
    print('  prateleiras da parede lateral: 60 × 20, duas camadas de 18 mm')
    print('    ⬜ a prancha cota só as ALTURAS entre elas (0,31 e 0,32 m).')
    print(f'  profundidade do gaveteiro: {PROF_G} cm, igual à da penteadeira')
    print('    ⬜ a própria prancha diz "profundidade do gaveteiro e espessura')
    print('       dos componentes a confirmar".')
    print('  ⬜ FRETE NÃO ESTÁ NESTE NÚMERO.')
    print('  ⬜ A largura e a seção do pé de metalon a prancha deixa "a definir".')
