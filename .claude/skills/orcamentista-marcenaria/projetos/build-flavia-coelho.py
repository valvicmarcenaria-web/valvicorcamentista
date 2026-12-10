# -*- coding: utf-8 -*-
"""CONSULTÓRIO FLÁVIA COELHO — caderno de proposta, linhas Häfele e Blum  [10/12/2026]

⭐ [Jonathan, 10/12/2026] "pode subir a MC dos itens 16, 17 para 45% e reduzir os demais para 30%" → "suba mais 5%
  nos itens 16 e 17 · pode montar a proposta". Mesa e aparador a 50%; maca, gaveteiro e gabinete a 30%.
Mesmo caderno da Jória e Leandro (estilo do Michell): capa, abertura, empresa, doze etapas, o consultório com as
imagens do projeto e sem preço, a escolha, a ferragem, a garantia, o investimento nas duas linhas, condições e
encerramento. Valores: `consultorio-flavia-coelho/precos.py`, por móvel, nas duas linhas, em real cheio.
Prazo e pagamento: a escada da casa (proposta-comercial.md): 30% na assinatura, 20% aos 30, 20% aos 60 e 30% aos
90 dias, por transferência; entrega em 60 dias úteis.
⛔ Sem metragem e sem contagem nas descrições · nenhum número digitado · nada em inglês.
"""
import pathlib, subprocess, os, sys, base64, html, re, io, contextlib

P = pathlib.Path(__file__).resolve().parent
R = P / 'consultorio-flavia-coelho'
sys.path.insert(0, str(R)); sys.path.insert(0, str(P))
with contextlib.redirect_stdout(io.StringIO()):
    import precos as PR
CSS = (P / 'css-apresentacao.css').read_text(encoding='utf-8')
src = (P / 'build-gustavo-caderno.py').read_text(encoding='utf-8')
src_ellen = (P / 'build-ellen-corradi.py').read_text(encoding='utf-8')

CLIENTE = 'Flávia Coelho'
ARQ = 'Rubia Nascimento'
OBRA = 'Consultório de geriatria · Belo Horizonte'
DATA = 'Dezembro de 2026'
PRAZO, VALIDADE = '60 dias úteis', '7 dias corridos'
LIN = ('Häfele', 'Blum')
GAR = PR.GARANTIA
CHAMADA = {'Häfele': 'Ferragem Häfele', 'Blum': 'Ferragem Blum'}
PARC = [('Na assinatura do contrato', 0.30), ('Aos 30 dias', 0.20), ('Aos 60 dias', 0.20), ('Aos 90 dias', 0.30)]
assert abs(sum(p for _, p in PARC) - 1) < 1e-9

br = lambda v: 'R$ ' + f'{v:,.2f}'.replace(',', '@').replace('.', ',').replace('@', '.')
brs = lambda v: f'{v:,.0f}'.replace(',', '.')
E = lambda t: html.escape(str(t))
def b64(p): return 'data:image/jpeg;base64,' + base64.b64encode(p.read_bytes()).decode()
IMG = {p.stem: b64(p) for p in (R / 'img').glob('*.jpg')}
IMG['fer-corredica-oculta'] = b64(P / 'img-ellen-corradi' / 'fer-corredica-oculta.jpg')

# ── os valores: preço de cada item nas duas linhas, somado nos grupos pedidos ──
ITEM = {}
for l in LIN:
    PR.usar(l)
    for a, d in PR.ambientes().items():
        for i, v in d['itens']:
            ITEM.setdefault(v['n'], {})[l] = v['preco']
assert sorted(ITEM) == list(range(1, 6))

# (ambiente, rótulo da linha da tabela, itens do levantamento) — a numeração da legenda da arquiteta é 16 a 20
G = lambda *n: list(n)
GRUPOS = [
 ('Consultório', 'Mesa de atendimento em carvalho', G(1)),
 ('Consultório', 'Aparador em carvalho com pés dourados', G(2)),
 ('Consultório', 'Maca clínica com estofado e cabeceira articulada', G(3)),
 ('Consultório', 'Gaveteiro volante', G(4)),
 ('Consultório', 'Gabinete volante com tranca', G(5)),
]
_todos = sorted(n for *_x, ns in GRUPOS for n in ns)
assert _todos == list(range(1, 6)), '⛔ item fora dos grupos ou repetido'
VAL = {l: [round(sum(ITEM[n][l] for n in ns)) for *_x, ns in GRUPOS] for l in LIN}
TOT = {l: sum(VAL[l]) for l in LIN}
for l in LIN:
    assert abs(TOT[l] - sum(ITEM[n][l] for n in ITEM)) <= len(GRUPOS), (l, TOT[l])
