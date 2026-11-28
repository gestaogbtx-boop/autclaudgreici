"use strict";
/* ============ utilidades ============ */
const $ = (id) => document.getElementById(id);
const W = 720, H = 1280, FPS = 30, OUTRO_DUR = 5;
const COL = { black: "#0a0a0a", red: "#e51318", blue: "#3250dc", blue2: "#6987f0", cream: "#e8e2d6", card: "#0e111c", white: "#ffffff" };
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const ep = (t, a, b) => cl((t - a) / (b - a));
const eo = (k) => 1 - Math.pow(1 - cl(k), 3);
const bk = (k) => { k = cl(k); if (k <= 0) return 0; const c = 1.70158; return 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); };
const pulse = (t, f) => 0.5 + 0.5 * Math.sin(t * f * 2 * Math.PI);
function rng(seed) { let s = (seed >>> 0) || 1; return () => { s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; }; }
const store = { get(k, d) { try { const v = localStorage.getItem("sigilo:" + k); return v == null ? d : v; } catch (e) { return d; } }, set(k, v) { try { localStorage.setItem("sigilo:" + k, v); } catch (e) { /* sem armazenamento */ } } };
function toast(msg) { const t = $("toast"); t.textContent = msg; t.hidden = false; clearTimeout(toast._t); toast._t = setTimeout(() => (t.hidden = true), 3200); }
function fmt(t) { t = Math.max(0, t); return Math.floor(t / 60) + ":" + String(Math.floor(t % 60)).padStart(2, "0"); }
function rr(ctx, x, y, w, h, r) { r = Math.min(r, w / 2, h / 2); ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath(); }
const CAPFONT = (s) => `900 ${s}px Inter, "Arial Black", system-ui, sans-serif`;
const MONO = (s) => `700 ${s}px "JetBrains Mono", ui-monospace, Menlo, monospace`;

/* ============ roteiro ============ */
const EXAMPLE = `Esse é o novo jeito | de um _hacker_ invadir

Começa com um | *app* feito na pressa

Publicado em | *minutos* com IA

E *sem proteção*... | _qualquer um_ entra

Ou numa _entrevista_ | de emprego *falsa*

O recrutador pede | que você *instale* algo

Esse programa é o | _vírus_

Você copia um código | e cola no projeto

Vê seus *arquivos*, | *senhas* e *clientes*

Tudo isso em | _poucos minutos_

A empresa leva | *semanas* pra perceber

Como se proteger? | *Três regras*

Um: verificação | em _duas etapas_

Dois: *nunca instale* | nada de desconhecidos

Três: *revise* todo | código antes de colar

*Operação Sigilo* | segue e fique _à frente_`;

function syl(text) {
  let n = 0;
  for (let tok of text.toLowerCase().replace(/[*_|~]/g, " ").split(/\s+/)) {
    tok = tok.replace(/[.,:;!?…]+$/g, ""); if (!tok) continue;
    if (/^\d+$/.test(tok)) { n += tok.length > 2 ? 4 : 2; continue; }
    n += Math.max(1, (tok.match(/[aeiouáéíóúâêôãõà]+/g) || []).length);
  }
  return Math.max(1, n);
}
function tokenize(t) {
  const out = []; let cur = null;
  for (const tok of t.trim().split(/\s+/)) {
    if (!tok) continue;
    if (tok === "|") { out.push({ br: true }); continue; }
    if (tok[0] === "*") cur = "star"; else if (tok[0] === "_") cur = "under";
    const hl = cur, clean = tok.replace(/[*_]/g, "");
    out.push({ w: clean, hl });
    if (/[*_]$/.test(tok.replace(/[.,:;!?…]+$/g, ""))) cur = null;
  }
  return out;
}
const plain = (t) => t.replace(/[*_~]/g, "").replace(/\s*\|\s*/g, " ").replace(/\s+/g, " ").trim();

const STY = ["redbold", "noir", "split", "datarain", "radar", "blueprint"];
const TRN = ["glitch", "zoom", "flash", "punch"], CAM = ["push", "pan", "pull", "rot"], TPS = ["top", "bottom", "top", "bottom", "top", "top", "bottom"], TAN = ["slam", "pop", "slide", "drop"];
const ELS = ["alvo", "logo", "relogio"];
const state = { scenes: [], audioBuf: null, audioName: "", an: null, media: [], total: 0, mainDur: 0, outroOn: true, outroSrc: null, sync: false };

function parseScript(src) {
  const scenes = []; let cur = null, para = false;
  const flush = () => { if (cur && cur.chunks.length) scenes.push(cur); cur = null; };
  for (const raw of src.split(/\r?\n/)) {
    const line = raw.trim();
    if (!line) { flush(); continue; }
    if (line.startsWith("//")) continue;
    if (/^-{3,}$/.test(line)) { flush(); para = true; continue; }
    if (!cur) { cur = { chunks: [], paraBreak: para, el: "auto", etext: "", media: -1 }; para = false; }
    const pause = line.startsWith("~"); const text = line.replace(/^~/, "").trim();
    cur.chunks.push({ text, pause, tokens: tokenize(text), sy: syl(text) });
  }
  flush();
  return scenes;
}
function styleScenes(scenes, preset, keep) {
  scenes.forEach((s, i) => {
    if (keep && s.style) return;
    s.style = preset === "noir" ? "noir" : preset === "mix2" ? (i % 2 ? "redbold" : "noir") : STY[(i * 5) % 6];
    s.trans = TRN[(i * 3 + 1) % 4]; s.cam = CAM[i % 4]; s.tpos = TPS[i % TPS.length]; s.tanim = TAN[(i * 3) % 4];
  });
}
function manualTimes(scenes) {
  let t = 0;
  for (const s of scenes) {
    const sy = s.chunks.reduce((a, c) => a + c.sy, 0); const d = cl(sy * 0.19 + 0.8, 2.4, 9);
    s.start = t; s.end = t + d; t += d; layoutChunks(s, null);
  }
}

