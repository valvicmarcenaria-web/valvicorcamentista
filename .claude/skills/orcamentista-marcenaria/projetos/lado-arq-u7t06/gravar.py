# -*- coding: utf-8 -*-
"""LADO ARQ · U7T06 — os pedidos (batchUpdate) que gravam a planilha  [02/12/2026]

Planilha: 150aGXJTVx4dznQsO__4g8wsJdnV2tfHAC8e2wV7vfoo · cópia do MODELO (11IgmtI5…), pasta Orçamentos Valvic.
Painel e Preço e Comissões vieram da Karylen só pela FORMA (padrão das planilhas de gestão);
toda fórmula e toda linha de ambiente deles é regravada aqui.

Roda: `python3 gravar.py` → grava _req/<aba>.json (um batchUpdate por aba), _req/painel.json e _req/base.json.
"""
import json, pathlib, re
import planilha as PL

R = pathlib.Path(__file__).resolve().parent
OUT = R / '_req'; OUT.mkdir(exist_ok=True)
SID0 = 300
NAVY, SECAO, CREME, GRADE = '#0E1F38', '#15304F', '#F6ECD5', '#D6DBE2'
AMARELO, ITEMBG, VERDE, VERM = '#FFF2CC', '#DCE2EB', '#E8F4E2', '#F9E2E2'


def rgb(h):
    h = h.lstrip('#'); return {'red': int(h[0:2], 16) / 255, 'green': int(h[2:4], 16) / 255, 'blue': int(h[4:6], 16) / 255}


def rng(sid, r0, r1, c0=1, c1=11):          # linhas 1-based inclusivas, colunas 0-based [c0, c1)
    return {'sheetId': sid, 'startRowIndex': r0 - 1, 'endRowIndex': r1, 'startColumnIndex': c0, 'endColumnIndex': c1}


def fmt(sid, r0, r1, c0, c1, f, campos):
    return {'repeatCell': {'range': rng(sid, r0, r1, c0, c1), 'cell': {'userEnteredFormat': f}, 'fields': campos}}


def faixa(sid, r, bg, fg='#FFFFFF', bold=True, italic=False, size=10):
    return fmt(sid, r, r, 1, 11, {'backgroundColorStyle': {'rgbColor': rgb(bg)},
               'textFormat': {'bold': bold, 'italic': italic, 'fontSize': size, 'foregroundColorStyle': {'rgbColor': rgb(fg)}}},
               'userEnteredFormat.backgroundColorStyle,userEnteredFormat.textFormat')


def numfmt(sid, r0, r1, c, pat, tipo='NUMBER'):
    return fmt(sid, r0, r1, c, c + 1, {'numberFormat': {'type': tipo, 'pattern': pat}}, 'userEnteredFormat.numberFormat')


def cond(sid, n, formula, bg, fg=None, bold=True):
    f = {'backgroundColorStyle': {'rgbColor': rgb(bg)}, 'textFormat': {'bold': bold}}
    if fg: f['textFormat']['foregroundColorStyle'] = {'rgbColor': rgb(fg)}
    return {'addConditionalFormatRule': {'index': 0, 'rule': {'ranges': [rng(sid, 3, n)],
            'booleanRule': {'condition': {'type': 'CUSTOM_FORMULA', 'values': [{'userEnteredValue': formula}]}, 'format': f}}}}


