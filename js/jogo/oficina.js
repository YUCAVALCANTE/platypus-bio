// Platypus.bio: a oficina livre. Três mesas, sem nota: traduzir uma sequência nos seis quadros, alinhar duas espécies (ou o que a pessoa
// colar) e ver quem se parece com quem. Tudo é calculado aqui no aparelho; nada do que se cola é guardado nem enviado.
import { t, L, getLang } from './i18n.js';
import { h, limpar, rico, rodape, anunciar, bicho } from './ui.js';
import { comEspecies } from './especies.js';
import { alinhar, traduzir, reverso, diferenca } from './bio.js';
import { letra } from './laminas.js';
import * as E from './estado.js';

const MAX = 3000;
const botao = (rot, cls, fn) => h('button', { type: 'button', class: `btn ${cls}`, onclick: fn }, rot);
const pct = x => `${(x * 100).toFixed(1).replace('.', L(',', '.'))}%`;
function baixar(nome, texto, tipo = 'text/plain') { const a = h('a', { href: URL.createObjectURL(new Blob([texto], { type: `${tipo};charset=utf-8` })), download: nome }); document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); E.ajustar('oficina', 1); anunciar(L('Arquivo baixado.', 'File downloaded.')); }
const nome = e => L(e.pt, e.en), fasta = (id, s) => `>${id}\n${s.match(/.{1,60}/g)?.join('\n') || ''}\n`;
// aceita FASTA, espaços, números e U; devolve só as letras, ou o que não entendeu
export function lerSequencia(txt) {
  const linhas = txt.split(/\r?\n/), cab = linhas.filter(l => l.startsWith('>')); if (cab.length > 1) return { erro: 'varias' };
  const s = linhas.filter(l => !l.startsWith('>')).join('').replace(/[\s\d]/g, '').toUpperCase().replaceAll('U', 'T'), ruim = [...new Set(s.replace(/[ACGTN]/g, ''))];
  if (!s) return { erro: 'vazia' }; if (ruim.length) return { erro: 'letras', ruim: ruim.slice(0, 5).join(' ') }; if (s.length > MAX) return { erro: 'grande' };
  return { s, id: (cab[0] || '').slice(1).trim().split(/\s/)[0] };
}
const motivo = r => ({ varias: L('Há mais de uma sequência aí. Cole uma por vez.', 'There\'s more than one sequence there. Paste one at a time.'), vazia: L('Cole uma sequência ou use um exemplo.', 'Paste a sequence or use an example.'), grande: L(`Esta mesa vai até ${MAX} letras.`, `This table goes up to ${MAX} letters.`), letras: L(`Só entendo A, C, G, T, U e N. Encontrei também: ${r.ruim}`, `I only understand A, C, G, T, U and N. I also found: ${r.ruim}`) })[r.erro];
const aviso = (lugar, x) => { limpar(lugar).append(h('p', { class: 'retorno aviso' }, x)); anunciar(x); };
const seletor = (id, rot, ops, ini) => { const s = h('select', { id }, ops.map(([v, x]) => h('option', { value: v }, x))); s.value = ini; return [h('p', {}, h('label', { for: id }, rot), s), s]; };

