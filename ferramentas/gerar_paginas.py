"""Gera as páginas do Collie.dev a partir do conteúdo: index.html (a casca do jogo), ementa/, aulas/ e 404.html.
As páginas estáticas trazem português e inglês (data-l); js/pagina.js mostra o idioma escolhido. Sem JavaScript, fica o português.
Uso: python3 ferramentas/gerar_paginas.py [--conferir]"""
import html, json, re, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
C = json.loads((RAIZ / "conteudo/jogo.json").read_text(encoding="utf-8"))
S = json.loads((RAIZ / "conteudo/site.json").read_text(encoding="utf-8"))["mundos"]
V = 2  # versão do CSS: suba ao mudar css/
URL = "https://yucavalcante.com/collie-dev/"
HORAS = 14
CSP = ("default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data: https://*.goatcounter.com; font-src 'self'; "
       "connect-src 'self' https://mssudkzjvzbbdnlwnxso.supabase.co https://*.goatcounter.com; worker-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'")
e = lambda s: html.escape(str(s), quote=False)
def neg(s): return re.sub(r"`(.+?)`", r"<code>\1</code>", re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e(s))).replace("R$ ", "R$\u00a0")
def rico(s):
    sai, lista = [], []
    for l in s.split("\n") + [""]:
        if l.startswith("- "): lista.append(f"<li>{neg(l[2:])}</li>"); continue
        if lista: sai.append("<ul>" + "".join(lista) + "</ul>"); lista = []
        if l.strip(): sai.append(f"<p>{neg(l)}</p>")
    return "".join(sai)
def duas(tag, pt, en, cls="", f=neg):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c} data-l="pt">{f(pt)}</{tag}><{tag}{c} data-l="en" lang="en" hidden>{f(en)}</{tag}>'
def d(tag, o, cls="", f=neg):
    if isinstance(o, str): return f"<{tag}>{f(o)}</{tag}>"
    return duas(tag, o["pt"], o["en"], cls, f)