ANTES = {}   # sheetId → (linhas da grade, regras condicionais que já existem) · lido da planilha antes de regravar
def aba(nome, d, sid):
    n, mk, tsv = d['n'], d['mk'], d['tsv']
    linhas = tsv.split('\n')
    grade0, ncf = ANTES.get(sid, (n + 10, 0))
    q = [{'deleteConditionalFormatRule': {'sheetId': sid, 'index': i}} for i in range(ncf - 1, -1, -1)]
    q.append({'repeatCell': {'range': rng(sid, 1, grade0, 0, 11), 'cell': {}, 'fields': 'userEnteredValue,userEnteredFormat'}})
    q += [
         {'pasteData': {'coordinate': {'sheetId': sid, 'rowIndex': 0, 'columnIndex': 0}, 'data': tsv,
                        'delimiter': '\t', 'type': 'PASTE_NORMAL'}}]
    # as três fórmulas de H:J na 1ª linha de peça, replicadas para todos os blocos
    a0 = d['blocos'][0][0]
    q.append({'updateCells': {'start': {'sheetId': sid, 'rowIndex': a0 - 1, 'columnIndex': 7}, 'fields': 'userEnteredValue',
              'rows': [{'values': [{'userEnteredValue': {'formulaValue': f(a0)}} for f in (PL.F_H, PL.F_I, PL.F_J)]}]}})
    for a, z in d['blocos']:
        q.append({'copyPaste': {'source': rng(sid, a0, a0, 7, 10), 'destination': rng(sid, a, z, 7, 10), 'pasteType': 'PASTE_FORMULA'}})
    # ── forma: padrão das planilhas de gestão (igual à Karylen) ─────────────────────────────
    q += [faixa(sid, 1, NAVY, size=11), faixa(sid, 2, CREME, '#3D3D3D', False, True, 8)]
    grade = []
    for i, l in enumerate(linhas, 1):
        c = l.split('\t'); b = c[1] if len(c) > 1 else ''
        if i <= 2: continue
        if b[:1] in '①②③④⑤' and b:
            q.append(faixa(sid, i, SECAO, size=9))
        elif b.startswith('⛔'):
            q.append(faixa(sid, i, CREME, '#3D3D3D', False, True, 8))
        elif any(x for x in c[1:]):
            grade.append(i)
    # grade fina nas linhas de tabela, em trechos contínuos
    ini = None
    for i in grade + [10 ** 6]:
        if ini is None: ini = fim = i; continue
        if i == fim + 1: fim = i; continue
        brd = {'style': 'SOLID', 'width': 1, 'colorStyle': {'rgbColor': rgb(GRADE)}}
        q.append({'updateBorders': {'range': rng(sid, ini, fim), 'top': brd, 'bottom': brd, 'left': brd, 'right': brd,
                                    'innerHorizontal': brd, 'innerVertical': brd}})
        ini = fim = i
    # números
    q += [numfmt(sid, 5, n, 7, '"R$" #,##0.00', 'CURRENCY'), numfmt(sid, 5, n, 8, '"R$" #,##0.00', 'CURRENCY'),
          numfmt(sid, 5, n, 9, '0.0000'), numfmt(sid, 5, n, 5, '#,##0'),
          numfmt(sid, mk['ite_ini'], mk['ite_fim'], 7, '0%', 'PERCENT'), numfmt(sid, mk['mc'], mk['mc'], 8, '0.00%', 'PERCENT'),
          numfmt(sid, mk['conf'] + 1, mk['conf'] + 1, 8, '0')]
    for i, l in enumerate(linhas, 1):
        c = (l.split('\t') + [''] * 11)[5]
        if re.fullmatch(r'-?\d+,\d+', c) or (c.startswith('=') and ('$I$' in c or 'Fita' in c or 'Filetagem' in c)):
            q.append(numfmt(sid, i, i, 5, '#,##0.00'))
    q.append(fmt(sid, mk['log_ini'], mk['log_fim'], 5, 6, {'backgroundColorStyle': {'rgbColor': rgb(AMARELO)}},
                 'userEnteredFormat.backgroundColorStyle'))
    # regras condicionais: cabeçalho e total em navy, sub-cabeçalho de item em azul-acinzentado
    q += [cond(sid, n, '=EXATO(ESQUERDA($B3;5);"ITEM ")', ITEMBG),
          cond(sid, n, '=OU(EXATO(ESQUERDA($B3;5);"TOTAL");EXATO($B3;"EMBALAGEM");$B3="CUSTO DIRETO DO AMBIENTE";$B3="MC DO AMBIENTE")', NAVY, '#FFFFFF'),
          cond(sid, n, '=OU($B3="MATERIAL";$B3="ITEM")', NAVY, '#FFFFFF')]
    cf = rng(sid, mk['conf'], mk['conf'] + 2, 8, 9)
    for t, bg in (('NUMBER_EQ', VERDE), ('NUMBER_NOT_EQ', VERM)):
        q.append({'addConditionalFormatRule': {'index': 0, 'rule': {'ranges': [cf], 'booleanRule': {
            'condition': {'type': t, 'values': [{'userEnteredValue': '0'}]},
            'format': {'backgroundColorStyle': {'rgbColor': rgb(bg)}, 'textFormat': {'bold': t != 'NUMBER_EQ'}}}}}})
    for c, px in enumerate((24, 300, 380, 70, 70, 80, 70, 100, 110, 80, 220)):
        q.append({'updateDimensionProperties': {'range': {'sheetId': sid, 'dimension': 'COLUMNS', 'startIndex': c, 'endIndex': c + 1},
                                                'properties': {'pixelSize': px}, 'fields': 'pixelSize'}})
    return q


