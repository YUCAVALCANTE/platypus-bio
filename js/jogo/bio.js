// Platypus.bio: as contas, sem tela. DNA, proteína, alinhamento, árvore, estatística e privacidade.
// Tudo tem semente fixa: a mesma configuração dá sempre o mesmo número, em qualquer aparelho. Roda no navegador e no Node (ferramentas/conferir_bancadas.mjs).
export function sorteio(semente) {
  let a = semente >>> 0, guarda = null;
  const u = () => { a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const g = () => { if (guarda != null) { const x = guarda; guarda = null; return x; } const r = Math.sqrt(-2 * Math.log(1 - u())), f = 2 * Math.PI * u(); guarda = r * Math.sin(f); return r * Math.cos(f); };
  const pois = m => { if (m > 60) return Math.max(0, Math.round(m + Math.sqrt(m) * g())); let k = 0, p = Math.exp(-m), s = p; const x = u(); while (x > s && k < 400) { k++; p *= m / k; s += p; } return k; };
  return { u, g, pois, i: n => Math.floor(u() * n) };
}

// ---------- letras ----------
const PAR = { A: 'T', T: 'A', C: 'G', G: 'C', U: 'A' };
export const complemento = s => [...s].map(c => PAR[c] || c).join('');
export const reverso = s => [...complemento(s)].reverse().join('');
export const rna = s => s.replaceAll('T', 'U');
// tabelas do NCBI, na ordem TCAG: 1 = padrão; 2 = mitocôndria de vertebrados
const TAB = { 1: 'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG', 2: 'FFLLSSSSYY**CCWWLLLLPPPPHHQQRRRRIIMMTTTTNNKKSS**VVVVAAAADDEEGGGG' };
export function amino(c, tab = 1) { const [a, b, d] = [...c.replaceAll('U', 'T')].map(x => 'TCAG'.indexOf(x)); return a < 0 || b < 0 || d < 0 || d === undefined ? 'X' : TAB[tab][a * 16 + b * 4 + d]; }
export function traduzir(s, { tab = 1, quadro = 0, parar = false } = {}) { let o = ''; for (let i = quadro; i + 3 <= s.length; i += 3) { const a = amino(s.slice(i, i + 3), tab); o += a; if (parar && a === '*') break; } return o; }
export const AMINO = { A: ['Alanina', 'Alanine'], R: ['Arginina', 'Arginine'], N: ['Asparagina', 'Asparagine'], D: ['Ácido aspártico', 'Aspartic acid'], C: ['Cisteína', 'Cysteine'], E: ['Ácido glutâmico', 'Glutamic acid'], Q: ['Glutamina', 'Glutamine'], G: ['Glicina', 'Glycine'], H: ['Histidina', 'Histidine'], I: ['Isoleucina', 'Isoleucine'], L: ['Leucina', 'Leucine'], K: ['Lisina', 'Lysine'], M: ['Metionina', 'Methionine'], F: ['Fenilalanina', 'Phenylalanine'], P: ['Prolina', 'Proline'], S: ['Serina', 'Serine'], T: ['Treonina', 'Threonine'], W: ['Triptofano', 'Tryptophan'], Y: ['Tirosina', 'Tyrosine'], V: ['Valina', 'Valine'], '*': ['Parada', 'Stop'] };
// o que uma edição fez com a proteína: igual, silenciosa, troca, parada, quadro, perda do início ou perda da parada
export function efeito(antes, depois, tab = 1) {
  if (antes === depois) return 'igual';
  if ((depois.length - antes.length) % 3) return 'quadro';
  const a = traduzir(antes, { tab, parar: true }), b = traduzir(depois, { tab, parar: true });
  if (a === b) return 'silenciosa';
  if (depois.length === antes.length && a[0] === 'M' && b[0] !== 'M') return 'inicio';
  if (depois.length === antes.length && a.endsWith('*') && !b.endsWith('*')) return 'semparada';
  if (b.endsWith('*') && b.length < a.length && depois.length === antes.length) return 'parada';
  if (depois.length !== antes.length) return 'tamanho';
  return [...a].filter((x, i) => x !== b[i]).length === 1 && a.length === b.length ? 'troca' : 'varias';
}

// ---------- alinhar ----------
export function pontuar(a, b, { acerto = 1, troca = -1, buraco = -2 } = {}) { let s = 0; for (let i = 0; i < Math.max(a.length, b.length); i++) { const x = a[i] || '-', y = b[i] || '-'; if (x === '-' && y === '-') continue; s += x === '-' || y === '-' ? buraco : x === y ? acerto : troca; } return s; }
export function alinhar(a, b, { acerto = 1, troca = -1, buraco = -2, local = false } = {}) {
  const n = a.length, m = b.length, H = Array.from({ length: n + 1 }, (_, i) => { const r = new Float64Array(m + 1); if (!local) r[0] = i * buraco; return r; }); if (!local) for (let j = 0; j <= m; j++) H[0][j] = j * buraco;
  let mi = n, mj = m, mx = local ? 0 : -Infinity;
  for (let i = 1; i <= n; i++) for (let j = 1; j <= m; j++) { const v = Math.max(H[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? acerto : troca), H[i - 1][j] + buraco, H[i][j - 1] + buraco, local ? 0 : -Infinity); H[i][j] = v; if (local && v > mx) { mx = v; mi = i; mj = j; } }
  let i = mi, j = mj, x = '', y = ''; const fim = [mi, mj];
  while (local ? H[i][j] > 0 : i > 0 || j > 0) {
    if (i && j && H[i][j] === H[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? acerto : troca)) { x = a[--i] + x; y = b[--j] + y; }
    else if (i && H[i][j] === H[i - 1][j] + buraco) { x = a[--i] + x; y = '-' + y; } else { x = '-' + x; y = b[--j] + y; }
  }
  const iguais = [...x].filter((c, k) => c === y[k]).length;
  return { pontos: local ? mx : H[n][m], a: x, b: y, iguais, buracos: [...x + y].filter(c => c === '-').length, identidade: x.length ? iguais / x.length : 0, trecho: x.length, ini: [i, j], fim };
}

// ---------- árvore ----------
export const diferenca = (a, b) => { let d = 0, n = 0; for (let i = 0; i < a.length; i++) if (a[i] !== '-' && b[i] !== '-' && a[i] !== 'N' && b[i] !== 'N') { n++; if (a[i] !== b[i]) d++; } return n ? d / n : 0; };
export const jukes = p => (p >= .749 ? 3 : -.75 * Math.log(1 - 4 * p / 3)); // Jukes-Cantor: corrige as trocas que se escondem uma sobre a outra
// neighbor joining (Saitou e Nei, 1987): devolve os grupos (bipartições) como conjuntos ordenados de folhas
export function vizinhos(D) {
  const n = D.length; let nos = Array.from({ length: n }, (_, i) => [i]), d = D.map(r => [...r]); const grupos = [];
  while (nos.length > 3) {
    const k = nos.length, s = d.map(r => r.reduce((a, b) => a + b, 0)); let q = Infinity, a = 0, b = 1;
    for (let i = 0; i < k; i++) for (let j = i + 1; j < k; j++) { const v = (k - 2) * d[i][j] - s[i] - s[j]; if (v < q - 1e-12) { q = v; a = i; b = j; } }
    const novo = [...nos[a], ...nos[b]].sort((x, y) => x - y); grupos.push(novo);
    const linha = []; for (let i = 0; i < k; i++) if (i !== a && i !== b) linha.push((d[a][i] + d[b][i] - d[a][b]) / 2);
    const fica = (_, i) => i !== a && i !== b; d = d.filter(fica).map((r, i) => [...r.filter(fica), linha[i]]); d.push([...linha, 0]); nos = nos.filter(fica); nos.push(novo);
  }
  return grupos;
}
const tem = (grupos, alvo, n) => { const k = [...alvo].sort((a, b) => a - b).join(), c = Array.from({ length: n }, (_, i) => i).filter(i => !alvo.includes(i)).join(); return grupos.some(g => g.join() === k || g.join() === c); };
export function apoio(seqs, alvos, { colunas = 0, ini = 0, corrige = true, vezes = 200, semente = 4 } = {}) {
  const S = seqs.map(s => (colunas ? s.slice(ini, ini + colunas) : s)), L = S[0].length, r = sorteio(semente), conta = alvos.map(() => 0), n = S.length;
  const dist = ix => { const D = Array.from({ length: n }, () => new Array(n).fill(0)); for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) { let d = 0; for (const x of ix) if (S[i][x] !== S[j][x]) d++; const p = d / ix.length; D[i][j] = D[j][i] = corrige ? jukes(p) : p; } return D; };
  for (let v = 0; v < vezes; v++) { const g = vizinhos(dist(Array.from({ length: L }, () => r.i(L)))); alvos.forEach((a, i) => { if (tem(g, a, n)) conta[i]++; }); }
  const g = vizinhos(dist([...Array(L).keys()])); return { apoio: conta.map(c => c / vezes), naArvore: alvos.map(a => tem(g, a, n)) };
}

