# -*- coding: utf-8 -*-
"""O texto comercial da proposta da Jaqueline — um bloco por ambiente.

`chave` bate com o nome do móvel em itens.py, para o build conferir que não
sobrou nem faltou móvel entre o orçamento e a proposta.
"""

AMB = {
 '01 Cozinha': dict(
   nome='Cozinha', img='e03',
   lbl='COZINHA · ELEVAÇÃO 01 DO EXECUTIVO',
   chamada='Três metros e onze de parede, mais a ilha.',
   nota=('O QUE A ELEVAÇÃO 01 JÁ RESOLVE',
     'A torre de forno e microondas sobe <b>os 2,78 inteiros</b> e encosta no teto — não sobra '
     'aquela faixa de pó em cima do armário. E a cava em 35° significa que <b>não há puxador '
     'aparente</b> na linha inferior: a pega é usinada na própria frente, em ângulo.'),
   mat='MDF MELAMÍNICO FOSCO 18 · 15 · 6 MM · VIDRO REFLECTA BRONZE COM PERFIL '
       'BRONZE · PUXADOR CAVA USINADO EM 35° · PUXADOR SOBREPOR SLIM SOTTILE '
       '160 MM DOURADO, ZEN DESIGN · FECHO TOQUE · ARTICULADOR DE BÁSCULA',
   itens=[
    ('Armário superior',
     'Torre de 70 suspensa, com <b>duas portas de abrir em fecho toque</b> e um '
     '<b>basculante de puxador passante</b> sobre articulador. Duas prateleiras '
     'internas.'),
    ('Torre de forno e microondas',
     'Coluna de 70 por <b>2,78 de altura</b>: nicho de forno, nicho de microondas, '
     'dois gavetões de 28,8 e, no alto, <b>duas folhas de vidro reflecta bronze</b> '
     'com o puxador Sottile dourado.'),
    ('Bancada da parede',
     '<b>1,71 de bancada</b> em quatro módulos: três portas de abrir, uma gaveta '
     'dupla e um gavetão. <b>Cava usinada em 35°</b> em todas as frentes — o '
     'puxador é o próprio móvel.'),
    ('Ilha',
     '<b>1,40 por 77</b>, com as <b>costas acabadas</b> para ser vista dos dois '
     'lados. Uma gaveta dupla e três gavetões, cinco caixas ao todo.'),
   ]),

 '02 Espaço gourmet': dict(
   nome='Espaço gourmet', img='e09',
   lbl='ESPAÇO GOURMET · ELEVAÇÃO 01 DO EXECUTIVO',
   chamada='Uma bancada em L de quase cinco metros, e o balcão no meio.',
   nota=('O CANTO DO L É O DETALHE QUE SEPARA',
     'Canto de bancada em L costuma virar espaço morto. Aqui a <b>dobradiça de 165°</b> abre a '
     'porta quase rente à lateral, e o que está no fundo do canto sai sem ginástica. É uma '
     'ferragem que custa mais e aparece zero — e é por isso que ela precisa estar no orçamento '
     'desde o começo.'),
   mat='MDF MELAMÍNICO FOSCO 18 · 15 · 6 MM · PUXADOR CAVA USINADO EM 35° · '
       'DOBRADIÇA DE 165° NO CANTO · NICHO DE LAVA-LOUÇA E DE LIXEIRA EMBUTIDA',
   itens=[
    ('Bancada em L · trecho principal',
     '<b>3,45 de bancada</b>: gavetão de 58, vão aberto para a <b>lava-louça</b>, '
     'quatro portas de abrir — uma delas com <b>lixeira embutida</b> —, gaveta '
     'dupla e gavetão.'),
    ('Bancada em L · trecho do canto',
     '<b>1,30 no retorno do L</b>, com <b>porta tempero</b> de 30 e duas portas de '
     'abrir em <b>dobradiça de 165°</b>, que é o que faz o canto abrir inteiro em '
     'vez de virar espaço morto.'),
    ('Balcão central',
     '<b>2,70 de balcão</b> com costas acabadas: quatro gavetas internas e quatro '
     'gavetões, em seis frentes. <b>Oito caixas de gaveta</b> num móvel só.'),
   ]),

 '03 Quarto do casal': dict(
   nome='Quarto do casal', img='e14',
   lbl='QUARTO DO CASAL · ELEVAÇÃO 02 E CORTE DD DO EXECUTIVO',
   chamada='Duas paredes inteiras em ripado, e nada de roupeiro — ele é o closet.',
   nota=('POR QUE O RIPADO É O ITEM MAIS TRABALHOSO DESTE PROJETO',
     'São <b>190 ripas de 4 cm</b> entre a cabeceira, o painel e a faixa superior. Cada uma é '
     'cortada, tem as duas faces longas fitadas e é aplicada com 1 cm exato de intervalo. Só o '
     'ripado consome <b>454 metros de fita de borda</b> — mais da metade do projeto inteiro.'),
   mat='MDF MELAMÍNICO FOSCO 18 · 15 · 6 MM · 190 RIPAS DE 4 CM APLICADAS UMA A '
       'UMA · FITA E PERFIL DE LED 3000 K · PÉ METÁLICO SOB MEDIDA',
   itens=[
    ('Cabeceira ripada com prateleira e LED',
     '<b>3,90 de cabeceira</b>: 58 ripas de 4 cm com 1 cm entre elas, prateleira '
     'em três trechos e <b>fita de LED 3000 K</b> correndo por baixo.'),
    ('Painel da parede oposta',
     '<b>4,85 por 2,78 de parede</b>: painel liso de 2,27, painel ripado de 1,75 em '
     'altura cheia e uma faixa ripada de 4,85 correndo por cima de tudo. '
     '<b>132 ripas</b> só aqui.'),
    ('Gaveteiro suspenso',
     '<b>2,60 de gaveteiro</b> suspenso a 40 do chão, quatro gavetas de 64,3. '
     'Suspenso é o que faz o piso continuar por baixo e o quarto parecer maior.'),
    ('Mesas de cabeceira (2 un)',
     'Duas, de <b>75 por 45</b>: nicho aberto em cima, duas gavetas embaixo, sobre '
     '<b>pé metálico sob medida</b>.'),
   ]),

 '04 Closet': dict(
   nome='Closet', img='e22',
   lbl='CLOSET · ELEVAÇÃO 01, LADO HUMBERTO, DO EXECUTIVO',
   chamada='Um closet em U: uma parede para cada, e a penteadeira no fundo.',
   nota=('O PORTA-JOIAS DA PENTEADEIRA',
     'A bancada não é só bancada. As duas gavetas e o nicho sob a tampa de vidro são '
     '<b>compartimentados em 30 nichos</b> — três por quatro no centro, três por três em cada '
     'gaveta —, com divisória fina encaixada uma a uma. É marcenaria de bancada, não de máquina, '
     'e está no preço.'),
   mat='MDF MELAMÍNICO FOSCO 18 · 15 · 6 MM · 12 FOLHAS DE VIDRO REFLECTA BRONZE '
       'COM PERFIL METÁLICO BRONZE E PUXADOR SLIM LUNA ROMETAL · ESPELHO PRATA · '
       'PERFIL DE LED 4000 K EMBUTIDO',
   itens=[
    ('Armário lado Humberto',
     '<b>3,20 por 2,78</b>: maleiro em toda a extensão, cabide de <b>ternos</b> com '
     '1,50, dois de <b>blusas</b>, um de <b>calças</b>, quatro gavetas, três '
     'prateleiras de sapato e uma torre de quatro prateleiras à vista.'),
    ('Armário lado Jaqueline',
     '<b>3,20 por 2,78</b>: maleiro corrido, cabide alto de <b>vestidos</b> com '
     '1,85, dois de <b>blusas</b>, um de <b>calças</b>, quatro gavetas, sapateira e '
     'torre de prateleiras à vista.'),
    ('Portas de vidro do closet',
     '<b>Doze folhas de giro em vidro reflecta bronze</b>, com perfil metálico '
     'bronze e puxador slim Luna Rometal — 42 por 2,67 cada, seis de cada lado. '
     'O vidro é do vidraceiro; a dobradiça, o ajuste e a garantia são nossos.'),
    ('Penteadeira do closet',
     '<b>2,42 de parede</b>: duas torres de 60, <b>espelho prata de 1,18 por 2,01</b> '
     'com perfil de LED 4000 K embutido, e bancada de 1,22 com duas gavetas e uma '
     '<b>tampa em vidro reflecta bronze que abre para cima</b>. Dentro, '
     '<b>30 nichos de porta-joias</b>, divisória por divisória.'),
   ]),
}
