// Interface do estúdio: linha do tempo, preview e painéis.
import { Palco } from './palco.js';
import { segmentosMantidos, duracaoSaida, paraSaida, dentroDeCorte, eventosDeSom, fmt } from './tempo.js';
import { ESTILOS, SONS as CAT_SONS, ELEMENTOS, MAX_ESTILOS } from './catalogo.js';

const $ = id => document.getElementById(id);
const video = $('video'), cv = $('cv'), ctx = cv.getContext('2d'), rolo = $('rolo'), painel = $('painel');
const S = { nome: null, proj: null, palavras: [], onda: { pps: 50, picos: [] }, segs: [], t: 0, tocando: false, pps: 60, aba: 'corte', sel: null, tesoura: false, thumbs: null, finais: [] };
let palco, sujo = true, salvando = null, timerSalvar = null, desfazer = [];

// linhas da linha do tempo (y, altura)
const L = { regua: [0, 24], thumbs: [24, 54], onda: [80, 70], visual: [158, 26], zoom: [190, 22], sons: [216, 20] };
const ALT = 240;
const cor = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
const C = { som: cor('--som'), acento: cor('--acento'), onda: cor('--onda'), corte: cor('--corte'), visual: cor('--visual'), zoom: cor('--zoomc'), fraco: cor('--fraco'), borda: cor('--borda') };
const id = p => p + Math.random().toString(36).slice(2, 7);

// ---------- dados ----------
async function api(url, opt) { const r = await fetch(url, opt); const j = await r.json(); if (!r.ok && r.status !== 409) throw new Error(j.erro || r.status); return { status: r.status, ...j }; }

async function listarProjetos(abrir) {
  const lista = await (await fetch('/api/projetos')).json();
  $('projetos').innerHTML = lista.map(p => `<option value="${p.nome}">${esc(p.titulo || p.nome)}</option>`).join('');
  document.body.classList.toggle('sem-projeto', lista.length === 0);
  $('projetos').hidden = $('btExportar').hidden = lista.length === 0;
  if (!lista.length) { S.nome = null; S.proj = null; S.aba = 'pedido'; marcarAbas(); desenharPainel(); return; }
  const alvo = abrir && lista.find(p => p.nome === abrir) ? abrir : (S.nome && lista.find(p => p.nome === S.nome) ? S.nome : lista[0].nome);
  $('projetos').value = alvo;
  if (alvo !== S.nome || abrir) await abrirProjeto(alvo);
}

async function abrirProjeto(nome, manterTempo = false) {
  const d = await api(`/api/p/${nome}`);
  const troca = S.nome !== nome;
  S.nome = nome; S.proj = d.projeto; S.palavras = d.palavras; S.onda = d.onda; S.finais = d.finais || [];
  if (troca) {
    desfazer = []; S.sel = null; S.t = 0;
    video.src = `/p/${nome}/proxy.mp4`;
    S.thumbs = new Image(); S.thumbs.onload = () => { sujo = true; }; S.thumbs.src = `/p/${nome}/thumbs.jpg`;
    palco.base = `/p/${nome}/`;
    S.aba = S.proj.fase >= 2 ? 'visual' : S.proj.cortes.length || !S.proj.pedido ? 'corte' : 'pedido';
    if (S.proj.pedido) Object.assign(PD, { arquivos: [] }, S.proj.pedido);
    S.pps = Math.max(8, Math.min(240, (cv.clientWidth - 20) / Math.min(S.proj.duracao, 60)));
    $('zoom').value = S.pps;
  }
  if (!manterTempo && troca) rolo.scrollLeft = 0;
  aplicar(false);
}

// recalcula tudo depois de qualquer mudança
function aplicar(salvar = true) {
  const p = S.proj;
  p.cortes.sort((a, b) => a.start - b.start);
  S.segs = segmentosMantidos(p);
  palco.definir(p, S.palavras);
  ajustarTela();
  $('largo').style.width = Math.ceil(p.duracao * S.pps + 40) + 'px';
  $('fase').innerHTML = `<b>Fase ${p.fase}</b> — ${esc(p.status || '')}`;
  marcarAbas();
  desenharPainel();
  sujo = true;
  if (salvar) { clearTimeout(timerSalvar); pendente = true; timerSalvar = setTimeout(gravar, 350); }
}

function marcarAbas() {
  document.querySelectorAll('.abas button').forEach(b => b.classList.toggle('on', b.dataset.aba === S.aba));
  document.body.classList.toggle('aba-pedido', S.aba === 'pedido');
  if (S.proj) requestAnimationFrame(ajustarTela);
}

function mudar(fn) {
  desfazer.push(JSON.stringify(S.proj)); if (desfazer.length > 60) desfazer.shift();
  fn(S.proj);
  aplicar();
}

let pendente = false;
const timerAtivo = () => pendente;
async function gravar() {
  pendente = false;
  if (salvando) { pendente = true; timerSalvar = setTimeout(gravar, 200); return; }
  salvando = api(`/api/p/${S.nome}`, { method: 'PUT', body: JSON.stringify(S.proj) });
  try {
    const r = await salvando;
    if (r.status === 409) { S.proj = r.projeto; aplicar(false); }
    else if (!timerAtivo() && !arrasto) { S.proj = r.projeto; aplicar(false); } // adota a versão validada pelo servidor
    else { S.proj.rev = r.projeto.rev; }
  } catch (e) { console.error(e); }
  salvando = null;
}

const ev = new EventSource('/api/eventos');
ev.addEventListener('projeto', async e => {
  const d = JSON.parse(e.data);
  if (d.nome !== S.nome) return listarProjetos();
  if (salvando) await salvando.catch(() => {});
  if (d.rev > (S.proj.rev || 0) || d.rev == null) abrirProjeto(S.nome, true);
});
ev.addEventListener('lista', () => listarProjetos());
let OUVINDO = false;
ev.addEventListener('estado', e => { OUVINDO = JSON.parse(e.data).ouvindo; document.body.classList.toggle('ouvindo', OUVINDO); $('ouvindo').textContent = OUVINDO ? '● Claude pronto' : '○ Claude não está escutando'; $('ouvindo').title = OUVINDO ? 'O Claude começa sozinho quando você clica em “Salvar e fazer pedido”.' : 'Escreva “abre o estúdio” para o Claude voltar a escutar, ou “faz o pedido” depois de salvar.'; });
ev.addEventListener('tarefa', e => {
  const d = JSON.parse(e.data), box = $('tarefa');
  box.hidden = false; $('tarefaLink').hidden = true; $('tarefaX').hidden = true;
  const rotulo = d.tipo === 'exportar' ? 'Exportando' : 'Importando';
  if (d.estado === 'inicio') { box.className = ''; $('tarefaTxt').textContent = rotulo + '…'; }
  if (d.estado === 'log') $('tarefaTxt').textContent = `${rotulo}: ${d.texto}`;
  if (d.estado === 'erro') { box.className = 'erro'; $('tarefaTxt').textContent = 'Deu erro — ' + $('tarefaTxt').textContent; $('tarefaX').hidden = false; }
  if (d.estado === 'fim') {
    box.className = 'ok'; $('tarefaX').hidden = false;
    if (d.tipo === 'exportar') {
      $('tarefaTxt').textContent = 'Vídeo final pronto.';
      const a = $('tarefaLink'); a.hidden = false; a.textContent = 'Assistir / baixar'; a.href = `/p/${d.nome}/final.mp4?v=${Date.now()}`; a.target = '_blank';
      api(`/api/p/${d.nome}/abrir-pasta`, { method: 'POST' }).catch(() => {});
    } else { $('tarefaTxt').textContent = OUVINDO ? 'Vídeo preparado. O Claude já está fazendo o pedido.' : 'Vídeo preparado. Agora escreva para o Claude: “faz o pedido”.'; PD.msg = OUVINDO ? 'Pronto — o Claude está fazendo o pedido. Acompanhe na conversa.' : 'Pronto. Agora escreva para o Claude: <b>“faz o pedido”</b>.'; S.nome = null; listarProjetos(); }
  }
});
$('tarefaX').onclick = () => { $('tarefa').hidden = true; };

