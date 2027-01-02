![Collie, uma border collie desenhada a giz, na lousa do celeiro da Fazenda Lousa](img/og.jpg)

# Collie.dev

**Peça claro. Confira. Responda por isso.** · *Brief it. Check it. Own it.*

Jogo gratuito para aprender a **programar com agentes de IA** sem perder o controle: pedir, revisar, provar e dizer não. Faz parte da [Code Fauna](https://yucavalcante.com/code-fauna/).

[Jogar](https://yucavalcante.com/collie-dev/) · [Ementa](https://yucavalcante.com/collie-dev/ementa/) · [Aulas para ler](https://yucavalcante.com/collie-dev/aulas/) · [In English](#in-english)

## O que tem

- **12 mundos, 36 missões e um projeto final**: o que é evidência, bilhete, contexto, leitura de diff, testes, depuração, código antigo, permissões, instrução escondida e pacote falso, custo, vários agentes e entrega.
- **Missões extras**, que entraram depois e não contam para o certificado: “Boa especificação”, no mundo 3.
- **O Ajudante, um agente simulado**: a pessoa muda o bilhete ou a cerca e vê o que volta. Nenhuma IA roda no jogo, e ele diz isso.
- **Python de verdade no navegador** (Pyodide, em um worker): a pessoa escreve testes que precisam pegar versões erradas do código.
- **Meus combinados**: cada missão rende uma instrução, e no fim a pessoa baixa o próprio `AGENTS.md`.
- Português e inglês, celular e computador, teclado e leitor de tela, sem instalar nada. Certificado gratuito de 14 horas.
- Nenhuma ferramenta comercial é recomendada: três são apresentadas, com data, em uma missão extra. As fontes ficam em “Fontes e limites”, com data.

## Como rodar

```sh
python3 -m http.server 8765
# abra http://localhost:8765/
```

## Como é feito

HTML, CSS e JavaScript puros, sem etapa de build. O conteúdo é escrito em Python e vira JSON e páginas.

| Pasta | O que tem |
| --- | --- |
| `ferramentas/ato1.py` a `ato4.py`, `projeto_final.py` | missões e projeto, em PT e EN |
| `ferramentas/extras.py` | missões extras, fora das 36 do certificado |
| `ferramentas/conteudo.py` | peças de conteúdo e o glossário que traduz o código das missões |
| `ferramentas/gerar_conteudo.py` | gera `conteudo/jogo.json` |
| `ferramentas/gerar_paginas.py` | gera `index.html`, `ementa/`, `aulas/` e `404.html` |
| `ferramentas/arte/` | a arte de giz, desenhada por código |
| `js/python/` | o worker e o programa que roda os testes da pessoa |
| `js/jogo/quadros.js` | bilhete, diff e editor de Python |
| `supabase/esquema.sql` | tabela do progresso para quem usa a conta |

## Testes

```sh
python3 ferramentas/gerar_conteudo.py --conferir
python3 ferramentas/gerar_paginas.py --conferir
python3 ferramentas/conferir_respostas.py
python3 ferramentas/conferir_codigo.py   # roda todo o Python e todos os bilhetes, nos dois idiomas
node testes/textos.mjs
npm install --no-save playwright axe-core
node testes/jogo.mjs http://localhost:8765/
node testes/conta.mjs http://localhost:8765/
node testes/acessibilidade.mjs http://localhost:8765/
```

Sem acesso ao jsDelivr, baixe o pacote `pyodide@0.27.2` do npm e use `PYODIDE=/caminho/do/pacote`.

## In English

**Collie.dev** is a free game about **programming with AI agents** without losing control, set on a chalkboard farm with a border collie. Twelve worlds, 36 missions and a final project cover briefs, context, reading diffs, tests, debugging, legacy code, permissions, prompt injection, fake packages, real cost, several agents at once and delivery. The agent is simulated; Python runs for real in your browser. You leave with your own `AGENTS.md`. Play at <https://yucavalcante.com/collie-dev/?lang=en>.

## Licença

Código sob [AGPL-3.0](LICENSE). Textos e imagens sob [CC BY-NC-SA 4.0](LICENSE-CONTEUDO). Criado por [Yury Cavalcante](https://yucavalcante.com/).
