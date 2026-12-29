// Platypus.bio: as sequências de verdade (NCBI, conteudo/sequencias.json), baixadas só quando uma tela precisa delas.
import { porEspecies } from './bio.js';
let pedido = null;
export function comEspecies() {
  return pedido ||= fetch('conteudo/sequencias.json?v=1').then(r => { if (!r.ok) throw new Error(r.status); return r.json(); }).then(d => { porEspecies(d.especies); return d; }).catch(e => { pedido = null; throw e; });
}
