# -*- coding: utf-8 -*-
"""CASA JÓRIA E LEANDRO — levantamento grupo A  [09/12/2026]
Folhas 15 (painel, rack, aparador e espelho da Sala integrada), 16 (cristaleira; bancada da cozinha,
vistas 1, 2 e 3; porta pano de prato) e 17 (isométricas da bancada, torre quente, armários 1 e 2).
Conferido com a planta 11 e os cortes A-A (f. 12) e C-C (f. 13). Leitura completa em _leitura-A.md.
"≈" = medida estimada pela escala ou deduzida (ver Dúvidas).
Cores: Sala — painéis e cristaleira em Gianduia Puro Duratex; rack e aparador em Arenas Eucatex.
       Cozinha — aéreos em Gianduia Puro; bancada, ilha, torre quente e armários 1 e 2 em Arenas.
       Interior em Branco (nota das folhas), exceto cristaleira (portas de vidro) e nicho da lava-louças.
Puxador em todos os móveis com porta/gaveta: cava esculpida chanfrada 45°.
⛔ FORA: bancadas e ilha em granito Preto São Gabriel (a ilha é existente), sóculos de alvenaria
   revestidos em granito, cooktop, forno, micro-ondas, lava-louças, geladeira, cuba, torneira, TV.
"""
from base import *

GI6 = 'MDF Gianduia Puro Duratex 6'      # fundo aparente da cristaleira (⚠ conferir se há em 6 mm)


def bascula_cima(it, l, a, mat):
    """Báscula de aéreo (abre para cima): 2 dobradiças + 2 pistões + cava chanfrada."""
    P(it, 'Báscula (abre para cima)', a, l, 1, mat)
    F(it, 'Dobradiça (báscula)', 2, 'Dobradiça Hettich')
    F(it, 'Pistão com amortecimento (báscula)', 2, 'Pistão com amortecimento')
    puxador(it, l, 'chanfrado')


def cava_led(it, m, nome='Cava para fita de LED (m)'):
    """"Cava ao fundo/acima para iluminação com fita de LED": usinagem + LED no comprimento."""
    F(it, nome, round(m, 2), 'Cava usinada')
    led(it, round(m, 2))


# ══ SALA INTEGRADA ═══════════════════════════════════════════════════════
# Folha 15, detalhe 1 (escala 1:25 e 1:30) + corte A-A (folha 12): parede de 308 + 100 + 100 (+ cortina).
it = item('Sala integrada', 'Painel liso de TV em Gianduia, cava de LED acima e abaixo', '308 × 100 × 1,8')
# painel suspenso de 85 a 185 do piso; 308 > chapa → 3 placas de ≈102,7 (juntas sem fita)
P(it, 'Painel liso de TV (placa)', 100, 102.7, 3, GI18, round((2 * 308 + 2 * 100) / 3 / 100, 2))
P(it, 'Sarrafo de fixação', 100, 10, 7, BR15, 0)
cava_led(it, 2 * 3.08, 'Cava acima e ao fundo para LED (m)')

it = item('Sala integrada', 'Painel em Gianduia com espelho lapidado 80 (faixas de 10)', '100 × 250 × 1,8')
painel(it, 100, 250, GI18, 'Painel do espelho')
M2(it, 'Espelho simples lapidado instalado no painel', 250, 80, 1, 'Espelho prata colado')

it = item('Sala integrada', 'Painel frisado em Gianduia, frisos a cada 5 cm', '100 × 250 × 1,8')
painel(it, 100, 250, GI18, 'Painel frisado')
F(it, 'Frisos a cada 5 cm (19 × 2,50 m)', 47.5, 'Usinagem de friso')

it = item('Sala integrada', 'Rack em Arenas, 4 portas de giro, prateleiras internas, rodapé recuado', '358 × 55 × 50')
P(it, 'Tampo (358 em 2 placas)', 179, 50, 2, AN18, round((358 + 2 * 50) / 2 / 100, 2))
P(it, 'Lateral aparente (lado direito)', 50, 50, 1, AN18, 1.0)
P(it, 'Lateral de encosto (parede)', 50, 50, 1, BR15, 0.5)
P(it, 'Divisória', 46.4, 49, 3, BR15, 0.46)
P(it, 'Base', 177.5, 49, 2, BR15, 1.78)
P(it, 'Fundo', 178, 48, 2, BR6, 0)
giro(it, 2, 89, 48, AN18)
giro(it, 2, 90, 48, AN18)
prat(it, 4, 88, 49, BR18)
P(it, 'Rodapé recuado 5 (348 em 2 placas)', 174, 5, 2, AN18, 1.74)
P(it, 'Travessa do rodapé', 40, 5, 4, BR15, 0)

it = item('Sala integrada', 'Aparador suspenso em Arenas, 4 gavetas', '200 × 15 × 48')
P(it, 'Tampo', 200, 48, 1, AN18)
P(it, 'Base aparente (vista por baixo)', 200, 48, 1, AN18)
P(it, 'Lateral (topo)', 11.4, 48, 2, AN18)
P(it, 'Divisória', 11.4, 46, 3, BR15, 0.11)
P(it, 'Fundo', 198, 13, 1, BR6, 0)
gavetas(it, 4, 49.5, 11.4, 45, AN18)
F(it, 'Fixação do aparador suspenso no painel', 4, 'Fixação invisível')

