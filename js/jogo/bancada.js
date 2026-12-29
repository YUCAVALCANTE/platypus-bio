// Platypus.bio: a bancada. A pessoa prevê, escolhe a configuração, roda e lê o caderno. As contas são de verdade (js/jogo/bio.js),
// com semente fixa. Cada rodada vira uma linha do caderno; o desenho vem depois da tabela, nunca no lugar dela.
import { tx, L } from './i18n.js';
import { h, s, rico, limpar, anunciar } from './ui.js';
import { experimento, precisaEspecies } from './bio.js';
import { comEspecies } from './especies.js';
import { letra } from './laminas.js';

const pct = x => { const v = x * 100; return `${(v > 0 && v < 1 || v > 99 && v < 100 ? v.toFixed(1) : v.toFixed(0)).replace('.', L(',', '.'))}%`; };
const num = x => x.toFixed(1).replace('.', L(',', '.'));
const inteiro = x => Math.round(x).toLocaleString(L('pt-BR', 'en-GB'));
const pouco = x => (x === 0 ? '0' : x >= 100 ? inteiro(x) : x >= 1 ? num(x) : x.toFixed(x >= .01 ? 2 : 4).replace('.', L(',', '.')));
export const MEDIDAS = {
  achadas: [() => L('Mudanças reais achadas', 'Real changes found'), pct], falsas: [() => L('Alarmes falsos', 'False alarms'), inteiro],
  leiturasN: [() => L('Leituras gastas', 'Reads used'), inteiro], vazias: [() => L('Sem nenhuma leitura', 'With no reads'), pct], com10: [() => L('Com 10 leituras ou mais', 'With 10 reads or more'), pct],
  pontos: [() => L('Pontos', 'Score'), x => String(x).replace('-', '−')], identidade: [() => L('Identidade', 'Identity'), pct], buracos: [() => L('Buracos', 'Gaps'), inteiro], trecho: [() => L('Colunas alinhadas', 'Aligned columns'), inteiro],
  achados: [() => L('Achados por acaso (média)', 'Chance hits (mean)'), pouco], conta: [() => L('O que a conta previa', 'What the sum predicted'), pouco],
  mono: [() => L('Ornitorrinco + equidna', 'Platypus + echidna'), pct], aves: [() => L('Galinha + pato', 'Chicken + duck'), pct], terios: [() => L('Marsupiais + placentários', 'Marsupials + placentals'), pct], comMarsupiais: [() => L('Monotremados + marsupiais', 'Monotremes + marsupials'), pct],
  verdadeiros: [() => L('Mudam de verdade (de 100)', 'Really change (of 100)'), inteiro], falsos: [() => L('Alarmes falsos', 'False alarms'), inteiro], errados: [() => L('Parte errada da lista', 'Wrong share of the list'), pct],
  sozinhos: [() => L('Pessoas sozinhas no grupo', 'People alone in their group'), pct], menorGrupo: [() => L('Menor grupo', 'Smallest group'), inteiro], menos5: [() => L('Em grupos de menos de 5', 'In groups under 5'), pct],
};
let serie = 0;
const cumpre = (r, m) => m.op === '>=' ? r[m.m] >= m.x - 1e-9 : r[m.m] <= m.x + 1e-9;

