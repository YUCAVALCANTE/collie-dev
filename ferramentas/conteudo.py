"""Collie.dev: peças para escrever o conteúdo das missões em Python (PT e EN lado a lado).
Os arquivos ato1.py … ato4.py usam estas funções; gerar_conteudo.py junta tudo em conteudo/jogo.json.

O código das missões é escrito uma vez, com nomes em português, dentro de cod(...). A versão em inglês sai do
glossário abaixo, palavra por palavra (min_de_racao vira min_of_feed). Comentários e frases vão entre «português|inglês».
ferramentas/conferir_codigo.py roda os dois idiomas."""
import keyword, re, builtins

GLOSS = dict(x.split("=") for x in """
sacos=bags saco=bag preco=price precos=prices total=total peso=weight pesos=weights ovelha=sheep ovelhas=flock rebanho=flock porteira=gate porteiras=gates fazenda=farm
media=average maior=largest menor=smallest soma=total_sum valor=value valores=values lista=items item=item itens=items conta=bill contas=bills entrega=delivery entregas=deliveries
nome=name nomes=names idade=age dias=days dia=day hora=hour horas=hours aberta=open aberto=open fechada=closed fechado=closed abrir=open_up fechar=close_up
racao=feed kg=kg litros=litres leite=milk desconto=discount frete=shipping cliente=customer clientes=customers pedido=order pedidos=orders pago=paid pagos=paid vencida=overdue
data=date hoje=today ontem=yesterday mes=month ano=year contar=count conta_dias=count_days calcular=compute regra=rule regras=rules sistema=system prova=proof
sem=without com=with para=for por=per da=of do=of de=of e=and ou=or nao=not em=in na=in no=in ate=until acima=above abaixo=below dentro=inside fora=outside
vazia=empty vazio=empty lista_vazia=empty_list um=one dois=two tres=three nove=nine dez=ten onze=eleven limite=limit limites=limits exato=exact borda=edge
pequeno=small grande=large normal=normal zero=zero negativo=negative primeiro=first ultimo=last antes=before depois=after novo=new nova=new velho=old velha=old
pastor=shepherd pasto=pasture cerca=fence lobo=wolf balanca=scale sino=bell chip=chip brinco=tag brincos=tags lote=batch lotes=batches vacina=vaccine vacinas=vaccines vacinada=vaccinated vacinadas=vaccinated
cheia=full cheio=full lua=moon chuva=rain inverno=winter verao=summer multa=late_fee juros=interest atraso=delay atrasada=late dobro=double metade=half
ler=read gravar=save salvar=save arquivo=file arquivos=files linha=line linhas=lines texto=text caminho=path pasta=folder apagar=delete copia=copy copiar=copy guardar=keep
achou=found achar=find procurar=search buscar=search tem=has ja=already falta=missing faltam=missing existe=exists igual=equal muda=changes mudar=change mudou=changed
original=original entrada=input saida=output resultado=result resposta=answer erro=error erros=errors aviso=warning avisos=warnings mensagem=message
ordenar=sort_by ordenadas=ranked ordenada=ranked agrupar=group separar=split juntar=join limpar=clean arredondar=round_to formatar=format_as mostrar=show
bezerro=lamb bezerros=lambs cordeiro=lamb cordeiros=lambs cabra=goat cabras=goats galinha=hen galinhas=hens ovos=eggs duzia=dozen caixa=box caixas=boxes
estoque=stock quantidade=quantity qtd=qty unidade=unit troco=change_due dinheiro=money moeda=coin moedas=coins real=dollar reais=dollars centavos=cents taxa=fee
bento=bento nina=nina collie=collie ajudante=helper produto=product produtos=products compra=purchase compras=purchases venda=sale vendas=sales vender=sell
relatorio=report resumo=summary semana=week semanas=weeks temperatura=temperature temperaturas=temperatures graus=degrees medida=reading medidas=readings
senha=password chave=key segredo=secret banco=bank USUARIO_BANCO=BANK_USER abrir_conta=open_account hora_abrir=opening_hour hora_visita=visit_hour preco_vacina=vaccine_price vendida=sold vendidas=sold casa=home chegadas=arrivals chegou=arrived cedo=early tarde=late volta=back chuva=rain vai=will chover=rain mm=mm agora=now segunda=second terceira=third cinco=five exatos=exact LIMITE_MM=LIMIT_MM temperatura=temperature lista_em_texto=as_text exatos=exact mensagens=messages relatorios=reports ensaio=dry_run apaga=deletes dividir_pasto=split_pasture dados=data regiao=region publicar=publish easy=easy caso=case devedor=debtor foto=photo libras=pounds mais=more mais_pesadas=heaviest pode=can vende=sells vinte=twenty contas_vencidas=overdue_bills peso_total=total_weight litros_entrega=delivery_litres VALOR_DIA=DAY_FEE DIAS_AVISO=WARNING_DAYS peso_medio=average_weight usuario=user email=email registro=record registros=records ativo=active ativa=active ativos=active ativas=active
permitido=allowed permitidos=allowed permitida=allowed permitidas=allowed comando=command comandos=commands simular=dry_run apagados=deleted apagadas=deleted seriam=would_be
cobrar=charge cobranca=charge parcela=instalment parcelas=instalments vezes=times resto=remainder porcao=portion porcoes=portions cabeca=head cabecas=heads
telefone=phone numero=number numeros=numbers cadastro=register codigo=code letra=letter letras=letters cores=colours exemplo=example exemplos=examples teste=test testes=tests domingo=sunday inicio=start fim=end intervalo=span turno=shift
fila=queue vaga=slot vagas=slots cabe=fits cabem=fit lotado=full_up lotacao=capacity rota=route rotas=routes distancia=distance parada=stop paradas=stops
maximo=maximum minimo=minimum quanto=how_much quantos=how_many quantas=how_many pagar=pay receber=receive credito=credit saldo=balance extrato=statement
la=wool tosa=shearing tosar=shear origem=source destino=target visita=visit visitas=visits agenda=schedule reserva=booking reservas=bookings
espec=spec base=base cada=each todos=all_of todas=all_of alguma=some outro=other outra=other mesmo=same mesma=same soltar=release prender=pen presas=penned soltas=loose
util=useful uteis=useful regiao=region perto=near longe=far gratis=free pronto=ready pronta=ready feito=done feita=done tarefa=task tarefas=tasks
nascimento=birth nasceu=born meses=months anos=years peso_medio=average_weight ganho=gain perda=loss animal=animal animais=animals tipo=kind tipos=kinds
validar=validate valido=valid valida=valid invalido=invalid confere=checks conferir=check certo=right errado=wrong passou=passed falhou=failed
trava=lock travada=locked aviso_nina=notify_nina avisar=notify enviar=send enviado=sent enviados=sent recibo=receipt recibos=receipts pagina=page paginas=pages
""".split())
# palavras que já valem nos dois idiomas
IGUAIS = set(keyword.kwlist) | set(dir(builtins)) | set("""con sql execute fetchall SELECT FROM WHERE OR self test tests py json csv md env ns os re datetime date timedelta json path append sort key reverse lower upper strip split join items keys values get copy
replace startswith endswith isdigit math ceil floor round f x y i n a b c d r s v p k py pytest raises requirements txt import main app args kwargs index remove extend insert pop add update today strftime isoformat fromisoformat
total normal item zero kg chip bento nina collie original animal email base monday API KEY TOKEN id ids ok src lib docs readme README AGENTS setup git diff e ç g h j l m o q t u w z year month day weekday random time sleep
requests httpx url http https com post status code data body dump load loads dumps open read write exists unlink glob iterdir is file name Path pathlib title find count extends decimal Decimal quantize ROUND HALF UP copytree shutil
print return numpy bk live Qx LmT environ example""".split())
_ID = re.compile(r"[A-Za-zÀ-ÿ_][A-Za-zÀ-ÿ_0-9]*")
FALTAM = set()