// ---------- mesa 1: traduzir nos seis quadros ----------
function mesaTraduzir(D) {
  const area = h('textarea', { id: 'of-seq', rows: '5', spellcheck: 'false', autocomplete: 'off', autocapitalize: 'off' }), saida = h('div', { class: 'of-res' });
  const [pT, tab] = seletor('of-tab', L('Tabela genética', 'Genetic code table'), [['1', L('1, padrão (núcleo)', '1, standard (nucleus)')], ['2', L('2, mitocôndria de vertebrados', '2, vertebrate mitochondria')]], '2');
  const [pE, esp] = seletor('of-ex', L('Exemplo de verdade', 'Real example'), D.especies.map(e => [e.id, nome(e)]), 'ornitorrinco');
  const exemplo = () => { const e = D.especies.find(x => x.id === esp.value); area.value = fasta(`${e.ac}_cox1`, e.cox1); tab.value = '2'; traduz(); };
  function traduz() {
    const r = lerSequencia(area.value); if (r.erro) { aviso(saida, motivo(r)); return; }
    const T = +tab.value, volta = reverso(r.s), quadros = [0, 1, 2, 3, 4, 5].map(q => { const p = traduzir(q < 3 ? r.s : volta, { tab: T, quadro: q % 3 }); let melhor = [0, 0], i = 0; p.split('*').forEach(x => { if (x.length > melhor[1]) melhor = [i, x.length]; i += x.length + 1; }); return { q, p, melhor }; });
    const topo = [...quadros].sort((a, b) => b.melhor[1] - a.melhor[1])[0], rot = q => (q < 3 ? L(`Ida, a partir da ${q + 1}ª letra`, `Forward, from letter ${q + 1}`) : L(`Volta, a partir da ${q - 2}ª letra`, `Reverse, from letter ${q - 2}`));
    limpar(saida).append(h('p', {}, h('b', {}, L(`${r.s.length} letras. `, `${r.s.length} letters. `)), L(`O maior trecho sem parada tem ${topo.melhor[1]} aminoácidos: ${rot(topo.q)}. É um candidato, não uma prova de que existe um gene ali.`, `The longest stretch with no stop is ${topo.melhor[1]} amino acids: ${rot(topo.q)}. It's a candidate, not proof that there's a gene there.`)),
      h('ul', { class: 'of-quadros' }, quadros.map(({ q, p, melhor: [i, n] }) => h('li', {}, h('b', {}, `${rot(q)}: `), L(`${n} seguidos sem parada`, `${n} in a row with no stop`), h('div', { class: 'of-prot' }, p.slice(0, i), n ? h('mark', {}, p.slice(i, i + n)) : null, p.slice(i + n))))),
      h('p', { class: 'small' }, L('* é uma parada. O trecho marcado é o maior de cada quadro.', '* is a stop. The marked stretch is the longest in each frame.')),
      h('p', { class: 'acoes' }, botao(L('Baixar a melhor proteína (FASTA)', 'Download the best protein (FASTA)'), 'vazado mini', () => baixar('platypus-bio-proteina.fasta', fasta(`${r.id || 'sequencia'}_quadro${topo.q + 1}`, topo.p.slice(topo.melhor[0], topo.melhor[0] + topo.melhor[1])))),
        botao(L('Baixar o caderno Python (.ipynb)', 'Download the Python notebook (.ipynb)'), 'vazado mini', () => baixar('platypus-bio-traduzir.ipynb', caderno(r.s, T), 'application/json'))));
    anunciar(L('Tradução pronta.', 'Translation ready.'));
  }
  return h('section', { class: 'papel of-mesa', 'data-gaveta': '2', 'aria-labelledby': 'of-1' }, h('img', { class: 'of-lamina', src: 'img/cena-02-pronto.webp', alt: '', width: 620, height: 446 }), h('h2', { id: 'of-1' }, L('Traduzir nos seis quadros', 'Translate in all six frames')),
    h('p', {}, L('Cole DNA ou RNA de um bicho, planta ou micróbio, ou comece com o gene cox1 de uma das 21 espécies do jogo.', 'Paste DNA or RNA from an animal, plant or microbe, or start with the cox1 gene of one of the game\'s 21 species.')),
    rico(L('**Não use aqui o DNA de uma pessoa.** O jogo não interpreta exames e não sabe dizer nada sobre a saúde de ninguém.', '**Don\'t use a person\'s DNA here.** The game doesn\'t interpret tests and can\'t tell you anything about anyone\'s health.')),
    h('div', { class: 'of-campos duas' }, pE, pT), h('p', { class: 'of-area' }, h('label', { for: 'of-seq' }, L('A sequência', 'The sequence')), area),
    h('p', { class: 'acoes' }, botao(L('Traduzir', 'Translate'), 'tinta', traduz), botao(L('Usar o exemplo', 'Use the example'), 'vazado', exemplo)), saida);
}
function caderno(s, T) {
  const cel = (tipo, x) => ({ cell_type: tipo, metadata: {}, source: x.split(/(?<=\n)/), ...(tipo === 'code' ? { execution_count: null, outputs: [] } : {}) });
  return JSON.stringify({ nbformat: 4, nbformat_minor: 5, metadata: { kernelspec: { name: 'python3', display_name: 'Python 3', language: 'python' } }, cells: [
    cel('markdown', L('# Traduzir com Biopython\nCaderno feito na oficina livre do Platypus.bio. Abre no Google Colab ou no Jupyter.', '# Translating with Biopython\nNotebook made in the Platypus.bio open workshop. Opens in Google Colab or Jupyter.')), cel('code', '%pip install -q biopython'),
    cel('code', `from Bio.Seq import Seq\n\nseq = Seq(\n${s.match(/.{1,60}/g).map(x => `    "${x}"`).join('\n')}\n)\n${L('tabela', 'table')} = ${T}  # ${T === 1 ? L('código padrão', 'standard code') : L('mitocôndria de vertebrados', 'vertebrate mitochondria')}\nprint(len(seq))`),
    cel('code', `for ${L('fita', 'strand')}, x in [("+", seq), ("-", seq.reverse_complement())]:\n    for q in range(3):\n        ${L('pedaco', 'piece')} = x[q:]\n        ${L('pedaco', 'piece')} = ${L('pedaco', 'piece')}[:len(${L('pedaco', 'piece')}) // 3 * 3]\n        p = str(${L('pedaco', 'piece')}.translate(table=${L('tabela', 'table')}))\n        print(${L('fita', 'strand')}, q + 1, max(p.split("*"), key=len))`)] }, null, 1);
}

