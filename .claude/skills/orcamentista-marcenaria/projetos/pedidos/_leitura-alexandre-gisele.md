# Alexandre e Gisele (Cond. Retiro do Chalé): leitura do executivo

**Fonte:** Ionah Pinho arquitetura & interiores. São 3 folhas A4, **só imagem** (sem texto vetorial). Li cada uma a
300 dpi, girada 90° e recortada nas cotas. **Levantamento:** `_lev_alexandre_gisele.py`, 2 itens, sem preço.
**Escopo vendido:** `../alexandre-gisele/escopo-producao-alexandre-gisele.html` (contrato de 26/11/2026, linha Hettich).
**Lido em:** 12/12/2026. **Unidade:** cm.

**Cores:**

- **Gourmet:** frentes em **MDF Cafelatte Matt Arauco**; caixaria e interno em **MDF Frapê Matt Arauco**.
- **Lavanderia:** **MDF Frapê Matt Arauco** no externo e no interno. O rótulo em vermelho da folha diz "MDF FRAPÊ EXTERNO E INTERNO".

> ⚠ **Exceção à regra 21 neste projeto.** O escopo vendido e o executivo definem o interno em **Frapê Matt**, e não em
> Branco TX. Por isso caixaria, horizontais, prateleiras, caixas de gaveta e fundos estão em Frapê Matt. Os 17
> alertas do auditor que dizem "interior de armário fechado é Branco TX" vêm dessa decisão e estão justificados.
> Fundos em **Frapê Matt 6**: não sei se a Arauco fabrica o Frapê Matt em 6 mm (Dúvida 1).

---

## Folhas consultadas

| Folha | Conteúdo | O que tirei |
|---|---|---|
| MARCENARIA_ARM PISCINA 01 R01 (folha 01, out/2026) | Planta da bancada (granito Branco Siena polido) e planta do armário, esc. 1/25 | Bancada em L. O braço da parede da churrasqueira tem 165 × 60, com a cuba. O braço da meia parede (H = 100) tem 186 × 50. Armário: 2 \| 88 \| 2 \| 73 ao longo da parede, e 106 \| 2 \| 76 \| 2 no braço. Frentes: **90** ("porta basculante") e **25** num braço, **46** e **80** no outro (126 = 46 + 80). Fundos: 58 + 2 de frente; 48 + 2. Rótulos: "PORTAS DE GIRO COM DOBRADIÇA 180°", "PRATELEIRA" no módulo da cuba e no canto, "GAVETÃO", "APOIO VERTICAL DA BANCADA EM PEDRA" (fecho de 2 na ponta do braço). Os arcos tracejados mostram cada porta de canto girando **pela ponta oposta ao canto**. |
| MARCENARIA_ARM PISCINA 02 R01 (folha 02, out/2026) | Cortes aa e bb e detalhe "Utilizar modelo puxador" | Altura 85 = pedra 10 + armário 65 + **SÓCULO 10**. Corte bb: báscula 32,5 sobre gavetão 32,5 (90), porta 180° de 25 e o canto (50) em corte com prateleira. Corte aa: o módulo da cuba em corte (cuba, sifão, prateleira, gavetão), porta 180° de 46, gaveta 15 e gavetões 25 + 25 (80). Nos dois cortes, o sóculo sob o corpo tem a **hachura cinza das paredes** e está **recuado ~10** da frente. Puxador: **perfil cava em alumínio bronze**, 61 mm de altura com abertura de 30, frente chanfrada a 45° no topo, "para fita de borda e fechamento lateral". |
| MARCENARIA_ARM LAVANDERIA R00 (folha 01, nov/2026) | Planta, planta interna e vista frontal, esc. 1/25 | Bancada de 166 × 60 com 2 tanques em granito Branco Siena, entre as máquinas (lado livre) e a parede. Interno: 2 \| 80 \| 2 \| 80 \| 2. Fundo 58 + 2. Altura 83 = pedra 5 + armário 68 + sóculo 10. **4 portas de 41,5** abrindo aos pares pelo meio. "Com puxador perfil bronze (prateleira removível interna)". Mesmo detalhe de puxador. |

**Convenção das folhas.** Nas portas de canto, a planta mostra a dobradiça na ponta oposta ao canto. Nas vistas, o
"V" tracejado aponta para o canto. Logo, nesta arquiteta, **o bico do V aponta o lado que abre**, e as linhas partem
do lado da dobradiça. Com isso li o sentido de todas as frentes.

---

## Móvel por móvel

### 1 · Gourmet · Armário em L sob a bancada gourmet
**Medida:** 165 + 186 (L) × 65 (+ sóculo 10 de alvenaria) × 60 / 50.

