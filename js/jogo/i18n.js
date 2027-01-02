// Platypus.bio: textos fixos da interface em PT e EN. tx() lê os textos {pt, en} do conteúdo.
const CHAVE_IDIOMA = 'code-fauna-idioma';
let lang = 'pt';
export const getLang = () => lang;
export function setLang(l, guardar = false) {
  lang = l === 'en' ? 'en' : 'pt';
  document.documentElement.lang = lang === 'en' ? 'en' : 'pt-BR';
  if (guardar) { try { localStorage.setItem(CHAVE_IDIOMA, lang); } catch { /* sem armazenamento */ } }
}
// Idioma: ?lang= na URL, depois o escolhido em qualquer jogo da Code Fauna, depois o do navegador.
export function idiomaInicial() {
  const q = new URLSearchParams(location.search).get('lang');
  if (q === 'en' || q === 'pt') return q;
  try { const g = localStorage.getItem(CHAVE_IDIOMA); if (g === 'en' || g === 'pt') return g; } catch { /* nada */ }
  return /^pt/i.test(navigator.language || 'pt') ? 'pt' : 'en';
}
export const tx = o => (o == null ? '' : typeof o === 'string' ? o : (o[lang] ?? o.pt ?? '')).replaceAll('R$ ', 'R$\u00a0'); // o valor nunca se separa do cifrão
export const L = (pt, en) => lang === 'en' ? en : pt;
// Dicas e metas dos laboratórios no celular/tablet (pointer: coarse): "toque" no lugar de "clique" e sem o caminho
// pelo teclado (Enter, Tab, setas), que lá não existe. Os textos que ensinam mouse e teclado (lições) não passam por aqui.
const TROCAS_TOQUE = [
  [/\s*Se preferir o teclado:[^.]*\./g, ''], [/\s*If you prefer the keyboard:[^.]*\./g, ''],
  [/\s*\((?:ou )?Tab até [^)]*\)/g, ''], [/\s*\(Tab to [^)]*\)/g, ''],
  [/\s*\(ou (?:escolher e apertar )?Enter\)/g, ''], [/\s*\(or (?:choose it and press )?Enter\)/g, ''],
  [/e aperte Enter/g, 'e toque em ✓'], [/and press Enter/g, 'and tap ✓'],
  [/clique com o botão direito/g, 'toque e segure'], [/Clique com o botão direito/g, 'Toque e segure'],
  [/[Rr]ight-click(?:ing)?/g, m => (m[0] === 'R' ? 'Long-press' : 'long-press') + (m.endsWith('ing') ? 'ing' : '')],
  [/duplo clique/g, 'toque duplo'], [/Duplo clique/g, 'Toque duplo'], [/double-click/g, 'double-tap'], [/Double-click/g, 'Double-tap'],
  [/\bClique\b/g, 'Toque'], [/\bclique\b/g, 'toque'], [/\bclicar\b/g, 'tocar'], [/\bClicar\b/g, 'Tocar'],
  [/\bClick\b/g, 'Tap'], [/\bclick\b/g, 'tap'], [/\bclicking\b/g, 'tapping'],
];
export const ehToque = () => typeof matchMedia === 'function' && matchMedia('(pointer: coarse)').matches;
export const praToque = o => { if (!ehToque() || o == null) return o; let s = tx(o); for (const [a, b] of TROCAS_TOQUE) s = s.replace(a, b); return s; };

