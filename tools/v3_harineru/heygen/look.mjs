import { getOrCreateTab } from '~/.claude/skills/surasura/scripts/connect.mjs';
const { page } = await getOrCreateTab('heygen\\.com');
await page.setViewportSize({ width: 1440, height: 900 });
await page.goto(process.argv[2],{waitUntil:'domcontentloaded'}); await page.waitForTimeout(7000);
console.log(page.url()); console.log((await page.innerText('body')).slice(0,800).replace(/\n+/g,' | '));
await page.screenshot({path:'look.png'}); process.exit(0)
