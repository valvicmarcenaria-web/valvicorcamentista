# Renders da proposta

Recortados de **APRESENTAÇÃO KARYLEN E HENRIQUE-compactado.pdf** (Drive, pasta
`Karylen`, id `1HpoHnQlptzLElkk7p6shJ62S00g98UA_`), uma imagem por ambiente.

O nome do arquivo é a página do PDF de origem. A receita do recorte:

    pdftoppm -r 150 -jpeg -jpegopt quality=92 -f <p> -l <p> ap.pdf r
    convert r-<p>.jpg -gravity South -chop 0x108 +repage \
            -bordercolor white -border 2 -fuzz 3% -trim +repage -quality 88 pg<p>.jpg

O `-chop 0x108` tira a barra cinza de legenda do pé da página (ela começa em
y≈1096 de 1200). O `-trim` com borda branca recorta a margem lateral dos renders
verticais — por isso uns saem 1600×1092 e outros 873×1092.

| arquivo | ambiente da proposta |
|---|---|
| pg07 | capa |
| pg34 | 01 Apoio do 2º pavimento |
| pg28 | 02 Área de serviço e despensa |
| pg19 | 03 Banho social |
| pg12 | 04 Cozinha · e tira de rodapé |
| pg37 | 05 Escritório |
| pg20 | 06 Quarto de hóspedes |
| pg17 | 07 Sala de estar |
| pg13 | 08 Sala de jantar |
| pg50 | 09 Suíte 01 |
| pg52 | 10 Banho 01 |
| pg57 | 11 Suíte 02 · e tira de rodapé |
| pg61 | 12 Banho 02 |
| pg27 | 13 Lavabo |
| pg41 | 14 Suíte master · quem responde · tira de rodapé |
| pg43 | 15 Banho e closet da suíte master |
| pg04 | contracapa |
