// Funções puras de tempo — usadas no navegador (preview) e no Node (exportação).
// Tudo no projeto é guardado em "tempo da fonte" (segundos do vídeo original).
// "Tempo de saída" é o tempo depois dos cortes.
export const FPS = 30;

export function segmentosMantidos(proj) {
  const dur = proj.duracao;
  const cortes = (proj.cortes || [])
    .filter(c => c.ativo !== false && c.end > c.start)
    .map(c => [Math.max(0, c.start), Math.min(dur, c.end)])
    .sort((a, b) => a[0] - b[0]);
  const segs = [];
  let pos = 0;
  for (const [s, e] of cortes) {
    if (s > pos) segs.push([pos, s]);
    pos = Math.max(pos, e);
  }
  if (pos < dur) segs.push([pos, dur]);
  // alinha na grade de quadros para vídeo e áudio ficarem exatos
  const out = [];
  for (const [s, e] of segs) {
    const fa = Math.round(s * FPS), fb = Math.round(e * FPS);
    if (fb - fa >= 2) out.push({ start: fa / FPS, end: fb / FPS, fa, fb });
  }
  let acc = 0;
  for (const g of out) { g.out = acc; acc += g.end - g.start; }
  return out;
}

export function duracaoSaida(segs) {
  return segs.length ? segs[segs.length - 1].out + (segs[segs.length - 1].end - segs[segs.length - 1].start) : 0;
}

// fonte -> saída (se cair num corte, gruda no próximo trecho mantido)
export function paraSaida(segs, t) {
  for (const g of segs) {
    if (t < g.start) return g.out;
    if (t <= g.end) return g.out + (t - g.start);
  }
  return duracaoSaida(segs);
}

// saída -> fonte
export function paraFonte(segs, tOut) {
  for (const g of segs) {
    const d = g.end - g.start;
    if (tOut < g.out + d) return g.start + Math.max(0, tOut - g.out);
  }
  return segs.length ? segs[segs.length - 1].end : 0;
}

export function dentroDeCorte(segs, t) {
  for (const g of segs) if (t >= g.start && t < g.end) return false;
  return true;
}

// Zoom no tempo de saída. Retorna {z, cx, cy}.
export function zoomEm(proj, segs, tSrc) {
  let z = 1, cx = 0.5, cy = 0.5;
  const t = paraSaida(segs, tSrc);
  for (const zm of proj.zooms || []) {
    const a = paraSaida(segs, zm.start), b = paraSaida(segs, zm.end);
    if (t < a || t >= b) continue;
    const r = zm.rampa ?? 0.25;
    let f = 1;
    if (r > 0) f = Math.min(1, (t - a) / r) * Math.min(1, (b - t) / r);
    f = Math.max(0, Math.min(1, f));
    z += ((zm.escala ?? 1.15) - 1) * f;
    cx = zm.x ?? 0.5; cy = zm.y ?? 0.4;
  }
  return { z, cx, cy };
}

// Quebra as palavras em linhas de legenda (tempo da fonte).
export function linhasDeLegenda(proj, palavras, segs) {
  const cfg = proj.legendas || {};
  const maxP = cfg.maxPalavras ?? 3, maxC = cfg.maxLetras ?? 18;
  const linhas = [];
  let atual = null;
  const fecha = () => { if (atual && atual.ps.length) linhas.push(atual); atual = null; };
  let anterior = null;
  for (const p of palavras) {
    if (p.oculta) continue;
    const meio = (p.t[0] + p.t[1]) / 2;
    if (dentroDeCorte(segs, meio)) { fecha(); anterior = null; continue; }
    const texto = String(p.w).trim().replace(/^[.,;:…\-–—]+|[.,;:…]+$/g, '');
    if (!texto) continue;
    if (atual) {
      const letras = atual.ps.reduce((n, x) => n + x.w.length + 1, 0) + texto.length;
      const pausa = anterior ? p.t[0] - anterior.t[1] : 0;
      const salto = anterior ? Math.abs((paraSaida(segs, p.t[0]) - paraSaida(segs, anterior.t[1])) - pausa) > 0.02 : false;
      if (atual.ps.length >= maxP || letras > maxC || pausa > 0.5 || salto || /[.!?…]$/.test(anterior.w.trim())) fecha();
    }
    if (!atual) atual = { ps: [] };
    atual.ps.push({ w: texto, s: p.t[0], e: p.t[1] });
    anterior = p;
  }
  fecha();
  for (let i = 0; i < linhas.length; i++) {
    const l = linhas[i];
    l.start = l.ps[0].s; l.end = l.ps[l.ps.length - 1].e;
    l.o0 = paraSaida(segs, l.start); l.o1 = paraSaida(segs, l.end);
  }
  for (let i = 0; i < linhas.length; i++) {
    const l = linhas[i], n = linhas[i + 1];
    // segura a linha na tela até a próxima se a pausa for curta
    if (n && n.o0 - l.o1 < 0.35) l.o1 = n.o0; else l.o1 += 0.15;
  }
  return linhas;
}

export function fmt(t, casas = 2) {
  if (!isFinite(t)) t = 0;
  const m = Math.floor(t / 60), s = t - m * 60;
  return `${m}:${s.toFixed(casas).padStart(casas ? casas + 3 : 2, '0')}`;
}
