import { getOrCreateTab } from '~/.claude/skills/surasura/scripts/connect.mjs';
const { page } = await getOrCreateTab('heygen\\.com');
console.log(page.url()); await page.screenshot({ path: process.argv[2] });
console.log((await page.innerText('body')).slice(0,600).replace(/\n+/g,' | '));
process.exit(0)
