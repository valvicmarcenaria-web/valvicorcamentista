# -*- coding: utf-8 -*-
"""O texto comercial da proposta do [656] Apartamento Ceará — um bloco por
ambiente.

`chave` bate com o nome do móvel em itens.py, para o build conferir que não
sobrou nem faltou móvel entre o orçamento e a proposta.

⭐ Ao contrário do executivo da Jaqueline, estas 22 pranchas TÊM RENDER 3D em
   quase todos os ambientes. Onde há render, a foto entra sangrada; onde não
   há — o closet —, entra a elevação com a classe .dw.
"""

AMB = {
 '01 Cozinha': dict(
   nome='Cozinha', img='coz1', img2='coz3',
   lbl='COZINHA · 19,40 m² · PÉ-DIREITO 2,77',
   chamada='Marcenaria em dois lados. É o maior ambiente da casa.',
   nota=('POR QUE A TORRE SOBE OS 2,77 INTEIROS',
     'A torre de forno e microondas vai <b>do chão ao teto</b> — não sobra a faixa de pó em '
     'cima do armário, e o rodateto com grelha deixa o ar quente do forno sair por cima, não '
     'pela frente. O <b>fundo falso</b> atrás dos nichos existe só para isso.'),
   mat='MDF DURATEX AZUL PROFUNDO · LINHA ESSENCIAL · BANCO EM NOGUEIRA CAIENA · '
       'PUXADOR ZEN BEETLE BASE GRANADA COR CHAMPAGNE · VIDRO CANELADO COM '
       'PERFIL DE ALUMÍNIO CROMADO',
   itens=[
    ('Item 16 · Armário inferior sob bancada',
     'Em dois trechos, sobre sóculo. <b>Quatro gavetões e quatro gavetas</b>, mais '
     'quatro portas de abrir com prateleira interna.'),
    ('Item 17 · Armário superior sobre bancada',
     'Suspenso, com seis portas de abrir e <b>dois nichos abertos</b> para quebrar a '
     'linha fechada.'),
    ('Item 13 · Torre de forno e microondas',
     '<b>Do chão ao teto</b>: nicho de forno, nicho de microondas, dois gavetões e '
     '<b>rodateto com grelha</b> de saída de ar.'),
    ('Item 12 · Armário com nicho central',
     'Portas de <b>borda larga com miolo em vidro canelado</b>. O nicho central '
     'recebe a pedra.'),
    ('Item 15 · Cristaleira',
     'Quatro prateleiras e <b>portas em vidro canelado com perfil de alumínio '
     'cromado</b>.'),
    ('Item 14 · Estante de nichos do canto alemão',
     '<b>Nichos abertos em quatro níveis</b> — a parede rasa que acompanha a mesa.'),
    ('Item 18 · Armário da geladeira',
     '<b>Duas portas superiores almofadadas</b> e painel lateral acabado à vista.'),
    ('Item 19 · Banco do canto alemão',
     'Base em <b>Nogueira Caiena</b>, em L. O estofamento é do tapeceiro; a caixaria '
     'é nossa.'),
    ('P1 · Porta de correr em marcenaria',
     'Folha em <b>correr embutido</b>, para fechar a cozinha sem porta de giro '
     'roubando circulação.'),
   ]),

 '02 Área de serviço': dict(
   nome='Área de serviço', img='ser1', img2='ser2',
   lbl='ÁREA DE SERVIÇO · 8,28 m² · PÉ-DIREITO 2,76',
   chamada='Tudo o que a casa esconde cabe aqui — e precisa abrir fácil.',
   nota=('O ARMÁRIO QUE FAZ O SERVIÇO DESAPARECER',
     'O item 09 tem <b>duas alturas</b>: 1,47 de cabideiro em cima, para a roupa que sai da '
     'máquina e não pode dobrar, e <b>dois gavetões de 71</b> embaixo. É o móvel que decide '
     'se a lavanderia fica arrumada ou vira depósito.'),
   mat='MDF DURATEX GIANDUIA NATURAL · LINHA VELLUTO',
   itens=[
    ('Item 08 · Armário sob a bancada',
     'Nichos abertos para <b>máquina de lavar e tanque</b>, duas portas e prateleira '
     'interna.'),
    ('Item 09 · Armário com cabideiro e gavetões',
     'Quatro portas sobre <b>cabideiro alto</b> e dois gavetões inferiores.'),
    ('Item 10 · Prateleiras',
     'Quatro prateleiras em Gianduia, com <b>mão-francesa no mesmo MDF</b>.'),
   ]),

 '04 Banho master': dict(
   nome='Banho master', img='bmst',
   lbl='BANHO MASTER · 8,63 m² · PÉ-DIREITO 2,40',
   chamada='Dois móveis e um espelho que também é armário.',
   nota=('O PUXADOR DE TRESPASSE',
     'A espelheira não tem puxador aparente: o <b>perfil de alumínio slim bronze</b> da borda '
     'é a pega. Por isso o espelho precisa vir pronto do vidraceiro, com o perfil já montado '
     '— e por isso ele entra na proposta como item comprado, não como chapa cortada aqui.'),
   mat='MDF BERNECK NUDE · ESPELHO PRATA COM PERFIL DE ALUMÍNIO SLIM BRONZE · '
       'PUXADOR DE TRESPASSE',
   itens=[
    ('Item 01 · Armário sob a bancada',
     'Sobre sóculo, com duas portas e <b>duas gavetas</b>. A bancada é de pedra e vem '
     'da marmoraria.'),
    ('Item 02 · Espelheira',
     '<b>Três portas em espelho prata</b> e prateleiras internas. Perfil slim bronze '
     'nas quatro bordas.'),
   ]),

 '05 Closet suíte': dict(
   nome='Closet da suíte', img='clo1', img2='clo2', dw=True,
   lbl='CLOSET DA SUÍTE · ELEVAÇÕES 01 E 03 DO EXECUTIVO',
   chamada='Duas paredes inteiras, e nada escondido.',
   nota=('O ÚNICO AMBIENTE EM QUE A PRANCHA MANDA NA FERRAGEM',
     'Em todo o resto do projeto a ferragem é escolha nossa. Aqui não: a prancha <b>crava '
     'corrediça oculta Blum</b> e puxador embutido Zen Smart. Num closet aberto a gaveta é '
     'fachada — ela aparece aberta o tempo todo, e corrediça à vista estraga o móvel.'),
   mat='MDF BERNECK NUDE · CORREDIÇA OCULTA BLUM COM AMORTECIMENTO · PUXADOR '
       'EMBUTIDO ZEN SMART · ESPELHO PRATA COM PERFIL DE ALUMÍNIO SLIM',
   itens=[
    ('Item 05 · Closet ELA',
     'A parede inteira em quatro módulos, com <b>maleiro em todos</b>, gavetas, '
     'sapateiras e cabideiros.'),
    ('Item 06 · Closet ELE',
     'A parede oposta, espelhada: quatro módulos, maleiro, gavetas, sapateiras e '
     'cabideiros.'),
    ('Item 07 · Módulo central com portas de espelho',
     'O módulo do fundo, com <b>portas de giro em espelho prata</b> e perfil de '
     'alumínio slim — o espelho de corpo inteiro do closet.'),
   ]),

 '06 Suíte master': dict(
   nome='Suíte master', img='sui4', img2='sui1',
   lbl='SUÍTE MASTER · 17,79 m² · PÉ-DIREITO 2,62',
   chamada='Um móvel só — e ele divide o quarto.',
   nota=('UMA DIVISÓRIA QUE DEIXA A LUZ PASSAR',
     'A estante ripada não é parede: é <b>uma peça que separa sem fechar</b>. As ripas de '
     '4 cm deixam a luz atravessar, e as <b>prateleiras de vidro de 1 cm</b> somem na '
     'vertical. Fechar esse vão com alvenaria custaria menos e entregaria outra coisa.'),
   mat='MDF DURATEX NOGUEIRA CAIENA · RIPADO DE 4 CM · PRATELEIRAS EM VIDRO '
       'TEMPERADO DE 10 MM LAPIDADO',
   itens=[
    ('EST4 · Estante divisória ripada',
     'Ripada em Nogueira Caiena, com <b>prateleiras de vidro temperado</b>. Vista dos '
     'dois lados — e acabada nos dois.'),
   ]),

 '07 Escritório': dict(
   nome='Escritório e hóspedes', img='esc1', img2='esc2',
   lbl='ESCRITÓRIO / HÓSPEDES · 19,66 m² · PÉ-DIREITO 2,60',
   chamada='Uma parede inteira, em dois acabamentos.',
   nota=('O ARMÁRIO DA ELEVAÇÃO 02 JÁ EXISTE',
     'Neste ambiente <b>não refazemos o armário</b>: trocamos as <b>24 folhas</b> e as '
     'dobradiças, mantendo o corpo, as prateleiras e os maleiros. O que muda é tudo o que '
     'se vê. Entre elas vai a <b>porta do banheiro integrada</b>, alinhada com as vizinhas '
     'para a parede ler como um painel só.'),
   mat='MDF HIBISCO LINHA ESSENCIAL + CARVALHO BRUN LINHA THERA · PUXADOR ZEN '
       'SORENTO GRANADO NÍQUEL ESCOVADO · PUXADOR CAVA USINADO NA FRENTE DA GAVETA',
   itens=[
    ('Item 20 · Painéis com nichos',
     '<b>Duas colunas de nichos abertos</b> e o painel central emoldurado, em dois '
     'MDFs que conversam.'),
    ('Item 21 · Painel da escrivaninha',
     'Painel em faixas horizontais, com <b>tampo de escrivaninha</b> e quatro gavetas '
     'de cava usinada.'),
    ('Item 22 · Troca de portas do armário',
     '<b>Folhas novas em duas alturas</b>, mais a <b>porta de banheiro integrada</b>. '
     'Corpo existente mantido, dobradiças novas em todas.'),
   ]),

 '08 Banho semi suíte': dict(
   nome='Banho semi suíte', img='bsem',
   lbl='BANHO SEMI SUÍTE · 3,81 m² · PÉ-DIREITO 2,36',
   chamada='Pouco espaço — e dois móveis que precisam caber.',
   nota=('MARCENARIA EM BANHEIRO PEQUENO',
     'Em 3,81 m² cada centímetro conta: a marcenaria tem <b>1,18 numa parede e 59 na '
     'outra</b>, encaixada sob bancada de pedra. A espelheira leva <b>passagem elétrica '
     'prevista</b> para as luminárias, o que precisa ser combinado com o eletricista antes '
     'de fechar a parede.'),
   mat='MDF WENGUE VALENCIA BERNECK · ESPELHO PRATA COM PERFIL DE ALUMÍNIO BRONZE · '
       'PUXADOR DE TRESPASSE',
   itens=[
    ('Item 03 · Armário sob a bancada',
     'Em duas paredes, com três portas e duas prateleiras internas.'),
    ('Item 04 · Espelheira',
     '<b>Duas portas em espelho prata</b> com perfil bronze.'),
   ]),

 '09 Quarto Gabriel': dict(
   nome='Quarto do Gabriel', img='gab1', img2='gab3',
   lbl='QUARTO DO GABRIEL · 11,46 m² · PÉ-DIREITO 2,60',
   chamada='Um armário em L e a escrivaninha que vira banco.',
   nota=('O MÓVEL QUE CRESCE COM ELE',
     'A composição 25 não é uma escrivaninha: é <b>banco, mesa e painel de janela na mesma '
     'peça</b>, com rasgo de LED linear no painel superior. O banco de 60 fica em '
     '<b>suporte metálico na parede</b> — sem pé no chão, o quarto varre inteiro.'),
   mat='MDF DURATEX OFF WHITE SUAVE + NOCE AMÊNDOA · PUXADOR ZEN COIN KIDS COR '
       'MENTA · PERFIL DE LED LINEAR EMBUTIDO · DOBRADIÇA COM AMORTECEDOR',
   itens=[
    ('Item 24 · Armário em L',
     'Em <b>L</b>, com seis nichos abertos, duas portas altas e <b>doze gavetas</b> '
     'ao todo.'),
    ('Item 25 · Escrivaninha, banco e painel da janela',
     '<b>Banco com nicho, bancada em quatro módulos e painel de janela</b> na mesma '
     'peça, com rasgo de LED.'),
   ]),

 '10 Quarto Gustavo': dict(
   nome='Quarto do Gustavo', img='gus1', img2='gus2',
   lbl='QUARTO DO GUSTAVO · 11,38 m² · PÉ-DIREITO 2,62',
   chamada='Duas cores de MDF dentro da mesma peça.',
   nota=('DOIS ACABAMENTOS NUM MÓVEL SÓ',
     'A estrutura, as prateleiras e as portas vão em <b>Noce Amêndoa</b>; o fundo dos nichos '
     'e o miolo do nicho central, em <b>Ocre Solar</b>. Isso dobra a preparação — dois planos '
     'de corte, duas fitas — e é exatamente o que faz a estante ter profundidade em vez de '
     'virar um bloco de madeira.'),
   mat='MDF DURATEX NOCE AMÊNDOA + OCRE SOLAR + OFF WHITE SUAVE · PUXADOR ZEN '
       'COIN KIDS COR GIALLO · PUXADOR CAVA USINADO · DOBRADIÇA COM AMORTECEDOR',
   itens=[
    ('Item 26 · Composição em U com nicho central',
     'Em <b>U</b>: armários superiores, nichos abertos, bancada e o nicho central '
     'revestido em Ocre Solar.'),
    ('Item 27 · Armário de portas e gavetas',
     '<b>Quatro portas altas e oito gavetas inferiores</b>, em Off White Suave.'),
   ]),

 '11 Estar íntimo': dict(
   nome='Estar íntimo', img='est2', img2='est3',
   lbl='ESTAR ÍNTIMO · 16,62 m² · PÉ-DIREITO 2,63',
   chamada='Estante em duas paredes, com portas de palha.',
   nota=('A TELA DE PALHA NÃO É DETALHE',
     'As <b>oito portas inferiores</b> levam moldura usinada com <b>tela tipo palha</b> '
     'aplicada no miolo. É o que muda a estante de armário para móvel. Também é o item que '
     'pede fornecedor próprio: palha não é chapa, e a mão de obra de emoldurar e esticar '
     'não é a de montar porta lisa.'),
   mat='MDF BERNECK NUDE VEL · FUNDO DOS NICHOS EM NOGUEIRA CAIENA · TELA TIPO '
       'PALHA · MONTANTE ESTRUTURAL DE 10 CM · FIXAÇÕES OCULTAS',
   itens=[
    ('Item 28 · Estante com portas de palha',
     'Três módulos com <b>seis níveis de prateleira</b> e <b>seis portas de palha</b> '
     'na base, sobre rodapé recuado.'),
    ('Item 29 · Estante com vão de TV',
     '<b>Vão central para a TV</b>, com reforço estrutural no fundo para pendurar o '
     'aparelho. Duas portas de palha.'),
   ]),

 '12 Sala estar/jantar': dict(
   nome='Sala estar e jantar', img='porta', img2='porta', dw=True,
   lbl='A PASSAGEM ENTRE O JANTAR E O ESTAR DA TV · ELEVAÇÃO DO EXECUTIVO',
   chamada='Uma passagem só — e é ela que separa os dois ambientes.',
   nota=('A FOLHA E O PAINEL VÃO SEPARADOS',
     'A estante e a complementação da marcenaria existente <b>saíram do escopo por decisão '
     'sua</b>. O que fica é a peça que resolve a transição entre a sala de jantar e o estar '
     'da TV — e ela vem com <b>a folha e o painel orçados em separado</b>, porque são coisas '
     'diferentes: a folha é esquadria, com trilho, puxador e regulagem; o painel é marcenaria '
     'de parede. Dá para fazer uma sem a outra.'),
   mat='MDF A DEFINIR, COMPATÍVEL COM A MARCENARIA EXISTENTE · CORRER EMBUTIDO',
   itens=[
    ('Porta de correr · estar íntimo × sala de jantar',
     '<b>Folha em correr embutido</b> com testeira de trilho, puxador e regulagem. É a peça '
     'que abre e fecha a passagem.'),
    ('Painel da porta · estar íntimo × sala de jantar',
     '<b>Painel lateral fixo e bandeira superior</b>, do chão ao teto. É o que faz a '
     'passagem virar um vão desenhado em vez de um buraco na parede.'),
   ]),

 '13 Circulação': dict(
   nome='Circulação', img='cir1', img2='cir2',
   lbl='CIRCULAÇÃO · 6,36 m² · OS DOIS ARMÁRIOS EXISTENTES',
   chamada='Os armários ficam. As portas, não.',
   nota=('TROCAR A PORTA MUDA O CORREDOR INTEIRO',
     'Os dois armários do corredor <b>continuam onde estão</b>, com as prateleiras e as '
     'ferragens internas. Trocamos <b>nove folhas e as dobradiças</b> — e com elas muda '
     'tudo o que se vê ao atravessar a casa. É a intervenção de melhor relação entre '
     'resultado e investimento do projeto.'),
   mat='MDF SIMILAR AO ARMÁRIO EXISTENTE, A CONFIRMAR · DOBRADIÇA NOVA · '
       'PUXADOR A DEFINIR',
   itens=[
    ('Item 32 · Novas portas do armário maior',
     '<b>Folhas de giro novas</b> no armário maior, com dobradiça e puxador.'),
    ('Item 33 · Novas portas do segundo armário',
     '<b>Folhas novas</b> no segundo armário. <i>O sistema — de correr ou de abrir — '
     'está em confirmação com a arquiteta.</i>'),
   ]),
}
