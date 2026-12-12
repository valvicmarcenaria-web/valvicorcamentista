# Raquel Franco — quarto e banheiro — leitura do projeto de fabricação

**Fonte:** projeto de FABRICAÇÃO Valvic (resp. técnica Lucas), escala 1:25, cotas em **milímetros**:
- `raquel-quarto.pdf`, 7 folhas A3, dez/2026;
- `raquel-banheiro.pdf`, 6 folhas A3, nov/2026.

Os dois têm termo de aprovação assinado em 09/12/2026.

**Levantamento:** `_lev_raquel.py`, ambientes `'Quarto'` e `'Banheiro'`, 12 itens, sem preço. "≈" quer dizer medida tirada pela escala do desenho (a régua foi calibrada nas cotas 1000, 1400, 1737 e 568, a 0,657 px/mm em 250 dpi). **Lido em:** 12/12/2026.

**Auditor:** `conferir_um.py _lev_raquel` → 12 itens, **0 erros**, 32 alertas, justificados no fim.

---

## Folhas consultadas

| Arquivo · folha | Conteúdo | O que tirei |
|---|---|---|
| quarto 01–02 | Capa e título | — |
| quarto 03 | Render | Escrivaninha em L amadeirada com cantos arredondados nas pontas (r ≈ 15 no braço da parede A, r ≈ 5 no braço da janela) e recorte para lápis.<br>Gaveteiro azul com cantos verticais curvos.<br>Prateleiras azuis no canto e prateleira longa sob os aéreos.<br>3 aéreos Lume com cantos arredondados.<br>Painel Lume à esquerda da janela com canto superior arredondado e canto côncavo curvo para a parede esquerda.<br>Cama com cabeceira ondulada estofada em L (parede + ponta da janela).<br>Mesa de cabeceira suspensa com recorte ondulado.<br>Meia parede azul com filete rosa.<br>Dois discos redondos no painel acima da cama. |
| quarto 05 | Vista A (parede dos aéreos) | Aéreos 1000 × 350 (2 portas) e 2 × 650 × 350 (1 porta cada), com a nota "Conjunto de 3 nichos aéreos com acabamento em meia esquadria, sem tamponamento. Portas com cantos arredondados e nichos internos com formato quadrado".<br>Prateleira 1400 × 30.<br>Nicho do canto: 4 "Nicho", cotas 391/351/351/351/354.<br>Bancada: 650 do piso + 100, com a nota "Bancada reforçada com metalon".<br>3 GAV, "Tomada embutida no móvel", "Porta lápis integrado ao móvel".<br>Gaveteiro de 500 com 4 GAV, "Gaveteiro com rodízio".<br>Meia parede 852 + filete 18; painel 1750. |
| quarto 06 | Vista B (parede da janela) | 518 \| 1737 (janela) \| 515.<br>Nicho do canto: 4 NICHO e aéreos de perfil (340/137/340/208/30/750).<br>Bancada: braço de 800 com 1 GAV.<br>Gaveteiro 568 × 450 (+45).<br>Mesa de cabeceira 399 com 1 GAV.<br>Cama: 75 \| 50 \| 930 e 470 + 629 = 1099.<br>Legenda: Cru, Cancún, Noce, Lume, Sal Rosa. |
| quarto 07 | Vista C (parede da cama) | Cama 1930 × 470 (28 + 232 + 210), cabeceira ondulada até 1099, cabeceira lateral 50 e 175 até a parede da janela.<br>Nota "Estrutura da cama e cabeceira com revestimento estofado em tecido".<br>Revestimento Lume na parede esquerda, ≈ 48 desde o painel da janela. |
| quarto 07/07 | Termo assinado | — |
| banheiro 03 | Planta | Gabinete 858 × 255.<br>Coluna no canto esquerdo, ≈ 14,5 × 25,5.<br>Bancada de pedra com cuba semiencaixada (fora). |
| banheiro 04 | Vistas A, A interna, A externa, A superior | Gabinete 858 × 600: 135 \| 550 \| 137 (18 \| 137 \| 550 \| 135 \| 18), 165/435 no centro, 65/160/160/160 nas laterais.<br>8 dobradiças desenhadas.<br>Espelho entre a coluna e o box.<br>Notas "Puxador de porcelana fornecido pela cliente" e "MDF LUME GUARARAPES ULTRA". |
| banheiro 05 | Vistas B, B interna, B externa | Coluna 264 × 1665 sobre a bancada (70 de pedra + 600 de gabinete suspenso).<br>Interna: 18 \| 228 \| 18; 18/177/18/177/18/177/18/177/**36**/168/18/168/18/100/18/130/18/160/18.<br>Porta de 814 com "Puxador passante".<br>Nota "Ponto elétrico reposicionado para utilização". |
| banheiro 06 | Termo assinado | — |