assert TOT['Häfele'] < TOT['Blum']
AMBS = list(dict.fromkeys(g[0] for g in GRUPOS))
SUB = {l: {a: sum(v for g, v in zip(GRUPOS, VAL[l]) if g[0] == a) for a in AMBS} for l in LIN}
S, N = [], [0]
def folha(corpo, dark=False, rodape=True, foot_r=False, cls=''):
    N[0] += 1
    f = (f'<div class="foot{" r" if foot_r else ""}"><span>Valvic&nbsp;·&nbsp;{E(CLIENTE)}</span>'
         f'<span>{N[0]:02d}</span></div>') if rodape else ''
    S.append(f'<div class="slide{" dark" if dark else ""}{" " + cls if cls else ""}">{corpo}{f}</div>')

def mv(itens):
    return ''.join(f'''<div class="mv"><span class="b"></span><span>
      <span class="t">{E(t)}</span> <span class="d">{d}</span></span></div>''' for t, d in itens)

# ── 01 · capa ───────────────────────────────────────────────────────────
folha(f'''<div class="cv">
 <div class="cv-l" style="padding-bottom:22mm">
  <div class="cv-brand">Valvic Marcenaria</div>
  <div class="cv-nome">Flávia<br>Coelho</div>
  <div class="cv-s">A marcenaria do consultório,<br>da mesa à maca.</div>
  <div class="cv-meta">
   <div><div class="k">Projeto</div><div class="v">{E(ARQ)}</div></div>
   <div><div class="k">Obra</div><div class="v">{E(OBRA)}</div></div>
   <div><div class="k">Linhas</div><div class="v">Häfele · Blum</div></div>
   <div><div class="k">Data</div><div class="v">{E(DATA)}</div></div>
  </div>
 </div>
 <div class="cv-r"><img src="{IMG['mesa']}" alt="" style="object-position:50% 50%"></div>
</div>
<div class="foot" style="right:auto;width:92mm;border-top-color:rgba(255,255,255,.13)">
 <span>Proposta de marcenaria</span><span>Valvic · Vargas Decor</span></div>''', dark=True, rodape=False)

# ── 02 · abertura ───────────────────────────────────────────────────────
folha(f'''<div class="ambw">
 <div class="band duo3" style="height:96mm"><img src="{IMG['mesa']}" alt="">
   <img src="{IMG['atendimento']}" alt=""><img src="{IMG['maca']}" alt="">
   <div class="tag">O consultório</div></div>
 <div class="low" style="grid-template-columns:1fr;padding:11mm 18mm 12mm">
  <div><div class="eyebrow">O que este consultório pede</div><div class="rule"></div>
   <h1 class="h1" style="margin:0 0 5mm">Um consultório que acolhe. Uma só mão, do corte à montagem.</h1>
   <p class="lead" style="max-width:none;font-size:10.4pt">No projeto de <b>{E(ARQ)}</b>: o Carvalho Hanover
    na mesa de atendimento e no aparador de pontas arredondadas sobre pés dourados, e o Verde Jade na maca
    clínica e nos volantes que correm por baixo dela. A maca leva estofado caramelo de padrão hospitalar,
    cabeceira que se inclina a pistão e rodízios com trava. <b>Uma só empresa responde por tudo o que está
    nestas folhas</b>, da medição à instalação. <em>Um contrato, uma data, um nome para chamar.</em></p></div>
 </div></div>''')

# ── 03 · a empresa e a infraestrutura ───────────────────────────────────
PIL = [
 ('01', 'O projeto pede mais que marcenaria.',
  'O estofado clínico da maca, o pistão da cabeceira, os rodízios com trava e os pés metálicos dourados. '
  'Tudo isso entra no nosso escopo, no mesmo contrato e na mesma data. <b>Você não contrata mais '
  'ninguém</b> para a marcenaria e para o que faz parte dela. O que fica fora vem nomeado.'),
 ('02', 'A peça sai daqui conferida.',
  'Detalhamento, programação, usinagem, montagem e conferência acontecem dentro da nossa '
  'fábrica. Cada módulo é montado aqui antes de ser embalado: porta regulada, gaveta corrida, '
  'cabeceira da maca testada. A conferência é <b>etapa do processo</b>, não boa vontade no fim.'),
 ('03', 'Uma arquiteta responsável pelo projeto.',
  'Do orçamento aprovado à entrega, o projeto tem uma arquiteta nossa como responsável. É ela '
  'quem lê o executivo prancha por prancha, está na medição e segue as peças pela fábrica. Ela '
  f'conversa com a {E(ARQ)} na mesma linguagem técnica. <b>Você explica o projeto '
  'uma vez, a uma pessoa.</b>'),
 ('04', 'O executivo de marcenaria é nosso.',
  'Antes de cortar, a Valvic desenha. O projeto de interiores diz o que o ambiente precisa ser; '
  'o nosso executivo diz como cada móvel se constrói — estrutura, ferragem, sentido de abertura, '
  'folga das portas. É nele que a divergência aparece <em>no papel, antes de virar '
  'retrabalho</em>.'),
]
pil = '\n'.join(f'''<div class="c"><div class="n">{n}</div><div class="t">{E(t)}</div>
  <div class="d">{d}</div></div>''' for n, t, d in PIL)