// ---------- mesa 2: alinhar duas espécies ----------
function mesaAlinhar(D) {
  const ops = D.especies.map(e => [e.id, nome(e)]), [pA, a] = seletor('of-a', L('Primeira espécie', 'First species'), ops, 'ornitorrinco'), [pB, b] = seletor('of-b', L('Segunda espécie', 'Second species'), ops, 'equidna');
  const [pM, m] = seletor('of-m', L('Jeito de alinhar', 'How to align'), [['global', L('Global (Needleman-Wunsch)', 'Global (Needleman-Wunsch)')], ['local', L('Local (Smith-Waterman)', 'Local (Smith-Waterman)')]], 'global'), [pG, g] = seletor('of-g', L('Custo do buraco', 'Gap cost'), [['-1', '−1'], ['-2', '−2'], ['-4', '−4'], ['-8', '−8']], '-2');
  const saida = h('div', { class: 'of-res' });
  function roda() {
    const A = D.especies.find(e => e.id === a.value), B = D.especies.find(e => e.id === b.value), r = alinhar(A.cox1, B.cox1, { buraco: +g.value, local: m.value === 'local' }); let tudo = false;
    const lugar = h('div', { class: 'al-blocos', 'aria-hidden': 'true' }), resumo = L(`${r.iguais} de ${r.trecho} colunas iguais (${pct(r.identidade)}), ${r.buracos} buracos, ${r.pontos} pontos.`, `${r.iguais} of ${r.trecho} columns match (${pct(r.identidade)}), ${r.buracos} gaps, ${r.pontos} points.`).replace('-', '−');
    const pinta = () => { const x = [], fim = tudo ? r.a.length : Math.min(120, r.a.length); for (let i = 0; i < fim; i += 15) { const u = r.a.slice(i, i + 15), v = r.b.slice(i, i + 15); x.push(h('div', { class: 'al-bloco' }, h('span', { class: 'fita-num' }, String(i + 1)), h('div', { class: 'al-lin' }, [...u].map(c => letra(c))), h('div', { class: 'al-lin liga' }, [...u].map((c, k) => h('span', {}, c === '-' || v[k] === '-' ? '' : c === v[k] ? '|' : '×'))), h('div', { class: 'al-lin' }, [...v].map(c => letra(c))))); } limpar(lugar).append(x); }; pinta();
    const mais = botao(L('Mostrar todas as colunas', 'Show every column'), 'vazado mini', e => { tudo = true; pinta(); e.currentTarget.remove(); });
    limpar(saida).append(h('p', {}, h('b', {}, `${nome(A)} × ${nome(B)}. `), resumo), lugar, h('p', { class: 'acoes' }, r.a.length > 120 ? mais : null, botao(L('Baixar o alinhamento (FASTA)', 'Download the alignment (FASTA)'), 'vazado mini', () => baixar(`platypus-bio-${A.id}-${B.id}.fasta`, fasta(`${A.ac} ${A.latim}`, r.a) + fasta(`${B.ac} ${B.latim}`, r.b)))));
    anunciar(resumo);
  }
  return h('section', { class: 'papel of-mesa', 'data-gaveta': '1', 'aria-labelledby': 'of-2' }, h('img', { class: 'of-lamina', src: 'img/cena-06-pronto.webp', alt: '', width: 620, height: 446 }), h('h2', { id: 'of-2' }, L('Alinhar duas espécies', 'Align two species')), h('p', {}, L('As 657 letras do gene cox1 que servem de código de barras para bichos. Mude o custo do buraco e veja se o alinhamento muda.', 'The 657 letters of the cox1 gene used as a barcode for animals. Change the gap cost and see whether the alignment changes.')),
    h('div', { class: 'of-campos duas' }, pA, pB, pM, pG), h('p', { class: 'acoes' }, botao(L('Alinhar', 'Align'), 'tinta', roda)), saida);
}