// ---------- preview ----------
function ajustarTela() {
  const p = S.proj, tela = $('tela');
  tela.style.aspectRatio = `${p.largura}/${p.altura}`;
  const dir = tela.parentElement, maxH = dir.clientHeight - 40, w = Math.min(dir.clientWidth - 24, maxH * p.largura / p.altura);
  if (innerWidth > 640) tela.style.width = Math.max(120, w) + 'px';
  palco.el.style.transform = `scale(${tela.clientWidth / p.largura})`;
}
addEventListener('resize', () => { if (S.proj) { ajustarTela(); sujo = true; } });

function ir(t, tocar) {
  t = Math.max(0, Math.min(S.proj.duracao - 0.03, t));
  S.t = t; video.currentTime = t; sujo = true;
  if (tocar === true && video.paused) video.play();
}
function alternar() {
  if (video.paused) { if (dentroDeCorte(S.segs, video.currentTime) || video.currentTime >= S.proj.duracao - 0.05) { const g = S.segs.find(g => g.end > video.currentTime + 0.02) || S.segs[0]; if (g) video.currentTime = Math.max(g.start, video.currentTime >= S.proj.duracao - 0.05 ? 0 : video.currentTime); } video.play(); }
  else video.pause();
}
video.addEventListener('play', () => { S.tocando = true; $('btPlay').textContent = '❚❚'; });
video.addEventListener('pause', () => { S.tocando = false; $('btPlay').textContent = '▶'; sujo = true; });
video.addEventListener('seeked', () => { sujo = true; });
$('btPlay').onclick = alternar;

let tAnterior = 0;
function quadro() {
  requestAnimationFrame(quadro);
  animarDemo();
  if (!S.proj) return;
  if (S.tocando) {
    let t = video.currentTime;
    if (dentroDeCorte(S.segs, t)) {
      const g = S.segs.find(g => g.start >= t);
      if (g) { video.currentTime = g.start; t = g.start; } else { video.pause(); }
    }
    // efeitos sonoros: toca os que ficaram entre o quadro anterior e este
    if (t > tAnterior && t - tAnterior < 0.5) for (const e of eventosDeSom(S.proj)) if (e.t > tAnterior && e.t <= t) tocarSom(e.som, e.volume);
    tAnterior = t;
    S.t = t;
    // acompanha a agulha
    const x = t * S.pps - rolo.scrollLeft, w = cv.clientWidth;
    if (!arrasto && (x > w - 60 || x < 0)) rolo.scrollLeft = t * S.pps - 80;
    sujo = true;
  }
  if (!sujo) return;
  sujo = false;
  const r = palco.render(S.t, { tocando: S.tocando });
  video.style.transformOrigin = `${r.zoom.cx * 100}% ${r.zoom.cy * 100}%`;
  const kTela = $('tela').clientWidth / S.proj.largura;
  video.style.transform = r.zoom.z > 1.0005 ? `translate(${r.zoom.dx * kTela}px,${r.zoom.dy * kTela}px) scale(${r.zoom.z})` : '';
  $('tempo').innerHTML = `<b>${fmt(paraSaida(S.segs, S.t))}</b> / ${fmt(duracaoSaida(S.segs))}`;
  desenhar();
  marcarPalavra();
}

// ---------- linha do tempo ----------
const xDe = t => t * S.pps - rolo.scrollLeft + 10;
const tDe = x => (x - 10 + rolo.scrollLeft) / S.pps;

