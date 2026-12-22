// fotos.mjs — abre cada página da bancada, fotografa e anota erro de JavaScript.
// uso: NODE_PATH=$(npm root -g) node fotos.mjs <pasta --saida da bancada>
import { createRequire } from 'node:module';
import fs from 'node:fs'; import path from 'node:path'; import { execFileSync } from 'node:child_process';
const { chromium } = createRequire(path.join(process.env.NODE_PATH || '.', 'x.js'))('playwright');
const S = path.resolve(process.argv[2]); const F = path.join(S, 'fotos'); fs.mkdirSync(F, { recursive: true });
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'] });
const fila = fs.readdirSync(path.join(S, 'bruto')).map(a => a.replace('.json', '')).filter(n => !n.startsWith('texto') && !fs.existsSync(path.join(F, n + '.json'))).sort();
async function uma(n) {
  const erros = []; const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); const p = await ctx.newPage();
  p.on('pageerror', e => erros.push(String(e).slice(0, 200))); p.on('console', m => m.type() === 'error' && erros.push(m.text().slice(0, 200)));
  let fora = 0; await ctx.route(/^https?:/, r => { fora++; r.abort(); });
  p.setDefaultTimeout(240000);
  await p.goto('file://' + path.join(S, 'pastas', n, 'index.html'), { waitUntil: 'commit' }); 
  const tira = async (s) => p.screenshot({ path: path.join(F, `${n}-${s}.png`), timeout: 240000 });
  await p.waitForTimeout(3000); await tira('a');
  if (n.startsWith('site')) {
    const h = await p.evaluate(() => document.documentElement.scrollHeight);
    for (let y = 0; y < h; y += 500) { await p.evaluate(v => scrollTo(0, v), y); await p.waitForTimeout(150); }
    await p.evaluate(() => scrollTo(0, 768)); await p.waitForTimeout(900); await tira('b');
    await p.evaluate(() => scrollTo(0, 1700)); await p.waitForTimeout(900); await tira('c');
  } else { await p.waitForTimeout(4000); await tira('b'); await p.waitForTimeout(4000); await tira('c'); }
  await p.setViewportSize({ width: 390, height: 844 }); await p.reload(); await p.waitForTimeout(2500); await tira('cel');
  const larg = await p.evaluate(() => document.documentElement.scrollWidth);
  execFileSync('ffmpeg', ['-y', '-v', 'error', ...['a', 'b', 'c'].flatMap(s => ['-i', path.join(F, `${n}-${s}.png`)]), '-filter_complex', 'vstack=inputs=3,scale=900:-1', '-q:v', '4', path.join(F, `${n}-folha.jpg`)]);
  fs.writeFileSync(path.join(F, n + '.json'), JSON.stringify({ erros, pedidos_de_fora: fora, estoura_no_celular: larg > 391 }));
  console.log(n, erros.length, fora, larg); await ctx.close();
}
await Promise.all([1, 2, 3, 4].map(async () => { while (fila.length) { const n = fila.shift(); await uma(n).catch(e => console.log('FALHOU', n, String(e).slice(0, 120))); } }));   // 4 por vez
await b.close();