const T = {
  pt: {
    tentarDeNovo: 'Tentar de novo',
    titulo: 'Bioinformática e DNA, jogando · Platypus.bio',
    voltarCf: 'Voltar para a Code Fauna', ajustes: 'Ajustes', fechar: 'Fechar', idioma: 'Idioma', inicio: 'Início',
    lead: 'O DNA é um texto de quatro letras. Com o Platypus, você aprende a ler, alinhar e comparar sequências de verdade com Python, e a dizer só o que os dados sustentam.', entrada: 'O jogo usa Python simples. Biologia, você aprende aqui. Se ainda não lê código, comece pelo',
    comecar: 'Começar a jornada', continuar: 'Continuar', continuarMissao: 'Continuar: {m}', proximaMissao: 'Próxima missão:', primeiraVez: 'Em dois minutos você completa a sua primeira fita de DNA.',
    xp: 'XP', nivel: 'Nível', sequencia: 'Dias seguidos', meta: 'Meta da semana', metaDias: '{a} de {b} dias', semMeta: 'Definir meta',
    slogan: 'Leia. Alinhe. Questione.', estante: 'O armário de lâminas', estanteTx: 'Cada lâmina é um mundo com três missões. Transparente, ainda vem; com um corante só, está aberta; com todas as cores, você já fez.',
    ato: 'Gaveta {n}', mundo: 'Mundo {n}', missoesDe: '{a} de {b} missões', travado: 'Conclua o mundo {n} para abrir', aberto: 'Aberto', completo: 'Completo',
    gavetas: 'Na bancada', revisao: 'Revisão', revisaoTx: '{n} perguntas para hoje', revisaoNada: 'Nada para hoje', diario: 'Caderno de laboratório', diarioTx: '{n} regras anotadas',
    conquistas: 'Selos', conquistasTx: '{a} de {b} selos', certificado: 'Certificado', certificadoTx: '{a}/{b} missões + projeto final', jaSei: 'Já sei um pouco', jaSeiTx: 'Teste rápido por gaveta',
    projeto: 'Projeto final', projetoTx: 'A lâmina que faltava',
    sumario: 'Sumário', vaiSaber: 'Ao fim deste mundo você sabe', desafioAto: 'Desafio', nova: 'Nova', emAndamento: 'Em andamento', concluida: 'Concluída', pulada: 'Liberada pelo teste',
    jogar: 'Jogar', jogarDeNovo: 'Jogar de novo', retomar: 'Retomar', voltarEstante: 'Voltar ao armário',
    passo: 'Passo {a} de {b}', verificar: 'Verificar', seguir: 'Seguir', pedirDica: 'Dica', dicaN: 'Dica {a} de {b}', exemplo: 'Ver o raciocínio', comecarMissao: 'Começar a missão',
    certo: 'Isso!', quase: 'Quase', ainda: 'Ainda não', escolhaUma: 'Escolha uma opção antes de verificar.', escolhaAlgo: 'Marque pelo menos uma opção.', classifiqueTodos: 'Escolha um grupo para cada item.', preenchaTudo: 'Preencha todas as células.', digiteNumero: 'Escreva um número, como 12 ou 12,5.', treineAntes: 'Mexa na bancada antes de verificar.',
    certeza: 'Antes de verificar: quanta certeza você tem?', certeza1: 'Chute', certeza2: 'Acho que sim', certeza3: 'Tenho certeza',
    calibrou: 'Você tinha certeza e acertou: confiança bem calibrada.', surpresa: 'Você tinha certeza e não era isso. Ótimo: é a surpresa que mais ensina.',
    casoNovo: 'Situação nova', casoNovoTx: 'Agora sem a explicação: use o que a missão mostrou.', regraDiario: 'Para o caderno', ideia: 'A ideia', termos: 'Palavras novas',
    fimTitulo: 'Missão concluída', fimXp: '+{n} XP', fimNivel: 'Marca da missão: {n}', nivel1: 'Feita com o exemplo', nivel2: 'Feita sem ajuda', nivel3: 'Sem ajuda, até no caso novo',
    nivelExp1: 'Você chegou até o fim, e com o exemplo isso também vale. Quando quiser, refaça sem ele e a marca sobe.', nivelExp2: 'Você resolveu as etapas sem ajuda. Para a marca máxima, jogue de novo errando no máximo uma pergunta e acerte também o caso novo sem dica.', nivelExp3: 'Marca máxima: resolveu tudo sem ajuda, até o caso novo.',
    proxima: 'Próxima missão', paraEstante: 'Voltar ao armário', retomando: 'Você parou aqui da última vez.',
    ordemCima: 'Subir', ordemBaixo: 'Descer', posicao: 'posição {a} de {b}',
    textoMaior: 'Texto maior', contraste: 'Mais contraste', animacoes: 'Animações', sons: 'Sons', metricas: 'Métricas anônimas', metricasTx: 'Ajudam a descobrir onde as pessoas travam. Nada que você digita sai do aparelho.',
    apagar: 'Apagar meu progresso neste aparelho', apagarQ: 'Tem certeza? Clique de novo para apagar.', apagado: 'Progresso apagado.', sim: 'Ligado', nao: 'Desligado', auto: 'Seguir o sistema',
    rodape: 'Platypus.bio faz parte da Code Fauna. Gratuito e de código aberto. Os personagens e as variantes humanas são inventados; as sequências dos animais são de verdade, do NCBI. O jogo não interpreta exames.', privacidade: 'Privacidade', termosUso: 'Termos de uso', ementa: 'Ementa', codigo: 'Código no GitHub',
    erroCarregar: 'O jogo não terminou de baixar. Pode ter sido a internet.', semArmazenamento: 'Este navegador não deixa guardar o progresso. Dá para jogar, mas ele some ao fechar.',
    oficina: 'Oficina livre', oficinaTx: 'Traduza, compare e baixe', fontes: 'Fontes e limites', ornitorrinco: 'O ornitorrinco de verdade', quemPlatypus: 'Platypus', quemEquidna: 'Doutora Equidna', quemTato: 'Tato', quemLontra: 'Dona Lontra',
    nivelNome1: 'Ovo', nivelNome2: 'Primeira letra', nivelNome3: 'Leitura limpa', nivelNome4: 'Olho na lente', nivelNome5: 'Achador de parentes', nivelNome6: 'Curadoria', nivelNome7: 'Guarda do armário', nivelNome8: 'Leitor de genomas', nivelNome9: 'Olhar de museu', nivelNome10: 'Lenda do rio',
  },
  en: {
    tentarDeNovo: 'Try again',
    titulo: 'Bioinformatics and DNA, as a game · Platypus.bio',
    voltarCf: 'Back to Code Fauna', ajustes: 'Settings', fechar: 'Close', idioma: 'Language', inicio: 'Home',
    lead: 'DNA is a text in four letters. With Platypus you learn to read, align and compare real sequences with Python, and to say only what the data support.', entrada: 'The game uses simple Python. You learn the biology here. If you can\'t read code yet, start with',
    comecar: 'Start the journey', continuar: 'Continue', continuarMissao: 'Continue: {m}', proximaMissao: 'Next mission:', primeiraVez: 'In two minutes you complete your first DNA strand.',
    xp: 'XP', nivel: 'Level', sequencia: 'Day streak', meta: 'Weekly goal', metaDias: '{a} of {b} days', semMeta: 'Set a goal',
    slogan: 'Read it. Align it. Question it.', estante: 'The slide cabinet', estanteTx: 'Each slide is a world with three missions. Clear is still to come; a single dye is open; full colour is done.',
    ato: 'Drawer {n}', mundo: 'World {n}', missoesDe: '{a} of {b} missions', travado: 'Finish world {n} to open', aberto: 'Open', completo: 'Complete',
    gavetas: 'On the bench', revisao: 'Review', revisaoTx: '{n} questions for today', revisaoNada: 'Nothing for today', diario: 'Lab notebook', diarioTx: '{n} rules written down',
    conquistas: 'Badges', conquistasTx: '{a} of {b} badges', certificado: 'Certificate', certificadoTx: '{a}/{b} missions + final project', jaSei: 'I know a bit', jaSeiTx: 'Quick test per drawer',
    projeto: 'Final project', projetoTx: 'The missing slide',
    sumario: 'Contents', vaiSaber: 'By the end of this world you can', desafioAto: 'Challenge', nova: 'New', emAndamento: 'In progress', concluida: 'Completed', pulada: 'Unlocked by the test',
    jogar: 'Play', jogarDeNovo: 'Play again', retomar: 'Resume', voltarEstante: 'Back to the cabinet',
    passo: 'Step {a} of {b}', verificar: 'Check', seguir: 'Continue', pedirDica: 'Hint', dicaN: 'Hint {a} of {b}', exemplo: 'See the reasoning', comecarMissao: 'Start the mission',
    certo: 'That\'s it!', quase: 'Almost', ainda: 'Not yet', escolhaUma: 'Pick an option before checking.', escolhaAlgo: 'Mark at least one option.', classifiqueTodos: 'Pick a group for each item.', preenchaTudo: 'Fill in every cell.', digiteNumero: 'Type a number, such as 12 or 12.5.', 
    certeza: 'Before checking: how sure are you?', certeza1: 'Guess', certeza2: 'I think so', certeza3: 'I\'m sure',
    calibrou: 'You were sure and you were right: well-calibrated confidence.', surpresa: 'You were sure and it wasn\'t that. Great: this is the surprise that teaches most.',
    casoNovo: 'New situation', casoNovoTx: 'Now without the explanation: use what the mission showed.', regraDiario: 'For the notebook', ideia: 'The idea', termos: 'New words',
    fimTitulo: 'Mission complete', fimXp: '+{n} XP', fimNivel: 'Mission mark: {n}', nivel1: 'Done with the example', nivel2: 'Done without help', nivel3: 'No help, even in the new case',
    nivelExp1: 'You made it to the end, and with the example that counts too. Whenever you like, redo it without it and the mark goes up.', nivelExp2: 'You solved the steps without help. For the top mark, play again with one wrong answer at most, and also get the new case right without a hint.', nivelExp3: 'Top mark: you solved everything without help, even the new case.',
    proxima: 'Next mission', paraEstante: 'Back to the cabinet', retomando: 'You stopped here last time.',
    ordemCima: 'Move up', ordemBaixo: 'Move down', posicao: 'position {a} of {b}',
    textoMaior: 'Larger text', contraste: 'More contrast', animacoes: 'Animations', sons: 'Sounds', metricas: 'Anonymous metrics', metricasTx: 'They help find where people get stuck. Nothing you type leaves your device.',
    apagar: 'Delete my progress on this device', apagarQ: 'Are you sure? Click again to delete.', apagado: 'Progress deleted.', sim: 'On', nao: 'Off', auto: 'Follow the system',
    rodape: 'Platypus.bio is part of Code Fauna. Free and open source. The characters and the human variants are made up; the animal sequences are real, from NCBI. The game doesn\'t interpret tests.', privacidade: 'Privacy', termosUso: 'Terms of use', ementa: 'Syllabus', codigo: 'Code on GitHub',
    erroCarregar: 'The game didn\'t finish downloading. It may have been the connection.', semArmazenamento: 'This browser won\'t let us save progress. You can play, but it is lost when you close it.',
    oficina: 'Open workshop', oficinaTx: 'Translate, compare and download', fontes: 'Sources and limits', ornitorrinco: 'The real platypus', quemPlatypus: 'Platypus', quemEquidna: 'Doctor Echidna', quemTato: 'Tato', quemLontra: 'Dona Lontra',
    nivelNome1: 'Egg', nivelNome2: 'First letter', nivelNome3: 'Clean read', nivelNome4: 'Eye on the lens', nivelNome5: 'Relative finder', nivelNome6: 'Curator', nivelNome7: 'Keeper of the cabinet', nivelNome8: 'Genome reader', nivelNome9: 'Museum eye', nivelNome10: 'River legend',
  },
};

export function t(chave, vars) {
  let s = T[lang][chave] ?? T.pt[chave] ?? chave;
  if (vars) for (const [k, v] of Object.entries(vars)) s = s.replaceAll(`{${k}}`, v);
  return s;
}

// nomes dos mundos (os mesmos da ementa, em conteudo/site.json)
export const NOME_MUNDO = [['Letras', 'Letters'], ['Mensagem', 'Message'], ['Deslize', 'Slip'], ['Caderno', 'Notebook'], ['Borrão', 'Blur'], ['Lado a lado', 'Side by Side'], ['Arquivo', 'Archive'], ['Parentes', 'Relatives'], ['Atividade', 'Activity'], ['Sentido', 'Meaning'], ['Consentimento', 'Consent'], ['Exposição', 'Exhibit']];
export const nomeMundo = n => L(...NOME_MUNDO[n - 1]);