// O campo da lente: cada célula é uma coisa contada. Corada = achada, só o contorno = perdida, com ✕ = alarme falso. O texto embaixo repete os números.
function campo(certas, perdidas, falsas, legenda) {
  const teto = 160, f = Math.min(falsas, teto), cels = [...Array(certas).fill('sim'), ...Array(perdidas).fill('nao'), ...Array(f).fill('falsa')];
  return h('figure', { class: 'graf campo' }, h('div', { class: 'campo-cels', 'aria-hidden': 'true' }, cels.map(c => h('i', { class: `cel ${c}` }, c === 'falsa' ? '✕' : ''))), h('figcaption', { class: 'small' }, legenda, falsas > teto ? L(` Só cabem ${teto} dos ${inteiro(falsas)} alarmes no desenho.`, ` Only ${teto} of the ${inteiro(falsas)} alarms fit in the drawing.`) : ''));
}
function alinhado([a, b]) {
  const L_ = 15, blocos = []; let na = 0, nb = 0;
  for (let i = 0; i < a.length; i += L_) { const x = a.slice(i, i + L_), y = b.slice(i, i + L_); blocos.push(h('div', { class: 'al-bloco' }, h('span', { class: 'fita-num' }, String(i + 1)), h('div', { class: 'al-lin' }, [...x].map(c => letra(c))), h('div', { class: 'al-lin liga' }, [...x].map((c, k) => h('span', {}, c === '-' || y[k] === '-' ? '' : c === y[k] ? '|' : '×'))), h('div', { class: 'al-lin' }, [...y].map(c => letra(c))))); na += x.replaceAll('-', '').length; nb += y.replaceAll('-', '').length; }
  return h('figure', { class: 'graf alinhado' }, h('div', { 'aria-hidden': 'true', class: 'al-blocos' }, blocos), h('figcaption', { class: 'small' }, L(`O alinhamento da última rodada, em blocos de ${L_} colunas. | é igual, × é diferente, – é buraco. Entraram ${na} letras do ornitorrinco e ${nb} da equidna.`, `The last run's alignment, in blocks of ${L_} columns. | is a match, × a mismatch, – a gap. ${na} platypus letters and ${nb} echidna letters went in.`)));
}
export function desenho(lab, r) {
  if (lab === 'leituras') { const a = Math.round(r.achadas * 40); return campo(a, 40 - a, r.falsas, L(`${a} das 40 mudanças de verdade foram achadas, com ${inteiro(r.falsas)} alarmes falsos.`, `${a} of the 40 real changes were found, with ${inteiro(r.falsas)} false alarms.`)); }
  if (lab === 'expressao') return campo(r.verdadeiros, 100 - r.verdadeiros, r.falsos, L(`${r.verdadeiros} dos 100 genes que mudam foram achados, com ${inteiro(r.falsos)} alarmes falsos entre os outros 1.900.`, `${r.verdadeiros} of the 100 genes that change were found, with ${inteiro(r.falsos)} false alarms among the other 1,900.`));
  if (lab === 'reident') { const a = Math.round(r.sozinhos * 100); return campo(100 - a, a, 0, L(`Cada célula vale 1% das pessoas. As ${a} vazias ficaram sozinhas no grupo: dá para saber quem são.`, `Each cell is 1% of the people. The ${a} empty ones are alone in their group: you can tell who they are.`)); }
  if (lab === 'pontos') return alinhado(r.linhas);
  if (lab === 'cobertura') return h('figure', { class: 'graf' }, s('svg', { viewBox: '0 0 260 118', role: 'img', 'aria-label': L(`Cobertura ao longo do genoma: a menor é ${r.menor}.`, `Coverage along the genome: the lowest is ${r.menor}.`) }, r.perfil.map((v, i) => s('rect', { x: 8 + i * 4.06, y: 100 - v * 2, width: 3.4, height: v * 2, class: v < 10 ? 'cob pouca' : 'cob' })), s('line', { x1: 8, x2: 252, y1: 100, y2: 100, class: 'eixo' }), s('line', { x1: 8, x2: 252, y1: 80, y2: 80, class: 'guia' }), s('text', { x: 8, y: 114 }, L('começo', 'start')), s('text', { x: 252, y: 114, 'text-anchor': 'end' }, L('fim do trecho', 'end of the stretch'))), h('figcaption', { class: 'small' }, L('Quantas leituras passam por cada ponto de um trecho do genoma. A linha marca 10; as barras claras ficam abaixo dela.', 'How many reads cross each point in one stretch of the genome. The line marks 10; the pale bars stay below it.')));
  return null;
}

