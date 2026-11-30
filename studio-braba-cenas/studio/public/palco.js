// Palco: desenha gráficos e legendas por cima do vídeo num instante exato.
// O mesmo código roda no preview e na exportação — o que você vê é o que sai.
import { segmentosMantidos, paraSaida, zoomEm, linhasDeLegenda } from './tempo.js';

const easeOut = k => 1 - Math.pow(1 - k, 3);
const volta = k => { const c = 1.9; return 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); };

// Partículas (confete, emojis, moedas, faíscas): posições sorteadas com semente fixa, para o preview e o vídeo final saírem iguais.
const CORES_CONFETE = ['#ff2bd6', '#00e5ff', '#ffd60a', '#39ff14', '#ff7a1a', '#ffffff'];
function semear(raiz) {
  for (const el of raiz.querySelectorAll('.confete, .emojis, .moedas, .faiscas')) {
    if (el.children.length) continue;
    let s = 12345; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
    const tipo = el.classList[0], n = +(el.dataset.n || { confete: 60, emojis: 14, moedas: 18, faiscas: 40 }[tipo]);
    const lista = (el.dataset.emojis || '🔥 😍 👏 💰').split(/\s+/).filter(Boolean);
    for (let i = 0; i < n; i++) {
      const f = document.createElement('i');
      f.style.setProperty('--x', (r() * 100).toFixed(1) + '%');
      f.style.setProperty('--t', (1.8 + r() * 2.2).toFixed(2) + 's');
      f.style.setProperty('--a', (-r() * 4).toFixed(2) + 's');
      f.style.setProperty('--r', Math.round(360 + r() * 720) + 'deg');
      f.style.setProperty('--dx', Math.round((r() - 0.5) * 160) + 'px');
      if (tipo === 'confete') f.style.setProperty('--c', CORES_CONFETE[i % CORES_CONFETE.length]);
      if (tipo === 'emojis') { f.textContent = lista[i % lista.length]; f.style.setProperty('--s', Math.round(60 + r() * 60) + 'px'); }
      if (tipo === 'faiscas') f.style.setProperty('--s', Math.round(5 + r() * 10) + 'px');
      el.appendChild(f);
    }
  }
}
const FONTES = ['Bebas Neue', 'Caveat', 'Orbitron', 'Press Start 2P', 'Playfair Display', 'Bangers', 'Space Mono'];

export class Palco {
  constructor(el, { base = '' } = {}) {
    this.el = el; this.base = base;
    el.classList.add('palco');
    this.css = document.createElement('style');
    document.head.appendChild(this.css);
    this.nos = new Map();
    this.leg = document.createElement('div');
    this.leg.className = 'leg'; this.leg.style.display = 'none';
    this.linhaAtual = null;
  }

  definir(proj, palavras) {
    this.proj = proj;
    this.segs = segmentosMantidos(proj);
    this.el.style.width = proj.largura + 'px';
    this.el.style.height = proj.altura + 'px';
    this.css.textContent = proj.css || '';
    this.el.className = 'palco';
    for (const n of this.nos.values()) n.raiz.remove();
    this.nos.clear();
    this.ovs = (proj.overlays || []).filter(o => o.ativo !== false).map(o => ({ o, o0: paraSaida(this.segs, o.start), o1: paraSaida(this.segs, o.end) })).filter(x => x.o1 - x.o0 > 0.05);
    this.linhas = proj.legendas?.ativo ? linhasDeLegenda(proj, palavras || [], this.segs) : [];
    this.linhaAtual = null;
    this.leg.remove();
    this.el.appendChild(this.leg);
    const c = proj.legendas || {};
    this.leg.className = 'leg e-' + (c.estilo || 'destaque');
    this.leg.style.top = (c.posicao ?? 70) + '%';
    this.leg.style.fontSize = (c.tamanho ?? 76) + 'px';
    this.leg.style.color = c.cor || '#fff';
    this.leg.style.textTransform = c.maiusculas === false ? 'none' : 'uppercase';
  }

