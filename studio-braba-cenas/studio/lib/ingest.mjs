import fs from 'node:fs';
import path from 'node:path';
import { ff, sondar } from './ff.mjs';
import { pasta, arq, slug, salvar, listar, carregar } from './projeto.mjs';

const EXT_V = /\.(mp4|mov|m4v|webm|mkv|avi)$/i, EXT_I = /\.(jpe?g|png|webp|bmp)$/i;
export const ehVideo = f => EXT_V.test(f);
export const ehImagem = f => EXT_I.test(f);
export const ehMidia = f => ehVideo(f) || ehImagem(f);

// Tratamento de voz: tira o grave de fundo e nivela o volume (padrão de redes sociais, -16 LUFS).
export const FILTRO_VOZ = 'highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000';

// Ordem de montagem: pelo primeiro número do nome ("imagem 1", "video 1", "imagem 3"…); empate = ordem alfabética.
export function ordenar(arquivos) {
  const num = f => { const m = path.basename(f).match(/\d+/); return m ? +m[0] : Infinity; };
  return [...arquivos].sort((a, b) => num(a) - num(b) || path.basename(a).localeCompare(path.basename(b), 'pt', { numeric: true }));
}

// Junta vários vídeos e imagens num único vídeo-base, todos no mesmo formato e volume.
// Cada fonte é um caminho de arquivo, ou { vazio: true, dur } para uma cena só de texto (fundo escuro).
const FORMATOS = { '9:16': [1080, 1920], '16:9': [1920, 1080], '1:1': [1080, 1080], '4:5': [1080, 1350] };
async function montar(fontes, dir, { foto, log, duracoes = {}, formato }) {
  const infos = fontes.map(f => typeof f === 'string' ? { f, imagem: ehImagem(f), ...sondar(f) } : { ...f, temVideo: true });
  for (const x of infos) if (!x.temVideo) throw new Error(`Não consegui ler "${path.basename(x.f)}". Se for foto HEIC do iPhone, converta para JPG.`);
  const ref = infos.find(x => !x.imagem && !x.vazio) || infos.find(x => !x.vazio);
  let W, H;
  if (FORMATOS[formato]) [W, H] = FORMATOS[formato];
  else if (ref) { const k = 1080 / Math.min(ref.largura, ref.altura), par = x => Math.round(x * k / 2) * 2; W = par(ref.largura); H = par(ref.altura); }
  else [W, H] = FORMATOS['9:16'];
  const partes = path.join(dir, '.partes');
  fs.mkdirSync(partes, { recursive: true });
  const clipes = [];
  let pos = 0;
  for (let i = 0; i < infos.length; i++) {
    const x = infos[i], nomeArq = x.vazio ? `(cena ${i + 1}: só texto)` : path.basename(x.f);
    log(`Preparando ${i + 1}/${infos.length}: ${nomeArq}`);
    const saidaP = path.join(partes, `p${String(i).padStart(3, '0')}.mp4`);
    const comum = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-video_track_timescale', '15360', '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
      '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2'];
    if (x.vazio) {
      const d = Math.max(1, +x.dur || foto);
      await ff(['-f', 'lavfi', '-t', String(d), '-i', `color=c=0x0d0b12:s=${W}x${H}:r=30`, '-f', 'lavfi', '-t', String(d), '-i', 'anullsrc=r=48000:cl=stereo', '-vf', 'format=yuv420p', '-shortest', ...comum, saidaP]);
      const dd = Math.round(sondar(saidaP).duracao * 30) / 30;
      clipes.push({ nome: nomeArq, tipo: 'texto', mudo: true, start: Math.round(pos * 1000) / 1000, end: Math.round((pos + dd) * 1000) / 1000 });
      pos += dd; continue;
    }
    const igual = Math.abs(x.largura / x.altura - W / H) < 0.03;
    const encaixe = igual ? `scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H}`
      : `split[a][b];[a]scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H},boxblur=24:4[bg];[b]scale=${W}:${H}:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2`;
    const saida = path.join(partes, `p${String(i).padStart(3, '0')}.mp4`);
    const mudo = x.imagem || !x.temAudio;
    const entrada = x.imagem ? ['-loop', '1', '-framerate', '30', '-t', String(Math.max(0.5, +duracoes[nomeArq] || foto)), '-i', x.f] : ['-i', x.f];
    if (mudo) entrada.push('-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo');
    await ff([...entrada, '-map', '0:v:0', '-map', mudo ? '1:a:0' : '0:a:0', '-vf', `fps=30,${encaixe},setsar=1,format=yuv420p`,
      '-af', mudo ? 'anull' : FILTRO_VOZ + ',apad', '-shortest', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-video_track_timescale', '15360',
      '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', // todos os clipes iguais: evita o ffmpeg reiniciar os filtros no meio
     
      '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', saida]);
    const d = Math.round(sondar(saida).duracao * 30) / 30;
    clipes.push({ nome: nomeArq, tipo: x.imagem ? 'imagem' : 'video', mudo, start: Math.round(pos * 1000) / 1000, end: Math.round((pos + d) * 1000) / 1000 });
    pos += d;
  }
  log('Juntando tudo…');
  const lista = path.join(partes, 'lista.txt');
  fs.writeFileSync(lista, clipes.map((_, i) => `file 'p${String(i).padStart(3, '0')}.mp4'`).join('\n'));
  await ff(['-f', 'concat', '-safe', '0', '-i', lista, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', path.join(dir, 'original.mp4')]);
  fs.rmSync(partes, { recursive: true, force: true });
  return clipes;
}

// Cria o projeto a partir de um vídeo, ou de vários vídeos/imagens em sequência.
export async function criarProjeto(fontes, { nome, foto = 4, log = () => {}, duracoes, formato } = {}) {
  fontes = [].concat(fontes);
  for (const f of fontes) if (typeof f === 'string' && !fs.existsSync(f)) throw new Error('Arquivo não encontrado: ' + f);
  if (!fontes.length) throw new Error('Nenhum vídeo ou imagem para montar.');
  const unico = fontes.length === 1 && typeof fontes[0] === 'string' && ehVideo(fontes[0]) && !FORMATOS[formato];
  const primeiro = fontes.find(f => typeof f === 'string') || 'video.mp4';
  let base = slug(nome || path.basename(primeiro)), n = base, i = 2;
  while (listar().includes(n)) n = `${base}-${i++}`;
  const dir = pasta(n);
  fs.mkdirSync(path.join(dir, 'midia'), { recursive: true });
  let original, clipes = null;
  if (unico) {
    if (!sondar(fontes[0]).temVideo) throw new Error('Esse arquivo não tem faixa de vídeo.');
    original = 'original' + (path.extname(fontes[0]).toLowerCase() || '.mp4');
    log('Copiando o vídeo…');
    fs.copyFileSync(fontes[0], path.join(dir, original));
  } else {
    original = 'original.mp4';
    clipes = await montar(fontes, dir, { foto, log, duracoes, formato });
  }
  const info = sondar(path.join(dir, original));
  const ext = path.extname(primeiro);

  // tamanho final: lado menor = 1080 (dimensões pares)
  const menor = Math.min(info.largura, info.altura);
  const k = 1080 / menor;
  const par = x => Math.round(x * k / 2) * 2;
  const largura = par(info.largura), altura = par(info.altura);

  log('Gerando versão leve para o preview…');
  const pv = info.altura >= info.largura ? 'scale=540:-2' : 'scale=-2:540';
  await ff(['-i', path.join(dir, original), '-vf', `fps=30,${pv},format=yuv420p`, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '25', '-g', '15',
    ...(info.temAudio ? [...(clipes ? [] : ['-af', FILTRO_VOZ]), '-c:a', 'aac', '-b:a', '112k', '-ac', '2', '-ar', '48000'] : ['-an']), '-movflags', '+faststart', path.join(dir, 'proxy.mp4')]);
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
    nome: n, titulo: nome || path.basename(primeiro, ext), fase: 1, status: 'preparando', original,
    duracao, largura, altura, temAudio: info.temAudio, audioTratado: !!clipes,
    thumbs: { n: nThumbs, passo, w: tw, h: th },
    cortes: [], overlays: [], zooms: [], notas: [], css: '',
  };
  if (clipes) { clipes[clipes.length - 1].end = duracao; proj.clipes = clipes; }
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
  const mudos = (carregar(nome).clipes || []).filter(c => c.mudo).map(c => [c.start, c.end]);
  const semMudos = (s, e) => { let partes = [[s, e]]; for (const [a, b] of mudos) partes = partes.flatMap(([x, y]) => b <= x || a >= y ? [[x, y]] : [[x, Math.max(x, a)], [Math.min(y, b), y]].filter(([p, q]) => q - p > 0.01)); return partes; };
  const out = [];
  let ini = -1;
  for (let i = 0; i <= r.length; i++) {
    const quieto = i < r.length && r[i] <= limiar;
    if (quieto && ini < 0) ini = i;
    if (!quieto && ini >= 0) {
      const s = ini / onda.pps, e = i / onda.pps;
      for (const [a, b] of semMudos(s, e)) if (b - a >= minimo) out.push({ start: a, end: b });
      ini = -1;
    }
  }
  return out;
}
