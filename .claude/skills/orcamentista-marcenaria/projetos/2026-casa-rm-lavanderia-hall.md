# CASA RM — lavanderia e hall

**Cliente:** CASA RM — ⛔ **cliente novo**, sem histórico na pasta
**Pranchas:** duas folhas **A4**, escala 1:25 (detalhes 1:5), **rev. R00**,
emissão inicial **07/12/2026**, desenhista **Fernanda**
**Etapa:** PROJETO DETALHADO · conteúdo: DETALHAMENTO DE MARCENARIA
**Recebido:** 14/12/2026, por anexo

| arquivo | ambiente |
|---|---|
| `AP-RM-LAVAND-DET_MOB-R01` | armário sob bancada da **lavanderia** |
| `DET_MOB-HALL-R00-01` | **sapateira** do hall |

---

## ⭐⭐ OS DOIS AMBIENTES TÊM NATUREZAS DIFERENTES

É isso que decide o preço, e é a primeira coisa a dizer ao cliente.

| | natureza | preço |
|---|---|--:|
| **Lavanderia** | **RETROFIT** — o corpo do armário fica | **R$ 1.900** |
| **Hall** | **MÓVEL NOVO** — sapateira do zero | **R$ 6.370** |
| | **TOTAL** | **R$ 8.270** |

*MC 40% · sem RT · sem comissão de vendedor · base 84,88% · custo direto
R$ 3.713*

---

## 01 · LAVANDERIA — armário sob bancada · RETROFIT

**134 de frente × 58 de profundidade × 85 de altura** (75 de caixa + 10 de
rodapé). Interna e externamente em **MDF Branco TX**.

**As quatro frentes**, em dois módulos de 67:

| | esquerda | direita |
|---|---|---|
| cima (33,5) | **BÁSCULA** | GAVETA |
| baixo (33,5) | GAVETA | GAVETA |

Puxador **cava NEO45**, da **Neocomponente**, embutido entre as frentes — o
detalhe 1:5 mostra a seção. **Sistema de amortecimento** na báscula e nas
gavetas.

### ⚠⚠ A PRANCHA MANDA APROVEITAR O ARMÁRIO

As duas notas em vermelho, verbatim:

> - **PREVER APROVEITAMENTO DO ARMÁRIO, COM TROCA DOS GAVETÕES EXISTENTES**
> - **PREVER TROCA DAS FITAS DE BORDAS ONDE FOR NECESSÁRIO**

⭐ **O corpo fica.** Trocam-se as quatro frentes, as três caixas de gaveta, a
ferragem e a fita onde precisar. **Mesma natureza da circulação do [656]
Ceará** — e, como lá, exige medição no local antes de cortar, porque corpo
antigo raramente está em esquadro.

⛔ **A BANCADA NÃO É NOSSA.** A prancha diz, com todas as letras: *"BANCADA
EXECUTADA PELA OBRA"*.

⚠ A troca de fita **não tem quantidade na prancha** — *"onde for necessário"*.
Entrou uma estimativa de 6 m, a confirmar na medição.

---

## 02 · HALL — sapateira suspensa · MÓVEL NOVO

**135 de largura × 80 de altura × 25 de profundidade**, suspensa.
Hall com PD de 255 e rodapé de 10,5.

| | |
|---|---|
| corpo e portas | **MDF Guararapes cor ERVA MATE** |
| tampo | **MDF Duratex cor NOGUEIRA CAIENA** |
| frentes | **4 portas básculas de 52,5 × 39** |
| | **frisos verticais** e **puxador cava** |

Em planta: 15 + 105 + 15 = 135, com os 105 divididos em **52,5 + 52,5**.
Em vista: 39 + 2 + 39 = 80, duas fileiras de duas básculas.

### ⭐ Os cantos arredondados R15

A planta marca **R15 nas duas extremidades**. Num móvel de 25 de profundidade
isso **não se dobra em MDF de 18**: sai em bloco usinado ou em MDF flexível
com enchimento, e leva acabamento próprio. **Arbitrei R$ 320 por canto** e
precisa de confirmação — muda custo e prazo.

### ⭐ A báscula de sapateira carrega a caixa junto

Com 25 de profundidade, o sapato não fica em pé: a frente basculante leva
**a caixa do sapato presa nela**. Por isso cada báscula entrou com fundo e
duas laterais além da frente.

---

## 💰 O CUSTO — `projetos/casa-rm/itens.py`

### ⭐⭐ A decisão de modelagem que mais mexeu no preço

No Ceará, com 141 chapas, contar **chapa inteira por cor** é o certo: cada
padrão era comprado para aquele projeto. Aqui são **dois móveis**, e a mesma
regra aplicada ao Branco TX dava **79% de perda** — uma chapa inteira de
R$ 330 para 0,90 m² de frente.

⛔ **Isso não é como a fábrica trabalha.** Branco TX é **chapa de giro**: está
sempre em estoque e um projeto pequeno sai da sobra.