it = item('Sala integrada', 'Espelho lapidado colado na parede, 3 peças (77 + 78 + 78)', '233 × 240')
M2(it, 'Espelho lapidado 77 × 240', 240, 77, 1, 'Espelho prata colado')
M2(it, 'Espelho lapidado 78 × 240', 240, 78, 2, 'Espelho prata colado')
F(it, 'Recorte no espelho para ponto elétrico', 2, 'Recorte em espelho')   # ⚠ chave nova, a cotar

# Folha 16, detalhe 1: sobre sóculo de alvenaria 10 (fora), base recuada 5.
it = item('Sala integrada', 'Cristaleira em Gianduia, 2 portas reflecta bronze, prateleiras de vidro, LED nas laterais',
          '76 × 250 × 24')
P(it, 'Lateral aparente', 240, 24, 2, GI18, 2.64)
P(it, 'Base (aparente pelo vidro)', 73, 24, 1, GI18, 0.73)
P(it, 'Teto (aparente pelo vidro)', 73, 24, 1, GI18, 0.73)
P(it, 'Fundo aparente', 238, 74, 1, GI6, 0)
M2(it, 'Porta de giro em reflecta bronze', 240, 38, 2, 'Porta de vidro reflecta bronze')
F(it, 'Dobradiça (porta de vidro)', 2 * ndob(240), 'Dobradiça Hettich')
M2(it, 'Prateleira em vidro temperado incolor', 72, 21, 5, 'Vidro temperado 8 mm')
F(it, 'Suporte de prateleira de vidro (jogo)', 5, 'Suporte de prateleira')
cava_led(it, 2 * 2.40, 'Cava nas laterais para LED (m)')


# ══ COZINHA ══════════════════════════════════════════════════════════════
# Folha 16, vistas 1, 2 e 3 + folha 17, isométrica 1 + corte C-C (f. 13).
# Bancada em L: parede do cooktop 237 (177 + canto 60) e parede da pia 255 (60 + 195).
# Armários inferiores: 75 de altura sobre sóculo de alvenaria 10 (fora) + granito 5 (fora); prof. ≈55.
it = item('Cozinha', 'Aéreo do cooktop em Gianduia: 3 portas de giro e 2 básculas, cava de LED',
          '237 × 100 × 35')
caixa(it, 237, 100, 35, GI18, ndiv=2, base_ext=True, lat_ext=1)
giro(it, 1, 48, 100, GI18)
bascula_cima(it, 80, 49, GI18)
bascula_cima(it, 80, 51, GI18)
giro(it, 1, 54, 100, GI18)
giro(it, 1, 55, 100, GI18)
prat(it, 2, 45, 35)                      # vão da porta 48
prat(it, 1, 77, 35, BR18)                # divisão entre as básculas
prat(it, 2, 106, 35, BR18)               # vão das portas 54 + 55
cava_led(it, 2.37, 'Cava ao fundo para LED (m)')

it = item('Cozinha', 'Aéreo da pia em Gianduia, 2 portas de giro, cava de LED', '65 × 100 × 35')
caixa(it, 65, 100, 35, GI18, base_ext=True)
giro(it, 2, 32.5, 100, GI18)
prat(it, 2, 62, 35)
cava_led(it, 0.65, 'Cava ao fundo para LED (m)')

it = item('Cozinha', 'Inferior do cooktop em Arenas: porta 24, porta tempero 24, nicho do forno 80',
          '128 × 75 × ≈55')
P(it, 'Lateral aparente (extremidade junto à ilha)', 75, 55, 1, AN18, 1.3)
P(it, 'Divisória', 72, 54, 2, BR15, 0.72)
P(it, 'Base', 125, 55, 1, BR15, 1.25)
P(it, 'Travessa superior (sob o granito)', 125, 10, 2, BR15, 0)
P(it, 'Fundo', 48, 73, 1, BR6, 0)        # só nos módulos de 24; nicho do forno aberto atrás
giro(it, 1, 24, 75, AN18)
prat(it, 1, 21, 55)
P(it, 'Porta tempero deslizante · frente', 75, 24, 1, AN18)
F(it, 'Ferragem da porta tempero deslizante', 1, 'Porta tempero / pano de prato')
puxador(it, 24, 'chanfrado')
P(it, 'Nicho do forno · base de apoio', 77, 53, 1, BR15, 0.77)
P(it, 'Nicho do forno · acabamento abaixo do forno', 80, 10, 1, AN18)

it = item('Cozinha', 'Armário de canto em L em Arenas, porta de abertura dupla com canto em L (49 + 56)',
          '109 + 56 × 75 × ≈55')