function desenhar() {
  const dpr = devicePixelRatio || 1, w = cv.clientWidth, p = S.proj;
  if (cv.width !== Math.round(w * dpr)) { cv.width = Math.round(w * dpr); cv.height = Math.round(ALT * dpr); }
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  ctx.clearRect(0, 0, w, ALT);
  const t0 = Math.max(0, tDe(0)), t1 = Math.min(p.duracao, tDe(w));
  const xa = xDe(0), xb = xDe(p.duracao);

  // régua
  ctx.font = '10px system-ui'; ctx.textBaseline = 'middle';
  const passos = [0.5, 1, 2, 5, 10, 15, 30, 60, 120]; const passo = passos.find(s => s * S.pps >= 70) || 300;
  for (let t = Math.floor(t0 / passo) * passo; t <= t1; t += passo) {
    const x = xDe(t); ctx.fillStyle = C.borda; ctx.fillRect(x, 16, 1, 8);
    ctx.fillStyle = C.fraco; ctx.fillText(fmt(t, passo < 1 ? 1 : 0), x + 4, 10);
  }
  // miniaturas
  const [ty, th] = L.thumbs;
  ctx.fillStyle = '#15171c'; ctx.fillRect(xa, ty, xb - xa, th);
  if (S.thumbs?.complete && S.thumbs.naturalWidth && p.thumbs) {
    const tw = th * p.thumbs.w / p.thumbs.h;
    ctx.save(); ctx.beginPath(); ctx.rect(Math.max(0, xa), ty, Math.min(w, xb) - Math.max(0, xa), th); ctx.clip();
    for (let x = xa + Math.floor((Math.max(0, -xa)) / tw) * tw; x < Math.min(w, xb); x += tw) {
      const i = Math.max(0, Math.min(p.thumbs.n - 1, Math.floor(tDe(x + tw / 2) / p.thumbs.passo)));
      ctx.drawImage(S.thumbs, i * p.thumbs.w, 0, p.thumbs.w, p.thumbs.h, x, ty, tw + 0.5, th);
    }
    ctx.restore();
  }
  // divisas dos clipes (projeto montado de vários arquivos)
  if (p.clipes?.length > 1) for (let i = 0; i < p.clipes.length; i++) {
    const c = p.clipes[i], x0 = xDe(c.start), x1 = xDe(c.end);
    if (x1 < 0 || x0 > w) continue;
    if (i) { ctx.fillStyle = '#fff'; ctx.fillRect(x0 - 1, ty, 2, th); }
    const rot = `${i + 1} · ${c.nome}`;
    ctx.save(); ctx.beginPath(); ctx.rect(x0, ty, x1 - x0 - 2, 16); ctx.clip();
    ctx.fillStyle = 'rgba(0,0,0,.62)'; ctx.fillRect(x0 + 1, ty, Math.min(x1 - x0 - 3, ctx.measureText(rot).width + 10), 15);
    ctx.fillStyle = c.tipo === 'imagem' ? C.visual : '#fff'; ctx.fillText(rot, x0 + 6, ty + 8); ctx.restore();
  }
  // onda
  const [oy, oh] = L.onda, meio = oy + oh / 2, pk = S.onda.picos, pps = S.onda.pps;
  ctx.fillStyle = '#111317'; ctx.fillRect(xa, oy, xb - xa, oh);
  for (let x = Math.max(0, Math.floor(xa)); x < Math.min(w, xb); x++) {
    const a = Math.floor(tDe(x) * pps), b = Math.max(a + 1, Math.floor(tDe(x + 1) * pps));
    let m = 0; for (let i = a; i < b && i < pk.length; i++) if (pk[i] > m) m = pk[i];
    const h = Math.max(1, Math.pow(m / 255, 0.7) * (oh - 8));
    ctx.fillStyle = dentroDeCorte(S.segs, tDe(x + 0.5)) ? '#4a4f5c' : C.onda;
    ctx.fillRect(x, meio - h / 2, 1, h);
  }
  // cortes
  for (const c of p.cortes) {
    const x0 = xDe(c.start), x1 = xDe(c.end);
    if (x1 < 0 || x0 > w) continue;
    const sel = S.sel?.id === c.id;
    if (c.ativo) {
      ctx.fillStyle = 'rgba(255,77,94,.30)'; ctx.fillRect(x0, ty, x1 - x0, th + 2 + oh + 2);
      ctx.save(); ctx.beginPath(); ctx.rect(x0, ty, x1 - x0, th + oh + 4); ctx.clip();
      ctx.strokeStyle = 'rgba(255,77,94,.55)'; ctx.lineWidth = 1; ctx.beginPath();
      for (let x = x0 - 140; x < x1; x += 7) { ctx.moveTo(x, ty + th + oh + 4); ctx.lineTo(x + 130, ty); }
      ctx.stroke(); ctx.restore();
    }
    ctx.strokeStyle = sel ? '#fff' : C.corte; ctx.lineWidth = sel ? 2 : 1;
    ctx.setLineDash(c.ativo ? [] : [4, 3]); ctx.strokeRect(x0 + 0.5, ty + 0.5, Math.max(1, x1 - x0 - 1), th + oh + 3); ctx.setLineDash([]);
  }
  // faixas de gráficos e zoom
  const faixa = (lista, [y, h], corF, rot, tipo) => {
    ctx.fillStyle = '#121419'; ctx.fillRect(xa, y, xb - xa, h);
    if (!lista.length && xa < w) { ctx.fillStyle = '#3d4250'; ctx.fillText(rot, Math.max(4, xa + 6), y + h / 2); }
    for (const o of lista) {
      const x0 = xDe(o.start), x1 = xDe(o.end);
      if (x1 < 0 || x0 > w) continue;
      const sel = S.sel?.id === o.id;
      ctx.fillStyle = corF; ctx.globalAlpha = sel ? 1 : 0.75;
      rr(x0, y + 1, Math.max(3, x1 - x0), h - 2, 5); ctx.fill(); ctx.globalAlpha = 1;
      if (sel) { ctx.strokeStyle = '#fff'; ctx.lineWidth = 2; ctx.stroke(); }
      if (x1 - x0 > 30) { ctx.save(); ctx.beginPath(); ctx.rect(x0, y, x1 - x0 - 4, h); ctx.clip(); ctx.fillStyle = '#16120a'; ctx.font = '600 11px system-ui'; ctx.fillText(tipo === 'zoom' ? `${o.escala.toFixed(2)}×` : o.nome, x0 + 6, y + h / 2 + 0.5); ctx.restore(); ctx.font = '10px system-ui'; }
    }
  };
  faixa(p.overlays, L.visual, C.visual, 'gráficos (Fase 2)', 'overlay');
  faixa(p.zooms, L.zoom, C.zoom, 'zooms', 'zoom');
  // efeitos sonoros
  { const [y, h] = L.sons; ctx.fillStyle = '#121419'; ctx.fillRect(xa, y, xb - xa, h);
    const evs = eventosDeSom(p);
    if (!evs.length && xa < w) { ctx.fillStyle = '#4d3d5c'; ctx.fillText('efeitos sonoros', Math.max(4, xa + 6), y + h / 2); }
    for (const e of evs) { const x = xDe(e.t); if (x < -80 || x > w) continue; const sel = S.sel?.id === e.id && S.sel.tipo === 'som';
      ctx.fillStyle = C.som; ctx.globalAlpha = sel ? 1 : 0.8; rr(x - 2, y + 2, ctx.measureText('♪ ' + e.som).width + 12, h - 4, 6); ctx.fill(); ctx.globalAlpha = 1;
      if (sel) { ctx.strokeStyle = '#fff'; ctx.lineWidth = 2; ctx.stroke(); }
      ctx.fillStyle = '#fff'; ctx.fillText('♪ ' + e.som, x + 4, y + h / 2 + 0.5); } }
  // notas
  for (const n of p.notas) if (!n.feita) { const x = xDe(n.t); ctx.fillStyle = C.visual; ctx.fillRect(x, 2, 2, 20); ctx.beginPath(); ctx.moveTo(x + 2, 2); ctx.lineTo(x + 12, 6); ctx.lineTo(x + 2, 10); ctx.fill(); }
  // rascunho de corte
  if (arrasto?.tipo === 'novo') { ctx.fillStyle = 'rgba(255,77,94,.4)'; ctx.fillRect(xDe(Math.min(arrasto.a, arrasto.b)), ty, Math.abs(arrasto.b - arrasto.a) * S.pps, th + oh + 4); }
  // agulha
  const xp = xDe(S.t); ctx.fillStyle = C.acento; ctx.fillRect(xp - 1, 0, 2, ALT);
  ctx.beginPath(); ctx.moveTo(xp - 6, 0); ctx.lineTo(xp + 6, 0); ctx.lineTo(xp, 9); ctx.fill();
}
function rr(x, y, w, h, r) { r = Math.min(r, w / 2); ctx.beginPath(); ctx.roundRect(x, y, w, h, r); }

rolo.addEventListener('scroll', () => { sujo = true; });
$('linha').addEventListener('wheel', e => {
  e.preventDefault();
  if (e.ctrlKey || e.metaKey) { const t = tDe(e.offsetX); definirZoom(S.pps * (e.deltaY < 0 ? 1.15 : 0.87)); rolo.scrollLeft = t * S.pps - e.offsetX + 10; }
  else rolo.scrollLeft += Math.abs(e.deltaX) > Math.abs(e.deltaY) ? e.deltaX : e.deltaY;
}, { passive: false });
function definirZoom(v) { S.pps = Math.max(8, Math.min(240, v)); $('zoom').value = S.pps; $('largo').style.width = Math.ceil(S.proj.duracao * S.pps + 40) + 'px'; sujo = true; }
$('zoom').oninput = e => { const meio = tDe(cv.clientWidth / 2); definirZoom(+e.target.value); rolo.scrollLeft = meio * S.pps - cv.clientWidth / 2 + 10; };

