import { getOrCreateTab } from '~/.claude/skills/surasura/scripts/connect.mjs';
const { page } = await getOrCreateTab('heygen\\.com');
await page.waitForTimeout(15000);
await page.getByText('ダウンロード',{exact:true}).last().click(); await page.waitForTimeout(3000);
console.log((await page.innerText('body')).slice(-600).replace(/\n+/g,' | '));
await page.screenshot({path:'step.png'});
const opt=page.getByText(/^(1080p|1080P|動画|MP4)$/); console.log('opts',await opt.count());
try{
 const [dl]=await Promise.all([page.waitForEvent('download',{timeout:120000}), (async()=>{ const b=page.locator('[role=dialog]').getByText(/ダウンロード|Download/).last(); if(await b.count()) await b.click(); else if(await opt.count()) await opt.first().click(); })()]);
 await dl.saveAs(process.argv[2]); console.log('saved');
}catch(e){console.log('ERR',e.message.slice(0,200)); await page.screenshot({path:'step.png'});}
process.exit(0)
