#!/usr/bin/env python3
"""Interface local (abre no navegador): cole o texto, clique em Gerar, baixe o vídeo."""
import json, os, re, subprocess, sys, threading, time, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import ambiente; ambiente.garantir_ffmpeg()

AQUI = os.path.dirname(os.path.abspath(__file__)); PORTA = 8765
ESTADO = dict(log=[], rodando=False, ok=None, video=None)
CTA = """## pastas
Esse é só um dos | muitos *arquivos*
que abrimos por aqui

## cta2
Se você gosta | desse tipo de conteúdo
*segue o Operação Sigilo*
e vem ver os *mistérios*, | as *operações secretas*
e os casos reais que | tentaram _esconder_
"""
VOZES = [("pt-BR-AntonioNeural", "Antonio (masculina)"), ("pt-BR-FranciscaNeural", "Francisca (feminina)"), ("pt-BR-ThalitaNeural", "Thalita (feminina)")]


def slug(s):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower().encode("ascii", "ignore").decode()).strip("-")
    return s or "video"


def destaques(txt):
    return " ".join(re.findall(r"[*_]([^*_|]+)[*_]", txt)).upper()


def montar_roteiro(d):
    titulo = d["titulo"].strip() or "Meu vídeo"; texto = d["texto"].strip()
    head = f"# titulo: {titulo}\n# tema: {slug(titulo)}\n# voz: {d['voz']}\n# velocidade: {d.get('velocidade', '+0%')}\n# capa_titulo: {titulo}\n# capa_faixa: {d.get('faixa', '')}\n# capa_topo: {d.get('topo', 'DOSSIÊ')}\n# capa_carimbo: {d.get('carimbo', 'CONFIDENCIAL')}\n\n"
    if "##" in texto: corpo = texto + "\n"   # modo avançado: o usuário já escreveu as cenas
    else:
        paras = [p.strip() for p in re.split(r"\n\s*\n", texto) if p.strip()]; corpo = ""
        for i, p in enumerate(paras):
            linhas = p.splitlines(); kind, et = None, ""
            m = re.match(r"^\[\s*(\w+)\s*(?:::\s*(.*?))?\s*\]$", linhas[0].strip())
            if m: kind, et = m.group(1), (m.group(2) or ""); linhas = linhas[1:]
            if not linhas: continue
            if not kind:  # cena automática, alternando visuais
                if i == 0: kind, et = "carimbo", f"{titulo.upper()[:26]}|OPERAÇÃO SIGILO"
                elif i % 2: kind, et = "scan", destaques(p)[:30] or "VARREDURA"
                else: kind, et = "carimbo", (destaques(p)[:24] or "DOCUMENTO") + "|CASO REAL"
            corpo += f"## {kind} :: {et}\n" + "\n".join(linhas) + "\n\n"
    if d.get("cta", True): corpo += "\n" + CTA
    return head + corpo