/* ============ áudio: análise e sincronia ============ */
function analyzeAudio(buf) {
  const ch = buf.getChannelData(0), sr = buf.sampleRate, n = Math.floor(sr / 100), frames = Math.floor(ch.length / n);
  let db = new Float32Array(frames);
  for (let i = 0; i < frames; i++) { let s = 0; for (let j = 0; j < n; j++) { const v = ch[i * n + j]; s += v * v; } db[i] = 20 * Math.log10(Math.sqrt(s / n) + 1e-5); }
  const sm = new Float32Array(frames); for (let i = 0; i < frames; i++) sm[i] = ((db[i - 1] ?? db[i]) + db[i] + (db[i + 1] ?? db[i])) / 3;
  const sorted = Array.from(sm).sort((a, b) => a - b); const speech = sorted[Math.floor(frames * 0.9)];
  const thr = speech - 18;   // calibrado com narrações reais: pausas de frase ficam bem abaixo da fala
  const sil = []; let st = -1;
  for (let i = 0; i <= frames; i++) { const low = i < frames && sm[i] < thr; if (low && st < 0) st = i; if (!low && st >= 0) { const d = (i - st) / 100; if (d >= 0.2) sil.push({ s: st / 100, e: i / 100, d }); st = -1; } }
  const valleys = [];
  for (let i = 15; i < frames - 15; i++) {
    let mn = Infinity, mx = -Infinity; for (let j = i - 6; j <= i + 6; j++) mn = Math.min(mn, sm[j]); for (let j = i - 15; j <= i + 15; j++) mx = Math.max(mx, sm[j]);
    if (sm[i] === mn && mx - sm[i] > 7) valleys.push(i / 100);
  }
  return { dur: ch.length / sr, sil, valleys, thr, db: sm };
}
function speechSegs(an, a, b) {
  const segs = []; let prev = 0;
  for (const s of an.sil) { segs.push([prev, s.s]); prev = s.e; } segs.push([prev, an.dur]);
  return segs.map(([x, y]) => [Math.max(x, a), Math.min(y, b)]).filter(([x, y]) => y - x > 0.08);
}
function layoutChunks(sc, an) {
  const chs = sc.chunks, tot = chs.reduce((a, c) => a + c.sy, 0);
  if (!an) { let acc = 0; chs.forEach((c, i) => { c.ws = sc.start + 0.25 + (sc.end - sc.start - 0.5) * acc / tot; c.cstart = i ? c.ws - 0.06 : sc.start; acc += c.sy; }); chs.forEach((c, i) => { const e = i + 1 < chs.length ? chs[i + 1].ws : sc.end - 0.25; c.wd = Math.max(0.3, e - c.ws - 0.05); }); return; }
  let segs = speechSegs(an, sc.start, sc.end); if (!segs.length) segs = [[sc.start, sc.end]];
  const T = segs.reduce((a, [x, y]) => a + y - x, 0), on = segs[0][0], off = segs[segs.length - 1][1];
  const at = (x) => { for (const [a, b] of segs) { if (x <= b - a) return a + x; x -= b - a; } return off; };
  let acc = 0; const ws = [];
  chs.forEach((c, i) => {
    if (i === 0) ws.push(on);
    else {
      const p = at(acc / tot * T), prevT = ws[ws.length - 1] + 0.35; let cand = [];
      if (c.pause) cand = an.sil.filter((s) => s.d >= 0.25 && Math.abs(s.e - p) < 1.7 && s.e > prevT && s.e < off - 0.2).map((s) => [Math.abs(s.e - p), s.e]);
      else cand = an.valleys.concat(an.sil.map((s) => s.e)).filter((v) => Math.abs(v - p) < 0.45 && v > prevT && v < off - 0.2).map((v) => [Math.abs(v - p), v]);
      ws.push(cand.length ? cand.sort((a, b) => a[0] - b[0])[0][1] : Math.max(p, prevT));
    }
    acc += c.sy;
  });
  chs.forEach((c, i) => { c.ws = ws[i]; c.cstart = i ? ws[i] - 0.06 : sc.start; const e = i + 1 < chs.length ? ws[i + 1] : off; c.wd = Math.max(0.3, e - ws[i] - 0.05); });
}
function syncToAudio() {
  const an = state.an, sc = state.scenes, n = sc.length; if (!an || !n) return false;
  const sil = an.sil.filter((s) => s.d >= 0.25 && s.s > 0.3 && s.e < an.dur - 0.1);
  const sy = sc.map((s) => s.chunks.reduce((a, c) => a + c.sy, 0)), totalSy = sy.reduce((a, b) => a + b, 0);
  const segs = speechSegs(an, 0, an.dur), T = segs.reduce((a, [x, y]) => a + y - x, 0);
  const abs = (x) => { for (const [a, b] of segs) { if (x <= b - a) return a + x; x -= b - a; } return an.dur; };
  let acc = 0; const pred = []; for (let i = 0; i < n - 1; i++) { acc += sy[i]; pred.push(abs(acc / totalSy * T)); }
  let cuts = [];
  if (n > 1 && sil.length >= n - 1) {
    const m = sil.length, INF = 1e12, dp = Array.from({ length: n }, () => new Float64Array(m + 1).fill(INF)), bp = Array.from({ length: n }, () => new Int32Array(m + 1));
    dp[0][0] = 0;
    for (let i = 1; i < n; i++) {
      const last = sc[i - 1].chunks[sc[i - 1].chunks.length - 1].text, bonus = /[.?!…:]["”)]*$/.test(plain(last)) ? 7 : 3;
      for (let j = i; j <= m; j++) {
        let best = INF, arg = 0; for (let k = i - 1; k < j; k++) if (dp[i - 1][k] < best) { best = dp[i - 1][k]; arg = k; }
        const mid = (sil[j - 1].s + sil[j - 1].e) / 2; dp[i][j] = best + Math.pow(Math.abs(pred[i - 1] - mid), 1.5) - bonus * sil[j - 1].d; bp[i][j] = arg;
      }
    }
    let j = 0, bestV = Infinity; for (let k = n - 1; k <= m; k++) if (dp[n - 1][k] < bestV) { bestV = dp[n - 1][k]; j = k; }
    for (let i = n - 1; i >= 1; i--) { cuts.push((sil[j - 1].s + sil[j - 1].e) / 2); j = bp[i][j]; } cuts.reverse();
  } else cuts = pred;
  const b = [0, ...cuts, an.dur]; sc.forEach((s, i) => { s.start = b[i]; s.end = b[i + 1]; layoutChunks(s, an); });
  state.sync = true; return true;
}

/* ============ preparo ============ */
let AC = null;
function rebuild(keepStyles) {
  const old = state.scenes; const src = $("script").value; store.set("script", src);
  const fresh = parseScript(src);
  fresh.forEach((s, i) => { const o = old[i]; if (o && keepStyles) { s.style = o.style; s.trans = o.trans; s.cam = o.cam; s.tpos = o.tpos; s.tanim = o.tanim; s.el = o.el; s.etext = o.etext; s.media = o.media; } });
  state.scenes = fresh; styleScenes(fresh, $("preset").value, true);
  if (state.an) { state.sync = false; if (fresh.length) syncToAudio(); } else manualTimes(fresh);
  finishTimes(); renderTable(); updateOutputs();
  $("script-status").textContent = fresh.length ? fresh.length + " cenas · " + fresh.reduce((a, s) => a + s.chunks.length, 0) + " trechos" : "";
}
function finishTimes() {
  const sc = state.scenes; state.mainDur = sc.length ? sc[sc.length - 1].end : 0;
  state.total = state.mainDur + (state.outroOn ? OUTRO_DUR : 0); $("time").textContent = fmt(0) + " / " + fmt(state.total);
  $("sync-status").textContent = state.an ? (state.sync ? "Sincronizado com o áudio" : "Áudio carregado") : sc.length ? "Tempos manuais (sem áudio)" : "";
  $("sync-status").className = "status " + (state.sync ? "ok" : "");
}
const STY_LABEL = { redbold: "Vermelho forte", noir: "Noir", split: "Diagonal", datarain: "Chuva de código", radar: "Radar", blueprint: "Planta azul" };
const EL_LABEL = { auto: "Automático", alvo: "Mira", logo: "Logo", relogio: "Relógio", carimbo: "Carimbo", numero: "Número grande", midia: "Mídia" };
function opt(v, label, sel) { return `<option value="${v}"${sel ? " selected" : ""}>${label}</option>`; }
function renderTable() {
  const tb = $("scene-rows"); if (!state.scenes.length) { tb.innerHTML = '<tr><td colspan="8" class="hint">Escreva o roteiro no passo 1.</td></tr>'; return; }
  tb.innerHTML = "";
  state.scenes.forEach((s, i) => {
    const tr = document.createElement("tr");
    const first = plain(s.chunks[0].text);
    tr.innerHTML = `<td class="t">${i + 1}</td><td><span class="first" title=""></span></td>
      <td><input type="number" step="0.1" min="0" value="${s.start.toFixed(2)}" data-i="${i}" data-f="start" aria-label="Início da cena ${i + 1}" style="width:84px"></td>
      <td class="t">${(s.end - s.start).toFixed(1)}s</td>
      <td><select data-i="${i}" data-f="style" aria-label="Fundo da cena ${i + 1}">${STY.map((v) => opt(v, STY_LABEL[v], s.style === v)).join("")}</select></td>
      <td><select data-i="${i}" data-f="el" aria-label="Elemento da cena ${i + 1}">${Object.keys(EL_LABEL).map((v) => opt(v, EL_LABEL[v], s.el === v)).join("")}</select></td>
      <td><input type="text" value="" data-i="${i}" data-f="etext" placeholder="ex.: 30 MIL | CADASTROS" aria-label="Texto do elemento ${i + 1}" style="min-width:150px"></td>
      <td><select data-i="${i}" data-f="media" aria-label="Mídia da cena ${i + 1}">${opt(-1, "Nenhuma", s.media < 0)}${state.media.map((m, k) => opt(k, (k + 1) + " · " + m.name.slice(0, 18), s.media === k)).join("")}</select></td>`;
    tr.querySelector(".first").textContent = first; tr.querySelector(".first").title = first;
    tr.querySelector('input[data-f="etext"]').value = s.etext;
    tb.appendChild(tr);
  });
}
$("scene-rows").addEventListener("change", (e) => {
  const el = e.target, i = +el.dataset.i, f = el.dataset.f; if (!(i >= 0)) return; const s = state.scenes[i];
  if (f === "start") {
    let v = parseFloat(el.value); if (isNaN(v)) return; const lo = i ? state.scenes[i - 1].start + 0.8 : 0, hi = i + 1 < state.scenes.length ? state.scenes[i + 1].start - 0.8 : s.end;
    if (i === 0) v = 0; v = cl(v, lo, hi); s.start = v; if (i) { state.scenes[i - 1].end = v; layoutChunks(state.scenes[i - 1], state.an); } layoutChunks(s, state.an); state.sync = !!state.an; finishTimes(); renderTable();
  } else if (f === "media") { s.media = +el.value; if (s.media >= 0 && s.el === "auto") { s.el = "midia"; renderTable(); } }
  else s[f] = el.value;
});
$("scene-rows").addEventListener("input", (e) => { if (e.target.dataset.f === "etext") state.scenes[+e.target.dataset.i].etext = e.target.value; });

/* ============ textos prontos (ElevenLabs, legendas, capítulos) ============ */
function elText() {
  const sc = state.scenes; if (!sc.length) return "Escreva o roteiro no passo 1 para ver o texto aqui.";
  const paras = []; let cur = [];
  sc.forEach((s, i) => { if (s.paraBreak && cur.length) { paras.push(cur); cur = []; } let txt = s.chunks.map((c) => plain(c.text)).join(" "); cur.push(txt); });
  if (cur.length) paras.push(cur);
  const out = paras.map((p, i) => {
    const body = p.map((t, k) => { const end = /[.?!…]$/.test(t) ? t : t + "."; return k < p.length - 1 ? end + " [pause]" : end; }).join(" ");
    return (i === paras.length - 1 && paras.length > 1 && $("el-conf").checked ? "[confident] " : "[serious] ") + body;
  });
  return out.join("\n\n");
}
function chapters() {
  const sc = state.scenes; if (!sc.length) return [];
  const ch = []; sc.forEach((s) => { if (!ch.length || s.start - ch[ch.length - 1].start >= 10) ch.push({ start: s.start, label: plain(s.chunks[0].text) }); });
  if (ch.length > 1 && state.mainDur - ch[ch.length - 1].start < 10) ch.pop();
  return ch;
}
function updateOutputs() {
  $("el-text").textContent = elText();
  const title = $("tx-title").value.trim(), sum = $("tx-sum").value.trim(), handle = $("tx-handle").value.trim(), tags = $("tx-tags").value.trim();
  $("out-short").textContent = `${title}\n\n${sum}\n\n📁 Esse é só um dos muitos arquivos que abrimos por aqui. Segue ${handle} e vem ver os mistérios, as operações secretas e os casos reais que tentaram esconder.\n\n${tags}`;
  const caps = chapters().map((c) => fmt(c.start) + " " + c.label.replace(/^./, (x) => x.toUpperCase())).join("\n");
  $("out-yt").textContent = `${title}\n\n${sum}\n\n` + (caps ? `⏱️ CAPÍTULOS\n${caps}\n\n` : "") + `📁 Esse é só um dos muitos arquivos que abrimos por aqui. Se você gosta desse tipo de conteúdo, se inscreva no canal Operação Sigilo e ative o sininho para ver os mistérios, as operações secretas e os casos reais que tentaram esconder.\n\n📲 Instagram e TikTok: ${handle}\n\n${tags}`;
  ["tx-title", "tx-sum", "tx-handle", "tx-tags", "cv-big", "cv-pill", "cv-top", "cv-stamp"].forEach((id) => store.set(id, $(id).value));
}
function copyText(text) {
  const done = () => toast("Copiado");
  const fallback = () => { const ta = document.createElement("textarea"); ta.value = text; ta.style.position = "fixed"; ta.style.opacity = "0"; document.body.appendChild(ta); ta.select(); try { document.execCommand("copy"); done(); } catch (e) { toast("Selecione o texto e copie"); } ta.remove(); };
  if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, fallback); else fallback();
}

