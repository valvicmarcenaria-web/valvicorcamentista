# -*- coding: utf-8 -*-
"""CASA DANIELA E FRANCISCO — Quarto das Crianças · levantamento de material (sem preço)  [08/12/2026]

Fonte: "Executivo_Quarto_das_Crianças.pdf", Flávia Freitas Arquitetura e Design, set/2026, 9 folhas A3.
Rua Amilcar Vianna Martins, 464 · Buritis · BH. Marcenaria no "Detalhamento Marcenaria" (folhas 01 a 03 de 03).
  Quarto Cecília · armário 265 × 245 × 67 em Bege Papiro Duratex, 2 portas de correr de vidro incolor com
                   perfil dourado; painel em Rosa Milkshake Guararapes com cantos arredondados e borboletas.
  Quarto Fábio   · armário 295 × 245 × 67 em Cinza Puro, 2 portas de correr de vidro fumê com perfil preto;
                   mesa com armário em Savana Dual Syncro (tampo de 7 com pontas arredondadas, painel azul
                   pintado, nichos vermelho e amarelo); painel com prateleiras "de montar" pintado em azul, com
                   pinos em relevo, subindo pela parede e correndo no teto como cortineiro (3,86).
Pintura: MDF cru pintado Sayerlack (azul Y077 e Y157, vermelho X018, amarelo X027, verde M052) → laca por m².
Regra de chapa da casa: 275 × 185 a 80%, número cheio por cor × espessura por ambiente. Fita +10%.
Roda: `python3 levantamento.py` → imprime o resumo e grava QUANTITATIVO.md.
"""
import math, sys, pathlib, collections
R = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(R))
from base import *

PA18, PA15, PA6 = 'MDF Bege Papiro Duratex 18', 'MDF Bege Papiro Duratex 15', 'MDF Bege Papiro Duratex 6'
CZ18, CZ15, CZ6 = 'MDF Cinza Puro 18', 'MDF Cinza Puro 15', 'MDF Cinza Puro 6'
RO18 = 'MDF Rosa Milkshake Guararapes 18'
SV18, SV15, SV6 = 'MDF Savana Dual Syncro 18', 'MDF Savana Dual Syncro 15', 'MDF Savana Dual Syncro 6'
CRU18 = 'MDF Cru 18'


def laca(it, m2, nome='Pintura laca Sayerlack (m²)'): F(it, nome, round(m2, 2), 'Laca / pintura')


def roupeiro(it, L, A, P_, mods, k18, k15, k6, nicho=None):
    """Roupeiro de vidro: tudo na cor (o interior aparece pela porta). mods = larguras dos vãos."""
    nd = len(mods) - 1 + (1 if nicho else 0)
    P(it, 'Lateral', A, P_, 2, k18, (A + P_) / 100)
    P(it, 'Divisória', A - 3.6, P_ - 1, nd, k18, (A - 3.6) / 100)
    P(it, 'Base', L - 3.6, P_, 1, k15, (L - 3.6) / 100)
    P(it, 'Teto', L - 3.6, P_, 1, k15, (L - 3.6) / 100)
    P(it, 'Fundo', L - 2, A - 2, 1, k6, 0)
    P(it, 'Rodapé recuado', L - 3.6, 5, 1, k15, 0)
    for v in mods:
        P(it, 'Maleiro', v - 0.4, P_ - 3, 1, k18, v / 100)
        F(it, 'Cabideiro', 1, 'Cabideiro')
        P(it, 'Prateleira divisória fixa', v - 0.4, P_ - 3, 1, k18, v / 100)
        gavetas(it, 1, v, 30, P_ - 7, k18, pux='espaçado')
    if nicho:
        P(it, 'Prateleira dos nichos', nicho - 0.4, P_ - 3, 3, k18, 3 * nicho / 100)