| | regra | por quê |
|---|---|---|
| **Branco TX** | paga-se o **m²** | material de giro, sai do estoque |
| **Erva Mate · Nogueira Caiena** | **chapa inteira** | comprada para este projeto |

**Chapa: R$ 2.780 → R$ 1.680.** O total caiu de R$ 10.950 para **R$ 8.270**.

⭐ **Vale para os próximos orçamentos pequenos.** A regra da chapa inteira,
que nasceu no Ceará, precisa dessa exceção quando o projeto não tem volume.

### A sobra das cores especiais

**Três chapas** de cor especial usam **4,74 m² dos 15,26** que vêm nelas —
**69% vira sobra**.

⭐ **O pior caso é o tampo:** 0,34 m² de Nogueira Caiena consomem uma chapa
inteira de R$ 600, com **93% de sobra**. **Se a Casa RM tiver outro móvel
nessa cor, juntar a compra tira esse peso daqui.**

### Sensibilidade

| | MC 35% | MC 38% | MC 40% |
|---|--:|--:|--:|
| **sem RT (adotado)** | 7.440 | 7.920 | **8.270** |
| com RT de 10% | 9.040 | 9.750 | 10.290 |

---

## ⛔ O QUE PRECISA SER DEFINIDO ANTES DE ENVIAR

1. **TEM RT?** A prancha é de escritório, com desenhista. Sem saber, o preço
   saiu **sem RT** — e **RT não entra depois sem mexer no preço**: a base cai
   de 84,88% para 76,09%.
2. **MC alvo** — adotei 40%, o topo da faixa ideal da casa.
3. **MDF Guararapes Erva Mate e Duratex Nogueira Caiena não estão na Base
   pelo nome.** Entram ao preço do Melamínico Fosco. Confirmar na compra.
4. **O puxador NEO45 da Neocomponente precisa de cotação** — arbitrei por
   metro linear de perfil.
5. **Os cantos R15** — bloco usinado ou MDF flexível com enchimento?
6. **A lavanderia é retrofit.** O preço pressupõe corpo em esquadro e
   aproveitável. Medição no local antes de fechar.
7. ⚠ **A ART de execução conforme NBR 16280 não está no preço.** O carimbo
   das duas pranchas exige: *"PARA EXECUÇÃO, DEVE-SE POSSUIR ART DE EXECUÇÃO
   CONFORME NBR 16280"*. É taxa de ART mais responsável técnico, e é a norma
   de **reforma em edificação** — o que confirma a natureza do trabalho.
8. **Frete e montagem** não estão no preço.

## ★ PREÇOS ARBITRADOS

| ★ | R$ |
|---|--:|
| perfil de puxador NEO45 Neocomponente (m) | 55 |
| canto arredondado R15, por canto | 320 |
| frisos verticais usinados, por porta | 45 |
| visita de medição em corpo existente | 180 |

---

## 📄 A PROPOSTA — UMA folha [14/12/2026]

> *"pode gerar a proposta de uma pagina · pagamento de 50% + 50% · entrega em
> 90 dias"*

`projetos/casa-rm/build-proposta.py` → `proposta-casa-rm.pdf`
**1 folha A4 paisagem · R$ 8.270**

| | |
|---|---|
| prazo | **90 dias corridos**, da aprovação do detalhamento |
| pagamento | **50%** na assinatura · **50%** na entrega, instalado e vistoriado |
| garantia | 5 anos de marcenaria · 2 anos de instalação e regulagem |

⭐ **Uma folha não é o caderno da casa, e não finge que é.** O caderno da
Karylen tem quinze folhas porque o projeto pede quinze; dois móveis cabem numa.
O que se manteve é a **paleta**, a **tipografia** e os blocos que sobrevivem ao
corte:

| fica | vira |
|---|---|
| faixa escura de identificação | o cabeçalho, com prazo, data e total |
| par de ambientes (`.duo`) | duas colunas com desenho, descrição e preço |
| tabela de investimento | o total e as duas parcelas |
| condições + assinatura (`.cond` + `.sign`) | a faixa de fechamento em três colunas |

Mesmo caminho da proposta da **Sophia**, que saiu em duas folhas.

⛔ **As imagens são desenho técnico**, não render — as duas pranchas da Casa RM
não têm 3D. As caixas vão com `contain` sobre creme, como na Jaqueline.

⭐ **O 50/50 ficou defensável dos dois lados** porque a segunda metade vence
**com o móvel instalado e vistoriado**, não na entrega do material.

---

## ⬜ ESTADO

| | |
|---|---|
| ✅ | as duas pranchas lidas peça a peça |
| ✅ | quantitativo e preço em `projetos/casa-rm/itens.py` |
| ⬜ | as premissas acima, com o Jonathan |
| ✅ | **proposta de uma folha** — 90 dias, 50% + 50% |
