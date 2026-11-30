import { spawn, spawnSync } from 'node:child_process';
import fs, { existsSync } from 'node:fs';
import { createRequire } from 'node:module';
import path from 'node:path';
import os from 'node:os';

const require = createRequire(import.meta.url);
let _ffmpeg;

export function ffmpegPath() {
  if (_ffmpeg) return _ffmpeg;
  const cands = [];
  if (process.env.FFMPEG_PATH) cands.push(process.env.FFMPEG_PATH);
  try { const p = require('ffmpeg-static'); if (p) cands.push(p); } catch {}
  cands.push('ffmpeg');
  for (const c of cands) {
    if (c !== 'ffmpeg' && !existsSync(c)) continue;
    const r = spawnSync(c, ['-version'], { encoding: 'utf8' });
    if (r.status === 0) return (_ffmpeg = c);
  }
  throw new Error('ffmpeg não encontrado. Rode "npm install" na pasta do estúdio (ele baixa o ffmpeg) ou instale o ffmpeg no sistema.');
}

// Roda o ffmpeg. onProgress recebe segundos processados.
export function ff(args, { onProgress, stdin, capture } = {}) {
  return new Promise((resolve, reject) => {
    const p = spawn(ffmpegPath(), ['-hide_banner', '-y', ...args], { stdio: [stdin ? 'pipe' : 'ignore', capture ? 'pipe' : 'ignore', 'pipe'] });
    let err = '';
    const chunks = [];
    p.stderr.on('data', d => {
      const s = d.toString();
      err = (err + s).slice(-6000);
      if (process.env.STUDIO_DEBUG) fs.appendFileSync(process.env.STUDIO_DEBUG, s);
      if (onProgress) {
        const m = [...s.matchAll(/time=(\d+):(\d+):(\d+\.\d+)/g)].pop();
        if (m) onProgress(+m[1] * 3600 + +m[2] * 60 + +m[3]);
      }
    });
    if (capture) p.stdout.on('data', d => chunks.push(d));
    p.on('error', reject);
    p.on('close', code => { return code === 0 ? resolve(capture ? Buffer.concat(chunks) : undefined)
      : reject(new Error('ffmpeg falhou (código ' + code + '):\n' + err.split('\n').slice(-12).join('\n'))); });
    if (stdin) stdin(p.stdin, p);
  });
}

// Lê duração, tamanho (já considerando rotação do celular), fps e se tem áudio.
export function sondar(arquivo) {
  const r = spawnSync(ffmpegPath(), ['-hide_banner', '-i', arquivo], { encoding: 'utf8' });
  const s = r.stderr || '';
  const d = s.match(/Duration: (\d+):(\d+):(\d+\.\d+)/);
  if (!d && !/Duration: N\/A/.test(s)) throw new Error('Não consegui ler o arquivo: ' + arquivo + '\n' + s.split('\n').slice(-4).join('\n'));
  const duracao = d ? +d[1] * 3600 + +d[2] * 60 + +d[3] : 0;
  const linhaV = s.split('\n').find(l => /Stream #.*Video:/.test(l) && !/attached pic/.test(l)) || '';
  const tam = linhaV.match(/, (\d{2,5})x(\d{2,5})/);
  let largura = tam ? +tam[1] : 0, altura = tam ? +tam[2] : 0;
  const rot = s.match(/rotation of (-?\d+(?:\.\d+)?) degrees/) || s.match(/rotate\s*:\s*(-?\d+)/);
  if (rot && Math.abs(Math.round(+rot[1])) % 180 === 90) [largura, altura] = [altura, largura];
  const fpsM = linhaV.match(/([\d.]+) fps/);
  return { duracao, largura, altura, fps: fpsM ? +fpsM[1] : 30, temVideo: !!tam, temAudio: /Stream #.*Audio:/.test(s) };
}

// Procura um Chrome/Edge instalado (usado só para desenhar os gráficos na exportação).
export function chromePath() {
  const env = process.env.CHROME_PATH;
  if (env && existsSync(env)) return env;
  const home = os.homedir();
  const lista = process.platform === 'darwin' ? [
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
    '/Applications/Brave Browser.app/Contents/MacOS/Brave Browser',
    '/Applications/Chromium.app/Contents/MacOS/Chromium',
    '/Applications/Arc.app/Contents/MacOS/Arc',
    home + '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  ] : process.platform === 'win32' ? [
    (process.env['PROGRAMFILES'] || 'C:\\Program Files') + '\\Google\\Chrome\\Application\\chrome.exe',
    (process.env['PROGRAMFILES(X86)'] || 'C:\\Program Files (x86)') + '\\Google\\Chrome\\Application\\chrome.exe',
    (process.env['LOCALAPPDATA'] || '') + '\\Google\\Chrome\\Application\\chrome.exe',
    (process.env['PROGRAMFILES(X86)'] || 'C:\\Program Files (x86)') + '\\Microsoft\\Edge\\Application\\msedge.exe',
    (process.env['PROGRAMFILES'] || 'C:\\Program Files') + '\\Microsoft\\Edge\\Application\\msedge.exe',
  ] : [
    '/usr/bin/google-chrome', '/usr/bin/google-chrome-stable', '/usr/bin/chromium', '/usr/bin/chromium-browser',
    '/snap/bin/chromium', '/opt/pw-browsers/chromium',
  ];
  for (const c of lista) if (c && existsSync(c)) return c;
  return null;
}
