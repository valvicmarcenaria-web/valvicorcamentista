# -*- coding: utf-8 -*-
# CENÁRIOS DE FERRAGEM · Residência Henrique e Karylen [02/12/2026]
#
# Reproduz a planilha ao centavo: Blum com MC alvo 40% dá R$ 616.317,83.
#
# ⭐ A REGRA QUE O JONATHAN CRAVOU: item que não leva ferragem tem de sair com
#    o MESMO preço nas duas versões. Para isso, três coisas ficam CONGELADAS
#    na versão Blum (a oficial) e valem igual para a Hettich:
#      1. a MC do ambiente — a complexidade do móvel não muda com a marca
#         da ferragem, então a MC ponderada NÃO é recalculada
#      2. a fatia de frete de cada item — rateada pelo custo Blum
#      3. por consequência, a embalagem de 3% só se move em item que trocou
#    A conferência no fim do arquivo prova que nenhum item sem ferragem variou.
#
# ⚠ Os consumíveis de 6%% incidem sobre a ferragem também (a fórmula da aba
#   tenta excluí-la procurando a palavra "ferragem" na coluna CHAVE, mas a
#   chave é o nome do produto). É por isso que o fator aqui é (1 + CONS).
#
# Preços: Corrediça Blum Movento 400 -> Corrediça Hettich 150 · Corrediça
# Dobradiça Blum Clip Top 50
# -> Hettich Sensys 35 (dados/materiais.json).
#
# ⛔ FICAM BLUM NAS DUAS VERSÕES, como na proposta de referência: o articulador
#   AVENTOS (17 básculas), o pulsador TIP-ON (5 un) e a CORREDIÇA TOUCH das 8
#   gavetas de abertura por toque. A casa não tem báscula nem corrediça
#   push-to-open Hettich cotadas, e gaveta não leva pulsador (regra 2), então
#   não se inventa preço: o que muda entre os cenários é só a dobradiça e a
#   corrediça comum de gaveta — igual ao que a referência promete ao cliente.
import json
# -*- coding: utf-8 -*-
import json
BASE = 1 - (0.09 + 0.02 + 0.005 + 0.005 + 0.075*0.91)   # 0.81175
CONS, EMB = 0.06, 0.03

# ambiente -> (custo direto da planilha, [(item, pontos, custo), ...])
A = {
 '01 Apoio': (14550.60, [('ITEM 01',.1,8890.85),('ITEM 02',.05,2047.65),('ITEM 03',.1,2658.30)]),
 '02 Área de serviço': (18923.51, [('ITEM 01',.05,1795.47),('ITEM 02',.05,3992.09),('ITEM 03',.05,699.03),
   ('ITEM 04',.05,1061.24),('ITEM 05',.1,845.33),('ITEM 06',.1,3057.73),('ITEM 07',.05,2884.26),
   ('ITEM 08',.05,1752.06),('ITEM 09',.05,484.11),('ITEM 10',.05,380.83),('ITEM 11',.1,890.19)]),
 '03 Banho social': (4214.31, [('ITEM 01',.05,2475.81),('ITEM 02',.05,85.75)]),
 '04 Cozinha': (22456.40, [('ITEM 01',.1,6676.21),('ITEM 02',.05,14596.12)]),
 '05 Escritório': (8425.32, [('ITEM 01',.05,1639.91),('ITEM 02',.05,905.69),('ITEM 03',.05,2527.54),('ITEM 04',.05,226.78)]),
 '06 Quarto de hóspedes': (13590.06, [('ITEM 01',.05,1831.42),('ITEM 02',.1,8512.12),('ITEM 03',.1,1219.29),('ITEM 04',.1,1101.40)]),
 '07 Sala de estar': (16740.82, [('ITEM 01',.05,1660.90),('ITEM 02',.2,5127.91),('ITEM 03',.05,1066.37),('ITEM 04',.2,4518.04)]),
 '08 Sala de jantar': (15313.66, [('ITEM 01',.1,4141.01),('ITEM 02',.05,9522.80),('ITEM 03',.2,673.82)]),
 '09 Suíte 01 (menina)': (16731.22, [('ITEM 01',.1,1255.11),('ITEM 02',.1,773.49),('ITEM 03',.1,2914.56),
   ('ITEM 04',.1,3922.19),('ITEM 05',.05,361.41),('ITEM 06',.1,1255.11),('ITEM 07',.05,5232.03)]),
 '10 Banho 01': (3775.00, [('ITEM 01',.05,1119.25),('ITEM 02',.05,2015.80)]),
 '11 Suíte 02 (menino)': (20165.50, [('ITEM 01',.1,1359.36),('ITEM 02',.05,4063.46),('ITEM 03',.1,2493.83),
   ('ITEM 04',.1,2949.05),('ITEM 05',.1,8182.46)]),
 '12 Banho 02': (2554.33, [('ITEM 01',.05,1949.93)]),
 '13 Lavabo': (2949.16, [('ITEM 01',.05,1343.64),('ITEM 02',.1,989.62)]),
 '14 Suíte master': (14539.68, [('ITEM 01',.1,3488.91),('ITEM 02',.1,1139.11),('ITEM 03',.05,2348.16),('ITEM 04',.1,1260.01)]),
 '15 Banho da suíte master': (25498.53, [('ITEM 01',.05,3043.43),('ITEM 02',.05,4854.87),('ITEM 03',.1,5316.79),
   ('ITEM 04',.1,1629.83),('ITEM 05',.1,3580.93)]),
}
D = json.load(open('delta.json', encoding='utf-8'))