/* ============ camadas estáticas de fundo ============ */
function mk(w, h) { const c = document.createElement("canvas"); c.width = w; c.height = h; return c; }
const BGS = {}; let grainPat = null, vig = null;
function initLayers() {
  let c = mk(W, H), x = c.getContext("2d"); x.fillStyle = COL.black; x.fillRect(0, 0, W, H);
  let g = x.createRadialGradient(360, 560, 20, 360, 560, 620); g.addColorStop(0, "rgba(34,40,64,.9)"); g.addColorStop(1, "rgba(10,10,10,0)"); x.fillStyle = g; x.fillRect(0, 0, W, H);
  g = x.createRadialGradient(360, 1330, 20, 360, 1330, 700); g.addColorStop(0, "rgba(170,14,24,.9)"); g.addColorStop(1, "rgba(10,10,10,0)"); x.fillStyle = g; x.fillRect(0, 0, W, H); BGS.noir = c;
  c = mk(W, H); x = c.getContext("2d"); g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, "#da141e"); g.addColorStop(1, "#920812"); x.fillStyle = g; x.fillRect(0, 0, W, H);
  x.fillStyle = "rgba(0,0,0,.28)"; for (let gx = 0; gx < 14; gx++) for (let gy = 0; gy < 20; gy++) { const r = Math.max(0, 9 - (gx + gy) * 0.3); if (r > 1) { x.beginPath(); x.arc(W - 30 - gx * 26, H - 30 - gy * 26, r, 0, 7); x.fill(); } } BGS.redbold = c;
  c = mk(W, H); x = c.getContext("2d"); g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, "#1a46d2"); g.addColorStop(1, "#081e7d"); x.fillStyle = g; x.fillRect(0, 0, W, H);
  for (let k = 0; k < W; k += 40) { x.strokeStyle = k % 200 ? "rgba(255,255,255,.13)" : "rgba(255,255,255,.3)"; x.beginPath(); x.moveTo(k, 0); x.lineTo(k, H); x.stroke(); }
  for (let k = 0; k < H; k += 40) { x.strokeStyle = k % 200 ? "rgba(255,255,255,.13)" : "rgba(255,255,255,.3)"; x.beginPath(); x.moveTo(0, k); x.lineTo(W, k); x.stroke(); } BGS.blueprint = c;
  c = mk(W, H); x = c.getContext("2d"); x.fillStyle = COL.black; x.fillRect(0, 0, W, H); x.fillStyle = COL.red; x.beginPath(); x.moveTo(0, H * 0.64); x.lineTo(W, H * 0.34); x.lineTo(W, H); x.lineTo(0, H); x.fill();
  x.strokeStyle = COL.cream; x.lineWidth = 5; x.beginPath(); x.moveTo(0, H * 0.64); x.lineTo(W, H * 0.34); x.stroke(); BGS.split = c;
  c = mk(W, H); x = c.getContext("2d"); x.fillStyle = "#07090f"; x.fillRect(0, 0, W, H); x.strokeStyle = "rgba(50,80,220,.35)"; x.lineWidth = 2;
  for (let r = 120; r < 900; r += 130) { x.beginPath(); x.arc(W / 2, 760, r, 0, 7); x.stroke(); } x.beginPath(); x.moveTo(W / 2, 0); x.lineTo(W / 2, H); x.moveTo(0, 760); x.lineTo(W, 760); x.stroke(); BGS.radar = c;
  const gc = mk(128, 128), gx2 = gc.getContext("2d"), im = gx2.createImageData(128, 128), r = rng(7);
  for (let i = 0; i < im.data.length; i += 4) { const v = r() > 0.86 ? 255 : 0; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = v ? 34 : 0; } gx2.putImageData(im, 0, 0); grainPat = gc.getContext("2d").createPattern(gc, "repeat");
  vig = mk(W, H); const vx = vig.getContext("2d"); const vg = vx.createRadialGradient(W / 2, H / 2, H * 0.35, W / 2, H / 2, H * 0.75); vg.addColorStop(0, "rgba(0,0,8,0)"); vg.addColorStop(1, "rgba(0,0,8,.55)"); vx.fillStyle = vg; vx.fillRect(0, 0, W, H);
}
const RAIN = Array.from({ length: 26 }, (_, i) => { const r = rng(i * 13 + 5); return [r() * W, r(), 60 + r() * 110]; });
function drawBg(x, style, t) {
  if (style === "datarain") {
    x.fillStyle = "#050814"; x.fillRect(0, 0, W, H); x.font = MONO(18); const r = rng(Math.floor(t * 3) + 1);
    RAIN.forEach(([cx, off, sp]) => { const y0 = ((off * H + t * sp) % (H + 300)) - 300; for (let j = 0; j < 16; j++) { x.fillStyle = j < 15 ? `rgba(105,135,240,${0.62 * j / 16})` : "rgba(255,255,255,.7)"; x.fillText(r() > 0.5 ? "1" : "0", cx, y0 + j * 22); } });
  } else x.drawImage(BGS[style], 0, 0);
  if (style === "redbold") { x.fillStyle = "rgba(0,0,0,.15)"; const off = (t * 40) % 80; for (let k = -H; k < W; k += 80) { x.beginPath(); x.moveTo(k + off, 0); x.lineTo(k + off + 28, 0); x.lineTo(k + off + 28 + H, H); x.lineTo(k + off + H, H); x.fill(); } }
  if (style === "blueprint") { x.fillStyle = "rgba(255,255,255,.18)"; x.fillRect(0, ((t * 160) % (H + 200)) - 100, W, 6); }
  if (style === "radar") { const a0 = (t * 1.2) % (Math.PI * 2); for (let i = 0; i < 24; i++) { x.beginPath(); x.moveTo(W / 2, 760); x.arc(W / 2, 760, 900, a0 - (i + 1) * 0.042, a0 - i * 0.042); x.closePath(); x.fillStyle = `rgba(50,80,220,${Math.max(0, 0.36 - i * 0.014)})`; x.fill(); } }
  x.save(); x.translate((Math.random() * 128) | 0, (Math.random() * 128) | 0); x.fillStyle = grainPat; x.fillRect(-128, -128, W + 256, H + 256); x.restore();
}

