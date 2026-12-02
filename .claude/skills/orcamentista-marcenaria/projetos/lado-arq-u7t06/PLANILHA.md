# Lado Arq · U7T06 — planilha de orçamento

**Planilha:** https://docs.google.com/spreadsheets/d/150aGXJTVx4dznQsO__4g8wsJdnV2tfHAC8e2wV7vfoo/edit
Cópia do MODELO, na pasta Orçamentos Valvic, montada em 02/12/2026 no padrão da Karylen.

- 16 abas de ambiente, 59 itens, 247 chapas, as mesmas do QUANTITATIVO.md.
- Painel e Preço e Comissões com o visual das planilhas de gestão.
- Base (importada): embalagem em 3%, e 34 chaves do projeto nas linhas 79 a 112.
  - 13 cores no piso do Melamínico Fosco, que é um MÍNIMO.
  - 21 itens: 12 a preço da casa e 9 ESTIMADOS.
- MC alvo 40% (D7). NF 9%, sem cartão, sem RT e sem vendedor: tudo a confirmar.

## ⛔ Primeiro passo
Na aba Base (importada), clique em D3 e depois em PERMITIR ACESSO. Até isso ser feito, as chapas e a ferragem Hettich
ficam sem preço, e a conferência viva acusa 655 linhas a zero.

## O número esperado depois da autorização (`python3 simular.py`)
- Custo direto: **R$ 243.631,74**
- Preço com MC alvo de 40%: **R$ 754.945,27**
- MC realizada: ≈ 49%, porque cada ambiente soma os pontos de complexidade, como na Karylen.

## Gravação
`planilha.py` gera as abas, `gravar.py` gera os pedidos em `_req/` e `painel.py` gera as fórmulas do Painel e do Preço.
⛔ Três lições do conector:
- a máscara `fields` só aceita caminhos com ponto, nunca com parênteses;
- em planilha pt-BR, o decimal do pasteData vai com vírgula (com ponto, o número vira texto ou data);
- addConditionalFormatRule acrescenta regra em vez de substituir. As abas 01, 07, 10, 11, 13 e 15 ficaram com as regras em dobro: isso não muda a aparência.
