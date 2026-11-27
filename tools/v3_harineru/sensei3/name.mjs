import { getOrCreateTab } from '~/.claude/skills/surasura/scripts/connect.mjs';
const { page } = await getOrCreateTab('heygen\\.com');
const inp=page.getByPlaceholder(/名前|name/i).first(); if(await inp.count()) await inp.fill(process.argv[2]); else { await page.getByText("アバターに名前を付ける").click(); await page.keyboard.type(process.argv[2]); } await page.waitForTimeout(1000);
await page.getByText('続行',{exact:true}).first().click(); await page.waitForTimeout(8000);
console.log(page.url()); console.log((await page.innerText('body')).slice(0,900).replace(/\n+/g,' | '));
await page.screenshot({path:'step.png'}); process.exit(0)