/* ============ elementos animados (palco 560x560 centrado) ============ */
function logoMark(x, cx, cy, r) { x.fillStyle = COL.card; x.strokeStyle = COL.red; x.lineWidth = r * 0.14; x.beginPath(); x.arc(cx, cy, r, 0, 7); x.fill(); x.stroke(); x.fillStyle = "#fff"; x.beginPath(); x.arc(cx, cy - r * 0.28, r * 0.22, 0, 7); x.fill(); x.beginPath(); x.moveTo(cx - r * 0.3, cy + r * 0.6); x.lineTo(cx - r * 0.14, cy - r * 0.02); x.lineTo(cx + r * 0.14, cy - r * 0.02); x.lineTo(cx + r * 0.3, cy + r * 0.6); x.fill(); }
function centerText(x, text, cx, cy, size, color, font) { x.font = font || CAPFONT(size); x.fillStyle = color; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(text, cx, cy); }
function stamp(x, text, cx, cy, k, rot, w, h) {
  if (k <= 0) return; const s = 1 + (1 - k) * 0.5; x.save(); x.translate(cx, cy); x.rotate(rot); x.scale(s, s); x.globalAlpha = Math.min(1, k * 2);
  x.fillStyle = "rgba(229,19,24,.95)"; x.strokeStyle = "#fff"; x.lineWidth = 6; rr(x, -w / 2, -h / 2, w, h, 12); x.fill(); x.stroke();
  let size = 56; x.font = CAPFONT(size); while (x.measureText(text).width > w - 40 && size > 20) { size -= 2; x.font = CAPFONT(size); } centerText(x, text, 0, 3, size, "#fff"); x.restore();
}
const ELFN = {
  alvo(x, s, lt, gt) {
    x.lineWidth = 3; [240, 170, 100].forEach((r) => { x.strokeStyle = "rgba(105,135,240,.55)"; x.beginPath(); x.arc(0, 0, r + 5 * Math.sin(gt * 3 + r), 0, 7); x.stroke(); });
    const a0 = (lt * 2.4) % (Math.PI * 2); for (let i = 0; i < 20; i++) { x.beginPath(); x.moveTo(0, 0); x.arc(0, 0, 250, a0 - (i + 1) * 0.05, a0 - i * 0.05); x.closePath(); x.fillStyle = `rgba(50,80,220,${0.34 - i * 0.016})`; x.fill(); }
    const k = ep(lt, 0.5, 1.7), r = 230 * (1 - eo(k)) + 46; x.strokeStyle = COL.red; x.lineWidth = 6; x.beginPath(); x.arc(0, 0, r, 0, 7); x.stroke();
    for (let a = 0; a < 4; a++) { const c = Math.cos(a * Math.PI / 2), sn = Math.sin(a * Math.PI / 2); x.beginPath(); x.moveTo(c * (r + 30), sn * (r + 30)); x.lineTo(c * (r - 26), sn * (r - 26)); x.stroke(); }
    if (lt > 1.7) { for (let j = 0; j < 3; j++) { const rad = (lt - 1.7 - j * 0.18) * 520; if (rad > 0) { x.strokeStyle = `rgba(229,19,24,${Math.max(0, 1 - rad / 330)})`; x.lineWidth = 5; x.beginPath(); x.arc(0, 0, rad, 0, 7); x.stroke(); } } x.fillStyle = COL.red; x.beginPath(); x.arc(0, 0, 30 + 7 * pulse(gt, 4), 0, 7); x.fill(); x.fillStyle = "#fff"; x.beginPath(); x.arc(0, 0, 12, 0, 7); x.fill(); }
    centerText(x, (s.etext || "ALVO TRAVADO").split("|")[0].trim(), 0, -262, 34, lt > 1.7 ? COL.red : COL.cream, MONO(26));
  },
  logo(x, s, lt, gt) {
    for (let j = 0; j < 3; j++) { const r = ((gt * 0.5 + j / 3) % 1) * 150 + 125; x.strokeStyle = `rgba(229,19,24,${0.6 * (1 - (r - 125) / 150)})`; x.lineWidth = 3; x.beginPath(); x.arc(0, -50, r, 0, 7); x.stroke(); }
    logoMark(x, 0, -50, 112 * bk((lt - 0.05) / 0.5)); centerText(x, "OPERAÇÃO", 0, 108, 26, COL.blue2, MONO(26)); const t2 = (s.etext || "SIGILO").split("|")[0].trim(); let sz = 78; x.font = CAPFONT(sz); while (x.measureText(t2).width > 520 && sz > 30) { sz -= 4; x.font = CAPFONT(sz); } centerText(x, t2, 0, 172, sz, COL.cream);
  },
  relogio(x, s, lt, gt) {
    const R = 190 * (0.7 + 0.3 * bk(lt / 0.4)); x.fillStyle = COL.cream; x.strokeStyle = COL.blue; x.lineWidth = 20; x.beginPath(); x.arc(0, 0, R, 0, 7); x.fill(); x.stroke();
    const sweep = (lt * 3.6) % (Math.PI * 2); x.fillStyle = COL.red; x.beginPath(); x.moveTo(0, 0); x.arc(0, 0, R - 26, -Math.PI / 2, -Math.PI / 2 + sweep); x.closePath(); x.fill();
    for (let i = 0; i < 60; i++) { const a = i * Math.PI / 30 - Math.PI / 2, r1 = R - 30, r2 = R - (i % 5 ? 44 : 58); x.strokeStyle = COL.black; x.lineWidth = i % 5 ? 3 : 6; x.beginPath(); x.moveTo(Math.cos(a) * r1, Math.sin(a) * r1); x.lineTo(Math.cos(a) * r2, Math.sin(a) * r2); x.stroke(); }
    x.strokeStyle = COL.black; x.lineWidth = 8; x.beginPath(); x.moveTo(0, 0); x.lineTo(Math.cos(sweep - Math.PI / 2) * (R - 40), Math.sin(sweep - Math.PI / 2) * (R - 40)); x.stroke(); x.fillStyle = COL.blue; x.beginPath(); x.arc(0, 0, 14, 0, 7); x.fill();
    if (s.etext) centerText(x, s.etext.split("|")[0].trim(), 0, 245, 34, COL.cream);
  },
  carimbo(x, s, lt, gt) {
    x.fillStyle = COL.cream; rr(x, -190, -230, 380, 400, 14); x.fill(); x.fillStyle = "rgba(10,10,10,.35)"; for (let i = 0; i < 9; i++) { rr(x, -150, -190 + i * 36, i % 3 === 2 ? 180 : 300, 12, 6); x.fill(); }
    stamp(x, (s.etext || "CONFIDENCIAL").split("|")[0].trim(), 0, 30, bk((lt - 0.5) / 0.3), -0.14, 470, 112);
  },
  numero(x, s, lt, gt) {
    const parts = (s.etext || "30 MIL | CADASTROS").split("|"), big = parts[0].trim(), label = (parts[1] || "").trim();
    for (const [r, a] of [[250, 0.16], [190, 0.24], [130, 0.34]]) { x.fillStyle = `rgba(229,19,24,${a})`; x.beginPath(); x.arc(0, -10, r * (0.96 + 0.06 * pulse(gt, 2)), 0, 7); x.fill(); }
    const m = big.match(/^([\d.,]+)(.*)$/); let shown = big;
    if (m) { const raw = m[1], n = parseFloat(raw.replace(/\./g, "").replace(",", ".")); if (!isNaN(n)) { const v = Math.round(n * eo(ep(lt, 0.2, 1.4))); shown = (raw.includes(".") ? v.toLocaleString("pt-BR") : String(v)) + m[2]; } }
    let sz = 170; x.font = CAPFONT(sz); while (x.measureText(shown).width > 520 && sz > 40) { sz -= 6; x.font = CAPFONT(sz); } const pop = bk(lt / 0.3);
    x.save(); x.translate(0, -10); x.scale(0.7 + 0.3 * pop, 0.7 + 0.3 * pop); centerText(x, shown, 0, 0, sz, "#fff"); x.restore(); if (label) centerText(x, label, 0, 150, 42, COL.cream, MONO(34));
  },
  midia(x, s, lt, gt) {
    const m = state.media[s.media]; if (!m) { ELFN.logo(x, s, lt, gt); return; }
    const el = m.el, iw = m.w || 1, ih = m.h || 1, box = 520, sc = Math.min(box / iw, box / ih), dw = iw * sc, dh = ih * sc, k = 1 + 0.08 * ep(lt, 0, 6);
    x.save(); rr(x, -dw / 2, -dh / 2, dw, dh, 18); x.clip();
    try { x.drawImage(el, -dw / 2 * k, -dh / 2 * k, dw * k, dh * k); } catch (e) { x.fillStyle = COL.card; x.fillRect(-dw / 2, -dh / 2, dw, dh); }
    x.restore(); x.strokeStyle = COL.blue2; x.lineWidth = 5; rr(x, -dw / 2, -dh / 2, dw, dh, 18); x.stroke();
    if (s.etext) { const t = s.etext.split("|")[0].trim(); x.font = CAPFONT(30); const w = x.measureText(t).width + 40; x.fillStyle = COL.red; rr(x, -w / 2, dh / 2 - 26, w, 52, 12); x.fill(); centerText(x, t, 0, dh / 2, 30, "#fff"); }
  },
};
function autoEl(s, i) { if (s.el !== "auto") return s.el; if (s.media >= 0 && state.media[s.media]) return "midia"; if (s.etext) return /^\s*\d/.test(s.etext) ? "numero" : "carimbo"; return ELS[i % ELS.length]; }