let arrasto = null;
function alvoEm(x, y) {
  const t = tDe(x), tol = 6 / S.pps, p = S.proj;
  const em = ([ly, lh]) => y >= ly && y < ly + lh;
  const procurar = (lista, tipo, mover) => {
    for (const o of lista) {
      if (t < o.start - tol || t > o.end + tol) continue;
      if (Math.abs(t - o.start) <= tol) return { tipo, o, parte: 'ini' };
      if (Math.abs(t - o.end) <= tol) return { tipo, o, parte: 'fim' };
      return { tipo, o, parte: mover ? 'corpo' : 'clique' };
    }
  };
  if (em(L.visual)) return procurar(p.overlays, 'overlay', true);
  if (em(L.zoom)) return procurar(p.zooms, 'zoom', true);
  if (em(L.sons)) { const o = p.sons.find(o => t >= o.t - tol && t <= o.t + 70 / S.pps); return o ? { tipo: 'som', o, parte: 'ponto' } : null; }
  if (y >= L.thumbs[0] && y < L.onda[0] + L.onda[1]) return procurar(p.cortes, 'corte', false);
  return null;
}
cv.addEventListener('pointermove', e => {
  if (arrasto || !S.proj) return;
  const a = alvoEm(e.offsetX, e.offsetY);
  cv.style.cursor = a ? (a.parte === 'corpo' ? 'grab' : a.parte === 'clique' ? 'pointer' : 'ew-resize') : (S.tesoura || e.shiftKey ? 'crosshair' : 'default');
});
cv.addEventListener('pointerdown', e => {
  if (!S.proj) return;
  cv.setPointerCapture(e.pointerId);
  const t = tDe(e.offsetX), a = alvoEm(e.offsetX, e.offsetY);
  const naOnda = e.offsetY >= L.thumbs[0] && e.offsetY < L.onda[0] + L.onda[1];
  if ((S.tesoura || e.shiftKey) && naOnda && (!a || a.parte === 'clique')) { arrasto = { tipo: 'novo', a: t, b: t }; return; }
  if (a) {
    S.sel = { tipo: a.tipo, id: a.o.id };
    if (a.tipo !== 'corte' && S.aba !== 'visual') S.aba = 'visual';
    if (a.tipo === 'corte' && S.aba !== 'corte') S.aba = 'corte';
    arrasto = { tipo: 'editar', alvo: a, t0: t, ini: a.o.start ?? a.o.t, fim: a.o.end ?? a.o.t, mexeu: false, antes: JSON.stringify(S.proj) };
    aplicar(false);
    return;
  }
  S.sel = null; arrasto = { tipo: 'agulha' }; video.pause(); ir(t); desenharPainel();
});
cv.addEventListener('pointermove', e => {
  if (!arrasto) return;
  const t = Math.max(0, Math.min(S.proj.duracao, tDe(e.offsetX)));
  if (arrasto.tipo === 'agulha') ir(t);
  else if (arrasto.tipo === 'novo') { arrasto.b = t; sujo = true; }
  else {
    const { alvo, t0, ini, fim } = arrasto, o = alvo.o, d = t - t0;
    if (Math.abs(d) * S.pps < 3 && !arrasto.mexeu) return;
    arrasto.mexeu = true;
    if (alvo.parte === 'ponto') o.t = Math.max(0, Math.min(S.proj.duracao, ini + d));
    else if (alvo.parte === 'ini') o.start = Math.max(0, Math.min(fim - 0.1, ini + d));
    else if (alvo.parte === 'fim') o.end = Math.min(S.proj.duracao, Math.max(ini + 0.1, fim + d));
    else if (alvo.parte === 'corpo') { const dd = Math.max(-ini, Math.min(S.proj.duracao - fim, d)); o.start = ini + dd; o.end = fim + dd; }
    S.segs = segmentosMantidos(S.proj); palco.definir(S.proj, S.palavras); ajustarTela();
    if (alvo.parte === 'ini' || alvo.parte === 'fim') ir(alvo.parte === 'ini' ? o.start : o.end); else sujo = true;
  }
});
cv.addEventListener('pointerup', () => {
  const a = arrasto; arrasto = null;
  if (!a) return;
  if (a.tipo === 'novo') {
    const s = Math.min(a.a, a.b), f = Math.max(a.a, a.b);
    if (f - s > 0.08) { const novo = { id: id('c'), start: s, end: f, motivo: 'manual', ativo: true }; mudar(p => p.cortes.push(novo)); S.sel = { tipo: 'corte', id: novo.id }; desenharPainel(); }
    if (S.tesoura) { S.tesoura = false; $('btTesoura').classList.remove('on'); }
    sujo = true;
  } else if (a.tipo === 'editar') {
    if (a.mexeu) { desfazer.push(a.antes); aplicar(); }
    else if (a.alvo.tipo === 'som') { ir(Math.max(0, a.alvo.o.t - 0.02)); tocarSom(a.alvo.o.som, a.alvo.o.volume); }
    else if (a.alvo.tipo !== 'corte') ir(a.alvo.o.start + 0.6);
    else ir(Math.max(0, a.alvo.o.start - 0.01));
  }
});
cv.addEventListener('dblclick', e => { const a = alvoEm(e.offsetX, e.offsetY); if (a?.tipo === 'corte') mudar(() => { a.o.ativo = !a.o.ativo; }); });
$('btTesoura').onclick = () => { S.tesoura = !S.tesoura; $('btTesoura').classList.toggle('on', S.tesoura); };

// mover gráfico arrastando no preview
$('tela').addEventListener('pointerdown', e => {
  const o = S.sel?.tipo === 'overlay' && S.proj.overlays.find(o => o.id === S.sel.id);
  if (!o || S.t < o.start || S.t > o.end) return;
  const k = S.proj.largura / $('tela').clientWidth, x0 = e.clientX, y0 = e.clientY, ox = o.x || 0, oy = o.y || 0, antes = JSON.stringify(S.proj);
  let mexeu = false;
  const mv = ev => { mexeu = true; o.x = Math.round(ox + (ev.clientX - x0) * k); o.y = Math.round(oy + (ev.clientY - y0) * k); palco.definir(S.proj, S.palavras); sujo = true; };
  const up = () => { removeEventListener('pointermove', mv); removeEventListener('pointerup', up); if (mexeu) { desfazer.push(antes); aplicar(); } };
  addEventListener('pointermove', mv); addEventListener('pointerup', up);
});

// ---------- painéis ----------
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
document.querySelectorAll('.abas button').forEach(b => b.onclick = () => { S.aba = b.dataset.aba; if (S.proj) aplicar(false); else { marcarAbas(); desenharPainel(); } });

