import { getOrCreateTab } from '~/.claude/skills/surasura/scripts/connect.mjs';
const { page, context } = await getOrCreateTab('heygen\\.com');
context.on('page', p=>console.log('newpage',p.url()));
await page.goto('https://app.heygen.com/login',{waitUntil:'domcontentloaded'}); await page.waitForTimeout(6000);
console.log(page.url());
await page.evaluate(()=>{const s=[...document.querySelectorAll('span')].find(e=>e.innerText.trim()==='Google で続行'); (s.closest('button')||s).click();});
await page.waitForTimeout(10000);
for(const p of context.pages()) console.log('P',p.url().slice(0,150));
const g=context.pages().find(p=>/accounts\.google/.test(p.url()));
if(g){ console.log((await g.innerText('body')).slice(0,500).replace(/\n+/g,' | ')); await g.screenshot({path:'g.png'});}
else { console.log((await page.innerText('body')).slice(0,300)); await page.screenshot({path:'g.png'}); }
process.exit(0)