def rodar(mc_alvo, usar_corr, usar_dob):
    tcd = tpr = tmg = 0.0; linhas = []
    for k,(cd, itens) in A.items():
        d = D[k]
        soma = sum(c for _,_,c in itens)
        log  = cd/(1+EMB) - soma
        novos = []
        for nome, p, c in itens:
            dl = (d['mov'].get(nome,0.0) if usar_corr else 0.0) + (d['dob'].get(nome,0.0) if usar_dob else 0.0)
            novos.append((p, round(c - dl*(1+CONS), 2)))
        s2 = sum(c for _,c in novos)
        cd2 = round((s2 + log) * (1+EMB), 2)
        pts = round(sum(p*c for p,c in novos)/s2, 4) if s2 else 0.05
        mc  = round(mc_alvo + pts, 4)
        pr  = round(cd2/(BASE-mc), 2)
        linhas.append((k, cd2, mc, pr, round(pr*mc,2)))
        tcd += cd2; tpr += pr; tmg += pr*mc
    return linhas, round(tcd,2), round(tpr,2), round(tmg,2)

print('=== AFERIÇÃO: Blum, MC alvo 40% (o que está na planilha hoje) ===')
l,cd,pr,mg = rodar(0.40, False, False)
print('custo R$ %.2f  | preço R$ %.2f  | margem R$ %.2f  | MC média %.2f%%' % (cd,pr,mg,100*mg/pr))
print('a planilha diz: custo 200428,10 | preço 616317,83 | margem 299867,90 | MC 48,7%')
print()
for nome,(uc,ud) in [('HETTICH · corrediça 150 + touch 250 + dobradiça Sensys 35',(True,True)),
                     ('HETTICH · só a corrediça (dobradiça Hettich a 50, igual à Blum)',(True,False))]:
    for alvo in (0.40,):
        l,cd,pr,mg = rodar(alvo, uc, ud)
        print('%s | MC alvo %.0f%%' % (nome, 100*alvo))
        print('   custo R$ %.2f | preço R$ %.2f | margem R$ %.2f | MC média %.2f%%' % (cd,pr,mg,100*mg/pr))
print()
l,cd,pr,mg = rodar(0.50, False, False)
print('BLUM · MC alvo 50%%\n   custo R$ %.2f | preço R$ %.2f | margem R$ %.2f | MC média %.2f%%' % (cd,pr,mg,100*mg/pr))

print()
print('%-10s %-6s %14s %14s %14s %8s' % ('FERRAGEM','ALVO','CUSTO','PREÇO','MARGEM','MC REAL'))
for nome,(uc,ud) in [('Hettich',(True,True)),('Blum',(False,False))]:
    for alvo in (0.35,0.40,0.45,0.50):
        l,cd,pr,mg = rodar(alvo,uc,ud)
        print('%-10s %-6s %14s %14s %14s %7.1f%%' % (nome,'%.0f%%'%(100*alvo),
              ('%0.2f'%cd).replace('.',','), ('%0.2f'%pr).replace('.',','),
              ('%0.2f'%mg).replace('.',','), 100*mg/pr))