folha(f'''<div class="pad">
 <div class="eyebrow">A empresa e a infraestrutura</div><div class="rule"></div>
 <h1 class="h1" style="margin:0 0 4mm">A Valvic articula todas as soluções do projeto.</h1>
 <p class="lead" style="max-width:215mm">Um projeto raramente se perde na marcenaria. Ele se
  perde na costura entre os ofícios, quando cada um chega com contrato, prazo e medida
  próprios. Aqui não há essa costura para fazer: tudo o que esta proposta reúne entra no mesmo
  escopo, no mesmo contrato e na mesma data.</p>
 <div class="fr" style="margin-top:6mm;flex:1;min-height:0">{pil}</div>
 <div class="box" style="margin-top:5mm"><p style="font-size:9.4pt;color:var(--ink)">
   Na próxima folha, o caminho que o projeto percorre — etapa por etapa, até o dia em que o
   consultório está atendendo.</p></div>
</div>''')

# ── 04 · as doze etapas (as mesmas do caderno de referência) ────────────
BLOCOS = eval(re.search(r'^BLOCOS = (\[.*?\n\])', src, re.S | re.M).group(1))
assert sum(len(b[2]) for b in BLOCOS) == 12
_n = [0]
def etapa(k, t, l, e):
    _n[0] += 1
    return f'''<div class="pe"><div class="pe-n">{_n[0]:02d}</div><div class="pe-k">{E(k)}</div>
      <div class="pe-t">{E(t)}</div><div class="pe-l">{E(l)}</div><div class="pe-e">{E(e)}</div></div>'''
cols = '\n'.join(f'''<div class="pb"><div class="pb-h">{E(nm)}</div><div class="pb-s">{E(sub)}</div>
  {''.join(etapa(*e) for e in ets)}</div>''' for nm, sub, ets in BLOCOS)
folha(f'''<div class="pad" style="padding:13mm 15mm 20mm">
 <div class="eyebrow">O caminho do seu projeto</div><div class="rule"></div>
 <div style="display:flex;align-items:baseline;gap:9mm;margin-bottom:5mm">
  <h1 class="h1" style="margin:0">Doze etapas,<br>um só responsável</h1>
  <p class="lead" style="margin:0;max-width:112mm">Da sua decisão até o consultório pronto são doze
    etapas — e nenhuma delas muda de dono.</p></div>
 <div class="rail"></div><div class="proc">{cols}</div>
</div>''')

# ── as folhas de ambiente, SEM preço, dois por folha ────────────────────
AMB = [
 ('A mesa e o aparador.', 'mesa', 'Atendimento',
  'MDF Carvalho Hanover, Duratex · pés metálicos dourados · interior Branco TX',
  [('Mesa de atendimento', 'Tampo grosso de cantos arredondados sobre dois pés-painel, tudo em carvalho, com o desenho limpo que deixa as cadeiras entrarem dos dois lados.'),
   ('Aparador', 'Em carvalho, com portas de giro de puxador passante, prateleira interna, as pontas arredondadas e os pés metálicos dourados.')]),
 ('A maca e os volantes.', 'maca', 'Exame',
  'MDF Verde Jade, Arauco · estofado sintético de padrão hospitalar, caramelo · rodízios com trava',
  [('Maca clínica', 'Estrutura em Verde Jade com o leito estofado, impermeável e lavável, e a cabeceira que se inclina e trava a pistão. Suporte para o rolo de papel e rodízios com trava.'),
   ('Gaveteiro e gabinete', 'Volantes em Verde Jade que se guardam sob a maca: um de gavetas e outro com gavetão de tranca, ambos com puxador cava e rodízios de silicone com trava.')]),
]
_a0 = N[0] + 1
def metade(titulo, img, tag, acab, itens):
    return f'''<div class="dp">
     <div class="dp-img"><img src="{IMG[img]}" alt=""><div class="tag">{E(tag)}</div></div>
     <div class="dp-txt"><div class="eyebrow">Ambiente</div><div class="rule"></div>
      <h2 class="h2">{E(titulo)}</h2>{mv(itens)}
      <div class="amb-nota" style="background:none;border-left-color:var(--line)">
        <div class="t">Acabamentos</div><p>{E(acab)}</p></div></div></div>'''