/* ============ texto cinético ============ */
const wcache = new Map();
function measure(x, text, size) { const k = size + text; let v = wcache.get(k); if (v == null) { x.font = CAPFONT(size); v = x.measureText(text).width; wcache.set(k, v); } return v; }
function drawText(x, s, t) {
  const chs = s.chunks; let ch = chs[0]; for (const c of chs) if (c.cstart <= t + 1e-6) ch = c;
  const words = ch.tokens.filter((k) => !k.br), n = Math.max(1, words.length), sy = words.map((k) => syl(k.w)), tsy = Math.max(1, sy.reduce((a, b) => a + b, 0)); let cum = []; let a = 0; sy.forEach((v) => { cum.push(a); a += v; });
  const lines = [[]]; let idx = 0; for (const k of ch.tokens) { if (k.br) { lines.push([]); continue; } lines[lines.length - 1].push({ idx: idx++, w: k.w.toUpperCase(), hl: k.hl }); }
  const SZ = 52, sp = measure(x, " ", SZ); const widths = lines.map((ln) => ln.reduce((acc, wd) => acc + measure(x, wd.w, SZ) + (wd.hl ? 34 : 0), 0) + sp * Math.max(0, ln.length - 1));
  const fs = Math.min(1, 600 / Math.max(...widths, 1)), lh = 80 * fs, y0 = s.tpos === "top" ? 130 : 900; const style = s.style;
  const pill = (hl) => { if (style === "redbold") return ["#0a0a0a", "#fff"]; if (style === "blueprint") return hl === "star" ? ["#0a0a0a", "#fff"] : ["#e51318", "#fff"]; if (style === "split") return hl === "star" ? ["#3250dc", "#fff"] : ["#ffffff", "#0a0a0a"]; return hl === "star" ? ["#3250dc", "#fff"] : ["#e51318", "#fff"]; };
  lines.forEach((ln, li) => {
    let px = (W - widths[li] * fs) / 2;
    ln.forEach((wd) => {
      const w0 = measure(x, wd.w, SZ), wl = w0 + (wd.hl ? 34 : 0);
      const k = (t - (ch.ws + ch.wd * cum[wd.idx] / tsy - 0.04)) / (s.tanim === "slam" ? 0.12 : 0.18);
      if (k > 0) {
        const kk = cl(k); let sc = fs, ox = 0, oy = 0;
        if (s.tanim === "pop") sc *= 0.45 + 0.55 * bk(kk); else if (s.tanim === "slam") { sc *= 1 + 0.7 * (1 - eo(kk)); ox = Math.sin(k * 40) * 4 * (1 - kk); } else if (s.tanim === "slide") ox = -150 * (1 - eo(kk)); else if (s.tanim === "drop") oy = -190 * (1 - bk(kk));
        const cx = px + wl * fs / 2 + ox, cy = y0 + li * lh + 36 * fs + oy;
        x.save(); x.globalAlpha = Math.min(1, k * 2.2); x.translate(cx, cy); x.scale(sc, sc);
        if (wd.hl) { const [bg, fg] = pill(wd.hl); x.fillStyle = bg; rr(x, -wl / 2 - 4, -38, wl + 8, 76, 14); x.fill(); centerText(x, wd.w, 0, 2, SZ, fg); }
        else { x.font = CAPFONT(SZ); x.fillStyle = "rgba(0,0,0,.55)"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(wd.w, 3, 5); x.fillStyle = "#e8e2d6"; x.fillText(wd.w, 0, 2); }
        x.restore();
      }
      px += (wl + sp) * fs;
    });
  });
}

/* ============ quadro ============ */
const stage = $("stage"), sx = stage.getContext("2d"), fcv = mk(W, H), fx = fcv.getContext("2d"), tmp = mk(W, H), tx = tmp.getContext("2d");
const ov = $("outro-video");
function sceneAt(t) { const sc = state.scenes; for (let i = sc.length - 1; i >= 0; i--) if (t >= sc[i].start) return i; return 0; }
function drawHud(x, style, gt) {
  const light = style === "redbold" || style === "blueprint"; logoMark(x, 75, 66, 15); x.font = MONO(15); x.fillStyle = light ? "#fff" : COL.cream; x.textAlign = "left"; x.textBaseline = "middle"; x.fillText("OPERAÇÃO SIGILO", 99, 66);
  x.fillStyle = (Math.floor(gt * 2) % 2 === 0) ? (style === "redbold" ? "#0a0a0a" : COL.red) : "rgba(120,10,16,.7)"; x.beginPath(); x.arc(W - 144, 66, 6, 0, 7); x.fill(); x.fillStyle = light ? "#fff" : COL.cream; x.fillText("AO VIVO", W - 128, 66);
}
function renderFrame(t) {
  const sc = state.scenes;
  if (state.outroOn && state.mainDur > 0 && t >= state.mainDur) { sx.fillStyle = "#0a0a0a"; sx.fillRect(0, 0, W, H); if (ov.readyState >= 2) { sx.drawImage(ov, 0, 0, W, H); } return; }
  if (!sc.length) { sx.fillStyle = "#0a0a0a"; sx.fillRect(0, 0, W, H); sx.drawImage(BGS.noir, 0, 0); logoMark(sx, W / 2, H / 2 - 40, 110); sx.font = CAPFONT(64); sx.fillStyle = COL.cream; sx.textAlign = "center"; sx.fillText("SIGILO", W / 2, H / 2 + 150); sx.font = MONO(18); sx.fillStyle = COL.blue2; sx.fillText("ESCREVA O ROTEIRO NO PASSO 1", W / 2, H / 2 + 200); return; }
  const si = sceneAt(t), s = sc[si], lt = Math.max(0, t - s.start), style = s.style, dur = Math.max(0.5, s.end - s.start);
  drawBg(fx, style, t);
  const yc = s.tpos === "top" ? 830 : 470, ent = 0.92 + 0.08 * bk(lt / 0.35), elk = autoEl(s, si);
  fx.save(); fx.translate(W / 2, yc); fx.scale(ent, ent); fx.textAlign = "center"; (ELFN[elk] || ELFN.logo)(fx, s, lt, t); fx.restore();
  fx.textAlign = "left"; drawText(fx, s, t);
  // câmera (zoom mínimo evita borda) + tremor
  const p = lt / dur; let z = 1.03, dx = 0, dy = 0, th = 0;
  if (s.cam === "push") z = 1.02 + 0.05 * p; else if (s.cam === "pull") z = 1.07 - 0.05 * p; else if (s.cam === "pan") dx = (p - 0.5) * 24; else if (s.cam === "rot") th = (p - 0.5) * 0.03;
  const imp = elk === "carimbo" ? 0.5 : elk === "alvo" ? 1.7 : elk === "numero" ? 0.2 : -1; if (imp >= 0 && lt > imp) { const a = 9 * Math.exp(-(lt - imp) * 7); dx += Math.sin((lt - imp) * 95) * a; dy += Math.cos((lt - imp) * 83) * a; }
  const k = ep(lt, 0, 0.28); if (s.trans === "punch") z *= 1 + 0.22 * (1 - eo(k)); if (s.trans === "zoom") z *= 1 + 0.35 * (1 - eo(k));
  z = Math.max(z, 1 + 2 * (Math.abs(dx) / W + Math.abs(dy) / H) + Math.abs(th) * 1.15 + 0.008);
  sx.setTransform(1, 0, 0, 1, 0, 0); sx.fillStyle = "#0a0a0a"; sx.fillRect(0, 0, W, H);
  sx.save(); sx.translate(W / 2 + dx, H / 2 + dy); sx.rotate(th); sx.scale(z, z); sx.translate(-W / 2, -H / 2); sx.drawImage(fcv, 0, 0); sx.restore();
  if (style === "noir" || style === "datarain" || style === "radar") sx.drawImage(vig, 0, 0);
  if (lt < 0.28) {
    if (s.trans === "flash" || s.trans === "zoom") { sx.fillStyle = `rgba(255,255,255,${0.5 * (1 - eo(k)) * (s.trans === "zoom" ? 0.45 : 1)})`; sx.fillRect(0, 0, W, H); }
    if (s.trans === "glitch") { tx.clearRect(0, 0, W, H); tx.drawImage(stage, 0, 0); const r = rng(Math.floor(t * 30)); for (let i = 0; i < 6; i++) { const y = r() * (H - 90), h = 14 + r() * 60, off = (r() - 0.5) * 140 * (1 - k); sx.drawImage(tmp, 0, y, W, h, off, y, W, h); } sx.globalCompositeOperation = "lighter"; sx.globalAlpha = 0.25 * (1 - k); sx.drawImage(tmp, 18 * (1 - k), 0); sx.drawImage(tmp, -18 * (1 - k), 0); sx.globalAlpha = 1; sx.globalCompositeOperation = "source-over"; }
  }
  if ($("opt-hud").checked) drawHud(sx, style, t);
  if (state.outroOn && t > state.mainDur - 0.4 && t < state.mainDur) { sx.fillStyle = `rgba(10,10,10,${(t - (state.mainDur - 0.4)) / 0.4})`; sx.fillRect(0, 0, W, H); }
}

