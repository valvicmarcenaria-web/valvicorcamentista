# -*- coding: utf-8 -*-
"""LADO ARQ · U7T06 — abas de ambiente da planilha de orçamento  [02/12/2026]

⭐ [Jonathan, 02/12/2026] "agora monte o orçamento na planilha igual fizemos com o orçamento da Karylen."
   Mesmo padrão da Karylen (ramo fervent-maxwell, projetos/karelen/aba.py):
   ① o ambiente em números (derivado) · ② os itens, com complexidade · ③ as peças, item por item
   · ④ logística e diárias · ⑤ conferência. Preço SEMPRE por VLOOKUP na Base (intervalo nomeado
   `Base`), nunca número solto.

Diferenças em relação à Karylen, e por quê:
  · a chave da chapa é a COR × ESPESSURA ("MDF Jequitibá Arauco 18"), não "MDF cor 18": esta casa tem
    nove padrões e a regra da casa é chapa cheia por cor × espessura em cada ambiente;
  · a fita se separa em Fita cor e Fita Branco TX (a Base tem as duas, a 3,00 e a 2,00);
  · consumíveis = 6% sobre CHAPA e FITA, como diz a própria linha (na Karylen a soma pegava a ferragem);
  · fita com 10% de perda, igual ao QUANTITATIVO.md (a Karylen usou 15%).

Gravação: emitir() devolve por aba o TSV só com DADOS (H, I e J das linhas de peça vão vazios) e os
blocos de peça; as três fórmulas de H:J se replicam por copyPaste a partir da primeira linha de peça.
Roda: `python3 planilha.py` → grava _abas.json e imprime o resumo.
"""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(R))
import levantamento as L

OBRA = 'Lado Arq · U7T06 · casa completa · pranchas de marcenaria de 02/12/2026 · ferragem Blum'
DIFIC_PTS = (('Médio', 0.05), ('Difícil', 0.10), ('Complexo', 0.20))

# nome da aba, na ordem do levantamento
ABA = {a: '%02d %s' % (i, a) for i, a in enumerate(L.AMBIENTES, 1)}

# ── chaves de ferragem e terceiros: o nome do levantamento → a chave da Base ─────────────
# ⭐ [Jonathan, 02/12/2026] "considere a linha blum na cotação" — as chaves da casa na Base:
#    Dobradiça = Blum Clip Top · Corrediça = Blum, POR GAVETA · Pulsador = Blum Tip-on · Báscula HK-XS = Aventos.
LINHA = 'Blum'
CHAVE = {
    'Corrediça Hettich': 'Corrediça', 'Dobradiça Hettich': 'Dobradiça', 'Fecho toque': 'Pulsador',
    'Espelho colado': 'Espelho prata colado', 'Vidro temperado': 'Vidro temperado 8 mm',
}
UN = {'Cava usinada': 'm', 'LED conjunto': 'm', 'Perfil de proteção de piso': 'm',
      'Puxador cava alumínio bronze': 'm', 'Corrediça': 'por gaveta', 'Suporte de prateleira': 'jogo',
      'Sistema de correr Dominus': 'conjunto', 'Sistema de correr leve': 'conjunto',
      'Sistema de correr 3 folhas': 'conjunto', 'Kit porta de correr de passagem': 'conjunto',
      'Usinagem de ripa': 'ripa', 'Serralheria metalon': 'conjunto'}