function desenharPainel() {
  const p = S.proj;
  const foco = document.activeElement;
  if (foco && painel.contains(foco) && /INPUT|TEXTAREA|SELECT/.test(foco.tagName) && foco.type !== 'checkbox') { painel.dataset.pendente = '1'; return; }
  delete painel.dataset.pendente;
  if (S.aba === 'pedido' || !p) { const y = painel.scrollTop; painel.innerHTML = htmlPedido(); painel.scrollTop = y; return; }
  const selO = S.sel?.tipo === 'overlay' && p.overlays.find(o => o.id === S.sel.id);
  const selZ = S.sel?.tipo === 'zoom' && p.zooms.find(o => o.id === S.sel.id);
  const selS = S.sel?.tipo === 'som' && p.sons.find(o => o.id === S.sel.id);
  $('tela').classList.toggle('mover', !!selO);
  $('dica').textContent = selO ? 'Arraste no vídeo para mover o gráfico' : '';
  let h = '';
  if (S.aba === 'corte') {
    const ativos = p.cortes.filter(c => c.ativo), tirado = p.duracao - duracaoSaida(S.segs);
    h += `<div class="resumo"><span><b>${fmt(p.duracao, 1)}</b> original</span><span>→ <b>${fmt(duracaoSaida(S.segs), 1)}</b> final</span><span>${ativos.length} cortes · ${tirado.toFixed(1)}s removidos</span></div>`;
    h += `<div class="acoes"><button class="bt mini" data-a="todos-on">Ligar todos</button><button class="bt mini" data-a="todos-off">Desligar todos</button><button class="bt mini" data-a="desfazer">↶ Desfazer</button></div>`;
    h += p.cortes.length ? '' : '<p class="ajuda">Nenhum corte ainda. Peça ao Claude: “faz o corte desse vídeo”, ou clique em ✂ Cortar e arraste na linha do tempo.</p>';
    for (const c of p.cortes) h += `<div class="lin ${c.ativo ? '' : 'off'} ${S.sel?.id === c.id ? 'sel' : ''}" data-corte="${c.id}"><span class="pt" style="background:var(--corte)"></span><span class="t">${fmt(c.start)}–${fmt(c.end)}</span><span class="m">${esc(c.motivo || 'corte')}</span><span class="d">${(c.end - c.start).toFixed(1)}s</span><button class="chave ${c.ativo ? 'on' : ''}" data-chave="${c.id}" title="Ligar/desligar este corte"></button><button class="bt mini perigo" data-del-corte="${c.id}" title="Apagar">×</button></div>`;
    h += '<p class="ajuda">Clique num corte para ouvir a emenda. Arraste as bordas na linha do tempo para ajustar. Duplo clique liga/desliga.</p>';
  } else if (S.aba === 'legendas') {
    const c = p.legendas;
    h += `<div class="form">
      <label>Legendas <button class="chave verde ${c.ativo ? 'on' : ''}" data-leg="ativo"></button></label>
      <label>Estilo <select data-leg="estilo">${[['destaque', 'Palavra em destaque'], ['caixa', 'Caixa colorida'], ['karaoke', 'Karaokê'], ['palavra', 'Uma palavra por vez'], ['simples', 'Simples'], ['limpa', 'Limpa (sem contorno)']].map(([v, r]) => `<option value="${v}" ${c.estilo === v ? 'selected' : ''}>${r}</option>`).join('')}</select></label>
      <label>Altura na tela <input type="range" min="10" max="92" value="${c.posicao}" data-leg="posicao"></label>
      <label>Tamanho <input type="range" min="36" max="140" value="${c.tamanho}" data-leg="tamanho"></label>
      <label>Palavras por linha <input type="range" min="1" max="6" value="${c.maxPalavras}" data-leg="maxPalavras"></label>
      <label>Cor do texto <input type="color" value="${c.cor}" data-leg="cor"></label>
      <label>Cor do destaque <input type="color" value="${c.destaque}" data-leg="destaque"></label>
      <label>MAIÚSCULAS <button class="chave verde ${c.maiusculas ? 'on' : ''}" data-leg="maiusculas"></button></label></div>`;
    h += '<h3>Texto falado — clique numa palavra para corrigir</h3><div class="fala" id="fala">';
    for (const w of S.palavras) { if (dentroDeCorte(S.segs, (w.t[0] + w.t[1]) / 2)) continue; h += `<span data-w="${w.i}" contenteditable="plaintext-only" spellcheck="false">${esc(w.w)}</span> `; }
    h += '</div>';
  } else {
    h += `<div class="acoes"><button class="bt mini" data-a="novo-texto">+ Texto</button><button class="bt mini" data-a="novo-card">+ Card</button><button class="bt mini" data-a="novo-zoom">+ Zoom aqui</button><button class="bt mini" data-a="novo-som">+ Som aqui</button><button class="bt mini" data-a="desfazer">↶ Desfazer</button></div>`;
    if (selO) {
      const o = selO;
      h += `<h3>Gráfico selecionado</h3><div class="form">
        <label>Nome <input type="text" value="${esc(o.nome)}" data-o="nome"></label>
        <label>Início (s) <input type="number" step="0.05" value="${o.start.toFixed(2)}" data-o="start"></label>
        <label>Fim (s) <input type="number" step="0.05" value="${o.end.toFixed(2)}" data-o="end"></label>
        <label>Entrada <select data-o="entrada">${['sobe', 'pop', 'fade', 'esq', 'dir', 'zoom', 'nenhuma'].map(v => `<option ${(o.entrada || 'sobe') === v ? 'selected' : ''}>${v}</option>`).join('')}</select></label>
        <label>Saída <select data-o="saida">${['fade', 'desce', 'pop', 'nenhuma'].map(v => `<option ${(o.saida || 'fade') === v ? 'selected' : ''}>${v}</option>`).join('')}</select></label>
        <label>Tamanho <input type="range" min="0.4" max="1.8" step="0.02" value="${o.escala || 1}" data-o="escala"></label>
        <label class="larga">Conteúdo (HTML) <textarea data-o="html" spellcheck="false">${esc(o.html)}</textarea></label></div>
        <div class="acoes"><button class="bt mini" data-a="dup">Duplicar</button><button class="bt mini" data-a="centro">Recentralizar</button><button class="bt mini perigo" data-a="del">Apagar</button></div>`;
    } else if (selZ) {
      const z = selZ;
      h += `<h3>Zoom selecionado</h3><div class="form">
        <label>Início (s) <input type="number" step="0.05" value="${z.start.toFixed(2)}" data-z="start"></label>
        <label>Fim (s) <input type="number" step="0.05" value="${z.end.toFixed(2)}" data-z="end"></label>
        <label>Aproximação ${z.escala.toFixed(2)}× <input type="range" min="1.03" max="2" step="0.01" value="${z.escala}" data-z="escala"></label>
        <label>Foco horizontal <input type="range" min="0" max="1" step="0.01" value="${z.x}" data-z="x"></label>
        <label>Foco vertical <input type="range" min="0" max="1" step="0.01" value="${z.y}" data-z="y"></label>
        <label>Suavidade (0 = seco) <input type="range" min="0" max="1" step="0.05" value="${z.rampa}" data-z="rampa"></label></div>
        <div class="acoes"><button class="bt mini perigo" data-a="del">Apagar</button></div>`;
    }
    if (selS) h += `<h3>Efeito sonoro selecionado</h3><div class="form">
        <label>Som <select data-s="som">${CAT_SONS.map(c => `<option value="${c.id}" ${selS.som === c.id ? 'selected' : ''}>${c.nome}</option>`).join('')}</select></label>
        <label>Volume <input type="range" min="0.1" max="1.2" step="0.05" value="${selS.volume}" data-s="volume"></label></div>
        <div class="acoes"><button class="bt mini" data-a="ouvir">▶ Ouvir</button><button class="bt mini perigo" data-a="del">Apagar</button></div>`;
    if (selO) h = h.replace('<label class="larga">Conteúdo (HTML)', `<label>Estilo <select data-o="tema"><option value="">(do projeto)</option>${ESTILOS.filter(e => e.tema).map(e => `<option value="${e.tema}" ${selO.tema === e.tema ? 'selected' : ''}>${e.nome}</option>`).join('')}</select></label><label>Som ao entrar <select data-o="som"><option value="">nenhum</option>${CAT_SONS.map(c => `<option value="${c.id}" ${selO.som === c.id ? 'selected' : ''}>${c.nome}</option>`).join('')}</select></label><label class="larga">Conteúdo (HTML)`);
    h += '<h3>Na linha do tempo</h3>';
    if (!p.overlays.length && !p.zooms.length) h += '<p class="ajuda">Nada ainda. Depois de aprovar o corte, peça ao Claude: “pode fazer o visual”.</p>';
    const itens = [...p.overlays.map(o => ({ o, tipo: 'overlay' })), ...p.zooms.map(o => ({ o, tipo: 'zoom' }))].sort((a, b) => a.o.start - b.o.start);
    for (const { o, tipo } of itens) h += `<div class="lin ${S.sel?.id === o.id ? 'sel' : ''}" data-item="${tipo}:${o.id}"><span class="pt" style="background:var(--${tipo === 'zoom' ? 'zoomc' : 'visual'})"></span><span class="t">${fmt(o.start)}–${fmt(o.end)}</span><span class="m">${tipo === 'zoom' ? `Zoom ${o.escala.toFixed(2)}×` : esc(o.nome)}</span><span class="d">${(o.end - o.start).toFixed(1)}s</span></div>`;
  }
  const notas = p.notas.filter(n => !n.feita);
  if (notas.length) {
    h += `<h3>Notas para o Claude (${notas.length})</h3>`;
    for (const n of notas) h += `<div class="nota-l" data-nota="${n.id}"><span class="t">⚑ ${fmt(n.t, 1)}</span><span class="m">${esc(n.texto)}</span><button class="bt mini perigo" data-del-nota="${n.id}">×</button></div>`;
    h += '<p class="ajuda">Quando terminar de marcar, diga ao Claude: “resolve as notas”.</p>';
  }
  const y = painel.scrollTop; painel.innerHTML = h; painel.scrollTop = y;
}