/* ============ mídia ============ */
function addMedia(file) {
  const url = URL.createObjectURL(file), isVid = file.type.startsWith("video/"), item = { name: file.name, type: file.type, url, el: null, w: 0, h: 0, vid: isVid };
  const el = isVid ? document.createElement("video") : new Image();
  el.crossOrigin = "anonymous";
  if (isVid) { el.muted = true; el.loop = true; el.playsInline = true; el.preload = "auto"; el.onloadeddata = () => { item.w = el.videoWidth; item.h = el.videoHeight; drawThumb(item); }; el.src = url; }
  else { el.onload = () => { item.w = el.naturalWidth; item.h = el.naturalHeight; drawThumb(item); }; el.src = url; }
  el.onerror = () => { const fr = new FileReader(); fr.onload = () => { el.onerror = null; el.src = fr.result; }; fr.readAsDataURL(file); };
  item.el = el; state.media.push(item); renderMedia(); renderTable();
}
function drawThumb(item) { renderMedia(); }
function renderMedia() {
  const box = $("media-list"); box.innerHTML = "";
  state.media.forEach((m, i) => {
    const d = document.createElement("div"); d.className = "media-item"; const c = mk(160, 160), x = c.getContext("2d"); x.fillStyle = "#000"; x.fillRect(0, 0, 160, 160);
    try { if (m.w) { const sc = Math.max(160 / m.w, 160 / m.h); x.drawImage(m.el, (160 - m.w * sc) / 2, (160 - m.h * sc) / 2, m.w * sc, m.h * sc); } } catch (e) { /* ainda carregando */ }
    const sp = document.createElement("span"); sp.textContent = (i + 1) + " · " + m.name; d.appendChild(c); d.appendChild(sp); box.appendChild(d);
  });
  $("media-status").textContent = state.media.length ? state.media.length + " arquivo(s)" : "Opcional";
}

/* ============ áudio: reprodução, trilha e efeitos ============ */
const T = { playing: false, from: 0, t0: 0, ac: null, nodes: [], raf: 0, rec: null };
function ensureAC() { if (!AC) AC = new (window.AudioContext || window.webkitAudioContext)(); return AC; }
function noiseBuf(ac, d) { const b = ac.createBuffer(1, Math.floor(ac.sampleRate * d), ac.sampleRate), a = b.getChannelData(0); for (let i = 0; i < a.length; i++) a[i] = Math.random() * 2 - 1; return b; }
function sfx(ac, dest, kind, when, g) {
  if (kind === "whoosh") { const s = ac.createBufferSource(); s.buffer = noiseBuf(ac, 0.35); const f = ac.createBiquadFilter(); f.type = "bandpass"; f.Q.value = 1.2; f.frequency.setValueAtTime(300, when); f.frequency.exponentialRampToValueAtTime(3500, when + 0.3); const gn = ac.createGain(); gn.gain.setValueAtTime(0, when); gn.gain.linearRampToValueAtTime(g, when + 0.17); gn.gain.linearRampToValueAtTime(0, when + 0.35); s.connect(f).connect(gn).connect(dest); s.start(when); T.nodes.push(s); }
  else if (kind === "boom") { const o = ac.createOscillator(); o.type = "sine"; o.frequency.setValueAtTime(95, when); o.frequency.exponentialRampToValueAtTime(32, when + 0.6); const gn = ac.createGain(); gn.gain.setValueAtTime(g, when); gn.gain.exponentialRampToValueAtTime(0.001, when + 0.8); o.connect(gn).connect(dest); o.start(when); o.stop(when + 0.85); T.nodes.push(o); }
  else if (kind === "click") { const o = ac.createOscillator(); o.type = "square"; o.frequency.value = 1700; const gn = ac.createGain(); gn.gain.setValueAtTime(g, when); gn.gain.exponentialRampToValueAtTime(0.001, when + 0.03); o.connect(gn).connect(dest); o.start(when); o.stop(when + 0.04); T.nodes.push(o); }
}
function startAudio(from, dest, ac, t0) {
  const master = ac.createGain(); master.gain.value = 1; const comp = ac.createDynamicsCompressor(); master.connect(comp); comp.connect(ac.destination); if (dest) comp.connect(dest); T.nodes.push(master, comp);
  if (state.audioBuf && from < state.audioBuf.duration) { const s = ac.createBufferSource(); s.buffer = state.audioBuf; const g = ac.createGain(); g.gain.value = 1.0; s.connect(g).connect(master); s.start(t0, from); T.nodes.push(s); }
  const mg = ac.createGain(); mg.gain.value = 0; mg.connect(master);
  if ($("opt-music").checked) { const total = state.total - from; mg.gain.setValueAtTime(0, t0); mg.gain.linearRampToValueAtTime(0.1, t0 + 1.5); mg.gain.setValueAtTime(0.1, t0 + Math.max(1.5, total - 2)); mg.gain.linearRampToValueAtTime(0, t0 + total);
    [[55, 0.5], [82.4, 0.3], [110.5, 0.15]].forEach(([f, a]) => { const o = ac.createOscillator(); o.type = "sine"; o.frequency.value = f; const gn = ac.createGain(); gn.gain.value = a; o.connect(gn).connect(mg); o.start(t0); o.stop(t0 + total + 0.2); T.nodes.push(o); });
    for (let b = Math.ceil(from); b < state.total; b++) sfx(ac, mg, "boom", t0 + (b - from), 0.3);
  }
  if ($("opt-sfx").checked) {
    const fg = ac.createGain(); fg.gain.value = 0.55; fg.connect(master); const at = (tt) => t0 + (tt - from);
    state.scenes.forEach((s, i) => { if (i > 0) { if (s.start - 0.28 >= from) sfx(ac, fg, "whoosh", at(s.start - 0.28), 0.5); if (s.start >= from) sfx(ac, fg, "boom", at(s.start), 0.5); } s.chunks.forEach((c, k) => { if (k && c.cstart >= from) sfx(ac, fg, "click", at(c.cstart), 0.12); });
      const e = autoEl(s, i); const imp = e === "carimbo" ? 0.5 : e === "alvo" ? 1.7 : e === "numero" ? 0.2 : -1; if (imp >= 0 && s.start + imp >= from) sfx(ac, fg, "boom", at(s.start + imp), 0.7); });
  }
}
function clockT() { return T.from + (T.ac.currentTime - T.t0); }
async function play(from, record) {
  if (T.playing) stopPlay(); if (!state.scenes.length) { toast("Escreva o roteiro no passo 1"); return; }
  const ac = ensureAC(); await ac.resume(); T.ac = ac; T.from = from; T.t0 = ac.currentTime + 0.15; T.playing = true; T.nodes = [];
  const dest = record ? ac.createMediaStreamDestination() : null; T.dest = dest; startAudio(from, dest, ac, T.t0);
  state.media.forEach((m) => { if (m.vid) { try { m.el.currentTime = 0; m.el.play(); } catch (e) { /* ok */ } } });
  ov.pause(); T.outroStarted = false; $("btn-play").textContent = "Pausar";
  const loop = () => {
    if (!T.playing) return; const t = Math.max(from, clockT());
    if (state.outroOn && t >= state.mainDur && !T.outroStarted) { T.outroStarted = true; try { ov.currentTime = Math.max(0, t - state.mainDur); ov.play(); } catch (e) { /* ok */ } }
    renderFrame(t); $("seek").value = String(Math.round(t / state.total * 1000)); $("time").textContent = fmt(t) + " / " + fmt(state.total);
    if (record) $("render-fill").style.width = Math.min(100, t / state.total * 100) + "%";
    if (t >= state.total) { if (record && T.rec) T.rec.stop(); else stopPlay(true); return; }
    T.raf = requestAnimationFrame(loop);
  };
  T.raf = requestAnimationFrame(loop);
}
function stopPlay(ended) {
  cancelAnimationFrame(T.raf); T.playing = false; T.nodes.forEach((n) => { try { n.stop && n.stop(); } catch (e) { /* já parou */ } try { n.disconnect(); } catch (e) { /* ok */ } }); T.nodes = [];
  state.media.forEach((m) => { if (m.vid) try { m.el.pause(); } catch (e) { /* ok */ } }); ov.pause(); $("btn-play").textContent = "Reproduzir";
  if (ended) { $("seek").value = "0"; renderFrame(0); }
}
$("btn-play").addEventListener("click", () => { if (T.playing) { const t = clockT(); stopPlay(); T.pausedAt = t; } else play(T.pausedAt && T.pausedAt < state.total - 0.2 ? T.pausedAt : 0, false); });
$("btn-stop").addEventListener("click", () => { stopPlay(true); T.pausedAt = 0; });
$("seek").addEventListener("input", () => { const t = $("seek").value / 1000 * state.total; T.pausedAt = t; if (T.playing) { stopPlay(); play(t, false); } else { if (state.outroOn && t >= state.mainDur) { try { ov.currentTime = t - state.mainDur; } catch (e) { /* ok */ } } renderFrame(t); $("time").textContent = fmt(t) + " / " + fmt(state.total); } });