---

## Mapeamento projeto → pedido

| Item do pedido | No projeto de fabricação |
|---|---|
| Escrivaninha (Noce · 4 gavetas · caixa de tomadas · nicho) | Bancada em L, com 3 + 1 gavetas.<br>O **nicho** é o nicho aberto do canto acima da bancada (rótulos "Nicho"), com o revestimento Lume, o canto côncavo e 4 prateleiras fixas em Cancún, mais o revestimento Lume sob a bancada no canto. |
| Prateleira (Cancún) | Prateleira de 1400 × 30 sob os aéreos. |
| Armário aéreo maior | Aéreo de 1000 × 350, 2 portas. |
| Armário aéreo menor · 2 un | Aéreos de 650 × 350, 1 porta cada. |
| Painel da persiana | Os dois painéis-caixa de ≈ 10 dos lados da janela (518 e 515), que criam o vão recuado. Inclui o revestimento Lume da parede esquerda e o canto côncavo do lado esquerdo. |
| Gaveteiro | Gaveteiro de 500 sobre rodízios, 4 gavetas. |
| Mesa de cabeceira | Caixa suspensa de 399 com 1 gaveta e recorte ondulado. |
| Cabideiro · 4 un | **Não aparece nas vistas.** Não lancei (Dúvida 1). |
| Cama com cabeceira estofada | Cama de solteiro com base estofada e cabeceiras em L. |
| Painel de meia parede | Cancún do piso a 852 + filete Sal Rosa de 18, nas paredes da janela, A e esquerda. |
| Gabinete do banheiro | Gabinete suspenso de 858 × 600 × 255. Tem as **5 prateleiras internas** do pedido: 2 + 2 nas colunas e 1 no centro. |
| Nicho do banheiro + Acabamento do espelho · 2 un | Coluna de 264 × 1665 ao lado do espelho. O "36" do meio são duas chapas de 18, ou seja, **dois módulos empilhados**:<br>• o de **baixo** (4 nichos abertos) virou **Nicho do banheiro**;<br>• o de **cima** (porta de 814 com **puxador passante**, como diz o pedido para o acabamento do espelho) virou **Acabamento do espelho**.<br>O projeto tem 1 un, o pedido 2 (Dúvida 9). |

---

## ⭐ Onde estão as curvas (chapa flexível)

A espessura da chapa flexível não aparece no projeto. Usei **6** como premissa. O desenvolvimento de cada canto de 90° é r × π/2 + 2 de folga. As cambotas são de Branco TX 15, com (r + 3)² cada.

| Móvel | Curva | Raio (escala) | Flexível | Cambotas |
|---|---|---|---|---|
| Escrivaninha | Canto da ponta do braço A (lado da entrada) | ≈ 15 | Noce 6: 25,6 × 13,6 | 2 |
| Escrivaninha | Canto da ponta do braço B (lado da janela) | ≈ 5 | Noce 6: 9,9 × 13,6 | 2 |
| Escrivaninha · nicho do canto | Canto côncavo entre a parede A e o painel da janela, do tampo ao teto | ≈ 10 | Lume 6: 17,7 × 183 | 5 |
| Escrivaninha · sob a bancada | Mesmo canto côncavo, do piso à bancada | ≈ 10 | Lume 6: 17,7 × 65 | 2 |
| Aéreos (3) | 4 cantos do casco por aéreo, acompanhando a porta arredondada | ≈ 9 | Lume 6: 16,1 × 25,2, 4 por aéreo (12) | 8 por aéreo |
| Painel da persiana esq. | Canto superior do lado da janela (retorno de 10) | ≈ 6 | Lume 6: 11,4 × 10 | 2 |
| Painel da persiana esq. | Canto côncavo entre a parede esquerda e a parede da janela | ≈ 10 | Lume 6: 17,7 × 175 | 5 |
| Gaveteiro | 2 cantos verticais da frente | ≈ 8 | Cancún 6: 14,6 × 53,2 (2) | 2 (meia altura; tampo e base recortados fazem o resto) |