export function bancada(ex) {
  const n = ++serie, v = Object.fromEntries(ex.campos.map(c => [c.id, c.ini ?? null])), rodadas = []; let previu = null, rodando = false, travado = false, sujo = true;
  const volta = h('div', { class: 'ms-volta' }), entradas = [], estado = h('p', { class: 'cd-estado', role: 'status' });
  const aviso = h('p', { class: 'ms-aviso', hidden: true }, L('Você mudou a configuração. Rode de novo.', 'You changed the setup. Run it again.'));
  const opcoes = (nome, ops, marcado, aoMudar) => ops.map((o, i) => { const id = `${nome}-${i}`, inp = h('input', { type: 'radio', name: nome, id, value: String(i), onchange: () => aoMudar(i) }); if (marcado === i) inp.checked = true; return h('div', { class: 'ms-op' }, inp, h('label', { for: id }, rico(o, 'span'))); });
  const prever = ex.prever ? h('fieldset', { class: 'ms-campo um prever' }, h('legend', {}, L('Antes de rodar: ', 'Before running: '), rico(ex.prever.q, 'span')), opcoes(`pv${n}`, ex.prever.ops, null, i => { if (rodadas.length) return; previu = i; })) : null;
  const campos = ex.campos.map((c, ci) => { const f = h('fieldset', { class: 'ms-campo um' }, h('legend', {}, tx(c.rot)), c.nota ? rico(c.nota, 'p', { class: 'small' }) : null, h('div', { class: 'ms-ops' }, opcoes(`bc${n}-${ci}`, c.ops.map(o => o.t), c.ops.findIndex(o => o.v === v[c.id]), i => { v[c.id] = c.ops[i].v; if (rodadas.length) { sujo = true; aviso.hidden = false; volta.classList.add('velha'); } }))); entradas.push([c, f]); return f; });
  const rot = (id, x) => tx(ex.campos.find(c => c.id === id).ops.find(o => o.v === x).t).replace(/[*`]/g, '');
  const metas = h('ul', { class: 'bc-metas' });
  const cobre = () => Object.entries(ex.cobrir || {}).map(([id, vs]) => [id, vs.filter(x => !rodadas.some(r => r.v[id] === x))]).filter(x => x[1].length);
  function pintarMetas() {
    const u = sujo ? null : rodadas[rodadas.length - 1], li = (ok, x) => h('li', { class: ok ? 'passou' : '' }, h('span', { 'aria-hidden': 'true' }, ok ? '✓ ' : '○ '), h('span', { class: 'visualmente-oculto' }, ok ? L('Cumprido: ', 'Met: ') : L('Falta: ', 'To do: ')), rico(x, 'span'));
    limpar(metas).append((ex.metas || []).map(m => li(u && cumpre(u.r, m), m.t)), ex.cobrir ? li(!cobre().length, ex.cobrirTx) : null);
  }
  function mostrar() {
    limpar(volta).append(h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': L('Caderno de rodadas', 'Notebook of runs') }, h('table', { class: 'tab-papel bc-tab' + (ex.campos.length === 1 ? ' um-campo' : '') + (ex.campos.length + ex.colunas.length > 4 ? ' apertada' : '') }, h('caption', {}, L('Caderno', 'Notebook')), h('thead', {}, h('tr', {}, h('th', { scope: 'col' }, '#'), ex.campos.map(c => h('th', { scope: 'col' }, tx(c.curto || c.rot))), ex.colunas.map(k => h('th', { scope: 'col', class: 'num' }, MEDIDAS[k][0]())))),
      h('tbody', {}, rodadas.map((r, i) => h('tr', { class: i === rodadas.length - 1 ? 'ultima' : null }, h('th', { scope: 'row' }, String(i + 1)), ex.campos.map(c => h('td', { 'data-rot': tx(c.curto || c.rot), class: rot(c.id, r.v[c.id]).length > 7 ? 'larga' : null }, rot(c.id, r.v[c.id]))), ex.colunas.map(k => h('td', { class: 'num', 'data-rot': MEDIDAS[k][0]() }, MEDIDAS[k][1](r.r[k])))))))),
      desenho(ex.lab, rodadas[rodadas.length - 1].r),
      ex.prever && previu != null ? h('p', { class: 'bc-previu' }, h('b', {}, previu === ex.prever.certa ? L('Sua previsão bateu. ', 'Your prediction held. ') : L('Não foi o que você previu. ', 'Not what you predicted. ')), rico(ex.prever.fim, 'span')) : null);
  }
  async function executa() {
    if (rodando || travado) return;
    const f = ex.campos.filter(c => v[c.id] == null); if (f.length) { estado.textContent = L(`Falta escolher: ${f.map(c => tx(c.rot)).join(', ')}.`, `Still to choose: ${f.map(c => tx(c.rot)).join(', ')}.`); return; }
    if (ex.prever && previu == null) { estado.textContent = L('Primeiro marque a sua previsão. Errar aqui não conta contra você.', 'Mark your prediction first. Getting it wrong costs nothing.'); return; }
    rodando = true; bt.disabled = true; const p = { ...ex.fixos, ...v }; estado.textContent = L('Medindo…', 'Measuring…');
    try { if (precisaEspecies(ex.lab)) await comEspecies(); } catch { estado.textContent = L('As sequências não baixaram. Confira a internet e rode de novo.', 'The sequences didn\'t download. Check your connection and run again.'); rodando = false; bt.disabled = false; return; }
    await new Promise(ok => setTimeout(ok, 30)); // deixa a tela mostrar "Medindo…"
    const r = experimento(ex.lab, p), igual = rodadas.findIndex(x => JSON.stringify(x.v) === JSON.stringify(v)); if (igual >= 0) rodadas.splice(igual, 1); rodadas.push({ v: { ...v }, r }); if (rodadas.length > (ex.livre ? 60 : 9)) rodadas.shift(); ex.aoRodar?.(rodadas.length);
    rodando = false; bt.disabled = travado; sujo = false; aviso.hidden = true; volta.classList.remove('velha'); estado.textContent = '';
    prever?.querySelectorAll('input').forEach(i => { i.disabled = true; });
    mostrar(); pintarMetas(); anunciar(ex.colunas.map(k => `${MEDIDAS[k][0]()}: ${MEDIDAS[k][1](r[k])}`).join('; '));
  }
  const bt = h('button', { type: 'button', class: 'btn tinta ms-soltar', onclick: executa }, L('Rodar', 'Run'));
  const vazia = () => limpar(volta).append(h('div', { class: 'ms-vazia' }, h('img', { src: 'img/mesa/oficina.webp', alt: '', width: 240, height: 240 }), h('p', {}, L('O caderno está em branco. Escolha a configuração e rode.', 'The notebook is blank. Choose a setup and run it.'))));
  vazia(); pintarMetas();
  const por = nv => { for (const [c, f] of entradas) { v[c.id] = nv[c.id] ?? null; f.querySelectorAll('input').forEach((i, k) => { i.checked = c.ops[k].v === v[c.id]; }); } };
  return {
    el: h('div', { class: 'mesa' }, h('div', { class: 'ms-bilhete' }, ex.livre ? null : h('div', { class: 'ms-pedido' }, h('p', { class: 'q-tit' }, L('O que se pede', 'The goal')), metas), prever, campos, bt, estado), h('div', { class: 'ms-lado' }, aviso, volta)),
    focar: () => bt, valores: () => ({ ...v }),
    // o caderno como planilha: uma linha por rodada, com as medidas sem arredondar
    csv() { const q = x => `"${String(x).replaceAll('"', '""')}"`; return [[...ex.campos.map(c => tx(c.curto || c.rot)), ...ex.colunas.map(k => MEDIDAS[k][0]())].map(q).join(','), ...rodadas.map(r => [...ex.campos.map(c => q(rot(c.id, r.v[c.id]))), ...ex.colunas.map(k => r.r[k].toFixed(4))].join(','))].join('\r\n'); },
    recomecar: h('button', { type: 'button', class: 'btn vazado', onclick: () => { if (travado) return; por(Object.fromEntries(ex.campos.map(c => [c.id, c.ini ?? null]))); rodadas.length = 0; sujo = true; aviso.hidden = true; vazia(); pintarMetas(); } }, L('Limpar o caderno', 'Clear the notebook')),
    conferir() {
      if (!rodadas.length || sujo) return { vazio: L('Rode a configuração escolhida antes de verificar.', 'Run the chosen setup before checking.') };
      const u = rodadas[rodadas.length - 1], fm = (ex.metas || []).filter(m => !cumpre(u.r, m)), fc = cobre();
      if (!fm.length && !fc.length) return { ok: true, detalhe: `rodadas ${rodadas.length}` };
      return { ok: false, quase: fm.length + fc.length === 1 && rodadas.length > 1, detalhe: `metas ${fm.length}`, porque: fm[0]?.porque,
        msg: fm.length ? L('A última rodada ainda não cumpre tudo o que se pede. Veja a lista com ○.', 'The last run doesn\'t meet everything yet. See the list with ○.') : L(`Falta rodar também: ${fc.flatMap(([id, vs]) => vs.map(x => rot(id, x))).join(', ')}.`, `Still to run: ${fc.flatMap(([id, vs]) => vs.map(x => rot(id, x))).join(', ')}.`) };
    },
    travar() { travado = true; bt.disabled = true; entradas.forEach(([, f]) => f.querySelectorAll('input').forEach(i => { i.disabled = true; })); },
  };
}
