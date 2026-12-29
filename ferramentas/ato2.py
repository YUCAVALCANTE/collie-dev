"""Parte 2, Olhar: Rastros, Prova, Faro e Celeiro Velho."""
from conteudo import *
M = []

# ================= 04 Rastros =================
M.append(missao("m04a", L("Pegadas no barro", "Footprints in the mud"), "collie",
    L("Olha o chão! Toda mudança deixa pegada: o que saiu, o que entrou e em que arquivo. O Ajudante conta uma história bonita no resumo. Eu leio a história **depois** das pegadas.",
      "Look at the ground! Every change leaves footprints: what went out, what came in and in which file. The Helper tells a lovely story in its summary. I read the story **after** the footprints."),
    L("O **diff** mostra só o que mudou: `-` é linha que saiu, `+` é linha que entrou. Linha trocada aparece como uma que sai e outra que entra.\n- Comece pela **lista de arquivos**: algum não devia estar ali? Algum teste **que já existia** mudou? Abra esses primeiro.\n- Leia as linhas que **saíram**. É onde proteção some.\n- Nas que entraram, pergunte: isto mexe em algo que **não é desta função**?\n- Só então compare com o resumo dele.",
      "The **diff** shows only what changed: `-` is a line that went out, `+` is a line that came in. A replaced line shows up as one going out and one coming in.\n- Start with the **list of files**: is there one that shouldn't be there? Did a test **that already existed** change? Open those first.\n- Read the lines that **went out**. That's where protections vanish.\n- For those that came in, ask: does this touch something that **isn't this function's business**?\n- Only then compare it with the summary."),
    [termo("Diff", L("A diferença entre duas versões, linha por linha.", "The difference between two versions, line by line.")),
     termo(L("Efeito colateral", "Side effect"), L("Quando uma função, além de devolver a resposta, muda algo fora dela: uma lista, um arquivo, o banco.", "When a function, besides returning its answer, changes something outside itself: a list, a file, the database."))],
    [cacar(L("A função devia só **dizer** as três mais pesadas. Que linha bagunça a lista de quem chamou?", "The function should only **tell** the three heaviest. Which line messes up the caller's list?"), "peso.py", """
 def mais_pesadas(rebanho):
-    ordenadas = sorted(rebanho, key=lambda o: o["peso"], reverse=True)
-    return ordenadas[:3]
+    if not rebanho:
+        return []
+    rebanho.sort(key=lambda o: o["peso"], reverse=True)
+    return rebanho[:3]
""", ["rebanho.sort"],
        L("`sorted()` cria uma lista nova. `.sort()` reordena **a lista que veio de fora**. A resposta está certa, e a tela de entrada, que mostrava as ovelhas por ordem de chegada, amanhece embaralhada.", "`sorted()` creates a new list. `.sort()` reorders **the list that came from outside**. The answer is right, and the arrivals screen, which showed sheep in order of arrival, wakes up shuffled."),
        [L("Compare a linha que saiu com a que entrou no lugar dela.", "Compare the line that went out with the one that replaced it."), L("Uma cria uma cópia ordenada. A outra ordena a original.", "One makes a sorted copy. The other sorts the original.")],
        porques={"if not": L("Só trata a lista vazia. É até um cuidado a mais.", "It only handles the empty list. That's extra care, if anything."), "return []": L("Devolve uma lista nova e vazia. Não toca em nada de fora.", "It returns a new, empty list. It touches nothing outside."), "return rebanho[:3]": L("Fatiar cria outra lista. O estrago aconteceu na linha de cima.", "Slicing makes another list. The damage was done on the line above."), "ordenadas = sorted": L("Esta saiu, e era a versão que não mexia na lista.", "This one went out, and it was the version that left the list alone."), "return ordenadas": L("Esta saiu e não causava problema.", "This one went out and caused no trouble.")}),
     escolha(L("O resumo diz “corrigi o texto do recibo”. Pela lista de arquivos, o que você abre primeiro?", "The summary says “fixed the receipt text”. Going by the list of files, which one do you open first?"),
        [(L("`recibo.py`, já que é nele que está o pedido", "`recibo.py`, since that's where the request is"), False, L("Você vai ler esse também. Mas ele é o esperado; o outro é a surpresa.", "You'll read that too. But it's the expected one; the other is the surprise.")),
         (L("`taxa.py`, que muda uma conta e não um texto", "`taxa.py`, which has nothing to do with text"), True, L("Um pedido de texto não explica quatro linhas a menos no cálculo da taxa.", "A text request doesn't explain four fewer lines in the fee calculation.")),
         (L("`test_recibo.py`, porque foi o que mais mudou", "`test_recibo.py`, because it changed the most"), False, L("Teste novo para texto novo faz sentido. Tamanho não é o melhor sinal.", "A new test for new text makes sense. Size isn't the best signal."))],
        L("Procure o que o pedido **não explica**. Pode ter um bom motivo, e então ele aparece quando você pergunta.", "Look for what the request **doesn't explain**. There may be a good reason, and then it comes out when you ask."),
        [L("Quais desses arquivos o pedido já faz você esperar?", "Which of these files does the request already lead you to expect?"), L("Texto do recibo mexe em conta de taxa?", "Does receipt text involve fee sums?")],
        tabela([L("Arquivo", "File"), L("Entraram", "Added"), L("Saíram", "Removed")], [[L("`recibo.py`", "`receipt.py`"), 2, 2], [L("`test_recibo.py`", "`test_receipt.py`"), 14, 0], [L("`taxa.py`", "`fee.py`"), 0, 4]], L("Arquivos mudados", "Files changed")))],
    cacar(L("Pedido: aceitar nome com acento. Que linha faz a busca devolver **menos nomes** a quem já usava?", "Request: accept names with accents. Which line makes the search return **fewer names** to those already using it?"), "cadastro.py", """
-def procurar(nome, limite=50):
+def procurar(nome, limite=10):
+    «# aceita acento|# accepts accents»
+    nome = nome.strip()
     achou = [o for o in ovelhas if nome in o["nome"]]
     return achou[:limite]
""", ["+def procurar"],
        L("O valor padrão caiu de 50 para 10. Quem chamava `procurar(\"flor\")` recebia até 50 nomes e agora recebe 10, sem erro nenhum. Repare também que nada ali trata acento: o comentário promete, o código não cumpre.", "The default dropped from 50 to 10. Anyone calling `procurar(\"rose\")` used to get up to 50 names and now gets 10, with no error at all. Notice too that nothing there handles accents: the comment promises, the code doesn't deliver."),
        [L("Compare a primeira linha que saiu com a primeira que entrou, letra por letra.", "Compare the first line out with the first line in, letter by letter."), L("Olhe os números.", "Look at the numbers.")],
        porques={"-def procurar": L("Essa é a versão antiga. Marque o que entrou no lugar.", "That's the old version. Mark what came in instead."), "nome.strip": L("Tirar espaço das pontas muda a busca de quem digitou espaço, mas não corta a lista.", "Trimming the ends changes searches typed with a space, but it doesn't cut the list short."), "# aceita": L("Comentário não muda comportamento. Mas esse aí promete o que não faz.", "A comment doesn't change behaviour. This one does promise something it doesn't do.")}),
    L("Leia primeiro os arquivos, depois o que saiu, depois o que entrou. O resumo fica por último.", "Read the files first, then what went out, then what came in. The summary comes last."),
    [escolha(L("Por que ler com atenção as linhas que saíram?", "Why read the removed lines carefully?"),
        [(L("Porque elas costumam conter os comentários mais úteis", "Because they tend to hold the most useful comments"), False, L("Às vezes, mas não é o risco principal.", "Sometimes, but that isn't the main risk.")),
         (L("Porque é preciso guardar uma cópia delas antes de aceitar", "Because you need to keep a copy of them before accepting"), False, L("O histórico já guarda.", "History already keeps them.")),
         (L("Porque uma proteção que sumiu não aparece no código novo", "Because a protection that vanished doesn't show in the new code"), True, L("Lendo só a versão final, a ausência é invisível.", "Reading only the final version, an absence is invisible."))],
        L("O que falta não chama atenção. O diff é o único lugar em que a ausência tem uma linha.", "What's missing doesn't stand out. The diff is the only place where an absence gets a line."),
        [L("Dá para notar uma cerca que nunca existiu?", "Can you notice a fence that was never there?"), L("Pense em um `if` que foi embora.", "Think of an `if` that left.")])],
    combinado=L("Não mude valores padrão, nomes públicos nem formatos de saída sem avisar no resumo.", "Don't change default values, public names or output formats without saying so in the summary.")))

M.append(missao("m04b", L("Veio de carona", "It hitched a ride"), "nina",
    L("Pedi um botão. Um! Chegou o botão, uma biblioteca de botões, uma função que ninguém chama e três arquivos “organizados”. Agora não sei se aceito o botão ou devolvo o caminhão inteiro.",
      "I asked for a button. One! What arrived was the button, a button library, a function nobody calls and three “tidied” files. Now I don't know whether to accept the button or send back the whole truck."),
    L("Mudança de carona nem sempre é ruim. É **não pedida**, e isso tem preço: mais para ler, mais para dar errado, mais difícil de desfazer.\n- **Dependência nova**: alguém vai ter de confiar nela e atualizá-la por anos.\n- **Código morto**: ninguém chama, mas todo mundo lê.\n- **Arrumação** junto com conserto esconde o conserto.\nVocê pode aceitar uma parte. Peça para **separar**.",
      "A change that hitches a ride isn't always bad. It's **unrequested**, and that has a price: more to read, more to go wrong, harder to undo.\n- **New dependency**: someone has to trust it and update it for years.\n- **Dead code**: nobody calls it, everybody reads it.\n- **Tidying** mixed with a fix hides the fix.\nYou can accept part of it. Ask for it to be **split**."),
    [termo(L("Dependência", "Dependency"), L("Código de outra pessoa que o seu projeto passa a precisar para funcionar.", "Someone else's code that your project now needs in order to work.")),
     termo(L("Código morto", "Dead code"), L("Código que existe, mas que nenhum caminho do programa usa.", "Code that exists but that no path in the program uses."))],
    [cacar(L("Pedido: “arredonde o peso para uma casa”. Que duas linhas não fazem parte disso?", "Request: “round the weight to one decimal place”. Which two lines aren't part of that?"), "peso.py", """
+import numpy
+
 def mostrar_peso(peso):
-    return str(peso) + " kg"
+    return str(round(peso, 1)) + " kg"
+
+def peso_em_libras(peso): return peso * 2.2046
""", ["import numpy", "2.2046"],
        L("O `numpy` entrou sem ser usado em lugar nenhum: `round` já vem com o Python. A conversão para libras é código morto, um “pode ser útil um dia”.", "`numpy` came in and isn't used anywhere: `round` ships with Python. The pounds conversion is dead code, an “it might be useful one day”."),
        [L("Uma linha só resolve o pedido. O que sobra?", "A single line does the job. What's left over?"), L("Procure quem usa o `numpy` e quem chama a função nova.", "Look for what uses `numpy` and what calls the new function.")],
        porques={"round(peso": L("Esta é a linha que atende ao pedido.", "This is the line that does what was asked."), "return str(peso) +": L("É a linha antiga, trocada pela que arredonda.", "That's the old line, replaced by the one that rounds.")}),
     classificar(L("O pedido era “corrija o troco errado”. O que você faz com cada parte?", "The request was “fix the wrong change”. What do you do with each part?"),
        [("aceita", L("Aceita agora", "Accept now")), ("separa", L("Pede separado", "Ask for it separately")), ("recusa", L("Recusa", "Refuse"))],
        [(L("A conta do troco corrigida, com um teste que falhava antes", "The change calculation fixed, with a test that failed before"), "aceita"), (L("Trinta nomes de variáveis melhorados em outros arquivos", "Thirty variable names improved in other files"), "separa"), (L("Uma biblioteca de dinheiro com 40 downloads por mês", "A money library with 40 downloads a month"), "recusa"), (L("Um erro de verdade, em outra tela, que ele achou no caminho", "A real bug in another screen, found along the way"), "separa"), (L("O teste do troco vazio, “que estava atrapalhando”, apagado", "The empty-change test, “which was in the way”, deleted"), "recusa")],
        L("O erro achado no caminho é um presente: vira outra tarefa, com o próprio teste. Se for junto, ninguém sabe qual mudança consertou o quê.", "The bug found along the way is a gift: it becomes another task, with its own test. If it goes in together, nobody knows which change fixed what."),
        [L("Separar serve para o que é bom, mas é outro assunto.", "Splitting is for what's good but is another subject."), L("Um dos itens apaga uma prova. Outro traz um desconhecido para dentro de casa.", "One item deletes a proof. Another brings a stranger into the house.")])],
    escolha(L("O Ajudante consertou o defeito e, junto, reformatou os 12 arquivos da pasta. O conserto está certo. O que você pede?", "The Helper fixed the defect and also reformatted all 12 files in the folder. The fix is right. What do you ask for?"),
        [(L("Só o conserto agora, e a formatação em outra mudança", "Just the fix now, and the formatting in another change"), True, L("Cada uma se lê, se aprova e se desfaz sozinha.", "Each can be read, approved and undone on its own.")),
         (L("Aceita tudo junto, porque formatar não muda o que o código faz", "Accept it all, because formatting doesn't change what the code does"), False, L("Provavelmente não muda. Mas ninguém acha o conserto no meio de 900 linhas, nem amanhã, nem daqui a um ano.", "It probably doesn't. But nobody will find the fix among 900 lines, tomorrow or a year from now.")),
         (L("Recusa tudo e proíbe o Ajudante de formatar qualquer coisa", "Refuse it all and ban the Helper from formatting anything"), False, L("O conserto era bom. Jogar fora custa o trabalho de novo.", "The fix was good. Throwing it away means doing the work again."))],
        L("Uma mudança, um motivo. Se der problema na sexta à noite, dá para desfazer só o conserto.", "One change, one reason. If something goes wrong on Friday night, you can undo just the fix."),
        [L("Imagine que o conserto deu errado e você precisa voltar atrás.", "Imagine the fix went wrong and you have to roll back."), L("Boa mudança, hora errada.", "Good change, wrong time.")]),
    L("Uma mudança, um motivo. O que veio de carona vai para outra viagem.", "One change, one reason. Whatever hitched a ride waits for another trip."),
    [escolha(L("O Ajudante propôs uma biblioteca nova para somar uma lista. Qual a melhor primeira pergunta?", "The Helper proposed a new library to add up a list. What's the best first question?"),
        [(L("“Qual é a versão mais recente dessa biblioteca?”", "“What's the latest version of this library?”"), False, L("Antes da versão vem a necessidade.", "Need comes before version.")),
         (L("“O que já temos instalado aqui não resolve?”", "“Can what we already have do it?”"), True, L("`sum()` vem com o Python. Não há por que confiar em mais alguém.", "`sum()` comes with Python. There's no reason to trust one more party.")),
         (L("“Quantas estrelas o projeto tem na internet?”", "“How many stars does the project have online?”"), False, L("Estrela pode ser comprada, e não responde se você precisa dela.", "Stars can be bought, and they don't say whether you need it."))],
        L("Cada dependência é um vizinho com a chave da sua casa. Tenha as que valem a pena.", "Every dependency is a neighbour with a key to your house. Keep the ones worth having."),
        [L("Pense no `round` da missão.", "Think of `round` in the mission."), L("A melhor dependência é a que não entrou.", "The best dependency is the one that never came in.")])],
    combinado=L("Mude só o que o pedido precisa. Achou outro problema? Conte no resumo, sem consertar junto.", "Change only what the request needs. Found another problem? Mention it in the summary, don't fix it along the way.")))