  url(s) { return s.replace(/(src|href|poster)=(["'])midia\//g, `$1=$2${this.base}midia/`).replace(/url\((["']?)midia\//g, `url($1${this.base}midia/`); }

  // Pré-carrega imagens e fontes (usado antes de exportar).
  async preparar() {
    const urls = new Set();
    for (const { o } of this.ovs) for (const m of this.url(o.html).matchAll(/<img[^>]+src=["']([^"']+)["']/g)) urls.add(m[1]);
    await Promise.all([...urls].map(u => { const i = new Image(); i.src = u; return i.decode().catch(() => {}); }));
    // carrega as fontes dos temas antes de filmar (sem internet, cai na fonte do sistema)
    await Promise.race([Promise.all(FONTES.map(f => document.fonts.load(`700 40px "${f}"`).catch(() => {}))), new Promise(ok => setTimeout(ok, 4000))]);
    try { await document.fonts.ready; } catch {}
  }

  criar(x) {
    const { o } = x;
    const raiz = document.createElement('div');
    // o tema do gráfico substitui o do projeto (nunca os dois juntos)
    const tema = o.tema || this.proj.tema;
    raiz.className = 'ov' + (tema && tema !== 'limpo' ? ' t-' + tema : ''); raiz.dataset.id = o.id;
    raiz.style.setProperty('--dur', (x.o1 - x.o0).toFixed(3) + 's');
    const pos = document.createElement('div');
    pos.className = 'ov-pos';
    pos.style.transform = `translate(${o.x || 0}px,${o.y || 0}px) scale(${o.escala || 1})`;
    const anim = document.createElement('div');
    anim.className = `ov-anim in-${o.entrada || 'sobe'} out-${o.saida || 'fade'}`;
    anim.innerHTML = this.url(o.html);
    pos.appendChild(anim); raiz.appendChild(pos);
    this.el.insertBefore(raiz, this.leg);
    semear(raiz);
    for (const pai of raiz.querySelectorAll('.cascata, .onda, .grafico')) [...pai.children].forEach((f, i) => f.style.setProperty('--i', i));
    const anims = raiz.getAnimations({ subtree: true });
    for (const a of anims) a.pause();
    const no = { raiz, anims, contas: [...raiz.querySelectorAll('[data-conta]')], videos: [...raiz.querySelectorAll('video')] };
    for (const v of no.videos) { v.muted = true; v.playsInline = true; v.preload = 'auto'; }
    this.nos.set(o.id, no);
    return no;
  }

  // Desenha o instante t (tempo da fonte). Com esperar=true aguarda vídeos de b-roll buscarem o quadro.
  render(t, { tocando = false, esperar = false } = {}) {
    const tOut = paraSaida(this.segs, t);
    let ativo = false, escondeLeg = false, legPos = null;
    const pend = [];
    for (const x of this.ovs) {
      const dentro = tOut >= x.o0 && tOut < x.o1;
      let no = this.nos.get(x.o.id);
      if (!dentro) { if (no) { no.raiz.remove(); this.nos.delete(x.o.id); } continue; }
      if (!no) no = this.criar(x);
      ativo = true;
      const lg = x.o.legenda ?? 'esconder';
      if (lg === 'esconder') escondeLeg = true; else if (typeof lg === 'number') legPos = lg;
      const local = tOut - x.o0;
      for (const a of no.anims) a.currentTime = local * 1000;
      for (const c of no.contas) {
        const ate = parseFloat(c.dataset.conta), de = parseFloat(c.dataset.de || '0');
        const d0 = parseFloat(c.dataset.atraso || '0.2'), dur = parseFloat(c.dataset.dur || '1.2');
        const k = easeOut(Math.max(0, Math.min(1, (local - d0) / dur)));
        const casas = parseInt(c.dataset.casas || '0', 10);
        c.textContent = (c.dataset.pre || '') + (de + (ate - de) * k).toLocaleString('pt-BR', { minimumFractionDigits: casas, maximumFractionDigits: casas }) + (c.dataset.pos || '');
      }
      for (const v of no.videos) {
        const alvo = local + parseFloat(v.dataset.inicio || '0');
        if (esperar) {
          pend.push(new Promise(ok => {
            const fim = () => { v.removeEventListener('seeked', fim); ok(); };
            const vai = () => { if (Math.abs(v.currentTime - alvo) < 0.001) return ok(); v.addEventListener('seeked', fim); v.currentTime = alvo; setTimeout(fim, 1500); };
            if (v.readyState >= 1) vai(); else { v.addEventListener('loadedmetadata', vai, { once: true }); setTimeout(ok, 3000); }
          }));
        } else if (tocando) {
          if (v.paused) v.play().catch(() => {});
          if (Math.abs(v.currentTime - alvo) > 0.35) v.currentTime = alvo;
        } else { if (!v.paused) v.pause(); if (Math.abs(v.currentTime - alvo) > 0.04) v.currentTime = alvo; }
      }
    }
    // legenda
    let linha = null;
    if (this.linhas.length && !escondeLeg) for (const l of this.linhas) { if (tOut >= l.o0 && tOut < l.o1) { linha = l; break; } if (l.o0 > tOut) break; }
    if (linha !== this.linhaAtual) {
      this.linhaAtual = linha;
      this.leg.style.display = linha ? '' : 'none';
      if (linha) {
        this.leg.innerHTML = '<span class="leg-l"></span>';
        const l = this.leg.firstChild;
        linha.spans = linha.ps.map(p => { const s = document.createElement('span'); s.className = 'w'; s.textContent = p.w; l.appendChild(s); return s; });
      }
    }
    if (linha) {
      ativo = true;
      this.leg.style.top = (legPos ?? this.proj.legendas.posicao ?? 70) + '%';
      const c = this.proj.legendas, est = c.estilo || 'destaque';
      const k = Math.min(1, (tOut - linha.o0) / 0.14);
      this.leg.firstChild.style.transform = `scale(${(0.86 + 0.14 * volta(k)).toFixed(4)})`;
      linha.ps.forEach((p, i) => {
        const s = linha.spans[i];
        const prox = linha.ps[i + 1];
        const on = t >= p.s && (prox ? t < prox.s : true);
        const dito = t >= p.s;
        s.classList.toggle('on', on);
        if (est === 'palavra') { s.style.display = on || (i === 0 && !dito) ? 'inline-block' : 'none'; s.style.color = c.destaque; }
        else if (est === 'caixa') { s.style.background = on ? c.destaque : 'transparent'; s.style.color = on ? '#111' : ''; }
        else if (est === 'destaque') s.style.color = on ? c.destaque : '';
        else if (est === 'karaoke') s.style.color = dito ? c.destaque : '';
        const pulso = on && est !== 'simples' && est !== 'limpa' ? Math.max(0, 1 - (t - p.s) / 0.16) : 0;
        s.style.transform = `scale(${(1 + (est === 'palavra' ? 0.22 : 0.12) * (on ? 1 - pulso * 0.6 : 0)).toFixed(4)})`;
      });
    }
    const zoom = zoomEm(this.proj, this.segs, t);
    return esperar ? Promise.all(pend).then(() => ({ ativo, zoom })) : { ativo, zoom };
  }
}
