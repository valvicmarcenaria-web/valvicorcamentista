# -*- coding: utf-8 -*-
"""Simula a planilha com os preços VIVOS da Base (lidos na Base importada da Karylen em 02/12/2026).
Serve para conferir o que a planilha deve mostrar depois que o IMPORTRANGE for autorizado."""
import math, planilha as PL, levantamento as L
BASE = {'MDF Branco TX 18': 400, 'MDF Branco TX 15': 350, 'MDF Branco TX 6': 250, 'Fita cor': 3, 'Fita Branco TX': 2,
        'Filetagem automática': 2.5, 'Dobradiça': 50, 'Corrediça': 300, 'Pulsador': 100, 'Báscula HK-XS': 250, 'Cava usinada': 50,
        'Desempenador de porta': 100, 'Cabideiro': 120, 'LED conjunto': 150, 'Fonte de LED': 120,
        'Sistema de correr Dominus': 800, 'Suporte de prateleira': 6.5, 'Perfil de proteção de piso': 15,
        'Espelho prata colado': 600, 'Corte por peça': 2.5}
for k, v, *_ in PL.NOVAS: BASE[k] = v
for k in PL.chapas_chaves(): BASE[k] = PL.FOSCO[int(k.rsplit(' ', 1)[1])]
CH, AP, CONS, EMB = 5.0875, 0.8, 0.06, 0.03
falta = set(); tot = {}; mcs = {}
for amb in L.AMBIENTES:
    its = [i for i in L.ITENS if i['amb'] == amb]
    itc = []
    for it in its:
        mdf = sum(c*l*q/1e4/CH/AP*BASE[k] for _, c, l, q, k, _ in it['pecas'])
        fc = sum(fm*q for *_, q, k, fm in [(p[0], p[1], p[2], p[3], p[4], p[5]) for p in it['pecas']] if 'Branco TX' not in k)*1.1
        fb = sum(p[5]*p[3] for p in it['pecas'] if 'Branco TX' in p[4])*1.1
        fita = round(fc, 2)*3 + round(fb, 2)*2 + round(round(fc, 2)+round(fb, 2), 2)*2.5
        fer = 0
        for n, q, k in it['ferr']:
            k = PL.CHAVE.get(k, k)
            if k not in BASE: falta.add(k)
            fer += q*BASE.get(k, 0)
        for n, c, l, q, k in it['m2']:
            k = PL.CHAVE.get(k, k); fer += c*l*q/1e4*BASE.get(k, 0)
            if k not in BASE: falta.add(k)
        pc = sum(p[3] for p in it['pecas'])
        t = mdf + fita + (mdf+fita)*CONS + pc*2.5 + fer
        itc.append((t, dict(PL.DIFIC_PTS)[PL.complexidade(it['movel'])]))
    s = sum(t for t, _ in itc); log = 350 + 180
    cd = s + log + (s + log)*EMB
    tot[amb] = cd; mcs[amb] = sum(t*p for t, p in itc)/s
base, mc = 1 - (0.09+0.02+0.005+0.005+0.025*0.91*2+0.01*0.91*2+0.005*0.91), 0.40
preco = sum(cd/(base-(mc+mcs[a])) for a, cd in tot.items())
print('base %.4f' % base)
for a in L.AMBIENTES: print('%-28s custo %10.2f  MC %.1f%%  preço %11.2f' % (a, tot[a], (mc+mcs[a])*100, tot[a]/(base-mc-mcs[a])))
print('CUSTO DIRETO %.2f · PREÇO %.2f · chaves sem preço: %s' % (sum(tot.values()), preco, falta))
