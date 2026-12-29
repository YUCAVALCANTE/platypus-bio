// Platypus.bio: os exercícios próprios do jogo, todos com botões de verdade (dedo, mouse ou teclado) e com a letra sempre escrita.
//   fita     completar uma fita: complemento, reverso complementar, RNA ou proteína
//   lente    mudar o DNA e ver o efeito em três ampliações: letras, proteína e organismo
//   pilha    ler uma pilha de leituras e decidir o que cada posição sustenta
//   alinhar  pôr buracos à mão até as letras parecidas ficarem frente a frente
//   arvore   achar o ancestral comum mais recente e girar galhos
import { tx, L } from './i18n.js';
import { h, s, rico, limpar, anunciar } from './ui.js';
import { complemento, reverso, rna, traduzir, amino, AMINO, efeito, pontuar } from './bio.js';

let serie = 0;
const oculto = x => h('span', { class: 'visualmente-oculto' }, x);
export const letra = (c, extra = '') => h('span', { class: `lt lt-${c === '·' || c === '-' ? 'vazio' : c} ${extra}`, 'aria-hidden': 'true' }, c === '-' ? '–' : c);
const nomeAA = a => (a === '*' ? L('parada', 'stop') : L(...(AMINO[a] || ['?', '?'])));
const botao = (rot, cls, fn, mais = {}) => h('button', { type: 'button', class: `btn mini ${cls}`, onclick: fn, ...mais }, rot);
const conta = (seq, de = 0) => h('span', { class: 'fita-num', 'aria-hidden': 'true' }, String(de + 1));

