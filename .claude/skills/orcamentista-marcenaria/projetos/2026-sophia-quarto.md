# SOPHIA — Quarto · detalhamento da Coletividade

**Projeto:** COLETIVIDADE / ARQUITETURA INTEGRATIVA · **07/dez/2026**
**Arquivo:** `Prancha_Marcenaria_Quarto_Sophia.pdf` — **uma prancha só**, A2
horizontal, vistas do SketchUp cotadas e renderização aprovada.

> ⭐ É um projeto **pequeno e bem documentado**: três móveis, cotas em
> centímetros no texto e em metros nos prints, e uma lista explícita do que
> ficou a confirmar. Raro — e facilita.

---

## ✅ PREMISSAS FIXADAS PELO JONATHAN [09/12/2026]

| premissa | decisão |
|---|---|
| MC alvo | **40%** |
| Ferragem | **um cenário só, Häfele** |
| Chapa | **Melamínico Fosco nos dois padrões** — 18 mm R$ 600 · 15 mm R$ 500 · 6 mm R$ 300 |
| RT | **não há** · sem comissão de vendedor → base **84,88%** |

---

## OS TRÊS MÓVEIS

### 01 · PAINEL RIPADO COM PRATELEIRAS E ARANDELA
- **252 × 130**, em MDF amadeirado
- ⭐ **ripas de 11 cm com vão livre de 1 cm** → **21 ripas** (21×11 + 20×1 = 251)
- **arandela** com eixo a **105 do piso**, cota horizontal de 178
- ⭐ **afastado ~10 cm da parede de fundo**, para a cortina passar por trás —
  é o que obriga montante e travessa de afastamento, não é painel colado
- ⭐ **fita de LED oculta** atrás do ripado, junto à borda superior (2,52 m)
- face do painel alinhada ao **dente da parede**

**As duas prateleiras** ficam na parede lateral, acima do painel:
- inferior: face inferior a **161 do piso** (130 + 31)
- superior: **vão livre de 32** acima da inferior
- ⬜ **a prancha não cota comprimento nem profundidade** — só as alturas entre
  elas. Adotei ★ **60 × 20**, em duas camadas de 18 mm, pela espessura que
  aparece no render.

### 02 · PENTEADEIRA
- **122 × 45**, corpo de **11 de altura**, tampo a **80 do piso**
- **uma gaveta única** que corre toda a frente, compartimentada:
  - ⭐ nichos de **10 × 10** à esquerda → **7 × 3 = 21 nichos**
  - ⭐ nichos de **18 × 24** à direita → **3 × 2 = 6 nichos**
  - são **11 divisórias** em 6 mm; marcenaria de bancada, não de máquina
- **pé de metalon dourado**, junto à porta, alinhado à frente da gaveta e
  perpendicular à parede da porta
  - ⬜ **largura e seção a definir** — a prancha deixa em aberto

### 03 · GAVETEIRO COM RODÍZIOS
- **40 de largura**, corpo de **61**, rodízios de **7** → **68 de altura total**
- **três frentes**, a inferior mais alta
- ⭐ puxador por **recorte superior à direita, de 12 × 2** — é usinagem, não
  puxador comprado
- fica **sob a penteadeira**, no lado oposto ao pé de metalon
- **frentes em MDF Titânio Trama, Duratex** — o resto no amadeirado
- ⬜ **profundidade e espessuras a confirmar**, diz a própria prancha. Adotei
  ★ 45, igual à da penteadeira.

---

## OS MATERIAIS

| | |
|---|---|
| estrutura e ripado | **MDF amadeirado · Carvalho Natural, Guararapes, 18 mm** |
| frentes do gaveteiro | **MDF Titânio Trama, Duratex, 18 mm** |
| iluminação | fita de LED oculta atrás do painel |

> ⚠ **O TRAMA ESTÁ ORÇADO NO PISO DO FOSCO, por decisão do Jonathan.** A Base
> de Custos avisa, na linha do Gianduia Trama: *"PISO DO MELAMINICO FOSCO, E UM
> MINIMO: 'trama' e textura e textura custa acima do fosco liso"*, e registra
> que o mesmo furo já apareceu no Karylen, no Eliuton 2ª fase e na Nadia &
> Maurilio. **Este é o quarto registro.**
>
> ⭐ Aqui a exposição é pequena: o Trama cobre só as **3 frentes do gaveteiro**,
> 0,3 m² — 0,08 de chapa. Cada R$ 100 a mais na chapa move **R$ 20** no preço
> final, 0,2%. Vale confirmar, mas não trava a proposta.

---

## ⛔ O QUE NÃO É ESCOPO

- a **arandela** e o ponto elétrico dela. O painel recebe o furo e a passagem;
  a luminária e o circuito são da elétrica
- **fonte, driver e interruptor** da fita de LED. A fita, o perfil e a usinagem
  são nossos
- cama, cadeira, espelho da penteadeira, tapete e cortina

---

## O LEVANTAMENTO — `projetos/sophia/itens.py`

| | |
|---|---|
| móveis | **4 linhas** (o painel e as prateleiras saem separados) |
| chapa | **3,06 chapas** · 12,4 m² líquidos |
| corte | **77 peças** |
| fita | **102,3 m** — as 21 ripas sozinhas comem 62 m |
| gaveta | **4 caixas** (1 na penteadeira, 3 no gaveteiro) |

| móvel | custo direto | preço |
|---|---:|---:|
| Painel ripado com LED | 1.863 | **4.150** |
| Prateleiras da parede lateral | 278 | **620** |
| Penteadeira | 1.124 | **2.500** |
| Gaveteiro com rodízios | 1.129 | **2.520** |
| **TOTAL** | **4.394** | **R$ 9.790** |

MC conferida **40,0%** · o preço é **2,23 ×** o custo direto.

⭐ **O painel é metade do projeto.** 252 × 130 de ripado com LED custa mais que
a penteadeira e o gaveteiro somados — e não leva uma única ferragem. São as 21
ripas: cada uma cortada, fitada nas duas faces longas e aplicada com 1 cm exato
de intervalo. **62 dos 102 metros de fita do projeto estão nelas.**

---

## ⬜ O QUE FALTA CRAVAR

1. **comprimento e profundidade das duas prateleiras** — a prancha cota só as
   alturas. Adotei 60 × 20.
2. **profundidade do gaveteiro** — a própria prancha manda confirmar. Adotei 45.
3. **largura e seção do pé de metalon** — "a definir" na prancha. O custo de
   R$ 450 é ★ meu, e a Base de Custos registra este item como **CONFIRMAR**.
4. **frete** — não está no número.
5. ⚠ **o porte do projeto.** R$ 9.790 é um contrato pequeno: o custo fixo da
   casa não se dilui num projeto de três móveis como num de casa inteira. Se o
   Jonathan quiser olhar isso pelo lado da empresa e não do projeto, é conversa
   para a skill de **estratégia financeira**, não para a de orçamento.

---

## PRÓXIMO PASSO

1. ✅ Ler a prancha
2. ✅ Levantar o quantitativo peça a peça
3. ⬜ Proposta — ⚠ o caderno de 15 folhas da Jaqueline é grande demais para
   três móveis. Para este porte, o padrão da casa tem **folder de 1 a 2
   páginas** (ver `build-*-1pg.py` e `build-apto-cj-folder.py`). Confirmar com
   o Jonathan qual formato ele quer.
