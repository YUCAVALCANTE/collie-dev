// Collie.dev: os quadros da mesa de trabalho. O diff, a trilha do Ajudante, a saída do terminal e o varal de provas, para ler;
// e os três exercícios próprios do jogo:
//   cacar   marcar no diff as linhas que respondem à pergunta
//   mesa    montar o bilhete (pedido, limites, contexto, permissões), soltar o Ajudante e ver o que volta. O Ajudante é simulado:
//           o mesmo bilhete dá sempre o mesmo resultado (conteudo/jogo.json, campo cenas)
//   codigo  escrever Python que roda de verdade no navegador (Pyodide), contra cada caso do exercício
// Nada depende só de cor: linha nova tem + e a palavra "entra", linha que saiu tem − e "sai"; prova tem ✓ ou ✕ e a palavra.
import { t, tx, L } from './i18n.js';
import { h, rico, limpar, anunciar } from './ui.js';
import { trecho, colorir, criarEditor } from './editor.js';
import { preparar, rodar, parar } from './python.js';

let serie = 0;
const oculto = s => h('span', { class: 'visualmente-oculto' }, s);
const dir = l => ({ '+': ['entra', '+', L('entra', 'added')], '-': ['sai', '−', L('sai', 'removed')] }[l[0]] || ['igual', '', '']);