// ---------- fita ----------
// 5′ e 3′ ficam presos à primeira e à última letra, mesmo quando a fita quebra em duas linhas
const ponta = (x, onde) => h('span', { class: `ponta ${onde}`, 'aria-hidden': 'true' }, x);
export function fita(ex) {
  const seq = ex.seq, prot = ex.modo === 'proteina', certo = prot ? traduzir(seq, { tab: ex.tabela || 1 }) : ex.modo === 'reverso' ? reverso(seq) : ex.modo === 'rna' ? rna(seq) : complemento(seq);
  const n = certo.length, tem = Array.from({ length: n }, (_, i) => (ex.dadas || []).includes(i) ? certo[i] : ''), fixas = new Set(ex.dadas || []), errou = new Set();
  let aqui = tem.findIndex(x => !x), travado = false;
  const teclas = prot ? ex.teclas : ex.modo === 'rna' ? 'ACGU' : 'ACGT', linha = h('ol', { class: `fita ${prot ? 'fita-prot' : ''}`, 'aria-label': tx(ex.rotulo) || L('Fita para completar', 'Strand to complete') });
  const pontas = ex.modo === 'complemento' ? ['3′', '5′'] : prot ? ['', ''] : ['5′', '3′'];
  const nome = (i, x) => `${L('Posição', 'Position')} ${i + 1}, ${prot ? L('trinca', 'codon') + ' ' + seq.slice(i * 3, i * 3 + 3) : ex.modo === 'reverso' ? '' : L('de frente para', 'facing') + ' ' + seq[i]}: ${x ? (prot ? nomeAA(x) : x) : L('vazia', 'empty')}`.replace(', :', ':');
  function pintar(foco) {
    limpar(linha).append(Array.from({ length: n }, (_, i) => h('li', { class: `${!prot && i % 3 === 0 ? 'abre' : ''}` }, i % 5 === 0 ? conta(0, i) : null, !prot && ex.modo !== 'reverso' && (i === 0 || i === n - 1) ? ponta(i ? '3′' : '5′', 'cima') : null, pontas[0] && (i === 0 || i === n - 1) ? ponta(pontas[i ? 1 : 0], ex.modo === 'reverso' ? 'cima' : 'baixo') : null,
      ex.modo === 'reverso' ? null : prot ? h('span', { class: 'trinca' }, [...seq.slice(i * 3, i * 3 + 3)].map(c => letra(c))) : letra(seq[i]), ex.modo === 'complemento' ? h('i', { class: 'par', 'aria-hidden': 'true' }) : null,
      h('button', { type: 'button', class: `casa ${i === aqui && !travado ? 'aqui' : ''} ${errou.has(i) ? 'errada' : ''} ${fixas.has(i) ? 'dada' : ''}`, 'aria-label': nome(i, tem[i]) + (errou.has(i) ? L(', errada', ', wrong') : ''), 'aria-current': i === aqui && !travado ? 'true' : null, disabled: travado || fixas.has(i), onclick: () => { aqui = i; pintar(true); } }, tem[i] ? letra(tem[i], prot ? 'aa' : '') : h('span', { 'aria-hidden': 'true' }, '?')))));
    if (foco) linha.querySelectorAll('button')[aqui]?.focus({ preventScroll: true });
  }
  const por = c => { if (travado || aqui < 0) return; tem[aqui] = c; errou.delete(aqui); anunciar(nome(aqui, c)); let k = aqui + 1; while (k < n && (fixas.has(k) || tem[k])) k++; if (k >= n) { const v = tem.findIndex(x => !x); k = v < 0 ? aqui : v; } aqui = k; pintar(); };
  const teclado = h('div', { class: 'teclas', role: 'group', 'aria-label': L('Letras', 'Letters') }, [...teclas].map(c => h('button', { type: 'button', class: 'tecla', 'aria-label': prot ? `${c}, ${nomeAA(c)}` : c, onclick: () => por(c) }, letra(c, prot ? 'aa' : ''), prot ? h('small', { 'aria-hidden': 'true' }, nomeAA(c)) : null)), botao(L('Apagar', 'Erase'), 'vazado', () => { if (travado) return; let k = aqui; if (!tem[k]) { k--; while (k >= 0 && fixas.has(k)) k--; } if (k >= 0) { tem[k] = ''; errou.delete(k); aqui = k; pintar(); } }));
  pintar();
  const caixa = h('div', { class: 'fita-caixa' }, ex.modo === 'reverso' ? h('div', { class: 'fita-dada' }, h('p', { class: 'q-tit' }, L('A fita que você tem', 'The strand you have')), h('ol', { class: 'fita' }, [...seq].map((c, i) => h('li', {}, i % 5 === 0 ? conta(0, i) : null, i === 0 || i === seq.length - 1 ? ponta(i ? '3′' : '5′', 'cima') : null, letra(c))), oculto(seq))) : null,
    ex.modo === 'reverso' ? h('p', { class: 'q-tit' }, L('O reverso complementar, também de 5′ para 3′', 'The reverse complement, also from 5′ to 3′')) : null, h('div', { class: 'fita-molde' }, linha), teclado);
  caixa.addEventListener('keydown', e => { const c = e.key.toUpperCase(); if (!e.ctrlKey && !e.metaKey && !e.altKey && c.length === 1 && teclas.includes(c)) { e.preventDefault(); por(c); } else if (e.key === 'Backspace') { e.preventDefault(); teclado.lastChild.click(); } });
  return {
    el: caixa, focar: () => linha.querySelector('button:not([disabled])'), recomecar: botao(L('Recomeçar', 'Start over'), 'vazado', () => { if (travado) return; tem.forEach((_, i) => { if (!fixas.has(i)) tem[i] = ''; }); errou.clear(); aqui = tem.findIndex(x => !x); pintar(); }),
    resolver() { [...certo].forEach((c, i) => { tem[i] = c; }); pintar(); },
    conferir() {
      if (tem.some(x => !x)) return { vazio: L(`Faltam ${tem.filter(x => !x).length} casas.`, `${tem.filter(x => !x).length} boxes to go.`) };
      errou.clear(); tem.forEach((x, i) => { if (x !== certo[i]) errou.add(i); }); if (!errou.size) return { ok: true, detalhe: 'fita' };
      const k = [...errou][0]; aqui = k; pintar(); const dir = ex.modo === 'reverso' && tem.join('') === complemento(seq);
      return { ok: false, quase: errou.size === 1, detalhe: `erradas ${errou.size}`, porque: dir ? { pt: 'Você escreveu o complemento, mas ainda na ordem antiga. A outra fita se lê a partir da outra ponta: comece pela última letra.', en: 'You wrote the complement, but still in the old order. The other strand is read from the other end: start with the last letter.' } : null, msg: L(`${errou.size === 1 ? 'Uma casa não combina' : `${errou.size} casas não combinam`}, começando na posição ${k + 1} (com ✕).`, `${errou.size === 1 ? 'One box doesn\'t match' : `${errou.size} boxes don't match`}, starting at position ${k + 1} (with ✕).`) };
    },
    travar() { travado = true; errou.clear(); pintar(); teclado.querySelectorAll('button').forEach(b => { b.disabled = true; }); },
  };
}

// ---------- lente: três ampliações ----------
const EFEITO = { igual: () => L('Nada mudou ainda.', 'Nothing has changed yet.'), silenciosa: () => L('O DNA mudou e a proteína ficou igual: mudança **silenciosa**.', 'The DNA changed and the protein stayed the same: a **silent** change.'), troca: () => L('**Um aminoácido** foi trocado por outro.', '**One amino acid** was swapped for another.'), inicio: () => L('Você mexeu no ATG do começo. O ribossomo pode não começar ali: é a **perda do início** (*start lost*).', 'You changed the starting ATG. The ribosome may not start there: that is a **start lost** change.'), semparada: () => L('Você desfez a parada, e a leitura passaria do fim: é a **perda da parada** (*stop lost*).', 'You removed the stop, so reading would run past the end: that is a **stop lost** change.'), varias: () => L('Mais de um aminoácido mudou.', 'More than one amino acid changed.'), parada: () => L('Surgiu uma **parada antes da hora**: a proteína sai cortada.', 'An **early stop** appeared: the protein is cut short.'), quadro: () => L('O **quadro de leitura** saiu do lugar: daqui em diante as trincas são outras.', 'The **reading frame** shifted: from here on the codons are different.'), tamanho: () => L('Entraram ou saíram trincas inteiras: o quadro continua no lugar.', 'Whole codons came or went: the frame stays in place.') };
export function lente(ex) {
  const n = ++serie, tab = ex.tabela || 1, original = ex.seq, max = ex.max || 1, ops = ex.ops || ['trocar'];
  let seq = original, passos = [], sel = -1, vista = 'letras', travado = false; const palco = h('div', { class: 'lente-palco' }), estado = h('p', { class: 'lente-efeito', role: 'status' }), cont = h('p', { class: 'small' });
  const vistas = [['organismo', L('Organismo', 'Organism')], ['molecula', L('Proteína', 'Protein')], ['letras', L('Letras', 'Letters')]];
  const seletor = h('div', { class: 'lente-objetivas', role: 'group', 'aria-label': L('Ampliação', 'Magnification') }, vistas.map(([id, r], i) => h('button', { type: 'button', class: 'objetiva', 'data-v': id, 'aria-pressed': 'false', onclick: () => { vista = id; pintar(); } }, h('small', { 'aria-hidden': 'true' }, ['1×', '10×', '100×'][i]), r)));
  const teclado = h('div', { class: 'teclas', role: 'group', 'aria-label': L('Mudar a letra escolhida', 'Change the chosen letter') });
  const muda = (novo, foco) => { if (travado) return; passos.push(seq); seq = novo; pintar(); if (foco != null) palco.querySelectorAll('.lt-bt')[Math.min(foco, seq.length - 1)]?.focus({ preventScroll: true }); };
  const cadeia = x => h('ol', { class: 'cadeia' }, [...x].map((a, i) => h('li', { class: `conta ${a === '*' ? 'fim-aa' : ''} ${traduzir(original, { tab, parar: true })[i] !== a ? 'mudou' : ''}` }, h('span', { 'aria-hidden': 'true' }, a === '*' ? '■' : a), oculto(nomeAA(a)))));
  function pintar() {
    const p0 = traduzir(original, { tab, parar: true }), p1 = traduzir(seq, { tab, parar: true }), ef = efeito(original, seq, tab); seletor.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.v === vista)));
    if (vista === 'letras') {
      const trincas = []; for (let i = 0; i < seq.length; i += 3) trincas.push(h('li', { class: 'trinca-ed' }, h('span', { class: 'fita-num', 'aria-hidden': 'true' }, String(i + 1)), h('span', { class: 'trinca' }, [...seq.slice(i, i + 3)].map((c, k) => h('button', { type: 'button', class: `lt-bt ${sel === i + k ? 'aqui' : ''} ${seq.length === original.length && original[i + k] !== c ? 'mudou' : ''}`, 'aria-pressed': String(sel === i + k), 'aria-label': `${L('Letra', 'Letter')} ${i + k + 1}: ${c}`, onclick: () => { sel = i + k; pintar(); palco.querySelectorAll('.lt-bt')[sel]?.focus({ preventScroll: true }); } }, letra(c)))), h('span', { class: 'trinca-aa' }, seq.length - i >= 3 ? (amino(seq.slice(i, i + 3), tab) === '*' ? '■' : amino(seq.slice(i, i + 3), tab)) : '…')));
      limpar(palco).append(h('ol', { class: 'letras-ed' }, trincas), teclado);
    } else if (vista === 'molecula') limpar(palco).append(h('p', { class: 'q-tit' }, L('A proteína de antes', 'The protein before')), cadeia(p0), h('p', { class: 'q-tit' }, L('A proteína de agora', 'The protein now')), cadeia(p1), h('p', { class: 'small' }, L('Cada conta é um aminoácido. ■ é a parada. As que mudaram têm um anel.', 'Each bead is an amino acid. ■ is the stop. Changed ones have a ring.')));
    else limpar(palco).append(h('div', { class: 'lente-org' }, h('img', { src: `img/${ex.bicho || 'platypus'}.webp`, alt: '', width: 260, height: 190 }), rico(ex.organismo || { pt: 'Daqui não dá para ver a troca de uma letra. E a proteína, sozinha, também não conta o que muda no corpo: isso pede outras evidências.', en: 'From here you can\'t see a one-letter change. And the protein alone doesn\'t tell what changes in the body either: that takes other evidence.' })));
    limpar(teclado).append(ops.includes('trocar') ? [...'ACGT'].map(c => h('button', { type: 'button', class: 'tecla', disabled: sel < 0 || travado || passos.length >= max || seq[sel] === c, 'aria-label': L(`Trocar por ${c}`, `Change to ${c}`), onclick: () => muda(seq.slice(0, sel) + c + seq.slice(sel + 1), sel) }, letra(c))) : null, ops.includes('inserir') ? [...'ACGT'].map(c => h('button', { type: 'button', class: 'tecla larga', disabled: sel < 0 || travado || passos.length >= max, 'aria-label': L(`Pôr ${c} antes`, `Insert ${c} before`), onclick: () => muda(seq.slice(0, sel) + c + seq.slice(sel), sel) }, '+', letra(c))) : null,
      ops.includes('apagar') ? botao(L('Tirar a letra', 'Remove the letter'), 'vazado', () => muda(seq.slice(0, sel) + seq.slice(sel + 1), sel), { disabled: sel < 0 || travado || passos.length >= max }) : null, botao(L('Desfazer', 'Undo'), 'vazado', () => { if (passos.length) { seq = passos.pop(); pintar(); } }, { disabled: !passos.length || travado }));
    limpar(estado).append(...rico(EFEITO[ef](), 'span').childNodes); limpar(cont).append(sel < 0 && !passos.length ? L('Toque numa letra para escolher.', 'Tap a letter to choose it.') : L(`Mudanças feitas: ${passos.length} de ${max}.`, `Changes made: ${passos.length} of ${max}.`));
  }
  pintar();
  return {
    el: h('div', { class: 'lente' }, h('div', { class: 'lente-pedido' }, h('p', { class: 'q-tit' }, L('O que se pede', 'The goal')), rico(ex.pedido)), seletor, palco, estado, cont), focar: () => palco.querySelector('button'),
    recomecar: botao(L('Recomeçar', 'Start over'), 'vazado', () => { if (travado) return; seq = original; passos = []; sel = -1; vista = 'letras'; pintar(); }), resolver() { seq = ex.solucao; passos = [original]; pintar(); },
    conferir() {
      if (seq === original) return { vazio: L('Mude pelo menos uma letra antes de verificar.', 'Change at least one letter before checking.') };
      const ef = efeito(original, seq, tab); if (ef === ex.meta && (!ex.alvo || traduzir(seq, { tab, parar: true }) === ex.alvo)) return { ok: true, detalhe: ef };
      return { ok: false, detalhe: `efeito ${ef}`, porque: ex.porques?.[ef], msg: `${L('O que aconteceu: ', 'What happened: ')}${tx(EFEITO[ef]()).replaceAll('*', '')}` };
    },
    travar() { travado = true; pintar(); },
  };
}

