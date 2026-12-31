// Collie.dev: os sons do jogo, calculados na hora com Web Audio, sem nenhum arquivo. Apito do pastor e chocalho das ovelhas.
// Dois controles nos ajustes: os sons do jogo e a voz do bicho. Nada toca antes do primeiro toque da pessoa.
let ligado = true, voz = true, a = null, ultimo = 0;
export const somLigado = () => ligado;
export const vozLigada = () => voz;
export function ligarSons(sons, bicho) { ligado = !!sons; voz = !!bicho; }

const vezes = (n, f) => { for (let i = 0; i < n; i++) f(i); };
const METAL = [[1, 1, 1], [2.32, .5, .6], [4.25, .3, .35], [6.63, .15, .2]];
const mesa = (a, saida) => {
  const tom = (f, t, d, v, tipo = 'sine', { ate = f, ataque = 0.006, meio = 0 } = {}) => {
    const o = a.createOscillator(), g = a.createGain(); o.type = tipo; o.frequency.setValueAtTime(f, t);
    if (meio) o.frequency.exponentialRampToValueAtTime(meio, t + d * 0.4);
    o.frequency.exponentialRampToValueAtTime(ate, t + d);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + ataque); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    o.connect(g).connect(saida); o.start(t); o.stop(t + d + 0.03);
  };
  const sopro = (t, d, v, f, { ate = f, q = 1, ataque = 0.01, tipo = 'bandpass' } = {}) => {
    const n = Math.ceil(a.sampleRate * d), b = a.createBuffer(1, n, a.sampleRate), x = b.getChannelData(0); for (let i = 0; i < n; i++) x[i] = Math.random() * 2 - 1;
    const s = a.createBufferSource(), k = a.createBiquadFilter(), g = a.createGain(); s.buffer = b; k.type = tipo; k.Q.value = q; k.frequency.setValueAtTime(f, t); k.frequency.exponentialRampToValueAtTime(ate, t + d);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + ataque); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    s.connect(k).connect(g).connect(saida); s.start(t);
  };
  const sino = (f, t, d, v, p = [[1, 1, 1], [2, .4, .7], [3.01, .22, .45]], tipo = 'sine') => p.forEach(([m, w, e]) => tom(f * m, t, d * e, v * w, tipo));
  const batida = (f, t, d, v, tipo = 'triangle', cai = 0.55) => tom(f, t, d, v, tipo, { ate: f * cai, ataque: 0.003 });
  const voz = (t, d, v, alt, formas, { tremor = 0, q = 5, ataque = 0.04, solta = 0.35, tipo = 'sawtooth', ar = 0 } = {}) => {
    const o = a.createOscillator(), g = a.createGain(), linha = (p, L) => L.forEach((x, i) => i ? p.linearRampToValueAtTime(x, t + d * i / (L.length - 1)) : p.setValueAtTime(x, t));
    o.type = tipo; linha(o.frequency, alt.length > 1 ? alt : [alt[0], alt[0]]);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + ataque); g.gain.setValueAtTime(v, t + Math.max(ataque, d * (1 - solta))); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    let fim = g; if (tremor) { const m = a.createGain(), l = a.createOscillator(), p = a.createGain(); m.gain.value = 0.55; p.gain.value = 0.45; l.frequency.value = tremor; l.connect(p).connect(m.gain); g.connect(m); fim = m; l.start(t); l.stop(t + d); }
    formas.forEach(([L, w]) => { const k = a.createBiquadFilter(), z = a.createGain(); k.type = 'bandpass'; k.Q.value = q; linha(k.frequency, L.length > 1 ? L : [L[0], L[0]]); z.gain.value = w; o.connect(k).connect(z).connect(g); if (ar) sopro(t, d, v * w * ar, L[0], { ate: L.at(-1), q, ataque }); });
    fim.connect(saida); o.start(t); o.stop(t + d + 0.05);
  };
  return { tom, sopro, sino, batida, voz, a, saida };
};
const VOLUME = {certo: 0.38, erro: 0.37, pagina: 0.63, fim: 0.33, bicho: 0.21};
const SONS = {
  pagina: ({ sopro }, t) => { vezes(2, i => sopro(t + i * .13, .1, .4, 2600, { ate: 1500, q: .6, ataque: .03 })); return .28; },
  certo: ({ tom }, t) => { tom(1900, t, .16, .32, 'sine', { ate: 2700, ataque: .02 }); tom(1900, t + .2, .34, .32, 'sine', { meio: 3000, ate: 2500, ataque: .02 }); return .6; },
  erro: ({ tom, batida }, t) => { tom(2300, t, .45, .28, 'sine', { ate: 1300, ataque: .03 }); batida(290, t + .4, .08, .6); batida(230, t + .5, .1, .5); return .7; },
  fim: ({ tom, sino }, t) => { [[1568, 0, .15], [1976, .18, .15], [2349, .36, .3], [1976, .7, .15], [2637, .88, .7]].forEach(([f, d, e]) => tom(f * .95, t + d, e, .28, 'sine', { meio: f, ate: f, ataque: .02 })); [.1, .33, .5, .8, 1, 1.25, 1.4].forEach((d, i) => sino(690 + (i % 3) * 120, t + d, .25, .2, METAL)); return 1.8; },
  bicho: ({ voz }, t) => { [0, .32].forEach((d, i) => voz(t + d, .17, 1, [330, 560, 290], [[[600, 1150, 500], 1], [[1500, 2100, 1300], .6], [[3200], .25]], { q: 2.5, ar: .6, ataque: .012 })); voz(t + .85, .2, 1, [340, 600, 300], [[[600, 1250, 500], 1], [[1500, 2200, 1300], .6]], { q: 2.5, ar: .6, ataque: .012 }); return 1.15; } 
};
function tocar(nome) {
  if (document.hidden || (navigator.userActivation && !navigator.userActivation.hasBeenActive)) return;
  try {
    a ||= new (window.AudioContext || window.webkitAudioContext)();
    if (a.state === 'suspended') a.resume();
    const g = a.createGain(); g.gain.value = VOLUME[nome]; g.connect(a.destination);
    SONS[nome](mesa(a, g), a.currentTime + 0.02);
  } catch { /* sem áudio, sem problema */ }
}
// dois sons no mesmo instante viram um só
function efeito(nome) {
  if (!ligado || performance.now() - ultimo < 250) return;
  ultimo = performance.now(); tocar(nome);
}
export const som = { certo: () => efeito('certo'), erro: () => efeito('erro'), pagina: () => efeito('pagina'), fim: () => efeito('fim') };
let falou = 0;
export function vozDoBicho() {
  if (!voz || performance.now() - falou < 900) return;
  falou = performance.now(); tocar('bicho');
}
