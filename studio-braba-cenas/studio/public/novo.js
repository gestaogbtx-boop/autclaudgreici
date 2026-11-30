// Studio Braba Cenas — montador: cenas, estilo, sons, efeitos e pedido, tudo antes de criar o vídeo.
import { Palco } from './palco.js';
import { ESTILOS, SONS, ELEMENTOS, MAX_ESTILOS } from './catalogo.js';

const $ = id => document.getElementById(id);
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const uid = () => Math.random().toString(36).slice(2, 8);
const TRANSICOES = [['', 'Corte seco'], ['flash', 'Flash de luz'], ['cortina', 'Cortina diagonal'], ['circulo', 'Círculo abrindo'], ['luz-vazando', 'Luz vazando']];
const PASSOS = [['cenas', 'Cenas'], ['estilo', 'Estilo'], ['sons', 'Sons'], ['efeitos', 'Efeitos'], ['pedido', 'Pedido']];
const novaCena = () => ({ id: uid(), file: null, url: '', tipo: '', texto: '', duracao: 4, estilo: '', transicao: '' });

const N = { passo: 'cenas', sel: null, formato: '9:16', cenas: [novaCena(), novaCena(), novaCena()], estilos: [], sons: [], elementos: [], nome: '', prompt: '', intensidade: 'equilibrada', legendas: true, revisar: false };
try {
  const g = JSON.parse(localStorage.getItem('cenas-pedido') || '{}');
  for (const k of ['formato', 'estilos', 'sons', 'elementos', 'nome', 'prompt', 'intensidade', 'legendas', 'revisar']) if (k in g) N[k] = g[k];
} catch {}
function guardar() { try { const { cenas, passo, sel, ...r } = N; localStorage.setItem('cenas-pedido', JSON.stringify(r)); } catch {} }
let OUVINDO = false, ocupado = false;

// ---------- desenho ----------
function desenhar() {
  $('passos').innerHTML = PASSOS.map(([id, nome], i) => {
    const n = { cenas: N.cenas.filter(c => c.file || c.texto.trim()).length, estilo: N.estilos.length, sons: N.sons.length, efeitos: N.elementos.length, pedido: N.prompt.trim() ? '✓' : '' }[id];
    return `<button data-passo="${id}" class="${N.passo === id ? 'on' : ''}"><i>${i + 1}</i><span>${nome}</span><small>${n || ''}</small></button>`;
  }).join('');
  $('meio').innerHTML = { cenas: telaCenas, estilo: telaEstilo, sons: telaSons, efeitos: telaEfeitos, pedido: telaPedido }[N.passo]() + rodape();
  desenharResumo();
}
const rodape = () => { const i = PASSOS.findIndex(p => p[0] === N.passo); return `<div class="nav-pe">${i > 0 ? `<button class="bt" data-passo="${PASSOS[i - 1][0]}">← ${PASSOS[i - 1][1]}</button>` : ''}${i < PASSOS.length - 1 ? `<button class="bt" data-passo="${PASSOS[i + 1][0]}">${PASSOS[i + 1][1]} →</button>` : ''}</div>`; };