def portas_vidro(it, n, l, a, vidro, perfil, L, A):
    F(it, f'Porta de correr em vidro {vidro} com perfil {perfil} (m²)', round(n * l * a / 1e4, 2), 'Porta de vidro com perfil')
    F(it, 'Sistema de correr (folha alta)', n, 'Sistema de correr Dominus')
    F(it, f'Tamponamento em perfil metálico {perfil} no contorno (m)', round(2 * (L + A) / 100, 2), 'Perfil metálico de acabamento')


# ══ QUARTO CECÍLIA ════════════════════════════════════════════════════════════
it = item('Quarto Cecília', 'Armário em Bege Papiro com 2 portas de correr de vidro incolor e perfil dourado, LED interno', '265 × 245 × 67')
roupeiro(it, 265, 245, 67, [107, 107], PA18, PA15, PA6, nicho=33)
F(it, 'Cabideiro de baixo (módulo esquerdo)', 1, 'Cabideiro')
P(it, 'Prateleira (módulo direito)', 106.6, 64, 2, PA18, 2 * 1.07)
F(it, 'Suporte de prateleira (jogo)', 2, 'Suporte de prateleira')
portas_vidro(it, 2, 131, 242, 'incolor', 'dourado', 265, 245)
led(it, 2.46)

it = item('Quarto Cecília', 'Painel em Rosa Milkshake com cantos superiores arredondados', '160 × 205')
P(it, 'Painel (uma peça, cantos de raio 20 usinados)', 205, 160, 1, RO18, 2 * 2.05 + 1.6 + 0.4)
P(it, 'Sarrafo de fixação', 200, 10, 3, BR15, 0)

# ══ QUARTO FÁBIO ══════════════════════════════════════════════════════════════
it = item('Quarto Fábio', 'Armário em Cinza Puro com 2 portas de correr de vidro fumê e perfil preto, LED interno', '295 × 245 × 67')
roupeiro(it, 295, 245, 67, [142, 142], CZ18, CZ15, CZ6)
F(it, 'Cabideiro de baixo (módulo esquerdo)', 1, 'Cabideiro')
P(it, 'Prateleira (módulo direito)', 141.6, 64, 2, CZ18, 2 * 1.42)
F(it, 'Suporte de prateleira (jogo)', 2, 'Suporte de prateleira')
portas_vidro(it, 2, 141, 242, 'fumê', 'preto', 295, 245)
led(it, 2.78)

it = item('Quarto Fábio', 'Escrivaninha com armário em Savana: tampo de 7 com pontas curvas, armário de 2 portas, painel azul e coluna de nichos curva', '198 × 245 × 30/60')
# armário de cima (148 × 61 × 30), 2 portas de giro
caixa(it, 148, 61, 30, SV18, base_ext=True, topo_ext=True)
giro(it, 2, 72, 61, SV18, pux='espaçado')
# painel azul atrás da TV, MDF cru pintado Y077
P(it, 'Painel azul (MDF cru)', 148, 102, 1, CRU18, 2 * (1.48 + 1.02))
laca(it, 1.48 * 1.02 * 1.1)
# tampo de 7: duas faces + frente curva em camadas; organizador de 10 no fundo
P(it, 'Tampo · face de cima', 148, 60, 1, SV18, 0)
P(it, 'Tampo · face de baixo', 148, 60, 1, SV18, 0)
P(it, 'Tampo · enchimento', 148, 15, 3, BR15, 0)
P(it, 'Tampo · bordo curvo (3 camadas de 6)', 300, 7, 3, SV6, 3.0)
P(it, 'Organizador do tampo · base e divisórias', 148, 10, 1, SV15, 1.48)
P(it, 'Organizador · divisória', 10, 7, 4, SV15, 0)
# pés curvos (meio cilindro de raio 30, altura 75) e painel de fundo do vão das pernas
P(it, 'Pé · lateral interna', 75, 60, 2, SV18, 2 * 1.35)
P(it, 'Pé · casca curva (3 camadas de 6)', 94, 75, 6, SV6, 2 * 0.75)
P(it, 'Pé · cambotas', 60, 30, 4, BR15, 0)
P(it, 'Painel de fundo do vão das pernas', 90, 75, 1, SV18, 2 * 1.65)
# coluna de nichos à direita (35 a 50 × 245 × 30), lateral externa curva
P(it, 'Coluna · lateral interna', 245, 30, 1, SV18, 2.75)
P(it, 'Coluna · casca curva (3 camadas de 6)', 245, 47, 3, SV6, 2 * 2.45)
P(it, 'Coluna · cambotas e prateleiras dos nichos', 47, 30, 5, SV18, 5 * 0.47)
P(it, 'Coluna · fundo', 245, 35, 1, SV6, 0)
laca(it, 2 * (0.35 * 0.61 + 2 * 0.30 * 0.61 + 2 * 0.35 * 0.30), 'Pintura dos nichos vermelho e amarelo (m²)')
F(it, 'Furação para 3 spots embutidos', 3, 'Furação de spot')