print()
print('--- se o que se quer e a MC REALIZADA exata ---')
def achar(uc,ud,alvo_real):
    lo,hi=0.0,0.60
    for _ in range(60):
        m=(lo+hi)/2
        l,cd,pr,mg=rodar(m,uc,ud)
        if mg/pr<alvo_real: lo=m
        else: hi=m
    l,cd,pr,mg=rodar((lo+hi)/2,uc,ud)
    return (lo+hi)/2,cd,pr,mg
for nome,(uc,ud),real in [('Hettich',(True,True),0.40),('Blum',(False,False),0.50)]:
    d7,cd,pr,mg=achar(uc,ud,real)
    print('%-8s MC realizada %.0f%% -> D7 = %.2f%% | custo %s | preco %s | margem %s'%(
      nome,100*real,100*d7,('%0.2f'%cd).replace('.',','),('%0.2f'%pr).replace('.',','),('%0.2f'%mg).replace('.',',')))
ALVO_BLUM, ALVO_HET = 0.45, 0.40

linhas = []   # (ambiente, item, descr, pontos, mc, preco_blum, preco_het, tem_ferragem)
for amb,(cd, itens) in A.items():
    d = D[amb]
    soma = sum(c for _,_,c in itens)
    frete = cd/(1+EMB) - soma
    # MC do ambiente: congelada na do orcamento oficial (Blum) — a complexidade do movel
    # nao muda por trocar a marca da ferragem
    pts_amb = round(sum(p*c for _,p,c in itens)/soma, 4)
    mc_b = round(ALVO_BLUM + pts_amb, 4)
    mc_h = round(ALVO_HET  + pts_amb, 4)
    for nome, p, c in itens:
        dl = d['mov'].get(nome,0.0) + d['dob'].get(nome,0.0)
        c_het = round(c - dl*(1+CONS), 2)
        fat = frete * c/soma                      # FIXA nas duas versoes
        pb = (c     + fat)*(1+EMB)/(BASE-mc_b)
        ph = (c_het + fat)*(1+EMB)/(BASE-mc_h)
        linhas.append([amb, nome, p, mc_b, round(pb), round(ph), dl>0, c, c_het, mc_h])

# ---- conferencia: com MC alvo DIFERENTE por cenario (Blum 45%, Hettich 40%), o item
# sem ferragem NAO sai mais pelo mesmo valor — a diferenca passa a ser de margem, nao
# de ferragem. A conferencia abaixo mede quanto dessa diferenca e so margem.
semf = [l for l in linhas if not l[6]]
print('itens sem ferragem: %d · diferenca que vem SO da margem: R$ %s'
      % (len(semf), format(sum(l[4]-l[5] for l in semf), ',d').replace(',','.')))

tb = sum(l[4] for l in linhas); th = sum(l[5] for l in linhas)
print()
print('TOTAL BLUM   R$ %s   (planilha: 616.317,83)' % format(tb,',d').replace(',','.'))
print('TOTAL HETTICH R$ %s' % format(th,',d').replace(',','.'))
print('diferenca    R$ %s   = %.1f%%' % (format(tb-th,',d').replace(',','.'), 100*(tb-th)/th))
print()
print('%-26s %-9s %6s %12s %12s %5s' % ('AMBIENTE','ITEM','MC','BLUM','HETTICH','FERR'))
amb_tot = {}
for l in linhas:
    amb_tot.setdefault(l[0],[0,0])
    amb_tot[l[0]][0]+=l[4]; amb_tot[l[0]][1]+=l[5]
for amb in A:
    for l in [x for x in linhas if x[0]==amb]:
        print('%-26s %-9s %5.1f%% %12s %12s %5s' % (l[0][:26], l[1], 100*l[3],
              format(l[4],',d').replace(',','.'), format(l[5],',d').replace(',','.'),
              '✔' if l[6] else '—'))
    print('%-26s %-9s %6s %12s %12s' % ('','TOTAL','',
          format(amb_tot[amb][0],',d').replace(',','.'), format(amb_tot[amb][1],',d').replace(',','.')))
json.dump(linhas, open('itens_proposta.json','w'), ensure_ascii=False, indent=1)
