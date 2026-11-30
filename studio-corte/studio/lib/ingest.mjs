import fs from 'node:fs';
import path from 'node:path';
import { ff, sondar } from './ff.mjs';
import { pasta, arq, slug, salvar, listar } from './projeto.mjs';

// Cria o projeto a partir de um vídeo: cópia, proxy leve, miniaturas e waveform.
export async function criarProjeto(video, { nome, log = () => {} } = {}) {
  if (!fs.existsSync(video)) throw new Error('Vídeo não encontrado: ' + video);
  const info = sondar(video);
  if (!info.temVideo) throw new Error('Esse arquivo não tem faixa de vídeo.');
  let base = slug(nome || path.basename(video)), n = base, i = 2;
  while (listar().includes(n)) n = `${base}-${i++}`;
  const dir = pasta(n);
  fs.mkdirSync(path.join(dir, 'midia'), { recursive: true });
  const ext = path.extname(video).toLowerCase() || '.mp4';
  const original = 'original' + ext;
  log('Copiando o vídeo…');
  fs.copyFileSync(video, path.join(dir, original));

  // tamanho final: lado menor = 1080 (dimensões pares)
  const menor = Math.min(info.largura, info.altura);
  const k = 1080 / menor;
  const par = x => Math.round(x * k / 2) * 2;
  const largura = par(info.largura), altura = par(info.altura);

  log('Gerando versão leve para o preview…');
  const pv = info.altura >= info.largura ? 'scale=540:-2' : 'scale=-2:540';
  await ff(['-i', path.join(dir, original), '-vf', `fps=30,${pv},format=yuv420p`, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '25', '-g', '15',
    ...(info.temAudio ? ['-c:a', 'aac', '-b:a', '112k', '-ac', '2'] : ['-an']), '-movflags', '+faststart', path.join(dir, 'proxy.mp4')]);
  const duracao = sondar(path.join(dir, 'proxy.mp4')).duracao;

  log('Gerando miniaturas…');
  const nThumbs = Math.max(8, Math.min(120, Math.ceil(duracao / 1.5)));
  const passo = duracao / nThumbs;
  const th = 96, tw = Math.round(th * info.largura / info.altura / 2) * 2;
  await ff(['-i', path.join(dir, 'proxy.mp4'), '-vf', `fps=${(1 / passo).toFixed(5)},scale=${tw}:${th},tile=${nThumbs}x1`, '-frames:v', '1', '-q:v', '5', path.join(dir, 'thumbs.jpg')]);

  let onda = { pps: 50, picos: [], rms: [] };
  if (info.temAudio) {
    log('Lendo o áudio…');
    const pcm = await ff(['-i', path.join(dir, 'proxy.mp4'), '-ac', '1', '-ar', '8000', '-f', 's16le', '-'], { capture: true });
    const am = new Int16Array(pcm.buffer, pcm.byteOffset, Math.floor(pcm.byteLength / 2));
    const bloco = 160; // 8000/50
    for (let i = 0; i + bloco <= am.length; i += bloco) {
      let pico = 0, soma = 0;
      for (let j = 0; j < bloco; j++) { const v = Math.abs(am[i + j]); if (v > pico) pico = v; soma += v * v; }
      onda.picos.push(Math.min(255, Math.round(pico / 128)));
      onda.rms.push(Math.min(255, Math.round(Math.sqrt(soma / bloco) / 64)));
    }
  }
  fs.writeFileSync(path.join(dir, 'onda.json'), JSON.stringify(onda));

  const proj = {
    nome: n, titulo: nome || path.basename(video, ext), fase: 1, status: 'preparando', original,
    duracao, largura, altura, temAudio: info.temAudio,
    thumbs: { n: nThumbs, passo, w: tw, h: th },
    cortes: [], overlays: [], zooms: [], notas: [], css: '',
  };
  salvar(n, proj);
  return n;
}

// Acha os silêncios pela energia do áudio. Devolve [{start,end}] em segundos.
export function silencios(nome, { minimo = 0.3 } = {}) {
  const onda = JSON.parse(fs.readFileSync(arq(nome, 'onda.json'), 'utf8'));
  const r = onda.rms;
  if (!r.length) return [];
  const ord = [...r].sort((a, b) => a - b);
  const piso = ord[Math.floor(ord.length * 0.1)], fala = ord[Math.floor(ord.length * 0.9)];
  const limiar = piso + Math.max(1.5, (fala - piso) * 0.12);
  const out = [];
  let ini = -1;
  for (let i = 0; i <= r.length; i++) {
    const quieto = i < r.length && r[i] <= limiar;
    if (quieto && ini < 0) ini = i;
    if (!quieto && ini >= 0) {
      const s = ini / onda.pps, e = i / onda.pps;
      if (e - s >= minimo) out.push({ start: s, end: e });
      ini = -1;
    }
  }
  return out;
}