// ---------- pilha de leituras ----------
// leituras: { i: onde começa, s: letras, q: qualidade de cada letra (lista) ou uma só, r: fita de volta, c: cópia de outra leitura }
export function pilha(ex) {
  const n = ++serie, R = ex.ref, resp = {}; let qmin = 0, tira = false, travado = false, foco = ex.posicoes[0].p;
  const rotulos = [['ref', L('Igual à referência', 'Same as reference')], ['var', L('Mudança sustentada', 'Supported change')], ['nada', L('Não dá para decidir', 'Can\'t decide')]];
  const quadro = h('div', { class: 'pilha-quadro', tabindex: '0', role: 'region', 'aria-label': L('Pilha de leituras', 'Read pileup') }), blocos = h('div', { class: 'pilha-pos' });
  const qq = (l, k) => (Array.isArray(l.q) ? l.q[k] : l.q), vale = l => !(tira && l.c);
  const resumo = p => { const c = {}; let ida = 0, volta = 0; ex.leituras.filter(vale).forEach(l => { const k = p - l.i; if (k < 0 || k >= l.s.length || qq(l, k) < qmin) return; const x = l.s[k]; (c[x] = c[x] || { n: 0, q: [], r: 0 }).n++; c[x].q.push(qq(l, k)); if (l.r) { c[x].r++; volta++; } else ida++; }); return { c, ida, volta }; };
  function pintar() {
    const w = R.length; limpar(quadro).append(h('table', { class: 'pilha' }, h('caption', { class: 'visualmente-oculto' }, L(`Referência ${R} e ${ex.leituras.filter(vale).length} leituras empilhadas. Os números de cada posição marcada estão logo abaixo.`, `Reference ${R} and ${ex.leituras.filter(vale).length} stacked reads. The figures for each marked position are just below.`)),
      h('thead', {}, h('tr', { class: 'pil-num', 'aria-hidden': 'true' }, h('td'), [...R].map((_, i) => h('td', {}, ex.posicoes.some(p => p.p === i) ? h('b', {}, String(i + 1)) : ''))), h('tr', { class: 'pil-ref' }, h('th', { scope: 'row' }, 'Ref'), [...R].map((c, i) => h('td', { class: ex.posicoes.some(p => p.p === i) ? 'marcada' : null }, letra(c))))),
      h('tbody', { 'aria-hidden': 'true' }, ex.leituras.map(l => h('tr', { class: vale(l) ? null : 'fora' }, h('th', {}, l.r ? '←' : '→', l.c ? h('sup', {}, '⧉') : null), Array.from({ length: w }, (_, i) => { const k = i - l.i; if (k < 0 || k >= l.s.length) return h('td'); const q = qq(l, k), igual = l.s[k] === R[i]; return h('td', { class: `${ex.posicoes.some(p => p.p === i) ? 'marcada ' : ''}${q < qmin ? 'corte ' : ''}q${q >= 30 ? 3 : q >= 20 ? 2 : 1}${igual ? '' : ' dif'}` }, h('span', {}, q < qmin ? '' : igual ? '·' : l.s[k])); }))))));
    blocos.querySelectorAll('.pil-conta').forEach(el => { const p = +el.dataset.p, r = resumo(p), partes = Object.entries(r.c).sort((a, b) => b[1].n - a[1].n).map(([x, v]) => L(`**${x}** em ${v.n} (Q de ${Math.min(...v.q)} a ${Math.max(...v.q)}; ${v.n - v.r} na ida, ${v.r} na volta)`, `**${x}** in ${v.n} (Q from ${Math.min(...v.q)} to ${Math.max(...v.q)}; ${v.n - v.r} forward, ${v.r} reverse)`)); limpar(el).append(...rico(partes.length ? partes.join(' · ') : L('nenhuma leitura sobrou', 'no reads left'), 'span').childNodes); });
  }
  const filtroQ = h('div', { class: 'seg', role: 'group', 'aria-label': L('Qualidade mínima', 'Minimum quality') }, [0, 10, 20, 30].map(q => h('button', { type: 'button', 'aria-pressed': String(q === qmin), onclick: e => { qmin = q; [...e.currentTarget.parentNode.children].forEach(b => b.setAttribute('aria-pressed', String(b === e.currentTarget))); pintar(); } }, q ? `Q${q}` : L('todas', 'all'))));
  const id = `cop${n}`, cop = h('input', { type: 'checkbox', id, onchange: () => { tira = cop.checked; pintar(); } });
  limpar(blocos).append(ex.posicoes.map((p, k) => h('fieldset', { class: 'item-cl pil-item' }, h('legend', {}, h('b', {}, L(`Posição ${p.p + 1}`, `Position ${p.p + 1}`)), h('span', { class: 'small' }, L(` (referência ${R[p.p]})`, ` (reference ${R[p.p]})`)), h('span', { class: 'pil-conta', 'data-p': p.p })), h('div', { class: 'gavetas-op' }, rotulos.map(([v, t]) => { const i = `pl${n}-${k}-${v}`; return h('label', { class: 'gaveta-op', for: i }, h('input', { type: 'radio', name: `pl${n}-${k}`, id: i, value: v, class: 'visualmente-oculto', onchange: () => { resp[p.p] = v; blocos.children[k].classList.remove('errado'); blocos.children[k].querySelector('.cl-aviso')?.remove(); } }), h('span', {}, t)); })))));
  pintar();
  return {
    el: h('div', { class: 'pilha-ex' }, h('div', { class: 'pil-filtros' }, h('div', {}, h('span', { class: 'of-rot' }, L('Qualidade mínima', 'Minimum quality')), filtroQ), ex.leituras.some(l => l.c) ? h('p', { class: 'of-pad' }, cop, h('label', { for: id }, L('Tirar cópias (⧉)', 'Remove copies (⧉)'))) : null), quadro,
      h('p', { class: 'small pil-leg' }, L('· igual à referência. Letra escrita: diferente. Quanto mais corado, maior a qualidade. → fita de ida, ← fita de volta.', '· same as the reference. Written letter: different. The deeper the stain, the higher the quality. → forward strand, ← reverse strand.')), blocos),
    focar: () => blocos.querySelector('input'), recomecar: null, resolver() { ex.posicoes.forEach((p, k) => { blocos.children[k].querySelector(`input[value=${p.r}]`).click(); }); },
    conferir() {
      if (ex.posicoes.some(p => !resp[p.p])) return { vazio: L('Decida cada posição marcada.', 'Decide each marked position.') };
      const er = ex.posicoes.map((p, k) => [p, k]).filter(([p]) => resp[p.p] !== p.r); blocos.querySelectorAll('.cl-aviso').forEach(x => x.remove()); ex.posicoes.forEach((p, k) => blocos.children[k].classList.toggle('errado', er.some(x => x[1] === k)));
      if (!er.length) return { ok: true, detalhe: 'pilha' }; er.forEach(([, k]) => blocos.children[k].querySelector('legend').append(h('span', { class: 'cl-aviso' }, '✕ ', L('olhe de novo', 'look again'))));
      const [p] = er[0]; return { ok: false, quase: er.length === 1, detalhe: `erradas ${er.length}`, porque: p.porques?.[resp[p.p]] || p.porque, msg: L(`Reveja: ${er.map(([x]) => `posição ${x.p + 1}`).join(', ')}.`, `Look again: ${er.map(([x]) => `position ${x.p + 1}`).join(', ')}.`) };
    },
    travar() { travado = true; blocos.querySelectorAll('input').forEach(i => { i.disabled = true; }); },
  };
}

