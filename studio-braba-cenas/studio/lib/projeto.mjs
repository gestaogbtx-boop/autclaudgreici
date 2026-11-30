import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

export const RAIZ = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
export const PROJETOS = path.join(RAIZ, 'projetos');
export const ENTRADA = path.join(RAIZ, 'entrada');

export function slug(s) {
  return String(s).normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase()
    .replace(/\.[a-z0-9]{2,4}$/i, '').replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 40) || 'video';
}

export const pasta = nome => path.join(PROJETOS, slug(nome));
export const arq = (nome, f) => path.join(pasta(nome), f);

export function listar() {
  if (!fs.existsSync(PROJETOS)) return [];
  return fs.readdirSync(PROJETOS).filter(n => fs.existsSync(path.join(PROJETOS, n, 'projeto.json')))
    .map(n => ({ nome: n, mtime: fs.statSync(path.join(PROJETOS, n, 'projeto.json')).mtimeMs }))
    .sort((a, b) => b.mtime - a.mtime).map(x => x.nome);
}

// Resolve o nome do projeto; sem nome, usa o mais recente.
export function resolver(nome) {
  const todos = listar();
  if (!nome) {
    if (!todos.length) throw new Error('Nenhum projeto ainda. Crie um com: node studio/cli.mjs novo <video>');
    return todos[0];
  }
  const s = slug(nome);
  if (todos.includes(s)) return s;
  const parecido = todos.find(n => n.includes(s));
  if (parecido) return parecido;
  throw new Error(`Projeto "${nome}" não existe. Projetos: ${todos.join(', ') || '(nenhum)'}`);
}

export function carregar(nome) {
  return JSON.parse(fs.readFileSync(arq(nome, 'projeto.json'), 'utf8'));
}

export function carregarPalavras(nome) {
  const f = arq(nome, 'transcricao.json');
  if (!fs.existsSync(f)) return [];
  return JSON.parse(fs.readFileSync(f, 'utf8')).palavras || [];
}

const r3 = x => Math.round(x * 1000) / 1000;
let _n = 0;
const novoId = p => p + Date.now().toString(36).slice(-4) + (_n++).toString(36);

// Limpa e valida o projeto. Devolve lista de avisos.
export function normalizar(proj) {
  const avisos = [];
  const dur = proj.duracao;
  const faixa = (o, tipo) => {
    o.start = r3(Math.max(0, Math.min(dur, +o.start)));
    o.end = r3(Math.max(0, Math.min(dur, +o.end)));
    if (!(o.end > o.start)) { avisos.push(`${tipo} ${o.id || ''} ignorado: fim (${o.end}) precisa ser maior que início (${o.start})`); return false; }
    return true;
  };
  proj.cortes = (proj.cortes || []).filter(c => faixa(c, 'corte')).map(c => ({ id: c.id || novoId('c'), start: c.start, end: c.end, motivo: c.motivo || '', ativo: c.ativo !== false }));
  proj.cortes.sort((a, b) => a.start - b.start);
  // junta cortes ativos sobrepostos
  const juntos = [];
  for (const c of proj.cortes) {
    const u = juntos[juntos.length - 1];
    if (u && u.ativo && c.ativo && c.start <= u.end + 0.001) {
      u.end = Math.max(u.end, c.end);
      if (c.motivo && !u.motivo.includes(c.motivo)) u.motivo = [u.motivo, c.motivo].filter(Boolean).join(' + ');
    } else juntos.push(c);
  }
  proj.cortes = juntos;
  proj.overlays = (proj.overlays || []).filter(o => faixa(o, 'overlay')).map(o => ({ ...o, id: o.id || novoId('v'), nome: o.nome || 'Gráfico', html: String(o.html || '') }));
  proj.overlays.sort((a, b) => a.start - b.start);
  for (const o of proj.overlays) if (!o.html.trim()) avisos.push(`overlay ${o.id} está sem html`);
  proj.zooms = (proj.zooms || []).filter(z => faixa(z, 'zoom')).map(z => ({ id: z.id || novoId('z'), start: z.start, end: z.end, escala: Math.max(1, Math.min(2.5, +z.escala || 1.15)), x: z.x ?? 0.5, y: z.y ?? 0.4, rampa: z.rampa ?? 0.25, ...(z.tremor ? { tremor: Math.max(0, Math.min(60, +z.tremor)) } : {}) }));
  proj.zooms.sort((a, b) => a.start - b.start);
  for (let i = 1; i < proj.zooms.length; i++) if (proj.zooms[i].start < proj.zooms[i - 1].end) {
    avisos.push(`zoom ${proj.zooms[i].id} sobrepunha o anterior; ajustei o início`);
    proj.zooms[i].start = proj.zooms[i - 1].end;
  }
  proj.zooms = proj.zooms.filter(z => z.end > z.start);
  proj.sons = (proj.sons || []).filter(x => x && x.som && isFinite(+x.t)).map(x => ({ id: x.id || novoId('s'), t: r3(Math.max(0, Math.min(dur, +x.t))), som: String(x.som), volume: Math.max(0, Math.min(1.5, x.volume ?? 0.7)) })).sort((a, b) => a.t - b.t);
  proj.notas = (proj.notas || []).map(n => ({ id: n.id || novoId('n'), t: r3(+n.t || 0), texto: String(n.texto || ''), feita: !!n.feita }));
  proj.legendas = { ativo: false, estilo: 'destaque', posicao: 70, tamanho: 76, cor: '#ffffff', destaque: '#ffd60a', maiusculas: true, maxPalavras: 3, maxLetras: 18, ...(proj.legendas || {}) };
  return avisos;
}

export function salvar(nome, proj) {
  const avisos = normalizar(proj);
  proj.rev = (proj.rev || 0) + 1;
  proj.atualizado = new Date().toISOString();
  const f = arq(nome, 'projeto.json');
  fs.writeFileSync(f + '.tmp', JSON.stringify(proj, null, 2));
  fs.renameSync(f + '.tmp', f);
  return avisos;
}

// Lê um .env simples da raiz (para chaves opcionais de transcrição).
export function lerEnv() {
  const f = path.join(RAIZ, '.env');
  if (!fs.existsSync(f)) return;
  for (const l of fs.readFileSync(f, 'utf8').split('\n')) {
    const m = l.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*?)\s*$/);
    if (m && !process.env[m[1]]) process.env[m[1]] = m[2].replace(/^["']|["']$/g, '');
  }
}
