#!/usr/bin/env python3
"""Monta studio.html a partir do template + JS + final padrão embutido (base64)."""
import os, base64
here = os.path.dirname(os.path.abspath(__file__))
tpl = open(os.path.join(here, "studio.template.html"), encoding="utf-8").read()
js = open(os.path.join(here, "studio.js"), encoding="utf-8").read()
outro = base64.b64encode(open(os.path.join(here, "..", "operacao-sigilo", "audio", "final-padrao-fixos.mp4"), "rb").read()).decode()
js = js.replace("__OUTRO__", outro).replace("</script", "<\\/script")
open(os.path.join(here, "studio.html"), "w", encoding="utf-8").write(tpl.replace("/*__JS__*/", js))
print("ok", os.path.getsize(os.path.join(here, "studio.html")) // 1024, "KB")
