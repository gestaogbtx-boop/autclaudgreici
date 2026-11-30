import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { spawn } from 'node:child_process';
import { RAIZ, PROJETOS, ENTRADA, listar, carregar, carregarPalavras, salvar, arq, pasta, slug } from './projeto.mjs';
import { ff } from './ff.mjs';
import { garantirSons } from './sons.mjs';

const PUB = path.join(RAIZ, 'studio', 'public');
const MIME = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.json': 'application/json; charset=utf-8',
  '.mp4': 'video/mp4', '.mov': 'video/quicktime', '.webm': 'video/webm', '.m4v': 'video/mp4', '.mp3': 'audio/mpeg', '.wav': 'audio/wav', '.m4a': 'audio/mp4',
  '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp', '.gif': 'image/gif', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.ttf': 'font/ttf', '.otf': 'font/otf' };

function arquivo(req, res, f, cache = false) {
  let st;
  try { st = fs.statSync(f); if (!st.isFile()) throw 0; } catch { res.writeHead(404); return res.end('não encontrado'); }
  const h = { 'Content-Type': MIME[path.extname(f).toLowerCase()] || 'application/octet-stream', 'Accept-Ranges': 'bytes', 'Cache-Control': cache ? 'max-age=3600' : 'no-cache' };
  const r = /bytes=(\d*)-(\d*)/.exec(req.headers.range || '');
  if (r) {
    let ini = r[1] ? +r[1] : 0, fim = r[2] ? +r[2] : st.size - 1;
    if (!r[1] && r[2]) { ini = st.size - +r[2]; fim = st.size - 1; }
    fim = Math.min(fim, st.size - 1);
    if (ini > fim) { res.writeHead(416, { 'Content-Range': `bytes */${st.size}` }); return res.end(); }
    res.writeHead(206, { ...h, 'Content-Range': `bytes ${ini}-${fim}/${st.size}`, 'Content-Length': fim - ini + 1 });
    return fs.createReadStream(f, { start: ini, end: fim }).pipe(res);
  }
  res.writeHead(200, { ...h, 'Content-Length': st.size });
  fs.createReadStream(f).pipe(res);
}

