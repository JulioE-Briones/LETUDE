// QA de maquetación + exportación PDF en una sola pasada de Chromium.
// node qa.js <html> <pdf|-> <report.json> [pageRanges ej. "3,7-8"]
const fs = require('fs');
const { chromium } = require('playwright');
(async () => {
  const [html, pdf, report, ranges] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 900 } });
  await page.emulateMedia({ media: 'print' });
  await page.goto('file://' + html, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  const res = await page.evaluate(() => {
    const desc = e => (e.tagName.toLowerCase() + (e.className ? '.' + String(e.className).split(' ')[0] : '') + ': "' + (e.innerText || '').trim().slice(0, 50) + '"');
    const pgs = [...document.querySelectorAll('section.pg')];
    return pgs.map((s, i) => {
      const R = s.getBoundingClientRect(), issues = [];
      const foot = s.querySelector('.foot'), F = foot ? foot.getBoundingClientRect() : null;
      // cajas reales de cada fragmento de texto visible (fuera del pie)
      const boxes = [], tw = document.createTreeWalker(s, NodeFilter.SHOW_TEXT, { acceptNode: n => (n.textContent.trim() && !(foot && foot.contains(n))) ? 1 : 2 });
      for (let n; (n = tw.nextNode());) { const rg = document.createRange(); rg.selectNodeContents(n);
        for (const r of rg.getClientRects()) if (r.width > 1 && r.height > 1) boxes.push({ r, el: n.parentElement, t: n.textContent.trim().slice(0, 45) }); }
      const say = b => b.el.tagName.toLowerCase() + ': "' + b.t + '"';
      const ov = boxes.find(b => b.r.bottom > R.bottom - 4 || b.r.top < R.top + 4 || b.r.right > R.right - 4 || b.r.left < R.left + 4);
      if (ov) issues.push({ type: 'overflow', el: say(ov) });
      const fo = F && boxes.find(b => b.r.bottom > F.top + 1 && b.r.top < F.bottom && b.r.right > F.left && b.r.left < F.right);
      if (fo) issues.push({ type: 'footer_overlap', el: say(fo) });
      for (const im of s.querySelectorAll('img.i3')) {   // íconos 3D sobre texto (núcleo del ícono, sin el margen transparente)
        const a = im.getBoundingClientRect(), k = 0.1;
        const ia = { l: a.left + a.width * k, r: a.right - a.width * k, t: a.top + a.height * k, b: a.bottom - a.height * k };
        const hit = boxes.find(b => Math.min(ia.r, b.r.right) - Math.max(ia.l, b.r.left) > 4 && Math.min(ia.b, b.r.bottom) - Math.max(ia.t, b.r.top) > 4);
        if (hit) issues.push({ type: 'icon_over_text', icon: (im.getAttribute('src') || '').split('/').pop(), el: say(hit) });
      }
      for (const im of s.querySelectorAll('img')) if (!im.complete || im.naturalWidth === 0) issues.push({ type: 'missing_image', src: im.getAttribute('src') });
      for (const e of s.querySelectorAll('.card,.mini,.opt,.qa,.mes,td')) if (e.scrollHeight > e.clientHeight + 3 && getComputedStyle(e).overflow !== 'visible') issues.push({ type: 'clipped_box', el: desc(e) });
      const txt = (s.innerText || '').replace(foot ? foot.innerText : '', '').trim();
      if (txt.length < 25) issues.push({ type: 'empty_page' });
      const n = s.querySelector('.pgn');
      if (n && n.textContent.trim() !== (i + 1) + ' / ' + pgs.length) issues.push({ type: 'page_number', got: n.textContent });
      if (/\{\{page:|\?\?/.test(s.innerText)) issues.push({ type: 'broken_reference' });
      return { page: i + 1, issues };
    });
  });
  if (pdf && pdf !== '-') await page.pdf({ path: pdf, preferCSSPageSize: true, printBackground: true, pageRanges: ranges || '' });
  fs.writeFileSync(report, JSON.stringify(res, null, 1));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