for k in range(0, len(AMB), 2):
    folha(f'<div class="duplo">{"".join(metade(*a) for a in AMB[k:k + 2])}</div>')
N_AMB = (_a0, N[0])

# ── a escolha: duas linhas, a diferença está na ferragem ────────────────
DIF = [
 ('Dobradiça', 'Häfele, com amortecimento e regulagem nos três sentidos.',
  'Blum, com amortecimento integrado e regulagem nos três sentidos.'),
 ('Corrediça', 'Oculta Häfele: o trilho corre por baixo da gaveta, com fechamento amortecido.',
  'Oculta Blum: o trilho some por baixo, a gaveta sai inteira e fecha amortecida.'),
 ('Pistão da maca e rodízios', 'Os mesmos.', 'Os mesmos.'),
 ('O que não muda', 'Desenho, padrões de MDF, estofado, pés e a equipe própria.', 'Os mesmos.'),
]
OPC = {
 'Häfele': 'Ferragem alemã de linha superior, com amortecimento em toda porta e gaveta. '
           '<b>Dez anos</b> de garantia sobre a marcenaria.',
 'Blum': 'A referência mundial em ferragem de movimento. O mesmo desenho, com a ferragem que nos deixa '
         'responder pelo consultório <b>por trinta anos</b>.',
}
ops = ''.join(f'''<div class="c{" hi" if k == "Blum" else ""}">
     <div class="anos">{GAR[k]}</div><div class="unid">anos de garantia</div>
     <div class="nm">{E(CHAMADA[k])}</div><div class="x">{OPC[k]}</div></div>''' for k in LIN)
linhas = ''.join(f'<tr><td class="l">{E(k)}</td><td style="text-align:left;font-size:8.3pt">{E(a)}</td>'
                 f'<td class="hi" style="text-align:left;font-size:8.3pt">{E(b)}</td></tr>' for k, a, b in DIF)
folha(f'''<div class="pad">
 <div class="eyebrow">Uma escolha · duas linhas</div><div class="rule"></div>
 <h1 class="h1" style="margin:0 0 3mm">A diferença está na ferragem.</h1>
 <p class="lead" style="max-width:225mm">A ferragem é a única peça da marcenaria que <b>se usa todo dia e
  se desgasta</b>. O desenho e os materiais são os mesmos nas duas linhas; a garantia do conjunto
  segue a ferragem escolhida.</p>
 <div class="gar justo duas" style="margin-top:5mm">{ops}</div>
 <table class="cmp" style="margin-top:5mm">
  <tr><th class="l" style="text-align:left"></th>
   {''.join(f'<th{" class=hi" if n == "Blum" else ""}>{E(n)}</th>' for n in LIN)}</tr>
  {linhas}
 </table>
</div>''')

# ── a ferragem ──────────────────────────────────────────────────────────
FER = [
 ('Dobradiça', 'Amortecida, com regulagem', [
   'Amortecimento <b>integrado</b>: a porta do aparador fecha suave e em silêncio, sem bater.',
   'Regulagem nos três sentidos: a porta se realinha em minutos, na obra ou anos depois.',
   'A mesma dobradiça em todas as portas de giro do consultório.']),
 ('Corrediça', 'Oculta, com amortecimento', [
   'O trilho corre <b>escondido por baixo da gaveta</b>: a lateral fica limpa.',
   'A gaveta sai inteira — é o que o gavetão do gabinete pede.',
   'Fechamento amortecido: a gaveta se recolhe sozinha no fim do curso.']),
 ('Maca e rodízios', 'Iguais nas duas linhas', [
   'A cabeceira da maca <b>sobe a pistão e trava</b> na inclinação escolhida.',
   'Os rodízios travam: maca e volantes ficam firmes no atendimento e se movem na limpeza.',
   'Esta parte da ferragem é a mesma nas duas linhas: a escolha está na dobradiça e na corrediça.']),
]
def fcol(k, nome, pts):
    li = ''.join(f'<li>{x}</li>' for x in pts)
    return f'''<div class="fc"><div class="fk">{E(k)}</div><div class="fn">{E(nome)}</div><ul>{li}</ul></div>'''
