import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { chromium } from 'playwright-core'

// Original 48-grid icon set for the Endfield-inspired "field terminal" PPT system.
// Common symbols (orbit, signal, layers, shield, etc.) drawn from scratch; not copied from the game.
const icons = {
  signal: `
    <circle cx="24" cy="10" r="2.1" fill="currentColor" stroke="none"/>
    <path d="M17.6 18.2a9 9 0 0 1 12.8 0"/>
    <path d="M12.6 23.6a16 16 0 0 1 22.8 0"/>
    <path d="M24 26v12M15 41h18"/>`,
  orbit: `
    <circle cx="24" cy="24" r="10.5"/>
    <ellipse cx="24" cy="25" rx="20" ry="6.8" transform="rotate(-28 24 25)"/>
    <circle cx="37.8" cy="14.6" r="2.3" fill="currentColor" stroke="none"/>
    <circle cx="24" cy="24" r="2" fill="currentColor" stroke="none"/>`,
  layers: `
    <path d="M24 7 42 16.5 24 26 6 16.5Z"/>
    <path d="M6 24.5 24 34 42 24.5"/>
    <path d="M6 32 24 41.5 42 32"/>`,
  lens: `
    <circle cx="24" cy="24" r="14.5"/>
    <circle cx="24" cy="24" r="7.2"/>
    <path d="M24 4.5V11M24 37v6.5M4.5 24H11M37 24h6.5"/>
    <circle cx="24" cy="24" r="2" fill="currentColor" stroke="none"/>`,
  map: `
    <path d="M7 11.5 17.5 7l13 4.5L41 7v29.5L30.5 41l-13-4.5L7 41Z"/>
    <path d="M17.5 7v29.5M30.5 11.5V41"/>
    <path d="M11 24.5c3-4.5 5.5 2.5 8.5-.5M26.5 23c3-4 5.5 2.5 8.5-.5"/>`,
  cube: `
    <path d="M24 6.5 41 16v16.5L24 42 7 32.5V16Z"/>
    <path d="M7 16 24 25.5 41 16M24 25.5V42"/>`,
  bolt: `
    <path d="M24 5.5 41 15v18.5L24 43 7 33.5V15Z"/>
    <path d="M26.5 13.5 16.5 26H24l-2.5 9L32 22h-7.5Z" fill="currentColor" stroke="none"/>`,
  node: `
    <circle cx="24" cy="9.5" r="4"/><circle cx="10" cy="35" r="4"/><circle cx="38" cy="35" r="4"/>
    <path d="M21.6 13.3 12.4 31.2M26.4 13.3l9.2 17.9M14 35h20"/>
    <circle cx="24" cy="25" r="2.2" fill="currentColor" stroke="none"/>`,
  compass: `
    <circle cx="24" cy="24" r="17"/>
    <path d="M31 17 27 27l-10 4 4-10Z" fill="currentColor" stroke="none"/>
    <path d="M24 4.5V8M24 40v3.5M4.5 24H8M40 24h3.5"/>`,
  book: `
    <path d="M6 11c6-2 12-2 18 1v28c-6-3-12-3-18-1Z"/>
    <path d="M42 11c-6-2-12-2-18 1v28c6-3 12-3 18-1Z"/>
    <path d="M24 12v28M11 18c3-.6 5-.6 8 0M11 24c3-.6 5-.6 8 0M29 18c3-.6 5-.6 8 0"/>`,
  shield: `
    <path d="M24 5.5 39 10.5v12c0 9-6 15.5-15 20-9-4.5-15-11-15-20v-12Z"/>
    <path d="m16.5 23 5.2 5.2L31 17"/>`,
  terminal: `
    <rect x="5" y="8" width="38" height="27" rx="1.8"/>
    <path d="m13 17 5 5-5 5M22 27h9"/>
    <path d="M17 41h14M24 35v6"/>`,
  waveform: `
    <path d="M6.5 24v5M12 18v12M17.5 12v24M23 20v8M28.5 8v32M34 16v16M39 21v6M43 24v2"/>`,
  target: `
    <circle cx="24" cy="24" r="15"/>
    <circle cx="24" cy="24" r="5.8"/>
    <path d="M24 4v7M24 37v7M4 24h7M37 24h7"/>`,
  battery: `
    <rect x="5" y="15" width="33" height="18" rx="2"/>
    <path d="M43 21v6"/>
    <path d="M10.5 20.5v7M16 20.5v7M21.5 20.5v7M27 20.5v7"/>`,
  tool: `
    <path d="M32.5 7.5a10.2 10.2 0 0 0-9.3 14L8.4 36.3a3.3 3.3 0 0 0 4.7 4.7l14.8-14.8a10.2 10.2 0 0 0 13.8-10l-6.2 2.1-4.5-4.5 2.1-6.2Z"/>`,
  download: `
    <path d="M24 6.5v23M15 20.5l9 9 9-9M7 32v8h34v-8"/>`,
  lock: `
    <rect x="9" y="21" width="30" height="20" rx="2"/>
    <path d="M16 21v-5a8 8 0 0 1 16 0v5"/>
    <circle cx="24" cy="30" r="2.3" fill="currentColor" stroke="none"/>
    <path d="M24 32v5"/>`,
  chevrons: `
    <path d="m11 11 13 13-13 13M24 11l13 13-13 13"/>`,
  plus: `
    <path d="M24 7v34M7 24h34"/>`,
  warning: `
    <path d="M24 5.5 44.5 41h-41Z"/>
    <path d="M24 17v12"/>
    <circle cx="24" cy="35" r="1.8" fill="currentColor" stroke="none"/>`,
  message: `
    <path d="M6 9h36v25H22.5l-8.5 8v-8H6Z"/>
    <circle cx="15.5" cy="21.5" r="1.7" fill="currentColor" stroke="none"/>
    <circle cx="24" cy="21.5" r="1.7" fill="currentColor" stroke="none"/>
    <circle cx="32.5" cy="21.5" r="1.7" fill="currentColor" stroke="none"/>`,
  sun: `
    <circle cx="24" cy="24" r="8"/>
    <path d="M24 4.5V11M24 37v6.5M4.5 24H11M37 24h6.5M10.5 10.5l4.6 4.6M32.9 32.9l4.6 4.6M37.5 10.5l-4.6 4.6M15.1 32.9l-4.6 4.6"/>`,
  flag: `
    <path d="M11 42V6"/>
    <path d="M11 8h27l-6.5 8L38 24H11"/>`,
}