**Sem flexível, e por quê:**
- **Cama:** a onda das cabeceiras é recorte no plano da chapa e vai coberta pelo estofado.
- **Mesa de cabeceira:** o ondulado é recorte no plano da frente.
- **Prateleiras do canto:** o canto arredondado é no plano; a fita acompanha.
- **Banheiro:** não há curvas.

**Como li as curvas:** no LayOut, superfície plana sai com cor chapada e superfície curva sai com degradê. Os degradês nos encontros dos painéis (Vistas A, B e C) e o render confirmam os cantos côncavos. Os raios são estimativa de escala (Dúvida 3).

---

## Medidas, premissas e peças, móvel por móvel

**Pé-direito:** 852 + 18 + 1750 = **262**.

### 1 · Escrivaninha: braço A 219,6 × 50,4 + braço B 80 × 44,9 (em L), 13,6 de altura
- **Braço A:** do painel da janela até a ponta, 2196 pela escala (Vista A).
- **Braço B:** cota 800 além do braço A. Fundos ≈ 50,4 e 44,9 (Vistas B e A).
- **Altura:** a cota diz "100", mas a escala dá ≈ 13,6 entre tampo e base. As frentes desenhadas têm ≈ 10. Modelei tampo 18 + frentes 10 + base 18 (Dúvida 4).
- **Peças em Noce 18:**
  - tampo e base inferior aparente, cada um em 2 peças com junta no canto;
  - 4 frentes de gaveta (3 × 49 no braço A, 1 × 55 no braço B), com caixa Branco e corrediça;
  - testeiras fixas de 10 nas pontas;
  - cabeceiras retas de 13,6 nas duas pontas;
  - 2 cantos em flexível.
- **Estrutura:** travessas traseiras e 6 montantes de apoio das corrediças em Branco 15.
- **Metalon** ("bancada reforçada com metalon"; na Vista A aparecem seções pretas de tubo na ponta do braço B): quadro estimado em **9,1 m**. São 2 × 2,2 + 5 × 0,45 no braço A e 2 × 0,8 + 2 × 0,4 no braço B. Chave nova `Metalon (m)`.
- **Caixa de tomadas embutida:** 1, na ponta do braço B (caixa clara desenhada na Vista A). Chave nova.
- **Recorte para lápis** ("Porta lápis integrado ao móvel", ponta do braço B): usinagem, que é serviço. Chave nova `Usinagem de recorte`.
- **Nicho do canto:**
  - revestimento Lume 18 na parede A, 37 × 183 de trecho reto, sobre sarrafos;
  - canto côncavo em flexível;
  - 4 prateleiras fixas Cancún 18 de 44,5 × 42 com canto frontal arredondado (Vista A ≈ 44,5, Vista B ≈ 44,8), com fixação invisível (2 por prateleira);
  - a face do lado da janela é o painel da persiana direito (item 5).
- **Sob a bancada, no canto:** revestimento Lume do piso a 65, com ≈ 72 de trecho reto na parede da janela (82,4 no total) e ≈ 41 na parede A (51 no total). Leva canto côncavo e **perfil de piso 1,13 m**.
- **Puxadores:** o render mostra pequenos botões nas gavetas. Entendo que são os puxadores de porcelana da cliente e não lancei (Dúvida 5).

### 2 · Prateleira: 140 × 3 × 25 ≈
- **Medidas:** 1400 × 30 (Vista A), fundo ≈ 25 (Vista B).
- **Construção:** 30 = duas chapas de Cancún 15 coladas, com fita de 35 na frente e nas pontas, numa só lâmina.
- **Fixação:** flutuante, com 3 fixações invisíveis e **alma de aço** (regra 4, > 1,20).

### 3 e 4 · Aéreos: 100 × 35 × 27 ≈ (2 portas) e 2 × 65 × 35 × 27 ≈ (1 porta)
- **Fundo:** ≈ 26,7 pelo perfil na Vista B. Os "417" da Vista B estão com a linha de cota cortada e não batem com o perfil desenhado (Dúvida 6).
- **Casco:**
  - teto, base e laterais em Lume 18 nos trechos retos, com 4 cantos em flexível Lume e 8 cambotas (frente e fundo de cada canto);
  - "nicho interno quadrado": duas tiras de Branco 15 fecham cada canto por dentro;
  - fundo Branco 6.
- **Portas:** Lume 18 com cantos arredondados r ≈ 9; a fita acompanha a curva. 2 dobradiças por porta.
- **Puxador passante:** 1 por porta, como peça comprada (chave `Puxador`; modelo em Dúvida 7).
- **Não lancei:** os pequenos ressaltos no alto de cada aéreo (Vista A), que parecem suportes de fixação.

