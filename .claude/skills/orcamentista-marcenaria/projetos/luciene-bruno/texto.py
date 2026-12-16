# -*- coding: utf-8 -*-
"""O texto comercial da proposta de Luciene e Bruno — um bloco por ambiente.

`itens` bate com o nome do móvel em itens.py, na MESMA ORDEM, para o build
conferir que não sobrou nem faltou móvel entre o orçamento e a proposta.

⭐ O caderno da Rennan Reis tem 15 renders 3D. Onde há render, a foto entra
   sangrada. O DEPÓSITO é o único ambiente sem render — lá entra a elevação
   técnica da folha 03/05, com a classe .dw.
"""

AMB = {
 '02 Escritório': dict(
   nome='Escritório', img='esc1', img2='esc2',
   lbl='ESCRITÓRIO · DUAS ESTAÇÕES DE TRABALHO',
   chamada='Duas estações em L, com o armário inteiro acima da bancada.',
   nota=('POR QUE NOVE BÁSCULAS E NENHUMA PORTA DE GIRO',
     'O aéreo tem <b>80 cm de altura em duas faixas de 40</b>, e a bancada corre logo abaixo. '
     'Porta de giro nessa posição bate na cabeça de quem está sentado. A prancha resolve com '
     '<b>báscula em todas as nove frentes</b>: a porta sobe e fica aberta, livrando o corpo de '
     'quem trabalha. Cada uma leva pistão com amortecimento.'),
   mat='MDF FREIJÓ PURO · DURATEX · INTERIOR EM MDF BRANCO TX · ESTRUTURA DA MESA EM '
       'METALON COM PINTURA ELETROSTÁTICA PRETA · PUXADOR EM CAVA 45° USINADA NO PRÓPRIO MDF',
   itens=[
    ('M02 · Mesa em L e gaveteiro',
     'Tampo de <b>3 cm em MDF Freijó</b> sobre estrutura de metalon preto, em L de 2,53 por '
     '1,80 m. Vem com <b>gaveteiro móvel sobre rodízios</b>, de três gavetas, que entra e sai '
     'de baixo da bancada.'),
    ('M03 · Aéreos em L',
     'Armário suspenso de <b>3,45 m somando as duas pernas</b>, em duas faixas de 40 de altura. '
     '<b>Nove portas báscula</b> com pistão de amortecimento e <b>dois nichos abertos</b>, um '
     'deles com prateleira.'),
   ]),

 '05 Cozinha': dict(
   nome='Cozinha', img='coz1', img2='coz2',
   lbl='COZINHA · ILHA ORGÂNICA E BALCÃO DE 3 m',
   chamada='Quatro peças: o balcão de 3 m, a ilha e as duas estruturas de prateleira.',
   nota=('A ILHA É NOSSA ATÉ A PEDRA, E A PEDRA NÃO É NOSSA',
     'A bancada orgânica em quartzito tem <b>1,94 por 1,14 m</b> e é da marmoraria — está '
     'desenhada na folha 03/05, em seção própria. O que sai daqui é o <b>corpo que a sustenta</b>: '
     'balcão de 1,70 com duas portas e costa acabada, mais a <b>estrutura de prateleiras em '
     'metalon</b> que vai por baixo. A caixaria sai nivelada e no esquadro para a pedra assentar.'),
   mat='MDF FREIJÓ PURO · DURATEX · INTERIOR EM MDF BRANCO TX · ESTRUTURA DE PRATELEIRA EM '
       'METALON COM PINTURA ELETROSTÁTICA PRETA · PUXADOR EM CAVA METÁLICA DE 45°',
   itens=[
    ('M04 · Prateleiras sob a ilha',
     'Estrutura em <b>metalon preto de 1,40 m</b>, com duas prateleiras em MDF Freijó de 3 cm. '
     'Fica aberta, por baixo da bancada orgânica.'),
    ('M05 · Prateleiras sobre a bancada',
     'Duas prateleiras em MDF Freijó sobre <b>estrutura de metalon preto de 1,94 m</b>, na '
     'parede da cozinha.'),
    ('M06 · Balcão inferior de 3,00 m',
     '<b>Cinco gavetas</b>, duas portas com prateleira interna, <b>nicho para forno embutido</b> '
     'e porta de tempero estreita de 17 cm. É a peça mais trabalhada do projeto.'),
    ('M11 · Corpo da ilha',
     'Balcão de 1,70 com <b>duas portas e prateleira interna</b>. A <b>costa é acabada em '
     'Freijó</b>, porque a ilha é vista dos dois lados.'),
   ]),

 # ⭐ [Jonathan 16/12/2026] "unifique a sala com espaço gourmet". O
 #   levantamento mantém os dois ambientes separados; a PROPOSTA junta os
 #   três móveis numa folha só, porque uma folha inteira para uma prateleira
 #   de R$ 2.500 não se sustenta ao lado de um escritório de R$ 27.270.
 '06 Espaço gourmet': dict(
   nome='Sala e espaço gourmet', img='gou1', img2='gou2',
   lbl='ESPAÇO GOURMET · SOB O PERGOLADO',
   chamada='Os dois balcões do pátio e a prateleira da sala.',
   nota=('O RIPADO É UMA PEÇA DE FACHADA, NÃO DE ARMÁRIO',
     'A porta ripada do M07 fica <b>virada para o pátio</b>, sob o pergolado: é a primeira coisa '
     'que se vê ao descer a escada. Ripa a ripa, ela leva <b>filetagem em todos os lados</b> e '
     '<b>dois perfis de metalon por dentro, contra empeno</b> — a folha ripada é a que mais '
     'trabalha com a variação de umidade de uma área semiaberta.'),
   nota2=('O QUE A SALA TEM DE MARCENARIA — E O QUE NÃO TEM',
     'A folha de marcenaria traz <b>uma prateleira</b> na sala. As cremalheiras com prateleiras '
     'em Freijó, que aparecem nos renders, estão na <b>lista de especificação</b> da folha 01/05, '
     'junto com as cadeiras e o cooktop — não no quadro de marcenaria. Elas podem entrar: há um '
     '<b>opcional orçado</b> na folha de investimento.'),
   mat='MDF FREIJÓ PURO · DURATEX · INTERIOR EM MDF BRANCO TX · PORTA RIPADA COM PERFIL DE '
       'METALON INTERNO · PUXADOR EM CAVA METÁLICA DE 45° · PRATELEIRA DE 3 cm COM SUPORTE OCULTO',
   itens=[
    ('M07 · Balcão ripado',
     'Balcão de 95 cm com <b>uma porta ripada</b> e uma porta lisa com prateleira interna. '
     'Recebe a bancada de granito por cima.'),
    ('M08 · Balcão da churrasqueira',
     'Balcão de 1,27 m com <b>três portas</b>, ao lado da churrasqueira. A churrasqueira '
     'pré-moldada e o revestimento dela são de outro fornecedor.'),
    ('M09 · Prateleira da sala',
     'Prateleira de <b>87 cm por 26 de profundidade</b>, 3 cm de espessura, na sala. '
     'Mesmo MDF e mesmo suporte oculto das demais.'),
   ]),

 '01 Depósito': dict(
   nome='Depósito', img='dep1', img2='dep1', dw=True,
   lbl='DEPÓSITO · ELEVAÇÃO C DA FOLHA 03/05',
   chamada='Quinze metros de prateleira, em três níveis, nas duas paredes.',
   nota=('PRATELEIRA FLUTUANTE DE 3,44 m NÃO SE APOIA SOZINHA',
     'O desenho mostra a prateleira <b>sem montante nenhum</b> — ela nasce da parede e atravessa. '
     'Para isso ela precisa de <b>suporte oculto de 40 em 40 cm</b> e de <b>3 cm de espessura</b>, '
     'que é o que a prancha pede. São quarenta pontos de apoio no conjunto. É a razão de um '
     'depósito custar o que custa aqui.'),
   mat='MDF FREIJÓ PURO · DURATEX · PRATELEIRA DE 3 cm · SUPORTE OCULTO DE 40 EM 40 cm',
   itens=[
    ('M01 · Prateleiras em três níveis',
     'Duas paredes: <b>3,44 m e 1,83 m</b>, com <b>três níveis cada</b> e vãos de 67 cm. '
     'Profundidade de 40 cm.'),
   ]),

 '03 Lavabo': dict(
   nome='Lavabo', img='lav1', img2='lav1',
   lbl='LAVABO · 1,79 m²',
   chamada='A prateleira sob a bancada e a única porta de passagem que é nossa.',
   nota=('CINCO PORTAS DESTA OBRA SÃO DE ALUMÍNIO. ESTA NÃO.',
     'O quadro de esquadrias traz seis portas de passagem, e <b>cinco são de alumínio com vidro '
     'temperado</b> — esquadria, não marcenaria. A sexta é a do lavabo: <b>porta de correr em '
     'MDF Ultra Freijó Puro, 35 mm</b>, 70 por 207. Ela vem no nosso contrato, com sistema '
     'deslizante amortecido e desempenador contra empeno.'),
   mat='MDF ULTRA FREIJÓ PURO · DURATEX · 35 mm · SISTEMA DESLIZANTE COM AMORTECIMENTO · '
       'DESEMPENADOR DE PORTA',
   itens=[
    ('M10 · Prateleira sob a bancada',
     'Prateleira de <b>1,32 m por 40 de profundidade</b>, 3 cm de espessura, sob a bancada de '
     'granito.'),
    ('P2 · Porta de correr em MDF',
     'Folha de <b>70 por 207, com 35 mm</b>, em MDF Ultra — a linha resistente à umidade. Corre '
     'embutida, com amortecimento no fim do curso.'),
   ]),

}
