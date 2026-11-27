import { getOrCreateTab } from '~/.claude/skills/surasura/scripts/connect.mjs';
const { page } = await getOrCreateTab('heygen\\.com');
await page.setViewportSize({ width: 1440, height: 900 });
const act=process.argv[2], arg=process.argv[3];
if(act==='click') { await page.getByText(arg,{exact:true}).first().click(); }
if(act==='clickxy') { const [x,y]=arg.split(',').map(Number); await page.mouse.click(x,y); }
if(act==='goto') await page.goto(arg,{waitUntil:'domcontentloaded'});
if(act==='file') { await page.locator('input[type=file]').first().setInputFiles(arg); }
await page.waitForTimeout(Number(process.argv[4]||4000));
console.log(page.url()); 
const dlg=page.locator('[role=dialog]'); const txt=(await dlg.count())? await dlg.last().innerText(): (await page.innerText('body')).slice(0,900);
console.log(txt.replace(/\n+/g,' | ').slice(0,900));
await page.screenshot({path:'step.png'}); process.exit(0)