P(it, 'Lateral / divisória', 72, 54, 2, BR15, 0.72)
P(it, 'Base (perna do cooktop, com o canto)', 106, 55, 1, BR15, 0.49)
P(it, 'Base (perna da pia)', 56, 55, 1, BR15, 0.56)
P(it, 'Travessa superior (sob o granito)', 81, 10, 2, BR15, 0)
P(it, 'Fundo', 107, 73, 1, BR6, 0)
P(it, 'Fundo', 56, 73, 1, BR6, 0)
P(it, 'Porta de abertura dupla em L · folha 49', 75, 49, 1, AN18)
P(it, 'Porta de abertura dupla em L · folha 56', 75, 56, 1, AN18)
F(it, 'Dobradiça (folha no corpo + articulação entre folhas)', 4, 'Dobradiça Hettich')
puxador(it, 56, 'chanfrado')
prat(it, 1, 106, 55, BR18)
prat(it, 1, 56, 55)

it = item('Cozinha', 'Inferior da pia em Arenas: porta 56, porta pano de prato ripada 15, nicho da lava-louças 68',
          '139 × 75 × ≈55')
P(it, 'Lateral aparente (fim da bancada)', 75, 55, 1, AN18, 1.3)
P(it, 'Lateral do nicho da lava-louças (aparente)', 72, 54, 1, AN18, 0.72)
P(it, 'Divisória', 72, 54, 1, BR15, 0.72)
P(it, 'Base (pia + pano de prato)', 71, 55, 1, BR15, 0.71)
P(it, 'Travessa superior (sob o granito)', 71, 10, 2, BR15, 0)
P(it, 'Fundo (pia + pano de prato)', 71, 73, 1, BR6, 0)
giro(it, 1, 56, 75, AN18)                # sob a cuba: sem prateleira
P(it, 'Porta pano de prato · ripas vazadas de 2', 75, 2, 5, AN18, 1.5)
P(it, 'Porta pano de prato · travessa de amarração', 13, 4, 2, AN18, 0)
F(it, 'Porta pano de prato · usinagem das ripas', 5, 'Usinagem de ripa')
F(it, 'Ferragem da porta pano de prato deslizante', 1, 'Porta tempero / pano de prato')
P(it, 'Nicho da lava-louças · base elevada', 68, 55, 1, AN18, 0.68)
P(it, 'Nicho da lava-louças · frente da base', 68, 11, 1, AN18)

# Folha 16, vista "2" (a terceira: face da ilha) + isométrica da folha 17. Ilha 90 × 184 existente.
it = item('Cozinha', 'Armário sob a ilha existente em Arenas: 1 porta, 2 gavetões, 4 gavetas',
          '119 × 75 × ≈55')
caixa(it, 119, 75, 55, AN18, ndiv=2, lat_ext=0)
giro(it, 1, 40, 75, AN18)
prat(it, 1, 37, 55)
gavetas(it, 4, 40, 19, 52, AN18)
gavetas(it, 1, 39, 37, 52, AN18, nome='Gavetão')
gavetas(it, 1, 39, 36, 52, AN18, nome='Gavetão')
P(it, 'Lateral de fechamento aparente (trecho de 60)', 75, 60, 1, AN18, 1.35)

# Folha 17, detalhe 2: total 160 (78 sobre a geladeira + 82 da torre); sóculo de alvenaria (fora).
it = item('Cozinha', 'Torre quente em Arenas: 4 portas de giro, nicho do micro-ondas com moldura, '
          '3 nichos deslizantes', '82 × 250 × ≈76')
caixa(it, 82, 240, 76, AN18)
P(it, 'Travessa / prateleira estrutural (nicho do micro)', 79, 75, 3, BR15, 0.79)
giro(it, 2, 41, 59, AN18)
prat(it, 1, 79, 76, BR18)
P(it, 'Moldura tipo báscula do micro-ondas (com recorte)', 82, 51, 1, AN18)
giro(it, 2, 41, 130, AN18)
gavetas(it, 3, 76, 20, 72, BR15, pux='espaçado', nome='Nicho deslizante interno')

it = item('Cozinha', 'Armário sobre a geladeira em Arenas, 2 portas de giro', '78 × 50 × ≈76')
caixa(it, 78, 50, 76, AN18, base_ext=True, lat_ext=1)
giro(it, 2, 39, 50, AN18)
prat(it, 1, 75, 76, BR18)

# Folha 17, detalhe 3: 55 × 240 sobre sóculo 10 (fora); 6 nichos internos com corrediça.
it = item('Cozinha', 'Armário 1 em Arenas, 1 porta de giro, 6 nichos deslizantes internos', '55 × 250 × 62')
caixa(it, 55, 240, 62, AN18)
giro(it, 1, 55, 240, AN18)
gavetas(it, 6, 51, 20, 58, BR15, pux='espaçado', nome='Nicho deslizante interno')

# Folha 17, detalhe 4: 40 × 240 sobre sóculo 10 (fora); 8 nichos (4 × 32 + 4 × 25).
it = item('Cozinha', 'Armário 2 em Arenas, 1 porta de giro, prateleiras internas', '40 × 250 × 56')
caixa(it, 40, 240, 56, AN18)
giro(it, 1, 40, 240, AN18)
prat(it, 7, 36, 56)