it = item('Quarto Fábio', 'Painel de parede em Savana com porta de correr de passagem revestida', '≈194 × 245 · porta 80 × 210')
painel(it, 194, 245, SV18)
porta_passagem(it, 80, 210, SV18, 'correr')

it = item('Quarto Fábio', 'Painel de prateleiras de montar pintado em azul, com pinos em relevo, coluna e cortineiro no teto com LED', 'coluna 75 × 38 × 245 · teto 386 × 38')
P(it, 'Coluna · frente (MDF cru)', 245, 75, 1, CRU18, 2 * 2.45)
P(it, 'Coluna · laterais', 245, 38, 2, CRU18, 2 * 2.45)
P(it, 'Coluna · cambotas', 72, 35, 4, BR15, 0)
P(it, 'Teto · face de baixo (2 peças)', 193, 38, 2, CRU18, 2 * 1.93)
P(it, 'Teto · frente do cortineiro (2 peças)', 193, 15, 2, CRU18, 2 * 1.93)
P(it, 'Teto · sarrafos', 193, 10, 4, BR15, 0)
P(it, 'Prateleira de montar · peças da caixa 35 × 10 × 10', 35, 10, 4 * 5, CRU18, 0)
P(it, 'Prateleira de montar · cabeceiras', 10, 10, 2 * 5, CRU18, 0)
F(it, 'Fixação invisível das prateleiras', 5, 'Fixação invisível')
laca(it, 0.75 * 2.45 + 2 * 0.38 * 2.45 + 3.86 * 0.38 + 3.86 * 0.15 + 5 * (4 * 0.35 * 0.10 + 2 * 0.01))
F(it, 'Pinos em relevo (coluna ≈ 210, teto ≈ 160, prateleiras 30)', 400, 'Pino em relevo')
led(it, 4.16)

AREA, APROV = 2.75 * 1.85, 0.80
AMBIENTES = list(dict.fromkeys(i['amb'] for i in ITENS))


def chapas(amb=None):
    out = collections.defaultdict(lambda: [0.0, 0])
    for a in ([amb] if amb else AMBIENTES):
        m2 = collections.defaultdict(float)
        for it in ITENS:
            if it['amb'] != a: continue
            for _n, c, l, q, k, _f in it['pecas']: m2[k] += c * l * q / 1e4
        for k, v in m2.items():
            out[k][0] += v; out[k][1] += math.ceil(round(v / (AREA * APROV), 4))
    return dict(out)


def fita(amb=None):
    f = collections.defaultdict(float)
    for it in ITENS:
        if amb and it['amb'] != amb: continue
        for _n, _c, _l, q, k, fm in it['pecas']: f[k] += fm * q * 1.10
    return dict(f)


def ferragens(amb=None):
    f = collections.defaultdict(float)
    for it in ITENS:
        if amb and it['amb'] != amb: continue
        for n, q, k in it['ferr']: f[k] += q
    return dict(f)


def num(v, d=1):
    t = f'{v:,.0f}' if float(v).is_integer() else f'{v:,.{d}f}'
    return t.replace(',', '@').replace('.', ',').replace('@', '.')