vai = lambda pt, en: f'<span data-l="pt">{neg(pt)}</span><span data-l="en" lang="en" hidden>{neg(en)}</span>'
QUEM = {"collie": ("Collie", "Collie"), "bento": ("Seu Bento", "Seu Bento"), "nina": ("Nina", "Nina"), "ajudante": ("O Ajudante", "The Helper")}
ATO = [(a["nome"]["pt"], a["nome"]["en"], a["frase"]["pt"], a["frase"]["en"]) for a in C["atos"]]
img = lambda r, nome, w, h, cls="", extra=' loading="lazy"': f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="{r}img/{nome}" alt="" width="{w}" height="{h}"{extra}>'
PROV = {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"}

def cabeca(r, cam, titulo, desc, ld, tipo="website", jogo=False):
    assert len(titulo) <= 60 and len(desc) <= 155, (titulo, len(titulo), len(desc))
    u = URL + cam
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<title>{e(titulo)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#5d3820">
<link rel="canonical" href="{u}">
<link rel="alternate" hreflang="pt-BR" href="{u}">
<link rel="icon" href="{r}img/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{r}img/apple-touch-icon.png">
<link rel="manifest" href="{r}manifest.webmanifest">
<meta property="og:type" content="{tipo}">
<meta property="og:site_name" content="Code Fauna">
<meta property="og:title" content="{html.escape(titulo)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{URL}img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="pt_BR">
<meta property="og:locale:alternate" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preload" href="{r}fontes/patrick-hand-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}css/base.css?v={V}">
<link rel="stylesheet" href="{r}css/{"jogo" if jogo else "paginas"}.css?v={V}">
{"".join(f'<link rel="preload" href="img/{i}.webp" as="image">' for i in ("lousa", "logo", "btn-amarelo")) if jogo else ""}{f'<link rel="modulepreload" href="{r}js/jogo/app.js">' if jogo else f'<script src="{r}js/pagina.js" type="module"></script>'}
<script src="/code-fauna/js/medicao.js" defer></script>
</head>
'''
def topo(r):
    return f'''<body>
<a class="pular" href="#conteudo">{vai("Pular para o conteúdo", "Skip to content")}</a>
<header class="topo"><div class="topo-in">
  <a class="voltar-cf" href="/code-fauna/" aria-label="Code Fauna"><span aria-hidden="true">‹</span><span class="vt">Code Fauna</span></a>
  <a class="marca" href="{r}">Collie.dev</a>
  <div class="lang" role="group" aria-label="Idioma / Language"><button type="button" data-lang="pt" aria-pressed="true" aria-label="PT, português">PT</button><button type="button" data-lang="en" aria-pressed="false" aria-label="EN, English">EN</button></div>
</div></header>
<main id="conteudo" tabindex="-1">
'''
def pe(r):
    return f'''</main>
<footer class="rodape">
  <p>{vai("Collie.dev faz parte da Code Fauna: jogos educacionais gratuitos e de código aberto, por Yury Cavalcante.", "Collie.dev is part of Code Fauna: free, open source educational games by Yury Cavalcante.")}</p>
  <p class="links"><a href="{r}">{vai("Jogar", "Play")}</a><a href="{r}ementa/">{vai("Ementa", "Syllabus")}</a><a href="{r}aulas/">{vai("Aulas para ler", "Lessons to read")}</a><a href="/code-fauna/">{vai("Todos os jogos", "All games")}</a><a href="https://github.com/YUCAVALCANTE/collie-dev">GitHub</a><a href="/code-fauna/privacidade/">{vai("Privacidade", "Privacy")}</a><a href="/code-fauna/termos/">{vai("Termos", "Terms")}</a></p>
</footer>
</body>
</html>
'''
def curso(u):
    return {"@context": "https://schema.org", "@type": "Course", "name": "Collie.dev · Curso de programação com agentes de IA", "url": u, "image": URL + "img/og.jpg",
      "description": "Programar com agentes de IA sem perder o controle: pedir com clareza, dar contexto, ler o diff, exigir teste, depurar, cercar permissões, reconhecer instrução escondida e entregar com responsabilidade.",
      "inLanguage": ["pt-BR", "en"], "isAccessibleForFree": True, "educationalLevel": "Intermediário", "coursePrerequisites": "Python básico: variáveis, listas, dicionários e funções.",
      "teaches": ["pedir mudanças a um agente", "contexto", "revisão de código", "testes", "depuração", "código legado", "permissões", "injeção de instrução", "trabalho com vários agentes"],
      "provider": PROV, "author": {"@type": "Person", "name": "Yury Cavalcante", "url": "https://yucavalcante.com/"},
      "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "courseWorkload": f"PT{HORAS}H"},
      "offers": {"@type": "Offer", "price": 0, "priceCurrency": "BRL", "category": "Free"},
      "syllabusSections": [{"@type": "Syllabus", "name": f"Mundo {m['numero']} · {S[m['numero'] - 1]['nome_pt']}", "description": m["tema"]["pt"]} for m in C["mundos"]]}
TODAS = lambda m: m["missoes"] + m.get("extras", [])  # com as missões extras, que não entram na conta das 36
NM, NQ = len(C["mundos"]), len(C["ordem"])
saida = {}
# ---------- o jogo
lista = "\n".join(f'      <li><a href="aulas/{m["numero"]:02d}/">{e(S[m["numero"] - 1]["nome_pt"])}: {e(m["tema"]["pt"])}</a> ' + "; ".join(e(C["missoes"][i]["titulo"]["pt"]) for i in TODAS(m)) + "</li>" for m in C["mundos"])
saida["index.html"] = cabeca("", "", "Curso de programação com agentes de IA, grátis · Collie.dev", "Aprenda a programar com agentes de IA sem perder o controle: pedir direito, revisar, testar e dizer não. Jogo gratuito, em português.", curso(URL), jogo=True) + f'''<body>
<a class="pular" href="#app">Pular para o conteúdo / Skip to content</a>
<header id="topo" class="topo"></header>
<main id="app" tabindex="-1">
  <div class="carregando">
    <h1>Collie.dev: curso gratuito de programação com agentes de IA</h1>
    <p>Na Fazenda Lousa, um Ajudante escreve código depressa e com muita certeza, mesmo quando está errado. Com a Collie, uma border collie de giz, você aprende a pedir com clareza, ler o que voltou, exigir prova e dizer não. São {NM} mundos, {NQ} missões, um projeto final e certificado gratuito, em português e inglês, sem instalar nada.</p>
    <p>Abrindo a porteira…</p>
    <ol>
{lista}
    </ol>
    <p><a href="ementa/">Ver a ementa completa</a></p>
  </div>
</main>
<noscript><p class="carregando">O jogo precisa de JavaScript. As <a href="aulas/">aulas para ler</a> funcionam sem ele.</p></noscript>
<script type="module" src="js/jogo/app.js"></script>
</body>
</html>
'''
# ---------- a ementa: a lousa do celeiro, com os doze trechos do pasto
def trecho(m):
    n = m["numero"]; w = S[n - 1]
    itens = "".join(f"<li>{d('span', C['missoes'][i]['titulo'])}{' (' + vai('missão extra', 'extra mission') + ')' if C['missoes'][i].get('extra') else ''}</li>" for i in TODAS(m))
    return f'''<li class="trecho-em" id="mundo-{n}">
  <div class="te-arte">{img("../", f"cena-{n:02d}-pronto.webp", 620, 446)}</div>
  <article><h3>{vai(f"{n:02d}. " + w["nome_pt"], f"{n:02d}. " + w["nome"])}</h3>
    {duas("p", m["tema"]["pt"], m["tema"]["en"], "te-tema")}
    <ul class="te-missoes">{itens}</ul>
    <p class="te-sabe"><b>{vai("Você sai sabendo", "You'll be able to")}</b> {d("span", m["sabe"])}</p>
    <a class="te-aula" href="../aulas/{n:02d}/">{vai(f"Ler a aula de {w['nome_pt']}", f"Read the {w['nome']} lesson")}</a>
  </article></li>'''
partes = ""
for a in range(1, len(ATO) + 1):
    ms = [m for m in C["mundos"] if m["ato"] == a]; x = ATO[a - 1]
    partes += f'<section class="parte" aria-labelledby="parte-{a}"><h2 id="parte-{a}">{vai(f"Parte {a} · {x[0]}", f"Part {a} · {x[1]}")}</h2>{duas("p", x[2], x[3], "parte-frase")}<ol start="{ms[0]["numero"]}">{"".join(trecho(m) for m in ms)}</ol></section>'
gente = [("collie", 480, 675, "Collie", "Collie", "Border collie de giz. Conduz, não morde: ensina a chamar, olhar e cercar.", "A chalk border collie. She steers and never bites: she teaches you to call, look and fence."),
 ("ajudante", 320, 320, "O Ajudante", "The Helper", "O agente. Rápido, educado e às vezes muito errado. É uma simulação: nenhuma IA roda no jogo.", "The agent. Fast, polite and sometimes very wrong. It's a simulation: no AI runs in the game."),
 ("bento", 460, 574, "Seu Bento", "Seu Bento", "O bode que escreveu o sistema da fazenda em 1998. Pergunta “como você sabe?”.", "The old goat who wrote the farm's system in 1998. He asks “how do you know?”."),
 ("nina", 460, 405, "Nina", "Nina", "A ovelha que usa o sistema todo dia. Sabe o que precisa e o que deu errado.", "The sheep who uses the system every day. She knows what she needs and what went wrong.")]
cast = "".join(f'<li>{img("../", f"{g[0]}.webp", g[1], g[2])}<div><h3>{vai(g[3], g[4])}</h3>{duas("p", g[5], g[6])}</div></li>' for g in gente)
perg = [("Preciso saber programar?", "Do I need to know how to program?", "Um pouco de Python: variáveis, listas, dicionários e funções. Se ainda não tem, comece pelo Coral.py, também gratuito, e volte depois.", "A little Python: variables, lists, dictionaries and functions. If you're not there yet, start with Coral.py, also free, and come back."),
 ("Preciso pagar ou instalar uma ferramenta de IA?", "Do I have to pay for or install an AI tool?", "Não. O Ajudante é uma simulação e o Python roda no navegador. Nada do que você escreve vai para um serviço de IA.", "No. The Helper is a simulation and Python runs in your browser. Nothing you write goes to an AI service."),
 ("Qual ferramenta o curso ensina?", "Which tool does the course teach?", "Nenhuma em especial. As ferramentas mudam todo mês; pedir, conferir, limitar e responder pelo resultado servem para todas. A missão extra do mundo 3 apresenta o Claude Code, o Codex e o Cursor, sem recomendar nenhum.", "None in particular. Tools change every month; asking, checking, limiting and answering for the result apply to all of them. The extra mission in world 3 presents Claude Code, Codex and Cursor, without recommending any."),
 ("Levo algo para o meu projeto?", "Do I take something back to my project?", "Leva. Cada missão rende uma instrução, e no fim você baixa o seu <b>AGENTS.md</b> montado com o que faz sentido para você.", "Yes. Each mission gives you an instruction, and at the end you download your own <b>AGENTS.md</b> with whatever makes sense to you."),
 ("Tem certificado?", "Is there a certificate?", f"Tem, gratuito, de {HORAS} horas, depois das {NQ} missões e do projeto final. Com a sua conta, ele ganha um código de verificação.", f"Yes, a free {HORAS}-hour one, after the {NQ} missions and the final project. With your account it gets a verification code.")]
bruto = lambda s: s
LINHAS = [("a", "+    em_dia = [c for c in contas if c.paga]", "+    up_to_date = [b for b in bills if b.paid]", "Essa é o pedido: separar as contas pagas.", "That's the request: picking out the paid bills."),
 ("b", "+    if total > 100: total = total * 0.9", "+    if total > 100: total = total * 0.9", "Achou! Ninguém pediu um desconto de 10%. O resumo do Ajudante também não contou.", "Found it! Nobody asked for a 10% discount. The Helper's summary didn't mention it either."),
 ("c", "+    return em_dia", "+    return up_to_date", "Essa devolve a lista pedida. Está certa.", "That returns the list that was asked for. It's right.")]
linhas = "".join(f'<label><input type="radio" name="linha" value="{v}"><code>{vai(p, i)}</code></label>' for v, p, i, _, _ in LINHAS)
porques = "".join(f'<p data-porque="{v}" data-l="pt" hidden>{neg(p)}</p><p data-porque="{v}" data-l="en" lang="en" hidden>{neg(i)}</p>' for v, _, _, p, i in LINHAS)
saida["ementa/index.html"] = cabeca("../", "ementa/", "Ementa: programação com agentes de IA · Collie.dev", "Os 12 mundos do Collie.dev: pedido, contexto, revisão de diff, testes, depuração, código antigo, permissões, segurança, custo e entrega.", curso(URL + "ementa/")) + topo("../") + f'''<section class="capa">
  <div class="capa-tx">
    <h1>{img("../", "logo.webp", 1100, 260, "capa-logo", "")}<span class="visualmente-oculto">Collie.dev: </span><span class="capa-h1">{vai("Programar com agentes de IA sem perder o controle", "Programming with AI agents without losing control")}</span></h1>
    {duas("p", "Peça claro. Confira. Responda por isso.", "Brief it. Check it. Own it.", "slogan")}
    {duas("p", "O Ajudante da Fazenda Lousa escreve código em segundos. Quase sempre parece certo. Em 12 mundos, a Collie ensina você a dizer o que quer, farejar o que veio errado e só abrir a porteira para o que está provado.", "The Helper at Slate Farm writes code in seconds. It nearly always looks right. Across 12 worlds, Collie teaches you to say what you want, sniff out what's wrong and only open the gate to what's proven.")}
    <p class="acoes"><a class="btn giz grande" href="../">{vai("Abrir a porteira", "Open the gate")}</a><a class="btn vazado" href="#pasto">{vai("Ver os 12 mundos", "See the 12 worlds")}</a></p>
    <ul class="fatos"><li><b>{NQ}</b> {vai("missões", "missions")}</li><li><b>{HORAS} h</b> {vai("de curso", "of course")}</li><li><b>PT · EN</b> {vai("nos dois idiomas", "in both languages")}</li><li><b>R$ 0</b> {vai("com certificado", "certificate included")}</li></ul>
  </div>
  {img("../", "collie-feliz.webp", 480, 675, "capa-bicho", "")}
</section>
<section class="papel prova" aria-labelledby="prova-t">
  <h2 id="prova-t">{vai("Experimente: qual linha ninguém pediu?", "Try it: which line did nobody ask for?")}</h2>
  {duas("p", "O pedido foi “liste as contas pagas”. O Ajudante respondeu “Pronto! Listei as contas pagas.” e mandou isto:", "The request was “list the paid bills”. The Helper answered “Done! I listed the paid bills.” and sent this:")}
  <div data-prova><fieldset class="linhas"><legend class="visualmente-oculto">{vai("Escolha a linha", "Choose the line")}</legend>{linhas}</fieldset><div class="porques" aria-live="polite">{duas("p", "Toque em uma linha para ver se é ela.", "Tap a line to see if that is the one.", "toque")}{porques}</div></div>
</section>
<div id="pasto" class="papel pasto">{partes}</div>
<section class="papel projeto-em"><div>
  <p class="kicker">{vai("Projeto final", "Final project")}</p><h2>{d("span", C["projeto"]["titulo"])}</h2>
  {duas("p", "Está escurecendo e falta ovelha. Dez passos sem dica: bilhete, plano, duas revisões, um teste que falha, o conserto em Python e a nota de entrega. No meio, uma ordem escondida em um arquivo e uma tempestade que muda a prioridade.", "It's getting dark and some sheep are missing. Ten steps with no hints: brief, plan, two reviews, a failing test, the fix in Python and the delivery note. Halfway through, an order hidden in a file and a storm that changes the priority.")}
  {duas("p", "Com **75 pontos** e os quatro passos essenciais certos, o certificado é seu.", "With **75 points** and the four essential steps right, the certificate is yours.")}</div>
  {img("../", "selos/projeto.webp", 200, 200)}
</section>
<section class="turma" aria-labelledby="turma-t"><h2 id="turma-t">{vai("Quem mora na fazenda", "Who lives on the farm")}</h2><ul>{cast}</ul></section>
<section class="papel perguntas"><h2>{vai("Perguntas na porteira", "Questions at the gate")}</h2>{"".join(f"<details><summary>{vai(q[0], q[1])}</summary>{duas('p', q[2], q[3], f=bruto)}</details>" for q in perg)}
  <p class="acoes"><a class="btn giz grande" href="../">{vai("Começar pelo mundo 1", "Start with world 1")}</a></p></section>
''' + pe("../")

# ---------- aulas para ler
def pergunta(x):
    """A pergunta de revisão da missão, com as três respostas e a explicação fechada."""
    q = x["revisao"][0]
    return f'''<div class="aula-pergunta"><p class="ap-q">{d("span", q["enunciado"])}</p><ol type="A">{"".join(f"<li>{d('span', o['texto'])}</li>" for o in q["opcoes"])}</ol><details><summary>{vai("Pense antes de abrir a resposta", "Think before opening the answer")}</summary>{"".join(f"<p><strong>{'ABC'[k]}.</strong> {d('span', o['texto'])}</p>" for k, o in enumerate(q["opcoes"]) if o.get("certa"))}{d("div", q["explica"], "", rico)}</details></div>'''
def aula(m):
    n = m["numero"]; w = S[n - 1]; nome = w["nome_pt"]; corpo = ""
    for k, i in enumerate(TODAS(m), 1):
        x = C["missoes"][i]; q = x["quem"]
        termos = "".join(f'<dt>{d("span", t["t"])}</dt><dd>{d("span", t["d"])}</dd>' for t in x["termos"])
        corpo += f'''<section class="papel aula-parte" id="{i}">
  <p class="kicker">{vai("Missão extra", "Extra mission") if x.get("extra") else vai(f"Parte {k} de {len(m['missoes'])}", f"Part {k} of {len(m['missoes'])}")}</p><h2>{d("span", x["titulo"])}</h2>
  <div class="fala"><img class="fala-ret" src="../../img/retrato-{q}.webp" alt="" width="200" height="200" loading="lazy"><div class="fala-papel"><p class="fala-quem">{vai(*QUEM[q])}</p>{d("div", x["abertura"], "", rico)}</div></div>
  {d("div", x["ideia"], "aula-ideia", rico)}
  {pergunta(x)}
  <div class="aula-termos"><h3>{vai("Palavras novas", "New words")}</h3><dl>{termos}</dl></div>
  <p class="aula-regra"><b>{vai("Regra da lousa", "Rule on the board")}</b> {d("span", x["regra"])}</p>
  <p><a class="btn vazado mini" href="../../#/missao/{i}">{vai("Praticar no jogo", "Practise in the game")}</a></p>
</section>'''
    ant = f'<a class="btn vazado" href="../{n-1:02d}/">{vai("‹ " + S[n-2]["nome_pt"], "‹ " + S[n-2]["nome"])}</a>' if n > 1 else ""
    prox = f'<a class="btn giz" href="../{n+1:02d}/">{vai(S[n]["nome_pt"] + " ›", S[n]["nome"] + " ›")}</a>' if n < NM else f'<a class="btn giz" href="../../">{vai("Abrir a porteira", "Open the gate")}</a>'
    u = f"aulas/{n:02d}/"
    ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": f"{nome}: {m['tema']['pt']}", "url": URL + u, "inLanguage": ["pt-BR", "en"], "isAccessibleForFree": True, "learningResourceType": "Aula", "teaches": m["tema"]["pt"], "image": URL + "img/og.jpg",
          "isPartOf": {"@type": "Course", "name": "Collie.dev · Curso de programação com agentes de IA", "url": URL, "description": "Curso gratuito de programação com agentes de IA.", "provider": PROV}, "provider": PROV}
    tit = f"{nome}: {m['tema']['pt'].rstrip('.')} · Collie.dev"
    if len(tit) > 60: tit = f"{nome} · Programação com IA · Collie.dev"
    desc = f"Aula grátis, {n} de 12: programação com agentes de IA. " + w["missao"]["pt"].replace("**", "")
    saida[u + "index.html"] = cabeca("../../", u, tit, desc[:155], ld, "article") + topo("../../") + f'''<div class="pagina larga">
  <a class="voltar" href="../">{vai("‹ Todas as aulas", "‹ All lessons")}</a>
  <header class="aula-capa papel"><div><p class="kicker">{vai(f"Aula {n} de {NM}", f"Lesson {n} of {NM}")}</p><h1>{vai(nome, w["nome"])}</h1>{duas("p", m["tema"]["pt"], m["tema"]["en"], "lead")}{d("p", w["missao"])}</div>{img("../../", f"cena-{n:02d}-pronto.webp", 620, 446, "", "")}</header>
{corpo}
  <p class="acoes aula-nav">{ant}{prox}</p>
</div>''' + pe("../../")
for m in C["mundos"]: aula(m)
indice = "".join(f'<li><a href="{m["numero"]:02d}/">{img("../", f"cena-{m['numero']:02d}-pronto.webp", 620, 446)}<b>{m["numero"]}. {vai(S[m["numero"]-1]["nome_pt"], S[m["numero"]-1]["nome"])}</b>{duas("small", m["tema"]["pt"], m["tema"]["en"])}</a></li>' for m in C["mundos"])
saida["aulas/index.html"] = cabeca("../", "aulas/", "Aulas para ler: programar com agentes de IA · Collie.dev", "As 12 aulas do Collie.dev em texto: pedido, contexto, revisão, testes, depuração, código antigo, permissões, segurança e entrega.",
    {"@context": "https://schema.org", "@type": "ItemList", "name": "Aulas do Collie.dev", "itemListElement": [{"@type": "ListItem", "position": m["numero"], "name": S[m["numero"]-1]["nome_pt"], "url": f"{URL}aulas/{m['numero']:02d}/"} for m in C["mundos"]]}) + topo("../") + f'''<div class="pagina larga"><header class="papel"><h1>{vai("O caderno da lousa", "The board notebook")}</h1>{duas("p", "As mesmas lições do jogo, para ler com calma ou imprimir. A prática, com o Ajudante e o Python, fica no jogo.", "The same lessons as the game, to read at your own pace or print. The practice, with the Helper and Python, is in the game.", "lead")}<p class="acoes"><a class="btn giz" href="../">{vai("Abrir a porteira", "Open the gate")}</a><a class="btn vazado" href="../ementa/">{vai("Ver a ementa", "See the syllabus")}</a></p></header>
<ol class="indice">{indice}</ol></div>''' + pe("../")
# ---------- 404 (caminhos absolutos: ela aparece em qualquer endereço)
B = "/collie-dev/"
saida["404.html"] = cabeca(B, "404.html", "Página não encontrada · Collie.dev", "Esta página não existe.", {"@context": "https://schema.org", "@type": "WebPage", "name": "404"}).replace('<link rel="canonical" href="' + URL + '404.html">', '<meta name="robots" content="noindex">') + topo(B) + f'''<div class="pagina"><section class="papel perdida">{img(B, "collie-preocupa.webp", 480, 675, "", "")}<div><p class="kicker">404</p><h1>{vai("Este rastro não leva a lugar nenhum", "This trail goes nowhere")}</h1>{duas("p", "O endereço pode ter um erro de digitação. A Collie farejou o pasto inteiro.", "There may be a typo in the address. Collie sniffed the whole field.")}<p class="acoes"><a class="btn giz" href="{B}">{vai("Voltar à fazenda", "Back to the farm")}</a><a class="btn vazado" href="{B}aulas/">{vai("Ver as aulas", "See the lessons")}</a></p></div></section></div>''' + pe(B)

errado = []
for cam, txt in saida.items():
    f = RAIZ / cam
    if "--conferir" in sys.argv:
        if not f.exists() or f.read_text(encoding="utf-8") != txt: errado.append(cam)
    else:
        f.parent.mkdir(parents=True, exist_ok=True); f.write_text(txt, encoding="utf-8")
if errado: sys.exit("fora de dia (rode python3 ferramentas/gerar_paginas.py): " + ", ".join(errado))
print(f"{len(saida)} páginas " + ("em dia" if "--conferir" in sys.argv else "geradas"))