// ---------- alinhar à mão ----------
export function alinhar(ex) {
  const R = { acerto: ex.acerto ?? 1, troca: ex.troca ?? -1, buraco: ex.buraco ?? -2 }; let F = [ex.a, ex.b], travado = false;
  const mesa = h('div', { class: 'alinha-rol', tabindex: '0', role: 'region', 'aria-label': L('As duas sequências', 'The two sequences') }), placar = h('p', { class: 'alinha-pontos', role: 'status' }), NOME = [tx(ex.nomes?.[0]) || 'A', tx(ex.nomes?.[1]) || 'B'];
  const limpa = f => { let [a, b] = f; const m = Math.max(a.length, b.length); a = a.padEnd(m, '-'); b = b.padEnd(m, '-'); let x = '', y = ''; for (let i = 0; i < m; i++) if (a[i] !== '-' || b[i] !== '-') { x += a[i]; y += b[i]; } return [x, y]; };
  const tira = (s0, i) => s0.slice(0, i) + s0.slice(i + 1);
  function mexe(k, i, foco) { if (travado) return; const s0 = F[k].replace(/-+$/, ''); F[k] = s0[i] === '-' || F[k][i] === '-' ? tira(F[k], i) : `${F[k].slice(0, i)}-${F[k].slice(i)}`; F = F.map(x => x.replace(/-+$/, '')); if (F[0].length > 40 || F[1].length > 40) F = limpa(F); pintar(); mesa.querySelectorAll(`[data-k="${k}"]`)[Math.min(i + (foco || 0), F[k].length - 1)]?.focus({ preventScroll: true }); }
  const pts = () => { const [a, b] = limpa(F); return pontuar(a, b, R); };
  function pintar() {
    const m = Math.max(F[0].length, F[1].length), P = F.map(x => x.padEnd(m, '-')); const cel = (k, i) => { const c = P[k][i], fim = i >= F[k].length; return h('td', {}, fim ? h('span', { class: 'lt lt-vazio', 'aria-hidden': 'true' }, '–') : h('button', { type: 'button', class: 'lt-bt', 'data-k': k, disabled: travado, 'aria-label': c === '-' ? L(`${NOME[k]}, coluna ${i + 1}: buraco. Tocar tira.`, `${NOME[k]}, column ${i + 1}: gap. Tap to remove.`) : L(`${NOME[k]}, coluna ${i + 1}: ${c}. Tocar põe um buraco antes.`, `${NOME[k]}, column ${i + 1}: ${c}. Tap to put a gap before.`), onclick: () => mexe(k, i) }, letra(c))); };
    limpar(mesa).append(h('table', { class: 'alinha' }, h('tbody', {}, h('tr', {}, h('th', { scope: 'row' }, NOME[0]), [...P[0]].map((_, i) => cel(0, i))), h('tr', { class: 'al-liga', 'aria-hidden': 'true' }, h('td'), [...P[0]].map((c, i) => h('td', {}, c === '-' || P[1][i] === '-' ? '' : c === P[1][i] ? '|' : '×'))), h('tr', {}, h('th', { scope: 'row' }, NOME[1]), [...P[1]].map((_, i) => cel(1, i))))));
    const [a, b] = limpa(F), ig = [...a].filter((c, i) => c === b[i]).length, bu = [...a + b].filter(c => c === '-').length; limpar(placar).append(...rico(L(`**${pts()} pontos** (meta: ${ex.meta}). ${ig} iguais, ${a.length - ig - bu} diferentes, ${bu} ${bu === 1 ? 'buraco' : 'buracos'}.`, `**${pts()} points** (goal: ${ex.meta}). ${ig} matches, ${a.length - ig - bu} mismatches, ${bu} ${bu === 1 ? 'gap' : 'gaps'}.`).replaceAll('-', '−'), 'span').childNodes);
  }
  pintar();
  return {
    el: h('div', { class: 'alinhar' }, h('p', { class: 'instrucao' }, L(`Toque numa letra para pôr um buraco antes dela. Toque no buraco para tirar. Igual: ${R.acerto > 0 ? '+' : ''}${R.acerto}; diferente: ${R.troca}; buraco: ${R.buraco}.`, `Tap a letter to put a gap before it. Tap a gap to remove it. Match: ${R.acerto > 0 ? '+' : ''}${R.acerto}; mismatch: ${R.troca}; gap: ${R.buraco}.`).replaceAll('-', '−')), mesa, placar),
    focar: () => mesa.querySelector('button'), recomecar: botao(L('Tirar os buracos', 'Remove the gaps'), 'vazado', () => { if (!travado) { F = [ex.a, ex.b]; pintar(); } }), resolver() { F = [...ex.solucao]; pintar(); },
    conferir() { const p = pts(); if (p >= ex.meta) return { ok: true, detalhe: `pontos ${p}` }; return { ok: false, quase: ex.meta - p <= 2, detalhe: `pontos ${p}`, msg: L(`Está em ${p}. Dá para chegar a ${ex.meta}.`, `You're at ${p}. You can reach ${ex.meta}.`).replaceAll('-', '−') }; },
    travar() { travado = true; pintar(); },
  };
}

