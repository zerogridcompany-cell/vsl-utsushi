import { connect } from '~/.claude/skills/surasura/scripts/connect.mjs';
const { context } = await connect();
const page=await context.newPage(); await page.setViewportSize({width:1440,height:900});
await page.goto('https://app.heygen.com/avatar-video/cde9670fbe184084931ad3a425dd1ad9',{waitUntil:'domcontentloaded'}); await page.waitForTimeout(12000);
const b=await page.innerText('body'); console.log(b.slice(0,500).replace(/\n+/g,' | '));
await page.screenshot({path:'dl2.png'});
try{
 await page.getByText('ダウンロード',{exact:true}).last().click(); await page.waitForTimeout(3000);
 await page.screenshot({path:'dl2b.png'});
 const [dl]=await Promise.all([page.waitForEvent('download',{timeout:240000}), page.locator('[role=dialog]').getByText(/ダウンロード|Download/).last().click()]);
 await dl.saveAs(process.argv[2]); console.log('saved');
}catch(e){console.log('ERR',e.message.slice(0,300)); await page.screenshot({path:'dl2b.png'});}
await page.close(); process.exit(0)