def rodar(arq, teste):
    ESTADO.update(log=[], rodando=True, ok=None, video=None)
    cmd = [sys.executable, "-u", os.path.join(AQUI, "gerar.py"), arq] + (["--teste"] if teste else [])
    try:
        p = subprocess.Popen(cmd, cwd=AQUI, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace", env=dict(os.environ, PYTHONIOENCODING="utf-8"))
        for ln in p.stdout:
            ln = ln.rstrip()
            if ln: ESTADO["log"].append(ln)
        p.wait(); ok = p.returncode == 0
        tema = slug(open(arq, encoding="utf-8").read().split("# tema:")[1].split("\n")[0].strip())
        ESTADO.update(ok=ok, video=f"{tema}-FINAL.mp4" if ok and os.path.exists(os.path.join(AQUI, f"{tema}-FINAL.mp4")) else None)
    except Exception as e:
        ESTADO["log"].append(f"ERRO: {e}"); ESTADO["ok"] = False
    ESTADO["rodando"] = False


PAGINA = """<!doctype html><html lang=pt-BR><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Operação Sigilo — Gerador</title>
<style>:root{color-scheme:dark}body{margin:0;background:#0a0a0a;color:#e8e2d6;font:16px/1.5 system-ui,sans-serif}main{max-width:760px;margin:0 auto;padding:24px 16px 60px}
h1{font-size:26px;margin:0 0 4px}h1 b{color:#e51318}p.s{color:#9a9488;margin:0 0 22px}label{display:block;margin:16px 0 6px;font-weight:600}
input,select,textarea{width:100%;box-sizing:border-box;background:#14111c;color:#e8e2d6;border:1px solid #3a3550;border-radius:8px;padding:10px;font:inherit}textarea{min-height:300px;font-family:ui-monospace,monospace;font-size:15px}
.row{display:flex;gap:12px;flex-wrap:wrap}.row>div{flex:1;min-width:200px}button{margin-top:20px;background:#e51318;color:#fff;border:0;border-radius:10px;padding:14px 26px;font:700 17px system-ui;cursor:pointer}button:disabled{opacity:.5}
pre{background:#14111c;border:1px solid #3a3550;border-radius:8px;padding:12px;max-height:240px;overflow:auto;white-space:pre-wrap;font-size:13px}video{width:100%;max-width:360px;border-radius:10px;margin-top:12px}a.dl{display:inline-block;margin-top:10px;color:#6987f0;font-weight:700}
details{margin-top:18px;color:#9a9488}code{background:#14111c;padding:1px 5px;border-radius:4px}</style>
<main><h1>OPERAÇÃO <b>SIGILO</b> — Gerador de vídeo</h1><p class=s>Cole o texto, clique em Gerar. A voz é a grátis da Microsoft.</p>
<label>Título (aparece na capa)</label><input id=titulo value="Colonial Pipeline: o ataque que parou um oleoduto">
<div class=row><div><label>Voz</label><select id=voz>%VOZES%</select></div><div><label>Velocidade da fala</label><select id=vel><option value="-5%">Mais devagar</option><option value="+0%" selected>Normal</option><option value="+8%">Mais rápida</option></select></div></div>
<label>Texto do vídeo</label><textarea id=texto>*7 de maio de 2021*
uma empresa desliga | o _próprio oleoduto_

Mais de *8 mil km* | de dutos
*45%* do combustível | da costa leste dos EUA

*Ransomware*: dados | sequestrados e _resgate_
O grupo: *DarkSide*

Para voltar a operar, | pagou *75 bitcoins*
e o oleoduto voltou | cinco dias depois</textarea>
<details open><summary>Como escrever</summary><ul><li>Cada <b>linha</b> vira uma legenda (e é falada). Cada <b>parágrafo</b> (linha em branco) vira uma cena nova.</li>
<li><code>*palavra*</code> destaca em creme/azul · <code>_palavra_</code> destaca em vermelho · <code>|</code> quebra a linha da legenda.</li>
<li>Quer escolher o desenho da cena? Primeira linha do parágrafo: <code>[numero :: 75|BITCOINS]</code>, <code>[data :: 7|MAIO 2021]</code>, <code>[carimbo :: RANSOMWARE|SEM PLANO]</code>, <code>[cadeia :: A>B>C]</code>, <code>[oleoduto]</code>, <code>[resgate]</code>…</li>
<li>O final "segue o Operação Sigilo" e o final padrão da marca entram sozinhos.</li></ul></details>
<label><input type=checkbox id=cta checked style="width:auto"> Incluir cena final “arquivos / segue o Operação Sigilo”</label>
<button id=go onclick=gerar()>Gerar vídeo</button>
<div id=out style="margin-top:20px"></div>
<script>
let t=null;async function gerar(){const b=document.getElementById('go');b.disabled=true;document.getElementById('out').innerHTML='<p>Gerando… pode levar alguns minutos. Não feche esta janela.</p><pre id=log></pre>';
const r=await fetch('/gerar',{method:'POST',body:JSON.stringify({titulo:titulo.value,voz:voz.value,velocidade:vel.value,texto:texto.value,cta:cta.checked})});if(!r.ok){out.innerHTML='Erro ao iniciar';b.disabled=false;return}
t=setInterval(async()=>{const s=await (await fetch('/status')).json();const l=document.getElementById('log');if(l){l.textContent=s.log.join('\\n');l.scrollTop=1e9}
if(!s.rodando){clearInterval(t);b.disabled=false;if(s.ok&&s.video)out.innerHTML='<h3>Pronto!</h3><video src="/video/'+s.video+'" controls></video><br><a class=dl href="/video/'+s.video+'" download>Baixar vídeo</a><p>O arquivo também está na pasta do programa.</p><pre>'+s.log.join('\\n')+'</pre>';else out.innerHTML+='<p><b>Deu erro.</b> Copie o texto acima e me mande.</p>'}},1500)}
</script></main></html>"""


class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def _j(self, obj, code=200):
        b = json.dumps(obj).encode(); self.send_response(code); self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path == "/":
            b = PAGINA.replace("%VOZES%", "".join(f'<option value="{v}">{n}</option>' for v, n in VOZES)).encode()
            self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8"); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
        elif self.path == "/status": self._j(dict(log=ESTADO["log"][-60:], rodando=ESTADO["rodando"], ok=ESTADO["ok"], video=ESTADO["video"]))
        elif self.path.startswith("/video/"):
            f = os.path.join(AQUI, os.path.basename(self.path[7:]))
            if not os.path.isfile(f) or not f.endswith(".mp4"): self.send_error(404); return
            self.send_response(200); self.send_header("Content-Type", "video/mp4"); self.send_header("Content-Length", str(os.path.getsize(f))); self.end_headers()
            with open(f, "rb") as fh:
                while True:
                    c = fh.read(1 << 20)
                    if not c: break
                    self.wfile.write(c)
        else: self.send_error(404)
    def do_POST(self):
        if self.path != "/gerar" or ESTADO["rodando"]: return self._j({"erro": "ocupado"}, 409)
        d = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        os.makedirs(os.path.join(AQUI, "roteiros"), exist_ok=True)
        arq = os.path.join(AQUI, "roteiros", slug(d.get("titulo", "")) + ".txt")
        open(arq, "w", encoding="utf-8").write(montar_roteiro(d))
        ESTADO.update(log=["Iniciando…"], rodando=True, ok=None, video=None)
        threading.Thread(target=rodar, args=(arq, bool(os.environ.get("SIGILO_TESTE"))), daemon=True).start(); self._j({"ok": True})


if __name__ == "__main__":
    srv = ThreadingHTTPServer(("127.0.0.1", PORTA), H); url = f"http://127.0.0.1:{PORTA}"
    print("Abra no navegador:", url, "(feche esta janela para parar)")
    if not os.environ.get("SIGILO_TESTE"): threading.Timer(1.0, lambda: webbrowser.open(url)).start()
    srv.serve_forever()
