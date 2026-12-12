# -*- coding: utf-8 -*-
"""ATTOS HENRIQUE · Costa Laguna — insumos do PEDIDO (escopo de venda, contrato de 06/11/2026)  [12/12/2026]

⭐ As peças NÃO são relidas aqui: vêm do motor do projeto (../attos-costa-laguna/levantamento.py), que leu o
  executivo Rev. 03 peça a peça. Este arquivo só (1) tira o que saiu da venda, (2) aplica as regras de insumo
  que o motor de orçamento não aplicava e (3) troca serviço por insumo onde é insumo que se compra.

(1) FORA DO PEDIDO: armário complementar do gourmet, painel liso e cabeceira estofada da suíte, mesas de
    cabeceira (e o painel da rouparia, que nem chegou ao motor). Pedra é da marmoraria.
(2) REGRAS APLICADAS SOBRE O MOTOR:
    · Escopo de venda: "portas, frentes e prateleiras com vão acima de 70 cm em 18 mm" — o motor lançava portas e
      frentes em 15. Aqui vão a 18. Caixaria segue 15, fundos 6, painéis 15.
    · Regra 21: interior de armário FECHADO em Branco TX (divisórias, fundos, base de armário de piso, caixas de
      gaveta). Ficam na cor: armários com PORTA DE VIDRO (o interior aparece), o vão aberto da coluna, e a BASE de
      móvel suspenso (aparece por baixo).
    · Regra 6: perfil de proteção de piso em todo painel/móvel que toca o chão (o escopo deixa o perfil "a definir
      em protótipo" — a metragem já vale para qualquer solução).
(3) INSUMOS NO LUGAR DE SERVIÇO: estofado da suíte 01 em espuma D33 45 mm + tecido (como na Raquel); miolo G-Door
    e metalon anti-empeno das portas ripadas; vidro em m².
⚠ COR: o contrato diz "MDF nos padrões que serão definidos entre as partes". Tudo o que aparece está como
  'MDF cor a definir' — a quebra por padrão sai quando as cores forem fechadas.
"""
import contextlib, importlib.util, io, pathlib, sys
from base import *

_D = pathlib.Path(__file__).resolve().parent.parent / 'attos-costa-laguna'
sys.path.insert(0, str(_D))
_s = importlib.util.spec_from_file_location('attos_lev', _D / 'levantamento.py')
_L = importlib.util.module_from_spec(_s)
with contextlib.redirect_stdout(io.StringIO()):
    _s.loader.exec_module(_L)
sys.path.remove(str(_D))

# ⭐ [Jonathan 12/12/2026] "a cor a definir será um madeirado ... pode considerar um nogueira persa"
CO = lambda e: f'MDF Nogueira Persa {e}'
BR = {15: BR15, 18: BR18, 6: BR6}

FORA = {('Gourmet', 'Armário complementar com portas de vidro'), ('Suíte', 'Painel liso da cabeceira'),
        ('Suíte', 'Cabeceira estofada'), ('Suíte', 'Mesas de cabeceira')}

# nome do item no pedido (escopo de venda) para cada móvel do motor
ITEM = {
    'Painel do hall com porta de lavanderia': 'Painel do hall', 'Bit de canto do painel': 'Painel do hall',
    'Porta pivotante ripada · vestiário': 'Painel ripado do corredor',
    'Porta pivotante ripada · despensa': 'Painel ripado do corredor',
    'Armário superior': 'Armário superior, bancada e armário inferior',
    'Bancada e mesa': 'Armário superior, bancada e armário inferior',
    'Armário inferior': 'Armário superior, bancada e armário inferior',
    'Rack de TV': 'Rack de TV suspenso',
}

# interior de armário fechado → Branco TX (regra 21), por móvel e por trecho do nome da peça
BRANCO = {
    'Aparador suspenso': ('divisória', 'fundo', 'gaveta interna'),
    'Coluna de eletrodoméstico': ('fundo do armário de cima',),
    'Armário superior': ('divisória', 'fundo'),
    'Armário inferior': ('divisória', 'base', 'fundo', 'caixa da gaveta'),
    'Rack de TV': ('divisória', 'fundo', 'caixa do gavetão'),
    'Cabeceira estofada': ('base da cabeceira', 'sarrafo'),
}
FRENTE = ('porta ', 'porta 4', 'frente', 'basculante')     # portas e frentes → 18 (pele de porta fica 6)

