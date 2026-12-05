// Uso: node render1.js <url> <saida.png> <largura> <altura> [papel.png]
const {chromium}=require('playwright'); const fs=require('fs'); (async()=>{
const [url,out,W,H,paper]=process.argv.slice(2); const b=await chromium.launch(); const vp={viewport:{width:+W,height:+H},deviceScaleFactor:1.5};
if(paper&&!fs.existsSync(paper)){const p=await b.newPage(vp);await p.goto(url+(url.includes('?')?'&':'?')+'paper=1');await p.screenshot({path:paper});await p.close();}
const p=await b.newPage(vp); p.on('pageerror',e=>console.log('ERR',e.message)); await p.goto(url); await p.waitForTimeout(400); await p.screenshot({path:out}); await b.close(); })();
