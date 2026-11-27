import { getOrCreateTab } from '~/.agents/skills/surasura/scripts/connect.mjs';
const [wav,out]=process.argv.slice(2);
const { page } = await getOrCreateTab('heygen\\.com');
await page.setViewportSize({ width: 1440, height: 900 });
const T=(t)=>page.getByText(t,{exact:true}).first();
await page.goto('https://app.heygen.com/avatar/my-avatars/46ad09ca390240b7998cd03e15ffed58',{waitUntil:'domcontentloaded'}); await page.waitForTimeout(7000);
await T('動画で使用').click(); await page.waitForTimeout(6000);
await T('次へ：スクリプト').click(); await page.waitForTimeout(5000); await page.getByText('アップロード',{exact:true}).first().waitFor({timeout:60000});
await T('アップロード').click(); await page.waitForTimeout(3000);
const [fc]=await Promise.all([page.waitForEvent('filechooser',{timeout:20000}), page.getByText('音声ファイルを選択').first().click()]);
await fc.setFiles(wav); await page.waitForTimeout(25000);
await page.screenshot({path:"pre.png"}); await T("次へ: 配信").click(); await page.waitForTimeout(6000);
await T('動画を生成').click(); await page.waitForTimeout(15000);
console.log('submitted', page.url());
for(let i=0;i<200;i++){ let b='';try{b=await page.innerText('body',{timeout:20000});}catch(e){} if(/動画をダウンロード|ダウンロード/.test(b) && !/仕上げ中|動画を作成しています/.test(b)) break; await page.waitForTimeout(10000);}
await page.waitForTimeout(10000);
await page.getByText('ダウンロード',{exact:true}).last().click(); await page.waitForTimeout(3000);
const [dl]=await Promise.all([page.waitForEvent('download',{timeout:180000}), page.locator('[role=dialog]').getByText(/ダウンロード|Download/).last().click()]);
await dl.saveAs(out); console.log('saved',out); process.exit(0)
