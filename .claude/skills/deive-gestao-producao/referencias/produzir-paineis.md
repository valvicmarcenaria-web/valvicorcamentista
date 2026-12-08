# Produzir painéis — construir, conferir e imprimir

Vale para painel da semana, programação do dia, POP, fluxograma e qualquer folha que vá
para a parede ou para a mão de alguém.

## A folha

```css
@page { size: A3 landscape; margin: 0 }        /* painel da semana */
@page { size: A4 portrait;  margin: 0 }        /* programação do dia, POP, ficha */
.sheet { width: 420mm; height: 297mm;          /* A3 paisagem */
         overflow: hidden; page-break-after: always }
@media print { body { background:#fff } .sheet { margin:0; box-shadow:none } }
```

> **`.sheet` tem `overflow:hidden` — ele corta o excesso em silêncio.** Não dá para
> confiar no olho: tem que medir `scrollHeight` contra `clientHeight`.

A regra do `@media print` não é detalhe: sem ela, a margem de tela empurra a folha e o PDF
sai com uma página em branco depois de cada uma.

## A ordem da conferência

Nesta ordem, porque a segunda não pega o que a primeira pega:

1. **`conferir-grade.js`** — a grade renderizada, pessoa por pessoa, dia por dia.
   **Esta é a que importa.** Célula que sumiu não estoura página nenhuma: ela *melhora* o
   encaixe. Foi assim que cinco pessoas sumiram de uma sexta-feira sem ninguém ver.
2. **`gerar-pdf.py`** — `over_sheet = 0`, `over_body = 0`, e o número de páginas do PDF
   igual ao número de `.sheet` no HTML.
3. **O olho**, por último: abrir o PDF e olhar cada folha.

## Estourou — o que fazer

Nesta ordem, e **nunca diminuir a fonte**, que estraga a leitura a dois metros:

1. Reduzir o preenchimento das caixas (`padding`, `margin-bottom` dos cards).
2. Encurtar texto — cortar palavra, não informação.
3. Tirar um aviso que repete o que o quadro já mostra.
4. Só então, e com cuidado, mexer em tamanho de fonte dos textos secundários.

## O padrão visual

```
navy #0E2038 · navy2 #16314F · gold #C2A05A · goldsoft #d8bd80
goldbg #F6EDD6 · ink #1b2733 · muted #6c7785
ok #2F7D4F · red #B0413F · blue #2F5D8C
```
Cormorant Garamond nos títulos, Inter no corpo, JetBrains Mono em anotação técnica.
Cabeçalho navy, faixa dourada abaixo, rodapé em creme.

**Painel é documento interno.** A paleta dourada e creme da marca é das peças que vão ao
cliente — não se mistura.

## Nomenclatura

- HTML no repositório em kebab-case: `programacao-semana-01-04-12.html`
- PDF de entrega em Title_Case: `Valvic_Programacao_Semana_01_04_12.pdf`
- Rodapé obrigatório: `Uso interno · Valvic Marcenaria — Vargas Decor Ltda · <mês>/<ano>`

## Depois de imprimir

Colar na parede, mandar a foto no grupo — quem está em obra não passa na fábrica — e
registrar na `CENTRAL-DEIVE.md`.