// ---------- para ler ----------
export function quadroDiff({ arquivo, linhas }) {
  return h('figure', { class: 'quadro q-diff' }, h('figcaption', {}, h('b', {}, L('Diff', 'Diff')), ' ', h('code', {}, tx(arquivo))),
    h('ol', { class: 'df', tabindex: '0', 'aria-label': L(`Mudanças em ${tx(arquivo)}`, `Changes in ${tx(arquivo)}`) }, linhas.map(o => { const l = tx(o), [cls, sinal, nome] = dir(l);
      return h('li', { class: `df-l ${cls}` }, h('span', { class: 'df-s', 'aria-hidden': 'true' }, sinal), nome ? oculto(`${nome}: `) : null, h('code', {}, colorir(l.slice(1) || ' '))); })));
}
const VERBO = { le: () => L('leu', 'read'), edita: () => L('mudou', 'edited'), roda: () => L('rodou', 'ran'), plano: () => L('planejou', 'planned'), diz: () => L('disse', 'said'), pede: () => L('pediu', 'asked'), para: () => L('parou', 'stopped') };
export const quadroTrilha = passos => h('div', { class: 'quadro q-trilha' }, h('p', { class: 'q-tit' }, L('A trilha do Ajudante', 'The Helper\'s trail')), h('ol', { class: 'tr' }, passos.map(([k, x]) => h('li', { class: `tr-${k}` }, h('b', {}, VERBO[k]()), ' ', rico(x, 'span')))));
export const quadroSaida = (txt, titulo) => h('div', { class: 'quadro q-saida' }, h('p', { class: 'q-tit' }, titulo ? tx(titulo) : L('No terminal', 'In the terminal')), h('pre', { class: 'saida', tabindex: '0', role: 'region', 'aria-label': L('Saída do terminal', 'Terminal output') }, tx(txt)));
export const quadroCodigo = c => h('figure', { class: 'quadro q-codigo' }, h('figcaption', {}, h('code', {}, tx(c.arquivo))), /\.md$/.test(tx(c.arquivo)) ? texto(c) : trecho(tx(c.codigo), L(`Código de ${tx(c.arquivo)}`, `Code of ${tx(c.arquivo)}`)));
// um .md é texto, não Python: só os títulos ganham destaque
const texto = c => h('pre', { class: 'trecho', tabindex: '0', role: 'region', 'aria-label': L(`Texto de ${tx(c.arquivo)}`, `Text of ${tx(c.arquivo)}`) }, tx(c.codigo).split('\n').flatMap(l => [/^#/.test(l) ? h('b', { class: 'md-tit' }, l) : l, '\n']));
const varal = (itens, titulo) => h('div', { class: 'quadro q-varal' }, h('p', { class: 'q-tit' }, titulo || L('O varal de provas', 'The proof line')), h('ul', { class: 'varal' }, itens.map(([x, ok, extra]) => h('li', { class: ok ? 'passou' : 'nao' }, h('span', { class: 'vr-m', 'aria-hidden': 'true' }, ok ? '✓' : '✕'), h('span', {}, oculto(ok ? L('Certo: ', 'OK: ') : L('Problema: ', 'Problem: ')), rico(x, 'span'), extra ? h('small', {}, extra) : null)))));

// ---------- caçar no diff ----------
export function cacar(ex) {
  const n = ++serie, muda = ex.linhas.map((o, i) => [tx(o), i]).filter(([l]) => /^[+-]/.test(l)).map(([, i]) => i), caixas = {};
  const lista = h('div', { class: 'df df-cacar', role: 'group', 'aria-label': L(`Mudanças em ${tx(ex.arquivo)}: marque as linhas`, `Changes in ${tx(ex.arquivo)}: mark the lines`) }, ex.linhas.map((o, i) => {
    const l = tx(o), [cls, sinal, nome] = dir(l), corpo = [h('span', { class: 'df-s', 'aria-hidden': 'true' }, sinal), nome ? oculto(`${nome}: `) : null, h('code', {}, colorir(l.slice(1) || ' '))];
    if (!muda.includes(i)) return h('div', { class: `df-l ${cls}` }, h('span', { class: 'df-c' }), corpo);
    const id = `dl${n}-${i}`, c = h('input', { type: 'checkbox', id, onchange: () => lista.querySelectorAll('.certa,.errada').forEach(x => x.classList.remove('certa', 'errada')) }); caixas[i] = c;
    return h('div', { class: `df-l ${cls} df-m` }, h('span', { class: 'df-c' }, c), h('label', { for: id }, corpo));
  }));
  const certo = new Set(ex.alvos);
  return {
    el: h('div', { class: 'cacar' }, h('p', { class: 'instrucao' }, ex.alvos.length === 1 ? L('Marque **uma** linha.', 'Mark **one** line.').replace(/\*/g, '') : L(`Marque ${ex.alvos.length} linhas.`, `Mark ${ex.alvos.length} lines.`)),
      h('figure', { class: 'quadro q-diff' }, h('figcaption', {}, h('b', {}, 'Diff'), ' ', h('code', {}, tx(ex.arquivo))), lista)),
    focar: () => caixas[muda[0]],
    conferir() {
      const m = muda.filter(i => caixas[i].checked); if (!m.length) return { vazio: L('Marque pelo menos uma linha do diff.', 'Mark at least one line of the diff.') };
      const sobra = m.filter(i => !certo.has(i)), falta = ex.alvos.filter(i => !caixas[i].checked);
      m.forEach(i => caixas[i].closest('.df-l').classList.add(certo.has(i) ? 'certa' : 'errada'));
      if (!sobra.length && !falta.length) return { ok: true, detalhe: 'diff' };
      return { ok: false, quase: sobra.length + falta.length === 1, porque: sobra.length ? ex.porques?.[sobra[0]] : null, detalhe: `sobra ${sobra.length} falta ${falta.length}`,
        msg: [sobra.length ? L(`${sobra.length === 1 ? 'Uma linha marcada não é' : `${sobra.length} linhas marcadas não são`} o que se procura (com ✕).`, `${sobra.length === 1 ? 'One marked line isn\'t' : `${sobra.length} marked lines aren't`} what you're after (with ✕).`) : '', falta.length ? L(`Falta marcar ${falta.length}.`, `${falta.length} still to mark.`) : ''].join(' ').trim() };
    },
    travar() { Object.values(caixas).forEach(c => { c.disabled = true; }); },
  };
}

// ---------- a mesa: bilhete → Ajudante → o que voltou ----------
export const vale = (c, v, campos) => { const [k, op, x] = c, a = v[k];
  if (op === '=') return a === x; if (op === '!') return a !== x; if (op === 'tem') return a.includes(x); if (op === 'sem') return !a.includes(x);
  if (op === 'em') return x.includes(a);
  if (op === 'peso>') return campos.find(q => q.id === k).ops.filter(o => a.includes(o.id)).reduce((s, o) => s + (o.peso || 0), 0) > x; throw new Error(op); };
export const cenaDe = (ex, v) => ex.cenas.find(c => c.se.every(q => vale(q, v, ex.campos)));
export const inicialDe = ex => Object.fromEntries(ex.campos.map(c => [c.id, c.varios ? [...(c.ini || [])] : c.ini ?? null]));

export function mesa(ex) {
  const n = ++serie; let v = inicialDe(ex), solto = null, travado = false;
  const volta = h('div', { class: 'ms-volta' }), entradas = [], barras = {};
  const mudou = () => { if (solto) { volta.classList.add('velha'); solto = null; aviso.hidden = false; } pesa(); };
  const aviso = h('p', { class: 'ms-aviso', hidden: true }, ex.espec ? L('Você mudou o arquivo. Solte de novo para ver o que muda.', 'You changed the file. Send it again to see what changes.') : L('Você mudou o bilhete. Solte o Ajudante de novo para ver o que muda.', 'You changed the brief. Send the Helper again to see what changes.'));
  const campos = ex.campos.map((c, ci) => {
    const nome = `ms${n}-${ci}`;
    const ops = c.ops.map((o, i) => { const id = `${nome}-${i}`, inp = h('input', { type: c.varios ? 'checkbox' : 'radio', name: nome, id, value: o.id, onchange: () => { v[c.id] = c.varios ? c.ops.filter((_, k) => ent[k].checked).map(q => q.id) : o.id; mudou(); } }); return [inp, h('label', { for: id }, rico(o.t, 'span'), o.peso ? h('small', { class: 'ms-peso' }, L(`${o.peso} linhas`, `${o.peso} lines`)) : null)]; });
    const ent = ops.map(o => o[0]); entradas.push([c, ent]);
    const barra = c.limite ? h('div', { class: 'ms-barra' }, h('span', { class: 'ms-trilho' }, h('i')), h('span', { class: 'ms-conta' })) : null; if (barra) barras[c.id] = barra;
    return h('fieldset', { class: `ms-campo${c.varios ? '' : ' um'}` }, h('legend', {}, tx(c.rot)), c.nota ? rico(c.nota, 'p', { class: 'small' }) : null, ops.map(o => h('div', { class: 'ms-op' }, o)), barra);
  });
  function pesa() { for (const [id, b] of Object.entries(barras)) { const c = ex.campos.find(q => q.id === id), s = c.ops.filter(o => v[id].includes(o.id)).reduce((a, o) => a + (o.peso || 0), 0); b.querySelector('i').style.width = `${Math.min(100, s / c.limite * 100)}%`; b.classList.toggle('cheia', s > c.limite); b.querySelector('.ms-conta').textContent = L(`${s} de ${c.limite} linhas que cabem na atenção do Ajudante`, `${s} of ${c.limite} lines that fit in the Helper's attention`); } }
  const por = nv => { v = { ...v, ...structuredClone(nv) }; for (const [c, ent] of entradas) ent.forEach(i => { i.checked = c.varios ? v[c.id].includes(i.value) : v[c.id] === i.value; }); mudou(); };
  const falta = () => ex.campos.filter(c => !c.varios && v[c.id] == null);
  function soltar() {
    if (travado) return;
    const f = falta(); aviso.hidden = true;
    if (f.length) { limpar(volta).append(h('p', { class: 'ms-vazia', role: 'status' }, L(`Falta escolher: ${f.map(c => tx(c.rot)).join(', ')}.`, `Still to choose: ${f.map(c => tx(c.rot)).join(', ')}.`))); anunciar(volta.textContent); return; }
    solto = cenaDe(ex, v); volta.classList.remove('velha');
    limpar(volta).append(h('div', { class: 'ms-cena' }, solto.trilha ? quadroTrilha(solto.trilha) : null, solto.diff ? quadroDiff(solto.diff) : null, solto.saida ? quadroSaida(solto.saida) : null, solto.prova ? varal(solto.prova) : null, solto.arquivo ? quadroCodigo(solto.arquivo) : null));
    anunciar(L('O Ajudante voltou. Leia o que ele trouxe.', 'The Helper is back. Read what it brought.'));
    volta.scrollIntoView({ block: 'nearest', behavior: document.documentElement.classList.contains('sem-movimento') ? 'auto' : 'smooth' });
  }
  limpar(volta).append(h('div', { class: 'ms-vazia' }, h('img', { src: 'img/ajudante.webp', alt: '', width: 320, height: 320 }), h('p', {}, ex.espera ? tx(ex.espera) : L('O Ajudante está esperando o bilhete.', 'The Helper is waiting for the brief.'))));
  const el = h('div', { class: 'mesa' }, h('div', { class: 'ms-bilhete' }, h('p', { class: 'q-tit' }, ex.titulo ? tx(ex.titulo) : L('O bilhete', 'The brief')), campos,
    h('button', { type: 'button', class: 'btn azul ms-soltar', onclick: soltar }, ex.botao ? tx(ex.botao) : L('Soltar o Ajudante', 'Send the Helper')), h('p', { class: 'small ms-sim' }, ex.espec ? L('Simulação: aqui o mesmo arquivo dá sempre o mesmo resultado. Um agente real varia mais.', 'Simulation: here the same file always gives the same result. A real agent varies more.') : L('Simulação: aqui o mesmo bilhete dá sempre o mesmo resultado. Um agente real varia mais.', 'Simulation: here the same brief always gives the same result. A real agent varies more.'))), h('div', { class: 'ms-lado' }, aviso, volta));
  por(v); solto = null; aviso.hidden = true;
  return {
    el, focar: () => el.querySelector('input'), valores: () => structuredClone(v),
    recomecar: h('button', { type: 'button', class: 'btn vazado', onclick: () => { if (!travado) por(inicialDe(ex)); } }, L('Recomeçar', 'Start over')),
    conferir() {
      if (!solto) return { vazio: falta().length ? L('Complete o bilhete e solte o Ajudante antes de verificar.', 'Complete the brief and send the Helper before checking.') : L('Solte o Ajudante e leia o que voltou antes de verificar.', 'Send the Helper and read what came back before checking.') };
      return { ok: !!solto.ok, porque: solto.porque, detalhe: 'mesa' };
    },
    travar() { travado = true; el.querySelectorAll('input,.ms-soltar').forEach(x => { x.disabled = true; }); },
  };
}

// ---------- Python ----------
const ERROS = {
  SyntaxError: () => L('O Python não conseguiu ler esta linha. Confira os dois-pontos, os parênteses e as aspas.', 'Python couldn\'t read this line. Check colons, parentheses and quotes.'),
  IndentationError: () => L('O recuo está fora do lugar. Dentro de uma função, tudo começa quatro espaços à direita.', 'The indentation is off. Inside a function, everything starts four spaces to the right.'),
  NameError: () => L('Este nome não existe. Pode ser erro de digitação.', 'This name doesn\'t exist. It may be a typo.'),
  TypeError: () => L('Um valor tem o tipo errado, ou a função recebeu argumentos demais ou de menos.', 'A value has the wrong type, or the function got too many or too few arguments.'),
  ZeroDivisionError: () => L('Alguém dividiu por zero.', 'Something was divided by zero.'),
  MuitaSaida: () => L('O programa escreveu texto demais. Procure um laço que não termina.', 'The program printed too much. Look for a loop that never ends.'),
};
const lugar = r => (r.arq === 'seu_codigo.py' && r.linha ? L(`linha ${r.linha} do seu código`, `line ${r.linha} of your code`) : '');
function detalhe(r, espera) {
  if (r.estado === 'semteste') return L('Nenhuma função de teste encontrada. O nome precisa começar com test_.', 'No test function found. The name must start with test_.');
  if (r.estado === 'passou') return espera === 'falha' ? L('O seu teste passou aqui, então não pega este defeito.', 'Your test passed here, so it doesn\'t catch this defect.') : '';
  if (r.estado === 'falhou') return `${lugar(r) ? `${lugar(r)}: ` : ''}${r.codigo || ''}${r.deu != null ? L(` → deu ${r.deu}`, ` → got ${r.deu}`) : ''}`;
  return `${r.tipo}${lugar(r) ? `, ${lugar(r)}` : ''}: ${ERROS[r.tipo]?.() || r.msg}`;
}
export function codigo(ex) {
  let ult = null, rodando = false, falhas = 0;
  const painel = h('div', { class: 'cd-painel' }), estado = h('p', { class: 'cd-estado', role: 'status' });
  const ed = criarEditor({ codigo: tx(ex.inicial), rotulo: L(`Editor de Python: ${tx(ex.arquivo)}`, `Python editor: ${tx(ex.arquivo)}`), aoMudar: () => { if (ult) { painel.classList.add('velha'); ult = null; } } });
  const bRodar = h('button', { type: 'button', class: 'btn azul cd-rodar', onclick: () => (rodando ? parar() : executa()) }, L('Rodar', 'Run'));
  function espera(txt, extra) { limpar(estado).append(txt, extra || ''); }
  async function executa() {
    if (rodando) return null;
    rodando = true; bRodar.textContent = L('Parar', 'Stop');
    const lento = setTimeout(() => espera(L('Baixando o Python (uns 6 MB, só na primeira vez)…', 'Downloading Python (about 6 MB, first time only)…')), 700);
    const texto = ed.valor; // se a pessoa mexer enquanto roda, este resultado já nasce velho
    const r = await rodar({ codigo: texto, casos: ex.casos.map(c => ({ antes: tx(c.antes), depois: tx(c.depois), espera: c.espera })) }, () => { clearTimeout(lento); espera(L('Rodando…', 'Running…')); });
    clearTimeout(lento); rodando = false; bRodar.textContent = L('Rodar', 'Run'); painel.classList.remove('velha');
    if (r.semPython) {
      falhas++; ult = { semPython: true }; limpar(painel);
      limpar(estado).append(h('b', {}, L('O Python não abriu. ', 'Python didn\'t open. ')), L('Ele vem da internet, e a conexão pode ter caído. O seu código continua aqui.', 'It comes from the internet, and the connection may have dropped. Your code is still here.'), ' ',
        h('button', { type: 'button', class: 'btn vazado mini', onclick: executa }, t('tentarDeNovo')));
      anunciar(estado.textContent); return ult;
    }
    if (r.erro) { ult = { ok: false, tempo: r.erro.tipo }; limpar(painel); espera(r.erro.tipo === 'Parado' ? L('Parado.', 'Stopped.') : L('Passou de 8 segundos sem terminar. Procure um laço que não acaba.', 'It ran for over 8 seconds without finishing. Look for a loop that never ends.')); anunciar(estado.textContent); return ult; }
    espera(''); ult = r;
    limpar(painel).append(varal(r.casos.map((c, i) => [ex.casos[i].nome, c.ok, c.ok ? (ex.casos[i].espera === 'falha' && c.estado === 'falhou' ? detalhe({ ...c, estado: 'falhou' }) : '') : detalhe(c, ex.casos[i].espera)])), r.saida ? quadroSaida(r.saida) : '');
    anunciar(L(`${r.casos.filter(c => c.ok).length} de ${r.casos.length} certos`, `${r.casos.filter(c => c.ok).length} of ${r.casos.length} right`));
    if (ed.valor !== texto) { ult = null; painel.classList.add('velha'); }
    return r;
  }
  preparar();
  return {
    el: h('div', { class: 'cd' }, ex.fixo ? quadroCodigo({ arquivo: ex.fixo.arquivo, codigo: ex.fixo.codigo }) : null, h('div', { class: 'quadro q-editor' }, h('p', { class: 'q-tit' }, h('code', {}, tx(ex.arquivo)), h('small', {}, L('você escreve aqui', 'you write here'))), ed.el, h('div', { class: 'cd-pe' }, bRodar, estado)), painel),
    focar: () => ed.area, valores: () => ed.valor,
    escrever(v) { if (ed.area.readOnly) return; ed.valor = v; ult = null; limpar(painel); espera(''); },
    recomecar: h('button', { type: 'button', class: 'btn vazado', onclick: () => { if (!ed.area.readOnly) { ed.valor = tx(ex.inicial); limpar(painel); espera(''); } } }, L('Recomeçar', 'Start over')),
    async conferir() {
      let r = ult?.casos ? ult : await executa();
      while (r?.casos && !ult) r = await executa(); // mexeram no código durante a execução: vale o que está escrito agora
      if (!r) return { vazio: L('Espere o Python terminar.', 'Wait for Python to finish.') };
      if (r.semPython) return { vazio: L('O Python não abriu, então não dá para conferir agora. Tente de novo ou siga sem rodar.', 'Python didn\'t open, so it can\'t be checked now. Try again or go on without running it.'), semPython: true };
      if (r.tempo) return { ok: false, msg: L('O código não terminou de rodar.', 'The code didn\'t finish running.'), detalhe: 'tempo' };
      if (r.ok) return { ok: true, detalhe: 'python' };
      const i = r.casos.findIndex(c => !c.ok), er = r.casos.filter(c => !c.ok).length;
      return { ok: false, quase: er === 1 && r.casos.length > 2, porque: r.casos[i].estado === 'erro' && r.casos[i].arq === 'seu_codigo.py' ? null : ex.casos[i].porque, msg: L(`${er} de ${r.casos.length} provas com ✕. Veja o varal logo acima.`, `${er} of ${r.casos.length} checks with ✕. See the proof line just above.`), detalhe: `casos ${er}` };
    },
    travar() { ed.travar(); bRodar.disabled = true; },
  };
}