function telaCenas() {
  let h = `<h1>Monte o vídeo, <span class="grad">cena por cena</span></h1><p class="intro">Escolha quantas cenas o vídeo tem e coloque uma imagem ou um vídeo em cada uma. Escreva o que você quer que aconteça em cada cena — o Claude segue isso ao editar. Cena sem arquivo vira uma tela só com texto.</p>`;
  h += `<div class="fila"><label class="c">Quantas cenas?<div class="conta"><button data-a="menos">−</button><b>${N.cenas.length}</b><button data-a="mais">+</button></div></label>
    <label class="c">Formato<select data-campo="formato">${[['9:16', '9:16 — Reels, Stories, TikTok'], ['16:9', '16:9 — YouTube'], ['1:1', '1:1 — Feed quadrado'], ['4:5', '4:5 — Feed'], ['auto', 'Igual ao primeiro vídeo']].map(([v, r]) => `<option value="${v}" ${N.formato === v ? 'selected' : ''}>${r}</option>`).join('')}</select></label>
    <button class="bt" data-a="varios">Escolher vários arquivos de uma vez</button></div><div class="cenas">`;
  const estilosOp = N.estilos.length ? ESTILOS.filter(e => N.estilos.includes(e.id)) : ESTILOS;
  N.cenas.forEach((c, i) => {
    h += `<div class="cena ${N.sel === c.id ? 'sel' : ''}" data-cena="${c.id}">
      <div class="cab"><span>Cena ${i + 1}</span><button data-a="esq" title="Mover para antes">←</button><button data-a="dir" title="Mover para depois">→</button><button data-a="apagar" title="Apagar cena">✕</button></div>
      <div class="vaga ${c.file ? 'cheia' : ''}" data-a="escolher">${c.file ? (c.tipo === 'imagem' ? `<img src="${c.url}">` : `<video src="${c.url}#t=0.5" muted preload="metadata"></video>`) + `<span class="tipo">${c.tipo === 'imagem' ? 'Imagem' : 'Vídeo'}</span><button class="tira" data-a="tirar" title="Tirar o arquivo">✕</button>` : '+ imagem ou vídeo<br><small>clique ou solte aqui</small>'}</div>
      <textarea data-c="texto" placeholder="${c.file ? 'O que acontece aqui? Ex.: título “3 passos”, zoom no produto…' : 'Texto desta tela. Ex.: “Parte 2 — O segredo”'}">${esc(c.texto)}</textarea>
      <div class="dupla">
        <label class="c">${c.tipo === 'video' ? 'Duração' : 'Duração (s)'}${c.tipo === 'video' ? '<input disabled value="do vídeo">' : `<input type="number" min="1" max="30" step="0.5" data-c="duracao" value="${c.duracao}">`}</label>
        <label class="c">Entrada<select data-c="transicao">${TRANSICOES.map(([v, r]) => `<option value="${v}" ${c.transicao === v ? 'selected' : ''}>${r}</option>`).join('')}</select></label>
      </div>
      <label class="c">Estilo desta cena<select data-c="estilo"><option value="">Automático</option>${estilosOp.filter(e => e.tema).map(e => `<option value="${e.tema}" ${c.estilo === e.tema ? 'selected' : ''}>${e.nome}</option>`).join('')}</select></label>
    </div>`;
  });
  return h + `<button class="mais" data-a="mais">+ cena</button></div>`;
}
const item = (tipo, x, on) => `<button class="item ${on ? 'on' : ''}" data-${tipo}="${x.id}"><b>${esc(x.nome)}</b><small>${esc(x.desc)}</small></button>`;
const telaEstilo = () => `<h1>Qual é a <span class="grad">cara</span> do vídeo?</h1><p class="intro">Escolha até ${MAX_ESTILOS} estilos. O primeiro é o principal; os outros entram em cenas diferentes (você também pode fixar o estilo de cada cena no passo Cenas). Passe o mouse para ver no celular ao lado.</p><div class="grade">${ESTILOS.map(x => item('estilo', x, N.estilos.includes(x.id))).join('')}</div>`;
const telaSons = () => `<h1>Efeitos <span class="grad">sonoros</span></h1><p class="intro">Clique para ouvir e escolher. O Claude encaixa cada som no momento certo (entrada de texto, troca de cena, impacto). Sem nenhum escolhido, o vídeo fica sem efeitos sonoros.</p><div class="grade">${SONS.map(x => item('som', x, N.sons.includes(x.id))).join('')}</div>`;
const telaEfeitos = () => `<h1>Elementos e <span class="grad">movimento</span></h1><p class="intro">O que pode aparecer na tela. Passe o mouse para ver a prévia. Se não escolher nada, o Claude decide.</p>${['Texto', 'Elementos', 'Câmera e transições'].map(cat => `<h3>${cat}</h3><div class="grade">${ELEMENTOS.filter(x => x.cat === cat).map(x => item('el', x, N.elementos.includes(x.id))).join('')}</div>`).join('')}`;
const telaPedido = () => `<h1>Últimos <span class="grad">detalhes</span></h1><p class="intro">Diga com suas palavras como o vídeo deve ficar. Depois clique em <b>Criar vídeo automático</b>, ao lado.</p><div class="form">
  <label class="c larga">Nome do vídeo<input type="text" data-campo="nome" value="${esc(N.nome)}" placeholder="ex.: Reels lançamento Itapema"></label>
  <label class="c larga">Pedido<textarea data-campo="prompt" placeholder="ex.: Vídeo dinâmico para Reels. Cores da marca: laranja e preto. Título forte no começo, mostra os 3 passos com números e termina chamando para o link da bio.">${esc(N.prompt)}</textarea></label>
  <label class="c">Intensidade<select data-campo="intensidade">${[['suave', 'Suave (poucos efeitos)'], ['equilibrada', 'Equilibrada'], ['intensa', 'Bem intensa']].map(([v, r]) => `<option value="${v}" ${N.intensidade === v ? 'selected' : ''}>${r}</option>`).join('')}</select></label>
  <label class="c">Legendas<button class="chave ${N.legendas ? 'on' : ''}" data-chave="legendas"></button></label>
  <label class="c">Quero revisar o corte antes<button class="chave ${N.revisar ? 'on' : ''}" data-chave="revisar"></button></label></div>`;