def _palavra(w):

    if w in GLOSS: return GLOSS[w]
    if w.lower() in GLOSS: g = GLOSS[w.lower()]; return g.upper() if w.isupper() and len(w) > 1 else g[0].upper() + g[1:] if w[0].isupper() else g
    return None

def _nome(m, avisa=True):
    w = m.group(0)
    if w in IGUAIS: return w
    t = _palavra(w)
    if t: return t
    sai = []
    for p in re.split(r"(_|\d+)", w):
        if not p or p == "_" or p.isdigit(): sai.append(p); continue
        t = _palavra(p) if p not in ("test",) else p
        if t is None:
            if avisa and p not in IGUAIS and p.lower() not in IGUAIS: FALTAM.add(p)
            t = p
        sai.append(t)
    return "".join(sai)

def traduz(src, avisa=True):
    """Só o código; o que está em «pt|en» já vem escrito nos dois idiomas."""
    partes = re.split(r"(«[^»]*»)", src)
    return "".join(p[1:-1].split("|")[1] if p.startswith("«") else _ID.sub(lambda m: _nome(m, avisa), p) for p in partes)

def cod(src):
    if isinstance(src, dict): return src
    src = src.strip("\n")
    return {"pt": re.sub(r"«([^|»]*)\|[^»]*»", r"\1", src), "en": traduz(src)}