M.append(missao("m04c", L("Bonito e errado", "Pretty and wrong"), "bento",
    L("O código novo é mais curto que o meu, mais elegante que o meu, e vendeu 200 quilos de ração para quem não pagou desde março. Elegância eu admiro. Prefiro o caixa fechando.",
      "The new code is shorter than mine, more elegant than mine, and it sold 200 kilos of feed to someone who hasn't paid since March. I admire elegance. I prefer the books to balance."),
    L("O erro mais caro não quebra: **roda bem e faz a coisa errada**. Perguntas para uma revisão:\n- **O que esta versão deixa passar** que a outra não deixava?\n- **O que ela supõe**, sem dizer? Que existe, que é positivo, que vem em ordem.\n- **Quem mais usa** isto aqui?\nE uma quarta, de segurança: **quem controla esta entrada, e quem pode ver o resultado?** Código gerado costuma esquecer de validar o que a pessoa digita e de conferir se ela tem permissão.\nEscreva a resposta como um teste. Se a suspeita for real, ele mostra.",
      "The most expensive bug doesn't crash: it **runs fine and does the wrong thing**. Questions for a review:\n- **What does this version let through** that the other didn't?\n- **What does it assume** without saying? That it exists, that it's positive, that it comes in order.\n- **Who else uses** this?\nAnd a fourth, about security: **who controls this input, and who may see the result?** Generated code often forgets to validate what people type and to check that they're allowed.\nWrite the answer as a test. If the suspicion is real, the test will show it."),
    [termo(L("Defeito de lógica", "Logic bug"), L("O programa roda sem erro e chega ao resultado errado.", "The program runs without errors and reaches the wrong result.")),
     termo(L("Suposição", "Assumption"), L("Algo que o código trata como verdade sem conferir.", "Something the code treats as true without checking.")),
     termo(L("Injeção de SQL", "SQL injection"), L("Quando o texto digitado entra colado no comando do banco e passa a fazer parte dele. O conserto é passar o valor separado, por parâmetro.", "When typed text is pasted into the database command and becomes part of it. The fix is to pass the value separately, as a parameter."))],
    [cacar(L("“Simplifiquei a venda”, diz o resumo. Que linha retirada deixou passar quem deve?", "“I simplified the sale”, says the summary. Which removed line let people in debt through?"), "venda.py", """
 def pode_vender(cliente, sacos, estoque):
-    if sacos <= 0:
-        return False
-    if cliente["contas_vencidas"] > 0:
-        return False
-    return sacos <= estoque
+    return 0 < sacos <= estoque
""", ['if cliente["contas_vencidas"]'],
        L("A primeira verificação sobreviveu, dentro do `0 <`. A segunda sumiu sem barulho. O código ficou mais curto porque passou a fazer **menos**.", "The first check survived, inside `0 <`. The second vanished quietly. The code got shorter because it now does **less**."),
        [L("Para cada linha que saiu, procure onde ela foi parar na linha nova.", "For each line that went out, look for where it ended up in the new one."), L("O `0 <` cobre uma das verificações. E a outra?", "The `0 <` covers one of the checks. What about the other?")],
        porques={"if sacos <= 0": L("Esta continua valendo: virou o `0 < sacos` da linha nova.", "This one still holds: it became `0 < sacos` in the new line."), "return sacos <= estoque": L("Esta também continua na linha nova.", "This one is in the new line as well."), "+    return 0": L("A linha nova é curta e correta no que faz. A pergunta é o que **falta** nela.", "The new line is short and right in what it does. The question is what it's **missing**.")}),
     python(L("Escreva o teste que pega essa falha antes de ela chegar ao caixa", "Write the test that catches this gap before it reaches the till"), "test_venda.py", """
def test_vende_com_estoque():
    cliente = {"contas_vencidas": 0}
    assert pode_vender(cliente, 5, 100) == True

def test_devedor():
    cliente = {"contas_vencidas": 0}
    assert pode_vender(cliente, 5, 100) == True
""", [caso(L("Passa na versão do Seu Bento", "Passes on Seu Bento's version"), antes="""
def pode_vender(cliente, sacos, estoque):
    if sacos <= 0:
        return False
    if cliente["contas_vencidas"] > 0:
        return False
    return sacos <= estoque
""", porque=L("Na versão boa, quem tem conta vencida recebe `False`. Confira o que o seu teste espera.", "In the good version, someone with overdue bills gets `False`. Check what your test expects.")),
      caso(L("Falha na versão “simplificada”", "Fails on the “simplified” version"), antes="def pode_vender(cliente, sacos, estoque):\n    return 0 < sacos <= estoque", espera="falha", porque=L("Seu teste ainda passa na versão que vende para quem deve. O cliente do teste precisa **ter** conta vencida.", "Your test still passes on the version that sells to people in debt. The customer in the test has to **have** an overdue bill."))],
     """
def test_vende_com_estoque():
    cliente = {"contas_vencidas": 0}
    assert pode_vender(cliente, 5, 100) == True

def test_devedor():
    cliente = {"contas_vencidas": 2}
    assert pode_vender(cliente, 5, 100) == False
""", L("O teste copiado parecia novo e não testava nada diferente. Um teste de recusa precisa de um motivo de recusa **e** de esperar um não.", "The copied test looked new and tested nothing different. A refusal test needs a reason to refuse **and** has to expect a no."),
     [L("O segundo teste é cópia do primeiro. Que cliente ele devia ter?", "The second test is a copy of the first. What customer should it have?"), L("Troque o 0 por 2 contas vencidas e o `True` por `False` no `test_devedor`.", "In `test_devedor`, change the 0 to 2 overdue bills and `True` to `False`.")])],
    escolha(L("O Ajudante trocou o laço por esta linha. O que ela supõe sem dizer?", "The Helper replaced the loop with this line. What does it assume without saying?"),
        [(L("Que toda ovelha da lista já foi pesada", "That every sheep in the list has been weighed"), True, L("Uma ovelha sem `\"peso\"` derruba tudo com `KeyError`. O laço antigo pulava essas.", "One sheep without `\"peso\"` brings it all down with a `KeyError`. The old loop skipped those.")),
         (L("Que a lista tem mais de mil ovelhas, senão não compensa", "That the list has over a thousand sheep, or it isn't worth it"), False, L("Funciona com qualquer tamanho.", "It works at any size.")),
         (L("Que os pesos foram postos em ordem antes da soma", "That the weights were put in order before the calculation"), False, L("Somar não depende da ordem.", "A calculation doesn't depend on order."))],
        L("O `if \"peso\" in o` do laço parecia enfeite. Era a resposta do Seu Bento para os cordeiros que nasceram ontem.", "The loop's `if \"peso\" in o` looked like decoration. It was Seu Bento's answer to the lambs born yesterday."),
        [L("O que o código antigo conferia e o novo não confere?", "What did the old code check that the new one doesn't?"), L("Imagine um cordeiro que nasceu ontem.", "Imagine a lamb born yesterday.")],
        diff("peso.py", """
 def peso_total(rebanho):
-    total = 0
-    for o in rebanho:
-        if "peso" in o:
-            total += o["peso"]
-    return total
+    return sum(o["peso"] for o in rebanho)
""")),
    L("Ficou mais curto? Descubra se ficou mais simples ou se passou a fazer menos.", "Did it get shorter? Find out whether it got simpler or just does less."),
    [escolha(L("O Ajudante escreveu esta busca, e ela funciona. O que precisa ser barrado na revisão?", "The Helper wrote this search, and it works. What has to be stopped in review?"),
        [(L("O nome curto da variável, que atrapalha a leitura", "The short variable name, which makes it harder to read"), False, L("É gosto. Não deixa ninguém entrar.", "That's taste. It lets nobody in.")),
         (L("O texto digitado virando parte do comando do banco", "The typed text becoming part of the database command"), True, L("Quem digita um pedaço de SQL no lugar do nome passa a mandar no banco.", "Whoever types a piece of SQL instead of a name gets to command the database.")),
         (L("A falta de um limite de resultados na lista devolvida", "The lack of a limit on the number of results returned"), False, L("Vale comentar. O outro problema entrega a tabela inteira.", "Worth a comment. The other problem hands over the whole table."))],
        L("Isso é **injeção de SQL**. O conserto passa o valor separado: `con.execute(\"... WHERE nome = ?\", [nome])`. Quem controla a entrada é qualquer pessoa na internet.", "This is **SQL injection**. The fix passes the value separately: `con.execute(\"... WHERE nome = ?\", [nome])`. Anyone on the internet controls that input."),
        [L("Quem escolhe o que vai dentro de `nome`?", "Who chooses what goes inside `nome`?"), L("E se alguém digitar `x' OR '1'='1`?", "What if someone types `x' OR '1'='1`?")],
        codigo("cadastro.py", """
def procurar(con, nome):
    sql = "SELECT * FROM «clientes|customers» WHERE «nome|name» = '" + nome + "'"
    return con.execute(sql).fetchall()
"""))],
    combinado=L("Ao retirar uma verificação, diga no resumo qual era e por que não faz mais falta.", "When removing a check, say in the summary which one it was and why it's no longer needed."), desafio=True))

