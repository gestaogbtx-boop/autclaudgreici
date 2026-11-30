#!/usr/bin/env node
// Sobe o estúdio em http://localhost:4747 (a porta pode ser trocada com PORT=xxxx).
import { iniciar } from './lib/servidor.mjs';
const PORTA_PADRAO = 4747;
iniciar(+(process.env.PORT || PORTA_PADRAO)).catch(e => {
  if (e.code === 'EADDRINUSE') { console.log('O estúdio já está aberto nessa porta — é só usar.'); process.exit(0); }
  console.error(e); process.exit(1);
});