folha(f'''<div class="pad" style="padding-top:13mm">
 <div class="eyebrow">A ferragem</div><div class="rule"></div>
 <div style="display:flex;align-items:baseline;gap:9mm;margin-bottom:4mm">
  <h1 class="h1" style="margin:0;white-space:nowrap">O que se toca todo dia.</h1>
  <p class="lead" style="margin:0;max-width:118mm">A ferragem é a única parte do móvel que
   trabalha todos os dias — e é ela que decide por quanto tempo o móvel continua fechando bem.</p></div>
 <div class="faixa"><figure><img src="{IMG['fer-corredica-oculta']}" alt="">
   <figcaption>A corrediça oculta, sob a gaveta</figcaption></figure>
   <figure><img src="{IMG['atendimento']}" alt=""><figcaption>A mesa de atendimento</figcaption></figure>
   <figure><img src="{IMG['maca']}" alt=""><figcaption>A maca e os volantes</figcaption></figure></div>
 <div class="fers">{''.join(fcol(*f) for f in FER)}</div>
 <div class="garx"><div class="gselo"><b>{GAR['Blum']}</b><span>anos</span></div>
  <div><div class="k">Garantia Valvic · linha Blum</div>
   <div class="t">Trinta anos sobre a marcenaria e a ferragem de movimento do consultório.</div>
   <div class="s">Na linha Häfele, dez anos. Instalação e regulagem, dois anos em qualquer linha.</div></div>
  <div class="leg-f">Imagens ilustrativas.</div></div>
</div>''')

# ── a garantia ──────────────────────────────────────────────────────────
PASSOS = [('Você nos chama', 'Por telefone, WhatsApp ou e-mail, direto com a fábrica. Sem central e sem intermediário.'),
          ('Respondemos em 24 horas', 'Esse é o nosso compromisso de retorno, contado a partir do chamado.'),
          ('Visita em até três dias úteis', 'Se não resolvermos pelo telefone, a equipe vai ao local. Dentro do prazo de garantia, visita e reparo não têm custo.')]
passos = ''.join(f'''<div class="pe"><div class="pe-n">{i:02d}</div><div class="pe-t">{E(t)}</div>
  <div class="pe-l">{E(d)}</div></div>''' for i, (t, d) in enumerate(PASSOS, 1))
folha(f'''<div class="pad">
 <div class="eyebrow">Garantia</div><div class="rule"></div>
 <h1 class="h1" style="margin:0 0 3mm">A garantia que vale aqui é a nossa.</h1>
 <p class="lead" style="max-width:215mm">A garantia da Valvic é sobre a marcenaria e <b>acompanha a
  ferragem</b>: dez anos na linha Häfele e trinta na linha Blum, para o consultório inteiro. Quem responde é a casa
  que desenhou, produziu e instalou o móvel — e o termo é <b>assinado no dia da entrega</b>, junto com o guia
  de conservação.</p>
 <div class="three" style="margin-top:6mm">
  <div><div class="eyebrow" style="margin-bottom:3mm">Como se aciona</div>{passos}</div>
  <div><div class="eyebrow" style="margin-bottom:3mm">O que o termo cobre</div>
   <div class="term"><div class="k">Marcenaria</div>
    <div class="s">Estrutura, painéis, frentes e acabamento, pelo prazo da linha escolhida.</div></div>
   <div class="term"><div class="k">Ferragem de movimento</div>
    <div class="s">Corrediça, dobradiça, o pistão e a articulação da maca, pelo prazo da linha escolhida.</div></div>
   <div class="term"><div class="k">Montagem e instalação</div>
    <div class="s">Instalações e regulagens têm garantia de dois anos em qualquer linha.</div></div></div>
  <div><div class="eyebrow" style="margin-bottom:3mm">O que fica de fora</div>
   <div class="term"><div class="k">Revestimento do estofado</div>
    <div class="s">Segue a garantia do fabricante e pede a limpeza que ele indica.</div></div>
   <div class="term"><div class="k">Desgaste de uso</div>
    <div class="s">Assim como o dano por umidade ou infiltração vinda da obra.</div></div>
   <div class="term"><div class="k">Alteração por terceiro</div>
    <div class="s">Feita no móvel depois da entrega.</div></div></div>
 </div></div>''')
N0_DUMMY = 0
N0 = N[0] + 1   # ⛔ a primeira folha com preço

# ── as duas linhas, o total e o pagamento ───────────────────────────────
rows = ''.join(
    f'<tr><td class="l">{E(g[1])}</td>'
    + ''.join(f'<td{" class=hi" if l == "Blum" else ""}>{brs(VAL[l][k])}</td>' for l in LIN)
    + '</tr>' for k, g in enumerate(GRUPOS))