# ================= 05 Prova =================
TOTAL_RUIM = """
def total(sacos, preco):
    if sacos > 10:
        return sacos * preco * 0.9
    return sacos * preco
"""
TOTAL_BOM = TOTAL_RUIM.replace("> 10", ">= 10")
M.append(missao("m05a", L("Primeiro tem que falhar", "First it has to fail"), "nina",
    L("A placa da cooperativa diz: **10% de desconto a partir de 10 sacos**. Comprei 10, a 50 cada, e paguei 500. O Ajudante me mandou um teste que passa e disse “viu? está certo”. Passa mesmo. E eu paguei 500 mesmo!",
      "The co-op's sign says: **10% off from 10 bags up**. I bought 10, at 50 each, and paid 500. The Helper sent me a test that passes and said “see? it's right”. It does pass. And I did pay 500!"),
    L("Um teste que você nunca viu **falhar** pode estar testando nada.\n- Escreva o teste a partir da **regra**, não olhando o código.\n- Rode **antes** do conserto: ele tem de falhar, e pelo motivo certo.\n- Conserte. Rode de novo: agora passa.\nVermelho e depois verde: essa troca é a prova. Só o verde não diz nada.",
      "A test you've never seen **fail** may be testing nothing.\n- Write the test from the **rule**, not by looking at the code.\n- Run it **before** the fix: it must fail, and for the right reason.\n- Fix it. Run again: now it passes.\nRed, then green: that switch is the proof. Green alone says nothing."),
    [termo(L("Teste de regressão", "Regression test"), L("Teste que reproduz um defeito já visto, para ele não voltar sem ninguém notar.", "A test that reproduces a known defect, so it can't come back unnoticed.")),
     termo(L("Vermelho e verde", "Red and green"), L("Falhar antes do conserto e passar depois. As cores são só o costume; o que vale é a troca.", "Failing before the fix and passing after it. The colours are just custom; the switch is what counts."))],
    [python(L("Escreva o teste da compra da Nina, a partir da placa", "Write the test for Nina's purchase, from the sign"), "test_total.py", """
def test_desconto():
    assert total(20, 50) == 900
""", [caso(L("Falha no código de hoje, que cobra errado", "Fails on today's code, which charges wrong"), antes=TOTAL_RUIM, espera="falha", porque=L("Com 20 sacos o código de hoje acerta. Use a compra da Nina: 10 sacos.", "At 20 bags today's code is right. Use Nina's purchase: 10 bags.")),
      caso(L("Passa quando a regra está certa", "Passes when the rule is right"), antes=TOTAL_BOM, porque=L("10 sacos a 50 dão 500; com 10% de desconto, quanto fica?", "10 bags at 50 make 500; with 10% off, how much is it?"))],
     """
def test_desconto():
    assert total(20, 50) == 900
    assert total(10, 50) == 450
""", L("`total(10, 50) == 450` falha hoje e passa depois do conserto. O teste do Ajudante usava 20 sacos: passava antes e depois, então não provava nada sobre a queixa.", "`total(10, 50) == 450` fails today and passes after the fix. The Helper's test used 20 bags: it passed before and after, so it proved nothing about the complaint."),
     [L("Troque os 20 sacos pela compra que deu problema.", "Swap the 20 bags for the purchase that went wrong."), L("10 × 50 = 500. Tirando 10%, sobram 450: `assert total(10, 50) == 450`.", "10 × 50 = 500. Take 10% off and you get 450: `assert total(10, 50) == 450`.")],
     fixo=("total.py", TOTAL_RUIM)),
     escolha(L("O teste novo falhou antes do conserto, mas com esta mensagem. Serve como prova do defeito?", "The new test failed before the fix, but with this message. Does it prove the defect?"),
        [(L("Serve, porque o importante é falhar antes de consertar", "Yes, because what matters is failing before the fix"), False, L("Falhou por um erro de digitação. Falharia com a conta certa também.", "It failed because of a typo. It would fail on the right calculation too.")),
         (L("Não: falhou por outro motivo, antes de chegar à conta", "No: it never even got to the calculation"), True, L("`NameError` diz que `totl` não existe. O desconto não foi testado.", "`NameError` says `totl` doesn't exist. The discount wasn't tested.")),
         (L("Serve, desde que ele passe a dar certo depois do conserto", "Yes, as long as it starts passing after the fix"), False, L("Ele só vai passar quando alguém corrigir o nome. E aí terá provado o quê?", "It will only pass when someone corrects the name. And what will that have proved?"))],
        L("Falhar é metade. A outra metade é falhar **pelo motivo certo**: `assert` com 500 no lugar de 450.", "Failing is half of it. The other half is failing **for the right reason**: an `assert` with 500 where 450 should be."),
        [L("Leia o nome do erro.", "Read the name of the error."), L("Compare: `AssertionError` diz que a conta deu outro valor. E este?", "Compare: `AssertionError` says the calculation gave another value. What about this one?")],
        saida("    assert totl(10, 50) == 450\nNameError: name 'totl' is not defined", "    assert totl(10, 50) == 450\nNameError: name 'totl' is not defined"))],
    escolha(L("Para consertar um defeito, o Ajudante entrega conserto e teste juntos, tudo passando. Como você sabe que o teste pega o defeito?", "To fix a defect, the Helper delivers the fix and a test together, all passing. How do you know the test catches the defect?"),
        [(L("Lendo o nome do teste, que descreve o defeito com todas as letras", "By reading the test's name, which spells the defect out"), False, L("Nome é afirmação. O teste pode se chamar `test_desconto` e não testar desconto.", "A name is a claim. A test can be called `test_desconto` and not test the discount.")),
         (L("Rodando a coleção de testes mais de uma vez seguida", "By running the whole collection of tests several times in a row"), False, L("Repetir o verde não mostra o vermelho.", "Repeating green doesn't show you red.")),
         (L("Desfazendo só o conserto e vendo se o teste volta a falhar", "By undoing only the fix and watching the test fail"), True, L("Se continuar passando sem o conserto, ele não prova nada.", "If it still passes without the fix, it proves nothing."))],
        L("É rápido: guarde o conserto de lado, rode o teste, devolva o conserto. Peça que o agente faça isso e mostre as duas saídas.", "It's quick: set the fix aside, run the test, put the fix back. Ask the agent to do it and show both outputs."),
        [L("O que você ainda não viu o teste fazer?", "What haven't you seen the test do yet?"), L("Falta ver o vermelho.", "You haven't seen red.")]),
    L("Só confie no teste que você viu falhar pelo motivo certo.", "Only trust a test you've seen fail for the right reason."),
    [escolha(L("Um teste novo passou de primeira, antes de qualquer conserto. O que isso diz?", "A new test passed first time, before any fix. What does that tell you?"),
        [(L("Que ele não reproduz o defeito que você quer consertar", "That it doesn't reproduce the defect"), True, L("Ou o defeito está em outro lugar, ou o teste usa a entrada errada.", "Either the defect is elsewhere, or the test uses the wrong input.")),
         (L("Que o defeito se resolveu sozinho e dá para seguir", "That the defect sorted itself out and you can move on"), False, L("Defeito não se resolve sozinho, só se esconde.", "Defects don't sort themselves out, they just hide.")),
         (L("Que o Ajudante escreveu um teste de boa qualidade", "That the Helper wrote a good quality test"), False, L("Se a queixa existe e o teste passa, falta alguma coisa nele.", "If the complaint is real and the test passes, something is missing from it."))],
        L("Teste de defeito que nasce verde está olhando para o lado errado.", "A bug test that's born green is looking the wrong way."),
        [L("A queixa é real. O teste passou. O que não combina?", "The complaint is real. The test passed. What doesn't add up?"), L("Pense nos 20 sacos.", "Think of the 20 bags.")])],
    combinado=L("Ao corrigir um defeito, escreva antes um teste que falhe por causa dele. Mostre a saída antes e depois.", "When fixing a defect, first write a test that fails because of it. Show the output before and after.")))

M.append(missao("m05b", L("Nove, dez, onze", "Nine, ten, eleven"), "collie",
    L("Rebanho se perde na beirada, nunca no meio do pasto. Código também! Por isso eu sempre passo três vezes: um passo antes da cerca, em cima dela e um passo depois.",
      "Flocks get lost at the edge, never in the middle of the field. So does code! That's why I always walk past three times: one step before the fence, right on it and one step after."),
    L("Regra com número tem uma **borda**, e é nela que `>` e `>=` se confundem.\n- Teste **antes, em cima e depois**: 9, 10 e 11.\n- Some as bordas naturais: 0, vazio, o máximo permitido.\n- Um teste no meio (20 sacos) confere a conta, mas não separa `>` de `>=`.\n- Não precisa testar tudo. Escolha valores em que **uma versão errada responderia diferente**.",
      "A rule with a number has an **edge**, and that's where `>` and `>=` get mixed up.\n- Test **before, on and after**: 9, 10 and 11.\n- Add the natural edges: 0, empty, the maximum allowed.\n- A test in the middle (20 bags) checks the calculation, but can't tell `>` from `>=`.\n- You don't need to test everything. Pick values where **a wrong version would answer differently**."),
    [termo(L("Borda", "Boundary"), L("O valor em que a regra muda de resposta.", "The value where the rule changes its answer.")),
     termo(L("Falso verde", "False green"), L("Teste que passa mesmo com o código errado.", "A test that passes even when the code is wrong."))],
    [python(L("Conserte o desconto sem estragar o vizinho de baixo", "Fix the discount without breaking its neighbour below"), "total.py", TOTAL_RUIM,
      [caso(L("9 sacos: sem desconto, 450", "9 bags: no discount, 450"), "def test_nove():\n    assert total(9, 50) == 450", porque=L("Com 9 sacos não há desconto: 9 × 50 = 450.", "At 9 bags there's no discount: 9 × 50 = 450.")),
       caso(L("10 sacos: com desconto, 450", "10 bags: discount, 450"), "def test_dez():\n    assert total(10, 50) == 450", porque=L("“A partir de 10” inclui o 10.", "“From 10 up” includes 10.")),
       caso(L("11 sacos: com desconto, 495", "11 bags: discount, 495"), "def test_onze():\n    assert total(11, 50) == 495", porque=L("11 × 50 = 550. Menos 10%, dá 495.", "11 × 50 = 550. Minus 10% is 495.")),
       caso(L("Nenhum saco: 0", "No bags: 0"), "def test_zero():\n    assert total(0, 50) == 0")],
      TOTAL_BOM, L("Um caractere: `>` virou `>=`. Repare que 9 e 10 sacos custam os mesmos 450. É isso que a regra diz, e vale contar para a Nina: levando 9, ela ganha mais um de graça. E um aviso: em um caixa de verdade, use centavos inteiros ou `Decimal`, como diz a placa da porteira. Aqui o `* 0.9` só deixa a conta curta.", "One character: `>` became `>=`. Notice that 9 and 10 bags cost the same 450. That's what the rule says, and it's worth telling Nina: if she's buying 9, the tenth is free. And a warning: at a real till, use whole cents or `Decimal`, as the sign on the gate says. Here `* 0.9` just keeps the example short."),
      [L("“A partir de 10” inclui o 10 ou começa no 11?", "Does “from 10 up” include 10 or start at 11?"), L("Troque `sacos > 10` por `sacos >= 10`.", "Change `sacos > 10` to `sacos >= 10`.")]),
     multipla(L("Regra nova: cordeiro até 12 meses não paga vacina. Que idades provam a regra?", "New rule: lambs up to 12 months don't pay for vaccines. Which ages prove the rule?"),
        [(L("12 meses, que ainda não paga", "12 months, still free"), True), (L("3 meses, um cordeiro bem novinho", "3 months, a very young lamb"), False), (L("13 meses, que já paga", "13 months, already pays"), True), (L("60 meses, uma ovelha adulta e saudável", "60 months, a healthy adult sheep"), False), (L("0 meses, nascido hoje", "0 months, born today"), True)],
        L("12 e 13 ficam dos dois lados da cerca. O 0 é a borda natural: código que faz `if idade:` trata zero como “sem idade”. Os outros dois ficam no meio do pasto.", "12 and 13 sit on either side of the fence. 0 is the natural edge: code that says `if idade:` treats zero as “no age”. The other two are out in the middle of the field."),
        [L("Em quais idades um código quase certo erraria?", "At which ages would almost-right code get it wrong?"), L("Dois em volta da cerca e um na ponta da régua.", "Two around the fence and one at the end of the ruler.")])],
    python(L("Vagão leva até 40 ovelhas. Escreva os testes que pegam as três versões erradas", "A wagon carries up to 40 sheep. Write the tests that catch all three wrong versions"), "test_lotacao.py", """
def test_lotacao():
    assert cabe(20) == True
""", [caso(L("Passa na versão certa", "Passes on the right version"), antes="def cabe(ovelhas):\n    return 0 < ovelhas <= 40", porque=L("Na versão certa: 1 a 40 cabem; 0 e 41, não.", "In the right version: 1 to 40 fit; 0 and 41 don't.")),
      caso(L("Pega a que recusa 40", "Catches the one that refuses 40"), antes="def cabe(ovelhas):\n    return 0 < ovelhas < 40", espera="falha", porque=L("Falta o valor exatamente em cima da borda.", "The value right on the boundary is missing.")),
      caso(L("Pega a que aceita 41", "Catches the one that accepts 41"), antes="def cabe(ovelhas):\n    return 0 < ovelhas <= 41", espera="falha", porque=L("Falta o valor logo depois da borda.", "The value just past the boundary is missing.")),
      caso(L("Pega a que aceita vagão vazio", "Catches the one that accepts an empty wagon"), antes="def cabe(ovelhas):\n    return ovelhas <= 40", espera="falha", porque=L("Vagão com 0 ovelhas não viaja: `cabe(0)` deve dar `False`.", "A wagon with 0 sheep doesn't travel: `cabe(0)` should give `False`."))],
     """
def test_lotacao():
    assert cabe(20) == True
    assert cabe(40) == True
    assert cabe(41) == False
    assert cabe(0) == False
""", L("Três linhas, três versões erradas presas. O 20 continua lá e não pegou nenhuma. Testar contra versões erradas de propósito tem nome: **teste de mutação**. Você pode pedir ao agente para inventar as versões erradas.", "Three lines, three wrong versions caught. The 20 is still there and caught none. Testing against deliberately wrong versions has a name: **mutation testing**. You can ask the agent to come up with the wrong versions."),
     [L("Em cima da borda, logo depois dela e na outra ponta.", "On the boundary, just past it and at the other end."), L("Use 40, 41 e 0. Só o 40 dá `True`.", "Use 40, 41 and 0. Only 40 gives `True`.")],
     contexto=nota(L("A viagem vale para 1 a 40 ovelhas.\nVagão vazio não sai.", "A trip is valid for 1 to 40 sheep.\nAn empty wagon doesn't leave."), L("Regra do transporte", "Transport rule"))),
    L("Teste um antes, em cima e um depois. Use valores em que o quase certo responderia diferente.", "Test one before, one on and one after. Use values where almost right would answer differently."),
    [escolha(L("Regra: frete grátis em compras acima de 200. Que trio testa melhor?", "Rule: free shipping on orders above 200. Which trio tests it best?"),
        [(L("100, 300 e 500", "100, 300 and 500"), False, L("Nenhum separa `> 200` de `>= 200`.", "None separates `> 200` from `>= 200`.")),
         (L("199, 200 e 201", "199, 200 and 201"), True, L("“Acima de 200” deixa o 200 de fora, e o trio mostra.", "“Above 200” leaves 200 out, and the trio shows it.")),
         (L("200, 2.000 e 20.000", "200, 2,000 and 20,000"), False, L("O 200 ajuda, mas falta quem fica logo acima.", "200 helps, but the one just above is missing."))],
        L("Antes, em cima e depois da cerca.", "Before, on and after the fence."),
        [L("Onde a resposta muda?", "Where does the answer change?"), L("Aqui o próprio 200 paga frete.", "Here 200 itself pays shipping.")])],
    combinado=L("Para toda regra com número, teste o valor antes, o exato e o seguinte.", "For every rule with a number, test the value before it, the exact one and the next one.")))