def L(pt, en):
    """Texto nos dois idiomas. Dentro de `crases`, o código pode ficar em português nos dois: o inglês é traduzido pelo glossário."""
    return {"pt": pt, "en": re.sub(r"`([^`]+)`", lambda m: "`" + traduz(m.group(1), False) + "`", en)}

# ---------- contextos ----------
def codigo(arquivo, src): return {"tipo": "codigo", "arquivo": cod(arquivo), "codigo": cod(src)}
def linhas_diff(src):
    c = cod(src); return [{"pt": a, "en": b} if a != b else a for a, b in zip(c["pt"].split("\n"), c["en"].split("\n"), strict=True)]
def diff(arquivo, src):
    """src: cada linha começa com + (entra), - (sai) ou espaço."""
    ls = linhas_diff(src); assert all((l if isinstance(l, str) else l["pt"])[:1] in "+- " for l in ls), src
    return {"tipo": "diff", "arquivo": cod(arquivo), "linhas": ls}
def trilha(*passos): return {"tipo": "trilha", "passos": [[k, t] for k, t in passos]}
def saida(pt, en=None, titulo=None): return {"tipo": "saida", "texto": L(pt, en) if en else cod(pt), **({"titulo": titulo} if titulo else {})}
def tabela(colunas, linhas, legenda=None): return {"tipo": "tabela", "colunas": colunas, "linhas": linhas, **({"legenda": legenda} if legenda else {})}
def nota(texto, titulo=None): return {"tipo": "nota", "texto": texto, **({"titulo": titulo} if titulo else {})}

# ---------- exercícios ----------
def _base(tipo, enunciado, explica, pistas, contexto=None, **extra):
    assert len(pistas) == 2, enunciado
    d = {"tipo": tipo, "enunciado": enunciado, "explica": explica, "pistas": pistas}
    if contexto: d["contexto"] = contexto if isinstance(contexto, list) else [contexto]
    d.update({k: v for k, v in extra.items() if v is not None})
    return d

_giro = [0]

def _girar(opcoes):
    """Põe a certa numa posição que gira (A, B, C, A...), mantendo a ordem das erradas.
    Sem isso, quem escreve tende a pôr a certa sempre no começo."""
    certa = next(o for o in opcoes if o[1])
    erradas = [o for o in opcoes if not o[1]]
    alvo = _giro[0] % len(opcoes)
    _giro[0] += 1
    return erradas[:alvo] + [certa] + erradas[alvo:]

def escolha(enunciado, opcoes, explica, pistas, contexto=None, apoio=None):
    """opcoes = [(texto, certa, porque)]: exatamente uma certa; o porquê aparece quando a pessoa escolhe aquela ficha."""
    assert sum(1 for o in opcoes if o[1]) == 1, enunciado
    opcoes = _girar(opcoes)
    return _base("escolha", enunciado, explica, pistas, contexto, apoio=apoio,
                 opcoes=[{"texto": t, "certa": c, "porque": p} for t, c, p in opcoes])

