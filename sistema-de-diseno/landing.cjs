// Lee el sitio real y deja sus capas (cajas, textos, fotos) en landing.json para la página 3 de FigCraft.
const { chromium } = require('/Users/jaymarketer/.npm-global/lib/node_modules/@playwright/cli/node_modules/playwright-core');
const fs = require('fs'), path = require('path');
const SITIO = 'file://' + encodeURI(path.resolve(__dirname, '../index.html'));
(async () => {
  const b = await chromium.launch(), salida = {};
  for (const [nombre, width, height] of [['desktop', 1440, 900], ['movil', 390, 844]]) {
    const p = await b.newPage({ viewport: { width, height }, reducedMotion: 'reduce' });
    await p.goto(SITIO); await p.evaluate(() => document.fonts.ready);
    for (let y = 0; y < 14000; y += 400) { await p.evaluate(y => scrollTo(0, y), y); await p.waitForTimeout(40); }
    await p.evaluate(() => scrollTo(0, 0));
    // todo visible: sin animaciones de entrada ni barras fijas que floten sobre la captura
    await p.addStyleTag({ content: '*{transition:none!important;animation:none!important;scroll-behavior:auto!important}header{position:absolute!important}' });
    await p.evaluate(() => { for (const e of document.querySelectorAll('body *')) { if (getComputedStyle(e).opacity === '0') e.style.opacity = 1; e.getAnimations().forEach(a => a.cancel()); } });
    await p.waitForTimeout(1200);
    const data = await p.evaluate(() => {
      const bloques = []; let marca = 0;
      const caja = r => ({ x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height });
      const visible = (e, s) => s.display !== 'none' && s.visibility !== 'hidden' && +s.opacity > 0.01;
      function andar(e, capas, op, tinta) {
        const s = getComputedStyle(e); if (!visible(e, s)) return;
        const r = e.getBoundingClientRect(); const o = op * +s.opacity;
        if (r.right <= 0 || r.left >= innerWidth) return;
        const radio = parseFloat(s.borderTopLeftRadius) || 0;
        const esFoto = e.tagName === 'IMG';
        const captura = ['svg', 'CANVAS', 'VIDEO', 'IFRAME'].includes(e.tagName) || s.transformStyle === 'preserve-3d' || e.matches('select,input[type=checkbox]');
        if (captura && r.width > 2 && r.height > 2) { e.dataset.cap = ++marca; capas.push({ t: 'captura', id: marca, ...caja(r) }); return; }
        if (esFoto && r.width > 2) { capas.push({ t: 'foto', src: e.getAttribute('src'), pos: s.objectPosition, fit: s.objectFit, radio, op: o, ...caja(r) }); return; }
        const recorte = s.backgroundClip === 'text' || s.webkitBackgroundClip === 'text';
        if (recorte) tinta = (s.backgroundImage.match(/rgba?\([^)]*\)/) || [s.backgroundColor])[0];
        const bg = recorte ? 'rgba(0, 0, 0, 0)' : s.backgroundColor, bi = recorte ? 'none' : s.backgroundImage;
        const borde = parseFloat(s.borderTopWidth) > 0 && s.borderTopStyle !== 'none' ? { c: s.borderTopColor, w: parseFloat(s.borderTopWidth) } : null;
        const linea = !borde && parseFloat(s.borderBottomWidth) > 0 && s.borderBottomStyle !== 'none';
        if (r.width > 0 && r.height > 0 && (bg !== 'rgba(0, 0, 0, 0)' || bi !== 'none' || borde))
          capas.push({ t: 'caja', bg, bi, borde, radio, op: o, ...caja(r) });
        if (linea) capas.push({ t: 'caja', bg: s.borderBottomColor, bi: 'none', radio: 0, op: o, ...caja(r), y: r.bottom + scrollY - 1, h: 1 });
        for (const pseudo of ['::before', '::after']) {
          const q = getComputedStyle(e, pseudo);
          if (q.content === 'none' || q.position !== 'absolute') continue;
          const w = parseFloat(q.width), h = parseFloat(q.height), l = parseFloat(q.left), t = parseFloat(q.top);
          if (w > 0 && h > 0 && !isNaN(l) && !isNaN(t) && (q.backgroundColor !== 'rgba(0, 0, 0, 0)' || q.backgroundImage !== 'none'))
            capas.push({ t: 'caja', bg: q.backgroundColor, bi: q.backgroundImage, radio: parseFloat(q.borderTopLeftRadius) || 0, op: o * +q.opacity, x: r.left + l, y: r.top + scrollY + t, w, h });
        }
        // signos puestos por CSS: viñetas, comillas y el "+" de las preguntas
        for (const pseudo of ['::before', '::after']) {
          const q = getComputedStyle(e, pseudo), sig = (q.content.match(/^"(.+)"$/) || [])[1];
          const size = parseFloat(q.fontSize);
          if (sig) { const fin = pseudo === '::after' && e.tagName === 'SUMMARY';
            if (fin || pseudo === '::before' && e.matches('blockquote, blockquote *, figure, article, li'))
              capas.push({ t: 'texto', s: sig, x: fin ? r.right - parseFloat(s.paddingRight) - size * .6 : r.left + parseFloat(s.paddingLeft), y: r.top + scrollY + (fin ? (r.height - size * 1.2) / 2 : parseFloat(s.paddingTop)), w: size, h: size * 1.2, fam: q.fontFamily, size, peso: q.fontWeight, lh: size * 1.2, ls: 0, color: q.color, op: o });
          } else if (e.tagName === 'LI' && pseudo === '::before' && q.content !== 'none' && q.position !== 'absolute') {
            const w = parseFloat(q.width), h = parseFloat(q.height);
            if (w > 0 && h > 0) capas.push({ t: 'caja', bg: q.backgroundColor, bi: q.backgroundImage, radio: parseFloat(q.borderTopLeftRadius) || 0, op: o, x: r.left, y: r.top + scrollY + (parseFloat(s.lineHeight) || h) / 2 - h / 2, w, h });
          }
        }
        if (e.matches('input,textarea')) {
          const v = e.value || e.placeholder;
          if (v) capas.push({ t: 'texto', s: v, ...caja(r), x: r.left + parseFloat(s.paddingLeft), y: r.top + scrollY + parseFloat(s.paddingTop), w: r.width, h: parseFloat(s.fontSize) * 1.4, fam: s.fontFamily, size: parseFloat(s.fontSize), peso: s.fontWeight, lh: parseFloat(s.fontSize) * 1.4, ls: 0, color: s.color, op: o * 0.6 });
          return;
        }
        for (const n of e.childNodes) {
          if (n.nodeType === 1) andar(n, capas, o, tinta);
          else if (n.nodeType === 3 && n.textContent.trim()) {
            const lineas = [], rg = document.createRange(); let m; const re = /\S+/g;
            while ((m = re.exec(n.textContent))) {
              rg.setStart(n, m.index); rg.setEnd(n, m.index + m[0].length);
              const q = rg.getClientRects()[0]; if (!q) continue;
              let l = lineas.find(l => Math.abs(l.top - q.top) < q.height / 2);
              if (!l) lineas.push(l = { top: q.top, left: q.left, right: q.right, h: q.height, p: [] });
              l.p.push(m[0]); l.left = Math.min(l.left, q.left); l.right = Math.max(l.right, q.right);
            }
            const size = parseFloat(s.fontSize), lh = parseFloat(s.lineHeight) || size * 1.25;
            for (const l of lineas) {
              let t = l.p.join(' '); if (s.textTransform === 'uppercase') t = t.toUpperCase();
              capas.push({ t: 'texto', s: t, x: l.left + scrollX, y: l.top + scrollY - (lh - l.h) / 2, w: l.right - l.left, h: lh, fam: s.fontFamily, size, peso: s.fontWeight, lh, ls: parseFloat(s.letterSpacing) || 0, color: tinta || s.color, op: o });
            }
          }
        }
      }
      for (const e of [...document.body.children].flatMap(e => e.tagName === 'MAIN' ? [...e.children] : [e])) {
        if (['SCRIPT', 'STYLE'].includes(e.tagName)) continue;
        const r = e.getBoundingClientRect(); if (r.height < 4 || getComputedStyle(e).display === 'none') continue;
        const capas = []; andar(e, capas, 1);
        if (capas.length) bloques.push({ nombre: e.id || e.className.toString().split(' ')[0] || e.tagName.toLowerCase(), ...caja(r), capas });
      }
      return { alto: document.documentElement.scrollHeight, fondo: getComputedStyle(document.body).backgroundColor, bloques };
    });
    for (const bl of data.bloques) for (const c of bl.capas) if (c.t === 'captura') {
      const solo = await p.addStyleTag({ content: `html,body{background:transparent!important}body *{visibility:hidden!important}[data-cap="${c.id}"],[data-cap="${c.id}"] *{visibility:visible!important}` });
      try { c.png = (await p.locator(`[data-cap="${c.id}"]`).screenshot({ omitBackground: true, timeout: 4000 })).toString('base64'); } catch (e) { console.log('sin captura', bl.nombre); }
      await solo.evaluate(n => n.remove());
    }
    await p.screenshot({ path: `/private/tmp/claude-501/s/533843817392/scratchpad/sitio-${nombre}.png`, fullPage: true });
    salida[nombre] = { width, ...data };
    console.log(nombre, data.alto, data.bloques.map(x => x.nombre + ':' + x.capas.length).join(' '));
    await p.close();
  }
  fs.writeFileSync(path.join(__dirname, 'landing.json'), JSON.stringify(salida)); await b.close();
})();