def cartao(k):
    hi = k == 'Blum'
    inteiro, cent = br(TOT[k]).split(',')
    parc = br(TOT[k] * PARC[0][1])
    return f'''<div class="tq{" hi" if hi else ""}">
   <div class="tq-top"><div><div class="tq-k">Linha</div><div class="tq-nm">{E(k)}</div></div>
     <div class="tq-g"><b>{GAR[k]}</b><span>anos de<br>garantia</span></div></div>
   <div class="tq-mid"><div class="tq-k">O consultório completo</div>
     <div class="tq-v">{inteiro}<small>,{cent}</small></div></div>
   <div class="tq-ft"><span>Na assinatura</span><b>{parc}</b></div></div>'''
folha(f'''<div class="pad" style="padding-top:11mm">
 <div class="eyebrow">Investimento</div><div class="rule"></div>
 <h1 class="h1" style="margin:0 0 2mm">O consultório, nas duas linhas.</h1>
 <p class="lead" style="max-width:235mm;font-size:9pt">O mesmo consultório, o mesmo desenho e os mesmos padrões:
  a diferença é a ferragem — e o tempo pelo qual respondemos por ela.</p>
 <div class="invx">
  <table class="inv inv13 inv16">
   <tr><th class="l">Móvel</th>
    {''.join(f'<th{" class=hi" if l == "Blum" else ""}>{E(l)}</th>' for l in LIN)}</tr>
   {rows}
   <tr class="tot"><td class="l">O consultório completo</td>
    {''.join(f'<td{" class=hi" if l == "Blum" else ""}>{brs(TOT[l])}</td>' for l in LIN)}</tr>
  </table>
  <div class="tqs">{cartao('Häfele')}{cartao('Blum')}</div>
 </div>
 <div class="incl"><b>Incluso nas duas linhas:</b> projeto executivo de marcenaria, material, usinagem,
  ferragem da linha escolhida, o estofado clínico da maca, o pistão da cabeceira, os rodízios com
  trava, os pés dourados, transporte, montagem e instalação — num só contrato, com uma só data.</div>
</div>''')

# ── condições ───────────────────────────────────────────────────────────
cron = ''.join(f'<tr><td>{E(r)}</td><td class="d">{p*100:.0f}%</td>'
               + ''.join(f'<td class="d{" hi" if l == "Blum" else ""}">{br(TOT[l] * p)}</td>' for l in LIN) + '</tr>'
               for r, p in PARC)
folha(f'''<div class="pad" style="padding-bottom:20mm">
 <div class="eyebrow">Condições</div><div class="rule"></div>
 <h1 class="h1" style="margin:0 0 3mm">Prazo, pagamento e fronteiras.</h1>
 <div class="three">
  <div>
   <div class="term"><div class="k">Validade desta proposta</div><div class="v">{E(VALIDADE)}</div>
     <div class="s">A partir desta data.</div></div>
   <div class="term"><div class="k">Prazo de execução</div><div class="v">{E(PRAZO)}</div>
     <div class="s">Contados a partir da medição técnica no local, não da assinatura. A
       medição tem data própria no cronograma.</div></div>
   <div class="term"><div class="k">Garantia</div><div class="v">Conforme a linha</div>
     <div class="s">Trinta anos na Blum e dez na Häfele. Instalação e regulagem, dois anos.
       Termo assinado na entrega.</div></div>
   <div class="term"><div class="k">Projeto executivo de marcenaria</div><div class="v">Incluso</div>
     <div class="s">Aprovado por você e pela designer antes de qualquer corte.</div></div>
  </div>
  <div>
   <div class="term"><div class="k">Forma de pagamento</div><div class="v">Quatro parcelas</div>
     <div class="s">Trinta por cento na assinatura, vinte aos 30 dias, vinte aos 60 e trinta aos 90 dias da
       assinatura, todas por transferência bancária.</div></div>
   <table class="pgc"><tr><th></th><th class="d"></th>{''.join(f'<th class="d{" hi" if l == "Blum" else ""}">{E(l)}</th>' for l in LIN)}</tr>{cron}</table>
  </div>
  <div class="fora">
   <div class="eyebrow" style="margin-bottom:3mm">O que não está nesta proposta</div>
   <ul>
    <li><div class="k">Parede e forro</div><div class="v">Os filetes colados na parede, o cortineiro, a
      pintura e os pontos elétricos.</div></li>
    <li><div class="k">Comunicação visual</div><div class="v">O logo em ACM na parede da maca.</div></li>
    <li><div class="k">Móveis soltos e equipamentos</div><div class="v">Cadeiras, frigobar, lixeiras,
      dispensers, escada, balança, barra de apoio e espelho decorativo.</div></li>
    <li><div class="k">Persianas e decoração</div><div class="v">Persianas, quadros, pratos e objetos.</div></li>
    <li><div class="k">Peças só das imagens</div><div class="v">O que aparece nas imagens e não está na
      legenda de marcenaria entra por aditivo, depois de desenhado.</div></li>
   </ul>
  </div>
 </div>
 <div class="sig"><div class="ln">{E(CLIENTE)}</div><div class="ln">Valvic Marcenaria · Vargas Decor LTDA</div></div>
</div>''')