### 5 · Painel da persiana: 51,8 × 175 e 51,5 × 183, caixas de ≈ 10
- **Esquerdo:**
  - face 41,8 × 175 de trecho reto, retorno de 10 do lado da janela e tampa inferior de 10 a 87 (sobre o filete);
  - sarrafos da caixa em Branco 15;
  - canto superior arredondado em flexível;
  - revestimento Lume 18 na parede esquerda (38 de trecho reto × 175, sobre sarrafos);
  - canto côncavo em flexível.
- **Direito:** face 36 × 183, retorno de 10 e sarrafos. Vai do tampo da escrivaninha ao teto.
- **Suspensos** acima de 87 e acima da bancada: sem perfil de piso.
- **Arandelas:** os dois discos no painel acima da cama são arandelas/interruptores. São elétrica, ficam fora.

### 6 · Gaveteiro: 50 × 56,8 × 45 + rodízios
- **Medidas:** 500 (Vista A); 568 × 450 (Vista B), com rodízios de ≈ 4,5 até a bancada a 65.
- **Peças:**
  - tampo Cancún 18 com os cantos da frente arredondados;
  - base Branco 18, que recebe os rodízios;
  - laterais Cancún 18 (trecho reto de 37);
  - costas em Cancún 15, porque o gaveteiro é móvel e as costas aparecem;
  - 2 cantos verticais curvos em flexível Cancún;
  - laterais internas Branco no alinhamento da abertura de 33,8, mais enchimento.
- **Gavetas:** 4 frentes Cancún 18 de 33,8 × 13,3, caixa Branco e 4 pares de corrediça.
- **Rodízio de silicone com trava:** 4.
- **Puxador:** não aparece no desenho (Dúvida 5).

### 7 · Mesa de cabeceira: 39,9 × 19 × 25 ≈
- **Medidas:** 399 (Vista B); altura ≈ 19 com o ondulado; fundo não cotado, adotei 25.
- **Peças:**
  - tampo, base aparente e laterais em Cancún 18;
  - costas de fixação em Branco 15;
  - 1 gaveta, cuja frente Cancún 18 fecha a frente toda e leva o recorte ondulado (usinagem de serviço), com caixa Branco e corrediça.
- **Puxador:** não aparece (Dúvida 5).
- **Interruptor e tomada** junto à mesa e à cama: são elétrica, ficam fora. Registro apenas.

### 8 · Cama com cabeceira estofada: 198 × 110 × 98 (base 193 × 47 × 93)
- **Medidas** (Vista C + Vista B): base 193 × 93 × 47 (28 + 232 + 210); cabeceira longa na parede 193 × até 109,9 na crista; cabeceira lateral do lado da janela 93 × 109,9; ambas com 5 de espessura.
- **Estrutura em MDF Cru:**
  - caixa da base em 18;
  - 2 travessas internas, sarrafos de apoio do estrado e rodapé recuado de 2,8, em 15;
  - base de MDF das duas cabeceiras em 18, inteiras do piso a 110, com recorte ondulado.
- **Faces estofadas** (estofado(): espuma D33 45 mm em m² + tecido em metro linear no rolo de 1,40):

| Face | Medida (cm) |
|---|---|
| Cabeceira longa, acima da base | 193 × 63 |
| Cabeceira lateral, face interna, acima da base | 93 × 63 |
| Base, lateral longa aparente | 193 × 47 |
| Base, pé | 93 × 47 |
| Verso da cabeceira lateral (só tecido, sem espuma: 118 × 130 no rolo, 1,43 m com +10%) | 98 × 110 |

- **Totais:** espuma **3,15 m²**, tecido **6,97 m**.
- **Estrado em metalon:** 1 (cama de marcenaria).
- **Sem perfil de piso:** a base é estofada.
- **Linha 232/210** da Vista C: entendi como a divisão da estrutura, não como gaveta ou bicama (Dúvida 8).

### 9 · Painel de meia parede: Cancún 85,2 + filete Sal Rosa 1,8
- **Parede da janela:** 194,7, da parede esquerda ao revestimento Lume sob a bancada, em 2 painéis. Mais a faixa de 31 × 6,6 atrás da bancada acima do tampo.
- **Parede A:** 169,7, do revestimento sob a bancada até a ponta da escrivaninha, em 2 painéis.
- **Parede esquerda:** ≈ 13, entre a cabeceira lateral e a parede da janela (Vista C).
- **Fixação:** sarrafos de MDF Branco 15 (10), sem pinus.
- **Filete Sal Rosa 18** em tira de 1,8: 225,6 + 167,1 + 13.
- **Sem perfil de piso:** o pedido diz "sem perfil metálico" (Dúvida 10).

