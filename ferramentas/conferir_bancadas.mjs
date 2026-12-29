// Confere os exercícios próprios do jogo com as contas de verdade: a solução escrita cumpre o que a tela pede.
// Uso: node ferramentas/conferir_bancadas.mjs [--ver]
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import * as B from '../js/jogo/bio.js';
const R = path.join(path.dirname(fileURLToPath(import.meta.url)), '..'), ler = f => JSON.parse(fs.readFileSync(path.join(R, 'conteudo', f), 'utf8'));
const C = ler('jogo.json'); B.porEspecies(ler('sequencias.json').especies);
const falhas = [], n = {}, ver = process.argv.includes('--ver');
const cumpre = (r, m) => m.op === '>=' ? r[m.m] >= m.x - 1e-9 : r[m.m] <= m.x + 1e-9;
const T = {
  bancada(onde, ex) {
    const ids = ex.campos.map(c => c.id), visto = {}; let u;
    for (const v0 of ex.solucao) {
      const v = { ...Object.fromEntries(ex.campos.map(c => [c.id, c.ini])), ...v0 };
      for (const c of ex.campos) { if (!c.ops.some(o => o.v === v[c.id])) falhas.push(`${onde}: ${c.id}=${v[c.id]} não existe`); (visto[c.id] ||= new Set()).add(v[c.id]); }
      u = B.experimento(ex.lab, { ...ex.fixos, ...v }); if (ver) console.log(onde, JSON.stringify(v), Object.entries(u).filter(x => typeof x[1] === 'number').map(([k, x]) => `${k}=${+x.toFixed(4)}`).join(' '));
      for (const k of ex.colunas) if (!Number.isFinite(u[k])) falhas.push(`${onde}: coluna ${k} sem número`);
    }
    if (ver) { // quantas configurações cumprem as metas: se forem todas, a bancada não ensina nada
      const todas = ex.campos.reduce((a, c) => a.flatMap(x => c.ops.map(o => ({ ...x, [c.id]: o.v }))), [{}]); console.log('   cumprem:', todas.filter(v => ex.metas.every(m => cumpre(B.experimento(ex.lab, { ...ex.fixos, ...v }), m))).length, 'de', todas.length); }
    if (Object.keys(ex.solucao[0]).some(k => !ids.includes(k))) falhas.push(`${onde}: campo desconhecido na solução`);
    for (const m of ex.metas) if (!cumpre(u, m)) falhas.push(`${onde}: a solução não cumpre ${m.m} ${m.op} ${m.x} (deu ${u[m.m]})`);
    for (const [k, vs] of Object.entries(ex.cobrir || {})) for (const x of vs) if (!visto[k]?.has(x)) falhas.push(`${onde}: a solução não passa por ${k}=${x}`);
    if (ex.solucao.length > 9) falhas.push(`${onde}: mais rodadas do que o caderno guarda`);
    if (ex.prever && !ex.prever.ops[ex.prever.certa]) falhas.push(`${onde}: previsão sem certa`);
  },
  fita(onde, ex) {
    const prot = ex.modo === 'proteina', certo = prot ? B.traduzir(ex.seq, { tab: ex.tabela || 1 }) : ex.seq; if (ver) console.log(onde, ex.modo, certo);
    if (prot && [...certo].some(c => !ex.teclas.includes(c))) falhas.push(`${onde}: falta tecla para ${certo}`);
    if (prot && ex.seq.length % 3) falhas.push(`${onde}: trinca incompleta`);
  },
  lente(onde, ex) {
    const ef = B.efeito(ex.seq, ex.solucao, ex.tabela || 1); if (ver) console.log(onde, ex.meta, ef, B.traduzir(ex.seq), B.traduzir(ex.solucao));
    if (ef !== ex.meta) falhas.push(`${onde}: a solução dá ${ef}, e o pedido é ${ex.meta}`);
    const a = ex.seq, b = ex.solucao, d = b.length - a.length, ops = ex.ops || ['trocar'], passos = d ? Math.abs(d) : [...a].filter((c, i) => c !== b[i]).length;
    if (passos > (ex.max || 1)) falhas.push(`${onde}: a solução pede ${passos} edições e só cabem ${ex.max || 1}`);
    if (d > 0 && !ops.includes('inserir') || d < 0 && !ops.includes('apagar') || !d && !ops.includes('trocar')) falhas.push(`${onde}: a solução usa uma edição que a tela não oferece`);
  },
  pilha(onde, ex) {
    for (const l of ex.leituras) if (l.i < 0 || l.i + l.s.length > ex.ref.length || Array.isArray(l.q) && l.q.length !== l.s.length) falhas.push(`${onde}: leitura fora da referência`);
    for (const p of ex.posicoes) { const boas = ex.leituras.filter(l => !l.c && p.p >= l.i && p.p < l.i + l.s.length && (Array.isArray(l.q) ? l.q[p.p - l.i] : l.q) >= 20), dif = boas.filter(l => l.s[p.p - l.i] !== ex.ref[p.p]), v = dif.filter(l => l.r).length, sust = dif.length >= 3 && dif.length / boas.length >= .2 && v && v < dif.length;
      if (ver) console.log(onde, p.p + 1, p.r, `${boas.length} boas, ${dif.length} diferentes, ${v} na volta`);
      if (p.r === 'var' && !sust || p.r === 'ref' && (sust || boas.length < 5)) falhas.push(`${onde}: posição ${p.p + 1} marcada como ${p.r}, com ${boas.length} boas e ${dif.length} diferentes`); }
  },
  alinhar(onde, ex) {
    const o = { acerto: ex.acerto, troca: ex.troca, buraco: ex.buraco }, m = B.alinhar(ex.a, ex.b, o).pontos, s = B.pontuar(...ex.solucao, o);
    if (m !== ex.meta || s !== ex.meta) falhas.push(`${onde}: meta ${ex.meta}, melhor ${m}, solução ${s}`);
    if (B.pontuar(ex.a, ex.b, o) >= ex.meta) falhas.push(`${onde}: já começa resolvido`);
  },
  arvore(onde, ex) {
    const folhas = a => (typeof a === 'string' ? [a] : a.flatMap(folhas)), f = folhas(ex.arvore);
    for (const x of [...ex.alvo, ...f]) if (!f.includes(x) || !ex.nomes[x]) falhas.push(`${onde}: ${x} sem lugar ou sem nome na árvore`);
  },
};
const passar = (onde, ex) => { if (T[ex.tipo]) { n[ex.tipo] = (n[ex.tipo] || 0) + 1; T[ex.tipo](onde, ex); } };
for (const m of Object.values(C.missoes)) [...m.etapas, m.transf, ...m.revisao].forEach((e, i) => passar(`${m.id}.${i + 1}`, e));
(C.projeto?.decisoes || []).forEach((d, i) => d.lab && passar(`projeto.${i + 1}`, d.lab));
console.log(Object.entries(n).map(([k, x]) => `${k}: ${x}`).join(', '));
if (falhas.length) { console.log('FALHOU:\n  ' + falhas.join('\n  ')); process.exit(1); }
console.log('ok: todo exercício próprio do jogo tem solução, com as contas de verdade');
