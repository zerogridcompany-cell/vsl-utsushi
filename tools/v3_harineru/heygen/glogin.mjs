import { getOrCreateTab, connect } from '~/.claude/skills/surasura/scripts/connect.mjs';
const { page } = await getOrCreateTab('heygen\\.com');
const ctx=page.context();
const [pop]=await Promise.all([ctx.waitForEvent('page',{timeout:15000}).catch(()=>null), page.mouse.click(720,395)]);
await page.waitForTimeout(8000);
const ps=ctx.pages().filter(p=>/accounts\.google/.test(p.url()));
for(const p of ps){ console.log('G',p.url().slice(0,80)); console.log((await p.innerText('body')).slice(0,400).replace(/\n+/g,' | ')); await p.screenshot({path:'g.png'}); }
console.log('main',page.url()); process.exit(0)
