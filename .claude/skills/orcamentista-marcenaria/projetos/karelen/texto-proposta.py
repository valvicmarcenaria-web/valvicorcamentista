# -*- coding: utf-8 -*-
"""Texto comercial da proposta · Residência Henrique e Karylen.

Uma entrada por ambiente, na ordem das abas do orçamento. Os nomes dos móveis
são os mesmos do levantamento (karelen/itens.py) — se um item mudar de nome lá,
muda aqui também, senão o builder acusa.
"""

AMB = {
 '01 Apoio': dict(
  render='pg34', nome='Apoio do 2º pavimento',
  mat='MDF NOGUEIRA · MDF CAPUCCINO · PALHINHA NATURAL TRANÇADA · ILUMINAÇÃO EM FITA DE LED · TRILHO EMBUTIDO NO TETO',
  itens=[
   ('Armário de portas de correr',
    'Três folhas de passagem de 30 mm de espessura, correndo em trilho embutido no teto — '
    'como o projeto pede. O armário tem 2,40 de frente por 2,65 de altura, nove prateleiras e '
    'duas divisórias internas.'),
   ('Painel de TV e rodapé',
    'Painel contínuo de 3,83 por 2,70 forrando a parede da TV, com travessa de fixação '
    'tirada da própria chapa e rodapé no mesmo material.'),
   ('Rack suspenso com frentes em palhinha',
    'Não toca o chão. Duas gavetas com frente em palhinha natural trançada, montada por '
    'tapeceiro sobre o nosso fundo, abertas pela cava usinada na própria madeira.'),
  ],
  pede='As folhas de correr não são portas: são portas de passagem de 30 mm, montadas em duas '
       'camadas de 15 e acabadas nos dois lados, porque as duas faces ficam à vista. O trilho '
       'não aparece — ele é embutido no teto, e isso tem de ser resolvido antes do forro fechar. '
       'A palhinha é trançada natural e vem de tapeceiro; o fundo em que ela se fixa é nosso.'),

 '02 Área de serviço': dict(
  render='pg28', nome='Área de serviço e despensa',
  mat='MDF COR · PUXADOR CAVA PERFIL ROMETAL · PUXADOR SLIM · PUXADOR FIRENZE · VIDRO TEMPERADO 8 MM · ARTICULADOR AVENTOS',
  itens=[
   ('Estante aberta da despensa',
    'Quatro prateleiras de 2,12 de vão livre, cada uma com alma de aço por dentro para não '
    'ceder com o peso da despensa cheia.'),
   ('Gaveteiro da despensa',
    'Seis gavetas de 2,10 de largura, com corrediça de extração total e amortecimento, '
    'abertas pelo puxador cava em perfil Rometal.'),
   ('Coluna lateral',
    'Coluna de 2,70 de altura fechando a lateral da despensa, com duas prateleiras internas.'),
   ('Armários da elevação C',
    'Armário inferior com puxador cava em perfil Rometal e armário superior com puxador slim, '
    'mais três prateleiras internas.'),
   ('Porta de vidro da despensa',
    'Porta comprida de 2,09 em vidro temperado de 8 mm, com puxador Firenze.'),
   ('Armário de básculas da lavanderia',
    'Quatro frentes basculantes que sobem e param no ar sobre articulador AVENTOS, '
    'com puxador slim.'),
   ('Armários sob a bancada em L',
    'Dois corpos somando 3,70 de bancada, com portas de giro, prateleira interna e cabideiro '
    'em inox, abertos pelo puxador cava em perfil Rometal.'),
   ('Armários da elevação A',
    'Três corpos superiores com portas de giro em puxador slim, prateleira interna e '
    'fechamento lateral.'),
   ('Painel de fechamento da elevação A',
    'Painel de 2,55 de altura fechando o vão acima dos armários, no mesmo material das frentes.'),
   ('Armário alto e nicho da elevação E',
    'Armário superior com porta de giro em puxador slim e nicho aberto ao lado.'),
   ('Porta de vidro da área de serviço',
    'Porta comprida de 2,09 em vidro temperado de 8 mm, com puxador Firenze.'),
  ],
  pede='É o ambiente de mais peças da casa: onze conjuntos numa área de serviço e numa despensa '
       'que precisam funcionar como um armário só. O puxador cava em perfil Rometal é usinado e '
       'perfilado corrido em toda a frente inferior; o slim vai nos superiores. As duas portas '
       'compridas são de vidro temperado e saem do vidraceiro já com o furo do puxador Firenze.'),

 '03 Banho social': dict(
  render='pg19', nome='Banho social',
  mat='ESPELHO PRATA · PERFIL DE ALUMÍNIO ANODIZADO, BORDA INFINITA · MDF IMBUIA · ILUMINAÇÃO EM FITA DE LED',
  itens=[
   ('Espelheira de correr com LED',
    'Duas portas de espelho prata em perfil de alumínio anodizado, borda infinita, correndo '
    'em sistema deslizante embutido. Quatro prateleiras internas e fita de LED.'),
   ('Prateleira em Imbuia sob a bancada',
    'Prateleira de 1,50 em Imbuia, suspensa sob a bancada.'),
  ],
  pede='A borda infinita é o que define este móvel: o perfil de alumínio anodizado morre rente '
       'ao espelho, sem moldura à vista, e o sistema de correr é embutido — nada do mecanismo '
       'aparece. O espelho prata é cortado e perfilado pelo vidraceiro na medida do vão, '
       'que só se confirma depois do revestimento assentado.'),

 '04 Cozinha': dict(
  render='pg12', nome='Cozinha',
  mat='MDF NOGUEIRA · MDF CAPUCCINO · PUXADOR CAVA PERFIL ROMETAL · PUXADOR SLIM · ARTICULADOR AVENTOS · SERRALHERIA',
  itens=[
   ('Ilha com chopeira',
    'Ilha de 3,70 com sete gavetas e gavetões sobre corrediça de extração total, abertos pelo '
    'puxador cava em perfil Rometal, e o recorte e o ponto da chopeira resolvidos com o '
    'serralheiro.'),
   ('Restante da cozinha',
    'A elevação A inteira, 5,90 de extensão por 2,70 de altura: treze frentes basculantes sobre '
    'articulador AVENTOS com puxador slim nos superiores, quatro gavetas e as portas de giro '
    'dos inferiores em puxador cava perfil Rometal, com torre e prateleira em alma de aço.'),
  ],
  pede='A cozinha é entregue em duas peças de orçamento, mas é um móvel só: a ilha e a elevação '
       'A têm de fechar no mesmo prumo e no mesmo alinhamento de frente. O recorte da chopeira '
       'na ilha é feito por serralheiro, em balanço, e a Valvic responde por ele junto com a '
       'marcenaria. O puxador cava em perfil Rometal corre inteiro na linha dos inferiores — '
       'é usinagem, não peça aplicada.'),

 '05 Escritório': dict(
  render='pg37', nome='Escritório',
  mat='MDF NOGUEIRA · MDF GIANDUIA · TAUARI MACIÇO · MÃO FRANCESA INVISÍVEL · PUXADOR CAVA USINADO',
  itens=[
   ('Painel de parede',
    'Painel contínuo de 2,70 por 2,70 forrando a parede do escritório, com travessa de fixação '
    'tirada da própria chapa.'),
   ('Prateleiras com mão francesa invisível',
    'Duas prateleiras de 2,60 de vão, penduradas só pelas pontas em mão francesa invisível '
    'desenhada por nós para esta medida.'),
   ('Escrivaninha com nicho e 4 gavetas',
    'Bancada de 1,90 com nicho e quatro gavetas sobre corrediça de extração total, abertas '
    'pela cava usinada na própria frente.'),
   ('Lateral de fechamento',
    'Lateral de fechamento da bancada, no mesmo material do painel.'),
  ],
  pede='As prateleiras não têm caixa: cada uma vence 2,60 de vão presa apenas pelas pontas, e a '
       'haste metálica que as sustenta é desenhada e dimensionada para este vão. A cava das '
       'gavetas é usinada na própria frente, não é perfil aplicado.'),

 '06 Quarto de hóspedes': dict(
  render='pg20', nome='Quarto de hóspedes',
  mat='MDF GIANDUIA · MDF FREIJÓ PURO · VIDRO CANELADO · PALHINHA NATURAL TRANÇADA · SISTEMA DE CORRER',
  itens=[
   ('Painel de parede com TV',
    'Painel contínuo de 3,48 por 2,65 na parede da TV, com travessa de fixação tirada da '
    'própria chapa.'),
   ('Guarda-roupa de correr em vidro canelado',
    'Oito frentes de correr em vidro canelado sobre sistema de correr, com duas prateleiras em '
    'alma de aço, cabideiro e oito gavetas internas com corrediça de extração total.'),
   ('Painel da cabeceira em Freijó Puro',
    'Painel de 2,68 por 2,25 em Freijó Puro atrás da cama, com travessa de fixação tirada da '
    'própria chapa.'),
   ('Mesa de cabeceira suspensa',
    'Não toca o chão. Duas gavetas com frente em palhinha natural trançada, montada por '
    'tapeceiro sobre o nosso fundo.'),
  ],
  pede='O vidro canelado das oito frentes é cortado pelo vidraceiro na medida do vão e corre em '
       'sistema de correr dimensionado pelo peso do vidro, não pelo da madeira. O Freijó Puro da '
       'cabeceira é outro padrão de chapa, com prazo de compra próprio. A palhinha é trançada '
       'natural e vem de tapeceiro; o fundo é nosso.'),

 '07 Sala de estar': dict(
  render='pg17', nome='Sala de estar',
  mat='MDF CAPUCCINO · MDF NOGUEIRA · MDF IMBUIA · PAINEL RIPADO VAZADO · PIVÔ DE ALTA CARGA · PULSADOR TIP-ON',
  itens=[
   ('Painel de parede acima do rack',
    'Painel contínuo de 4,15 por 1,98 acima do rack, com travessa de fixação tirada da '
    'própria chapa.'),
   ('Rack com básculas e gavetas em ripado vazado',
    'Cinco módulos de 82, cada um com uma frente basculante e uma gaveta, todas em painel '
    'ripado vazado de 2 × 2 cm. As básculas abrem ao toque pelo pulsador TIP-ON; as gavetas, '
    'pela cava usinada na madeira.'),
   ('Porta de abrir em Capuccino',
    'Porta de giro de 2,70 de altura no vão de 1,10, no mesmo material do painel.'),
   ('Parede ripada com porta pivotante oculta',
    'A parede inteira de 3,20 por 2,70 em painel ripado, com uma porta pivotante de 1,50 por '
    '2,70 no mesmo ripado — quando fechada, ela some na parede. Puxador em barra vazada em '
    'Imbuia e pivô de alta carga.'),
  ],
  pede='É o ambiente mais trabalhoso da casa. O ripado vazado do rack é montado ripa a ripa, com '
       'nicho interno atrás de cada báscula, e tem de continuar alinhado de um módulo ao outro. '
       'A porta pivotante de 1,50 por 2,70 é a peça mais cara daqui: leva estrutura interna, '
       'acabamento nos dois lados e pivô de alta carga, e o ripado tem de atravessar a junta '
       'da porta sem quebrar o desenho.'),

 '08 Sala de jantar': dict(
  render='pg13', nome='Sala de jantar',
  mat='MDF CAPUCCINO · VIDRO REFLECTA BRONZE · ESQUADRIA DE ALUMÍNIO BORDA INFINITA · ALMA DE AÇO · ILUMINAÇÃO EM FITA DE LED',
  itens=[
   ('Cristaleira com 2 portas de vidro',
    'Duas folhas em vidro reflecta bronze em esquadria de alumínio de borda infinita, sobre '
    'dobradiça. Quatro prateleiras com reforço em aço por dentro e fita de LED em cada uma.'),
   ('Gaveteiro de 16 gavetas sob a pedra',
    'Dezesseis gavetas em 3,72 de extensão sob a bancada, todas com corrediça de extração total '
    'e amortecimento, abertas pela cava usinada corrida na frente.'),
   ('Nicho das duas adegas',
    'Nicho de 1,50 preparado para as duas adegas, com divisória central e fundo fechado.'),
  ],
  pede='A cristaleira é o móvel que mais pede precisão deste ambiente: o vidro reflecta bronze '
       'entra em esquadria de alumínio de borda infinita, sem moldura à vista, e cada prateleira '
       'leva alma de aço por dentro mais o rasgo do LED usinado na face de baixo. O nicho das '
       'adegas é dimensionado pelo equipamento, e o ponto elétrico precisa estar na parede '
       'antes da instalação.'),

 '09 Suíte 01 (menina)': dict(
  render='pg50', nome='Suíte 01',
  mat='MDF NOGUEIRA · TAUARI MACIÇO · PAINEL RIPADO · MÃO FRANCESA INVISÍVEL · CORREDIÇA DE ABERTURA POR TOQUE',
  itens=[
   ('Painel ripado da elevação A',
    'Painel ripado de 3,04 por 1,10, montado ripa a ripa sobre campo na mesma cor.'),
   ('Prateleiras com mão francesa invisível',
    'Duas prateleiras de 1,00 em Tauari, penduradas só pelas pontas em mão francesa invisível.'),
   ('Escrivaninha com 4 gavetas',
    'Bancada de 2,82 de altura fixa, com quatro gavetas sobre corrediça de abertura por toque — '
    'a gaveta abre com um empurrão, sem puxador à vista.'),
   ('Painel, porta de correr e rodapé',
    'A elevação B inteira, 4,37 por 2,70: painel contínuo, porta de correr em sistema de correr '
    'e rodapé no mesmo material.'),
   ('Prateleira Tauari da elevação B',
    'Prateleira em Tauari pendurada em mão francesa invisível.'),
   ('Painel ripado da elevação C',
    'Painel ripado de 3,04 por 1,10, no mesmo desenho da elevação A.'),
   ('Armário da planta',
    'Armário de 2,98 por 2,70 na parede do topo, com nove portas de giro, quatro prateleiras '
    'internas e fundo fechado.'),
  ],
  pede='A escrivaninha é de altura fixa — a regulagem foi descartada em projeto. As quatro '
       'gavetas abrem por toque na própria corrediça, que já traz essa função: não há pulsador '
       'na gaveta. Os dois painéis ripados das elevações A e C têm de sair com a mesma cadência '
       'de ripa, e as prateleiras em Tauari vencem o vão presas só pelas pontas.'),

 '10 Banho 01': dict(
  render='pg52', nome='Banho 01',
  mat='MDF NOGUEIRA · PUXADOR CAVA USINADO · ALMA DE AÇO',
  itens=[
   ('Torre de armário',
    'Torre de 2,70 de altura com duas portas de giro, duas prateleiras internas e abertura '
    'pela cava usinada na própria madeira.'),
   ('Gaveteiro sob a bancada',
    'Três gavetas de 1,23 sob a bancada, com corrediça de extração total e amortecimento, '
    'abertas pela cava usinada.'),
  ],
  pede='A torre vai do piso ao teto e precisa de prumo perfeito contra o revestimento, que não '
       'admite calço à vista. O gaveteiro é suspenso sob a bancada de pedra — a pedra não é do '
       'nosso escopo, mas a altura das gavetas depende dela, e por isso a medição entra depois '
       'do marmorista.'),

 '11 Suíte 02 (menino)': dict(
  render='pg57', nome='Suíte 02',
  mat='MDF AZUL PETRÓLEO · TAUARI MACIÇO · PAINEL RIPADO · SISTEMA DE CORRER · CORREDIÇA DE ABERTURA POR TOQUE',
  itens=[
   ('Painel ripado azul petróleo',
    'A elevação A inteira, 3,04 por 1,20, em painel ripado de 1 × 1 cm sobre campo na mesma cor '
    '— vinte e seis ripas montadas uma a uma.'),
   ('Painel e porta',
    'A elevação B, 4,37 por 2,60: painel contínuo, travessa de fixação e uma porta de giro '
    'de 2,60 de altura.'),
   ('Painel ripado e nichos Tauari',
    'A elevação C, 3,04 por 2,08, em painel ripado de 10 × 2 cm, com dois nichos abertos em '
    'Tauari embutidos no desenho.'),
   ('Escrivaninha com 4 gavetas',
    'Bancada de 3,04 de altura fixa, com quatro gavetas sobre corrediça de abertura por toque, '
    'sem puxador à vista.'),
   ('Guarda-roupa de 3 portas de correr',
    'Três folhas de correr de 2,68 de altura em sistema de correr, com três prateleiras em '
    'alma de aço e dois cabideiros.'),
  ],
  pede='São três painéis ripados em duas seções de ripa diferentes — 1 × 1 cm na elevação A e '
       '10 × 2 cm na elevação C — e cada um é montado ripa a ripa, com filetagem em todas as '
       'arestas. A escrivaninha é de altura fixa, com abertura por toque na própria corrediça. '
       'As três folhas de correr de 2,68 pedem sistema dimensionado pelo peso da folha.'),

 '12 Banho 02': dict(
  render='pg61', nome='Banho 02',
  mat='MDF NOGUEIRA · PUXADOR CAVA USINADO',
  itens=[
   ('Gaveteiro sob a bancada',
    'Três gavetas de 1,10 sob a bancada, com corrediça de extração total e amortecimento, '
    'abertas pela cava usinada na própria frente.'),
  ],
  pede='Móvel único do ambiente, suspenso sob a bancada de pedra. A pedra não é do nosso escopo, '
       'e a altura das gavetas depende dela: a medição entra depois do marmorista.'),

 '13 Lavabo': dict(
  render='pg27', nome='Lavabo',
  mat='MDF NOGUEIRA · ESPELHO PRATA · PUXADOR CAVA USINADO',
  itens=[
   ('Gabinete suspenso',
    'Gabinete de 1,00 suspenso sob a cuba, com duas gavetas em corrediça de extração total e '
    'abertura pela cava usinada.'),
   ('Espelho',
    'Espelho de 0,80 por 1,20 cortado e perfilado na medida do vão.'),
  ],
  pede='O gabinete não toca o chão e carrega a cuba: a fixação é em mão francesa oculta, '
       'calculada para o peso com a cuba cheia. O espelho é cortado na medida do vão depois do '
       'revestimento assentado.'),

 '14 Suíte master': dict(
  render='pg41', nome='Suíte master',
  mat='MDF NEBLINA · PAINEL RIPADO 10 × 1 CM · MDF NOGUEIRA · ILUMINAÇÃO EM FITA DE LED',
  itens=[
   ('Painel ripado da cabeceira',
    'A parede inteira da cabeceira, 4,54 por 2,17, em painel ripado de 10 × 1 cm no padrão '
    'Neblina, montado ripa a ripa.'),
   ('Mesas de cabeceira suspensas',
    'Duas mesas que nascem do painel e não tocam o chão, cada uma com uma gaveta sobre '
    'corrediça de extração total, aberta pela cava usinada.'),
   ('Painel de parede e porta embutida',
    'Painel de 3,45 por 2,55 com uma porta de 0,80 embutida no mesmo desenho — fechada, '
    'ela acompanha o painel.'),
   ('Escrivaninha em balanço',
    'Bancada de 2,97 em balanço, sem apoio no chão, fixada na estrutura do painel.'),
  ],
  pede='A cabeceira é uma parede inteira de ripado de 10 × 1 cm: a cadência da ripa não pode '
       'quebrar onde as mesas de cabeceira nascem do painel. A escrivaninha é em balanço e a '
       'porta embutida precisa ficar rente ao painel, com a folga igual nos quatro lados — '
       'duas peças que não aceitam ajuste na obra.'),

 '15 Banho da suíte master': dict(
  render='pg43', nome='Banho e closet da suíte master',
  mat='MDF NOGUEIRA · ESPELHO PRATA · PAINEL RIPADO · SISTEMA DE CORRER · ILUMINAÇÃO EM FITA DE LED',
  itens=[
   ('Roupeiro com cabideiro',
    'Roupeiro de 1,43 por 2,70 com portas de giro, prateleiras em alma de aço e cabideiro.'),
   ('Gaveteiro de 8 gavetas',
    'Oito gavetas em 1,82 de extensão, todas com corrediça de extração total e amortecimento, '
    'abertas pela cava usinada corrida na frente.'),
   ('Armário espelhado de correr com LED',
    'Duas folhas de espelho prata correndo em sistema de correr, com prateleiras internas e '
    'fita de LED.'),
   ('Armário ripado sob a bancada',
    'Armário de 1,92 sob a bancada, com frentes em painel ripado e abertura pela cava usinada.'),
   ('Espelhos das outras duas paredes',
    'Dois espelhos, de 0,88 e 1,20 por 2,00, cortados e perfilados na medida de cada parede.'),
  ],
  pede='É o ambiente de maior investimento da casa, e o motivo é o espelho: são três conjuntos '
       'espelhados, um deles de correr, todos cortados na medida do vão depois do revestimento '
       'assentado. O gaveteiro de oito gavetas tem de manter a cava corrida alinhada de ponta a '
       'ponta, e o armário ripado sob a bancada repete o desenho da ripa do quarto.'),
}
