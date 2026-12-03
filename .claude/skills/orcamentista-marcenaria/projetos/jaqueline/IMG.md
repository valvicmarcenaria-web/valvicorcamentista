# As imagens da proposta da Jaqueline

⭐ **Não há render de 3D neste projeto.** O executivo da BEJO são 22 pranchas
técnicas, e só. Então as folhas de ambiente trazem **a própria elevação do
executivo**, recortada — que é exatamente o que foi orçado, e é mais honesto
do que uma imagem de catálogo.

⛔ **As folhas das marcas (Blum e Häfele) NÃO levam desenho do projeto do
cliente.** Foi a correção que o Jonathan pediu na proposta anterior:
*"as imagens da Blum nao esta como o solicitado, vc usou imagens do projeto do
cliente"*. Aqui elas são de texto, com faixa escura e três colunas.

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
| `e05.jpg` | 04 · elevação 02 da cozinha (a ilha) | reserva |
| `e12.jpg` | 11 · interno do balcão do gourmet | reserva |
| `e17.jpg` | 16 · planta do closet | reserva |

⭐ A capa mostra o closet **fechado** e a contracapa o **mesmo closet por
dentro**. É a narrativa do caderno inteiro em duas folhas.

## ⬜ Pendência

As folhas da Blum e da Häfele seguem **sem foto de produto do catálogo do
fabricante**. `blum.com` está fora da allowlist de rede desta sessão. As quatro
imagens da Häfele que o Jonathan mandou no projeto anterior estão em
`karelen/img/ferragem/`; usá-las só na folha da Häfele deixaria a marca
recomendada visualmente mais pobre que a segunda opção, então as duas folhas
ficaram de texto. Quando chegarem as fotos da Blum, as duas entram juntas.
