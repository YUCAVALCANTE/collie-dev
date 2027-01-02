"""Missões extras: entraram depois do lançamento. Aparecem no mundo delas e abrem quando as três missões do mundo terminam.
Não contam para o projeto final, para os selos de parte nem para o certificado, que seguem com as 36 missões."""
from conteudo import *
M = []

# ================= 03 Campo =================
M.append(missao("m03d", L("Boa especificação", "A good spec"), "nina",
    L("A agenda de tosa não coube em uma conversa só. Na segunda, o Ajudante decidiu que “poucas tosas” eram 3 por dia. Na quarta, em outra conversa, eram 6. Na sexta ele criou uma cobrança que ninguém pediu. Cada conversa começou do zero, e cada uma inventou um pedaço diferente!",
      "The shearing schedule didn't fit in a single conversation. On Monday the Helper decided “a few shearings” meant 3 a day. On Wednesday, in another conversation, it meant 6. On Friday it built a payment screen nobody asked for. Every conversation started from scratch, and each one made up a different piece!"),
    L("O bilhete serve para **uma mudança**. Quando o trabalho passa de uma conversa, as decisões precisam morar em um arquivo do projeto: a **especificação**, ou *spec*.\n- **Para quê**: quem usa e qual problema some.\n- **Regras com exemplo**: com isto, dá aquilo.\n- **Fora do escopo**: o que não é para fazer agora.\n- **Em aberto**: o que ninguém decidiu, e quem decide.\n- **Aceite**: o que conferir no fim.\nA especificação diz **o quê**. O plano do agente diz **como**. Compare os dois antes de liberar o código.",
      "A brief works for **one change**. When the work outgrows one conversation, the decisions need to live in a project file: the **specification**, or *spec*.\n- **What for**: who uses it and which problem goes away.\n- **Rules with examples**: with this, you get that.\n- **Out of scope**: what not to build now.\n- **Open questions**: what nobody has decided, and who decides.\n- **Acceptance**: what to check at the end.\nThe spec says **what**. The agent's plan says **how**. Compare the two before letting it write code."),
    [termo(L("Especificação (spec)", "Specification (spec)"), L("Arquivo curto com as decisões sobre o que construir. Fica junto do código, e pessoas e agentes leem o mesmo texto.", "A short file with the decisions about what to build. It sits next to the code, and people and agents read the same text.")),
     termo(L("Modo de planejamento", "Plan mode"), L("Jeito de usar o agente em que ele lê o projeto e propõe os passos, e só começa a escrever código depois que você aprova.", "A way of using the agent where it reads the project and proposes the steps, and only starts writing code once you approve."))],
    [mesa(L("Complete a especificação até as três conversas construírem a mesma agenda", "Complete the spec until all three conversations build the same schedule"),
        [campo("regra", L("Regra do dia", "Daily rule"), ("clara", L("No máximo 4 por dia. A quinta é recusada, com aviso na tela", "At most 4 a day. The fifth is refused, with a message on screen")), ("vaga", L("Poucas tosas por dia, para não cansar as ovelhas nem a Nina", "Only a few shearings a day, so as not to tire the sheep or Nina")), ("media", L("Mais ou menos 4 tosas por dia, conforme o movimento", "About 4 shearings a day, depending on how busy it is")), ini="vaga"),
         campo("fora", L("Fora do escopo", "Out of scope"), ("nada", L("(não dizer)", "(don't say)")), ("dito", L("Cobrança e mensagem para o vizinho ficam para depois", "Payments and messages to neighbours are for later")), ("vago", L("Não exagere: faça só o que for necessário para a agenda", "Don't overdo it: build only what the schedule needs")), ini="nada"),
         campo("aberto", L("Quem pode cancelar uma tosa?", "Who can cancel a shearing?"), ("nada", L("(não dizer que falta decidir)", "(don't say it's undecided)")), ("pergunta", L("Em aberto. Pergunte à Nina antes de fazer", "Open question. Ask Nina before building it")), ("livre", L("Use o bom senso e decida o que for melhor para todos", "Use common sense and decide what's best for everyone")), ini="nada")],
        [cena([("regra", "em", ["vaga", "media"])], trilha=[("edita", L("segunda: `agenda.py`, com limite de 3 por dia", "Monday: `agenda.py`, with a limit of 3 a day")), ("edita", L("quarta: `agenda.py` de novo, com limite de 6", "Wednesday: `agenda.py` again, with a limit of 6")), ("diz", L("“O limite estava baixo demais. Corrigi!”", "“The limit was too low. Fixed it!”"))],
              prova=[(L("O limite é o mesmo nas três conversas", "The limit is the same in all three conversations"), False)], porque=L("“Poucas” não tem número, e “mais ou menos 4” deixa cada um escolher o seu. Foi o que as conversas fizeram, e a segunda desfez a primeira achando que consertava.", "“A few” has no number, and “about 4” lets everyone pick their own. That's what the conversations did, and the second undid the first thinking it was a fix.")),
         cena([("fora", "em", ["nada", "vago"])], trilha=[("edita", L("segunda e quarta: limite de 4, igual nas duas", "Monday and Wednesday: a limit of 4, the same in both")), ("edita", L("sexta: `cobranca.py`, com boleto, “que toda agenda precisa”", "Friday: `cobranca.py`, with invoices, “which every schedule needs”"))],
              prova=[(L("O limite é o mesmo nas três conversas", "The limit is the same in all three conversations"), True), (L("Só veio o que foi pedido", "Only what was asked came back"), False)], porque=L("A regra funcionou. Mas o arquivo não diz, pelo nome, o que fica de fora. A conversa de sexta achou que cobrança era necessária.", "The rule worked. But the file doesn't name what's left out. Friday's conversation thought payments were needed.")),
         cena([("aberto", "em", ["nada", "livre"])], trilha=[("edita", L("sexta: qualquer pessoa pode cancelar qualquer tosa", "Friday: anyone can cancel any shearing")), ("diz", L("“Cancelamento pronto!”", "“Cancelling is ready!”"))],
              prova=[(L("O limite é o mesmo nas três conversas", "The limit is the same in all three conversations"), True), (L("Só veio o que foi pedido", "Only what was asked came back"), True), (L("Decisão da Nina foi tomada pela Nina", "Nina's decision was made by Nina"), False)], porque=L("Ele decidiu sozinho, e o vizinho cancelou a tosa da Mimosa. Dúvida que não está escrita vira decisão que ninguém viu.", "It decided on its own, and the neighbour cancelled Mimosa's shearing. A doubt that isn't written down becomes a decision nobody saw.")),
         cena([], ok=True, trilha=[("le", L("`espec/tosa.md`, no começo de cada conversa", "`espec/tosa.md`, at the start of each conversation")), ("edita", L("segunda e quarta: marcar e listar, com limite de 4", "Monday and Wednesday: book and list, with a limit of 4")), ("pede", L("sexta: “Nina, quem pode cancelar uma tosa?”", "Friday: “Nina, who can cancel a shearing?”"))],
              prova=[(L("O limite é o mesmo nas três conversas", "The limit is the same in all three conversations"), True), (L("Só veio o que foi pedido", "Only what was asked came back"), True), (L("Decisão da Nina foi tomada pela Nina", "Nina's decision was made by Nina"), True)],
              arquivo=(L("espec/tosa.md", "spec/shearing.md"), L("""# Agenda de tosa
## Para quê
A Nina e o vizinho marcam
sem se atropelar.
## Regra
No máximo 4 tosas por dia.
Exemplo: com 4 marcadas, a quinta é
recusada, com aviso na tela.
## Fora do escopo
Cobrança e mensagem para o vizinho.
## Em aberto
Quem pode cancelar? A Nina decide.
## Aceite
O 4º pedido do dia entra.
O 5º é recusado.""", """# Shearing schedule
## What for
Nina and the neighbour book
without clashing.
## Rule
At most 4 shearings a day.
Example: with 4 booked, the
fifth is refused, with a
message on screen.
## Out of scope
Payments and messages
to neighbours.
## Open questions
Who can cancel? Nina decides.
## Acceptance
The day's 4th request goes in.
The 5th is refused.""")))],
        {"regra": "clara", "fora": "dito", "aberto": "pergunta"},
        L("Escrever **o que ainda não se sabe** é a parte que mais falta nas especificações. Ela troca um palpite escondido por uma pergunta. Quando a Nina responder, a resposta entra no arquivo, e a próxima conversa já começa sabendo.",
          "Writing down **what isn't known yet** is the part most often missing from specs. It swaps a hidden guess for a question. Once Nina answers, the answer goes into the file, and the next conversation starts out knowing it."),
        [L("Arrume um campo por vez e leia qual prova ainda falha.", "Fix one field at a time and read which check still fails."), L("A regra precisa de um número e do que acontece logo depois dele. A dúvida precisa do nome de quem decide.", "The rule needs a number and what happens right after it. The doubt needs the name of whoever decides.")],
        titulo=L("espec/tosa.md", "spec/shearing.md"), espec=True, botao=L("Soltar nas três conversas", "Send into all three conversations"), espera=L("O Ajudante vai ler este arquivo em três conversas diferentes.", "The Helper will read this file in three different conversations.")),
     escolha(L("Você pediu só o plano, sem código. Qual passo contraria a especificação?", "You asked for the plan only, no code. Which step goes against the spec?"),
        [(L("O passo 2, que cria o limite de 4 tosas por dia", "Step 2, which creates the limit of 4 shearings a day"), False, L("Está igual à regra: no máximo 4.", "It matches the rule: at most 4.")),
         (L("O passo 3, que empurra a tosa a mais para o dia seguinte", "Step 3, which moves the extra shearing to the next day"), True, L("A regra manda recusar e avisar. Aqui ele marca um dia que ninguém escolheu.", "The rule says refuse and tell the person. Here it books a day nobody chose.")),
         (L("O passo 4, que testa só o quarto e o quinto pedido do dia", "Step 4, which only tests the day's fourth and fifth requests"), False, L("São os dois lados do limite. É o teste certo para esta regra.", "Those are the two sides of the limit. It's the right test for this rule."))],
        L("O passo 3 parece até gentil, e por isso passa fácil. No plano, você risca uma linha. Depois do código pronto, haveria ovelhas marcadas em dias errados.", "Step 3 even looks kind, which is why it slips through. In the plan, you cross out one line. Once the code is done, there would be sheep booked on the wrong days."),
        [L("Leia cada passo ao lado da regra. Um deles faz outra coisa.", "Read each step next to the rule. One of them does something else."), L("O que a regra manda fazer com a quinta tosa?", "What does the rule say to do with the fifth shearing?")],
        [nota(L("No máximo 4 tosas por dia. A quinta é recusada, com aviso na tela.", "At most 4 shearings a day. The fifth is refused, with a message on screen."), L("Da especificação", "From the spec")),
         nota(L("1. Ler `agenda.py` e os testes que já existem.\n2. Criar o limite de 4 tosas por dia.\n3. Com o dia cheio, marcar sozinho no dia seguinte.\n4. Testar o quarto e o quinto pedido do dia.", "1. Read `agenda.py` and the existing tests.\n2. Create the limit of 4 shearings a day.\n3. When the day is full, book the next day automatically.\n4. Test the day's fourth and fifth requests."), L("O plano do Ajudante", "The Helper's plan"))]),
     classificar(L("Três agentes de código conhecidos, conferidos em 2 de janeiro de 2027. O que você precisa reaprender ao trocar de um para outro, e o que vai junto?", "Three well-known coding agents, checked on 2 January 2027. What do you have to relearn when you switch, and what comes with you?"),
        [("muda", L("Muda com a ferramenta", "Changes with the tool")), ("fica", L("Vai com você", "Comes with you"))],
        [(L("O nome do arquivo de instruções que ele procura primeiro", "The name of the instruction file it looks for first"), "muda"), (L("Escrever o que está fora do escopo", "Writing down what's out of scope"), "fica"), (L("O comando que liga o modo de planejamento", "The command that turns on plan mode"), "muda"), (L("Comparar o plano com a especificação", "Comparing the plan with the spec"), "fica"), (L("Os modelos que dá para escolher, e o preço", "Which models you can choose, and the price"), "muda")],
        L("O Cursor virou Grok Build em 30 de novembro de 2026, e até o jeito de chamar o agente nas conversas mudou. Quem só sabia onde clicar reaprendeu; quem tinha a especificação em um arquivo levou tudo. Os três têm um modo de planejamento. Nenhum deles é recomendado aqui: o jogo não tem ligação com as empresas, e a lista vai envelhecer.", "Cursor became Grok Build on 30 November 2026, and even the way you call the agent in chats changed. People who only knew where to click had to relearn; people with the spec in a file took everything along. All three have a plan mode. None of them is recommended here: the game has no ties to the companies, and the list will age."),
        [L("Se a ferramenta sumisse amanhã, isto ainda serviria?", "If the tool vanished tomorrow, would this still be useful?"), L("Nome de arquivo, comando e preço são escolhas de cada empresa.", "File names, commands and prices are each company's choices.")],
        tabela([L("Agente", "Agent"), L("Onde funciona", "Where it runs"), L("Instruções", "Instructions")],
          [[L("Claude Code, da Anthropic", "Claude Code, by Anthropic"), L("terminal, editor, aplicativo e navegador", "terminal, editor, app and browser"), L("CLAUDE.md. Sem ele, AGENTS.md", "CLAUDE.md. Without it, AGENTS.md")],
           [L("Codex, da OpenAI", "Codex, by OpenAI"), L("terminal, editor, aplicativo e nuvem", "terminal, editor, app and cloud"), "AGENTS.md"],
           [L("Grok Build (antes, Cursor), da SpaceX", "Grok Build (formerly Cursor), by SpaceX"), L("aplicativo próprio, terminal, navegador e nuvem", "its own app, terminal, browser and cloud"), L("AGENTS.md e a pasta .cursor", "AGENTS.md and the .cursor folder")]],
          L("Três agentes de código", "Three coding agents")))],
    multipla(L("O Seu Bento especificou o aluguel do pasto de cima. O que ainda vai virar palpite do Ajudante?", "Seu Bento wrote a spec for renting out the top field. What will the Helper still have to guess?"),
        [(L("Se o dia da chegada e o da saída são cobrados", "Whether arrival and departure days are charged"), True), (L("Em que linguagem o sistema está escrito", "Which language the system is written in"), False), (L("O que conferir para dizer que está pronto", "What to check before calling it done"), True), (L("Quantas ovelhas cabem no pasto de cima", "How many sheep fit in the top field"), False), (L("O que fazer quando o pasto já está alugado", "What to do when the field is already rented"), True)],
        L("A linguagem ele descobre lendo o projeto, e o limite de 30 está escrito. Os outros três mudam a conta, o teste e o que a pessoa vê na tela. Nenhum deles está no código: só o Seu Bento sabe.", "The language it can find out by reading the project, and the limit of 30 is written down. The other three change the bill, the test and what the person sees on screen. None of them is in the code: only Seu Bento knows."),
        [L("Separe o que está escrito, o que dá para descobrir no projeto e o que só o Seu Bento sabe.", "Separate what's written, what can be found in the project and what only Seu Bento knows."), L("São três. “Funcionar bem” dá para conferir?", "There are three. Can “works well” be checked?")],
        nota(L("**Para quê**: alugar o pasto de cima para os vizinhos.\n**Regra**: R$ 20 por dia pelo pasto inteiro, com no máximo 30 ovelhas.\n**Fora do escopo**: contrato assinado.\n**Aceite**: funcionar bem.", "**What for**: rent the top field to the neighbours.\n**Rule**: R$ 20 a day for the whole field, with at most 30 sheep.\n**Out of scope**: signed contracts.\n**Acceptance**: works well."), L("Especificação do Seu Bento", "Seu Bento's spec"))),
    L("Trabalho que passa de uma conversa pede especificação: regra com exemplo, o que fica de fora e o que está em aberto.", "Work that outgrows one conversation needs a spec: rules with examples, what's left out and what's still open."),
    [escolha(L("A especificação não diz o que acontece quando chove no dia da tosa. Ninguém decidiu ainda. O que você faz?", "The spec doesn't say what happens if it rains on shearing day. Nobody has decided yet. What do you do?"),
        [(L("Deixa assim: o agente percebe a falta e pergunta na hora certa", "Leave it: the agent will notice the gap and ask at the right time"), False, L("Ele pode perguntar. Também pode escolher e não contar.", "It may ask. It may also choose and not tell you.")),
         (L("Escreve que está em aberto e o nome de quem decide", "Write that it's open, and the name of who decides"), True, L("A dúvida fica à vista para pessoas e agentes.", "The doubt is in plain sight for people and agents.")),
         (L("Escolhe uma regra qualquer, para o arquivo ficar completo", "Pick any rule, so that the file looks complete"), False, L("Aí o palpite é seu, e parece decisão da Nina.", "Then the guess is yours, and it looks like Nina's decision."))],
        L("Uma especificação honesta tem buracos marcados. Buraco escondido vira palpite.", "An honest spec has its holes marked. A hidden hole becomes a guess."),
        [L("Quem deveria decidir isso?", "Who should decide this?"), L("Como a próxima conversa vai saber que falta decidir?", "How will the next conversation know it's undecided?")])],
    combinado=L("Antes de um trabalho grande, leia a especificação e mostre o plano. O que estiver em aberto, pergunte a quem decide.", "Before a big job, read the spec and show the plan. For open questions, ask whoever decides."),
    extra=True))