# perfil de proteção de piso, metros de frente que tocam o chão (regra 6)
PISO = {
    'Painel do hall com porta de lavanderia': (0.31 + 0.93, 'painéis fixos de 31 e 93 (a porta não leva)'),
    'Bit de canto do painel': (0.23, 'bit de 23'),
    'Coluna de eletrodoméstico': (0.98, 'frente de 98'),
    'Painel ripado do corredor': (6.26 - 2 * 0.87, 'painel de 626 menos as duas pivotantes de 87'),
    'Cristaleira': (1.44, 'frente de 144'),
    'Painel ripado de fundo': (3.16, 'duas faixas de 158'),
    'Armário inferior': (2.28, 'rodapé de 228'),
    'Painel ripado com duas portas de manutenção': (2.635, 'base de 263,5 (portas de manutenção à parte)'),
    'Painel liso': (3.00, 'duas metades de 150'),
    'Painel ripado da cabeceira': (2.00, 'duas faixas de 100'),
    'Parede painelada da TV': (0.09 + 0.18 + 2.56, 'testeiras de 9 e 18 e módulo de 256 (portas à parte)'),
}

VIDRO = {  # ⭐ escopo: "Aéreo da cozinha: dobradiça black Bigfer e vidro Reflecta fumê"
    'Armário superior com portas de vidro': ('Vidro reflecta fumê', 70.8, 95, 4),
    'Cristaleira': ('Vidro reflecta', 70, 269, 2),
}

_its = {}
for m in _L.M:
    if (m.amb, m.nome) in FORA: continue
    nome_item = ITEM.get(m.nome, m.nome)
    chave = (m.amb, nome_item)
    if chave not in _its:
        _its[chave] = item(m.amb, nome_item, '')
    it = _its[chave]
    sub = '' if nome_item == m.nome else f'{m.nome} · '
    vidro_porta = m.nome in VIDRO

    for p in m.pecas:
        n, c, l, esp, mat, q, fm = p[0], p[1], p[2], p[3], p[4], p[5], p[6]
        low = n.lower()
        e = esp
        if any(low.startswith(f) or f in low for f in FRENTE) and 'pele' not in low and esp == 15:
            e = 18
        branco = any(t in low for t in BRANCO.get(m.nome, ())) and not vidro_porta
        k = BR[e] if branco else CO(e)
        # ripas: o motor lança a ÁREA EQUIVALENTE (n × 2,2 de largura); aqui vira n ripas de 2,2 × comprimento
        if 'ripas de' in low:
            nr = int(n.split()[0])
            P(it, f'{sub}{n}', l, round(c / nr, 2), nr, k, round(fm / nr, 2))
            F(it, f'{sub}usinagem de {nr} ripas', nr, 'Usinagem de ripa')
        elif n == 'módulo central da TV' and l > 185:
            # 256 × 207 não cabe na chapa (185 de largura): duas metades de 128 × 207, junta vertical atrás da TV
            P(it, f'{sub}Módulo central da TV · metades com junta atrás da TV', c / 2, l, 2 * q, k, fm / 2 + l / 100)
        else:
            if 'caixa' in low and fm == 0 and 'fundo' not in low:
                fm = round(c / 100, 2)          # caixa de gaveta: fita na aresta de cima, como gavetas() da casa
            P(it, f'{sub}{n[0].upper() + n[1:]}', c, l, q, k, fm)

    for n, q, _u in m.ferr:
        low = n.lower()
        if 'dobradiça' in low:
            F(it, f'{sub}{n}', q, 'Dobradiça black Bigfer' if m.nome == 'Armário superior com portas de vidro'
              else 'Dobradiça Hettich')   # ⚠ chave nova: black Bigfer, por instrução do escopo
        elif 'corrediça' in low: F(it, f'{sub}{n}', q, 'Corrediça Hettich')
        elif 'aventos' in low or 'hk-xs' in low: F(it, f'{sub}{n}', q, 'Articulador Blum HK-xs')
        elif 'pivô' in low: F(it, f'{sub}{n}', q, 'Sistema pivotante')          # ⚠ chave nova
        elif 'tip-on' in low: F(it, f'{sub}{n} (só se necessário)', q, 'Pulsador Blum TIP-ON')  # ⚠ chave nova
        elif 'suporte de prateleira' in low: F(it, f'{sub}{n}', q, 'Suporte de prateleira')
        elif 'alma de aço' in low: F(it, f'{sub}{n}', q, 'Alma de aço')
        else: F(it, f'{sub}{n}', q, n)

    for n, q, _u in m.terc:
        low = n.lower()
        if 'g-door' in low: F(it, f'{sub}{n} (m²)', round(q, 3), 'Miolo G-Door')           # ⚠ chave nova
        elif 'metalon' in low: F(it, f'{sub}{n}', q, 'Perfil de metalon anti-empeno')     # ⚠ chave nova
        elif 'cava' in low: F(it, f'{sub}{n} (m)', q, 'Cava usinada')
        elif 'estofamento' in low: estofado(it, 192, 120, 1, 'Cabeceira')                  # 192 × 120 do motor
        # "Painel ripado, mão de obra" e "Filetagem de ripa" são serviço: a fita já está na peça

    if m.nome in VIDRO:
        tipo, vc, vl, vq = VIDRO[m.nome]
        M2(it, f'{tipo} · porta {vc:g} × {vl:g}', vc, vl, vq, tipo)
        F(it, 'Perfil de alumínio da porta de vidro (m)', round(2 * (vc + vl) / 100 * vq, 2),
          'Perfil de alumínio para porta de vidro')     # ⚠ chave nova · PREMISSA: perímetro de cada folha

    if m.nome in PISO:
        piso(it, PISO[m.nome][0])

