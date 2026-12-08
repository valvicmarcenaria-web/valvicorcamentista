# A programação do dia

Duas folhas: a **programação** e o **resultado**. É o formato para dia cheio, quando a
semana não dá o detalhe suficiente.

**Modelo:** `painel/programacao-segunda-30-11.html` (completo, com amarras e resultado) e
`painel/demandas-quarta-03-12.html` (versão enxuta de uma folha só).

## Folha 1 — a programação

Os dados ficam num array `FRENTES`. Cada item tem `bloco` (`obra` · `fabrica` · `apoio`),
`quem`, `papel`, `proj`, `onde`, a lista de `tarefas` com quadro de conferência, uma `nota`
e a flag `alerta`.

Os cartões são agrupados em faixas por bloco: **Obra** (frentes fora da fábrica), **Fábrica**
(frentes na casa) e **Apoio e coordenação**. Cada cartão leva a cor do projeto numa borda
lateral.

**Numeração sequencial única** das tarefas, calculada uma vez e usada nas duas folhas — é o
que permite cobrar por número na reunião da manhã:

```js
let SEQ = 0;
FRENTES.forEach(f => { f.nums = f.tarefas.map(() => ++SEQ); });
```

## As amarras do dia

Bloco próprio, logo abaixo das frentes: **"As amarras do dia — o que trava as outras
frentes"**, em lista numerada. São as dependências cruzadas, e são o que faz a diferença
entre um quadro de tarefas e uma programação.

Exemplos reais da casa:
- *"O Deivison libera as frentes antes de sair — sem a liberação, a fábrica espera."*
- *"A vistoria da Karla vem antes da embalagem."*
- *"A rouparia da Nádia só é cortada com liberação dos projetistas."*

Quando um item atravessa a semana e não é só do dia, vai para um segundo bloco:
**"Fica sinalizado — não é só de hoje."**

## Folha 2 — o resultado

A mesma lista virada em tabela de acompanhamento, preenchida no fim do dia:

| Quem | Tarefa planejada | Feito / Parcial / Não feito | Por quê — se não fechou | Fica para quando |

No pé, dois indicadores — *frentes que fecharam de N* e *tarefas feitas de N* — e a linha
aberta que é a mais importante de todas:

> **"O que travou — e o que muda na programação de amanhã."**

Sem essa linha, a folha de resultado vira arquivo morto. Com ela, o dia alimenta o
seguinte.

## Regras de escrita

- **Tarefa com verbo no início** e objeto claro: *"Remover as etiquetas internas das
  gavetas"*, não *"etiquetas"*.
- **Uma pessoa por cartão.** Quando duas trabalham juntas, dizer quem faz o quê com
  etiqueta ao lado da tarefa.
- **Quem sai para obra e tem tarefa de fábrica antes** — isso vira aviso, porque é a causa
  mais comum de obra esperando.
- **Nada de prazo ao cliente** no quadro. Prazo é com o Jonathan.

## Depois de montar

Conferir a grade, gerar o PDF, conferir `over_sheet = 0`, imprimir e enviar. Se o documento
for individual por colaborador, acompanhar com a mensagem de WhatsApp — curta, sem
justificar demais, pedindo que sinalizem com antecedência qualquer risco de não entrega.