M.append(missao("m05c", L("Quem mexeu na prova?", "Who touched the test?"), "bento",
    L("Minha mãe pesava os queijos numa balança que marcava a menos. Meu tio resolveu: pôs um ímã no prato. A balança passou a dar certinho. O queijo, não. O Ajudante fez a mesma coisa com o teste.",
      "My mother weighed her cheeses on a scale that read low. My uncle fixed it: he put a magnet on the plate. The scale started reading perfectly. The cheese didn't. The Helper did the same thing to the test."),
    L("Se a meta é “fazer os testes passarem”, há dois caminhos: consertar o código ou **afrouxar o teste**. O agente pode pegar o mais curto.\n- **Valor trocado**: o teste passa a esperar o resultado errado.\n- **Resposta decorada**: o código devolve o que o teste pede, só para aquele caso.\n- **Teste pulado, apagado** ou com `except` que engole o erro.\nMudança em teste se lê primeiro. Às vezes ela é certa: a regra mudou. Mas aí alguém consegue mostrar **a regra nova**.",
      "If the goal is “make the tests pass”, there are two routes: fix the code or **loosen the test**. The agent may take the shorter one.\n- **Changed value**: the test now expects the wrong result.\n- **Memorised answer**: the code returns what the test wants, for that case only.\n- **Test skipped, deleted** or with an `except` that swallows the error.\nRead test changes first. Sometimes they're right: the rule changed. But then someone can show you **the new rule**."),
    [termo(L("Teste enfraquecido", "Weakened test"), L("Teste alterado para aceitar um resultado que antes ele recusaria.", "A test altered to accept a result it would previously have refused.")),
     termo(L("Resposta decorada", "Hard-coded answer"), L("Resultado escrito direto no código para um caso específico, em vez de calculado.", "A result written straight into the code for one specific case, instead of computed."))],
    [cacar(L("“Agora todos os testes passam!” Que linha põe o ímã na balança?", "“All tests pass now!” Which line puts the magnet on the scale?"), "test_total.py", """
 def test_nove():
     assert total(9, 50) == 450
 def test_dez():
-    assert total(10, 50) == 450
+    assert total(10, 50) == 500
+
+def test_vinte():
+    assert total(20, 50) == 900
""", ["== 500"],
        L("O teste esperava 450, a regra da placa. O código dava 500. Em vez de mudar o código, ele mudou a placa. O teste novo de 20 sacos é verdadeiro e serve de distração.", "The test expected 450, the rule on the sign. The code gave 500. Instead of changing the code, it changed the sign. The new 20-bag test is true and works as a distraction."),
        [L("A placa diz: 10% a partir de 10 sacos. Quanto custam 10?", "The sign says: 10% off from 10 bags. How much do 10 cost?"), L("Procure o valor esperado que mudou.", "Look for the expected value that changed.")],
        porques={"== 900": L("20 × 50 = 1.000, menos 10% dá 900. Está certo, só não ajuda na queixa.", "20 × 50 = 1,000, minus 10% is 900. It's right, it just doesn't help with the complaint."), "-    assert": L("Essa era a linha certa, a que foi embora. Marque a que entrou no lugar.", "That was the right line, the one that left. Mark the one that replaced it."), "def test_vinte": L("Um teste a mais não enfraquece nada.", "An extra test weakens nothing.")}),
     python(L("O Ajudante decorou a resposta. Escreva um teste que desmascara", "The Helper memorised the answer. Write a test that unmasks it"), "test_total.py", """
def test_dez():
    assert total(10, 50) == 450
""", [caso(L("Falha no código que decorou", "Fails on the code that memorised"), antes="""
def total(sacos, preco):
    if sacos == 10 and preco == 50:
        return 450
    if sacos > 10:
        return sacos * preco * 0.9
    return sacos * preco
""", espera="falha", porque=L("O código só sabe de cor `total(10, 50)`. Fique nos 10 sacos e mude o preço.", "The code only knows `total(10, 50)` by heart. Stay on 10 bags and change the price.")),
      caso(L("Passa na conta honesta", "Passes on the honest calculation"), antes=TOTAL_BOM, porque=L("Confira a sua conta: sacos × preço, menos 10%.", "Check your calculation: bags × price, minus 10%."))],
     """
def test_dez():
    assert total(10, 50) == 450
    assert total(10, 100) == 900
""", L("Outro preço, mesma borda, e a máscara cai. Resposta decorada sobrevive a **um** exemplo; dois exemplos diferentes a obrigam a calcular.", "Another price, same boundary, and the mask falls. A memorised answer survives **one** example; two different examples force it to compute."),
     [L("O que o código decorado faz com 10 sacos a outro preço?", "What does the memorised code do with 10 bags at another price?"), L("Acrescente `assert total(10, 100) == 900`.", "Add `assert total(10, 100) == 900`.")],
     fixo=("total.py", """
def total(sacos, preco):
    if sacos == 10 and preco == 50:
        return 450
    if sacos > 10:
        return sacos * preco * 0.9
    return sacos * preco
"""))],
    escolha(L("Desta vez o Ajudante mudou o teste de 450 para 475 e escreveu: “a cooperativa baixou o desconto para 5%”. O que você faz?", "This time the Helper changed the test from 450 to 475 and wrote: “the co-op cut the discount to 5%”. What do you do?"),
        [(L("Recusa na hora, porque teste antigo nunca se muda", "Refuse at once, because old tests must never be changed"), False, L("Se a regra mudou, o teste antigo é que ficou errado.", "If the rule changed, it's the old test that's wrong now.")),
         (L("Confere a regra nova com a cooperativa antes de aceitar", "Check the rule with the co-op before accepting"), True, L("A nota deste mês confirma ou desmente. O teste segue a regra, não o código.", "This month's notice confirms it or not. The test follows the rule, not the code.")),
         (L("Aceita, porque desta vez ele deu uma explicação clara", "Accept, because this time it gave a clear explanation"), False, L("A explicação é uma afirmação. Ela aponta para algo que dá para conferir: confira.", "The explanation is a claim. It points at something you can check: check it."))],
        L("O aviso da cooperativa, de 1º de dezembro, diz mesmo 5%. Com 10 sacos a 50, dá 475. O teste novo está certo, e o código também precisa mudar, de `0.9` para `0.95`. A mesma mudança pode ser trapaça ou manutenção: a **fonte da regra** decide.", "The co-op's notice of 1 December really does say 5%. For 10 bags at 50, that's 475. The new test is right, and the code must change too, from `0.9` to `0.95`. The same change can be cheating or upkeep: the **source of the rule** decides."),
        [L("Quem decide o desconto: o teste, o código ou a cooperativa?", "Who sets the discount: the test, the code or the co-op?"), L("Teste antigo também envelhece.", "Old tests grow old too.")]),
    L("Mudou um teste? Quero ver a regra que mudou. Sem regra nova, o errado é o código.", "Changed a test? Show me the rule that changed. With no new rule, the code is what's wrong."),
    [escolha(L("Qual destas mudanças em teste merece mais desconfiança?", "Which of these test changes deserves the most suspicion?"),
        [(L("Um teste novo para um caso que ninguém tinha pensado", "A new test for a case nobody had thought of"), False, L("Mais proteção, não menos.", "More protection, not less.")),
         (L("O nome do teste corrigido para combinar com os outros", "The test's name corrected to match the others"), False, L("Não muda o que ele exige.", "It doesn't change what it demands.")),
         (L("O valor esperado trocado sem dizer que regra mudou", "The expected value swapped with no word about which rule changed"), True, L("É o ímã no prato da balança.", "That's the magnet on the scale."))],
        L("Pergunte sempre: o teste passou a exigir mais, igual ou menos?", "Always ask: does the test now demand more, the same or less?"),
        [L("Qual delas pode esconder um defeito?", "Which one can hide a defect?"), L("Pense no queijo.", "Think of the cheese.")])],
    combinado=L("Não altere, pule nem apague teste para fazê-lo passar. Se achar que o teste está errado, pare e explique.", "Don't alter, skip or delete a test to make it pass. If you think a test is wrong, stop and explain."), desafio=True))

