# -*- coding: utf-8 -*-
"""Conferência do levantamento (no espírito do auditor do ICA): o que o motor não calcula sozinho, confere.
Roda: python3 conferir.py — imprime ALERTAS (para olhar) e ERROS (para corrigir)."""
import re, levantamento as L
from base import ndob
ERR, ALE = [], []
CH_C, CH_L = 275, 185
for it in L.ITENS:
    t = f"{it['amb']} · {it['movel']}"
    pecas, ferr = it['pecas'], it['ferr']
    fk = lambda chave: sum(q for _n, q, k in ferr if k == chave)
    low = lambda s: s.lower()
    # peça cabe na chapa
    for n, c, l, q, k, f in pecas:
        a, b = max(c, l), min(c, l)
        if a > CH_C or b > CH_L: ERR.append(f'{t}: "{n}" {c}×{l} não cabe na chapa 275×185')
        if 'pinus' in low(n) or 'pinus' in low(k): ERR.append(f'{t}: pinus é proibido ("{n}")')
    # portas ↔ dobradiça
    portas = sum(q for n, c, l, q, k, f in pecas if re.search(r'porta', low(n)) and not re.search(r'contraface|costas|ripa|base', low(n)))
    dob = fk('Dobradiça Hettich')
    if portas and not dob: ERR.append(f'{t}: {portas} porta(s) sem dobradiça')
    if dob and not portas: ALE.append(f'{t}: {dob:g} dobradiça(s) sem peça "porta"')
    # gavetas/sapateiras ↔ corrediça
    gav = sum(q for n, c, l, q, k, f in pecas if re.search(r'gaveta.*frente|frente.*gaveta|gaveta · frente', low(n)))
    sap = sum(q for n, c, l, q, k, f in pecas if 'sapateira' in low(n) and 'divis' not in low(n))
    cor = fk('Corrediça Hettich') + fk('Corrediça touch')
    if gav + sap and cor < gav + sap: ERR.append(f'{t}: {gav} gaveta(s) + {sap} sapateira(s) e só {cor:g} corrediça(s)')
    # báscula ↔ articulador
    bas = sum(q for n, c, l, q, k, f in pecas if 'báscula' in low(n) or 'bascula' in low(n))
    if bas and fk('Articulador Blum HK-xs') < bas: ERR.append(f'{t}: {bas} báscula(s) sem articulador')
    # prateleira ↔ suporte/alma
    for n, c, l, q, k, f in pecas:
        if re.match(r'prateleira', low(n)) and 'fixa' not in low(n) and 'sem suporte' not in low(n):
            sup = sum(qq for nn, qq, kk in ferr if kk == 'Suporte de prateleira')
            if not sup: ALE.append(f'{t}: "{n}" sem suporte lançado (se for fixa, ponha "fixa" ou "sem suporte" no nome)')
        if 'prateleira' in low(n) and max(c, l) > 120 and 'sem alma' not in low(n) and not fk('Alma de aço'):
            ALE.append(f'{t}: "{n}" com {max(c, l)} cm e sem alma de aço')
    # puxador
    if (portas or gav) and not (fk('Puxador Slim Prata') or fk('Cava usinada') or any('puxador' in low(n) for n, *_ in pecas)):
        ALE.append(f'{t}: portas/gavetas sem puxador lançado (se for toque ou passante, diga na leitura)')
    # piso
    if not fk('Perfil de proteção de piso'): ALE.append(f'{t}: sem perfil de piso (ok se suspenso)')
    # ripa ↔ usinagem
    rip = sum(q for n, c, l, q, k, f in pecas if re.search(r'\bripas?\b', low(n)) and 'base' not in low(n))
    if rip and fk('Usinagem de ripa') != rip: ALE.append(f'{t}: {rip} ripas e {fk("Usinagem de ripa"):g} usinagens')
    # LED ↔ fonte
    if fk('Fonte de LED'): ERR.append(f'{t}: fonte de LED lançada — a fita é 110 V, não leva fonte')
    # interior de armário fechado é Branco TX: peça interna na cor é alerta
    for n, c, l, q, k, f in pecas:
        if 'Branco' not in k and any(w in n.lower() for w in ('divisória', 'fundo', 'horizontal fixa', 'prateleira solta', 'sapateira', 'gaveta interna', 'teto do corpo', 'base do corpo')) \
           and not any(w in n.lower() for w in ('nicho', 'aparente', 'flutuante', 'iluminad')):
            ALE.append(f'{t}: "{n}" em {k} — interior de armário fechado é Branco TX (confirmar se aparece)')
    # fita zero em peça grande aparente
    for n, c, l, q, k, f in pecas:
        if f == 0 and 'fundo' not in low(n) and 'base' not in low(n) and 'enchimento' not in low(n) and 'sarrafo' not in low(n) and 'travessa' not in low(n):
            ALE.append(f'{t}: "{n}" sem fita — conferir')
print(f'{len(L.ITENS)} itens · {len(ERR)} erros · {len(ALE)} alertas')
for e in ERR: print('ERRO   ', e)
for a in ALE: print('alerta ', a)