// ---------- estatística ----------
export const media = v => v.reduce((a, b) => a + b, 0) / v.length;
const varia = v => { const m = media(v); return v.reduce((a, b) => a + (b - m) ** 2, 0) / (v.length - 1); };
function lgama(x) { const c = [76.18009172947146, -86.50532032941677, 24.01409824083091, -1.231739572450155, .1208650973866179e-2, -.5395239384953e-5]; let y = x, t = x + 5.5; t -= (x + .5) * Math.log(t); let s = 1.000000000190015; for (const q of c) s += q / ++y; return -t + Math.log(2.5066282746310005 * s / x); }
function betainc(a, b, x) {
  if (x <= 0) return 0; if (x >= 1) return 1;
  if (x > (a + 1) / (a + b + 2)) return 1 - betainc(b, a, 1 - x);
  let c = 1, d = 1 - (a + b) * x / (a + 1); d = 1 / (Math.abs(d) < 1e-30 ? 1e-30 : d); let h = d;
  for (let m = 1; m < 300; m++) { let e = m * (b - m) * x / ((a + 2 * m - 1) * (a + 2 * m)); d = 1 / (1 + e * d || 1e-30); c = 1 + e / c || 1e-30; h *= d * c; e = -(a + m) * (a + b + m) * x / ((a + 2 * m) * (a + 2 * m + 1)); d = 1 / (1 + e * d || 1e-30); c = 1 + e / c || 1e-30; const q = d * c; h *= q; if (Math.abs(q - 1) < 1e-12) break; }
  return Math.exp(lgama(a + b) - lgama(a) - lgama(b) + a * Math.log(x) + b * Math.log(1 - x)) * h / a;
}
// teste t de Welch, dos dois lados
export function testeT(a, b) { const va = varia(a) / a.length, vb = varia(b) / b.length, t = (media(a) - media(b)) / Math.sqrt(va + vb), g = (va + vb) ** 2 / (va ** 2 / (a.length - 1) + vb ** 2 / (b.length - 1)); return { t, g, p: betainc(g / 2, .5, g / (g + t * t)) }; }
export function bh(ps) { const n = ps.length, o = ps.map((p, i) => [p, i]).sort((a, b) => a[0] - b[0]), q = new Array(n); let m = 1; for (let k = n - 1; k >= 0; k--) { m = Math.min(m, o[k][0] * n / (k + 1)); q[o[k][1]] = m; } return q; }

