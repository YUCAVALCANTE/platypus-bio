// Platypus.bio: os sons do jogo, calculados na hora com Web Audio, sem nenhum arquivo. Pipeta e pares de notas, como no DNA.
// Dois controles nos ajustes: os sons do jogo e a voz do bicho. Nada toca antes do primeiro toque da pessoa.
let ligado = true, voz = true, a = null, ultimo = 0;
export const somLigado = () => ligado;
export const vozLigada = () => voz;
export function ligarSons(sons, bicho) { ligado = !!sons; voz = !!bicho; }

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
  const gota = (f, t, v = 0.4, sobe = 2.2, d = 0.09) => tom(f, t, d, v, 'sine', { ate: f * sobe });
  const voz = (t, d, v, alt, formas, { tremor = 0, q = 5, ataque = 0.04, solta = 0.35, tipo = 'sawtooth', ar = 0 } = {}) => {
    const o = a.createOscillator(), g = a.createGain(), linha = (p, L) => L.forEach((x, i) => i ? p.linearRampToValueAtTime(x, t + d * i / (L.length - 1)) : p.setValueAtTime(x, t));
    o.type = tipo; linha(o.frequency, alt.length > 1 ? alt : [alt[0], alt[0]]);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + ataque); g.gain.setValueAtTime(v, t + Math.max(ataque, d * (1 - solta))); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    let fim = g; if (tremor) { const m = a.createGain(), l = a.createOscillator(), p = a.createGain(); m.gain.value = 0.55; p.gain.value = 0.45; l.frequency.value = tremor; l.connect(p).connect(m.gain); g.connect(m); fim = m; l.start(t); l.stop(t + d); }
    formas.forEach(([L, w]) => { const k = a.createBiquadFilter(), z = a.createGain(); k.type = 'bandpass'; k.Q.value = q; linha(k.frequency, L.length > 1 ? L : [L[0], L[0]]); z.gain.value = w; o.connect(k).connect(z).connect(g); if (ar) sopro(t, d, v * w * ar, L[0], { ate: L.at(-1), q, ataque }); });
    fim.connect(saida); o.start(t); o.stop(t + d + 0.05);
  };
  return { tom, sopro, gota, voz, a, saida };
};
const VOLUME = {certo: 0.43, erro: 0.54, pagina: 0.4, fim: 0.37, bicho: 0.55};
const SONS = {
  pagina: ({ sopro, gota }, t) => { sopro(t, .06, .3, 1800, { ate: 3000 }); gota(900, t + .06, .35, .55, .08); return .18; },
  certo: ({ gota, tom }, t) => { [[523, 784], [659, 988]].forEach(([p, q], i) => { gota(p, t + i * .16, .35, 1.25, .09); [p, q].forEach(f => tom(f * 1.25, t + .06 + i * .16, i ? .6 : .2, .2, 'triangle', { ataque: .01 })); }); return .9; },
  erro: ({ gota, tom }, t) => { gota(523, t, .35, .6, .1); [440, 466].forEach(f => tom(f, t + .08, .45, .26, 'triangle')); return .6; },
  fim: ({ gota, tom }, t) => { [[523, 784], [659, 988], [784, 1175], [659, 988], [880, 1319], [784, 1175], [1047, 1568]].forEach((L, i) => { gota(L[0], t + i * .16, .22, 1.2, .07); L.forEach(f => tom(f, t + .04 + i * .16, i > 5 ? 1 : .2, .2, 'triangle')); }); return 2.1; },
  bicho: ({ sopro, voz, gota }, t) => { voz(t, .5, .8, [210, 260, 170], [[[600, 900, 500], 1], [[1500], .4]], { q: 3, tremor: 23, ataque: .05 }); sopro(t + .6, .16, .7, 1700, { ate: 500, q: .8, ataque: .005 }); [0, .1, .17].forEach((d, i) => gota(380 + i * 110, t + .75 + d, .3, 2)); return 1.1; } 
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
