import fs from 'node:fs';
import path from 'node:path';
import { ff, chromePath } from './ff.mjs';
import { carregar, arq, pasta } from './projeto.mjs';
import { iniciar } from './servidor.mjs';
import { FILTRO_VOZ } from './ingest.mjs';
import { segmentosMantidos, duracaoSaida, paraSaida, dentroDeCorte, eventosDeSom, TREMOR_DUR, FPS } from '../public/tempo.js';
import { garantirSons, arquivoDoSom, SONS } from './sons.mjs';

async function abrirPagina(nome, proj, escala = 1) {
  const chrome = chromePath();
  if (!chrome) throw new Error('Não achei o Google Chrome nem o Edge neste computador. Instale o Chrome (google.com/chrome) e tente de novo — ele é usado para desenhar os gráficos.');
  const puppeteer = (await import('puppeteer-core')).default;
  const srv = await iniciar(0, { quieto: true });
  const args = ['--autoplay-policy=no-user-gesture-required', '--hide-scrollbars', '--force-color-profile=srgb'];
  if (process.platform === 'linux') args.push('--no-sandbox');
  const nav = await puppeteer.launch({ executablePath: chrome, headless: true, args });
  const pag = await nav.newPage();
  await pag.setViewport({ width: proj.largura, height: proj.altura, deviceScaleFactor: escala });
  await pag.goto(`http://127.0.0.1:${srv.porta}/render.html?p=${nome}`, { waitUntil: 'load' });
  const info = await pag.evaluate(() => window.pronto);
  return { pag, info, fechar: async () => { await nav.close().catch(() => {}); srv.fechar(); } };
}

// Tira uma foto de um instante (vídeo + gráficos + legenda) para conferir o visual.
export async function quadro(nome, t, saida) {
  const proj = carregar(nome);
  const { pag, fechar } = await abrirPagina(nome, proj, 0.5);
  try {
    await pag.evaluate(t => window.quadroComFundo(t), t);
    await pag.screenshot({ path: saida, type: 'png' });
  } finally { await fechar(); }
  return saida;
}

function exprZoom(proj, segs) {
  const zs = (proj.zooms || []).map(z => ({ ...z, a: paraSaida(segs, z.start), b: paraSaida(segs, z.end) })).filter(z => z.b - z.a > 0.05);
  if (!zs.length) return null;
  const n = x => x.toFixed(4);
  const dentro = z => `gte(t,${n(z.a)})*lt(t,${n(z.b)})`;
  const Z = '1' + zs.map(z => `+${n(z.escala - 1)}*${dentro(z)}` + (z.rampa > 0 ? `*clip((t-${n(z.a)})/${n(z.rampa)},0,1)*clip((${n(z.b)}-t)/${n(z.rampa)},0,1)` : '')).join('');
  const CX = '0.5' + zs.map(z => `+${n(z.x - 0.5)}*${dentro(z)}`).join('');
  const CY = '0.5' + zs.map(z => `+${n(z.y - 0.5)}*${dentro(z)}`).join('');
  const trem = (f, fase) => '0' + zs.filter(z => z.tremor).map(z => `+${n(z.tremor)}*${dentro(z)}*max(0,1-(t-${n(z.a)})/${TREMOR_DUR})*sin(2*PI*${f}*(t-${n(z.a)})+${fase})`).join('');
  return { Z, CX, CY, DX: trem(17, 0), DY: trem(13, 1) };
}

