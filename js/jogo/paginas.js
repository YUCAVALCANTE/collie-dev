// Collie.dev: telas de leitura (a border collie de verdade, as fontes e os limites) e "Meus combinados", que monta um AGENTS.md
// com as regras que a pessoa aprendeu, para levar aos próprios projetos.
// O que se digita em "Meus combinados" fica só neste aparelho: não vai para a conta, nem para as métricas.
import { t, tx, L, getLang } from './i18n.js';
import { h, limpar, rico, rodape, bicho, anunciar } from './ui.js';
import * as E from './estado.js';
import { comExtras } from './progresso.js';

export const CONFERIDO = '2026-12-29';
const dataCurta = d => new Intl.DateTimeFormat(getLang() === 'en' ? 'en-GB' : 'pt-BR', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' }).format(new Date(d));
const voltar = () => h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante'));
const fonte = ([n, u]) => h('p', { class: 'fonte' }, L('Fonte: ', 'Source: '), h('a', { href: u, rel: 'noopener' }, n));
const conferido = () => h('p', { class: 'fonte' }, L('Conferido em ', 'Checked on '), dataCurta(CONFERIDO), '.');
const verbetes = v => v.map(([a, b, ...fs]) => h('section', { class: 'verbete' }, h('h2', {}, a), rico(b), fs.filter(Boolean).map(fonte)));

export function telaFontes(raiz) {
  const V = [
    [L('O Ajudante é uma simulação', 'The Helper is a simulation'), L('Nenhuma inteligência artificial roda dentro do jogo. As respostas do Ajudante foram escritas antes, para que o mesmo bilhete dê sempre o mesmo resultado e você consiga comparar. Um agente real varia de uma vez para outra, erra em lugares diferentes e muda a cada versão. O Python dos exercícios é de verdade.', 'No artificial intelligence runs inside the game. The Helper\'s answers were written beforehand, so the same brief always gives the same result and you can compare. A real agent varies from run to run, fails in different places and changes with every version. The Python in the exercises is real.')],
    [L('Quase certo é o caso mais comum', 'Almost right is the common case'), L('Na pesquisa de 2025 do Stack Overflow, 66% das pessoas disseram gastar mais tempo corrigindo código de IA quase certo. Só 29% disseram confiar na precisão das ferramentas.', 'In Stack Overflow\'s 2025 survey, 66% said they spend more time fixing almost-right AI code. Only 29% said they trust the tools\' accuracy.'), ['Stack Overflow Blog, 12/2025', 'https://stackoverflow.blog/2025/12/29/developers-remain-willing-but-reluctant-to-use-ai-the-2025-developer-survey-results-are-here/']],
    [L('Sentir que foi mais rápido não é medir', 'Feeling faster isn\'t measuring'), L('No começo de 2025, um experimento da METR com 16 pessoas experientes em projetos que elas já conheciam mediu tarefas 19% mais demoradas com IA, embora elas achassem que tinham ido mais rápido. Em fevereiro de 2026 a própria METR avisou que o quadro provavelmente mudou para melhor, e que os dados novos são fracos demais para cravar quanto. A lição que fica é medir as suas tarefas.', 'In early 2025, a METR experiment with 16 people experienced in projects they already knew measured tasks taking 19% longer with AI, although they believed they had been faster. In February 2026 METR itself said things have probably improved, and that the new data is too weak to say by how much. The lesson that stands is to measure your own tasks.'), ['METR, 02/2026', 'https://metr.org/blog/2026-02-24-uplift-update/']],
    [L('Pacote que não existe', 'Packages that don\'t exist'), L('Um estudo apresentado na USENIX Security 2025 gerou 576 mil trechos de código com 16 modelos. Em média, pelo menos 5,2% dos pacotes citados por modelos comerciais e 21,7% dos citados por modelos abertos não existiam. Alguém pode registrar esses nomes com código malicioso.', 'A study presented at USENIX Security 2025 generated 576,000 code samples with 16 models. On average, at least 5.2% of the packages named by commercial models and 21.7% of those named by open models did not exist. Someone can register those names with malicious code.'), ['USENIX Security 2025', 'https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen']],
    [L('Os riscos dos agentes', 'The risks of agents'), L('O mundo do Lobo segue a lista da OWASP para aplicações com agentes: objetivo sequestrado por texto alheio, ferramenta mal usada, privilégio demais, cadeia de fornecimento, confiança excessiva das pessoas, entre outros.', 'The Wolf world follows OWASP\'s list for agentic applications: goals hijacked by someone else\'s text, tool misuse, excess privilege, supply chain, people trusting too much, among others.'), ['OWASP Top 10 for Agentic Applications', 'https://genai.owasp.org/top-10-for-agentic-applications-2026/']],
    [L('O arquivo AGENTS.md', 'The AGENTS.md file'), L('É um formato aberto, em texto simples, para dizer a um agente como o projeto funciona. Várias ferramentas leem esse arquivo; confira se a sua lê e qual nome ela espera. É orientação, não é cerca: o que não pode acontecer precisa de permissão bloqueada, não só de um pedido.', 'It\'s an open, plain-text format for telling an agent how a project works. Several tools read it; check whether yours does and which name it expects. It is guidance, not a fence: what must not happen needs a blocked permission, not just a request.'), ['agents.md', 'https://agents.md/']],
    [L('Três agentes, nenhuma recomendação', 'Three agents, no recommendation'), L('A missão extra do mundo 3 apresenta o Claude Code, o Codex e o Cursor, que passou a se chamar Grok Build em 30 de novembro de 2026. O jogo não tem ligação com nenhuma dessas empresas. Nomes, arquivos e preços mudam rápido: esta lista foi conferida em 2 de janeiro de 2027.', 'The extra mission in world 3 presents Claude Code, Codex and Cursor, which was renamed Grok Build on 30 November 2026. The game has no ties to any of these companies. Names, files and prices change fast: this list was checked on 2 January 2027.'),
      ['Claude Code', 'https://code.claude.com/docs/en/memory'], ['Codex', 'https://developers.openai.com/codex/guides/agents-md'], ['Grok Build', 'https://grok.com/news/cursor-is-now-grok-build']]];
  limpar(raiz).append(h('div', { class: 'pagina' }, voltar(), h('article', { class: 'papel' }, h('h1', { tabindex: '-1' }, t('fontes')), h('p', { class: 'lead' }, L('De onde vêm os números do jogo, e o que ele não promete. Este assunto muda rápido: olhe a data.', 'Where the game\'s numbers come from, and what it doesn\'t promise. This subject moves fast: look at the date.')), verbetes(V), conferido()), rodape()));
  raiz.querySelector('h1').focus();
}

export function telaRaca(raiz) {
  const V = [
    [L('Feita para conduzir, não para agarrar', 'Made to drive, not to grab'), L('A border collie move ovelhas quase sem encostar: agacha, encara e espera o rebanho andar. Quem pastoreia chama esse olhar fixo de *eye*. É o jeito deste jogo: condução, e não força.', 'The border collie moves sheep almost without touching them: it crouches, stares and waits for the flock to move. Shepherds call that fixed gaze the *eye*. It\'s this game\'s way too: guiding, not forcing.')],
    [L('Um cão calado mudou a raça', 'A quiet dog changed the breed'), L('Old Hemp nasceu em setembro de 1893, na Nortúmbria, norte da Inglaterra. Trabalhava quieto e as ovelhas respondiam com facilidade; o jeito dele virou o jeito da raça.', 'Old Hemp was born in September 1893 in Northumberland, in the north of England. He worked quietly and sheep responded to him easily; his style became the breed\'s style.'), ['Wikipedia: Border Collie', 'https://en.wikipedia.org/wiki/Border_collie']],
    [L('O nome é o lugar', 'The name is the place'), L('*Border* é a fronteira entre a Inglaterra e a Escócia, de onde a raça vem. O nome aparece em 1915, com James Reid, da sociedade internacional de cães pastores.', '*Border* is the border between England and Scotland, where the breed comes from. The name appears in 1915, with James Reid of the International Sheep Dog Society.')],
    [L('1.022 brinquedos pelo nome', '1,022 toys by name'), L('A Chaser aprendeu o nome de 1.022 objetos em três anos de treino, e sabia separar o nome da coisa da ordem do que fazer com ela. O estudo saiu em 2011.', 'Chaser learned the names of 1,022 objects over three years of training, and could tell the name of a thing apart from the command about it. The study came out in 2011.'), ['ScienceDaily, 01/2011', 'https://www.sciencedaily.com/releases/2011/01/110106144252.htm']]];
  limpar(raiz).append(h('div', { class: 'pagina' }, voltar(), h('article', { class: 'papel' }, h('div', { class: 'raca-topo' }, h('div', {}, h('p', { class: 'kicker' }, L('Raça de cão pastor', 'Sheepdog breed')), h('h1', { tabindex: '-1' }, t('raca')), h('p', { class: 'lead' }, L('A do jogo é de giz. A de verdade precisa de pasto, trabalho e muita companhia.', 'The one in the game is made of chalk. The real one needs fields, work and plenty of company.'))), bicho('collie')), verbetes(V), conferido()), rodape()));
  raiz.querySelector('h1').focus();
}

// ---------- meus combinados ----------
const CHAVE = 'collie-dev:combinados';
const base = () => ({ projeto: '', rodar: '', testar: '', proibido: '', extra: '', marcados: null });
const ler = () => { try { const j = JSON.parse(localStorage.getItem(CHAVE)); if (j && typeof j === 'object') return { ...base(), ...j }; } catch { /* sem armazenamento */ } return base(); };

export function telaCombinados(C, raiz) {
  const K = ler(), feita = id => !!E.estado().missoes[id]?.concluida, todos = comExtras(C).filter(id => C.missoes[id].combinado);
  if (!Array.isArray(K.marcados)) K.marcados = null; // null = acompanha o que a pessoa já concluiu
  const marcado = id => (K.marcados ? K.marcados.includes(id) : feita(id));
  const guardar = () => { try { localStorage.setItem(CHAVE, JSON.stringify(K)); } catch { /* sem armazenamento */ } };
  const limpo = s => s.replace(/`/g, '').trim();
  const texto = () => {
    const l = [`# ${limpo(K.projeto) || L('Nome do projeto', 'Project name')}`, ''];
    const cmd = [[L('Rodar o projeto', 'Run the project'), K.rodar], [L('Rodar os testes', 'Run the tests'), K.testar]].filter(([, v]) => limpo(v));
    if (cmd.length) l.push(L('## Comandos', '## Commands'), ...cmd.map(([r, v]) => `- ${r}: \`${limpo(v)}\``), '');
    if (limpo(K.proibido)) l.push(L('## Não mexer sem perguntar', '## Do not touch without asking'), ...K.proibido.split(',').map(limpo).filter(Boolean).map(x => `- \`${x}\``), '');
    C.atos.forEach((a, i) => { const ids = todos.filter(id => C.mundos[C.missoes[id].mundo - 1].ato === i + 1 && marcado(id)); if (ids.length) l.push(`## ${tx(a.combinados)}`, ...ids.map(id => `- ${tx(C.missoes[id].combinado)}`), ''); });
    if (limpo(K.extra)) l.push(L('## Também', '## Also'), `- ${K.extra.trim()}`, '');
    return l.join('\n').trimEnd() + '\n';
  };
  const pre = h('pre', { class: 'saida', tabindex: '0', role: 'region', 'aria-label': 'AGENTS.md' }), aviso = h('p', { class: 'cd-estado', role: 'status' });
  const pintar = () => { pre.textContent = texto(); };
  const usou = msg => { E.ajustar('combinados', 1); aviso.textContent = msg; anunciar(msg); };
  const campo = (k, rot, ex) => { const i = h('input', { id: `cb-${k}`, type: 'text', autocomplete: 'off', maxlength: '160', value: K[k], oninput: () => { K[k] = i.value; guardar(); pintar(); } }); return h('div', { class: 'cb-campo' }, h('label', { for: `cb-${k}` }, rot), i, h('small', {}, L('Exemplo: ', 'Example: '), ex)); };
  const grupo = (a, i) => { const ids = todos.filter(id => C.mundos[C.missoes[id].mundo - 1].ato === i + 1);
    return h('fieldset', { class: 'cb-grupo' }, h('legend', {}, tx(a.combinados)), ids.map(id => { const c = h('input', { type: 'checkbox', id: `cb-${id}`, onchange: () => { const at = todos.filter(marcado); K.marcados = c.checked ? [...at, id] : at.filter(x => x !== id); guardar(); pintar(); } }); c.checked = marcado(id);
      return h('div', { class: 'cb-op' }, c, h('label', { for: `cb-${id}` }, rico(C.missoes[id].combinado, 'span'), feita(id) ? null : h('small', { class: 'novo' }, ' ', L(`(aparece ${C.missoes[id].extra ? 'na missão extra do' : 'no'} mundo ${C.missoes[id].mundo})`, `(comes up in ${C.missoes[id].extra ? 'the extra mission of ' : ''}world ${C.missoes[id].mundo})`)))); })); };
  limpar(raiz).append(h('div', { class: 'pagina' }, voltar(), h('article', { class: 'papel' }, h('h1', { tabindex: '-1' }, t('combinados')),
    h('p', { class: 'lead' }, L('Monte aqui o arquivo de instruções do seu projeto. Ele já vem com o que você aprendeu nas missões; tire o que não serve e complete com o que só você sabe.', 'Build your project\'s instruction file here. It starts with what you learned in the missions; drop what doesn\'t fit and add what only you know.')),
    h('p', { class: 'small' }, L('O que você escreve fica só neste aparelho. Não ponha senha nem chave aqui: este arquivo vai junto com o código.', 'What you type stays on this device only. Don\'t put passwords or keys here: this file travels with the code.')),
    h('div', { class: 'cb-campos' }, campo('projeto', L('Nome do projeto', 'Project name'), L('Loja da Nina', 'Nina\'s shop')), campo('rodar', L('Como roda', 'How it runs'), 'python app.py'), campo('testar', L('Como testa', 'How it\'s tested'), 'pytest -q'), campo('proibido', L('Não mexer sem perguntar (separe por vírgula)', 'Don\'t touch without asking (comma separated)'), 'migrations/, .env')),
    C.atos.map(grupo), campo('extra', L('Mais um combinado seu', 'One more agreement of yours'), L('Datas sempre no formato 2026-12-29.', 'Dates always as 2026-12-29.')),
    h('div', { class: 'quadro' }, h('p', { class: 'q-tit' }, h('code', {}, 'AGENTS.md')), pre),
    h('p', { class: 'acoes' }, h('button', { type: 'button', class: 'btn giz', onclick: () => { const u = URL.createObjectURL(new Blob([texto()], { type: 'text/markdown' })), a = h('a', { href: u, download: 'AGENTS.md' }); a.click(); setTimeout(() => URL.revokeObjectURL(u), 1000); usou(L('Arquivo AGENTS.md baixado.', 'AGENTS.md downloaded.')); } }, L('Baixar o AGENTS.md', 'Download AGENTS.md')),
      h('button', { type: 'button', class: 'btn vazado', onclick: async () => { try { await navigator.clipboard.writeText(texto()); usou(L('Texto copiado.', 'Text copied.')); } catch { aviso.textContent = L('Não deu para copiar. Baixe o arquivo.', 'Couldn\'t copy. Download the file instead.'); } } }, L('Copiar o texto', 'Copy the text'))), aviso,
    h('p', { class: 'small' }, L('Arquivo curto é mais seguido: guarde os dez ou quinze combinados que fazem falta no seu projeto e desmarque o resto. Instrução orienta, não impede. Para o que não pode acontecer de jeito nenhum, bloqueie a permissão.', 'Short files get followed more: keep the ten or fifteen agreements your project really needs and untick the rest. Instructions guide, they don\'t prevent. For what must never happen, block the permission.'))), rodape()));
  pintar(); raiz.querySelector('h1').focus();
}