function desenharResumo() {
  const cheias = N.cenas.filter(c => c.file).length, texto = N.cenas.filter(c => !c.file && c.texto.trim()).length;
  const nomes = (ids, lista) => ids.map(i => lista.find(x => x.id === i)?.nome).filter(Boolean).join(', ') || '—';
  $('resumo').innerHTML = `<b>${N.cenas.length}</b> cenas · ${cheias} com arquivo${texto ? ` · ${texto} só texto` : ''} · ${N.formato}<br>Estilos: <b>${nomes(N.estilos, ESTILOS)}</b><br>Sons: <b>${N.sons.length || '—'}</b> · Efeitos: <b>${N.elementos.length || '—'}</b>`;
  $('criar').disabled = ocupado;
  $('fone').className = { '16:9': 'f169', '1:1': 'f11', '4:5': 'f45' }[N.formato] || '';
}

// ---------- celular ao lado ----------
let demoPalco = null, demoItem = null, demoIni = 0;
const DUR = 3.4;
function mostrarDemo(x) {
  if (!x || x === demoItem) return;
  demoItem = x; demoIni = performance.now();
  $('foneMidia').innerHTML = ''; $('foneTexto').style.display = 'none'; $('fone').querySelector('.boneco').style.display = '';
  demoPalco ||= new Palco($('demoPalco'));
  demoPalco.definir({ largura: 1080, altura: 1920, duracao: DUR, cortes: [], legendas: { ativo: false }, css: '',
    overlays: x.demo ? [{ id: 'demo', start: 0.1, end: DUR - 0.3, html: x.demo, entrada: x.entrada, saida: x.saida, tema: x.tema }] : [],
    zooms: x.zoom ? [{ start: 0.6, end: DUR - 0.6, x: 0.5, y: 0.35, rampa: 0.25, ...x.zoom }] : [] }, []);
  $('foneNome').textContent = x.nome;
}
function mostrarCena(c) {
  demoItem = null; if (demoPalco) demoPalco.definir({ largura: 1080, altura: 1920, duracao: 1, cortes: [], overlays: [], zooms: [], legendas: { ativo: false } }, []);
  const i = N.cenas.indexOf(c);
  $('fone').querySelector('.boneco').style.display = 'none';
  $('foneMidia').innerHTML = c.file ? (c.tipo === 'imagem' ? `<img src="${c.url}">` : `<video src="${c.url}" muted autoplay loop playsinline></video>`) : '';
  $('foneTexto').style.display = c.texto.trim() ? 'block' : 'none'; $('foneTexto').textContent = c.texto;
  $('foneNome').textContent = `Cena ${i + 1}${c.file ? ' · ' + c.file.name : ' · só texto'}`;
}
(function animar() {
  requestAnimationFrame(animar);
  if (!demoItem) return;
  const k = $('fone').clientWidth / 1080; if (!k) return;
  demoPalco.el.style.transform = `scale(${k})`;
  const r = demoPalco.render(((performance.now() - demoIni) / 1000) % DUR, { tocando: true });
  $('fone').querySelector('.boneco').style.transform = `translate(${r.zoom.dx * k}px,${r.zoom.dy * k}px) scale(${r.zoom.z})`;
})();
function tocarSom(som, volume = 0.7) { try { const a = new Audio(`/sons/${som}.wav`); a.volume = volume; a.play().catch(() => {}); } catch {} }