export async function exportar(nome, { log = () => {}, saida } = {}) {
  const proj = carregar(nome);
  const segs = segmentosMantidos(proj);
  if (!segs.length) throw new Error('Os cortes removeram o vídeo inteiro.');
  const dur = duracaoSaida(segs);
  const total = segs.reduce((n, g) => n + (g.fb - g.fa), 0);
  const W = proj.largura, H = proj.altura;
  saida ||= arq(nome, 'final.mp4');
  const temCamada = (proj.overlays || []).some(o => o.ativo !== false) || proj.legendas?.ativo;

  // reinit_filter 0: se o vídeo mudar de características no meio (cor, etc.), os filtros não reiniciam — a contagem de quadros dos cortes depende disso
  const entradas = ['-reinit_filter', '0', '-i', arq(nome, proj.original)];
  const fc = [];
  let v = `[0:v]fps=${FPS},select='${segs.map(g => `between(n,${g.fa},${g.fb - 1})`).join('+')}',setpts=N/(${FPS}*TB),fps=${FPS},scale=${W}:${H}:flags=lanczos,setsar=1`;
  const z = exprZoom(proj, segs);
  if (z) v += `,scale=w='trunc(${W}*(${z.Z})/2)*2':h='trunc(${H}*(${z.Z})/2)*2':eval=frame:flags=bicubic,crop=${W}:${H}:x='clip((iw-${W})*(${z.CX})-(${z.DX}),0,iw-${W})':y='clip((ih-${H})*(${z.CY})-(${z.DY}),0,ih-${H})'`;
  fc.push(v + '[base]');
  let idx = 1, saidaV = '[base]';
  if (temCamada) {
    entradas.push('-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', 'pipe:0');
    fc.push(`[base][${idx}:v]overlay=0:0:format=auto:eof_action=pass[comp]`);
    saidaV = '[comp]'; idx++;
  }
  fc.push(`${saidaV}format=yuv420p[vout]`);
  const mapas = ['-map', '[vout]'];
  let saidaA = null;
  if (proj.temAudio) {
    const K = segs.length;
    if (K > 1) fc.push(`[0:a]asplit=${K}${segs.map((_, i) => `[s${i}]`).join('')}`);
    segs.forEach((g, i) => fc.push(`${K > 1 ? `[s${i}]` : '[0:a]'}atrim=start=${g.start.toFixed(5)}:end=${g.end.toFixed(5)},asetpts=PTS-STARTPTS[t${i}]`));
    // áudio: nivela o volume e limpa o grave (vídeos montados de vários clipes já vêm tratados)
    fc.push(`${segs.map((_, i) => `[t${i}]`).join('')}concat=n=${K}:v=0:a=1${proj.audioTratado || proj.audio?.tratar === false ? '' : ',' + FILTRO_VOZ}[fala]`);
    saidaA = '[fala]';
  }
  const mus = proj.musica?.arquivo && fs.existsSync(path.join(pasta(nome), proj.musica.arquivo)) ? proj.musica : null;
  if (mus) {
    entradas.push('-stream_loop', '-1', '-i', path.join(pasta(nome), mus.arquivo));
    fc.push(`[${idx}:a]volume=${(mus.volume ?? 0.12).toFixed(3)},atrim=end=${dur.toFixed(3)},afade=t=out:st=${Math.max(0, dur - 1.5).toFixed(3)}:d=1.5[mus]`);
    if (saidaA) { fc.push(`${saidaA}[mus]amix=inputs=2:duration=first:normalize=0[mix]`); saidaA = '[mix]'; } else saidaA = '[mus]';
    idx++;
  }
  // efeitos sonoros: cada um entra no seu instante (já no tempo depois dos cortes)
  garantirSons();
  const efeitos = eventosDeSom(proj).filter(e => SONS[e.som] && !dentroDeCorte(segs, e.t)).map(e => ({ ...e, o: paraSaida(segs, e.t) })).filter(e => e.o < dur - 0.05);
  if (efeitos.length) {
    const rot = [];
    for (const e of efeitos) {
      entradas.push('-i', arquivoDoSom(e.som));
      fc.push(`[${idx}:a]aresample=48000,volume=${e.volume.toFixed(2)},adelay=${Math.round(e.o * 1000)}:all=1[fx${idx}]`);
      rot.push(`[fx${idx}]`); idx++;
    }
    if (!saidaA) { fc.push(`anullsrc=r=48000:cl=stereo,atrim=end=${dur.toFixed(3)}[mudo]`); saidaA = '[mudo]'; }
    fc.push(`${saidaA}${rot.join('')}amix=inputs=${rot.length + 1}:duration=first:normalize=0,alimiter=limit=0.97[comfx]`);
    saidaA = '[comfx]';
  }
  if (saidaA) mapas.push('-map', saidaA);
  const args = [...entradas, '-filter_complex', fc.join(';'), ...mapas, '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
    ...(saidaA ? ['-c:a', 'aac', '-b:a', '192k'] : []), '-t', dur.toFixed(3), '-movflags', '+faststart', saida];

  let ultimo = -1;
  const prog = (feito, etapa) => { const pct = Math.floor(feito * 20) * 5; if (pct !== ultimo) { ultimo = pct; log(`${etapa} ${pct}%`); } };

  if (!temCamada) {
    log(`Exportando ${dur.toFixed(1)}s (sem gráficos)…`);
    await ff(args, { onProgress: s => prog(s / dur, 'Renderizando') });
    return { saida, duracao: dur };
  }

  log(`Exportando ${dur.toFixed(1)}s com gráficos…`);
  const { pag, info, fechar } = await abrirPagina(nome, proj);
  try {
    await pag.evaluate(() => window.vazio(true));
    const foto = () => pag.screenshot({ type: 'png', omitBackground: true, optimizeForSpeed: true });
    const branco = await foto(); // mesmo formato dos outros quadros, senão o ffmpeg reinicia os filtros
    await pag.evaluate(() => window.vazio(false));
    const ints = info.intervalos;
    let falha = null;
    await ff(args, {
      stdin: async (entrada, proc) => {
        let morto = false;
        entrada.on('error', () => { morto = true; });
        proc.on('close', () => { morto = true; });
        try {
          for (let i = 0; i < total && !morto; i++) {
            const t = i / FPS;
            let buf = branco;
            if (ints.some(([a, b]) => t >= a - 0.05 && t < b + 0.05)) {
              const ativo = await pag.evaluate(t => window.quadro(t), t);
              if (ativo) { buf = await foto(); if (buf[25] !== 6) throw new Error('quadro sem transparência'); }
            }
            if (!entrada.write(buf)) await new Promise(ok => entrada.once('drain', ok));
            prog(i / total, 'Renderizando');
          }
        } catch (e) { if (!morto) { falha = e; proc.kill(); } }
        entrada.end();
      },
    }).catch(e => { throw falha ? new Error('Erro desenhando os gráficos: ' + falha.message) : e; });
  } finally { await fechar(); }
  return { saida, duracao: dur };
}