DUVIDAS = [
 'Pinos em relevo do painel de montar (coluna, teto e prateleiras): são peças de MDF aplicadas, usinagem, ou só pintura/adesivo? Contei ≈ 400 pinos a R$ 6 (estimado). É o item que mais pesa entre os incertos.',
 'Borboletas douradas do painel da Cecília: são decoração da cliente ou nossas? Ficaram fora.',
 'Portas de vidro com perfil (dourado na Cecília, preto no Fábio): usei R$ 660/m², o preço da porta reflecta com perfil, e sistema de correr de folha alta. O contorno em perfil metálico ("tamponamento") entrou a R$ 60/m, estimado.',
 'Cecília: a elevação cota 1,17 + 1,47 nas portas. Li como 2 folhas iguais de 131 × 242, cobrindo também a coluna de nichos.',
 'Fábio: o painel de parede em Savana com a porta de correr de 80 × 210 (folha 02) é da marcenaria? A planta mostra a porta do quarto de giro. Se a porta não for nossa, sai o kit e a folha.',
 'Fábio: a escrivaninha tem pontas curvas no tampo, nos pés e na coluna de nichos. Fiz em MDF de 6 curvado em 3 camadas, e o item ficou como Complexo.',
 'MDF cru (peças pintadas) não tem preço na base: usei o do Branco TX 18 (R$ 400).',
 'Spots dicroicos na escrivaninha: só a furação é nossa; lâmpada, spot e elétrica são da obra.',
 'Fita de LED do quarto da Cecília: contei só a do armário (2,46 m). A linha de 2,81 m na parede de cima da planta não aparece em nenhuma elevação. Ela é da marcenaria?',
 'Confirmar se Bege Papiro, Cinza Puro, Rosa Milkshake e Savana Dual Syncro existem em 6, 15 e 18 no fornecedor.',
]


def relatorio():
    L = ['# Casa Daniela e Francisco · Quarto das Crianças — quantitativo de material', '',
         'Sem preço. Chapa 275 × 185 a 80%, número cheio por cor × espessura em cada ambiente. Fita com 10% de perda. '
         'Fonte: executivo da Flávia Freitas Arquitetura, set/2026.', '',
         '## Resumo', '', '| Material | m² de peças | Chapas |', '|---|---:|---:|']
    tot = chapas()
    for k, (m2, n) in sorted(tot.items()): L.append(f'| {k} | {num(m2)} | {n} |')
    L.append(f'| **Total** | **{num(sum(v[0] for v in tot.values()))}** | **{sum(v[1] for v in tot.values())}** |')
    L += ['', '| Fita de borda | metros |', '|---|---:|']
    for k, v in sorted(fita().items()):
        if v: L.append(f'| {k.replace("MDF ", "Fita ")} | {num(round(v))} |')
    L += ['', '| Ferragens e terceiros | qtd |', '|---|---:|']
    for k, v in sorted(ferragens().items()): L.append(f'| {k} | {num(round(v, 2), 2)} |')
    L += ['', '## Por ambiente', '']
    for a in AMBIENTES:
        its = [i for i in ITENS if i['amb'] == a]; ch = chapas(a)
        L += [f'### {a} · {len(its)} itens · {sum(v[1] for v in ch.values())} chapas', '']
        L += [f'- {i["movel"]} — {i["medida"]}' for i in its]
        L += ['', '| Material | m² | Chapas |', '|---|---:|---:|'] + [f'| {k} | {num(m2)} | {n} |' for k, (m2, n) in sorted(ch.items())]
        L.append('')
    L += ['## Dúvidas para a arquiteta', ''] + [f'{i}. {d}' for i, d in enumerate(DUVIDAS, 1)]
    return '\n'.join(L) + '\n'


if __name__ == '__main__':
    (R / 'QUANTITATIVO.md').write_text(relatorio(), encoding='utf-8')
    tot = chapas()
    print(f'{len(AMBIENTES)} ambientes · {len(ITENS)} itens · {sum(v[1] for v in tot.values())} chapas')
    for k, (m2, n) in sorted(tot.items()): print(f'  {k:34s} {m2:7.2f} m²  {n} chapas')
    for k, v in sorted(ferragens().items()): print(f'  {k:34s} {v:g}')
