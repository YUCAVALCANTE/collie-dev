"""Confere todo o código do conteúdo, nos dois idiomas, com o mesmo programa que roda no navegador (js/python/preludio.py).
- exercício de Python: o código inicial não pode passar e a solução tem de passar;
- mesa: toda combinação do bilhete cai numa cena, o bilhete inicial não resolve, a solução resolve;
- código só de leitura: precisa ser Python válido.
Uso: python3 ferramentas/conferir_codigo.py"""
import ast, itertools, json, runpy, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
C = json.loads((RAIZ / "conteudo/jogo.json").read_text(encoding="utf-8"))
rodar = runpy.run_path(str(RAIZ / "js/python/preludio.py"))["rodar"]
tx = lambda o, l: o if isinstance(o, str) else o[l]
falhas = []; n = {"python": 0, "mesa": 0, "leitura": 0, "cenas": 0}

def vale(q, v, ex):
    k, op, x = q; a = v[k]
    if op == "=": return a == x
    if op == "!": return a != x
    if op == "tem": return x in a
    if op == "sem": return x not in a
    if op == "em": return a in x
    if op == "peso>": return sum(o.get("peso", 0) for c in ex["campos"] if c["id"] == k for o in c["ops"] if o["id"] in a) > x
    raise ValueError(op)
def python(onde, ex):
    n["python"] += 1
    for l in ("pt", "en"):
        ped = lambda src: json.loads(rodar(json.dumps({"codigo": src, "casos": [{"antes": tx(c["antes"], l), "depois": tx(c["depois"], l), "espera": c["espera"]} for c in ex["casos"]]})))
        if ped(tx(ex["inicial"], l))["ok"]: falhas.append(f"{onde} [{l}]: o código inicial já passa")
        r = ped(tx(ex["solucao"], l))
        if not r["ok"]: falhas.append(f"{onde} [{l}]: a solução não passa: {[c for c in r['casos'] if not c['ok']]}")
def mesa(onde, ex):
    n["mesa"] += 1; usadas = set(); ids = {c["id"]: {o["id"] for o in c["ops"]} for c in ex["campos"]}
    for ce in ex["cenas"]:
        for k, op, x in ce["se"]:
            if op != "peso>" and not set(x if op == "em" else [x]) <= ids[k]: falhas.append(f"{onde}: condição desconhecida {k} {op} {x}")
    achar = lambda v: next((i for i, c in enumerate(ex["cenas"]) if all(vale(q, v, ex) for q in c["se"])), None)
    faixas = []
    for c in ex["campos"]:
        o = [x["id"] for x in c["ops"]]
        faixas.append([list(s) for r in range(len(o) + 1) for s in itertools.combinations(o, r)] if c.get("varios") else o)
    boas = 0
    for comb in itertools.product(*faixas):
        i = achar(dict(zip(ids, comb)))
        if i is None: falhas.append(f"{onde}: sem cena para {comb}"); break
        usadas.add(i); boas += bool(ex["cenas"][i].get("ok"))
    if len(usadas) < len(ex["cenas"]): falhas.append(f"{onde}: cenas que nunca aparecem: {set(range(len(ex['cenas']))) - usadas}")
    n["cenas"] += len(ex["cenas"])
    ini = {c["id"]: c.get("ini", [] if c.get("varios") else None) for c in ex["campos"]}
    if None not in ini.values() and ex["cenas"][achar(ini)].get("ok"): falhas.append(f"{onde}: o bilhete inicial já resolve")
    s = achar(ex["solucao"])
    if s is None or not ex["cenas"][s].get("ok"): falhas.append(f"{onde}: a solução não resolve (cena {s})")
    if set(ex["solucao"]) != set(ids): falhas.append(f"{onde}: solução incompleta")
def ver(onde, ex):
    if ex["tipo"] == "codigo": python(onde, ex)
    if ex["tipo"] == "mesa": mesa(onde, ex)
    if ex["tipo"] == "cacar" and not ex["alvos"]: falhas.append(f"{onde}: sem alvo")
    for c in ex.get("contexto", []):
        if c["tipo"] == "codigo" and tx(c["arquivo"], "pt").endswith(".py"):
            n["leitura"] += 1
            for l in ("pt", "en"):
                try: ast.parse(tx(c["codigo"], l))
                except SyntaxError as e: falhas.append(f"{onde} [{l}]: código de leitura inválido: {e}")
for mid, m in C["missoes"].items():
    for k, ex in enumerate(m["etapas"] + [m["transf"]] + m["revisao"]): ver(f"{mid}.{k + 1}", ex)
for k, d in enumerate(C.get("projeto", {}).get("decisoes", [])):
    ver(f"projeto.{k + 1}", {"tipo": "escolha", **(d.get("lab") or {}), "contexto": d.get("contexto", [])})
print(", ".join(f"{v} {k}" for k, v in n.items()))
if falhas: print("FALHOU:\n  " + "\n  ".join(falhas)); sys.exit(1)
print("ok: todo o código e todos os bilhetes conferem nos dois idiomas")
