// usage: node pixabay_search.mjs "<query>" [vertical|horizontal|all] [pages=1]
import { connect } from '~/.claude/skills/surasura/scripts/connect.mjs';
const q=process.argv[2], ori=process.argv[3]||'vertical', pages=+(process.argv[4]||1);
const { browser, newTab } = await connect(); const page = await newTab();
const out=[];
try{
 for(let p=1;p<=pages;p++){
  await page.goto(`https://pixabay.com/videos/search/${encodeURIComponent(q)}/?${ori!=='all'?'orientation='+ori+'&':''}pagi=${p}`,{waitUntil:'domcontentloaded',timeout:45000});
  await page.waitForTimeout(2500);
  const bu = await page.evaluate(()=>window.__BOOTSTRAP_URL__);
  const j = await page.evaluate(async u=>{const r=await fetch(u);return r.json();}, bu);
  const res = j?.page?.results || j?.results || [];
  if(p===1 && !res.length) console.error('keys', Object.keys(j), JSON.stringify(j).slice(0,800));
  for(const x of res){ out.push({id:x.id, page:'https://pixabay.com'+(x.href||''), alt:x.alt||x.name, w:x.width, h:x.height, dur:x.duration, user:x.user?.username, isAi:x.isAiGenerated, sources:x.sources, tags:x.tags}); }
 }
 console.log(JSON.stringify(out,null,1));
} finally { await page.close(); browser.close(); }