folha(f'''<div class="cv">
 <div class="cv-l" style="padding-bottom:22mm">
  <div class="cv-brand">Valvic Marcenaria</div>
  <div class="cv-nome" style="font-size:36pt">Um contrato.<br>Uma data.<br>Um nome<br>para chamar.</div>
  <div class="cv-s">Obrigado pela confiança. O projeto de {E(ARQ)} sai da nossa
   fábrica e chega instalado no seu consultório.</div>
  <div class="cv-meta">
   <div><div class="k">Proposta</div><div class="v">{E(CLIENTE)}</div></div>
   <div><div class="k">Validade</div><div class="v">{E(VALIDADE)}</div></div>
  </div>
 </div>
 <div class="cv-r"><img src="{IMG['maca']}" alt="" style="object-position:55% 50%"></div>
</div>''', dark=True, rodape=False)

# ── estilo e montagem ───────────────────────────────────────────────────
EXTRA = re.search(r"EXTRA = '''(.*?)'''", src, re.S).group(1)
AJUSTE = re.search(r"AJUSTE = '''(.*?)'''", src, re.S).group(1)
EXTRA += re.search(r"EXTRA \+= '''(.*?)'''", src_ellen, re.S).group(1)
EXTRA += '''
.invx .inv16 td,.invx .inv16 th{padding-top:1.05mm !important;padding-bottom:1.05mm !important;font-size:8.4pt}
.fora ul li{padding-top:1.6mm;padding-bottom:1.6mm}
.invx{align-items:stretch}
.tqs{display:flex;flex-direction:column;gap:5mm;height:100%}
.tq{flex:1;display:flex;flex-direction:column;justify-content:space-between;border:1.2px solid var(--line);
    border-radius:4px;padding:5.5mm 6.5mm 4.5mm;background:#fff;font-variant-numeric:lining-nums}
.tq.hi{background:var(--deep);color:#F6F1E7;border-color:var(--deep)}
.tq-top{display:flex;justify-content:space-between;align-items:flex-start}
.tq-k{font-size:6.4pt;letter-spacing:.24em;text-transform:uppercase;color:var(--gold);font-weight:700}
.tq.hi .tq-k{color:var(--gold-lt)}
.tq-nm{font-family:'Cormorant Garamond',Georgia,serif;font-size:24pt;line-height:1;margin-top:1mm;font-weight:500}
.tq-g{display:flex;align-items:center;gap:2.2mm;border:1.2px solid var(--gold);border-radius:30mm;padding:1.4mm 4mm 1.4mm 3.4mm}
.tq.hi .tq-g{border-color:var(--gold-lt)}
.tq-g b{font-family:'Cormorant Garamond',Georgia,serif;font-size:22pt;line-height:1;color:var(--gold);font-weight:600;
        font-variant-numeric:lining-nums}
.tq.hi .tq-g b{color:var(--gold-lt)}
.tq-g span{font-size:6pt;letter-spacing:.16em;text-transform:uppercase;line-height:1.35}
.tq-v{font-family:'Cormorant Garamond',Georgia,serif;font-size:31pt;line-height:1.05;margin-top:1.2mm;font-weight:500;
      font-variant-numeric:lining-nums}
.tq-v small{font-size:17pt;opacity:.7}
.tq-ft{display:flex;justify-content:space-between;align-items:baseline;border-top:1px solid var(--hair);padding-top:2.6mm}
.tq.hi .tq-ft{border-top-color:rgba(255,255,255,.18)}
.tq-ft span{font-size:6.4pt;letter-spacing:.22em;text-transform:uppercase;color:var(--mut);font-weight:600}
.tq.hi .tq-ft span{color:#BDB3A2}
.tq-ft b{font-family:'Cormorant Garamond',Georgia,serif;font-size:14pt;font-weight:500}
'''
EXTRA += '''
.ii{width:100%}
.iig{display:grid;grid-template-columns:1fr 1fr;gap:8mm;margin-top:4mm;align-items:start}
.ii td,.ii th{padding-top:.55mm !important;padding-bottom:.55mm !important;font-size:7.3pt;line-height:1.25}
.ii tr.sa td{font-weight:700;border-top:1.2px solid var(--ink);padding-top:1.3mm !important;font-size:7.8pt}
.ii td.it{padding-left:4mm;color:var(--soft);font-weight:400}
.fr2 .sv{margin:3mm 0 1mm;background:#FBF8F2;border:1px solid var(--hair);border-radius:3px;padding:2mm 3mm}
.fr2 .onde{margin-top:3mm;padding-top:2.4mm;border-top:1px solid var(--hair);font-size:8pt;color:var(--soft);line-height:1.45}
.fr2 .onde b{display:block;font-size:6.4pt;letter-spacing:.22em;text-transform:uppercase;color:var(--gold);margin-bottom:.8mm}
.pgc{width:100%;border-collapse:collapse;margin-top:3mm;font-size:7.8pt;font-variant-numeric:lining-nums}
.pgc td,.pgc th{padding:1.4mm 0;border-bottom:1px solid var(--hair);text-align:left}
.pgc .d{text-align:right;padding-left:2mm;white-space:nowrap}
.pgc th{font-size:6.4pt;letter-spacing:.2em;text-transform:uppercase;color:var(--gold)}
.pgc .hi{font-weight:700}
'''
HTML = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
        f'<title>Proposta · {E(CLIENTE)}</title>'
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
        'family=Cormorant+Garamond:wght@400;500;600&family=DM+Sans:opsz,wght@'
        '9..40,400;9..40,500;9..40,600;9..40,700&display=swap">'
        f'<style>{CSS}{EXTRA}</style></head><body>' + ''.join(S)
        + f'<script>{AJUSTE}caber();</script></body></html>')