// ---------- ações ----------
const ehMidia = f => /^(video|image)\//.test(f.type) || /\.(mp4|mov|m4v|mkv|webm|jpe?g|png|webp)$/i.test(f.name);
function porArquivo(c, f) { if (c.url) URL.revokeObjectURL(c.url); c.file = f; c.url = f ? URL.createObjectURL(f) : ''; c.tipo = !f ? '' : (f.type.startsWith('image/') || /\.(jpe?g|png|webp)$/i.test(f.name) ? 'imagem' : 'video'); }
// vários arquivos: preenche as cenas vazias em ordem (pelo número do nome) e cria mais se faltar
function distribuir(arquivos, aPartirDe) {
  const num = n => { const m = n.match(/\d+/); return m ? +m[0] : Infinity; };
  arquivos = [...arquivos].filter(ehMidia).sort((a, b) => num(a.name) - num(b.name) || a.name.localeCompare(b.name, 'pt', { numeric: true }));
  let i = aPartirDe ? N.cenas.indexOf(aPartirDe) : 0;
  for (const f of arquivos) {
    while (i < N.cenas.length && N.cenas[i].file && N.cenas[i] !== aPartirDe) i++;
    if (i >= N.cenas.length) N.cenas.push(novaCena());
    porArquivo(N.cenas[i], f); aPartirDe = null; i++;
  }
  desenhar();
}
let alvoArquivo = null;
$('arquivo').onchange = e => { distribuir(e.target.files, alvoArquivo); e.target.value = ''; alvoArquivo = null; };

document.addEventListener('click', e => {
  const al = e.target, d = sel => al.closest(`[${sel}]`)?.getAttribute(sel);
  let v;
  if ((v = d('data-passo'))) { N.passo = v; return desenhar(); }
  if ((v = d('data-chave'))) { N[v] = !N[v]; guardar(); return desenhar(); }
  const alterna = (lista, x, max) => { const i = lista.indexOf(x); if (i >= 0) lista.splice(i, 1); else { if (max && lista.length >= max) lista.shift(); lista.push(x); } guardar(); desenhar(); };
  if ((v = d('data-estilo'))) { mostrarDemo(ESTILOS.find(x => x.id === v)); return alterna(N.estilos, v, MAX_ESTILOS); }
  if ((v = d('data-som'))) { tocarSom(v); return alterna(N.sons, v); }
  if ((v = d('data-el'))) { const x = ELEMENTOS.find(x => x.id === v); mostrarDemo(x); if (x.som) tocarSom(x.som, 0.5); return alterna(N.elementos, v); }
  const a = d('data-a'), cid = d('data-cena'), c = N.cenas.find(c => c.id === cid), i = N.cenas.indexOf(c);
  if (a === 'mais') { N.cenas.push(novaCena()); return desenhar(); }
  if (a === 'menos') { if (N.cenas.length > 1) { const u = N.cenas.pop(); if (u.url) URL.revokeObjectURL(u.url); } return desenhar(); }
  if (a === 'varios') { alvoArquivo = null; return $('arquivo').click(); }
  if (c) {
    if (a === 'tirar') { porArquivo(c, null); return desenhar(); }
    if (a === 'escolher') { if (c.file) { N.sel = c.id; mostrarCena(c); return desenhar(); } alvoArquivo = c; return $('arquivo').click(); }
    if (a === 'apagar') { if (N.cenas.length > 1) { if (c.url) URL.revokeObjectURL(c.url); N.cenas.splice(i, 1); } return desenhar(); }
    if (a === 'esq' && i > 0) { [N.cenas[i - 1], N.cenas[i]] = [N.cenas[i], N.cenas[i - 1]]; return desenhar(); }
    if (a === 'dir' && i < N.cenas.length - 1) { [N.cenas[i + 1], N.cenas[i]] = [N.cenas[i], N.cenas[i + 1]]; return desenhar(); }
    if (!/TEXTAREA|SELECT|INPUT|BUTTON/.test(al.tagName) && N.sel !== c.id) { N.sel = c.id; mostrarCena(c); document.querySelectorAll('.cena').forEach(el => el.classList.toggle('sel', el.dataset.cena === c.id)); }
  }
});
document.addEventListener('input', e => {
  const al = e.target, c = N.cenas.find(c => c.id === al.closest('[data-cena]')?.dataset.cena);
  if (al.dataset.c && c) { c[al.dataset.c] = al.type === 'number' ? Math.max(1, parseFloat(al.value) || 4) : al.value; if (N.sel === c.id) mostrarCena(c); desenharResumo(); }
  else if (al.dataset.campo) { N[al.dataset.campo] = al.value; guardar(); if (al.tagName === 'SELECT') desenhar(); else desenharResumo(); }
});
document.addEventListener('mouseover', e => {
  const b = e.target.closest('.item'); if (!b) return;
  const x = b.dataset.estilo ? ESTILOS.find(x => x.id === b.dataset.estilo) : b.dataset.el ? ELEMENTOS.find(x => x.id === b.dataset.el) : null;
  if (x) mostrarDemo(x);
});
// soltar arquivos: em cima de uma cena preenche a partir dela; fora, preenche as vazias
addEventListener('dragover', e => { e.preventDefault(); e.target.closest?.('.vaga')?.classList.add('solta'); });
addEventListener('dragleave', e => e.target.closest?.('.vaga')?.classList.remove('solta'));
addEventListener('drop', e => { e.preventDefault(); N.passo = 'cenas'; const c = N.cenas.find(c => c.id === e.target.closest?.('[data-cena]')?.dataset.cena); distribuir(e.dataTransfer.files, c); });

