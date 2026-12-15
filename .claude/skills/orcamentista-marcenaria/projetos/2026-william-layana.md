# WILLIAM E LAYANA — quartos da Luísa e da Maria Gabriela

**Projeto de interiores:** **Vanessa Azevedo**
**Obra:** Lagoa dos Ingleses
**Acabamento:** **Sal Rosa Arauco** · **Quartzo** · LED 3000K
**Proposta original:** dezembro de 2026, 3 folhas A4 paisagem

> ⛔ **ESTE PROJETO NÃO NASCEU NESTA PASTA.** A proposta foi feita em outra
> conversa e chegou aqui como PDF em **15/12/2026**, quando o Jonathan pediu
> para acrescentar 10% de RT. Não havia nada de William e Layana no
> repositório, no histórico do git nem no Drive — a busca inicial não achou
> porque eu procurei por *Willian*; o nome é **William**, com dois L.

---

## O ESCOPO — cinco itens, dois quartos

| cód | ambiente | item | acabamento |
|---|---|---|---|
| **L01** | Quarto Luísa | **O tampo novo** — sobre o móvel existente, que permanece | Quartzo |
| **L02** | Quarto Luísa | **O painel da TV** — contorno curvo, base em ondas, luz indireta em volta, painel em Quartzo até o piso, passagem de cabos escondida | Sal Rosa · Quartzo · LED |
| **M01** | Quarto Maria Gabriela | **O painel da cama** — em L, emoldurando o papel de parede, canto arredondado, luz na borda, frisos alinhados às emendas, ponto da arandela | Sal Rosa · LED |
| **M02** | Quarto Maria Gabriela | **O cortineiro** — frente recortada em ondas | Sal Rosa |
| **M03** | Quarto Maria Gabriela | **O painel com prateleiras** — luz indireta no topo, prateleiras de frente em ondas, fixadas sem suporte aparente | Sal Rosa · LED |

**Fora do escopo:** a cabeceira estofada do quarto da Luísa, papel de parede,
cortinas, arandelas, cama, cômoda, móveis existentes, pontos elétricos e
pintura.

**Condições:** prazo de **90 dias** da medição técnica · validade de 7 dias ·
garantia de **10 anos** sobre a marcenaria e 2 sobre a instalação.

---

## 💰 O REAJUSTE DE RT [Jonathan 15/12/2026]

> *"preciso acrescentar 10% de Rt no valor"* · *"seria para adicionar 10%
> nessa proposta"*

### ⛔ ACRESCENTAR 10% DE RT NÃO É SOMAR 10% AO PREÇO

A RT incide sobre o **líquido** e derruba a base de encargos. **Com o cartão
desta proposta** (40% de entrada + 60% em 5×, ou seja **3,0 parcelas
equivalentes**):

| | base |
|---|--:|
| sem RT | **81,55%** |
| com RT de 10% | **73,09%** |
| | **−8,45 pontos** |

### As três contas possíveis

| | conta | preço | o que acontece |
|---|---|--:|---|
| **A** ✅ | **repasse** — mantém a **margem em reais** | **R$ 17.580,00** | +11,6% · a margem fica intacta |
| B | somar 10% | R$ 17.333,80 | a RT custa R$ 1.584 e o acréscimo rende R$ 1.152 — **faltam R$ 433**, e a margem perde **R$ 180,50** |
| C | manter a **MC em percentual** | R$ 19.256 a 20.501 | +22% a +30%, conforme a MC original |

### ✅ ADOTADO: A, o repasse

É a **política registrada da casa**. O `preco_repasse` do `motor_mc.py` traz a
regra cravada pelo Jonathan em 12/09/2026, para a taxa de cartão:

> *"O acréscimo segura a MC em **REAIS**, não em percentual. Segurar o
> percentual faz a margem em reais SUBIR junto com o preço — ou seja, marca up
> o custo da operadora em vez de repassá-lo."*

⭐ **O mesmo raciocínio vale para a RT**, e tem uma vantagem prática decisiva:

> **O fator do repasse não depende de saber a MC nem o custo direto.**
> `P' = P × base_sem_RT / base_com_RT`. Como esta proposta veio pronta, sem
> motor e sem levantamento, **era a única das três contas que eu podia fazer
> com precisão.**

| | |
|---|--:|
| preço anterior | R$ 15.758,00 |
| **preço com RT de 10%** | **R$ 17.580,00** |
| acréscimo | R$ 1.822,00 (+11,6%) |
| a RT a pagar | ≈ R$ 1.607 |

*(o fator exato dava R$ 17.580,75; arredondado à dezena, como o motor faz)*

### O pagamento recalculado

| | % | R$ |
|---|--:|--:|
| Entrada, na assinatura | 40% | **R$ 7.032,00** |
| Saldo, em 5× sem juros no cartão | 60% | **R$ 10.548,00** |
| | | *5 × R$ 2.109,60* |

---

## 📄 A PROPOSTA RECONSTRUÍDA

`projetos/william-layana/build-proposta.py` → `proposta-william-layana.pdf`

⭐ **O build foi reconstruído a partir do PDF** — texto, layout e paleta — para
que o reajuste saísse **no mesmo documento**, e não num aviso solto. A proposta
é toda tipográfica, sem fotos, o que tornou a reconstrução fiel possível.

⚠ **É uma reconstrução.** Se o arquivo original aparecer, ele manda. O que foi
preservado: as três folhas, os textos verbatim, as seis etapas, os cinco
cards, o bloco de definições, o selo de 10 anos e as fronteiras. **Só os
valores mudaram.**

⚠ **A RT não aparece na proposta** — como deve ser. É comissão da designer,
embutida no preço. O cliente vê um valor só.

---

## ⬜ ESTADO

| | |
|---|---|
| ✅ | proposta recebida e lida |
| ✅ | RT de 10% aplicada por repasse |
| ✅ | proposta reconstruída com o valor novo |
| ⬜ | **o levantamento não existe aqui** — não há itens.py, custo direto nem MC conferida deste projeto |
| ⬜ | confirmar com o Jonathan se a conta do repasse é a que ele queria |