// ---------- bancadas ----------
export const probErro = q => 10 ** (-q / 10);
let especies = null;
export const porEspecies = v => { especies = v; }, temEspecies = () => !!especies;
export const precisaEspecies = lab => lab === 'arvore';
const LAB = {
  // Genoma de mentira com 30 mil posições e 40 mudanças de verdade. As leituras erram na taxa que a qualidade delas anuncia. Uma parte vem de cópias da mesma molécula, com o mesmo erro.
  leituras({ qmin, min, copias, fundo = 20 }) {
    const r = sorteio(2026), N = 30000, V = 40; let achadas = 0, falsas = 0;
    for (let p = 0; p < N; p++) {
      const real = p < V, n = r.pois(fundo), votos = [0, 0, 0]; let base = 0;
      for (let k = 0; k < n; k++) {
        const boa = r.u() < .8, q = boa ? 30 + r.i(8) : 6 + r.i(10), alt = real && r.u() < .5, erra = r.u() < probErro(q), qual = r.i(3), quantas = r.u() < .015 ? 5 : 1, conta = copias === 'tirar' ? 1 : quantas; if (q < qmin) continue;
        if (alt && !erra) votos[0] += conta; else if (erra) votos[qual] += conta; else base += conta;
      }
      const m = Math.max(...votos); if (m >= min && m / (m + base) >= .15) { if (real && votos[0] === m) achadas++; else falsas++; }
    }
    return { achadas: achadas / V, falsas, chamadas: achadas + falsas, valem: achadas + falsas ? achadas / (achadas + falsas) : 0 };
  },
  // leituras de 150 letras caindo ao acaso num genoma de 60 mil (a conta de Lander e Waterman, 1988)
  cobertura({ fundo, tam = 150 }) {
    const G = 60000, r = sorteio(88), n = Math.round(fundo * G / tam), c = new Uint16Array(G); for (let k = 0; k < n; k++) { const i = r.i(G); for (let j = 0; j < tam; j++) c[(i + j) % G]++; }
    let z = 0, d = 0, m = Infinity; for (const x of c) { if (!x) z++; if (x >= 10) d++; if (x < m) m = x; } return { leiturasN: n, vazias: z / G, com10: d / G, menor: m, esperado: Math.exp(-fundo), perfil: Array.from({ length: 60 }, (_, i) => c[i * 40]) };
  },
  pontos({ a, b, troca, buraco, modo }) { const r = alinhar(a, b, { acerto: 1, troca, buraco, local: modo === 'local' }); return { pontos: r.pontos, identidade: r.identidade, buracos: r.buracos, trecho: r.trecho, linhas: [r.a, r.b], ini: r.ini }; },
  // procura uma palavra sorteada num arquivo de letras sorteadas: tudo o que aparece é coincidência
  acaso({ palavra, arquivo }) {
    const r = sorteio(77), B = new Uint8Array(arquivo); for (let i = 0; i < arquivo; i++) B[i] = r.i(4); let tot = 0; const vezes = 40;
    const masc = 4 ** palavra, conta = new Map(), alvos = Array.from({ length: vezes }, () => r.i(masc)); alvos.forEach(a => conta.set(a, 0));
    let h = 0; for (let i = 0; i < arquivo; i++) { h = (h * 4 + B[i]) % masc; if (i >= palavra - 1 && conta.has(h)) conta.set(h, conta.get(h) + 1); } for (const a of alvos) tot += conta.get(a);
    return { arquivo, achados: tot / vezes, conta: (arquivo - palavra + 1) / masc };
  },
  arvore({ colunas, conta = 'jc' }) {
    const ids = ['ornitorrinco', 'equidna', 'canguru', 'gamba', 'humano', 'boi', 'galinha', 'pato', 'curimba', 'salmao'], S = ids.map(i => especies.find(e => e.id === i)).map(e => e.cox1 + e.cytb);
    const r = apoio(S, [[0, 1], [6, 7], [2, 3, 4, 5], [0, 1, 2, 3]], { colunas, corrige: conta === 'jc' }); return { mono: r.apoio[0], aves: r.apoio[1], terios: r.apoio[2], comMarsupiais: r.apoio[3] };
  },
  // 2.000 genes, 100 mudam de verdade; 5% dos outros pareceriam mudar só por sorte
  expressao({ amostras, regra, lote = 'misturado' }) {
    const r = sorteio(310), G = 2000, V = 100, ps = []; const ef = lote === 'separado' ? 1.1 : 0;
    for (let g = 0; g < G; g++) { const e = g < V ? (r.u() < .5 ? -1 : 1) * 1.5 : 0, b = ef * r.g(), a = Array.from({ length: amostras }, () => r.g() * .7), c = Array.from({ length: amostras }, () => r.g() * .7 + e + b); ps.push(testeT(a, c).p); }
    const q = regra === 'bh' ? bh(ps) : regra === 'bonferroni' ? ps.map(p => Math.min(1, p * G)) : ps; let v = 0, f = 0; q.forEach((x, g) => { if (x < .05) (g < V ? v++ : f++); });
    return { verdadeiros: v, falsos: f, errados: v + f ? f / (v + f) : 0 };
  },
  // 600 participantes inventados: quantos ficam sozinhos quando se juntam as colunas que sobraram na planilha
  reident({ idade, lugar, raro }) {
    const r = sorteio(18), P = Array.from({ length: 600 }, () => { const cidade = Math.floor(8 * r.u() ** 2); return { idade: 18 + Math.floor(62 * (r.u() + r.u()) / 2), bairro: `${cidade}.${r.i(6)}`, cidade: String(cidade), estado: cidade < 5 ? 'a' : 'b', raro: r.u() < .02 ? 1 : 0 }; });
    const k = x => [idade === 'exata' ? x.idade : idade === '10' ? Math.floor(x.idade / 10) : idade === '20' ? Math.floor((x.idade - 18) / 21) : '', lugar === 'nada' ? '' : x[lugar], raro === 'mostrar' ? x.raro : ''].join('|'), c = new Map(); P.forEach(x => c.set(k(x), (c.get(k(x)) || 0) + 1));
    const t = P.map(x => c.get(k(x))); return { sozinhos: t.filter(x => x === 1).length / P.length, menorGrupo: Math.min(...t), menos5: t.filter(x => x < 5).length / P.length };
  },
};
const guarda = new Map();
export function experimento(lab, p) { const k = lab + JSON.stringify(p); if (!guarda.has(k)) { if (guarda.size > 80) guarda.delete(guarda.keys().next().value); guarda.set(k, LAB[lab](p)); } return guarda.get(k); }