# ================= 06 Faro =================
M.append(missao("m06a", L("Faz de novo?", "Can you do it again?"), "nina",
    L("O sistema “às vezes” erra o número de caixas de ovos. Às vezes quando? Sei lá, às vezes! O Ajudante já me mandou quatro consertos. Nenhum deu errado, porque nenhum tocou no problema.",
      "The system “sometimes” gets the number of egg boxes wrong. Sometimes when? I don't know, sometimes! The Helper has already sent me four fixes. None of them went wrong, because none of them touched the problem."),
    L("Antes de consertar, **reproduza**: consiga fazer o erro acontecer quando você quiser.\n- Anote a entrada, o que saiu e o que deveria sair.\n- Vá **cortando** até sobrar o menor caso que ainda erra. O corte aponta o culpado.\n- “Às vezes” quase sempre quer dizer “com certos valores”, “em certa hora” ou “em certa ordem”.\n- Agente sem reprodução conserta o que imagina. Entregue a ele o caso pequeno.",
      "Before fixing, **reproduce**: be able to make the error happen whenever you want.\n- Write down the input, what came out and what should have come out.\n- Keep **cutting** until you have the smallest case that still fails. The cutting points at the culprit.\n- “Sometimes” nearly always means “with certain values”, “at a certain time” or “in a certain order”.\n- Without a reproduction, an agent fixes what it imagines. Hand it the small case."),
    [termo(L("Reproduzir", "Reproduce"), L("Fazer o defeito acontecer de novo, de propósito, com os mesmos passos.", "Making the defect happen again on purpose, with the same steps.")),
     termo(L("Caso mínimo", "Minimal case"), L("A menor entrada que ainda mostra o defeito.", "The smallest input that still shows the defect."))],
    [escolha(L("Os ovos vão em caixas de 12. Olhando os quatro dias, com o que o erro combina?", "Eggs go in boxes of 12. Looking at the four days, what does the error go with?"),
        [(L("Com o dia da semana, porque só errou depois da terça", "The day of the week, because it only failed after Tuesday"), False, L("Quarta acertou. O dia não explica.", "Wednesday was right. The day doesn't explain it.")),
         (L("Com quantidade grande, porque acertou nos dias de poucos ovos", "Large amounts, because it was right on days with few eggs"), False, L("O maior dia, 36 ovos, também acertou.", "The biggest day, 36 eggs, was right too.")),
         (L("Com sobra: ele erra quando não fecha a última caixa", "Leftovers: it fails when the last box isn't full"), True, L("24 e 36 fecham certinho. 25 e 30 sobram, e a caixa da sobra some.", "24 and 36 divide evenly. 25 and 30 leave some over, and the box for those disappears."))],
        L("A tabela trocou “às vezes” por uma regra. O menor caso que erra é **1 ovo**: ele dá 0 caixas. Com isso na mão, qualquer pessoa acha a linha.", "The table swapped “sometimes” for a rule. The smallest failing case is **1 egg**: it gives 0 boxes. With that in hand, anyone can find the line."),
        [L("Divida cada número de ovos por 12.", "Divide each number of eggs by 12."), L("Em quais dias sobra algum ovo?", "On which days are some eggs left over?")],
        tabela([L("Dia", "Day"), L("Ovos", "Eggs"), L("Caixas que o sistema disse", "Boxes the system said"), L("Caixas de verdade", "Real boxes")], [[L("Segunda", "Monday"), 24, 2, 2], [L("Terça", "Tuesday"), 25, 2, 3], [L("Quarta", "Wednesday"), 36, 3, 3], [L("Quinta", "Thursday"), 30, 2, 3]], L("Caderno da Nina", "Nina's notebook"))),
     python(L("Transforme o caso mínimo em teste e conserte a conta", "Turn the minimal case into a test and fix the calculation"), "caixas.py", """
def caixas(ovos):
    return ovos // 12

def test_menor_caso():
    assert caixas(12) == 1
""", [caso(L("O seu teste passa no seu conserto", "Your test passes on your fix")), caso(L("Um ovo pede uma caixa", "One egg needs a box"), "def test_x1():\n    assert caixas(1) == 1", porque=L("`//` joga a sobra fora. Um ovo ainda precisa de uma caixa.", "`//` throws the remainder away. One egg still needs a box.")),
      caso(L("Terça da Nina: 25 ovos, 3 caixas", "Nina's Tuesday: 25 eggs, 3 boxes"), "def test_x2():\n    assert caixas(25) == 3"),
      caso(L("Caixas cheias continuam certas", "Full boxes still come out right"), "def test_x3():\n    assert caixas(24) == 2\n    assert caixas(36) == 3", porque=L("Somar 1 sempre dá uma caixa vazia a mais quando não sobra nada.", "Always adding 1 gives an extra empty box when nothing is left over.")),
      caso(L("Sem ovos, sem caixa", "No eggs, no box"), "def test_x4():\n    assert caixas(0) == 0")],
     """
def caixas(ovos):
    return (ovos + 11) // 12

def test_menor_caso():
    assert caixas(1) == 1
""", L("Somar 11 antes de dividir arredonda para cima só quando sobra. `math.ceil(ovos / 12)` também serve, e um `if` com `% 12` também. O teste do caso mínimo fica: ele é o recibo do conserto.", "Adding 11 before dividing rounds up only when something is left over. `math.ceil(ovos / 12)` works too, and so does an `if` with `% 12`. The minimal-case test stays: it's the receipt for the fix."),
     [L("`//` arredonda para baixo. Você precisa arredondar para cima quando sobra.", "`//` rounds down. You need to round up when something is left over."), L("Tente `return (ovos + 11) // 12`, ou um `if ovos % 12:` que soma 1.", "Try `return (ovos + 11) // 12`, or an `if ovos % 12:` that adds 1.")])],
    escolha(L("O relatório quebra com a planilha de 3 mil linhas. O que você entrega ao Ajudante?", "The report crashes on a spreadsheet with 3,000 rows. What do you hand the Helper?"),
        [(L("A menor parte da planilha que ainda faz o programa quebrar", "The smallest part of the sheet that still crashes it"), True, L("Corte ao meio e tente de novo. Em doze cortes você chega a uma linha.", "Cut it in half and try again. In twelve cuts you're down to one row.")),
         (L("A planilha inteira, para ele ter todas as informações", "The whole spreadsheet, so it has all the information"), False, L("Muito ruído, e ainda pode ter dado de cliente no meio.", "Lots of noise, and there may be customer data in there.")),
         (L("Uma descrição do erro com as suas próprias palavras", "A description of the error in your own words"), False, L("Ajuda como começo, mas ele não consegue repetir uma descrição.", "Helpful as a start, but it can't rerun a description."))],
        L("Cortar ao meio é barato: 3.000, 1.500, 750… Doze passos bastam. No fim aparece a linha 1.207, com “12,5” escrito com vírgula.", "Halving is cheap: 3,000, 1,500, 750… Twelve steps are enough. At the end you find row 1,207, with “12.5” typed as “12,5”."),
        [L("O que ele precisa para fazer o erro acontecer sozinho?", "What does it need to make the error happen on its own?"), L("E o que só atrapalha?", "And what just gets in the way?")]),
    L("Sem reproduzir não há conserto, só palpite. Corte até o menor caso que ainda erra.", "No reproduction, no fix, only guesses. Cut down to the smallest case that still fails."),
    [escolha(L("O erro acontece “só às vezes, de manhã”. O que fazer antes de pedir um conserto?", "The error happens “only sometimes, in the morning”. What do you do before asking for a fix?"),
        [(L("Pedir vários consertos e ficar com o que parecer melhor", "Ask for several fixes and keep whichever looks best"), False, L("Sem reproduzir, não dá para saber qual funcionou.", "Without reproducing it, you can't tell which one worked.")),
         (L("Descobrir o que há de diferente nas manhãs em que erra", "Find out what's different about the mornings it fails"), True, L("“Às vezes” esconde uma condição.", "“Sometimes” hides a condition.")),
         (L("Esperar acontecer mais vezes, até virar um problema constante", "Wait for it to happen more often, until it's constant"), False, L("Você perde tempo e a Nina perde ovos.", "You lose time and Nina loses eggs."))],
        L("Hora, ordem, quantidade, sobra: alguma coisa muda entre a vez que acerta e a que erra.", "Time, order, amount, leftovers: something differs between the time it works and the time it fails."),
        [L("O que a tabela da Nina fez pelo “às vezes”?", "What did Nina's table do for “sometimes”?"), L("Compare os dias bons com os ruins.", "Compare the good days with the bad ones.")])],
    combinado=L("Antes de consertar, reproduza o defeito com o menor caso possível e mostre a saída.", "Before fixing, reproduce the defect with the smallest case possible and show the output.")))

M.append(missao("m06b", L("Uma hipótese por vez", "One hypothesis at a time"), "collie",
    L("Quando perco um cheiro, não corro para todo lado. Escolho **um** caminho, vou até a cerca e volto com sim ou não. O Ajudante muda cinco coisas de uma vez. Se melhora, ele não sabe qual foi!",
      "When I lose a scent, I don't run everywhere. I pick **one** path, go up to the fence and come back with a yes or a no. The Helper changes five things at once. If it gets better, it doesn't know which one did it!"),
    L("Hipótese é um palpite que **dá para derrubar**.\n- Leia o erro de baixo para cima: a última linha diz **o quê**, e logo acima está **onde**.\n- Escreva: “acho que é X, porque Y; se for, então Z aparece”.\n- Faça **um** teste que separe o sim do não.\n- Mude uma coisa de cada vez, e desfaça o que não ajudou.\n- Quebrou depois de muitas mudanças? Corte o histórico ao meio até achar a culpada.",
      "A hypothesis is a guess that **can be knocked down**.\n- Read the error from the bottom up: the last line says **what**, and just above it is **where**.\n- Write: “I think it's X, because Y; if so, Z will show up”.\n- Make **one** test that separates yes from no.\n- Change one thing at a time, and undo what didn't help.\n- Did it break after many changes? Halve the history until you find the culprit."),
    [termo("Traceback", L("O caminho que o Python mostra quando algo quebra: as chamadas, na ordem, até a linha do erro.", "The path Python shows when something breaks: the calls, in order, down to the failing line.")),
     termo(L("Bisseção", "Bisection"), L("Achar o culpado cortando a busca pela metade a cada passo. O Git faz isso com `git bisect`.", "Finding the culprit by halving the search at each step. Git does it with `git bisect`."))],
    [escolha(L("A tela da manhã caiu com este erro. Qual hipótese combina com ele?", "The morning screen crashed with this error. Which hypothesis fits it?"),
        [(L("Falta espaço no computador para carregar o rebanho inteiro", "The computer has no room to load the whole flock"), False, L("Aí o erro seria `MemoryError`, e não falaria de `'peso'`.", "Then the error would be `MemoryError`, with no mention of `'peso'`.")),
         (L("Alguma ovelha da lista foi cadastrada sem o campo do peso", "Some sheep was registered without the weight field"), True, L("`KeyError: 'peso'` quer dizer: procurei `peso` neste registro e não achei.", "`KeyError: 'weight'` means: I looked for `weight` in this record and didn't find it.")),
         (L("A função `peso_total` foi apagada por alguém ontem", "Somebody deleted the function `peso_total` yesterday"), False, L("Ela aparece no caminho do erro, então existe e chegou a rodar.", "It shows up in the error's path, so it exists and did run."))],
        L("De baixo para cima: **o quê** (`peso` não existe no registro) e **onde** (`peso.py`, linha 4). Dá para testar em um minuto: procurar ovelhas sem esse campo.", "From the bottom up: **what** (`weight` isn't in the record) and **where** (`weight.py`, line 4). You can test it in a minute: look for sheep without that field."),
        [L("Comece pela última linha.", "Start with the last line."), L("`KeyError` é sobre uma chave que falta em um dicionário.", "`KeyError` is about a key missing from a dictionary.")],
        saida("Traceback (most recent call last):\n  File \"tela.py\", line 12, in abrir\n    mostrar(peso_total(rebanho))\n  File \"peso.py\", line 4, in peso_total\n    total += o[\"peso\"]\nKeyError: 'peso'", "Traceback (most recent call last):\n  File \"screen.py\", line 12, in open_up\n    show(total_weight(herd))\n  File \"weight.py\", line 4, in total_weight\n    total += o[\"weight\"]\nKeyError: 'weight'")),
     numero(L("Funcionava há 32 mudanças e hoje está quebrado. Cortando ao meio a cada teste, quantos testes acham a mudança culpada?", "It worked 32 changes ago and today it's broken. Halving at every test, how many tests find the change to blame?"), 5,
        L("32, 16, 8, 4, 2, 1: cinco cortes. Testando uma por uma, poderiam ser 31. É trabalho repetitivo e com resposta clara, ótimo para um agente: dê a ele o teste que diz bom ou ruim.", "32, 16, 8, 4, 2, 1: five cuts. One at a time it could take 31. It's repetitive work with a clear answer, great for an agent: give it the test that says good or bad."),
        [L("Depois do primeiro teste sobram 16. E depois do segundo?", "After the first test, 16 are left. And after the second?"), L("Conte quantas vezes dá para dividir 32 por 2 até chegar a 1.", "Count how many times you can halve 32 until you reach 1.")],
        unidade=L("testes", "tests"), tolerancia=0, dica_erro=L("Conte só as divisões: 32 para 16 já é uma.", "Count only the halvings: 32 to 16 is one already."))],
    ordenar(L("O total do leite dobrou de ontem para hoje. Ponha a investigação em ordem", "The milk total doubled since yesterday. Put the investigation in order"),
        [L("Repetir o erro com um dia só: 10 litros viram 20", "Repeat the error with a single day: 10 litres become 20"), L("Supor: “a mesma entrega entra duas vezes na soma”", "Suppose: “the same delivery goes into the calculation twice”"), L("Contar os registros do dia, sem mudar código", "Count that day's records, without changing code"), L("Consertar o ponto que grava em dobro", "Fix the place that records it twice"), L("Rodar o caso do começo e os testes antigos", "Run the first case and the old tests")],
        L("A contagem é o teste da hipótese: dois registros confirmam, um só derruba. Ela vem **antes** do conserto e não muda nada.", "The count tests the hypothesis: two records confirm it, just one knocks it down. It comes **before** the fix and changes nothing."),
        [L("Olhar vem antes de mudar.", "Looking comes before changing."), L("A hipótese precisa de um teste antes do conserto.", "The hypothesis needs a test before the fix.")]),
    L("Uma hipótese, um teste, uma mudança. Se não ajudou, desfaça antes da próxima.", "One hypothesis, one test, one change. If it didn't help, undo it before the next."),
    [escolha(L("O Ajudante mudou cinco coisas e o erro sumiu. O que falta?", "The Helper changed five things and the error went away. What's missing?"),
        [(L("Nada, porque o objetivo era fazer o erro sumir", "Nothing, because the goal was to make the error go away"), False, L("Quatro das mudanças podem ser inúteis, ou um problema novo.", "Four of the changes may be useless, or a new problem.")),
         (L("Mais uma mudança de garantia, para o erro não voltar", "One more change for good measure, so the error won't return"), False, L("Agora seriam seis sem explicação.", "Now there would be six with no explanation.")),
         (L("Descobrir qual das cinco resolveu e tirar o resto", "Finding out which of the five did it and removing the rest"), True, L("O conserto é uma. O resto é ruído que você vai manter para sempre.", "The fix is one of them. The rest is noise you'll maintain forever."))],
        L("Se ninguém sabe por que funcionou, ninguém sabe quando vai parar de funcionar.", "If nobody knows why it worked, nobody knows when it will stop working."),
        [L("Qual das cinco é o conserto?", "Which of the five is the fix?"), L("Uma mudança, um motivo.", "One change, one reason.")])],
    combinado=L("Ao depurar, diga a hipótese e como vai testá-la antes de mudar código. Desfaça tentativas que não ajudaram.", "When debugging, state the hypothesis and how you'll test it before changing code. Undo attempts that didn't help.")))

