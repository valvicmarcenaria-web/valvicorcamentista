# As imagens da proposta da Jaqueline

⭐ **Não há render de 3D neste projeto.** O executivo da BEJO são 22 pranchas
técnicas, e só. Então as folhas de ambiente trazem **a própria elevação do
executivo**, recortada — que é exatamente o que foi orçado, e é mais honesto
do que uma imagem de catálogo.

⛔ **As folhas das marcas (Blum e Häfele) NÃO levam desenho do projeto do
cliente.** Foi a correção que o Jonathan pediu na proposta anterior:
*"as imagens da Blum nao esta como o solicitado, vc usou imagens do projeto do
cliente"*. A folha da **Häfele** usa as quatro imagens do catálogo dela que o
Jonathan mandou (`img/ferragem/hafele1..4.jpg`, as mesmas da proposta da
Karylen); a da **Blum** segue de texto, com a faixa escura dos 200.000 ciclos.

## A receita do recorte

```bash
# 1 · a prancha a 150 dpi
pdftoppm -r 150 -png -f <p> -l <p> MARCENARIA_JACQUELINE.pdf p

# 2 · corta o carimbo BEJO (sempre embaixo) e o título/legenda da prancha,
#     depois apara o branco e devolve uma margem de 16 px
convert p-<p>.png -crop x820+0+60 +repage \
        -fuzz 4% -trim +repage \
        -bordercolor white -border 16 -resize 1500x -quality 88 e<p>.jpg
```

⚠ **O `820` vale para as pranchas em escala 1/25.** A prancha 04 (elevação 02
da cozinha, escala 1/12,5) tem o desenho menor e o título mais alto: ali o
corte é **`x700+0+60`**. Se o título "ELEVAÇÃO 0x · Escala" ou a legenda
"MDF A DEFINIR COM A CLIENTE · SUGERIDO: NAZCA DURATEX" aparecer no recorte,
o corte está frouxo — e essa legenda **contradiz a proposta**, que está
orçada no Melamínico Fosco.

## Quais entram

| arquivo | prancha | onde é usada |
|---|---|---|
| `e03.jpg` | 02 · elevação 01 da cozinha | folha da **Cozinha** |
| `e09.jpg` | 08 · elevação 01 do gourmet | folha do **Espaço gourmet** |
| `e14.jpg` | 13 · elevação 02 e corte DD do quarto | folha do **Quarto do casal** |
| `e22.jpg` | 21 · elevação 01 do closet, com as portas de vidro | **capa** e folha do **Closet** |
| `e19.jpg` | 18 · elevação 01 do closet, por dentro | **contracapa** |
| `e17.jpg` | 16 · planta do closet | folha **quem responde** (pág. 05) |
| `e03`, `e09`, `e22` | — | a **tira de três** no pé das folhas de investimento |
| `ferragem/hafele1..4.jpg` | catálogo Häfele | folha da **Häfele** (pág. 11) |
| `ferragem/blum-dobradica.jpg` | catálogo Blum · CLIP top | folha da **Blum**, coluna da dobradiça |
| `ferragem/blum-corredica.jpg` | catálogo Blum · MOVENTO | folha da **Blum**, coluna da corrediça |
| `ferragem/blum-articulador.jpg` | catálogo Blum · AVENTOS | folha da **Blum**, coluna do articulador |
| `ferragem/blum-cozinha.jpg` | catálogo Blum · ambiente | folha da **ferragem** (pág. 09) |
| `ferragem/blum-movimento.jpg` | catálogo Blum · fechamento | folha da **ferragem** (pág. 09) |
| `e05.jpg` | 04 · elevação 02 da cozinha (a ilha) | reserva |
| `e12.jpg` | 11 · interno do balcão do gourmet | reserva |

⭐ A capa mostra o closet **fechado** e a contracapa o **mesmo closet por
dentro**. É a narrativa do caderno inteiro em duas folhas.

## ⭐ O modificador `.dw`

O caderno da Karylen punha **foto de render** em `.ph`, `.hero`, `.cover .ph` e
`.strip div`, todas com `background-size:cover` — e render cortado continua
lendo bem. Aqui o que entra é **elevação técnica**, e desenho cortado não serve
para nada: some cota, some módulo, some a prova de que o orçamento saiu dali.

Por isso cada uma dessas caixas recebe a classe extra **`.dw`**, que troca
`cover` por `contain` sobre o creme da paleta. **É a única adaptação do padrão
a este projeto** — nenhuma outra regra do CSS da Karylen muda.

## ✅ As imagens da Blum chegaram [Jonathan, 03/12/2026]

`blum.com` está fora da allowlist de rede desta sessão, então as cinco imagens
vieram do Jonathan. Três entram nos `.ims` da folha da Blum, uma por coluna; as
outras duas ficam no `.strip` da folha da ferragem, que agora é **composição, e
não quantitativo** — ele pediu que os números de dobradiça, corrediça e
articulador saíssem da folha de venda.

⭐ **Nenhuma imagem se repete entre as duas folhas.** Por isso o strip da folha
09 é de duas colunas e não de três: a corrediça em destaque laranja é a estrela
da folha seguinte, e repeti-la enfraqueceria as duas.

### ⚠ O corte das duas imagens da folha 09

O `.strip` do padrão é de três caixas iguais e bem horizontais, e **as duas
imagens da folha 09 não são horizontais**:

| imagem | formato | por quê |
|---|---|---|
| `blum-cozinha` | **quadrada** | báscula em cima, dobradiça ao lado, gaveta embaixo — corte horizontal mata as três |
| `blum-movimento` | **faixa** | a ação é a frente e o rasgo da corrediça; em cima é parede branca, embaixo é piso |

Então o strip da folha 09 é **assimétrico** — `74mm` para a primeira, o resto
para a segunda — e **cada arquivo foi recortado na proporção da sua caixa**, não
na do padrão:

```bash
convert 9.webp -resize 1100x -crop 1100x956+0+30  +repage -quality 88 blum-cozinha.jpg
convert 6.png  -resize 1100x -crop 1100x460+0+150 +repage -quality 88 blum-movimento.jpg
```

⛔ Se trocar alguma dessas duas imagens, **recorte antes de publicar**. Jogar
um arquivo quadrado numa caixa de 2,9:1 e deixar o `cover` resolver foi
exatamente o que o Jonathan devolveu: *"o corte das imagens nao ficou legal"*.
