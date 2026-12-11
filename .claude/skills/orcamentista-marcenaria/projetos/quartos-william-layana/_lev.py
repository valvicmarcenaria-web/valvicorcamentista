# -*- coding: utf-8 -*-
"""QUARTOS WILLIAM E LAYANA — levantamento peça a peça  [11/12/2026]
Fonte: "QUARTOS_LAY_E_WILLIAM_-_MENINAS.pdf", Vanessa Azevedo, dezembro/2026, 9 folhas, sem escala.
Cotas lidas das elevações; "≈" = medida lida pela proporção do desenho (ver DÚVIDAS em LEITURA.md).
⛔ FORA: estofado da cabeceira da Luísa ("Factor Rosé · fornecedor contato do cliente"), papel de parede,
   cortinas, cômoda e cama (móveis soltos), arandelas, móveis existentes (só o tampo novo é nosso).
"""
import math
from base import *


def painel_led(it, nome, L, A, mat, piso=True, led_m=0, recorte=0, frisos=0):
    """Painel de parede em MDF 18, afastado da parede por sarrafos para a luz indireta no contorno.
    Peças de até 120 de largura (emenda no friso), sarrafos de 15 a cada 60, perfil de piso se toca o chão.
    `recorte` = metros de contorno recortado na CNC (curvas, ondas); `frisos` = metros de friso nas emendas."""
    fl = math.ceil(L / 120)
    P(it, nome, A, round(L / fl, 1), fl, mat, 2 * (A + L / fl) / 100)
    P(it, f'{nome} · sarrafo de afastamento', A, 7, math.ceil(L / 60) + 1, BR15, 0)
    if piso: F(it, f'{nome} · perfil de proteção de piso (m)', round(L / 100, 2), 'Perfil de proteção de piso')
    if recorte: F(it, f'{nome} · recorte curvo na CNC (m)', recorte, 'Recorte CNC')
    if frisos: F(it, f'{nome} · friso nas emendas (m)', frisos, 'Usinagem de friso')
    if led_m: led(it, led_m)


# ══ QUARTO LUÍSA ═════════════════════════════════════════════════════════════
A1 = 'Quarto Luísa'

# E1 (folha 2) — cabeceira: painel 290 × 110 do piso, lateral curva, luz indireta no topo e na curva.
# A parte estofada é do fornecedor do cliente; a nossa é o painel que a recebe e a luz.
it = item(A1, 'Painel da cabeceira com lateral curva e luz indireta, pronto para receber o estofado',
          '290 × 110 do piso · lateral curva · LED no topo e na curva')
painel_led(it, 'Painel da cabeceira', 290, 110, BR18, led_m=4.2, recorte=0.6)

# E2 (folha 3) — tampo novo em MDF Quartzo sobre o móvel existente, 178 × 40.
it = item(A1, 'Tampo em MDF Quartzo sobre o móvel existente', '178 × 40 · sobre o móvel existente')
P(it, 'Tampo', 178, 40, 1, QZ18)

# E3 (folha 4) — painel da TV em Sal Rosa, 130 × 160 de recorte curvo (topo a 230 do piso), luz indireta no
# contorno, e embaixo o painel em Quartzo até ≈ 95 do piso, com a base em onda do Sal Rosa por cima.
it = item(A1, 'Painel da TV em Sal Rosa de contorno curvo com luz indireta, sobre painel em Quartzo',
          'Sal Rosa 130 × 160 (topo a 230) · Quartzo 130 × ≈ 95 do piso · LED no contorno')
painel_led(it, 'Painel Sal Rosa', 130, 160, SR18, piso=False, led_m=4.3, recorte=3.2)
painel_led(it, 'Painel Quartzo', 130, 95, QZ18, recorte=1.4)
F(it, 'Recorte para a passagem dos cabos da TV (un)', 1, 'Caixa de passagem')

# ══ QUARTO MARIA GABRIELA ════════════════════════════════════════════════════
A2 = 'Quarto Maria Gabriela'

# E1 (folha 6) — painel Sal Rosa em L na parede da cama: faixa superior 365 × 60 e coluna 98 × 210,
# moldurando o papel de parede com canto arredondado; luz indireta na borda interna; frisos nas emendas.
it = item(A2, 'Painel em Sal Rosa em L moldurando o papel de parede, com canto arredondado, frisos e luz indireta',
          'faixa 365 × 60 · coluna 98 × 210 · altura 270 · LED na borda interna')
painel_led(it, 'Painel · faixa superior', 365, 60, SR18, piso=False, frisos=1.8, recorte=0.4)
painel_led(it, 'Painel · coluna', 98, 210, SR18, frisos=2.1, recorte=0.4, led_m=4.9)
F(it, 'Recorte para o ponto da arandela (un)', 1, 'Caixa de passagem')

# E2 (folha 7) — cortineiro em Sal Rosa 178 × 30, frente em ondas (escalopes).
it = item(A2, 'Cortineiro em Sal Rosa com a frente recortada em ondas', '178 × 30 · frente em ondas')
P(it, 'Cortineiro · frente recortada', 178, 30, 1, SR18, 1.78 + 2 * 0.30)
P(it, 'Cortineiro · tampo de fixação', 178, 15, 1, SR18, 1.78)
P(it, 'Cortineiro · cabeceiras', 30, 15, 2, SR18, 0.45)
F(it, 'Cortineiro · recorte em ondas na CNC (m)', 2.4, 'Recorte CNC')

# E3 (folhas 8 e 9) — painel Sal Rosa 180 × 210 com luz indireta no topo e duas prateleiras de frente em
# ondas: 100 e 50 de largura, profundidade 35 (cota da folha 9), a 180 e 150 do piso.
it = item(A2, 'Painel em Sal Rosa ao lado da porta, com luz indireta no topo e duas prateleiras de frente em ondas',
          'painel 180 × 210 · prateleiras 100 e 50 × 35 · LED no topo')
painel_led(it, 'Painel', 180, 210, SR18, led_m=1.8, frisos=2.1)
P(it, 'Prateleira de frente em ondas · 100', 100, 35, 1, SR18, 1.0 + 0.7 + 1.0)
P(it, 'Prateleira de frente em ondas · 50', 50, 35, 1, SR18, 0.5 + 0.7 + 0.5)
F(it, 'Prateleiras · recorte em ondas na CNC (m)', 1.7, 'Recorte CNC')
F(it, 'Prateleiras · fixação invisível (un)', 3, 'Fixação invisível')