// ---------- mesa 3: quem se parece com quem ----------
function mesaParentes(D) {
  const [pE, e] = seletor('of-e', L('Espécie de partida', 'Starting species'), D.especies.map(x => [x.id, nome(x)]), 'ornitorrinco'), [pG, g] = seletor('of-gene', L('Gene', 'Gene'), [['cox1', 'cox1 (657)'], ['cytb', `cytb (${D.especies[0].cytb.length})`]], 'cox1'), saida = h('div', { class: 'of-res' });
  function roda() {
    const A = D.especies.find(x => x.id === e.value), v = D.especies.filter(x => x !== A).map(x => [x, diferenca(A[g.value], x[g.value])]).sort((x, y) => x[1] - y[1]), ESCALA = .3;
    const barra = d => { const i = h('i'); i.style.width = `${(Math.min(1, d / ESCALA) * 100).toFixed(0)}%`; return h('span', { class: 'of-traco', 'aria-hidden': 'true' }, i); };
    limpar(saida).append(h('p', { class: 'of-escala' }, h('b', {}, L('Letras diferentes', 'Different letters')), ' ', L('(barra cheia = 30%; quanto menor, mais parecido)', '(full bar = 30%; the shorter, the more alike)')), h('ol', { class: 'of-lista' }, v.map(([x, d]) => h('li', {}, h('span', { class: 'of-dist' }, barra(d), pct(d)), h('span', {}, h('b', {}, nome(x)), h('small', {}, h('em', {}, x.latim)))))),
      h('p', { class: 'small' }, L('Porcentagem de letras diferentes, na mesma posição. Perto da saturação, muitas trocas se escondem umas sobre as outras: em bichos muito distantes, a ordem desta lista não é uma árvore.', 'Percentage of different letters in the same position. Near saturation, many changes hide on top of each other: for very distant animals, the order of this list is not a tree.')),
      h('p', { class: 'acoes' }, botao(L('Baixar a tabela (CSV)', 'Download the table (CSV)'), 'vazado mini', () => baixar(`platypus-bio-${A.id}-${g.value}.csv`, `\ufeff${L('especie,nome_cientifico,acesso,diferenca', 'species,scientific_name,accession,difference')}\r\n${v.map(([x, d]) => `"${nome(x)}","${x.latim}",${x.ac},${d.toFixed(4)}`).join('\r\n')}`, 'text/csv'))));
  }
  e.addEventListener('change', roda); g.addEventListener('change', roda); roda();
  return h('section', { class: 'papel of-mesa', 'data-gaveta': '3', 'aria-labelledby': 'of-3' }, h('img', { class: 'of-lamina', src: 'img/cena-08-pronto.webp', alt: '', width: 620, height: 446 }), h('h2', { id: 'of-3' }, L('Quem se parece com quem', 'Who looks like whom')), h('p', {}, L('Escolha um bicho e um gene. A lista põe primeiro quem tem menos letras diferentes dele, posição por posição, entre as 21 espécies do jogo.', 'Choose an animal and a gene. The list puts first whoever has the fewest letters different from it, position by position, among the game\'s 21 species.')),  h('div', { class: 'of-campos duas' }, pE, pG), saida);
}

export function telaOficina(raiz) {
  const mesas = h('div', {}), abrir = async () => {
    limpar(mesas).append(h('p', { role: 'status' }, L('Abrindo a gaveta das sequências…', 'Opening the sequence drawer…')));
    let D; try { D = await comEspecies(); } catch { limpar(mesas).append(h('p', { role: 'alert' }, L('As sequências não baixaram. Confira a internet.', 'The sequences didn\'t download. Check your connection.')), botao(t('tentarDeNovo'), 'vazado mini', abrir)); return; }
    D = { ...D, especies: [...D.especies].sort((a, b) => nome(a).localeCompare(nome(b), getLang())) }; limpar(mesas).append(mesaTraduzir(D), mesaAlinhar(D), mesaParentes(D));
  };
  limpar(raiz).append(h('div', { class: 'pagina larga' }, h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')), h('article', { class: 'oficina' }, h('header', { class: 'of-capa' }, bicho('platypus-explica'), h('div', {}, h('h1', { tabindex: '-1' }, t('oficina')),
    h('p', { class: 'lead' }, L('Três mesas sem missão e sem nota. Mexa, erre e leve o resultado com você.', 'Three tables with no mission and no score. Play, get it wrong and take the results with you.')))), mesas), rodape()));
  raiz.querySelector('h1').focus(); abrir();
}
