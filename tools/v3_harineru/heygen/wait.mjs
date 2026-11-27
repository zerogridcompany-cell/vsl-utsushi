import { getOrCreateTab } from '~/.claude/skills/surasura/scripts/connect.mjs';
const { page } = await getOrCreateTab('heygen\\.com');
for(let i=0;i<60;i++){ const b=await page.innerText('body'); if(!/動画を作成しています/.test(b)||/ダウンロード|Download/.test(b)) break; await page.waitForTimeout(10000);}
console.log(page.url()); console.log((await page.innerText('body')).slice(0,700).replace(/\n+/g,' | '));
await page.screenshot({path:'step.png'}); process.exit(0)
