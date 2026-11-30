// Uso: node render.js '<json opciones>' salida.png
// Renderiza un fondo de pe-fondos.js a PNG con Playwright (Chromium preinstalado).
const { chromium } = require('playwright');
const path = require('path');
const { peFondo } = require(path.join(__dirname, 'pe-fondos.js'));
(async () => {
  const opts = JSON.parse(process.argv[2] || '{}');
  const out = process.argv[3] || 'fondo.png';
  const W = opts.ancho || 1920, H = opts.alto || 1080;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: W, height: H } });
  await p.setContent(`<style>html,body{margin:0}</style>${peFondo(opts)}`);
  await p.screenshot({ path: out });
  await b.close();
  console.log(out);
})();
