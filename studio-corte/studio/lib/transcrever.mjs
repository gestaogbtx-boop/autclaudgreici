import fs from 'node:fs';
import path from 'node:path';
import { ff } from './ff.mjs';
import { arq, lerEnv, RAIZ } from './projeto.mjs';

const MODELOS = {
  rapido: 'onnx-community/whisper-base_timestamped',
  padrao: 'onnx-community/whisper-small_timestamped',
  preciso: 'onnx-community/whisper-large-v3-turbo_timestamped',
};

// Transcreve o projeto com tempo por palavra. Local por padrão (sem chave, sem custo).
// Se existir GROQ_API_KEY ou OPENAI_API_KEY no arquivo .env, usa a nuvem (mais rápido e preciso).
export async function transcrever(nome, { idioma = 'portuguese', modelo = 'padrao', log = () => {} } = {}) {
  lerEnv();
  const origem = arq(nome, 'proxy.mp4');
  let palavras, usado;
  if (process.env.GROQ_API_KEY || process.env.OPENAI_API_KEY) {
    ({ palavras, usado } = await viaApi(origem, idioma, log));
  } else {
    ({ palavras, usado } = await local(origem, idioma, modelo, log));
  }
  palavras = limpar(palavras);
  fs.writeFileSync(arq(nome, 'transcricao.json'), JSON.stringify({ modelo: usado, idioma, palavras }));
  return palavras;
}

function limpar(ps) {
  const out = [];
  let ultimo = 0;
  for (const p of ps) {
    let [s, e] = p.t;
    if (!isFinite(s)) s = ultimo;
    if (!isFinite(e) || e <= s) e = s + 0.2;
    if (s < ultimo - 0.5) continue; // repetição de emenda entre blocos
    const w = String(p.w).trim();
    if (!w || !/[\p{L}\p{N}]/u.test(w)) continue;
    out.push({ i: out.length, t: [Math.round(s * 100) / 100, Math.round(e * 100) / 100], w });
    ultimo = e;
  }
  return out;
}

async function local(origem, idioma, modelo, log) {
  const id = MODELOS[modelo] || modelo;
  log(`Transcrevendo no seu computador (${id.split('/').pop()})… na primeira vez ele baixa o modelo de voz.`);
  const { pipeline, env } = await import('@huggingface/transformers');
  env.cacheDir = path.join(RAIZ, 'studio', '.modelos');
  const pcm = await ff(['-i', origem, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], { capture: true });
  const audio = new Float32Array(pcm.buffer.slice(pcm.byteOffset, pcm.byteOffset + pcm.byteLength));
  let ultimoPct = -1;
  const asr = await pipeline('automatic-speech-recognition', id, {
    dtype: { encoder_model: 'fp32', decoder_model_merged: 'q8' },
    progress_callback: p => {
      if (p.status === 'progress' && /encoder_model/.test(p.file || '')) {
        const pct = Math.floor((p.progress || 0) / 20) * 20;
        if (pct !== ultimoPct) { ultimoPct = pct; log(`  baixando modelo ${pct}%`); }
      }
    },
  });
  const r = await asr(audio, { language: idioma, task: 'transcribe', return_timestamps: 'word', chunk_length_s: 30, stride_length_s: 5 });
  return { usado: id, palavras: (r.chunks || []).map(c => ({ w: c.text, t: [c.timestamp[0], c.timestamp[1] ?? c.timestamp[0] + 0.2] })) };
}

async function viaApi(origem, idioma, log) {
  const groq = !!process.env.GROQ_API_KEY;
  const url = groq ? 'https://api.groq.com/openai/v1/audio/transcriptions' : 'https://api.openai.com/v1/audio/transcriptions';
  const modelo = groq ? 'whisper-large-v3' : 'whisper-1';
  log(`Transcrevendo na nuvem (${groq ? 'Groq' : 'OpenAI'})…`);
  const mp3 = await ff(['-i', origem, '-ac', '1', '-ar', '16000', '-b:a', '48k', '-f', 'mp3', '-'], { capture: true });
  const fd = new FormData();
  fd.append('file', new Blob([mp3], { type: 'audio/mpeg' }), 'audio.mp3');
  fd.append('model', modelo);
  fd.append('language', { portuguese: 'pt', english: 'en', spanish: 'es' }[idioma] || 'pt');
  fd.append('response_format', 'verbose_json');
  fd.append('timestamp_granularities[]', 'word');
  const r = await fetch(url, { method: 'POST', headers: { Authorization: 'Bearer ' + (process.env.GROQ_API_KEY || process.env.OPENAI_API_KEY) }, body: fd });
  if (!r.ok) throw new Error('Transcrição na nuvem falhou: ' + r.status + ' ' + (await r.text()).slice(0, 300));
  const j = await r.json();
  return { usado: modelo, palavras: (j.words || []).map(w => ({ w: w.word, t: [w.start, w.end] })) };
}

// Texto compacto para o Claude ler: frases com tempo e as pausas entre elas.
export function textoDaTranscricao(palavras, sil = []) {
  const linhas = [];
  let atual = [];
  const fecha = () => {
    if (!atual.length) return;
    linhas.push(`[${atual[0].t[0].toFixed(2)}–${atual[atual.length - 1].t[1].toFixed(2)}] ${atual.map(p => p.w).join(' ')}`);
    atual = [];
  };
  for (let i = 0; i < palavras.length; i++) {
    const p = palavras[i], ant = palavras[i - 1];
    if (ant) {
      const pausa = p.t[0] - ant.t[1];
      if (pausa >= 0.6) { fecha(); linhas.push(`      … pausa de ${pausa.toFixed(1)}s (${ant.t[1].toFixed(2)}–${p.t[0].toFixed(2)})`); }
      else if (/[.!?…]$/.test(ant.w) || atual.length >= 16) fecha();
    }
    atual.push(p);
  }
  fecha();
  return linhas.join('\n');
}