### 10 · Gabinete do banheiro: 85,8 × 60 × 25,5
- **Corpo:**
  - laterais e base aparente em Lume 18 (suspenso a ≈ 17 do piso);
  - travessas superiores sob a pedra;
  - 2 divisórias e 2 horizontais fixas a 6,5 do topo nas colunas, em Branco 15;
  - fundo Branco 6, com furo do sifão.
- **5 prateleiras soltas Branco 15:** 2 × 13,5, 2 × 13,7 e 1 × 55, com suportes.
- **Frentes:** testeira fixa de 16,5 em Lume na frente da cuba; portas 2 × 58,5 × 13,6 e 2 × 43,5 × 27,5; 8 dobradiças.
- **Puxador:** de porcelana, da cliente (fora).
- **Fora:** pedra, cuba e metais.

### 11 · Nicho do banheiro: módulo de baixo da coluna, 26,4 × 84,9 × 14,5 ≈
- **Fundo:** ≈ 14,5 pela planta (a escala da planta foi calibrada no 858).
- **Peças:**
  - laterais, base e teto em Lume 18;
  - 4 horizontais fixas que formam os nichos (sem suporte, regra 18);
  - fundo Lume 6 (o nicho é aberto e o fundo aparece).
- **Ponto elétrico** reposicionado: fora.

### 12 · Acabamento do espelho: módulo de cima da coluna, 26,4 × 81,6 × 14,5 ≈
- **Corpo:** laterais Lume 18; teto e base Branco 18 (interior fechado); 3 prateleiras Branco 15 com suporte; fundo Branco 6.
- **Porta:** Lume 18 de 81,4 × 26,4, com 2 dobradiças e **puxador passante** (peça comprada).
- **Espelho:** não lancei o vidro (Dúvida 11).

---

## Chaves novas (⚠)

| Chave | Onde | Quantidade |
|---|---|---|
| `Caixa de tomadas embutida` | Escrivaninha | 1 |
| `Metalon (m)` | Escrivaninha, reforço da bancada | 9,1 m |
| `Usinagem de recorte` | Recorte para lápis e recorte ondulado da mesa de cabeceira | 2 (serviço, sai da planilha) |

Também há materiais novos de chapa:
- `MDF flexível Noce Amêndoa Duratex 6`;
- `MDF flexível Cancún Sudati 6`;
- `MDF flexível Lume Guararapes 6`;
- `MDF Cru 18/15`;
- `MDF Lume Guararapes 6`;
- `MDF Sal Rosa Arauco 18`.

## Totais de conferência (área de peça, antes do aproveitamento)

| Material | Área | Chapas (a 80%) |
|---|---|---|
| Lume 18 | 7,7 m² | 2 |
| Branco 15 | 6,9 m² | 2 |
| Cru 18 | 5,6 m² | 2 |
| Cancún 18 | 5,1 m² | 2 |
| Noce 18 | 3,3 m² | 1 |
| Branco 6 | 2,2 m² | 1 |
| Flexível Lume 6 | 1,25 m² | 1 |
| Cancún 15 | 0,95 m² | 1 |
| Cru 15 | 0,9 m² | 1 |
| Branco 18 | 0,3 m² | 1 |
| Lume 6 | 0,2 m² | 1 |
| Flexível Cancún 6 | 0,16 m² | 1 |
| Sal Rosa 18 | 0,07 m² | 1 |
| Flexível Noce 6 | 0,05 m² | 1 |

**Fita:** ≈ 109 m.

**Ferragens e insumos:**

| Insumo | Quantidade |
|---|---|
| Dobradiças | 18 |
| Pares de corrediça | 9 |
| Suportes de prateleira | 8 |
| Fixações invisíveis | 11 |
| Alma de aço | 1 |
| Puxadores passantes | 5 |
| Rodízios com trava | 4 |
| Perfil de piso | 1,13 m |
| Estrado em metalon | 1 |
| Metalon | 9,1 m |
| Espuma | 3,15 m² |
| Tecido | 6,97 m |

## Alertas do auditor (32), justificados