# ── as travas ───────────────────────────────────────────────────────────
NF = len(S)
assert 'R$' not in ''.join(S[:N0 - 1]), '⛔⛔ PREÇO ANTES DA FOLHA DE VALOR'
_t = re.sub(r'<[^>]+>', ' ', re.sub(r'data:image/[a-z]+;base64,[A-Za-z0-9+/=]+', '', ''.join(S)))
for _c in ('Ellen', 'Corradi', 'Sollero', 'Michell', 'Arlei', 'Gustavo', 'Raposo', 'Haverson', 'Karylen', 'Odiney',
           'Phillip', 'Giselle', 'Gisele', 'Alexandre', 'Ana Carolina', 'Attos', 'Kenia', 'Centurion', 'Dayane',
           'Jessica', 'Jéssica', 'Orlando', 'Ivone', 'Isabela', 'Lívia', 'Costa Laguna', 'Hettich', 'Hardt',
           'Paulo', 'Edilene', 'Lado Arq', 'Miriam', 'Daniela', 'Francisco', 'U7T06', 'Telescópica', 'telescópica'):
    assert _c not in _t, f'⛔⛔ VESTÍGIO DE OUTRO CLIENTE OU LINHA: {_c}'
assert not [c for c in '⭐⛔⚠' if c in ''.join(S)], '⛔ marcação interna'
for _p in ('cartão', 'cartao', 'desconto', 'margem', 'custo direto', 'mc '):
    assert _p not in _t.lower(), f'⛔ a peça fala em "{_p}"'
_amb = re.sub(r'<[^>]+>', ' ', re.sub(r'data:[^"]+', '', ''.join(S[N_AMB[0] - 1:N_AMB[1]])))
for _c in ('Jória', 'Leandro', 'Gabriela', 'apartamento'):
    assert _c not in _t, f'⛔⛔ VESTÍGIO DA PROPOSTA ANTERIOR: {_c}'
assert not re.search(r'\d+\s*(cm|mm|m²|m\b)', _amb), '⛔ medida na descrição'
assert not re.search(r'\b(\d+|duas|dois|três|quatro|cinco|seis|sete|oito|nove|dez)\s+(portas?|folhas?|gavet\w+|básculas?|nichos?|prateleiras?)', _amb, re.I), '⛔ contagem'

OUT = R / 'proposta-flavia-coelho.html'
OUT.write_text(HTML, encoding='utf-8')
PDF = R / 'proposta-flavia-coelho.pdf'
subprocess.run(['node', str(P / 'render-pdf.js'), str(OUT), str(PDF)], check=True,
               env=dict(os.environ, NODE_PATH='/opt/node22/lib/node_modules'))
print(f'{PDF.name} · {NF} folhas · {PDF.stat().st_size // 1024} kB · primeiro preço na folha {N0}')
for l in LIN:
    print(f'  {l:7s} {br(TOT[l])} · ' + ' / '.join(br(TOT[l] * p) for _r, p in PARC))
for g, h, b in zip(GRUPOS, VAL['Häfele'], VAL['Blum']): print(f'  {g[0]:15s} {h:8,d} {b:8,d}  {g[1]}')