// ---------- árvore ----------
// ex.arvore = ['a', ['b', 'c']]; ex.nomes = {a: {pt, en}}; ex.alvo = ['b', 'c'] → tocar no ancestral comum mais recente
export function arvore(ex) {
  const nos = []; let sel = null, travado = false, giros = 0;
  const monta = a => { const n = { id: nos.length }; nos.push(n); if (typeof a === 'string') n.folha = a; else n.f = a.map(monta); n.tem = n.folha ? [n.folha] : n.f.flatMap(x => x.tem); return n; }, raiz = monta(ex.arvore);
  const certo = nos.filter(n => !n.folha && ex.alvo.every(x => n.tem.includes(x))).sort((a, b) => a.tem.length - b.tem.length)[0];
  const quadro = h('div', { class: 'arv' }), aviso = h('p', { class: 'small', role: 'status' }), nome = f => tx(ex.nomes[f]), fundo = n => (n.folha ? 0 : 1 + Math.max(...n.f.map(fundo)));
  const bGira = botao(L('Girar este galho', 'Flip this branch'), 'vazado', () => { if (!sel || travado) return; sel.f.reverse(); giros++; pintar(); anunciar(L('O galho girou. Os parentescos são os mesmos.', 'The branch flipped. The relationships are the same.')); }, { disabled: true });
  function pintar() {
    const N = raiz.tem.length, altura = 46, H = N * altura, W = 100, D = fundo(raiz); let y = 0; const pos = n => { if (n.folha) { n.y = (y++ + .5) * altura; n.x = W; } else { n.f.forEach(pos); n.y = (n.f[0].y + n.f[n.f.length - 1].y) / 2; n.x = W - fundo(n) / D * (W - 7); } }; pos(raiz);
    const linhas = []; const liga = n => n.f?.forEach(c => { linhas.push(s('path', { d: `M${n.x} ${n.y} V${c.y} H${c.x}`, class: `galho${sel && sel.tem.length <= raiz.tem.length && dentro(sel, c) ? ' sel' : ''}`, 'vector-effect': 'non-scaling-stroke' })); liga(c); }); const dentro = (a, b) => { let r = false; const v = m => m.f?.forEach(c => { if (c === b) r = true; v(c); }); v(a); return r; }; linhas.push(s('path', { d: `M0 ${raiz.y} H${raiz.x}`, class: 'galho', 'vector-effect': 'non-scaling-stroke' })); liga(raiz);
    quadro.style.setProperty('--h', `${H}px`);
    const des = h('div', { class: 'arv-des' }, s('svg', { viewBox: `0 0 ${W} ${H}`, preserveAspectRatio: 'none', 'aria-hidden': 'true' }, linhas), nos.filter(n => !n.folha).map(n => { const b = h('button', { type: 'button', class: `arv-no ${sel === n ? 'aqui' : ''}`, 'aria-pressed': String(sel === n), disabled: travado, 'aria-label': L(`Ancestral de ${n.tem.map(nome).join(', ')}`, `Ancestor of ${n.tem.map(nome).join(', ')}`), onclick: () => { sel = n; pintar(); quadro.querySelectorAll('.arv-no')[nos.filter(x => !x.folha).indexOf(n)]?.focus({ preventScroll: true }); } }); b.style.left = `${n.x}%`; b.style.top = `${n.y}px`; return b; }));
    des.style.height = `${H}px`; const nomes = h('ul', { class: 'arv-nomes' }, []); const folhas = []; const v = n => (n.folha ? folhas.push(n.folha) : n.f.forEach(v)); v(raiz); nomes.append(...folhas.map(f => h('li', { class: ex.alvo.includes(f) ? 'alvo' : null }, nome(f))));
    limpar(quadro).append(des, nomes); bGira.disabled = !sel || travado; aviso.textContent = sel ? L(`Escolhido: o ancestral de ${sel.tem.length} pontas.`, `Chosen: the ancestor of ${sel.tem.length} tips.`) + (giros ? L(` Galhos girados: ${giros}.`, ` Branches flipped: ${giros}.`) : '') : L('Toque num nó (●).', 'Tap a node (●).');
  }
  pintar();
  return {
    el: h('div', { class: 'arvore-ex' }, quadro, h('div', { class: 'acoes' }, bGira, aviso)), focar: () => quadro.querySelector('button'), recomecar: null, resolver() { if (ex.girar && !giros) { sel = certo; bGira.disabled = false; bGira.click(); } sel = certo; pintar(); },
    conferir() {
      if (!sel) return { vazio: L('Escolha um nó da árvore.', 'Choose a node on the tree.') };
      if (sel !== certo) return { ok: false, detalhe: `no ${sel.tem.length}`, porque: ex.alvo.every(x => sel.tem.includes(x)) ? { pt: 'Esse é um ancestral dos dois, mas há um mais recente, mais perto das pontas.', en: 'That is an ancestor of both, but there\'s a more recent one, closer to the tips.' } : { pt: 'Desse nó não saem todos os que a pergunta pede. Siga os galhos até as pontas.', en: 'Not all the ones in the question come from that node. Follow the branches to the tips.' } };
      if (ex.girar && !giros) return { ok: false, quase: true, detalhe: 'sem giro', msg: L('O nó é esse. Falta girar pelo menos um galho.', 'That\'s the node. You still need to flip at least one branch.') };
      return { ok: true, detalhe: 'arvore' };
    },
    travar() { travado = true; pintar(); },
  };
}
