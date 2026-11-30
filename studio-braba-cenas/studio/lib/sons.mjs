// Efeitos sonoros do estúdio, sintetizados aqui mesmo (sem arquivos de terceiros, sem direitos autorais).
import fs from 'node:fs';
import path from 'node:path';
import { RAIZ } from './projeto.mjs';

export const PASTA_SONS = path.join(RAIZ, 'studio', 'public', 'sons');
const SR = 44100;
const env = (t, a, d) => Math.min(1, t / a) * Math.exp(-Math.max(0, t - a) / d);
function semente(s) { return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296 * 2 - 1; }

// ruído filtrado com frequência de corte variável (dá o "vuuush")
function varredura(dur, f0, f1, forma) {
  const n = Math.floor(dur * SR), out = new Float32Array(n), r = semente(7);
  let lp = 0, lp2 = 0;
  for (let i = 0; i < n; i++) {
    const k = i / n, fc = f0 * Math.pow(f1 / f0, k), a = 1 - Math.exp(-2 * Math.PI * fc / SR);
    lp += a * (r() - lp); lp2 += a * (lp - lp2);
    out[i] = (lp - lp2 * 0.6) * forma(k) * 3;
  }
  return out;
}
function tom(dur, fn) { const n = Math.floor(dur * SR), out = new Float32Array(n); for (let i = 0; i < n; i++) out[i] = fn(i / SR, i / n); return out; }
const sino = (t, f, d) => (Math.sin(2 * Math.PI * f * t) + 0.5 * Math.sin(2 * Math.PI * f * 2.01 * t) + 0.25 * Math.sin(2 * Math.PI * f * 3.02 * t)) * env(t, 0.003, d) * 0.5;
function somar(dur, partes) { const out = new Float32Array(Math.floor(dur * SR)); for (const [ini, buf] of partes) { const o = Math.floor(ini * SR); for (let i = 0; i < buf.length && o + i < out.length; i++) out[o + i] += buf[i]; } return out; }

export const SONS = {
  whoosh: { nome: 'Whoosh', desc: 'Vento rápido — entrada de texto, troca de cena', gera: () => varredura(0.55, 300, 5000, k => Math.sin(Math.PI * k) ** 2) },
  swish: { nome: 'Swish curto', desc: 'Passada rápida — elemento entrando de lado', gera: () => varredura(0.22, 1200, 7000, k => Math.sin(Math.PI * k) ** 1.5) },
  pop: { nome: 'Pop', desc: 'Estalo suave — palavra ou ícone aparecendo', gera: () => tom(0.14, t => Math.sin(2 * Math.PI * (220 + 520 * Math.exp(-t * 38)) * t) * env(t, 0.002, 0.035) * 0.9) },
  clique: { nome: 'Clique', desc: 'Clique de botão/mouse', gera: () => { const r = semente(3); return tom(0.05, t => (r() * 0.6 + Math.sin(2 * Math.PI * 2400 * t)) * env(t, 0.0005, 0.006) * 0.7); } },
  ding: { nome: 'Ding', desc: 'Sininho — dica, item marcado, acerto', gera: () => tom(1.0, t => sino(t, 1318.5, 0.28)) },
  sucesso: { nome: 'Sucesso', desc: 'Três notas subindo — resultado, conquista', gera: () => somar(1.3, [[0, tom(0.9, t => sino(t, 783.99, 0.2))], [0.11, tom(0.9, t => sino(t, 987.77, 0.2))], [0.22, tom(1.0, t => sino(t, 1318.5, 0.3))]]) },
  impacto: { nome: 'Impacto', desc: 'Batida grave — frase forte, número grande, carimbo', gera: () => { const r = semente(11); let lp = 0; return tom(0.7, t => { lp += 0.08 * (r() - lp); return (Math.sin(2 * Math.PI * (42 + 90 * Math.exp(-t * 22)) * t) * env(t, 0.002, 0.16) + lp * env(t, 0.001, 0.03) * 2.5) * 0.95; }); } },
  subida: { nome: 'Subida (riser)', desc: 'Tensão crescendo antes de uma revelação', gera: () => { const v = varredura(1.2, 400, 9000, k => k ** 2.2); const s = tom(1.2, (t, k) => Math.sin(2 * Math.PI * (180 * t + 420 * t * t)) * k ** 2 * 0.25); return v.map((x, i) => x * 0.8 + s[i]); } },
  caixa: { nome: 'Caixa registradora', desc: 'Cha-ching — dinheiro, venda, preço', gera: () => somar(1.0, [[0, tom(0.25, t => sino(t, 2093, 0.05))], [0.09, tom(0.9, t => sino(t, 2637, 0.22) + sino(t, 3136, 0.2) * 0.6)]]) },
  teclado: { nome: 'Digitação', desc: 'Teclas — texto sendo escrito', gera: () => { const r = semente(5); const tecla = () => tom(0.04, t => (r() * 0.7 + Math.sin(2 * Math.PI * 1700 * t) * 0.5) * env(t, 0.0005, 0.007) * 0.6); return somar(0.8, [0, 0.09, 0.17, 0.28, 0.36, 0.47, 0.55, 0.66].map(x => [x, tecla()])); } },
  camera: { nome: 'Clique de câmera', desc: 'Obturador — foto, print, flash', gera: () => { const r = semente(9); const c = d => tom(d, t => r() * env(t, 0.0005, d / 4) * 0.8); return somar(0.25, [[0, c(0.05)], [0.09, c(0.08)]]); } },
  notificacao: { nome: 'Notificação', desc: 'Duas notas — mensagem, curtida, alerta', gera: () => somar(0.7, [[0, tom(0.3, t => sino(t, 880, 0.08))], [0.13, tom(0.55, t => sino(t, 1174.7, 0.16))]]) },
};

function wav(amostras) {
  let pico = 0; for (const v of amostras) pico = Math.max(pico, Math.abs(v));
  const g = pico > 0 ? 0.89 / pico : 1, b = Buffer.alloc(44 + amostras.length * 2);
  b.write('RIFF', 0); b.writeUInt32LE(36 + amostras.length * 2, 4); b.write('WAVEfmt ', 8); b.writeUInt32LE(16, 16); b.writeUInt16LE(1, 20); b.writeUInt16LE(1, 22);
  b.writeUInt32LE(SR, 24); b.writeUInt32LE(SR * 2, 28); b.writeUInt16LE(2, 32); b.writeUInt16LE(16, 34); b.write('data', 36); b.writeUInt32LE(amostras.length * 2, 40);
  for (let i = 0; i < amostras.length; i++) b.writeInt16LE(Math.round(Math.max(-1, Math.min(1, amostras[i] * g)) * 32767), 44 + i * 2);
  return b;
}

// Cria os arquivos .wav se ainda não existirem.
export function garantirSons() {
  fs.mkdirSync(PASTA_SONS, { recursive: true });
  for (const [id, s] of Object.entries(SONS)) { const f = path.join(PASTA_SONS, id + '.wav'); if (!fs.existsSync(f)) fs.writeFileSync(f, wav(s.gera())); }
}
export const arquivoDoSom = id => path.join(PASTA_SONS, id + '.wav');