def multipla(enunciado, opcoes, explica, pistas, contexto=None, apoio=None):
    """opcoes = [(texto, certa)]"""
    assert any(c for _, c in opcoes) and not all(c for _, c in opcoes), enunciado
    return _base("multipla", enunciado, explica, pistas, contexto, apoio=apoio, opcoes=[{"texto": t, "certa": c} for t, c in opcoes])

def classificar(enunciado, categorias, itens, explica, pistas, contexto=None, apoio=None):
    """categorias = [(id, nome)]; itens = [(texto, id)]"""
    ids = {c[0] for c in categorias}
    assert all(i[1] in ids for i in itens), enunciado
    return _base("classificar", enunciado, explica, pistas, contexto, apoio=apoio,
                 categorias=[{"id": i, "nome": n} for i, n in categorias], itens=[{"texto": t, "cat": c} for t, c in itens])

def ordenar(enunciado, itens, explica, pistas, contexto=None, apoio=None):
    """itens já na ordem certa; o jogo embaralha"""
    return _base("ordenar", enunciado, explica, pistas, contexto, apoio=apoio, itens=itens)

def numero(enunciado, resposta, explica, pistas, contexto=None, unidade=None, tolerancia=0.05, rotulo=None, dica_erro=None, apoio=None):
    return _base("numero", enunciado, explica, pistas, contexto, apoio=apoio, resposta=resposta, unidade=unidade, tolerancia=tolerancia,
                 rotulo=rotulo, dicaErro=dica_erro)


def cacar(enunciado, arquivo, src, alvos, explica, pistas, porques=None, contexto=None):
    """Marcar no diff. alvos = trechos (em português) que identificam cada linha certa; porques = {trecho: por que não é essa}."""
    ls = linhas_diff(src); pt = [l if isinstance(l, str) else l["pt"] for l in ls]
    def onde(t):
        q = [i for i, l in enumerate(pt) if t in l and l[0] in "+-"]; assert len(q) == 1, (t, q); return q[0]
    return _base("cacar", enunciado, explica, pistas, contexto, arquivo=cod(arquivo), linhas=ls, alvos=sorted(onde(a) for a in alvos),
                 porques={str(onde(k)): v for k, v in (porques or {}).items()} or None)

def campo(id, rot, *ops, varios=False, ini=None, limite=None, nota=None):
    """ops = (id, texto[, peso])"""
    d = {"id": id, "rot": rot, "ops": [{"id": o[0], "t": o[1], **({"peso": o[2]} if len(o) > 2 else {})} for o in ops]}
    if varios: d["varios"] = True
    if ini is not None: d["ini"] = ini
    if limite: d["limite"] = limite
    if nota: d["nota"] = nota
    return d

def cena(se, ok=False, porque=None, trilha=None, diff=None, saida=None, prova=None, arquivo=None):
    """O que volta quando o bilhete bate com `se`. A primeira cena que servir vale; a última tem se=[]."""
    assert ok or porque, se
    d = {"se": [list(x) for x in se]}
    if ok: d["ok"] = True
    if porque: d["porque"] = porque
    if trilha: d["trilha"] = [[k, t] for k, t in trilha]
    if diff: d["diff"] = {"arquivo": diff["arquivo"], "linhas": diff["linhas"]}
    if saida: d["saida"] = saida["texto"] if "tipo" in saida else saida
    if arquivo: d["arquivo"] = {"arquivo": arquivo[0], "codigo": arquivo[1]}
    if prova: d["prova"] = [[t, bool(k)] for t, k in prova]
    return d

def mesa(enunciado, campos, cenas, solucao, explica, pistas, titulo=None, espera=None, botao=None, contexto=None, espec=None):
    assert cenas[-1]["se"] == [], enunciado
    return _base("mesa", enunciado, explica, pistas, contexto, campos=campos, cenas=cenas, solucao=solucao, titulo=titulo, espera=espera, botao=botao, espec=espec)