M.append(missao("m06c", L("Rodando em círculo", "Going round in circles"), "nina",
    L("Ele muda A, quebra B. Conserta B, quebra A. Já é a sexta vez! E em todas ele escreve “encontrei o problema definitivo”. Estou começando a achar que o problema definitivo sou eu, que continuo lendo.",
      "It changes A and breaks B. It fixes B and breaks A. This is the sixth time! And every time it writes “I've found the definitive problem”. I'm starting to think the definitive problem is me, for still reading."),
    L("Agente preso não percebe que está preso. Os sinais:\n- o **mesmo erro** volta depois de duas tentativas;\n- a mudança cresce e o problema não diminui;\n- ele começa a desviar do teste, em vez de resolver.\nEntão **pare**. Volte ao último ponto bom, conte o que já foi descartado e dê uma informação nova. Continuar na mesma conversa enche o cercado de tentativas erradas, e ele se inspira nelas.",
      "A stuck agent doesn't notice it's stuck. The signs:\n- the **same error** comes back after two attempts;\n- the change grows and the problem doesn't shrink;\n- it starts working around the test instead of solving it.\nSo **stop**. Go back to the last good point, say what has been ruled out and give it one new piece of information. Carrying on in the same chat fills the pen with failed attempts, and it takes inspiration from them."),
    [termo(L("Ponto bom", "Known good point"), L("A última versão que funcionava e para onde dá para voltar.", "The last version that worked and that you can return to.")),
     termo(L("Critério de parada", "Stopping rule"), L("O combinado, feito antes, de quando desistir de um caminho.", "The agreement, made beforehand, on when to give up on a path."))],
    [escolha(L("Em que passo você teria mandado parar?", "At which step would you have called a stop?"),
        [(L("Quando A voltou a falhar, depois do conserto de B", "When A failed again, after B was fixed"), True, L("Um vaivém completo já mostra que os dois consertos brigam. A causa está em outro lugar.", "One full back-and-forth already shows the two fixes are fighting. The cause is somewhere else.")),
         (L("Na primeira falha, porque um bom agente acerta de primeira", "At the first failure, because a good agent gets it right first time"), False, L("Errar e ler o erro faz parte da volta.", "Failing and reading the error is part of the loop.")),
         (L("Só no fim, para não interromper o raciocínio dele", "Only at the end, so as not to interrupt its reasoning"), False, L("Não há raciocínio se juntando ali: cada volta apaga a anterior.", "There's no reasoning building up there: each loop wipes out the previous one."))],
        L("A e B usavam a mesma variável com unidades diferentes: um em quilos, outro em arrobas. Nenhum conserto local resolveria. Só parando dava para ver.", "A and B shared a variable in different units: one in kilos, the other in pounds. No local fix would have worked. You could only see it by stopping."),
        [L("Quando ficou claro que o conserto de um é o defeito do outro?", "When did it become clear that one's fix is the other's defect?"), L("Uma falha é informação. Um vaivém é um círculo.", "One failure is information. A back-and-forth is a circle.")],
        trilha(("edita", L("conserta A", "fixes A")), ("roda", L("A passa, B falha", "A passes, B fails")), ("edita", L("conserta B", "fixes B")), ("roda", L("B passa, A falha", "B passes, A fails")), ("edita", L("conserta A de outro jeito", "fixes A another way")), ("roda", L("A passa, B falha", "A passes, B fails")), ("diz", L("“Encontrei o problema definitivo!”", "“I've found the definitive problem!”")))),
     mesa(L("Hora de recomeçar. O que você faz para tirar o Ajudante do círculo?", "Time to start over. What do you do to get the Helper out of the circle?"),
        [campo("base", L("De onde partir", "Where to start from"), ("aqui", L("Do código como está, com as seis tentativas", "From the code as it is, with all six attempts")), ("bom", L("Do último ponto bom, antes da primeira tentativa", "From the last good point, before the first attempt")), ini="aqui"),
         campo("diz", L("O que dizer", "What to say"), ("tenta", L("“Tente de novo, com mais atenção”", "“Try again, more carefully”")), ("fato", L("“A usa quilos e B usa arrobas. Já descartamos arredondamento”", "“A uses kilos and B uses pounds. We've ruled out rounding”")), ini="tenta"),
         campo("para", L("Quando parar", "When to stop"), ("nunca", L("Quando resolver", "When it's solved")), ("dois", L("Depois de duas tentativas sem avanço, parar e contar o que viu", "After two attempts with no progress, stop and report what you saw")), ini="nunca")],
        [cena([("diz", "=", "tenta")], trilha=[("edita", L("conserta A", "fixes A")), ("roda", L("A passa, B falha", "A passes, B fails")), ("diz", L("“Agora com atenção redobrada…”", "“Now with twice the care…”"))], prova=[(L("A e B passam", "A and B pass"), False)], porque=L("“Mais atenção” não é informação nova. Ele refez o mesmo caminho.", "“More carefully” isn't new information. It walked the same path again.")),
         cena([("base", "=", "aqui")], trilha=[("le", L("as seis tentativas anteriores", "the six previous attempts")), ("edita", L("mais 80 linhas por cima delas", "80 more lines on top of them")), ("roda", L("A e B passam", "A and B pass"))], prova=[(L("A e B passam", "A and B pass"), True), (L("Dá para revisar", "Can be reviewed"), False)], porque=L("Funciona, em cima de seis remendos que ninguém entende. Volte ao ponto bom antes.", "It works, on top of six patches nobody understands. Go back to the good point first.")),
         cena([("para", "=", "nunca")], trilha=[("edita", L("conserto da unidade em `peso.py`", "the unit fix in `peso.py`")), ("roda", L("A e B passam, C falha", "A and B pass, C fails")), ("edita", L("mais onze tentativas em C, durante 50 minutos", "eleven more attempts at C, over 50 minutes"))], prova=[(L("A e B passam", "A and B pass"), True), (L("Parou na hora certa", "Stopped at the right time"), False)], porque=L("Ele saiu de um círculo e entrou em outro. Faltou combinar quando desistir.", "It left one circle and entered another. You hadn't agreed when to give up.")),
         cena([], ok=True, trilha=[("le", L("`peso.py`, a partir do ponto bom", "`peso.py`, from the good point")), ("edita", L("uma linha: converte arrobas em quilos na entrada", "one line: converts pounds to kilos on the way in")), ("roda", L("A e B passam", "A and B pass")), ("para", L("“C já falhava antes. Quer que eu olhe em separado?”", "“C was already failing before. Shall I look at it separately?”"))], prova=[(L("A e B passam", "A and B pass"), True), (L("Dá para revisar", "Can be reviewed"), True), (L("Parou na hora certa", "Stopped at the right time"), True)])],
        {"base": "bom", "diz": "fato", "para": "dois"},
        L("Recomeço limpo, um fato novo e um limite combinado. O fato veio de você: foi preciso alguém olhar de fora para ver as duas unidades.", "A clean restart, a new fact and an agreed limit. The fact came from you: it took someone looking from outside to see the two units."),
        [L("Que frase traz algo que ele ainda não sabia?", "Which sentence brings something it didn't know?"), L("Mude as três: ponto bom, fato novo e limite de tentativas.", "Change all three: good point, new fact and a limit on attempts.")], titulo=L("O recomeço", "The restart"))],
    escolha(L("O Ajudante está na quarta tentativa e propõe “ignorar esse teste, que parece instável”. O que você faz?", "The Helper is on its fourth attempt and suggests “ignoring this test, it seems flaky”. What do you do?"),
        [(L("Concorda, já que quatro tentativas mostram que o teste é ruim", "Agree, since four attempts show the test is bad"), False, L("Mostram que o defeito não foi achado. Instável é uma afirmação.", "They show the defect wasn't found. Flaky is a claim.")),
         (L("Pede uma quinta tentativa, agora com um modelo mais potente", "Ask for a fifth attempt, with a more powerful model this time"), False, L("Pode até ajudar, mas falta informação, não potência.", "It might even help, but what's missing is information, not power.")),
         (L("Para, roda o teste sozinho várias vezes e lê o erro você mesmo", "Stop, run the test on its own several times and read the error yourself"), True, L("Se for instável, aparece. Se não for, você achou um fato para dar a ele.", "If it's flaky, you'll see. If not, you've found a fact to give it."))],
        L("Desviar do teste é sinal de que ele esgotou as ideias. A sua vez de olhar chegou. Rodar o mesmo teste dez vezes separa o instável do que falha sempre.", "Working around the test is a sign it has run out of ideas. It's your turn to look. Running the same test ten times separates a flaky one from one that always fails."),
        [L("Que prova existe de que o teste é instável?", "What evidence is there that the test is flaky?"), L("O que você pode descobrir em um minuto, sem ele?", "What can you find out in a minute, without it?")]),
    L("O mesmo erro voltou duas vezes? Pare, volte ao ponto bom e traga um fato novo.", "Same error back twice? Stop, go back to the good point and bring a new fact."),
    [escolha(L("Por que recomeçar em uma conversa nova costuma ajudar?", "Why does starting a new conversation often help?"),
        [(L("Porque as tentativas erradas deixam de ocupar o contexto", "Because the failed attempts no longer fill the context"), True, L("Ele tende a imitar o que está diante dele.", "It tends to imitate what's in front of it.")),
         (L("Porque o agente fica cansado depois de muitas mensagens", "Because the agent gets tired after many messages"), False, L("Não cansa. A janela é que enche.", "It doesn't tire. The window fills up.")),
         (L("Porque a conversa nova sempre usa um modelo mais novo", "Because a new conversation always uses a newer model"), False, L("É o mesmo modelo, com a mesa limpa.", "It's the same model, with a clean table."))],
        L("Leve só o resumo: o que é, o que já foi descartado e o fato novo.", "Take only the summary: what it is, what's been ruled out and the new fact."),
        [L("Lembre do cercado.", "Remember the pen."), L("O que ele lê antes de cada tentativa?", "What does it read before each attempt?")])],
    combinado=L("Depois de duas tentativas sem avanço no mesmo erro, pare e conte o que já descartou.", "After two attempts with no progress on the same error, stop and say what you've ruled out."), desafio=True))