function marcarPalavra() {
  const f = $('fala'); if (!f) return;
  const atual = f.querySelector('.agora');
  const w = S.palavras.find(w => S.t >= w.t[0] && S.t < w.t[1]);
  const el = w && f.querySelector(`[data-w="${w.i}"]`);
  if (atual !== el) { atual?.classList.remove('agora'); if (el && document.activeElement !== el) el.classList.add('agora'); }
}

painel.addEventListener('click', e => {
  const p = S.proj, al = e.target;
  if (cliquePedido(al)) return;
  if (!p) return;
  const d = sel => al.closest(`[${sel}]`)?.getAttribute(sel);
  let v;
  if ((v = d('data-chave'))) return mudar(() => { const c = p.cortes.find(c => c.id === v); c.ativo = !c.ativo; });
  if ((v = d('data-del-corte'))) return mudar(() => { p.cortes = p.cortes.filter(c => c.id !== v); });
  if ((v = d('data-del-nota'))) return mudar(() => { p.notas = p.notas.filter(n => n.id !== v); });
  if ((v = d('data-corte'))) { const c = p.cortes.find(c => c.id === v); S.sel = { tipo: 'corte', id: v }; rolo.scrollLeft = Math.max(0, c.start * S.pps - cv.clientWidth / 3); ir(Math.max(0, c.start - 1.2), true); return desenharPainel(); }
  if ((v = d('data-item'))) { const [tipo, oid] = v.split(':'); const o = (tipo === 'zoom' ? p.zooms : p.overlays).find(o => o.id === oid); S.sel = { tipo, id: oid }; video.pause(); rolo.scrollLeft = Math.max(0, o.start * S.pps - cv.clientWidth / 3); ir(Math.min(o.end - 0.05, o.start + 0.7)); return desenharPainel(); }
  if ((v = d('data-nota'))) return ir(p.notas.find(n => n.id === v).t);
  if ((v = d('data-leg')) && al.classList.contains('chave')) return mudar(() => { p.legendas[v] = !p.legendas[v]; });
  if ((v = d('data-w')) && al.dataset.w) { const w = S.palavras.find(w => w.i === +v); if (w && !S.tocando) ir(w.t[0] + 0.01); return; }
  const a = d('data-a'); if (!a) return;
  if (a === 'todos-on' || a === 'todos-off') return mudar(() => p.cortes.forEach(c => { c.ativo = a === 'todos-on'; }));
  if (a === 'desfazer') return desfaz();
  const fim = Math.min(p.duracao, S.t + 2.5);
  if (a === 'novo-texto' || a === 'novo-card') {
    const o = { id: id('v'), start: S.t, end: fim, nome: a === 'novo-card' ? 'Card' : 'Texto', entrada: 'pop', saida: 'fade',
      html: a === 'novo-card' ? '<div class="baixo"><div class="card centrado"><div class="kicker">Dica</div><div class="titulo p">Seu texto aqui</div></div></div>' : '<div class="centro"><div class="chamada">Seu <b>texto</b></div></div>' };
    S.sel = { tipo: 'overlay', id: o.id }; return mudar(() => p.overlays.push(o));
  }
  if (a === 'novo-zoom') { const z = { id: id('z'), start: S.t, end: fim, escala: 1.18, x: 0.5, y: 0.38, rampa: 0.25 }; S.sel = { tipo: 'zoom', id: z.id }; return mudar(() => p.zooms.push(z)); }
  if (a === 'novo-som') { const n = { id: id('s'), t: S.t, som: 'whoosh', volume: 0.7 }; S.sel = { tipo: 'som', id: n.id }; tocarSom('whoosh'); return mudar(() => p.sons.push(n)); }
  if (a === 'ouvir') { const o = p.sons.find(o => o.id === S.sel.id); return tocarSom(o.som, o.volume); }
  if (a === 'del') return apagarSel();
  if (a === 'dup') { const o = p.overlays.find(o => o.id === S.sel.id); const n = { ...o, id: id('v'), start: Math.min(p.duracao - 0.2, o.end + 0.1), end: Math.min(p.duracao, o.end + 0.1 + (o.end - o.start)) }; S.sel = { tipo: 'overlay', id: n.id }; return mudar(() => p.overlays.push(n)); }
  if (a === 'centro') return mudar(() => { const o = p.overlays.find(o => o.id === S.sel.id); o.x = 0; o.y = 0; o.escala = 1; });
});
painel.addEventListener('input', e => {
  const al = e.target, p = S.proj;
  const num = v => al.type === 'range' || al.type === 'number' ? parseFloat(v) : v;
  if (al.dataset.leg) { p.legendas[al.dataset.leg] = num(al.value); aplicarSemPainel(); }
  else if (al.dataset.pdCampo) { PD[al.dataset.pdCampo] = al.value; guardarPD(); }
  else if (al.dataset.s) { const o = p.sons.find(o => o.id === S.sel.id); o[al.dataset.s] = num(al.value); if (al.dataset.s === 'som') tocarSom(o.som, o.volume); aplicarSemPainel(); }
  else if (al.dataset.o || al.dataset.z) {
    const o = al.dataset.o ? p.overlays.find(o => o.id === S.sel.id) : p.zooms.find(o => o.id === S.sel.id);
    const k = al.dataset.o || al.dataset.z, v = num(al.value);
    if ((k === 'start' || k === 'end') && !isFinite(v)) return;
    if ((k === 'tema' || k === 'som') && !v) delete o[k]; else o[k] = v;
    if (o.end <= o.start) o.end = o.start + 0.1;
    aplicarSemPainel();
  }
});
function aplicarSemPainel() { S.segs = segmentosMantidos(S.proj); palco.definir(S.proj, S.palavras); ajustarTela(); sujo = true; clearTimeout(timerSalvar); pendente = true; timerSalvar = setTimeout(gravar, 350); }
painel.addEventListener('focusin', e => { if (/INPUT|TEXTAREA|SELECT/.test(e.target.tagName)) desfazer.push(JSON.stringify(S.proj)); });
painel.addEventListener('focusout', e => {
  const w = e.target.dataset?.w;
  if (w != null) {
    const pal = S.palavras.find(x => x.i === +w), txt = e.target.textContent.trim();
    if (pal && txt !== pal.w) { if (txt) pal.w = txt; else pal.oculta = true; fetch(`/api/p/${S.nome}/palavras`, { method: 'PUT', body: JSON.stringify(S.palavras) }); palco.definir(S.proj, S.palavras); sujo = true; }
  }
  setTimeout(() => { if (painel.dataset.pendente) desenharPainel(); }, 0);
});
painel.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.dataset?.w != null) { e.preventDefault(); e.target.blur(); } });

