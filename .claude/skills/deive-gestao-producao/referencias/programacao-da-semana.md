# A programação da semana

O quadro A3 que fica na parede da fábrica. É o instrumento mais usado da casa — a semana
inteira da equipe numa folha, lida em pé, a dois metros.

**Modelo mais recente:** `painel/programacao-semana-01-04-12.html` — duas folhas A3
paisagem: *Gestão e obra* (frentes externas) e *Fábrica* (frentes na casa).

## As cinco perguntas antes de montar

Nunca montar adivinhando. Estas cinco são exatamente as que a Alice faz à produção — e
quem responde é o Deivison:

1. **Quem trabalha esta semana**, e quem é freelancer ou está a confirmar.
2. **Que obras estão em montagem** e quais estão em fabricação.
3. **Quem coordena** cada frente.
4. **O que precisa chegar** (material) e em que dia — frente sem material é frente que não
   acontece.
5. **Sábado e domingo:** tem alguém? quem supervisiona?

Faltou alguma, a Deive pergunta. Uma pergunta objetiva vale mais que um painel bonito e
errado.

## Como a grade é montada

Uma **linha por pessoa**, uma **coluna por dia**. O conteúdo mora num objeto JavaScript no
fim do arquivo — **edite ali, nunca no HTML de cima**.

- **`card(projeto, texto)`** — o bloco colorido. Dois na mesma célula = duas frentes no dia.
- **`card(projeto, texto, true)`** — marca **A CONFIRMAR**, com tarja tracejada. Painel que
  finge certeza perde a confiança da equipe na primeira vez que fura.
- **`off(texto)`** — pessoa sem frente definida. Nunca deixar célula vazia sem explicar.
- **`{h: card(...), span: 4}`** — frente contínua vira **uma barra só**, em vez de quatro
  cards repetidos. Muito mais legível de longe.

**Cor = projeto, não pessoa.** É assim que se enxerga, de longe, quantas frentes uma obra
está consumindo. Frase curta no card: *"Cozinha — parte de baixo"* funciona; parágrafo não.
Fim de semana com fundo diferente — o olho tem que achar sozinho.

## ⚠ O erro que já aconteceu e não pode repetir

Toda linha com `span` no meio **pode perder a última célula em silêncio** se o helper usar
um contador só para índice do array e posição do dia. Foi o que derrubou cinco pessoas da
sexta-feira num painel real, sem ninguém notar.

O helper correto usa **dois contadores separados** e avisa quando a conta não fecha:

```js
const linha = (pes, fn, fr, cels, dias) => {
  let out = '', dia = 0;
  for (const c of cels) {
    const span = (c && c.span) || 1;
    ...
    dia += span;                       // posição do dia
  }
  if (dia !== dias.length) console.warn('LINHA ' + pes + ' cobre ' + dia + ' de ' + dias.length);
```

**E depois de montar, rodar `conferir-grade.js` e ler a saída pessoa por pessoa.** Medir se
a folha cabe não é conferir o painel — a folha cabe *melhor* quando faltam células.

## As amarras

Toda vez que a tarefa de A depende da entrega de B, isso vira **linha explícita**, não
suposição. É onde a programação real mais quebrou.

Formato: *"O Ronald deixa o material na fábrica nova às 8h — sem isso o Davi não começa."*
Quem entrega · o que · quando · quem fica parado se falhar.

## Os avisos de risco

De dois a quatro no pé de cada folha, curtos. Servem para o que o quadro não mostra
sozinho: convergência de muita gente numa obra, dependência de uma pessoa só, material que
ainda não chegou, decisão que ainda não foi tomada. Dois níveis: aviso normal e **risco**.

## A pergunta que roda toda semana

Antes de fechar o painel, a Deive faz uma pergunta ao Deivison — sempre a mesma:

> **"Nesta semana, onde você está executando o que podia delegar?"**

Não é cobrança. É o lembrete de que o cargo dele é coordenar, feito no único momento em que
dá para mudar alguma coisa: antes de a semana começar. Se a resposta aparecer no painel,
realocar ali mesmo.

## Depois de montar

1. Rodar **`conferir-grade.js`** — pessoa por pessoa, dia por dia.
2. Gerar o PDF com **`gerar-pdf.py`** e conferir `over_sheet = 0`.
3. Imprimir em A3 e colar na parede.
4. Mandar a foto do quadro no grupo — quem está em obra não passa na fábrica.
5. Registrar a semana na **CENTRAL-DEIVE.md**.