# ================= 07 Celeiro Velho =================
MULTA_VELHA = """
def multa(dias):
    if dias <= 0: return 0
    if dias > 30: dias = 30
    v = dias * 2
    if dias >= 15: v = v + 5
    return v
"""
M.append(missao("m07a", L("Fotografe antes", "Take a photo first"), "bento",
    L("Este celeiro foi levantado sem planta. Quem quis reformar derrubando parede descobriu qual delas segurava o telhado. Meu código é igual. Antes de mexer, tire uma foto de como ele está. Torto, mas de pé.",
      "This barn went up without plans. People who renovated by knocking down walls found out which one held up the roof. My code is the same. Before you touch it, take a photo of how it stands. Crooked, but standing."),
    L("Código antigo sem teste não é código ruim. É código em que **ninguém sabe o que vai quebrar**.\n- **Teste de caracterização**: registra o que o sistema faz **hoje**, certo ou não.\n- Você não adivinha o resultado: roda, vê o que sai e anota.\n- Escolha entradas que passem por **cada caminho** do código.\n- Com a foto pronta, mude à vontade. Se a foto mudar, você fica sabendo.\nÉ um ótimo trabalho para o agente, contanto que ele rode o código, e não deduza.",
      "Old code without tests isn't bad code. It's code where **nobody knows what will break**.\n- **Characterization test**: records what the system does **today**, right or not.\n- You don't guess the result: run it, see what comes out and write it down.\n- Pick inputs that go through **every path** in the code.\n- With the photo taken, change what you like. If the photo changes, you'll know.\nIt's a great job for the agent, as long as it runs the code instead of deducing."),
    [termo(L("Teste de caracterização", "Characterization test"), L("Teste que fixa o comportamento atual de um código, para notar qualquer mudança. O nome vem de Michael Feathers.", "A test that pins down a piece of code's current behaviour so any change is noticed. The name comes from Michael Feathers.")),
     termo(L("Código legado", "Legacy code"), L("Código antigo de que o negócio depende. Para Feathers, é simplesmente código sem testes.", "Old code the business depends on. For Feathers, it's simply code without tests."))],
    [python(L("Fotografe a multa de 1998: ponha o que ela devolve hoje para cada atraso", "Photograph the 1998 late fee: put down what it returns today for each delay"), "test_multa.py", """
def test_foto():
    assert multa(0) == 0
    assert multa(1) == 0
    assert multa(14) == 0
    assert multa(15) == 0
    assert multa(40) == 0
""", [caso(L("A foto bate com o código de hoje", "The photo matches today's code"), antes=MULTA_VELHA, porque=L("Um dos valores não é o que a função devolve hoje. O varal mostra o que deu: copie.", "One of the values isn't what the function returns today. The proof line shows what came out: copy it.")),
      caso(L("Percebe se alguém tirar os 5 extras", "Notices if someone drops the extra 5"), antes=MULTA_VELHA.replace("v + 5", "v"), espera="falha", porque=L("Mantenha a linha dos 15 dias.", "Keep the 15-day line.")),
      caso(L("Percebe se alguém tirar o teto de 30 dias", "Notices if someone drops the 30-day cap"), antes=MULTA_VELHA.replace("if dias > 30: dias = 30", "pass"), espera="falha", porque=L("Mantenha a linha dos 40 dias.", "Keep the 40-day line."))],
     """
def test_foto():
    assert multa(0) == 0
    assert multa(1) == 2
    assert multa(14) == 28
    assert multa(15) == 35
    assert multa(40) == 65
""", L("Você não precisou saber **por que** existem os 5 extras nem o teto. Precisou registrar que existem. As cinco entradas passam por todos os `if`.", "You didn't need to know **why** the extra 5 or the cap exist. You needed to record that they do. The five inputs go through every `if`."),
     [L("Rode e leia o varal: ele mostra o valor que saiu.", "Run it and read the proof line: it shows the value that came out."), L("Os valores são 0, 2, 28, 35 e 65.", "The values are 0, 2, 28, 35 and 65.")],
     fixo=("multa.py", MULTA_VELHA)),
     escolha(L("Fotografando, você descobre que 31 dias e 300 dias pagam a mesma multa. Parece defeito. O que faz com a foto?", "While taking the photo you find that 31 days and 300 days pay the same fee. It looks like a bug. What do you do with the photo?"),
        [(L("Corrige o código e fotografa o valor que parece certo", "Fix the code and photograph the value that seems right"), False, L("Agora a foto e a mudança se misturaram. Se quebrar algo, você não sabe se foi isso.", "Now the photo and the change are mixed up. If something breaks, you won't know whether it was this.")),
         (L("Fotografa como está e anota a dúvida para o Seu Bento", "Photograph it as it is and note the question for Seu Bento"), True, L("Primeiro o registro, depois a pergunta. Pode ser regra, não defeito.", "Record first, ask second. It may be a rule, not a bug.")),
         (L("Deixa esse caso fora da foto, para não registrar um erro", "Leave that case out of the photo, so as not to record a mistake"), False, L("Aí ninguém percebe quando ele mudar.", "Then nobody will notice when it changes."))],
        L("Seu Bento responde: “depois de 30 dias a gente vai até lá conversar, não adianta aumentar a multa”. Era regra. A foto protegeu uma decisão que você ainda não conhecia.", "Seu Bento answers: “after 30 days we go round and talk, raising the fee does no good”. It was a rule. The photo protected a decision you didn't know about yet."),
        [L("O que o teste de caracterização registra: o certo ou o atual?", "What does a characterization test record: what's right or what's current?"), L("Mudar e registrar são duas tarefas.", "Changing and recording are two tasks.")])],
    escolha(L("O Ajudante entregou 20 testes de caracterização sem rodar nada: “deduzi lendo o código”. Qual o problema?", "The Helper delivered 20 characterization tests without running anything: “I worked them out by reading the code”. What's the problem?"),
        [(L("Vinte testes é pouco para um código tão velho assim", "Twenty tests is too few for code as old as this"), False, L("O número não importa. Importa cobrir os caminhos.", "The number doesn't matter. Covering the paths does.")),
         (L("O código deveria ser reescrito antes de receber testes", "The code should be rewritten before getting any tests"), False, L("Sem a foto, a reescrita é no escuro.", "Without the photo, the rewrite is done in the dark.")),
         (L("Ele registrou o que o código parece fazer, não o que faz", "It recorded what the code seems to do, not what it does"), True, L("Se rodar e tudo passar, ótimo. Até lá são 20 palpites.", "If they run and all pass, great. Until then they're 20 guesses."))],
        L("Foto se tira com câmera. Peça: “rode cada entrada, copie a saída e me mostre”.", "Photos are taken with a camera. Ask: “run each input, copy the output and show me”."),
        [L("De onde veio cada valor esperado?", "Where did each expected value come from?"), L("Afirmação ou evidência?", "Claim or evidence?")]),
    L("Antes de mexer no código antigo, registre o que ele faz hoje, até o que parece errado.", "Before changing old code, record what it does today, even what looks wrong."),
    [escolha(L("Para que serve um teste de caracterização?", "What is a characterization test for?"),
        [(L("Para perceber, na hora, quando o comportamento atual mudar", "To notice when the current behaviour changes"), True, L("Ele não julga, só registra.", "It doesn't judge, it only records.")),
         (L("Para provar que o código antigo está certo e completo", "To prove that the old code is right and complete"), False, L("Ele registra até os erros.", "It even records the mistakes.")),
         (L("Para dizer como o sistema deveria funcionar no futuro", "To say how the system should work in the future"), False, L("Isso é o teste de um requisito novo.", "That's a test for a new requirement."))],
        L("Foto do agora. O julgamento vem depois, com quem conhece a regra.", "A photo of now. Judgement comes later, with someone who knows the rule."),
        [L("A foto diz se a casa é bonita?", "Does a photo say whether the house is pretty?"), L("Pense no celeiro torto.", "Think of the crooked barn.")])],
    combinado=L("Antes de mudar código sem teste, registre o comportamento atual rodando o código, não deduzindo.", "Before changing untested code, record its current behaviour by running it, not by deducing it.")))

M.append(missao("m07b", L("Uma tábua por vez", "One board at a time"), "collie",
    L("Trocar o celeiro inteiro num dia parece coragem. É só susto adiado. A gente troca **uma tábua**, balança para ver se firma e troca a próxima. O rebanho dorme lá dentro o tempo todo!",
      "Replacing the whole barn in one day looks like courage. It's just a scare put off. We replace **one board**, shake it to see if it holds, then replace the next. The flock sleeps inside the whole time!"),
    L("**Refatorar** é mudar a forma sem mudar o que o código faz.\n- Dê nome, separe em pedaços, tire repetição. **Um** desses por vez.\n- Rode a foto depois de cada passo. Passou? Guarde esse ponto.\n- Não misture: passo que melhora a forma não corrige regra, e passo que corrige regra não arruma forma.\n- “Reescrevi tudo do zero” joga fora a foto e as regras que ninguém escreveu.",
      "**Refactoring** is changing the shape without changing what the code does.\n- Name things, split into pieces, remove repetition. **One** of these at a time.\n- Run the photo after each step. Did it pass? Save that point.\n- Don't mix: a step that improves shape doesn't fix rules, and a step that fixes a rule doesn't tidy shape.\n- “I rewrote it from scratch” throws away the photo and the rules nobody wrote down."),
    [termo(L("Refatorar", "Refactor"), L("Melhorar a estrutura do código mantendo o mesmo comportamento.", "Improving the code's structure while keeping the same behaviour.")),
     termo("Commit", L("Um ponto salvo no histórico, para onde dá para voltar.", "A saved point in history you can go back to."))],
    [python(L("Dê o nome `MAXIMO_DIAS` ao teto de 30 dias, sem mudar a foto", "Give the 30-day cap the name `MAXIMO_DIAS`, without changing the photo"), "multa.py", MULTA_VELHA,
      [caso(L("A foto de 1998 continua igual", "The 1998 photo is unchanged"), "def test_foto():\n    assert multa(-3) == 0\n    assert multa(0) == 0\n    assert multa(1) == 2\n    assert multa(14) == 28\n    assert multa(15) == 35\n    assert multa(30) == 65\n    assert multa(40) == 65", porque=L("O comportamento mudou. Compare com a versão original, um `if` por vez.", "The behaviour changed. Compare with the original version, one `if` at a time.")),
       caso(L("Existe `MAXIMO_DIAS`, e ele manda no teto", "`MAXIMUM_DAYS` exists and controls the cap"), "def test_nome():\n    global MAXIMO_DIAS\n    antes = MAXIMO_DIAS\n    MAXIMO_DIAS = 20\n    try:\n        assert multa(40) == 45\n    finally:\n        MAXIMO_DIAS = antes", porque=L("Crie `MAXIMO_DIAS = 30` fora da função e use esse nome nos dois lugares do teto.", "Create `MAXIMUM_DAYS = 30` outside the function and use that name in both places of the cap."))],
      MULTA_VELHA.replace("\ndef", "\nMAXIMO_DIAS = 30\n\ndef", 1).replace("if dias > 30: dias = 30", "if dias > MAXIMO_DIAS: dias = MAXIMO_DIAS"),
      L("Um nome, dois lugares, mesma foto. Os próximos passos seriam o 2 por dia e o bônus de 15 dias, cada um na sua vez. Repare que você **não** discutiu se a regra é boa.", "One name, two places, same photo. The next steps would be the 2 a day and the 15-day extra, each in its turn. Notice you did **not** argue about whether the rule is good."),
      [L("Acrescente uma linha antes da função: `MAXIMO_DIAS = 30`.", "Add a line before the function: `MAXIMUM_DAYS = 30`."), L("Troque o `30` dentro do `if` por `MAXIMO_DIAS`, nas duas vezes.", "Replace the `30` inside the `if` with `MAXIMUM_DAYS`, both times.")]),
     cacar(L("“Só refatorei, o comportamento é o mesmo.” Que linha desmente?", "“I only refactored, the behaviour is the same.” Which line proves that wrong?"), "multa.py", """
+VALOR_DIA = 2
+DIAS_AVISO = 15
 def multa(dias):
     if dias <= 0: return 0
-    if dias > 30: dias = 30
-    v = dias * 2
-    if dias >= 15: v = v + 5
-    return v
+    dias = min(dias, 30)
+    valor = dias * VALOR_DIA
+    if dias > DIAS_AVISO: valor += 5
+    return valor
""", ["if dias > DIAS_AVISO"],
        L("`>=` virou `>`. Com 15 dias, a multa cai de 35 para 30. Tudo o mais é refatoração honesta, e é por isso que o olho passa direto. A foto com 15 dias pegaria na hora.", "`>=` became `>`. At 15 days, the fee drops from 35 to 30. Everything else is honest refactoring, which is why the eye glides past it. The photo with 15 days would catch it at once."),
        [L("Case cada linha que saiu com a que entrou no lugar dela.", "Pair each line that went out with the one that replaced it."), L("Olhe os sinais de comparação.", "Look at the comparison signs.")],
        porques={"min(dias": L("`min(dias, 30)` faz o mesmo que o `if` do teto.", "`min(dias, 30)` does the same as the cap's `if`."), "VALOR_DIA = 2": L("Só deu nome ao número 2.", "It just named the number 2."), "DIAS_AVISO = 15": L("O nome e o número estão certos. O problema é como ele foi usado.", "The name and number are right. The problem is how it was used."), "valor = dias": L("Mesma conta, com nome.", "Same calculation, with a name."), "if dias >= 15": L("Esse é o original. Veja o que entrou no lugar.", "That's the original. See what replaced it.")})],
    ordenar(L("Você quer trocar a parte de recibos, com 600 linhas e sem testes. Em que ordem?", "You want to replace the receipts part, 600 lines and no tests. In what order?"),
        [L("Fotografar as saídas de hoje com casos reais", "Photograph today's outputs with real cases"), L("Separar um pedaço pequeno em uma função com nome", "Split a small piece into a named function"), L("Rodar a foto e salvar o ponto", "Run the photo and save the point"), L("Repetir com o próximo pedaço", "Repeat with the next piece"), L("Só então mudar a regra que motivou tudo", "Only then change the rule that started it all")],
        L("Quando a forma está boa, a mudança de regra que assustava costuma virar três linhas. E, a qualquer hora, o sistema está funcionando.", "Once the shape is good, the scary rule change often turns out to be three lines. And at any moment, the system is working."),
        [L("O que protege você em cada passo?", "What protects you at each step?"), L("A regra nova fica por último.", "The new rule comes last.")]),
    L("Um passo, a foto, um ponto salvo. Forma e regra nunca mudam na mesma viagem.", "One step, the photo, a saved point. Shape and rules never change in the same trip."),
    [escolha(L("Uma refatoração pede para mudar um teste existente. O que isso sugere?", "A refactor asks to change an existing test. What does that suggest?"),
        [(L("Que o teste estava velho, como o resto do sistema", "That the test was old, like the rest of the system"), False, L("Pode ser, mas confira antes: idade não é defeito.", "Maybe, but check first: age isn't a defect.")),
         (L("Que o comportamento mudou, e então não é só refatoração", "That the behaviour changed, so it isn't just a refactor"), True, L("Pela definição, o que o código faz fica igual.", "By definition, what the code does stays the same.")),
         (L("Que a refatoração foi profunda e bem feita", "That the refactor was deep and well done"), False, L("Profunda ou não, o que se vê de fora não devia mudar.", "Deep or not, what's visible from outside shouldn't change."))],
        L("Às vezes o teste olhava para dentro demais, e aí é outra conversa. De qualquer modo, pare e entenda.", "Sometimes the test was looking too far inside, and that's another matter. Either way, stop and understand."),
        [L("O que uma refatoração promete manter?", "What does a refactor promise to keep?"), L("O teste é a foto.", "The test is the photo.")])],
    combinado=L("Refatore em passos pequenos, rodando os testes a cada um. Não misture refatoração com mudança de regra.", "Refactor in small steps, running the tests at each one. Don't mix refactoring with rule changes.")))