// ---------- criar ----------
const limpo = n => n.replace(/[^\p{L}\p{N}.\- ()_]/gu, '_');
async function api(url, opt) { const r = await fetch(url, opt); const j = await r.json(); if (!r.ok) throw new Error(j.erro || r.status); return j; }
const msg = (t, erro) => { $('msg').innerHTML = t; $('msg').className = 'msg' + (erro ? ' erro' : ''); };

$('criar').onclick = async () => {
  const usadas = N.cenas.filter(c => c.file || c.texto.trim());
  if (!usadas.length) { N.passo = 'cenas'; desenhar(); return msg('Coloque pelo menos um vídeo ou imagem em uma cena.', true); }
  ocupado = true; desenharResumo();
  const lote = (N.nome.trim() || 'video') + '-' + Date.now().toString(36).slice(-4);
  try {
    const cenas = [];
    for (let i = 0; i < usadas.length; i++) {
      const c = usadas[i];
      let arquivo = '';
      if (c.file) {
        arquivo = String(i + 1).padStart(2, '0') + '-' + limpo(c.file.name);
        msg(`Enviando cena ${i + 1} de ${usadas.length}…`);
        await api(`/api/enviar?lote=${encodeURIComponent(lote)}&arquivo=${encodeURIComponent(arquivo)}`, { method: 'POST', body: c.file });
      }
      cenas.push({ arquivo, texto: c.texto.trim(), duracao: c.tipo === 'video' ? undefined : +c.duracao, estilo: c.estilo || undefined, transicao: c.transicao || undefined });
    }
    if (!cenas.some(c => c.arquivo)) await api(`/api/enviar?lote=${encodeURIComponent(lote)}&arquivo=.vazio`, { method: 'POST', body: '' });
    const { passo, sel, cenas: _c, ...resto } = N;
    msg('Preparando o vídeo (juntando as cenas e transcrevendo)…');
    await api('/api/novo?lote=' + encodeURIComponent(lote), { method: 'POST', body: JSON.stringify({ pedido: { ...resto, cenas, criado: new Date().toISOString() } }) });
  } catch (e) { ocupado = false; desenharResumo(); msg(e.message, true); }
};

// ---------- eventos do servidor ----------
async function listarVideos() {
  const l = await (await fetch('/api/projetos')).json();
  $('videos').innerHTML = l.length ? l.map(p => `<a href="editor.html?p=${encodeURIComponent(p.nome)}">${esc(p.titulo || p.nome)}<small>${esc(p.status || '')}</small></a>`).join('') : '<span class="ajuda" style="text-align:left;display:block;padding:0 10px">Nenhum ainda.</span>';
}
const ev = new EventSource('/api/eventos');
ev.addEventListener('estado', e => { OUVINDO = JSON.parse(e.data).ouvindo; document.body.classList.toggle('ouvindo', OUVINDO); $('ouvindo').textContent = OUVINDO ? '● Claude pronto para receber' : '○ Claude não está escutando'; });
ev.addEventListener('lista', listarVideos);
ev.addEventListener('projeto', listarVideos);
ev.addEventListener('tarefa', e => {
  const d = JSON.parse(e.data);
  if (d.tipo !== 'importar') return;
  if (d.estado === 'log') msg('Preparando: ' + esc(d.texto));
  if (d.estado === 'erro') { ocupado = false; desenharResumo(); msg('Deu erro ao preparar o vídeo. ' + $('msg').textContent, true); }
  if (d.estado === 'fim') {
    ocupado = false; desenharResumo(); listarVideos();
    msg((OUVINDO ? 'Pronto! O Claude já está editando — acompanhe na conversa.' : 'Pronto! Agora escreva para o Claude: <b>“faz o pedido”</b>.') + ' <a href="editor.html" style="color:var(--a1)">Abrir no editor →</a>');
  }
});

desenhar(); listarVideos();