def main():
    for l in open('/tmp/claude-0/-home-user-valvicorcamentista/d6bcee0b-d5b9-5039-b724-10e7042fd7d5/scratchpad/cf.txt'):
        a, b, c = map(int, l.split()); ANTES[a] = (b, c)
    o = PL.emitir()
    nomes = list(o)
    # ── estrutura: abas novas, nomes, intervalos nomeados, Base ─────────────────────────────
    est = [{'deleteSheet': {'sheetId': 0}}, {'deleteSheet': {'sheetId': 201}},
           {'updateSheetProperties': {'properties': {'sheetId': 9167057, 'title': 'Painel', 'index': 0}, 'fields': 'title,index'}},
           {'updateSheetProperties': {'properties': {'sheetId': 1227871110, 'title': 'Preço e Comissões', 'index': 1}, 'fields': 'title,index'}},
           {'updateSpreadsheetProperties': {'properties': {'title': 'Orçamento Lado Arq U7T06 — casa completa'}, 'fields': 'title'}}]
    for i, k in enumerate(nomes):
        est.append({'addSheet': {'properties': {'sheetId': SID0 + i, 'title': k, 'index': 2 + i,
                    'gridProperties': {'rowCount': o[k]['n'] + 10, 'columnCount': 11, 'frozenRowCount': 2, 'hideGridlines': True}}}})
    for nm, (r0, r1, c0, c1) in {'Base': (0, 212, 0, 2), 'ChapaM2': (6, 7, 1, 2), 'Aprov': (7, 8, 1, 2),
                                 'Consum': (8, 9, 1, 2), 'Embal': (9, 10, 1, 2)}.items():
        est.append({'addNamedRange': {'namedRange': {'name': nm, 'range': {'sheetId': 200, 'startRowIndex': r0, 'endRowIndex': r1,
                                                                            'startColumnIndex': c0, 'endColumnIndex': c1}}}})
    # Base: embalagem 3% e as chaves do projeto a partir da linha 79
    rows = [{'values': [{'userEnteredValue': {'numberValue': 0.03}}, {}, {'userEnteredValue': {'stringValue': '3% sobre o custo direto'}}]}]
    est.append({'updateCells': {'start': {'sheetId': 200, 'rowIndex': 9, 'columnIndex': 1}, 'fields': 'userEnteredValue', 'rows': rows}})
    base = []
    r = 79
    for k in PL.chapas_chaves():
        cor, esp = k.rsplit(' ', 1)
        base.append([k, '=IFERROR(INDEX($Q$1:$Q$80;MATCH(1;($N$1:$N$80=$E%d)*($P$1:$P$80=$F%d);0));"")' % (r, r), 'chapa',
                     '⚠ sem linha própria na Base · piso do Melamínico Fosco · é um MÍNIMO', 'MDF Melamínico Fosco', int(esp)])
        r += 1
    for k, v, un, ori in PL.NOVAS:
        base.append([k, v, un, ori, '', '']); r += 1
    est.append({'updateCells': {'start': {'sheetId': 200, 'rowIndex': 78, 'columnIndex': 0}, 'fields': 'userEnteredValue',
                'rows': [{'values': [({'userEnteredValue': {'formulaValue': c}} if str(c).startswith('=') else
                                      {'userEnteredValue': {'numberValue': c}} if isinstance(c, (int, float)) else
                                      {'userEnteredValue': {'stringValue': c}}) for c in row]} for row in base]}})
    (OUT / 'estrutura.json').write_text(json.dumps(est, ensure_ascii=False), encoding='utf-8')
    for i, k in enumerate(nomes):
        (OUT / ('%02d.json' % (i + 1))).write_text(json.dumps(aba(k, o[k], SID0 + i), ensure_ascii=False), encoding='utf-8')
    print('estrutura', len(json.dumps(est, ensure_ascii=False)), 'bytes ·', len(base), 'linhas na Base')
    for f in sorted(OUT.glob('[0-9]*.json')):
        print(f.name, f.stat().st_size)


if __name__ == '__main__':
    main()
