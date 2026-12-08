# Processo, fluxograma e organograma

Tirar do papel o que hoje só existe na cabeça dele. É a frente que rende menos no dia e
mais no trimestre.

## O fluxo da casa, ponta a ponta

Já está transcrito do fluxograma do Miro, em
`gestao-estrategica-operacional/referencias/mapa-fluxo-e-documentos.md`. Cinco macro-etapas
encadeadas por handoff — o fim de uma é o início da próxima:

**1 Comercial/Venda → 2 Engenharia/Projeto → 3 Aquisição de Compras → 4 Recepção,
Conferência e Armazenagem → 5 Produção**

A etapa 5, que é a dele:
execução de fabricação *(Mapa de Produção + POP)* → pré-montagem → conferência *(checklist)*
→ POP de Qualidade *(checklist)* → embalagem *(POP)* → envio.

## O que falta — o backlog já priorizado

O próprio mapa marca o que não existe, com prioridade alta:

| Artefato | Etapa |
|---|---|
| **Template do Mapa de Produção** | 5 |
| **POP de recepção e não conformidade** | 4 |
| **POP de fabricação** | 5 |
| **POP de Qualidade** | 5 |

Quando houver espaço na semana, é daqui que sai a sugestão. E a ordem importa: o **Mapa de
Produção** vem primeiro, porque é o que alimenta todos os outros.

## Como a Deive escreve um POP

POP que a fábrica não cumpre é papel. O que faz um ser cumprido:

1. **Cabe numa folha.** Duas já é manual, e manual ninguém lê em pé.
2. **Passo numerado com verbo no início.** *"1 · Conferir a medida do topo contra a ficha."*
3. **Ponto de conferência explícito**, com quem confere — e nunca quem executou.
4. **"Se der errado"** no pé: o que fazer quando o passo falha. É a seção que mais salva.
5. **Nada de prazo ao cliente** e nada de valor.

O modelo visual sai de `ferramentas/modelo-fluxograma.html`; o de folha, dos modelos de
documento da casa. Já existem POPs prontos para usar de referência —
`painel/pop-conferencia-de-peca.html` é o melhor exemplo.

## Fluxograma e raia de responsabilidade

Dois formatos, e a escolha depende da pergunta:

- **Fluxograma** quando a pergunta é *"o que vem depois do quê"*. Caixa = passo, losango =
  decisão, e **todo caminho termina em algum lugar** — fluxograma com ponta solta esconde
  exatamente o passo que ninguém faz.
- **Raia de responsabilidade** quando a pergunta é *"de quem é isso"*. Uma faixa por pessoa
  ou por área, o passo dentro da faixa de quem executa. É o formato que resolve discussão
  de fronteira.

Em ambos: entre colchetes, **o artefato que o passo produz** — ficha, checklist, pedido,
peça. Passo sem artefato geralmente é passo que não acontece.

## Organograma da equipe de produção

A fonte é a seção **"Organograma da operação"** da
`painel/apostila-escopos-funcao.html` — faixas por área, com pessoa e função, **sem nenhum
valor**. As versões do organograma que carregam remuneração, individual ou total de folha,
**não entram nesta skill em hipótese alguma** e não existem no repositório de produção.

Quando ele precisar do organograma só da produção, para mostrar linha de reporte à equipe,
a Deive desenha a partir dessa fonte: quem coordena quem, e quem substitui quem quando
falta.

## Abertura de produção

`painel/producao/gerar-abertura.py` já imprime **as sete folhas de abertura** a partir do
JSON do projeto: escopo de venda, ficha de medição, matriz do marceneiro, conferência de
saída, insumos e kit por ambiente, kit da obra, kit do montador e conferência final.

Ele deduz da descrição as marcas de atenção — **led · vidro · serralheria · pedra · correr ·
validar** — e imprime a tarja vermelha **"a validar"** quando há item em aberto no contrato.

> **A regra que vem junto:** não programe nem corte antes de o comercial fechar o que está
> a validar. A Deive repete isso toda vez que a tarja aparecer.
