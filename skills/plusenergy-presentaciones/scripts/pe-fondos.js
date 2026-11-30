/* Plusenergy — generador de fondos (SVG). Sin dependencias.
   peFondo({familia, tema, semilla, ancho, alto, ...}) -> string SVG
   familia: "reticula" (como bkg_4/5/6) | "anillo" (como bkg_3) | "estela" (como bkg_1)
   tema (solo reticula): "electrico" | "noche" | "claro"
   esquina (reticula/estela): "br" | "tr" | "bl" | "tl"  — origen de los arcos / de la luz
   constelacion (reticula): true/false   puntos: nº de nodos   anillo: {cx, cy, r} en fracciones del ancho/alto
   espejo: true  -> voltea horizontalmente (luz/anillo a la izquierda, texto a la derecha)
   Mismo {familia, tema, semilla, ...} => mismo fondo (determinista). */
(function (root) {
  function rng(seed) { let a = seed >>> 0; return function () { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  const f = n => Math.round(n * 10) / 10;
  const corner = (c, W, H) => ({ br: [W, H], tr: [W, 0], bl: [0, H], tl: [0, 0] }[c] || [W, H]);

  const TEMAS = {
    electrico: { stops: [["0", "#0D1826"], ["0.45", "#1B3D6E"], ["1", "#1563FF"]], dir: [0, 0, 1, 1],
      glow: { x: 0.78, y: 0.2, r: 0.42, c: "#3E86B8", o: 0.45 }, grid: "rgba(255,255,255,0.055)", arc: "rgba(255,255,255,0.075)", dot: "#6FD3F0" },
    noche: { stops: [["0", "#0D1826"], ["0.55", "#17325A"], ["1", "#214B8A"]], dir: [0.2, 0, 0.8, 1],
      glow: { x: 0.15, y: 0.95, r: 0.5, c: "#1E4D96", o: 0.55 }, grid: "rgba(255,255,255,0.045)", arc: "rgba(255,255,255,0.05)", dot: "#6FD3F0" },
    claro: { stops: [["0", "#FFFFFF"], ["0.6", "#F7F9FD"], ["1", "#F1F4FB"]], dir: [0, 0, 0.3, 1],
      glow: { x: 1.0, y: 0.0, r: 0.5, c: "#C9DAFE", o: 0.9 }, grid: "rgba(21,99,255,0.035)", arc: "rgba(21,99,255,0.07)", dot: "#1563FF" }
  };

  function reticula(o, W, H, R) {
    const t = TEMAS[o.tema] || TEMAS.electrico;
    const cell = W / 24;
    let s = `<defs><linearGradient id="g" x1="${t.dir[0]}" y1="${t.dir[1]}" x2="${t.dir[2]}" y2="${t.dir[3]}">${t.stops.map(([p, c]) => `<stop offset="${p}" stop-color="${c}"/>`).join("")}</linearGradient>` +
      `<radialGradient id="glow" cx="${t.glow.x}" cy="${t.glow.y}" r="${t.glow.r}" gradientTransform="translate(${t.glow.x} ${t.glow.y}) scale(1 ${W / H}) translate(${-t.glow.x} ${-t.glow.y})"><stop offset="0" stop-color="${t.glow.c}" stop-opacity="${t.glow.o}"/><stop offset="1" stop-color="${t.glow.c}" stop-opacity="0"/></radialGradient></defs>`;
    s += `<rect width="${W}" height="${H}" fill="url(#g)"/><rect width="${W}" height="${H}" fill="url(#glow)"/>`;
    let g = "";
    for (let x = cell; x < W; x += cell) g += `M${f(x)} 0V${H}`;
    for (let y = cell; y < H; y += cell) g += `M0 ${f(y)}H${W}`;
    s += `<path d="${g}" stroke="${t.grid}" stroke-width="1" fill="none"/>`;
    const [cx, cy] = corner(o.esquina || "br", W, H);
    const n = o.arcos ?? 10, r0 = W * 0.16, step = W * (o.pasoArcos ?? 0.094);
    for (let k = 0; k < n; k++) s += `<circle cx="${cx}" cy="${cy}" r="${f(r0 + k * step)}" fill="none" stroke="${t.arc}" stroke-width="${W / 1280}"/>`;
    if (o.constelacion ?? (o.tema === "electrico")) {
      const pts = [], N = o.puntos ?? 55;
      for (let i = 0; i < N; i++) pts.push([R() * W, R() * H]);
      let lines = "";
      pts.forEach((p, i) => {
        let best = -1, bd = 1e9;
        pts.forEach((q, j) => { if (j !== i) { const d = Math.hypot(p[0] - q[0], p[1] - q[1]); if (d < bd) { bd = d; best = j; } } });
        if (bd < W * 0.075 && R() < 0.75) lines += `M${f(p[0])} ${f(p[1])}L${f(pts[best][0])} ${f(pts[best][1])}`;
      });
      s += `<path d="${lines}" stroke="${t.dot}" stroke-opacity="0.22" stroke-width="${W / 1280}" fill="none"/>`;
      s += pts.map(p => `<circle cx="${f(p[0])}" cy="${f(p[1])}" r="${f(W / 640)}" fill="${t.dot}" fill-opacity="0.7"/>`).join("");
    }
    return s;
  }

  function anillo(o, W, H, R) {
    const a = Object.assign({ cx: 0.71, cy: 0.46, r: 0.205 }, o.anillo || {});
    const cx = a.cx * W, cy = a.cy * H, r = a.r * W;
    let s = `<defs><radialGradient id="bg" cx="${a.cx}" cy="${a.cy + 0.15}" r="0.85"><stop offset="0" stop-color="#0A3FC2"/><stop offset="0.35" stop-color="#062A86"/><stop offset="0.7" stop-color="#021457"/><stop offset="1" stop-color="#00062E"/></radialGradient>` +
      `<filter id="b1" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="${W / 60}"/></filter>` +
      `<filter id="b2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="${W / 320}"/></filter>` +
      `<filter id="b3" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="${W / 1400}"/></filter>` +
      `<radialGradient id="flare"><stop offset="0" stop-color="#E8FBFF" stop-opacity="1"/><stop offset="0.25" stop-color="#4FB8FF" stop-opacity="0.7"/><stop offset="1" stop-color="#1563FF" stop-opacity="0"/></radialGradient></defs>`;
    s += `<rect width="${W}" height="${H}" fill="url(#bg)"/>`;
    s += `<circle cx="${cx}" cy="${cy}" r="${r * 1.05}" fill="#1563FF" fill-opacity="0.12" filter="url(#b1)"/>`;
    s += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="#1563FF" stroke-width="${W / 28}" stroke-opacity="0.85" filter="url(#b1)"/>`;
    s += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="#2F8BFF" stroke-width="${W / 110}" stroke-opacity="1" filter="url(#b2)"/>`;
    for (let i = 0; i < 5; i++) {
      const rr = r * (0.975 + 0.014 * i), dx = (R() - 0.5) * W * 0.006, dy = (R() - 0.5) * W * 0.006;
      s += `<circle cx="${f(cx + dx)}" cy="${f(cy + dy)}" r="${f(rr)}" fill="none" stroke="${i % 2 ? "#8FDDFF" : "#F2FDFF"}" stroke-width="${f(W / (700 + 400 * i))}" stroke-opacity="${f(1 - i * 0.15)}" filter="url(#b3)"/>`;
    }
    s += olas(W, H, R, cy + r);
    s += `<ellipse cx="${cx}" cy="${cy + r}" rx="${r * 1.6}" ry="${r * 0.35}" fill="url(#flare)" opacity="0.8"/>`;
    s += `<ellipse cx="${cx}" cy="${cy + r}" rx="${r * 0.55}" ry="${r * 0.035}" fill="#F2FDFF" filter="url(#b1)"/>`;
    s += `<path d="M0 ${f(cy + r + H * 0.06)}C${f(W * 0.3)} ${f(cy + r + H * 0.02)} ${f(cx - r)} ${f(cy + r)} ${f(cx)} ${f(cy + r)}S${f(W * 0.95)} ${f(cy + r - H * 0.08)} ${W} ${f(cy + r - H * 0.1)}" stroke="#BFEFFF" stroke-width="${W / 700}" fill="none" filter="url(#b3)"/>`;
    return s;
  }

  function olas(W, H, R, yBase) {
    let s = `<g fill="none">`;
    for (let i = 0; i < 34; i++) {
      const y0 = H * (0.56 + R() * 0.12), y1 = yBase + (R() - 0.5) * H * 0.04, y2 = H * (0.8 + R() * 0.2);
      const op = 0.2 + R() * 0.5;
      s += `<path d="M0 ${f(y0 + i * 3)}C${f(W * 0.3)} ${f(y0 + H * 0.12)} ${f(W * 0.5)} ${f(y1 + 40)} ${f(W * 0.75)} ${f(y1)}S${f(W * 0.95)} ${f(y2 - H * 0.35)} ${W} ${f(y2 - H * 0.42)}" stroke="${R() < 0.3 ? "#7FD8FF" : "#2E7BFF"}" stroke-opacity="${f(op * 10) / 10}" stroke-width="${f(1 + R() * 1.6)}"/>`;
    }
    s += `</g>`;
    for (let i = 0; i < 260; i++) {
      const x = Math.pow(R(), 1.4) * W, y = H * (0.66 + R() * 0.34) - (x / W) * H * 0.08;
      s += `<circle cx="${f(x)}" cy="${f(y)}" r="${f(1 + R() * 2.4)}" fill="#7FDBFF" fill-opacity="${f(0.3 + R() * 0.7)}"/>`;
    }
    return s;
  }

  function estela(o, W, H, R) {
    let s = `<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#010F30"/><stop offset="0.7" stop-color="#011545"/><stop offset="1" stop-color="#00113C"/></linearGradient>` +
      `<filter id="b1" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="${W / 160}"/></filter>` +
      `<filter id="b2" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="${W / 1200}"/></filter>` +
      `<filter id="b0" x="-20%" y="-80%" width="140%" height="260%"><feGaussianBlur stdDeviation="${W / 45}"/></filter>` +
      `<linearGradient id="fade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3D8BFF" stop-opacity="0"/><stop offset="0.45" stop-color="#3D8BFF" stop-opacity="0.5"/><stop offset="1" stop-color="#7FD8FF" stop-opacity="1"/></linearGradient>` +
      `<linearGradient id="vfade" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#4FA8FF" stop-opacity="0.9"/><stop offset="1" stop-color="#4FA8FF" stop-opacity="0"/></linearGradient>` +
      `<linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1E6BFF" stop-opacity="0"/><stop offset="1" stop-color="#1E6BFF" stop-opacity="0.5"/></linearGradient></defs>`;
    s += `<rect width="${W}" height="${H}" fill="url(#bg)"/>`;
    // suelo en perspectiva con nodos
    const hz = H * 0.74;
    let fl = "", nodes = "";
    const rows = [];
    for (let i = 0; i < 16; i++) { const t = Math.pow(i / 15, 1.7); const y = hz + t * (H - hz); rows.push([y, t]); fl += `M0 ${f(y)}H${W}`; }
    for (let i = -34; i <= 34; i++) {
      fl += `M${f(W / 2 + i * W * 0.025)} ${f(hz)}L${f(W / 2 + i * W * 0.11)} ${H}`;
      rows.forEach(([y, t]) => { if (R() < 0.35) { const x = W / 2 + i * W * (0.025 + t * 0.085); nodes += `<circle cx="${f(x)}" cy="${f(y)}" r="${f(0.8 + t * 1.6)}" fill="#5FB4FF" fill-opacity="${f(0.25 + t * 0.5)}"/>`; } });
    }
    s += `<path d="${fl}" stroke="url(#floor)" stroke-width="1.2" fill="none"/>` + nodes;
    // haces de luz curvos (un manojo que sube hacia la derecha)
    const haz = (dy, w, op, blur, col) => `<path d="M${-W * 0.05} ${f(H * 0.77 + dy * 0.3)}C${f(W * 0.45)} ${f(H * 0.76 + dy * 0.5)} ${f(W * 0.78)} ${f(H * 0.68 + dy)} ${f(W * 1.02)} ${f(H * 0.4 + dy * 1.8)}" stroke="${col || "url(#fade)"}" stroke-width="${w}" stroke-opacity="${op}" fill="none"${blur ? ` filter="url(#${blur})"` : ""}/>`;
    s += haz(0, W / 30, 0.75, "b0", "#1563FF");
    s += haz(-H * 0.03, W / 120, 0.6, "b1");
    for (let i = 0; i < 14; i++) s += haz(-i * H * 0.009 + R() * 5, f(1 + R() * 2.4), f(0.45 + R() * 0.55), "b2");
    const low = `M${f(W * 0.38)} ${H}C${f(W * 0.66)} ${f(H * 0.84)} ${f(W * 0.84)} ${f(H * 0.73)} ${W} ${f(H * 0.65)}`;
    s += `<path d="${low}" stroke="#1E7BFF" stroke-width="${W / 30}" stroke-opacity="0.7" fill="none" filter="url(#b0)"/>`;
    s += `<path d="${low}" stroke="#4FB0FF" stroke-width="${W / 300}" stroke-opacity="0.8" fill="none" filter="url(#b1)"/>`;
    s += `<path d="${low}" stroke="#E6FBFF" stroke-width="${W / 700}" fill="none"/>`;
    // líneas verticales de datos
    for (let i = 0; i < 14; i++) {
      const x = W * (0.56 + R() * 0.42), top = H * (0.08 + R() * 0.45), bot = H * (0.6 + R() * 0.1);
      s += `<rect x="${f(x)}" y="${f(top)}" width="${f(1 + R() * 1.5)}" height="${f(bot - top)}" fill="url(#vfade)" opacity="${f(0.3 + R() * 0.6)}"/>`;
    }
    return s;
  }

  function peFondo(o) {
    o = o || {};
    const W = o.ancho || 1920, H = o.alto || 1080, R = rng(o.semilla ?? 7);
    const body = o.familia === "anillo" ? anillo(o, W, H, R) : o.familia === "estela" ? estela(o, W, H, R) : reticula(o, W, H, R);
    const g = o.espejo ? `<g transform="translate(${W} 0) scale(-1 1)">${body}</g>` : body;
    return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">${g}</svg>`;
  }
  root.peFondo = peFondo;
  if (typeof module !== "undefined") module.exports = { peFondo };
})(typeof window !== "undefined" ? window : globalThis);