**Altura das frentes.** O perfil cava ocupa ~3 cm no topo de cada faixa cotada (é a faixa branca entre as frentes
nos cortes). A frente em MDF é a faixa menos 3:

| Faixa | Frente em MDF |
|---|---|
| Cuba: 32,5 + 32,5 | 29,5 cada |
| Gaveteiro: 15 + 25 + 25 | 12, 22 e 22 |
| Portas de canto: 65 | 62 |

A fita das frentes vai em 3 arestas, porque o topo morre no perfil.

**Montantes.** Laterais e divisórias estão em **Frapê 18**: o executivo as desenha com 2 e elas sustentam o granito.

- **Módulo da cuba (2 | 88 | 2, fundo 58):**
  - lateral esquerda encostada na churrasqueira, que não aparece;
  - divisória com o canto;
  - base;
  - 2 travessas sob a pedra (sem teto, por causa da cuba);
  - **horizontal fixa** de 88 entre a frente de cima e o gavetão (a "PRATELEIRA" da planta e do corte aa), em 18 e sem suporte;
  - fundo de 6 com recorte para a hidráulica.
- **Frente da cuba (90 × 29,5): ABRE PARA BAIXO.** Pelo V tracejado, o bico fica no topo e a dobradiça no pé. O
  perfil cava fica no topo, que é onde se puxa. Lancei **2 dobradiças Hettich + 2 "Pistão com amortecimento"**, e
  não o HK-xs. ⚠ O projeto a chama de "porta basculante". No levantamento ela se chama **"Frente tombante da cuba
  (abre para baixo)"**, porque o `conferir_um.py` exige HK-xs para toda peça com "bascula" no nome, e esta não leva.
- **Gavetão sob a cuba:** frente 90 × 29,5, caixa Frapê 15 de 22 de altura e 53 de fundo, fundo de 6 e 1 corrediça oculta de extração total.
- **Canto: duas portas de giro independentes**, 25 (braço da parede) e 46 (braço da meia parede), as duas com
  62 de altura.
  - Cada porta é articulada na divisória do módulo vizinho e abre para fora do canto com **dobradiça 180°**:
    2 por porta, 4 no total, lançadas com a chave `Dobradiça Hettich` e "180°" no nome (Dúvida 4).
  - **Não** é porta dupla articulada nem canto cego. As duas folhas se encontram na quina externa, sem montante.
  - O interior é **um compartimento em L**: 73 × 58 ao longo da parede, mais 46 × 48 no braço. Leva:
    - divisória com o gaveteiro;
    - base em 2 trechos;
    - travessas sob a pedra (frente 23 + 46; fundo 73 + 104);
    - 2 fundos de 6 (parede 73, meia parede 104);
    - **prateleira em L** em 2 trechos de Frapê 18 (o de 73 passa de 70), com um jogo de suportes em cada trecho.
- **Gaveteiro (106 | 2 | 76 | 2, fundo 48):**
  - Frentes de 80: gaveta de 12 e 2 gavetões de 22.
  - Caixas Frapê 15 de 43 de fundo, com 9 e 18 de altura. 3 corrediças ocultas de extração total.
  - ⚠ Na planta, a ponta do braço é o **apoio de pedra**, sem lateral de MDF. Acrescentei uma **lateral de Frapê 18
    junto à pedra**, porque a corrediça não se fixa no granito. O vão útil passa de 76 para ~74.
- **Ferragens:**
  - 6 dobradiças: 4 de 180° nas portas de canto e 2 na frente tombante;
  - 2 pistões com amortecimento;
  - 4 corrediças Hettich ocultas de extração total;
  - 2 jogos de suporte de prateleira;
  - **4,91 m de perfil cava bronze** (90 + 90 + 25 + 46 + 80 × 3).
- **Sóculo:** **alvenaria**, com a hachura cinza das paredes nos cortes aa e bb, 10 de altura e recuada ~10. É obra.
  Não lancei sóculo de MDF nem pés reguláveis. **Sem perfil de piso**: o móvel apoia no sóculo e não toca o chão
  (o alerta do auditor está justificado). Ver a Dúvida 3.
- **Área molhada:** o projeto **não** pede MDF resistente à umidade (Ultra). Está "MDF Cafelatte Matt / Frapê Matt"
  em tudo. Ver a Dúvida 2.

### 2 · Lavanderia · Armário sob a bancada da lavanderia
**Medida:** 166 × 68 (+ sóculo 10) × 60.

- **Caixa em Frapê 18:**
  - lateral esquerda **aparente** (lado das máquinas), com fita na frente e na aresta de baixo;
  - divisória central;
  - lateral direita encostada na parede.