- **"Sem fita" nas chapas flexíveis:** as bordas da flexível morrem no tampo, na base e nos painéis vizinhos. Também nos montantes internos da escrivaninha, na lâmina inferior da prateleira de 30 (a fita de 35 vai numa lâmina só) e nas costas da mesa de cabeceira (contra a parede).
- **"Sem puxador":**
  - escrivaninha, gabinete, gaveteiro e mesa de cabeceira: puxador de porcelana da cliente, ou não desenhado (Dúvida 5);
  - aéreos e acabamento do espelho: o puxador passante está lançado como F com chave `Puxador`, que o auditor não lê.
- **"Sem perfil de piso":** prateleira, aéreos, painel da persiana, mesa de cabeceira, gabinete, nicho e acabamento são suspensos. O gaveteiro está sobre rodízios, a cama é estofada e a meia parede é "sem perfil metálico" (Dúvida 10).

---

## Dúvidas

1. **Cabideiro · 4 un (Lume):** não aparece em nenhuma vista do projeto de fabricação. No render há dois discos no painel acima da cama, que li como arandela/interruptor. **Não lancei.** Onde ficam, e qual o desenho e a medida?
2. **Roupeiro:** confirmado fora (contrato). Nenhuma peça lançada. O painel de 518 à esquerda da janela é painel, não roupeiro.
3. **Raios das curvas:** todos foram tirados por escala e pelo render (escrivaninha 15 e 5; cantos côncavos 10; aéreos 9; gaveteiro 8; painel 6). Confirmar com o Lucas. Confirmar também a espessura da flexível (adotei 6) e se ela é comprada na cor ou crua para revestir.
4. **Altura da bancada:** a cota diz 100, mas a escala dá ≈ 136 (tampo 18 + frentes de 100 + base 18). Lancei 13,6. Se for 10 no total, as frentes caem para ≈ 6,4 e a flexível fica com 10 de altura.
5. **Puxadores das gavetas** (escrivaninha, gaveteiro, mesa de cabeceira): o render mostra botões na escrivaninha. São os de porcelana Nanda Devi da cliente? O gaveteiro e a mesa de cabeceira não mostram puxador. Se a abertura for por toque, entra corrediça touch (R$ 500, regra 5).
6. **Fundo dos aéreos e da prateleira de 1,40:** pela escala ≈ 27 e ≈ 25. Os "417" da Vista B não batem com o desenho. Se os aéreos tiverem 41,7 de fundo, sobe o Lume e a flexível.
7. **"Puxador passante":** qual o modelo (perfil de alumínio? quantos cm?). Lancei 1 por porta: 2 + 1 + 1 nos aéreos e 1 no banheiro.
8. **Cama:** a Vista C divide a base em 232 + 210. É só estrutura ou há gaveta/bicama? E a espessura: o executivo dá 50 para a cabeceira, mas MDF 18 + espuma D33 45 dá ≈ 63. Vale a espuma de 45 [Jonathan] ou 35?
9. **Acabamento do espelho:** o pedido vende 2 un e o projeto tem 1 coluna, porque do outro lado do espelho está o box. O **toalheiro de mão** do pedido não aparece no projeto e não foi lançado: é nosso? Qual modelo? Também confirmar a divisão da coluna: módulo de baixo = Nicho do banheiro, módulo de cima = Acabamento do espelho.
10. **"Sem perfil metálico" da meia parede:** quer dizer filete em MDF em vez de perfil, ou também sem perfil de proteção de piso (regra 6)? Não lancei perfil na meia parede. Lancei 1,13 m no revestimento Lume sob a bancada, pela regra 6.
11. **Espelho do banheiro:** ≈ 74,5 × 160, entre a coluna e o box, da bancada ao forro. O projeto não diz se é nosso; o pedido vende só o acabamento. **Não lancei o vidro.**
12. **Banheiro em "MDF Lume Guararapes ULTRA":** o pedido diz Lume, e lancei Lume. A versão Ultra (resistente à umidade) é outro código e outro preço. Comprar Ultra? E o interior (Branco TX pela regra 21) também deve ser Branco Ultra no banheiro?
13. **Mesa de cabeceira:** o fundo não é cotado (adotei 25). O recorte ondulado é só na frente ou o tampo também é ondulado?
14. **Revestimento Lume no canto da escrivaninha, sob a bancada** (82,4 na parede da janela e 51 na parede A, do piso à bancada): li como revestimento, porque o pedido não cita. Confirmar.
15. **Nome na assinatura:** a assinatura dos dois termos parece ser de outro nome ("… Nascimento"), não de Raquel Franco. Confirmar quem assinou e se vale.