/* ============ gerar o vídeo ============ */
let resultBlob = null, resultExt = "webm";
function pickMime() { const c = ["video/mp4;codecs=avc1.42E01E,mp4a.40.2", "video/mp4", "video/webm;codecs=vp9,opus", "video/webm;codecs=vp8,opus", "video/webm"]; return c.find((m) => window.MediaRecorder && MediaRecorder.isTypeSupported(m)) || ""; }
$("btn-render").addEventListener("click", async () => {
  if (!state.scenes.length) { toast("Escreva o roteiro no passo 1"); return; }
  if (!window.MediaRecorder) { $("render-status").textContent = "Este navegador não grava vídeo. Use Chrome, Edge ou Safari recentes."; return; }
  if (!state.sync && state.an) { syncToAudio(); finishTimes(); renderTable(); }
  const mime = pickMime(); const chunks = []; $("result").hidden = true; $("render-bar").hidden = false; $("btn-cancel").hidden = false; $("btn-render").disabled = true; $("render-fill").style.width = "0%"; $("render-status").textContent = "Gravando… mantenha esta aba aberta"; $("render-status").className = "status warn";
  await document.fonts.ready; renderFrame(0);
  const ac = ensureAC(); await ac.resume(); const vstream = stage.captureStream(FPS);
  const mdest = ac.createMediaStreamDestination(); const stream = new MediaStream([...vstream.getVideoTracks(), ...mdest.stream.getAudioTracks()]);
  const rec = new MediaRecorder(stream, mime ? { mimeType: mime, videoBitsPerSecond: 4e6, audioBitsPerSecond: 160e3 } : undefined); T.rec = rec; resultExt = (mime.includes("mp4") ? "mp4" : "webm");
  rec.ondataavailable = (e) => { if (e.data && e.data.size) chunks.push(e.data); };
  rec.onstop = () => { stopPlay(false); T.rec = null; $("btn-render").disabled = false; $("btn-cancel").hidden = true; $("render-bar").hidden = true;
    if (T.cancelled) { T.cancelled = false; $("render-status").textContent = "Cancelado"; $("render-status").className = "status"; return; }
    resultBlob = new Blob(chunks, { type: (mime || "video/webm").split(";")[0] }); const url = URL.createObjectURL(resultBlob); const v = $("result-video"); v.src = url; $("result").hidden = false;
    $("render-status").textContent = "Pronto: " + (resultBlob.size / 1048576).toFixed(1) + " MB · " + resultExt.toUpperCase(); $("render-status").className = "status ok"; };
  // reproduz do zero direcionando o áudio também para a gravação
  if (T.playing) stopPlay();
  T.from = 0; T.ac = ac; T.t0 = ac.currentTime + 0.3; T.playing = true; T.nodes = []; T.outroStarted = false; startAudio(0, mdest, ac, T.t0);
  state.media.forEach((m) => { if (m.vid) { try { m.el.currentTime = 0; m.el.play(); } catch (e) { /* ok */ } } }); ov.pause(); try { ov.currentTime = 0; } catch (e) { /* ok */ }
  rec.start(500);
  const loop = () => {
    if (!T.playing) return; const t = Math.max(0, clockT());
    if (state.outroOn && t >= state.mainDur && !T.outroStarted) { T.outroStarted = true; try { ov.currentTime = 0; ov.play(); } catch (e) { /* ok */ } }
    renderFrame(t); $("seek").value = String(Math.round(t / state.total * 1000)); $("time").textContent = fmt(t) + " / " + fmt(state.total); $("render-fill").style.width = Math.min(100, t / state.total * 100) + "%";
    if (t >= state.total + 0.3) { if (rec.state !== "inactive") rec.stop(); return; }
    T.raf = requestAnimationFrame(loop);
  };
  T.raf = requestAnimationFrame(loop);
});
$("btn-cancel").addEventListener("click", () => { T.cancelled = true; if (T.rec && T.rec.state !== "inactive") T.rec.stop(); });
async function saveFile(name, data, statusEl) {
  let dl = null; try { dl = await claude.use("downloads"); } catch (e) { dl = null; }
  if (!dl) { statusEl.textContent = "Salvar não está disponível aqui. Abra o link no navegador."; return; }
  try { await dl.save({ filename: name, data }); statusEl.textContent = "Salvo"; statusEl.className = "status ok"; } catch (e) { const c = e && e.code; statusEl.textContent = c === "declined" ? "Você cancelou o salvamento." : c === "host_unavailable" ? "Este app não salva arquivos. Abra o link em um navegador." : "Não foi possível salvar (" + (c || "erro") + ")."; statusEl.className = "status warn"; }
}
$("btn-save").addEventListener("click", () => { if (resultBlob) saveFile("video-sigilo." + resultExt, resultBlob, $("save-status")); });

