import { getOrCreateTab } from '~/.claude/skills/surasura/scripts/connect.mjs';
const { page } = await getOrCreateTab('heygen\\.com');
const [fc] = await Promise.all([page.waitForEvent('filechooser',{timeout:20000}), page.getByText('写真をアップロード',{exact:true}).first().click()]);
await fc.setFiles(process.argv[2]); await page.waitForTimeout(20000);
console.log((await page.innerText('body')).slice(0,900).replace(/\n+/g,' | '));
await page.screenshot({path:'step.png'}); process.exit(0)