- **Por módulo de 80:** base Frapê 15, 2 travessas sob a pedra e fundo Frapê 6 com recorte para a hidráulica dos tanques.
- **Prateleira removível interna:** 1 por módulo, 80 × 55, em **Frapê 18** porque passa de 70, com suporte.
- **4 portas de giro** de 41,5 × 65 (faixa de 68 menos 3 do perfil) em Frapê 18. Pelo V tracejado e pela planta
  interna, abrem aos pares pelo meio: as das pontas na lateral, as do meio na divisória. 2 dobradiças Hettich por porta, 8 no total.
- **Perfil cava bronze:** 4 × 0,415 = **1,66 m**.
- **Sóculo de 10:** não há corte nesta folha. Segui a solução do gourmet (alvenaria, obra). Sem perfil de piso (Dúvida 3).
- **Área molhada** (sob tanques): o projeto **não** pede Ultra (Dúvida 2).

---

## O que ficou fora e por quê
- **Pedra (granito Branco Siena):** bancadas, tanques, frontões, testeira de 10 e o **apoio vertical em pedra**.
  Pedra nunca é nossa (regra 19).
- Cuba, tanques, metais, sifões, churrasqueira e meia parede existentes.
- **Sóculo em alvenaria:** obra.
- **Chanfro de 45° no topo das frentes**, para encaixar o perfil cava. É usinagem (serviço) e não lancei linha.

## Alertas do auditor (0 erros, 21 alertas), todos justificados
- **17 × "interior … é Branco TX":** exceção do escopo (interno em Frapê Matt).
- **2 × "sem puxador lançado":** o puxador é o **perfil cava de alumínio bronze**, lançado como F com a chave nova
  `Perfil puxador cava bronze` (m). O auditor só procura `Cava usinada` ou Slim.
- **2 × "sem perfil de piso":** os dois armários apoiam em sóculo de alvenaria.

## Chaves novas
- `Perfil puxador cava bronze` (m): ⚠ chave nova. Metros = largura de cada frente (4,91 m no gourmet e 1,66 m na lavanderia).
- `Pistão com amortecimento` (un): já existe no `base.bascula_baixo`. 2 na frente tombante da cuba.

---

## Dúvidas
1. **Frapê Matt 6 mm:** a Arauco fabrica o Frapê Matt em 6 mm para os fundos (e os fundos de gaveta)? Lancei
   `MDF Frapê Matt Arauco 6`: ~0,86 chapa no gourmet e ~0,27 na lavanderia. Se não houver, a alternativa é outro
   6 mm (Branco TX 6 ou Frapê comum 6), e isso precisa do OK da arquiteta, porque o escopo diz "interno em Frapê Matt".
2. **MDF resistente à umidade (Ultra):** os dois armários ficam sob cuba ou tanque, em área molhada (gourmet de
   piscina e lavanderia), e o projeto não pede Ultra. Mantenho o MDF padrão conforme o vendido. Vale oferecer
   Ultra ao menos na base e no fundo dos módulos da cuba e dos tanques?
3. **Sóculo:** no gourmet, os cortes mostram o sóculo em alvenaria recuada (hachura cinza). Na lavanderia não há
   corte. Confirmar que a obra executa os dois sóculos. Se algum for nosso, acrescentar:
   - sóculo de MDF recuado de 10 de altura (gourmet ~165 + 186; lavanderia 166), com travessas;
   - perfil de proteção de piso (lavanderia 1,66 m; gourmet ~3,5 m).
4. **Dobradiça 180°:** as portas de canto pedem dobradiça de abertura 180° (Hettich: modelo de abertura ampla).
   Lancei 4 com a chave `Dobradiça Hettich`, mas ela é mais cara que a de 110°. Criar chave própria
   ("Dobradiça Hettich 180°") para precificar certo?
5. **Frente da cuba:** li que **abre para baixo** (dobradiça no pé, perfil cava no topo), pela convenção da própria
   arquiteta. Confirmar com ela. Se for báscula para cima, troca: sai dobradiça + pistão e entra 1 Blum HK-xs.
   Pode ser também uma frente tombante com bandeja basculante: nesse caso, ver o kit.
6. **Lateral do gaveteiro junto à pedra:** acrescentei uma lateral de Frapê 18 para fixar as corrediças, que a
   planta não desenha (a ponta é o apoio de granito). Confirmar com a arquiteta, porque ela tira ~2 cm do vão interno.
7. **Lateral aparente da lavanderia:** a ponta esquerda fica livre, junto às máquinas. Lancei a lateral em Frapê 18
   com fita em 2 arestas. Confirmar se ali há folga visível ou se a máquina encosta.
