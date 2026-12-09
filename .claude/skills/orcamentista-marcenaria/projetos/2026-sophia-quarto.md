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
| Ferragem | **corrediça telescópica Häfele** (2ª rodada, 09/12) |
| Prazo | **60 dias corridos** |
| Pagamento | **30% de entrada + restante em até 5× no cartão sem juros** |
| Preço | **travado em R$ 9.790** — "mantendo o preço" |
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
| Penteadeira | 1.010 | **2.500** |
| Gaveteiro com rodízios | 789 | **2.520** |
| **TOTAL** | **3.941** | **R$ 9.790** |

### ⭐ A troca da corrediça pagou a taxa do cartão

A telescópica (R$ 40 o par) no lugar da oculta (R$ 150) tirou **R$ 453** do
custo direto. O preço ficou travado, então a margem subiu — e absorveu
exatamente a taxa de máquina das 5 parcelas:

| condição | base | MC |
|---|---:|---:|
| à vista / transferência | 84,88% | **44,6%** |
| 30% + 5× no cartão | 80,99% | **40,7%** |

⭐ **Nada precisou subir de preço.** A MC na condição parcelada fica em 40,7%,
acima dos 40,0% que a corrediça oculta entregava à vista. O preço é 2,48 × o
custo direto.

⬜ **A telescópica da Häfele não está na Base pelo nome** — usei os R$ 40 da
telescópica genérica. A de marca custa acima; o relatório abre a sensibilidade
até R$ 150 o par, e mesmo lá a MC no cartão fica acima de 38%.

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
3. ✅ **Proposta de 2 páginas** — `projetos/sophia/build-proposta.py`

## A PROPOSTA — folder de duas folhas

Mesma identidade do caderno da casa (paleta, serifa nos títulos, eyebrow em
caixa alta, caixa creme de nota), em arquitetura de folder: três móveis não
comportam quinze folhas.

| folha | conteúdo |
|---|---|
| **01** | faixa escura de identificação · o **render aprovado** em coluna · o que o quarto pede · os quatro itens, com o que cada um leva |
| **02** | o escopo em lista · **o investimento total** · materiais e ferragem · prazo, pagamento, garantia e validade · o que não está incluso · a tira dos três detalhes renderizados · assinatura |

⭐ **[Jonathan 09/12] Sem valor por item — só o total.** O preço aparece uma
vez só, em serifa grande na folha 02, depois de o cliente ter lido o escopo
inteiro. Preço aberto item a item convida a cortar item a item; o total fechado
mantém a conversa no conjunto.

⭐ As imagens são **recortes da própria prancha da Coletividade** — o render
aprovado e as perspectivas do SketchUp. Mesma lógica da Jaqueline: mostrar ao
cliente o material dele é mais forte do que imagem de catálogo.

⭐ A folha 02 declara, numa caixa própria, **as três medidas que a prancha
deixou em aberto** e o que adotamos. É o tipo de coisa que normalmente aparece
só na obra — dizer antes evita o aditivo depois.

**Pagamento na proposta:** R$ 2.937 de entrada e 5 parcelas de R$ 1.370,60.

### 🅰 A versão com âncora — `--ancora 13500`

[Jonathan 09/12] *"faça uma versão com um valor de 13.500 mas fechando no valor
da proposta apresentando como desconto especial."*

```bash
python3 build-proposta.py img proposta-sophia-desconto.html --ancora 13500
```

| | |
|---|---|
| investimento do projeto | ~~R$ 13.500~~ |
| condição especial de fechamento | **R$ 9.790** |
| desconto | **R$ 3.710 · 27,5%** |

⛔ **O que a casa recebe não muda: R$ 9.790, com a mesma MC** (44,6% à vista,
40,7% no cartão). A âncora é forma de apresentar, não preço novo.

⭐ **O desconto vai com MOTIVO e PRAZO declarados** — "vale para fechamento
dentro da validade desta proposta, com a entrada na assinatura". Não é
enfeite: desconto sem razão desvaloriza o produto e vira expectativa de mais
desconto na conversa seguinte. Com contrapartida, ele tem onde parar.

⚠ **O R$ 13.500 precisa ser um preço que a casa praticaria de fato.** Preço de
referência que nunca foi praticado é propaganda enganosa pelo CDC (art. 37),
e quem responde é a Valvic. Em MC, os R$ 13.500 equivalem a **55,7% à vista** —
alto para a faixa da casa (ideal 35–40%), mas não impossível num projeto
pequeno. ⬜ Decisão do Jonathan: se esse for o preço de tabela dele para três
móveis, está coerente; se for número montado só para o desconto, vale ancorar
em algo verdadeiro — por exemplo o preço sem a condição parcelada, ou o preço
com a corrediça oculta da primeira rodada.

**As duas versões convivem.** O build gera a original sem argumento e a
ancorada com `--ancora`. Os dois PDFs ficam fora do git (`.gitignore`).