def caso(nome, depois="", antes="", espera="passa", porque=None):
    return {"nome": nome, "antes": cod(antes), "depois": cod(depois), "espera": espera, **({"porque": porque} if porque else {})}

def python(enunciado, arquivo, inicial, casos, solucao, explica, pistas, fixo=None, contexto=None):
    """A pessoa escreve Python de verdade. fixo = (arquivo, código) só para ler; se o caso precisar dele, vai em `antes`."""
    return _base("codigo", enunciado, explica, pistas, contexto, arquivo=cod(arquivo), inicial=cod(inicial), casos=casos, solucao=cod(solucao),
                 fixo={"arquivo": cod(fixo[0]), "codigo": cod(fixo[1])} if fixo else None)

def termo(t, d): return {"t": t, "d": d}

def missao(id, titulo, quem, abertura, ideia, termos, etapas, transf, regra, revisao, combinado=None, desafio=False, extra=False):
    """extra=True: entrou depois do lançamento (ferramentas/extras.py). Não tranca nada nem conta para o certificado."""
    assert quem in ("collie", "bento", "nina", "ajudante")
    assert (len(etapas) == 2 or extra) and all(r["tipo"] == "escolha" for r in revisao) and revisao, id
    d = {"id": id, "mundo": int(id[1:3]), "titulo": titulo, "quem": quem, "abertura": abertura, "ideia": ideia, "termos": termos,
         "etapas": etapas, "transf": transf, "regra": regra, "revisao": revisao}
    if combinado: d["combinado"] = combinado
    if desafio: d["desafio"] = True
    if extra: d["extra"] = True
    return d

# ---------- mundos e atos (a ordem e os atos vêm do GDD e de conteudo/site.json) ----------
ATOS = [
    {"nome": L("Chamar", "Call"), "frase": L("Saber o que é um agente e pedir direito.", "Know what an agent is, and ask well."), "combinados": L("Antes de começar", "Before starting")},
    {"nome": L("Olhar", "Look"), "frase": L("Ler, provar e investigar o que voltou.", "Read, prove and investigate what comes back."), "combinados": L("Ao mudar código", "When changing code")},
    {"nome": L("Cercar", "Fence"), "frase": L("Limites, riscos e o custo de verdade.", "Limits, risks and the real cost."), "combinados": L("Limites", "Limits")},
    {"nome": L("Conduzir", "Drive"), "frase": L("Vários ajudantes e uma entrega inteira.", "Several helpers and a whole delivery."), "combinados": L("Ao entregar", "When delivering")},
]
MUNDOS = [
    (1, "Whistle", "apito", L("O que é um agente e o que é prova", "What an agent is, and what counts as evidence")),
    (2, "Brief", "bilhete", L("Objetivo, limites, exemplos e aceite", "Goal, limits, examples and acceptance")),
    (3, "Field", "campo", L("Contexto: o que mostrar, o que esconder", "Context: what to show, what to hide")),
    (4, "Tracks", "rastros", L("Ler um diff e achar o que veio junto", "Reading a diff and spotting what tagged along")),
    (5, "Proof", "prova", L("Testes que pegam o defeito", "Tests that catch the defect")),
    (6, "Nose", "faro", L("Depurar em dupla sem andar em círculos", "Debugging in a pair without going in circles")),
    (7, "Old Barn", "celeiro", L("Mexer em código antigo sem quebrar", "Changing old code without breaking it")),
    (8, "Fence", "cerca", L("Permissões, desfazer e aprovação", "Permissions, undo and approval")),
    (9, "Wolf", "lobo", L("Instrução escondida, pacote falso e autoria", "Hidden instructions, fake packages and authorship")),
    (10, "Scale", "balanca", L("Tempo, custo, qualidade e aprendizado", "Time, cost, quality and learning")),
    (11, "Flock", "rebanho", L("Vários agentes ao mesmo tempo", "Several agents at once")),
    (12, "Homecoming", "volta", L("Uma mudança real, do pedido à entrega", "A real change, from request to delivery")),
]
