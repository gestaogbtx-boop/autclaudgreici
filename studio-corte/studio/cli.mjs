#!/usr/bin/env node
// Comandos do estúdio (o Claude usa estes comandos; você não precisa decorar nada).
import fs from 'node:fs';
import path from 'node:path';
import { RAIZ, ENTRADA, listar, resolver, carregar, carregarPalavras, salvar, arq, pasta } from './lib/projeto.mjs';
import { segmentosMantidos, duracaoSaida, fmt } from './public/tempo.js';

const [, , cmd, ...resto] = process.argv;
const flags = {}, args = [];
for (let i = 0; i < resto.length; i++) {
  if (resto[i].startsWith('--')) { const k = resto[i].slice(2); const v = resto[i + 1] && !resto[i + 1].startsWith('--') ? resto[++i] : true; flags[k] = v; }
  else args.push(resto[i]);
}
const log = s => console.log(s);

function resumo(nome) {
  const p = carregar(nome), segs = segmentosMantidos(p), out = duracaoSaida(segs);
  const ativos = p.cortes.filter(c => c.ativo);
  const pend = p.notas.filter(n => !n.feita);
  return [
    `Projeto: ${nome}  (${p.largura}×${p.altura})`,
    `Fase ${p.fase} — ${p.status}`,
    `Duração: ${fmt(p.duracao, 1)} original → ${fmt(out, 1)} final (${ativos.length} cortes ativos, ${p.cortes.length - ativos.length} desligados)`,
    `Gráficos: ${p.overlays.length} · Zooms: ${p.zooms.length} · Legendas: ${p.legendas.ativo ? p.legendas.estilo : 'desligadas'} · Notas pendentes: ${pend.length}`,
    `Pasta: ${path.relative(RAIZ, pasta(nome))}`,
  ].join('\n');
}

// Usa os silêncios do áudio para acertar o começo/fim das palavras (o Whisper costuma esticar o fim).
function ajustarPalavras(palavras, sil) {
  for (const s of sil) for (const p of palavras) {
    if (p.t[1] < s.start) continue;
    if (p.t[0] > s.end) break;
    if (s.start > p.t[0] + 0.08 && s.start < p.t[1]) p.t[1] = Math.round(s.start * 100) / 100;
    else if (p.t[0] >= s.start && p.t[0] < s.end - 0.06 && p.t[1] > s.end) p.t[0] = Math.round((s.end - 0.05) * 100) / 100;
  }
  return palavras;
}

async function cortesAuto(nome, { pausa = 0.6, margem = 0.15 } = {}) {
  const { silencios } = await import('./lib/ingest.mjs');
  const p = carregar(nome);
  const sil = silencios(nome, { minimo: pausa });
  const novos = [];
  for (const s of sil) {
    const ini = s.start < 0.05 ? 0 : s.start + margem;
    const fim = s.end > p.duracao - 0.05 ? p.duracao : s.end - margem;
    if (fim - ini >= 0.15) novos.push({ start: ini, end: fim, motivo: 'silêncio' });
  }
  p.cortes = [...p.cortes.filter(c => c.motivo !== 'silêncio'), ...novos];
  salvar(nome, p);
  return novos.length;
}