/* ============ capa vertical ============ */
let coverImg = null;
function drawCover(c) {
  const x = c.getContext("2d"), k = c.width / 1080; x.setTransform(k, 0, 0, k, 0, 0); const w = 1080, h = 1920;
  x.fillStyle = COL.black; x.fillRect(0, 0, w, h);
  let g = x.createRadialGradient(300, 520, 20, 300, 520, 720); g.addColorStop(0, "rgba(34,50,130,.85)"); g.addColorStop(1, "rgba(10,10,10,0)"); x.fillStyle = g; x.fillRect(0, 0, w, h);
  g = x.createRadialGradient(540, 2050, 20, 540, 2050, 1000); g.addColorStop(0, "rgba(190,14,24,.95)"); g.addColorStop(1, "rgba(10,10,10,0)"); x.fillStyle = g; x.fillRect(0, 0, w, h);
  x.fillStyle = "rgba(229,19,24,.06)"; for (let i = -h; i < w; i += 90) { x.beginPath(); x.moveTo(i, 0); x.lineTo(i + 30, 0); x.lineTo(i + 30 + h, h); x.lineTo(i + h, h); x.fill(); }
  logoMark(x, 134, 190, 34); x.font = MONO(34); x.fillStyle = COL.cream; x.textAlign = "left"; x.textBaseline = "middle"; x.fillText("OPERAÇÃO SIGILO", 190, 190); x.textAlign = "right"; x.font = MONO(30); x.fillStyle = COL.blue2; x.fillText($("cv-top").value, w - 100, 190);
  const fit = (t, size, mw) => { x.font = CAPFONT(size); while (x.measureText(t).width > mw && size > 24) { size -= 2; x.font = CAPFONT(size); } return size; };
  const big = $("cv-big").value.toUpperCase(), s1 = fit(big, 250, w - 200); x.textAlign = "center"; x.font = CAPFONT(s1); x.fillStyle = "rgba(0,0,0,.6)"; x.fillText(big, w / 2 + 6, 446); x.fillStyle = "#fff"; x.fillText(big, w / 2, 440);
  const pillT = $("cv-pill").value.toUpperCase(), s2 = fit(pillT, 84, w - 260), tw = x.measureText(pillT).width; x.fillStyle = COL.red; rr(x, w / 2 - tw / 2 - 34, 585, tw + 68, 115, 24); x.fill(); x.fillStyle = "#fff"; x.fillText(pillT, w / 2, 645);
  // destaque central
  const cy = 1150;
  if (coverImg) { const iw = coverImg.naturalWidth, ih = coverImg.naturalHeight, sc = Math.min(780 / iw, 760 / ih), dw = iw * sc, dh = ih * sc; x.save(); rr(x, w / 2 - dw / 2, cy - dh / 2, dw, dh, 28); x.clip(); x.drawImage(coverImg, w / 2 - dw / 2, cy - dh / 2, dw, dh); x.restore(); x.strokeStyle = COL.blue2; x.lineWidth = 8; rr(x, w / 2 - dw / 2, cy - dh / 2, dw, dh, 28); x.stroke(); }
  else { for (const r of [380, 300, 220]) { x.strokeStyle = "rgba(229,19,24,.35)"; x.lineWidth = 4; x.beginPath(); x.arc(w / 2, cy, r, 0, 7); x.stroke(); } logoMark(x, w / 2, cy, 170); }
  x.save(); x.translate(w / 2, 1655); x.rotate(-0.09); x.fillStyle = "rgba(229,19,24,.96)"; x.strokeStyle = "#fff"; x.lineWidth = 7; rr(x, -380, -62, 760, 124, 14); x.fill(); x.stroke(); const st = $("cv-stamp").value.toUpperCase(); const s3 = fit(st, 80, 700); centerText(x, st, 0, 5, s3, "#fff"); x.restore();
}
$("cv-img").addEventListener("change", (e) => { const f = e.target.files[0]; if (!f) { coverImg = null; drawCover($("cover")); return; } const im = new Image(); im.onload = () => { coverImg = im; drawCover($("cover")); }; im.src = URL.createObjectURL(f); });
$("btn-cover-save").addEventListener("click", () => { const c = mk(1080, 1920); drawCover(c); c.toBlob((b) => { if (b) saveFile("capa-vertical.png", b, $("save-status")).then(() => toast($("save-status").textContent)); }, "image/png"); });

/* ============ áudio: carregar ============ */
function drawWave() {
  const c = $("wave"), x = c.getContext("2d"), w = c.width, h = c.height; x.clearRect(0, 0, w, h); if (!state.an) return;
  const db = state.an.db, step = db.length / w; x.fillStyle = COL.blue2;
  for (let i = 0; i < w; i++) { let m = -120; for (let j = Math.floor(i * step); j < Math.floor((i + 1) * step) && j < db.length; j++) m = Math.max(m, db[j]); const v = cl((m + 60) / 60) * (h - 8); x.fillRect(i, (h - v) / 2, 1, Math.max(1, v)); }
  x.fillStyle = "rgba(229,19,24,.55)"; state.an.sil.forEach((s) => { if (s.d >= 0.25) x.fillRect(s.s / state.an.dur * w, 0, Math.max(1, (s.e - s.s) / state.an.dur * w), 4); });
}
$("audio-file").addEventListener("change", async (e) => {
  const f = e.target.files[0]; if (!f) return; $("audio-status").textContent = "Lendo o áudio…"; $("audio-status").className = "status";
  try {
    const buf = await f.arrayBuffer(); const ac = ensureAC(); const dec = await ac.decodeAudioData(buf.slice(0));
    state.audioBuf = dec; state.audioName = f.name; state.an = analyzeAudio(dec); drawWave();
    $("audio-status").textContent = f.name + " · " + fmt(dec.duration) + " · " + state.an.sil.filter((s) => s.d >= 0.25).length + " pausas"; $("audio-status").className = "status ok";
    rebuild(true); toast("Áudio carregado e cenas sincronizadas");
  } catch (err) { $("audio-status").textContent = "Não consegui ler este áudio. Tente MP3 ou WAV."; $("audio-status").className = "status warn"; }
});
$("media-files").addEventListener("change", (e) => { [...e.target.files].forEach(addMedia); e.target.value = ""; });
$("outro-file").addEventListener("change", (e) => { const f = e.target.files[0]; if (!f) return; ov.src = URL.createObjectURL(f); ov.load(); toast("Final personalizado carregado"); });

/* ============ ligações da página ============ */
$("script").addEventListener("input", () => { clearTimeout(rebuild._t); rebuild._t = setTimeout(() => rebuild(true), 350); });
$("btn-example").addEventListener("click", () => { $("script").value = EXAMPLE; rebuild(false); });
$("btn-clear").addEventListener("click", () => { $("script").value = ""; state.scenes = []; rebuild(false); renderFrame(0); });
$("btn-sync").addEventListener("click", () => { if (!state.an) { toast("Envie o áudio no passo 2"); return; } if (syncToAudio()) { finishTimes(); renderTable(); updateOutputs(); toast("Cenas sincronizadas com as pausas da voz"); } });
$("btn-reset-style").addEventListener("click", () => { state.scenes.forEach((s) => { s.style = null; }); styleScenes(state.scenes, $("preset").value, false); renderTable(); });
$("preset").addEventListener("change", () => { $("btn-reset-style").click(); });
$("opt-outro").addEventListener("change", () => { state.outroOn = $("opt-outro").checked; finishTimes(); });
$("btn-copy-el").addEventListener("click", () => copyText($("el-text").textContent));
$("el-conf").addEventListener("change", updateOutputs);
document.querySelectorAll("[data-copy]").forEach((b) => b.addEventListener("click", () => copyText($(b.dataset.copy).textContent)));
document.querySelectorAll("[data-goto]").forEach((b) => b.addEventListener("click", () => $(b.dataset.goto).scrollIntoView({ behavior: "smooth", block: "start" })));
["tx-title", "tx-sum", "tx-handle", "tx-tags"].forEach((id) => $(id).addEventListener("input", updateOutputs));
["cv-big", "cv-pill", "cv-top", "cv-stamp"].forEach((id) => $(id).addEventListener("input", () => { drawCover($("cover")); store.set(id, $(id).value); }));
(function theme() { const b = $("theme-btn"), r = document.documentElement; const set = (v) => { if (v === "system") r.removeAttribute("data-theme"); else r.setAttribute("data-theme", v); b.textContent = "Tema: " + ({ system: "auto", dark: "escuro", light: "claro" })[v]; store.set("theme", v); }; set(store.get("theme", "system")); b.addEventListener("click", () => set({ system: "dark", dark: "light", light: "system" }[store.get("theme", "system")])); })();

/* ============ início ============ */
(async function init() {
  initLayers();
  ov.src = "data:video/mp4;base64,__OUTRO__"; ov.load();
  ["tx-title", "tx-sum", "tx-handle", "tx-tags", "cv-big", "cv-pill", "cv-top", "cv-stamp"].forEach((id) => { const v = store.get(id, null); if (v != null) $(id).value = v; });
  $("script").value = store.get("script", EXAMPLE); rebuild(false);
  try { await document.fonts.ready; } catch (e) { /* ok */ }
  drawCover($("cover")); renderFrame(0);
  ov.addEventListener("loadeddata", () => { if (!T.playing) renderFrame(0); });
})();
