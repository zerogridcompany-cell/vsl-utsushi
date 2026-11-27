import { getOrCreateTab } from '~/.claude/skills/surasura/scripts/connect.mjs';
const { page } = await getOrCreateTab('heygen\\.com');
await page.goto('https://app.heygen.com/avatar',{waitUntil:'domcontentloaded'}); await page.waitForTimeout(6000);
const b=await page.innerText('body'); console.log(page.url(), /無料プラン/.test(b)?'FREE':'not-free', /ログイン|Log in|Sign in/.test(b)?'LOGIN-PAGE':'');
await page.screenshot({path:'chk.png'}); process.exit(0)