function apagarSel() {
  if (!S.sel) return;
  const { tipo, id: i } = S.sel; S.sel = null;
  mudar(p => { if (tipo === 'corte') p.cortes = p.cortes.filter(c => c.id !== i); if (tipo === 'overlay') p.overlays = p.overlays.filter(c => c.id !== i); if (tipo === 'zoom') p.zooms = p.zooms.filter(c => c.id !== i); if (tipo === 'som') p.sons = p.sons.filter(c => c.id !== i); });
}
function desfaz() { const a = desfazer.pop(); if (!a) return; const rev = S.proj.rev; S.proj = JSON.parse(a); S.proj.rev = rev; aplicar(); }

addEventListener('keydown', e => {
  if (!S.proj || S.aba === 'pedido' || /INPUT|TEXTAREA|SELECT/.test(e.target.tagName) || e.target.isContentEditable) return;
  if (e.code === 'Space') { e.preventDefault(); alternar(); }
  else if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') { e.preventDefault(); video.pause(); ir(S.t + (e.key === 'ArrowLeft' ? -1 : 1) * (e.shiftKey ? 1 : 1 / 30)); }
  else if (e.key === 'Delete' || e.key === 'Backspace') apagarSel();
  else if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'z') { e.preventDefault(); desfaz(); }
});

// notas
$('btNota').onclick = () => { video.pause(); $('notaBox').hidden = !$('notaBox').hidden; if (!$('notaBox').hidden) $('notaTxt').focus(); };
const salvarNota = () => { const txt = $('notaTxt').value.trim(); if (txt) mudar(p => p.notas.push({ id: id('n'), t: S.t, texto: txt, feita: false })); $('notaTxt').value = ''; $('notaBox').hidden = true; };
$('notaOk').onclick = salvarNota;
$('notaTxt').addEventListener('keydown', e => { if (e.key === 'Enter') salvarNota(); if (e.key === 'Escape') $('notaBox').hidden = true; });

// importar / exportar
const ehMidia = f => /^(video|image)\//.test(f.type) || /\.(mp4|mov|m4v|mkv|webm|jpe?g|png|webp)$/i.test(f.name);
const numDe = n => { const m = n.match(/\d+/); return m ? +m[0] : Infinity; };
// arquivos escolhidos entram no Pedido, já na ordem em que serão montados (pelo número do nome)
function importar(arquivos) {
  arquivos = [...arquivos].filter(ehMidia);
  if (!arquivos.length) return;
  PD.arquivos = [...PD.arquivos, ...arquivos].sort((a, b) => numDe(a.name) - numDe(b.name) || a.name.localeCompare(b.name, 'pt', { numeric: true }));
  PD.msg = ''; S.aba = 'pedido'; marcarAbas(); desenharPainel();
}
$('btImportar').onclick = () => { S.aba = 'pedido'; marcarAbas(); desenharPainel(); $('arquivo').click(); };
$('arquivo').onchange = e => { importar(e.target.files); e.target.value = ''; };
addEventListener('dragover', e => { e.preventDefault(); document.body.classList.add('arrasta'); });
addEventListener('dragleave', () => document.body.classList.remove('arrasta'));
addEventListener('drop', e => { e.preventDefault(); document.body.classList.remove('arrasta'); importar(e.dataTransfer.files); });

// ---------- sons ----------
function tocarSom(som, volume = 0.7) { try { const a = new Audio(`/sons/${som}.wav`); a.volume = Math.min(1, volume); a.play().catch(() => {}); } catch {} }

// ---------- aba Pedido ----------
const PD = { nome: '', prompt: '', intensidade: 'equilibrada', legendas: true, revisar: false, estilos: [], sons: [], elementos: [], arquivos: [], msg: '' };
try { Object.assign(PD, JSON.parse(localStorage.getItem('pedido') || '{}'), { arquivos: [], msg: '' }); } catch {}
function guardarPD() { try { const { arquivos, msg, ...resto } = PD; localStorage.setItem('pedido', JSON.stringify(resto)); } catch {} }
const CORES_CAT = { 'Texto': '#ff2bd6', 'Elementos': '#39ff14', 'Câmera e transições': '#00e5ff' };

function htmlPedido() {
  const item = (tipo, x, on, corC) => `<button class="pd-item ${on ? 'on' : ''}" style="--c:${corC}" data-pd-${tipo}="${x.id}"><b>${esc(x.nome)}</b><small>${esc(x.desc)}</small></button>`;
  let h = '<div class="pd">';
  h += `<h3>1. Vídeos e imagens <small>numere os nomes: “imagem 1”, “video 1”, “video 2”… eles são montados nessa ordem</small></h3>`;
  h += `<div class="acoes"><button class="bt" data-pd="arquivos">Escolher arquivos</button>${PD.arquivos.length ? '<button class="bt mini perigo" data-pd="limpar-arq">Tirar todos</button>' : ''}</div>`;
  if (PD.arquivos.length) h += `<div class="pd-arq">${PD.arquivos.map((f, i) => `<span><b>${i + 1}</b>${esc(f.name)}</span>`).join('')}</div>`;
  else h += `<p class="ajuda">${S.proj ? `Sem arquivos novos: o pedido vale para o vídeo aberto (<b>${esc(S.proj.titulo || S.nome)}</b>).` : 'Arraste os arquivos para cá, ou clique em Escolher arquivos. Pode ser um vídeo só.'}</p>`;
  h += `<h3>2. O que você quer</h3><div class="form"><label class="larga">Nome do vídeo <input type="text" data-pd-campo="nome" value="${esc(PD.nome)}" placeholder="ex.: Reels lançamento Itapema"></label>
    <label class="larga">Pedido <textarea data-pd-campo="prompt" placeholder="ex.: Vídeo dinâmico para Reels. Cores da marca laranja e preto. Título forte no começo, mostra os 3 passos com números, termina chamando para o link da bio.">${esc(PD.prompt)}</textarea></label>
    <label>Intensidade <select data-pd-campo="intensidade">${[['suave', 'Suave (poucos efeitos)'], ['equilibrada', 'Equilibrada'], ['intensa', 'Bem intensa']].map(([v, r]) => `<option value="${v}" ${PD.intensidade === v ? 'selected' : ''}>${r}</option>`).join('')}</select></label>
    <label>Legendas <button class="chave verde ${PD.legendas ? 'on' : ''}" data-pd-chave="legendas"></button></label>
    <label>Quero revisar o corte antes <button class="chave verde ${PD.revisar ? 'on' : ''}" data-pd-chave="revisar"></button></label></div>`;
  h += `<h3>3. Estilos visuais <small>até ${MAX_ESTILOS} — ${PD.estilos.length} escolhido(s). Passe o mouse para ver a prévia ao lado</small></h3><div class="pd-grade">${ESTILOS.map(x => item('estilo', x, PD.estilos.includes(x.id), '#b026ff')).join('')}</div>`;
  h += `<h3>4. Efeitos sonoros <small>clique para ouvir e escolher</small></h3><div class="pd-grade">${CAT_SONS.map(x => item('som', x, PD.sons.includes(x.id), '#ff7a1a')).join('')}</div>`;
  for (const cat of Object.keys(CORES_CAT)) h += `<h3>5. ${cat}</h3><div class="pd-grade">${ELEMENTOS.filter(x => x.cat === cat).map(x => item('el', x, PD.elementos.includes(x.id), CORES_CAT[cat])).join('')}</div>`;
  const novo = PD.arquivos.length > 0;
  h += `<div class="pd-fim"><button class="bt forte" data-pd="criar">${novo ? `Criar vídeo e fazer pedido (${PD.arquivos.length} arquivo${PD.arquivos.length > 1 ? 's' : ''})` : 'Salvar e fazer pedido'}</button><span class="pd-msg">${PD.msg || (!novo && !S.proj ? 'Escolha os arquivos primeiro.' : '')}</span></div></div>`;
  return h;
}