# a mesa avança com apoio metálico na ponta — "a pedra é de terceiro, o apoio é nosso" (escopo)
F(_its[('Escritório', 'Armário superior, bancada e armário inferior')],
  'Apoio metálico da ponta da mesa', 1, 'Apoio metálico da mesa')        # ⚠ chave nova

# ⭐ [Jonathan 12/12/2026] "não deixe de considerar as ferragens em todos" — suspensores dos móveis suspensos.
#   ⚠ PREMISSA: um par por metro de móvel suspenso (arredondado para cima).
for (_a, _n), _p in {('Cozinha', 'Armário superior com portas de vidro'): 3,     # 283
                     ('Jantar', 'Aparador suspenso'): 4,                         # 308
                     ('Escritório', 'Armário superior, bancada e armário inferior'): 2,   # aéreo de 190
                     ('Sala de TV', 'Rack de TV suspenso'): 4}.items():          # 400
    F(_its[(_a, _n)], 'Suspensor de armário (par)', _p, 'Suspensor de armário')

for (amb, nome), it in _its.items():
    it['medida'] = '—'

PENDENTE = [
    'Cor: lançado em MDF Nogueira Persa [Jonathan 12/12] — o contrato ainda diz "padrões a definir entre as partes".',
    'Suspensores: um par por metro de móvel suspenso (premissa).',
    'Hóspedes · painel liso (cortesia): sem medida — "fecha a medida na medição". Não lançado.',
    'LED: o escopo fala em "iluminação em LED embutida" e no ponto de alimentação da cozinha, mas nenhuma das 11 '
    'pranchas indica LED. Não lançado — definir onde vai e quantos metros.',
    'Espessura do vidro reflecta das portas não está no projeto.',
    'Perfil de alumínio das portas de vidro: premissa de perímetro inteiro de cada folha.',
    'Perfil de proteção na base dos painéis: modelo a definir em protótipo; metragem já lançada.',
    'Pulsador TIP-ON nas portas de manutenção só se necessário — lançado para compra condicionada.',
]