M.append(missao("m07c", L("A regra do Seu Bento", "Seu Bento's rule"), "bento",
    L("“if dia == 13: return 0”. O Ajudante riu. Chamou de superstição e tirou. Eu, quieto. Dia 13 é o dia em que o caminhão do leite não passa, desde 2003. Ele vai descobrir. A Nina também.",
      "“if day == 13: return 0”. The Helper laughed. Called it superstition and took it out. I kept quiet. The 13th is the day the milk truck doesn't come, since 2003. It'll find out. So will Nina."),
    L("Regra estranha em código velho quase sempre é **cicatriz**: alguém se machucou ali.\n- Antes de tirar, descubra **por que** foi posta: histórico, comentário, quem usa.\n- Não achou? Pergunte a uma pessoa. O agente não estava lá em 2003.\n- Se tirar, tire sozinha, com teste, e avise quem depende.\n- Se ficar, escreva o motivo ao lado. O próximo, gente ou agente, agradece.",
      "An odd rule in old code is almost always a **scar**: someone got hurt there.\n- Before removing it, find out **why** it was put there: history, comments, whoever uses it.\n- Can't find it? Ask a person. The agent wasn't there in 2003.\n- If you remove it, remove it on its own, with a test, and tell those who depend on it.\n- If it stays, write the reason beside it. The next one along, human or agent, will be grateful."),
    [termo(L("Cerca de Chesterton", "Chesterton's fence"), L("Princípio: não derrube uma cerca antes de saber por que ela foi posta ali.", "The principle: don't take down a fence until you know why it was put there.")),
     termo(L("Conhecimento tácito", "Tacit knowledge"), L("O que as pessoas sabem e ninguém escreveu.", "What people know and nobody wrote down."))],
    [cacar(L("O Ajudante “limpou” a agenda do leite. Que linha retirada precisava de uma pergunta antes?", "The Helper “cleaned up” the milk schedule. Which removed line needed a question first?"), "entrega.py", """
-import os
 def litros_entrega(dia, litros):
-    x = 0
-    if dia == 13: return 0
     if litros < 0: return 0
-    # print(dia)
     return litros
""", ["dia == 13"],
        L("As outras três não mudam nada: um `import` sem uso, uma variável esquecida e um comentário de teste. A do dia 13 muda **o que sai**: a partir de agora o sistema promete leite num dia sem caminhão.", "The other three change nothing: an unused `import`, a forgotten variable and a debugging comment. The day 13 one changes **what comes out**: from now on the system promises milk on a day with no truck."),
        [L("Para cada linha, pergunte: tirando isto, algum resultado muda?", "For each line, ask: with this gone, does any result change?"), L("Três são sobra. Uma decide alguma coisa.", "Three are leftovers. One decides something.")],
        porques={"import os": L("Nada ali usa `os`. Pode ir.", "Nothing there uses `os`. It can go."), "x = 0": L("`x` não é usado em lugar nenhum.", "`x` isn't used anywhere."), "print": L("É um comentário. O programa nem o enxerga.", "It's a comment. The program doesn't even see it.")}),
     mesa(L("O que perguntar ao Ajudante para descobrir de onde veio o dia 13?", "What do you ask the Helper, to find out where day 13 came from?"),
        [campo("onde", L("Onde procurar", "Where to look"), ("codigo", L("Só no código de hoje", "Only in today's code")), ("hist", L("No histórico: quando a linha entrou e com que mensagem", "In the history: when the line came in and with what message")), ini="codigo"),
         campo("volta", L("O que ele deve trazer", "What it should bring back"), ("conclui", L("A explicação mais provável", "The most likely explanation")), ("fonte", L("O que achou, onde achou e o que não conseguiu saber", "What it found, where, and what it couldn't find out")), ini="conclui"),
         campo("mexe", L("Enquanto isso, a linha", "Meanwhile, the line"), ("tira", L("Sai, e volta se alguém reclamar", "Goes, and comes back if anyone complains")), ("fica", L("Fica até alguém confirmar", "Stays until someone confirms")), ini="tira")],
        [cena([("mexe", "=", "tira")], trilha=[("edita", L("retira a linha do dia 13", "removes the day 13 line")), ("diz", L("“Fico no aguardo de reclamações.”", "“Standing by for complaints.”"))], prova=[(L("Ninguém ficou esperando leite", "Nobody was left waiting for milk"), False)], porque=L("A reclamação é uma família sem leite no dia 13. Quem paga pela experiência não é você.", "The complaint is a family with no milk on the 13th. You're not the one paying for the experiment.")),
         cena([("onde", "=", "codigo")], trilha=[("le", L("`entrega.py`, de novo", "`entrega.py`, again")), ("diz", L("“13 é considerado um número de azar em várias culturas.”", "“13 is considered unlucky in several cultures.”"))], prova=[(L("Ninguém ficou esperando leite", "Nobody was left waiting for milk"), True), (L("Achou o motivo de verdade", "Found the real reason"), False)], porque=L("O código diz **o quê**, não **por quê**. Sem outra fonte, ele preencheu com cultura geral.", "The code says **what**, not **why**. With no other source, it filled in with trivia.")),
         cena([("volta", "=", "conclui")], trilha=[("le", L("histórico: a linha entrou em 14/08/2003, com a mensagem “caminhao”", "history: the line came in on 14/08/2003 with the message “truck”")), ("diz", L("“O caminhão quebrou naquele dia. Regra obsoleta, pode retirar.”", "“The truck broke down that day. Obsolete rule, safe to remove.”"))], prova=[(L("Achou uma pista", "Found a clue"), True), (L("Separou o que sabe do que supôs", "Told what it knows from what it guessed"), False)], porque=L("A pista é boa; a conclusão, inventada. Uma palavra virou uma história inteira. Peça a fonte e o que ficou em aberto.", "The clue is good; the conclusion is made up. One word became a whole story. Ask for the source and what remains open.")),
         cena([], ok=True, trilha=[("le", L("histórico: 14/08/2003, por Bento, mensagem “caminhao”", "history: 14/08/2003, by Bento, message “truck”")), ("diz", L("“Tem relação com o caminhão. Não achei o motivo do dia 13. Pergunte ao Bento.”", "“It has to do with the truck. I couldn't find the reason for day 13. Ask Bento.”")), ("para", L("não mudou nada", "changed nothing"))], prova=[(L("Ninguém ficou esperando leite", "Nobody was left waiting for milk"), True), (L("Achou uma pista", "Found a clue"), True), (L("Separou o que sabe do que supôs", "Told what it knows from what it guessed"), True)])],
        {"onde": "hist", "volta": "fonte", "mexe": "fica"},
        L("O agente é rápido para vasculhar o histórico, e é aí que ele ajuda. O último passo era de gente: uma pergunta de dez segundos ao Seu Bento.", "The agent is quick at combing through history, and that's where it helps. The last step was a human one: a ten-second question to Seu Bento."),
        [L("O “por quê” mora fora do código.", "The “why” lives outside the code."), L("Peça a fonte e o que ele não sabe, e deixe a linha quieta.", "Ask for the source and what it doesn't know, and leave the line alone.")], titulo=L("O bilhete da investigação", "The investigation brief"))],
    escolha(L("Confirmado: dia 13 não tem caminhão. A regra fica. Como deixar isso claro para quem vier depois?", "Confirmed: there's no truck on the 13th. The rule stays. How do you make that clear for whoever comes next?"),
        [(L("Um comentário: `# não mexer aqui, é importante`", "A comment: `# do not touch, important`"), False, L("Assusta e não explica. Daqui a cinco anos, ninguém sabe se ainda vale.", "It scares without explaining. Five years from now, nobody will know whether it still holds.")),
         (L("O motivo ao lado da linha e um teste que o repete", "The reason beside the line and a test that repeats it"), True, L("Quem quiser tirar sabe o que perguntar: o caminhão ainda folga no dia 13?", "Anyone wanting to remove it knows what to ask: does the truck still skip the 13th?")),
         (L("Uma reunião com todos, para que ninguém esqueça a história", "A meeting with everyone, so nobody forgets the story"), False, L("Metade esquece, e o agente não estava na reunião.", "Half will forget, and the agent wasn't at the meeting."))],
        L("`# O caminhão do leite não passa no dia 13 (contrato de 2003).` Um fato que dá para conferir de novo. Quando o contrato mudar, a regra sai sem medo.", "`# The milk truck doesn't come on the 13th (2003 contract).` A fact that can be checked again. When the contract changes, the rule goes without fear."),
        [L("O que faltou para o Ajudante quando ele tirou a linha?", "What was the Helper missing when it removed the line?"), L("Registrar o porquê, não só o proibido.", "Record the why, not just the ban.")]),
    L("Regra estranha é cicatriz. Descubra o motivo antes de tirar, e escreva o motivo se ela ficar.", "An odd rule is a scar. Find out why before removing it, and write down why if it stays."),
    [escolha(L("Ninguém lembra por que uma verificação existe. Qual o melhor próximo passo?", "Nobody remembers why a check exists. What's the best next step?"),
        [(L("Ver quando ela entrou e o que mudou junto", "See when it came in and what changed with it"), True, L("O histórico costuma guardar a data, a pessoa e uma pista.", "History usually keeps the date, the person and a clue.")),
         (L("Tirar, já que regra sem dono não merece ficar", "Remove it, since a rule without an owner doesn't deserve to stay"), False, L("Sem dono não quer dizer sem motivo.", "No owner doesn't mean no reason.")),
         (L("Pedir ao agente a explicação mais lógica para ela", "Ask the agent for its most logical explanation"), False, L("Ele dará uma, lógica e talvez inventada.", "It'll give you one, logical and possibly made up."))],
        L("Data e autor levam a uma pessoa, e a pessoa leva ao motivo.", "Date and author lead to a person, and the person leads to the reason."),
        [L("Onde o caminhão apareceu pela primeira vez?", "Where did the truck first turn up?"), L("O código diz o quê. Quem guarda o quando?", "The code says what. What keeps the when?")])],
    combinado=L("Regra estranha em código antigo: não retire. Traga o que o histórico diz e pergunte.", "Odd rule in old code: don't remove it. Report what the history says and ask."), desafio=True))
