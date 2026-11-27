import { connect } from '~/.claude/skills/surasura/scripts/connect.mjs';
const { context } = await connect();
const page=await context.newPage();
try{ await page.goto('https://app.heygen.com/avatar/my-avatars',{waitUntil:'domcontentloaded'}); await page.waitForTimeout(6000);
const b=await page.innerText('body'); console.log(/harineru sensei v2/.test(b)?'LOGGED':'NO'); }catch(e){console.log('ERR')}
await page.close(); process.exit(0)