const outDir = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', 'endfield-icons')
const svgDir = path.join(outDir, 'svg')
fs.mkdirSync(svgDir, { recursive: true })
const names = Object.keys(icons)
const svgWrap = (inner) => `<svg viewBox="0 0 48 48" xmlns="http://www.w3.org/2000/svg" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">${inner}</svg>`
for (const name of names) {
  const svg = svgWrap(icons[name])
  fs.writeFileSync(path.join(svgDir, `${name}.svg`), svg)
}
const cells = names.map((n) => `<div class="cell" data-name="${n}">${svgWrap(icons[n])}</div>`).join('\n')
const wrap = (color) => `<!doctype html><html><head><meta charset="utf-8"><style>
  html,body{margin:0;background:transparent}
  #sheet{display:grid;grid-template-columns:repeat(6,96px);gap:0;width:max-content}
  .cell{width:96px;height:96px;display:flex;align-items:center;justify-content:center;color:${color}}
  .cell svg{width:78px;height:78px;display:block}
</style></head><body><div id="sheet">${cells}</div></body></html>`

const browser = await chromium.launch({ channel: 'chrome', headless: true })
try {
  for (const [variant, color] of [['', '#F5F5F3'], ['-yellow', '#E9DD3E'], ['-ink', '#171819']]) {
    const page = await browser.newPage({ viewport: { width: 700, height: 500 }, deviceScaleFactor: 2 })
    await page.setContent(wrap(color))
    for (let i = 0; i < names.length; i++) {
      const el = page.locator('.cell').nth(i)
      await el.screenshot({ path: path.join(outDir, `${names[i]}${variant}.png`), omitBackground: true })
    }
    await page.close()
  }
} finally {
  await browser.close()
}
console.log('icons', names.length, 'written to', outDir)



