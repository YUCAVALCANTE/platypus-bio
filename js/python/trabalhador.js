// Platypus.bio: roda o Python (Pyodide) fora da página. Um laço infinito não trava a tela: o jogo encerra este worker e abre outro.
// O Pyodide vem do jsDelivr, só quando a pessoa abre o primeiro exercício de código. NumPy e Biopython só vêm se o código os importar.
// O código da pessoa não alcança a rede nem a página: o módulo "js" do Python recebe um objeto quase vazio.
const BASE = 'https://cdn.jsdelivr.net/pyodide/v0.27.2/full/';
let pronto = null, rodar = null, py = null;

async function iniciar() {
  importScripts(BASE + 'pyodide.js');
  py = await loadPyodide({ indexURL: BASE, jsglobals: { setTimeout: (...a) => setTimeout(...a), clearTimeout: n => clearTimeout(n), Object } });
  const r = await fetch(new URL('preludio.py', self.location.href));
  if (!r.ok) throw new Error(`preludio: ${r.status}`);
  const ns = py.globals.get('dict')();
  ns.set('__name__', 'preludio');
  py.runPython(await r.text(), { globals: ns });
  rodar = ns.get('rodar');
}

self.onmessage = async e => {
  const { id, tipo, pedido } = e.data;
  try {
    await (pronto = pronto || iniciar());
    if (tipo === 'preparar') { self.postMessage({ id, fim: true }); return; }
    const txt = JSON.stringify(pedido); // o download dos pacotes não entra no tempo de rodar
    if (/\b(?:import|from)\s+Bio\b/.test(txt)) await py.loadPackage(['numpy', 'biopython']); else if (/\b(?:import|from)\s+numpy\b/.test(txt)) await py.loadPackage('numpy');
    self.postMessage({ id, fase: 'rodando' });
    self.postMessage({ id, fim: true, r: JSON.parse(rodar(JSON.stringify(pedido))) });
  } catch (err) {
    self.postMessage({ id, fim: true, falha: String(err?.message || err).slice(0, 300) });
  }
};