const json = (res, obj, cod = 200) => { res.writeHead(cod, { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' }); res.end(JSON.stringify(obj)); };
const corpo = req => new Promise((ok, erro) => { const c = []; req.on('data', d => c.push(d)); req.on('end', () => ok(Buffer.concat(c))); req.on('error', erro); });
const dentro = (base, f) => { const r = path.resolve(base, f); return r === base || r.startsWith(base + path.sep) ? r : null; };

export function iniciar(porta = 4747, { quieto = false } = {}) {
  const clientes = new Set();
  const avisar = (evento, dados) => { const m = `event: ${evento}\ndata: ${JSON.stringify(dados)}\n\n`; for (const c of clientes) c.write(m); };
  let tarefa = null; // uma tarefa pesada por vez (importar ou exportar)

  // Pedidos automáticos: o Claude deixa o comando "esperar" rodando; ele fica pendurado em /api/esperar
  // e é liberado no instante em que alguém clica em "Salvar e fazer pedido".
  const ouvintes = new Set();
  const pendentes = () => listar().filter(n => { try { return carregar(n).pedido?.pendente; } catch { return false; } });
  const estado = () => ({ ouvindo: ouvintes.size > 0 });
  function entregar() {
    if (!ouvintes.size) return;
    const p = pendentes();
    if (!p.length) return;
    for (const res of ouvintes) json(res, { projeto: p[p.length - 1] });
    ouvintes.clear();
    avisar('estado', estado());
  }

  function rodarCli(args, tipo, nome) {
    if (tarefa) return false;
    const p = spawn(process.execPath, [path.join(RAIZ, 'studio', 'cli.mjs'), ...args], { cwd: RAIZ, env: process.env });
    tarefa = { tipo, nome };
    avisar('tarefa', { tipo, nome, estado: 'inicio' });
    const linha = d => { for (const l of d.toString().split(/\r?\n/)) if (l.trim()) avisar('tarefa', { tipo, nome, estado: 'log', texto: l }); };
    p.stdout.on('data', linha); p.stderr.on('data', linha);
    p.on('close', cod => { tarefa = null; avisar('tarefa', { tipo, nome, estado: cod === 0 ? 'fim' : 'erro' }); });
    return true;
  }

  garantirSons();
  fs.mkdirSync(PROJETOS, { recursive: true });
  fs.mkdirSync(ENTRADA, { recursive: true });
  // Vigia os projetos por data de modificação (funciona igual em Mac, Windows e Linux).
  const visto = new Map();
  const olhar = primeira => {
    let nomes = [];
    try { nomes = fs.readdirSync(PROJETOS); } catch {}
    const agora = new Set();
    for (const n of nomes) {
      let chave = '';
      for (const f of ['projeto.json', 'transcricao.json']) { try { chave += fs.statSync(path.join(PROJETOS, n, f)).mtimeMs + ';'; } catch { chave += ';'; } }
      if (chave === ';;') continue;
      agora.add(n);
      if (visto.get(n) !== chave) {
        const novo = !visto.has(n);
        visto.set(n, chave);
        if (primeira) continue;
        if (novo) avisar('lista', {});
        try { avisar('projeto', { nome: n, rev: carregar(n).rev }); } catch {}
        entregar();
      }
    }
    for (const n of [...visto.keys()]) if (!agora.has(n)) { visto.delete(n); avisar('lista', {}); }
  };
  olhar(true);
  const vigia = setInterval(() => olhar(false), 600);

  const srv = http.createServer(async (req, res) => {
    try {
      const u = new URL(req.url, 'http://x');
      const p = decodeURIComponent(u.pathname);
      let m;
      if (p === '/api/eventos') {
        res.writeHead(200, { 'Content-Type': 'text/event-stream', 'Cache-Control': 'no-store', Connection: 'keep-alive' });
        res.write('retry: 1500\n\n');
        clientes.add(res);
        if (tarefa) res.write(`event: tarefa\ndata: ${JSON.stringify({ ...tarefa, estado: 'inicio' })}\n\n`);
        res.write(`event: estado\ndata: ${JSON.stringify(estado())}\n\n`);
        const bate = setInterval(() => res.write(': ok\n\n'), 20000);
        req.on('close', () => { clientes.delete(res); clearInterval(bate); });
        return;
      }
      if (p === '/api/estado') return json(res, estado());
      if (p === '/api/esperar') {
        ouvintes.add(res);
        req.on('close', () => { if (ouvintes.delete(res)) avisar('estado', estado()); });
        avisar('estado', estado());
        return entregar();
      }
      if (p === '/api/projetos') {
        return json(res, listar().map(n => { const j = carregar(n); return { nome: n, titulo: j.titulo, fase: j.fase, status: j.status, duracao: j.duracao }; }));
      }
      // envio pelo painel: cada arquivo vai para entrada/<lote>/, depois /api/novo monta o projeto
      if (p === '/api/enviar' && req.method === 'POST') {
        const lote = slug(u.searchParams.get('lote') || 'video');
        const nomeArq = path.basename(u.searchParams.get('arquivo') || 'video.mp4').replace(/[^\p{L}\p{N}.\- ()_]/gu, '_');
        fs.mkdirSync(path.join(ENTRADA, lote), { recursive: true });
        await new Promise((ok, erro) => { const w = fs.createWriteStream(path.join(ENTRADA, lote, nomeArq)); req.pipe(w); w.on('finish', ok); w.on('error', erro); req.on('error', erro); });
        return json(res, { ok: true });
      }
      if (p === '/api/novo' && req.method === 'POST') {
        const lote = slug(u.searchParams.get('lote') || '');
        // o pedido da aba Pedido viaja junto e fica guardado no projeto
        try { const b = JSON.parse((await corpo(req)).toString('utf8') || '{}'); if (b.pedido && fs.existsSync(path.join(ENTRADA, lote))) fs.writeFileSync(path.join(ENTRADA, lote, 'pedido.json'), JSON.stringify(b.pedido, null, 2)); } catch {}
        const foi = fs.existsSync(path.join(ENTRADA, lote)) && rodarCli(['novo', path.join(ENTRADA, lote)], 'importar', lote);
        return json(res, { ok: !!foi, erro: foi ? undefined : 'Já existe uma tarefa em andamento.' }, foi ? 200 : 409);
      }
      if ((m = p.match(/^\/api\/p\/([\w-]+)(\/[\w-]+)?$/))) {
        const nome = slug(m[1]), sub = m[2];
        if (!fs.existsSync(arq(nome, 'projeto.json'))) return json(res, { erro: 'projeto não existe' }, 404);
        if (!sub && req.method === 'GET') {
          const onda = fs.existsSync(arq(nome, 'onda.json')) ? JSON.parse(fs.readFileSync(arq(nome, 'onda.json'), 'utf8')) : { pps: 50, picos: [] };
          const finais = fs.readdirSync(pasta(nome)).filter(f => /^final.*\.mp4$/.test(f));
          return json(res, { projeto: carregar(nome), palavras: carregarPalavras(nome), onda: { pps: onda.pps, picos: onda.picos }, finais });
        }
        if (!sub && req.method === 'PUT') {
          const novo = JSON.parse((await corpo(req)).toString('utf8'));
          const atual = carregar(nome);
          if ((novo.rev || 0) !== (atual.rev || 0)) return json(res, { erro: 'conflito', projeto: atual }, 409);
          salvar(nome, novo);
          return json(res, { projeto: novo });
        }
        if (sub === '/palavras' && req.method === 'PUT') {
          const palavras = JSON.parse((await corpo(req)).toString('utf8'));
          const f = arq(nome, 'transcricao.json');
          const t = fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : {};
          t.palavras = palavras;
          fs.writeFileSync(f, JSON.stringify(t));
          return json(res, { ok: true });
        }
        if (sub === '/frame') {
          const t = Math.max(0, parseFloat(u.searchParams.get('t') || '0'));
          const jpg = await ff(['-ss', t.toFixed(3), '-i', arq(nome, 'proxy.mp4'), '-frames:v', '1', '-q:v', '3', '-f', 'image2', '-c:v', 'mjpeg', '-'], { capture: true });
          res.writeHead(200, { 'Content-Type': 'image/jpeg', 'Cache-Control': 'no-store' });
          return res.end(jpg);
        }
        if (sub === '/exportar' && req.method === 'POST') {
          const foi = rodarCli(['exportar', nome], 'exportar', nome);
          return json(res, { ok: foi, erro: foi ? undefined : 'Já existe uma tarefa em andamento.' }, foi ? 200 : 409);
        }
        if (sub === '/abrir-pasta' && req.method === 'POST') {
          const cmd = process.platform === 'darwin' ? 'open' : process.platform === 'win32' ? 'explorer' : 'xdg-open';
          try { spawn(cmd, [pasta(nome)], { detached: true, stdio: 'ignore' }).on('error', () => {}).unref(); } catch {}
          return json(res, { ok: true, pasta: pasta(nome) });
        }
      }
      if ((m = p.match(/^\/p\/([\w-]+)\/(.+)$/))) {
        const f = dentro(pasta(m[1]), m[2]);
        return f ? arquivo(req, res, f) : (res.writeHead(403), res.end());
      }
      const f = dentro(PUB, '.' + (p === '/' ? '/index.html' : p));
      return f ? arquivo(req, res, f) : (res.writeHead(403), res.end());
    } catch (e) {
      if (!res.headersSent) json(res, { erro: String(e.message || e) }, 500); else res.end();
    }
  });
  return new Promise((ok, erro) => {
    srv.on('error', erro);
    srv.listen(porta, '127.0.0.1', () => {
      const real = srv.address().port;
      if (!quieto) console.log(`Estúdio no ar: http://localhost:${real}`);
      ok({ porta: real, fechar: () => { for (const r of ouvintes) r.end(); clearInterval(vigia); for (const c of clientes) c.end(); srv.close(); srv.closeAllConnections?.(); } });
    });
  });
}