# chaves que NÃO estão na Base da casa: entram na zona do projeto, no fim da aba Base (importada)
# (chave, R$, unidade, origem)
NOVAS = [
    ('Pistão com amortecimento', 30, 'un', 'preço da casa, Odiney'),
    ('Fecho toque', 25, 'un', 'preço da casa, Odiney'),
    ('Fixação invisível', 35, 'jogo', 'preço da casa, Odiney'),
    ('Pino de brise', 15, 'un', 'preço da casa, Odiney'),
    ('Usinagem de ripa', 3, 'ripa', 'preço da casa, Odiney'),
    ('Serralheria metalon', 600, 'conjunto', 'preço da casa, Odiney'),
    ('Sistema de correr leve', 300, 'conjunto', 'preço da casa, Odiney'),
    ('Sistema de correr 3 folhas', 1200, 'conjunto', 'preço da casa, Odiney'),
    ('Kit porta de correr de passagem', 700, 'conjunto', 'preço da casa, Odiney'),
    ('Prateleira de vidro', 300, 'un', 'preço da casa, Odiney'),
    ('Vidro temperado 8 mm', 400, 'm²', 'preço da casa, Odiney'),
    ('Porta de vidro reflecta bronze', 660, 'm²', 'preço da casa, Odiney'),
    ('Puxador cava alumínio bronze', 95, 'm', '⚠ ESTIMADO · paridade com o Rometal da Karylen · a cotar'),
    ('Lixeira embutida', 450, 'un', '⚠ ESTIMADO · a cotar'),
    ('Cesto aramado basculante', 350, 'un', '⚠ ESTIMADO · a cotar'),
    ('Grade de ventilação cromada', 40, 'un', '⚠ ESTIMADO · a cotar'),
    ('Sensor de porta LED', 60, 'un', '⚠ ESTIMADO · a cotar'),
    ('Passa-fio', 15, 'un', '⚠ ESTIMADO · a cotar'),
    ('Pé emborrachado', 10, 'un', '⚠ ESTIMADO · a cotar'),
    ('Prateleira de madeira natural', 250, 'un', '⚠ ESTIMADO · gourmet · a cotar'),
    ('Usinagem de recorte de adega', 30, 'un', '⚠ ESTIMADO · a cronometrar na router'),
]
# as cores do projeto: sem linha própria na Base → piso do Melamínico Fosco (18/15 = 700/550), um MÍNIMO
FOSCO = {18: 700, 15: 550, 6: 350}


def chapas_chaves():
    ks = set()
    for it in L.ITENS:
        for p in it['pecas']: ks.add(p[4])
    return sorted(k for k in ks if 'Branco TX' not in k)


def complexidade(nome):
    """a MESMA regra da Karylen (karelen/aba.py), palavra por palavra."""
    n = nome.lower()
    if any(k in n for k in ('pivotante', 'adega', 'ripado vazado', 'altura regul')):
        return 'Complexo'
    if any(k in n for k in ('ripad', 'palhinha', 'vidro', 'espelh', 'mão francesa', 'correr', 'báscula',
                            'basculas', 'cabeceira', 'led', 'escrivaninha', 'chopeira')):
        return 'Difícil'
    return 'Médio'


def T(t): return str(t).replace('"', '""')


class Aba:
    def __init__(s): s.ln, s.mk = [], {}
    def add(s, *c): s.ln.append(list(c)); return len(s.ln)
    def vazia(s): s.ln.append([])
    def resolve(s): return [[c(s.mk) if callable(c) else c for c in r] for r in s.ln]


# as três fórmulas de linha de peça (idênticas em toda linha → réplica por copyPaste)
def F_H(r): return '=IFERROR(1*VLOOKUP($K%d;Base;2;FALSE);0)' % r
def F_I(r): return '=ROUND(IF($J%d="";$F%d*$H%d;$J%d/ChapaM2/Aprov*$H%d);2)' % (r, r, r, r, r)
def F_J(r): return '=IF($D%d="";"";ROUND($D%d*$E%d*$F%d/10000;4))' % (r, r, r, r)
def PRECO(r): return '=IFERROR(1*VLOOKUP($K%d;Base;2;FALSE);0)' % r