const comandos = {
  async preparar() {
    const { ffmpegPath, chromePath } = await import('./lib/ff.mjs');
    let ok = true;
    const v = +process.versions.node.split('.')[0];
    log(`${v >= 20 ? '✓' : '✗'} Node ${process.versions.node}${v >= 20 ? '' : ' — precisa da versão 20 ou mais nova (nodejs.org)'}`); if (v < 20) ok = false;
    try { log('✓ ffmpeg: ' + ffmpegPath()); } catch (e) { log('✗ ' + e.message); ok = false; }
    const c = chromePath();
    log(c ? '✓ Navegador para exportar: ' + c : '✗ Chrome/Edge não encontrado — instale o Google Chrome para exportar vídeos com gráficos');
    if (!c) ok = false;
    try { await import('@huggingface/transformers'); log('✓ Transcrição local instalada'); } catch { log('✗ Dependências faltando — rode: npm install'); ok = false; }
    fs.mkdirSync(ENTRADA, { recursive: true });
    log(ok ? '\nTudo pronto. Coloque um vídeo na pasta "entrada" ou arraste para o estúdio.' : '\nCorrija os itens com ✗ e rode de novo.');
    process.exitCode = ok ? 0 : 1;
  },

  async novo() {
    let video = args[0];
    if (!video) {
      const vs = fs.existsSync(ENTRADA) ? fs.readdirSync(ENTRADA).filter(f => /\.(mp4|mov|m4v|webm|mkv)$/i.test(f)).map(f => ({ f, m: fs.statSync(path.join(ENTRADA, f)).mtimeMs })).sort((a, b) => b.m - a.m) : [];
      if (!vs.length) throw new Error('Passe o caminho do vídeo ou coloque um arquivo na pasta "entrada".');
      video = path.join(ENTRADA, vs[0].f);
    }
    const { criarProjeto, silencios } = await import('./lib/ingest.mjs');
    const nome = await criarProjeto(path.resolve(video), { nome: typeof flags.nome === 'string' ? flags.nome : undefined, log });
    let p = carregar(nome);
    if (p.temAudio && !flags['sem-transcricao']) {
      const { transcrever, textoDaTranscricao } = await import('./lib/transcrever.mjs');
      p.status = 'transcrevendo'; salvar(nome, p);
      const palavras = ajustarPalavras(await transcrever(nome, { idioma: flags.idioma || 'portuguese', modelo: flags.modelo || 'padrao', log }), silencios(nome, { minimo: 0.25 }));
      const t = JSON.parse(fs.readFileSync(arq(nome, 'transcricao.json'), 'utf8')); t.palavras = palavras;
      fs.writeFileSync(arq(nome, 'transcricao.json'), JSON.stringify(t));
      fs.writeFileSync(arq(nome, 'transcricao.txt'), textoDaTranscricao(palavras));
      log(`Transcrição pronta: ${palavras.length} palavras.`);
    }
    const n = p.temAudio ? await cortesAuto(nome) : 0;
    p = carregar(nome);
    p.status = 'cortes de silêncio prontos — falta a análise do Claude';
    salvar(nome, p);
    log(`\n${n} silêncios marcados para corte.\n` + resumo(nome));
    if (fs.existsSync(arq(nome, "transcricao.txt"))) log(`\nPróximo passo: ler projetos/${nome}/transcricao.txt e marcar erros/repetições.`);
  },

  async transcrever() {
    const nome = resolver(args[0]);
    const { transcrever, textoDaTranscricao } = await import('./lib/transcrever.mjs');
    const { silencios } = await import('./lib/ingest.mjs');
    const palavras = ajustarPalavras(await transcrever(nome, { idioma: flags.idioma || 'portuguese', modelo: flags.modelo || 'padrao', log }), silencios(nome, { minimo: 0.25 }));
    const t = JSON.parse(fs.readFileSync(arq(nome, 'transcricao.json'), 'utf8')); t.palavras = palavras;
    fs.writeFileSync(arq(nome, 'transcricao.json'), JSON.stringify(t));
    fs.writeFileSync(arq(nome, 'transcricao.txt'), textoDaTranscricao(palavras));
    log(`Transcrição refeita: ${palavras.length} palavras.`);
  },

  // Mostra a fala com tempos. --final mostra só o que sobrou depois dos cortes.
  async transcricao() {
    const nome = resolver(args[0]);
    const { textoDaTranscricao } = await import('./lib/transcrever.mjs');
    let ps = carregarPalavras(nome);
    if (flags.final) {
      const segs = segmentosMantidos(carregar(nome));
      ps = ps.filter(p => { const m = (p.t[0] + p.t[1]) / 2; return segs.some(g => m >= g.start && m < g.end); });
    }
    log(textoDaTranscricao(ps));
  },

  // Palavra por palavra num intervalo: palavras <projeto> <inicio> <fim>
  palavras() {
    const nome = resolver(args.length >= 3 ? args[0] : undefined);
    const [a, b] = args.slice(-2).map(Number);
    for (const p of carregarPalavras(nome)) if (p.t[1] >= a && p.t[0] <= b) log(`#${p.i}\t${p.t[0].toFixed(2)}\t${p.t[1].toFixed(2)}\t${p.w}`);
  },

  async 'cortes-auto'() {
    const nome = resolver(args[0]);
    const n = await cortesAuto(nome, { pausa: +(flags.pausa || 0.6), margem: +(flags.margem || 0.15) });
    log(`${n} silêncios marcados.\n` + resumo(nome));
  },

  cortes() {
    const nome = resolver(args[0]);
    for (const c of carregar(nome).cortes) log(`${c.id}\t${c.start.toFixed(2)}–${c.end.toFixed(2)}\t${(c.end - c.start).toFixed(2)}s\t${c.ativo ? 'ativo' : 'DESLIGADO'}\t${c.motivo}`);
  },

  // Aplica mudanças de um arquivo JSON (ou "-" para ler da entrada padrão).
  aplicar() {
    const arqJson = args[args.length - 1];
    const nome = resolver(args.length >= 2 ? args[0] : undefined);
    const m = JSON.parse(arqJson === '-' ? fs.readFileSync(0, 'utf8') : fs.readFileSync(arqJson, 'utf8'));
    const p = carregar(nome);
    const fora = (lista, ids) => lista.filter(x => !ids.includes(x.id));
    const upsert = (lista, novos) => { for (const n of novos) { const i = n.id ? lista.findIndex(x => x.id === n.id) : -1; if (i >= 0) lista[i] = { ...lista[i], ...n }; else lista.push(n); } return lista; };
    if (m.cortes) p.cortes = m.cortes;
    if (m.removerCortes) p.cortes = fora(p.cortes, m.removerCortes);
    if (m.adicionarCortes) p.cortes = upsert(p.cortes, m.adicionarCortes);
    if (m.overlays) p.overlays = m.overlays;
    if (m.removerOverlays) p.overlays = fora(p.overlays, m.removerOverlays);
    if (m.adicionarOverlays) p.overlays = upsert(p.overlays, m.adicionarOverlays);
    if (m.zooms) p.zooms = m.zooms;
    if (m.removerZooms) p.zooms = fora(p.zooms, m.removerZooms);
    if (m.adicionarZooms) p.zooms = upsert(p.zooms, m.adicionarZooms);
    if (m.legendas) p.legendas = { ...p.legendas, ...m.legendas };
    if (typeof m.css === 'string') p.css = m.css;
    if ('musica' in m) p.musica = m.musica;
    if (m.titulo) p.titulo = m.titulo;
    if (m.fase) p.fase = m.fase;
    if (m.status) p.status = m.status;
    if (m.notasFeitas) for (const n of p.notas) if (m.notasFeitas === true || m.notasFeitas.includes(n.id)) n.feita = true;
    if (m.palavras) {
      const f = arq(nome, 'transcricao.json'), t = JSON.parse(fs.readFileSync(f, 'utf8'));
      for (const c of m.palavras) { const w = t.palavras.find(x => x.i === c.i); if (w) { if (c.w != null) w.w = c.w; if (c.oculta != null) w.oculta = c.oculta; } }
      fs.writeFileSync(f, JSON.stringify(t));
    }
    const avisos = salvar(nome, p);
    for (const a of avisos) log('aviso: ' + a);
    log(resumo(nome));
  },

  fase() {
    const nome = resolver(args.length >= 3 ? args[0] : undefined);
    const p = carregar(nome);
    p.fase = +args[args.length - 2]; p.status = args[args.length - 1];
    salvar(nome, p); log(resumo(nome));
  },

  notas() {
    const nome = resolver(args[0]);
    const p = carregar(nome);
    if (flags.limpar) { p.notas = p.notas.filter(n => !n.feita); salvar(nome, p); }
    const pend = p.notas.filter(n => !n.feita);
    if (!pend.length) return log('Nenhuma nota pendente.');
    for (const n of pend) log(`${n.id}\t${n.t.toFixed(2)}s\t${n.texto}`);
  },

  resumo() { log(resumo(resolver(args[0]))); },
  listar() { const l = listar(); log(l.length ? l.join('\n') : '(nenhum projeto)'); },

  // Foto de um instante com gráficos e legenda: frame <projeto> <segundos> [saida.png]
  async frame() {
    const nome = resolver(isNaN(+args[0]) ? args[0] : undefined);
    const resto = isNaN(+args[0]) ? args.slice(1) : args;
    const t = +resto[0];
    const { quadro } = await import('./lib/exportar.mjs');
    const saida = path.resolve(resto[1] || arq(nome, `frame-${t.toFixed(2)}.png`));
    await quadro(nome, t, saida);
    log(path.relative(RAIZ, saida));
  },

  async exportar() {
    const nome = resolver(args[0]);
    const { exportar } = await import('./lib/exportar.mjs');
    const t0 = Date.now();
    const r = await exportar(nome, { log, saida: typeof flags.saida === 'string' ? path.resolve(flags.saida) : undefined });
    const p = carregar(nome); p.fase = 3; p.status = 'vídeo final exportado'; salvar(nome, p);
    log(`Pronto em ${((Date.now() - t0) / 1000).toFixed(0)}s: ${path.relative(RAIZ, r.saida)} (${fmt(r.duracao, 1)})`);
  },
};

if (!comandos[cmd]) {
  log('Comandos: ' + Object.keys(comandos).join(', '));
  process.exit(cmd ? 1 : 0);
}
try { await comandos[cmd](); } catch (e) { console.error('Erro: ' + (e.message || e)); process.exit(1); }