function cliquePedido(al) {
  const d = sel => al.closest(`[${sel}]`)?.getAttribute(sel);
  let v, mudou = true;
  const alterna = (lista, x, max) => { const i = lista.indexOf(x); if (i >= 0) lista.splice(i, 1); else { if (max && lista.length >= max) lista.shift(); lista.push(x); } };
  if ((v = d('data-pd-estilo'))) { alterna(PD.estilos, v, MAX_ESTILOS); mostrarDemo(ESTILOS.find(x => x.id === v)); }
  else if ((v = d('data-pd-som'))) { alterna(PD.sons, v); tocarSom(v); }
  else if ((v = d('data-pd-el'))) { alterna(PD.elementos, v); const x = ELEMENTOS.find(x => x.id === v); mostrarDemo(x); if (x.som) tocarSom(x.som, 0.5); }
  else if ((v = d('data-pd-chave'))) PD[v] = !PD[v];
  else if ((v = d('data-pd')) === 'arquivos') { $('arquivo').click(); mudou = false; }
  else if (v === 'limpar-arq') PD.arquivos = [];
  else if (v === 'criar') { criarPedido(); mudou = false; }
  else return false;
  if (mudou) { PD.msg = ''; guardarPD(); desenharPainel(); }
  return true;
}
painel.addEventListener('mouseover', e => {
  const b = e.target.closest('.pd-item'); if (!b) return;
  const x = b.dataset.pdEstilo ? ESTILOS.find(x => x.id === b.dataset.pdEstilo) : b.dataset.pdEl ? ELEMENTOS.find(x => x.id === b.dataset.pdEl) : null;
  if (x) mostrarDemo(x);
});

async function criarPedido() {
  const { arquivos, msg, ...pedido } = PD;
  pedido.criado = new Date().toISOString();
  const frase = () => OUVINDO ? 'O Claude já recebeu e está começando — acompanhe na conversa.' : 'O Claude não está escutando agora. Escreva para ele: <b>“faz o pedido”</b>.';
  if (!arquivos.length) {
    if (!S.proj) { PD.msg = 'Escolha os arquivos primeiro (botão “Escolher arquivos” lá em cima).'; return desenharPainel(); }
    mudar(p => { p.pedido = { ...pedido, pendente: true }; if (pedido.nome) p.titulo = pedido.nome; p.status = 'pedido enviado ao Claude'; });
    PD.msg = 'Pedido enviado. ' + frase(); return desenharPainel();
  }
  const box = $('tarefa'); box.hidden = false; box.className = ''; $('tarefaLink').hidden = true; $('tarefaX').hidden = true;
  const lote = (pedido.nome || (arquivos.length > 1 ? 'montagem' : arquivos[0].name.replace(/\.[^.]+$/, ''))) + '-' + Date.now().toString(36).slice(-4);
  try {
    for (let i = 0; i < arquivos.length; i++) {
      $('tarefaTxt').textContent = `Enviando ${i + 1} de ${arquivos.length}: ${arquivos[i].name}…`;
      await api(`/api/enviar?lote=${encodeURIComponent(lote)}&arquivo=${encodeURIComponent(arquivos[i].name)}`, { method: 'POST', body: arquivos[i] });
    }
    const r = await api('/api/novo?lote=' + encodeURIComponent(lote), { method: 'POST', body: JSON.stringify({ pedido }) });
    if (r.erro) throw new Error(r.erro);
    PD.arquivos = []; PD.msg = 'Preparando o vídeo… ' + (OUVINDO ? 'quando terminar, o Claude começa sozinho.' : 'quando terminar, escreva para o Claude: <b>“faz o pedido”</b>.'); desenharPainel();
  } catch (e) { box.className = 'erro'; $('tarefaTxt').textContent = e.message; $('tarefaX').hidden = false; }
}

// prévia ao lado: o mesmo motor do vídeo final tocando o efeito escolhido
let demoPalco = null, demoItem = null, demoIni = 0;
const DEMO_DUR = 3.4;
function mostrarDemo(x) {
  if (!x || x === demoItem) return;
  demoItem = x; demoIni = performance.now();
  demoPalco ||= new Palco($('demoPalco'));
  demoPalco.definir({ largura: 1080, altura: 1920, duracao: DEMO_DUR, cortes: [], legendas: { ativo: false }, css: '',
    overlays: x.demo ? [{ id: 'demo', start: 0.1, end: DEMO_DUR - 0.3, html: x.demo, entrada: x.entrada, saida: x.saida, tema: x.tema }] : [],
    zooms: x.zoom ? [{ start: 0.6, end: DEMO_DUR - 0.6, x: 0.5, y: 0.35, rampa: 0.25, ...x.zoom }] : [] }, []);
  $('dica').textContent = x.nome;
}
function animarDemo() {
  if (!demoItem || !(S.aba === 'pedido' || !S.proj)) return;
  const caixa = $('demo'), k = caixa.clientWidth / 1080; if (!k) return;
  demoPalco.el.style.transform = `scale(${k})`;
  const r = demoPalco.render(((performance.now() - demoIni) / 1000) % DEMO_DUR, { tocando: true });
  caixa.firstElementChild.style.transform = `translate(${r.zoom.dx * k}px,${r.zoom.dy * k}px) scale(${r.zoom.z})`;
}

$('btExportar').onclick = async () => { if (!S.proj) return; clearTimeout(timerSalvar); await gravar(); const r = await api(`/api/p/${S.nome}/exportar`, { method: 'POST' }); if (r.erro) { $('tarefa').hidden = false; $('tarefa').className = 'erro'; $('tarefaTxt').textContent = r.erro; } };
$('projetos').onchange = e => abrirProjeto(e.target.value);

palco = new Palco($('palco'));
await listarProjetos(new URLSearchParams(location.search).get('p') || undefined);
requestAnimationFrame(quadro);