def monta(amb):
    its = [i for i in L.ITENS if i['amb'] == amb]
    ch = sorted({p[4] for i in its for p in i['pecas']})
    A = Aba()
    A.add('', 'VALVIC MARCENARIA        ' + ABA[amb].upper())
    A.add('', OBRA)
    A.vazia()
    A.add('', '① O AMBIENTE EM NÚMEROS — tudo derivado das peças, nada digitado')
    A.add('', 'MATERIAL', 'ESPECIFICAÇÃO', '', '', 'QTD', 'UN', 'R$ UN', 'CUSTO', '', 'CHAVE')
    A.mk['amb_ini'] = len(A.ln) + 1
    for k in ch:
        r = len(A.ln) + 1
        A.add('', 'Chapa', k + ' · chapas cheias que o ambiente compra', '', '',
              (lambda k=k: lambda m: '=ROUNDUP(ROUND(SUMIF($K$%d:$K$%d;"%s";$J$%d:$J$%d)/ChapaM2/Aprov;6);0)'
               % (m['pec_ini'], m['pec_fim'], T(k), m['pec_ini'], m['pec_fim']))(),
              'chapa', PRECO(r), '=ROUND($F%d*$H%d;2)' % (r, r), '', k)
    A.mk['amb_chapa_fim'] = len(A.ln)
    for k in ('Fita cor', 'Fita Branco TX', 'Filetagem automática'):
        r = len(A.ln) + 1
        A.add('', 'Insumo', k + ' · metros somados das peças', '', '',
              (lambda k=k: lambda m: '=ROUND(SUMIF($K$%d:$K$%d;"%s";$F$%d:$F$%d);2)'
               % (m['pec_ini'], m['pec_fim'], T(k), m['pec_ini'], m['pec_fim']))(),
              'm', PRECO(r), '=ROUND($F%d*$H%d;2)' % (r, r), '', k)
    A.vazia()
    A.add('', '② OS ITENS — o custo PUXA o total do bloco · a COMPLEXIDADE vira MC')
    A.add('', 'ITEM', 'MEDIDA GERAL', '', '', 'COMPLEXIDADE', '', 'PONTOS', 'CUSTO')
    A.mk['ite_ini'] = len(A.ln) + 1
    for n, it in enumerate(its, 1):
        r = len(A.ln) + 1
        A.add('', 'ITEM %02d · %s' % (n, it['movel']), it['medida'], '', '', complexidade(it['movel']), '',
              '=IFERROR(VLOOKUP($F%d;{"Médio"\\0,05;"Difícil"\\0,1;"Complexo"\\0,2};2;FALSE);0,05)' % r,
              (lambda n=n: lambda m: '=$I$%d' % m['tot_%d' % n])())
    A.mk['ite_fim'] = len(A.ln)
    A.mk['cd'] = A.add('', 'CUSTO DIRETO DO AMBIENTE', 'peças + insumos + ferragem + terceiros + logística + embalagem',
                       '', '', '', '', '',
                       lambda m: '=ROUND(SUM($I$%d:$I$%d)+$I$%d+$I$%d;2)' % (m['ite_ini'], m['ite_fim'], m['log_tot'], m['emb']))
    A.mk['mc'] = A.add('', 'MC DO AMBIENTE', 'pontos de complexidade sobre a MC alvo, média PONDERADA PELO CUSTO dos itens',
                       '', '', '', '', '',
                       lambda m: '=ROUND(IFERROR(SUMPRODUCT($H$%d:$H$%d;$I$%d:$I$%d)/SUM($I$%d:$I$%d);0,05);4)'
                       % ((m['ite_ini'], m['ite_fim']) * 3))
    A.vazia()

    # ③ as peças
    A.add('', '③ AS PEÇAS, ITEM POR ITEM — cada bloco é autossuficiente')
    A.mk['pec_ini'] = len(A.ln) + 1
    blocos = []
    for n, it in enumerate(its, 1):
        A.add('', 'ITEM %02d · %s' % (n, it['movel']), it['medida'])
        A.add('', 'MATERIAL', 'ESPECIFICAÇÃO', 'C', 'L', 'QTD', 'UN', 'R$ UN', 'CUSTO', 'M²', 'CHAVE')
        a = len(A.ln) + 1
        fc = fb = 0.0
        for nome, c, l, q, k, fm in it['pecas']:
            esp = k.rsplit(' ', 1)[1]
            A.add('', 'Chapa %s mm' % esp, nome, c, l, q, 'pç', '', '', '', k)
            if 'Branco TX' in k: fb += fm * q
            else: fc += fm * q
        fc, fb = round(fc * 1.10, 2), round(fb * 1.10, 2)
        for k, v, d in (('Fita cor', fc, 'arestas aparentes'), ('Fita Branco TX', fb, 'caixaria'),
                        ('Filetagem automática', round(fc + fb, 2), 'coladeira')):
            if v: A.add('', 'Insumo', '%s · %s, +10%%' % (k, d), '', '', v, 'm', '', '', '', k)
        # ferragem: soma por chave dentro do item, para não repetir linha
        fer = {}
        ferr = list(it['ferr'])
        # ⭐ báscula que abre PARA CIMA (aéreo da janela, cristaleira): na linha Blum é um AVENTOS HK-XS por frente,
        #   no lugar do par de dobradiças e do par de pistões. A que abre para baixo segue com dobradiça e pistão.
        sobe = sum(q for n_, q, k_ in ferr if n_ in ('Dobradiça (báscula)', 'Dobradiça (básculas)'))
        if sobe:
            ferr = [f for f in ferr if f[0] not in ('Dobradiça (báscula)', 'Dobradiça (básculas)') and f[2] != 'Pistão com amortecimento']
            ferr.append(('Articulador Blum Aventos HK-XS (báscula que abre para cima)', sobe // 2, 'Báscula HK-XS'))
        for nome, q, k in ferr:
            k = CHAVE.get(k, k)
            if k in fer: fer[k][1] += q
            else: fer[k] = [nome.split(' (')[0], q]
        for k, (nome, q) in fer.items():
            A.add('', 'Ferragem' if k not in ('LED conjunto', 'Fonte de LED', 'Sensor de porta LED') else 'Iluminação',
                  nome, '', '', round(q, 2), UN.get(k, 'un'), '', '', '', k)
        for nome, c, l, q, k in it['m2']:
            k = CHAVE.get(k, k)
            A.add('', 'Terceiro', '%s · %s × %s × %s' % (nome, c, l, q), '', '', round(c * l * q / 1e4, 4), 'm²', '', '', '', k)
        z = len(A.ln)
        r = z + 1
        A.add('', 'Consumíveis', 'cola, parafuso, limpeza e acabamento · 6% sobre chapa e fita', '', '',
              '=ROUND(SUMIF($K$%d:$K$%d;"MDF*";$I$%d:$I$%d)+SUMIF($K$%d:$K$%d;"Fita*";$I$%d:$I$%d)'
              '+SUMIF($K$%d:$K$%d;"Filetagem*";$I$%d:$I$%d);2)' % ((a, z) * 6),
              'R$', '', '', '', 'Consumíveis')
        A.add('', 'Corte', 'por peça de chapa (regra 10)', '', '',
              '=SUMIF($K$%d:$K$%d;"MDF*";$F$%d:$F$%d)' % (a, z, a, z), 'pç', '', '', '', 'Corte por peça')
        blocos.append((a, len(A.ln)))
        A.mk['tot_%d' % n] = A.add('', 'TOTAL DO ITEM %02d' % n, '', '', '', '', '', '',
                                   '=ROUND(SUM(OFFSET($I$%d;0;0;MAX(1;ROW()-%d);1));2)' % (a, a))
        A.vazia()
    A.mk['pec_fim'] = len(A.ln)

    # ④ logística e diárias (o mesmo quadro da Karylen)
    A.add('', '④ LOGÍSTICA E DIÁRIAS DE PROFISSIONAL')
    A.add('', '⛔ montagem e fabricação da EQUIPE não entram aqui: são comissão. Estas linhas são para TERCEIRO contratado e para os fretes. ⭐ A QTD em amarelo é a que se digita.')
    A.add('', 'MATERIAL', 'ESPECIFICAÇÃO', '', '', 'QTD', 'UN', 'R$ UN', 'CUSTO')
    li = len(A.ln) + 1
    for nome, un, q, v in (('Frete de entrega', 'viagem', 1, 350), ('Frete de retorno / retrabalho', 'viagem', 0, 350),
                           ('Frete de insumo e ferragem', 'viagem', 1, 180), ('Diária de marceneiro terceiro', 'dia', 0, 320),
                           ('Diária de montador terceiro', 'dia', 0, 300), ('Diária de ajudante', 'dia', 0, 180),
                           ('Diária de vidraceiro / serralheiro', 'dia', 0, 450)):
        r = len(A.ln) + 1
        A.add('', 'Logística' if 'Frete' in nome else 'Diária', nome, '', '', q, un, v, '=ROUND($F%d*$H%d;2)' % (r, r), '', 'logística')
    A.mk['log_ini'], A.mk['log_fim'] = li, len(A.ln)
    A.mk['log_tot'] = A.add('', 'TOTAL DE LOGÍSTICA E DIÁRIAS', '', '', '', '', '', '',
                            '=ROUND(SUM($I$%d:$I$%d);2)' % (li, len(A.ln)))
    r = len(A.ln) + 1
    A.mk['emb'] = A.add('', 'EMBALAGEM', 'caixa e plástico para transportar · % sobre o custo direto', '', '', 1, 'vb',
                        lambda m: '=ROUND((SUM($I$%d:$I$%d)+$I$%d)*Embal;2)' % (m['ite_ini'], m['ite_fim'], m['log_tot']),
                        '=ROUND($F%d*$H%d;2)' % (r, r), '', 'embalagem')
    A.vazia()
    A.add('', '⑤ CONFERÊNCIA — as três têm de dar zero')
    A.mk['conf'] = len(A.ln) + 1
    A.add('', 'nenhuma linha órfã — Σ totais de item × Σ linhas com chave', '', '', '', '', '', '',
          lambda m: '=ROUND(SUM($I$%d:$I$%d)-SUMIF($K$%d:$K$%d;"<>";$I$%d:$I$%d);2)'
          % (m['ite_ini'], m['ite_fim'], m['pec_ini'], m['pec_fim'], m['pec_ini'], m['pec_fim']))
    A.add('', 'nenhuma peça sem preço — linhas com chave e R$ UN zerado', '', '', '', '', '', '',
          lambda m: '=SUMPRODUCT(($K$%d:$K$%d<>"")*($K$%d:$K$%d<>"CHAVE")*($H$%d:$H$%d=0))' % ((m['pec_ini'], m['pec_fim']) * 3))
    A.add('', 'custo direto × itens + logística + embalagem', '', '', '', '', '', '',
          lambda m: '=ROUND($I$%d-SUM($I$%d:$I$%d)-$I$%d-$I$%d;2)' % (m['cd'], m['ite_ini'], m['ite_fim'], m['log_tot'], m['emb']))
    return A, blocos, its


def emitir():
    out = {}
    for amb in L.AMBIENTES:
        A, blocos, its = monta(amb)
        rows = A.resolve()
        cel = lambda c: '' if c is None else (('%g' % c).replace('.', ',') if isinstance(c, float) else str(c))
        tsv = '\n'.join('\t'.join(cel(c) for c in (r + [''] * (11 - len(r)))) for r in rows)
        out[ABA[amb]] = dict(tsv=tsv, n=len(rows), blocos=blocos, mk={k: v for k, v in A.mk.items()},
                             itens=len(its))
    return out


if __name__ == '__main__':
    o = emitir()
    (R / '_abas.json').write_text(json.dumps(o, ensure_ascii=False), encoding='utf-8')
    tot = 0
    for k, v in o.items():
        tot += len(v['tsv'])
        print('%-34s %4d linhas %3d blocos %6d bytes · cd %d mc %d conf %d' % (k, v['n'], len(v['blocos']), len(v['tsv']),
              v['mk']['cd'], v['mk']['mc'], v['mk']['conf']))
    print('TOTAL', tot, 'bytes ·', len(chapas_chaves()), 'cores')
