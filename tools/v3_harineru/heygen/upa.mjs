import { getOrCreateTab } from '~/.claude/skills/surasura/scripts/connect.mjs';
const { page } = await getOrCreateTab('heygen\\.com');
const fi=page.locator('input[type=file]'); console.log('file inputs',await fi.count());
if(await fi.count()) await fi.first().setInputFiles(process.argv[2]);
else { const [fc]=await Promise.all([page.waitForEvent('filechooser',{timeout:15000}), page.getByText(/アップロード|ファイルを選択|参照/).last().click()]); await fc.setFiles(process.argv[2]); }
await page.waitForTimeout(20000);
console.log((await page.innerText('body')).slice(0,900).replace(/\n+/g,' | '));
await page.screenshot({path:'step.png'}); process.exit(0)
