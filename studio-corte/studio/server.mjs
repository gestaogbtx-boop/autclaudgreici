#!/usr/bin/env node
// Sobe o estúdio em http://localhost:4747 (a porta pode ser trocada com PORT=xxxx).
import { iniciar } from './lib/servidor.mjs';
iniciar(+(process.env.PORT || 4747)).catch(e => {
  if (e.code === 'EADDRINUSE') { console.log('O estúdio já está aberto nessa porta — é só usar.'); process.exit(0); }
  console.error(e); process.exit(1);
});
