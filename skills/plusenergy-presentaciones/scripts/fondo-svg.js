// Uso: node fondo-svg.js '<receta JSON>' salida.svg
// Escribe el fondo como SVG, sin Playwright ni navegador. Úsalo cuando render.js
// no pueda ejecutarse y convierte después el SVG a PNG con la herramienta que haya:
//   rsvg-convert -w 1920 salida.svg -o salida.png
//   inkscape salida.svg --export-type=png --export-filename=salida.png
// (cairosvg no aplica los desenfoques del fondo; evítalo para Anillo y Estela.)
const fs = require('fs');
const path = require('path');
const { peFondo } = require(path.join(__dirname, 'pe-fondos.js'));

const opts = JSON.parse(process.argv[2] || '{}');
const out = process.argv[3] || 'fondo.svg';
fs.writeFileSync(out, peFondo(opts));
console.log(out);
