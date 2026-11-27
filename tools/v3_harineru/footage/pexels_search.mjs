// usage: node pexels_search.mjs "<query>" [portrait|landscape|all] [pages=1]
import { connect } from '~/.claude/skills/surasura/scripts/connect.mjs';
const q = process.argv[2], ori = process.argv[3]||'portrait', pages=+(process.argv[4]||1);
const { browser, newTab } = await connect();
const page = await newTab();
const out=[];
try {
  for (let p=1;p<=pages;p++){
    const u = `https://www.pexels.com/search/videos/${encodeURIComponent(q)}/?${ori!=='all'?'orientation='+ori+'&':''}page=${p}`;
    await page.goto(u, { waitUntil: 'domcontentloaded', timeout: 45000 });
    await page.waitForTimeout(2500);
    const nd = await page.evaluate(()=>document.getElementById('__NEXT_DATA__')?.textContent||'{}');
    const arr = JSON.parse(nd)?.props?.pageProps?.initialData?.data||[];
    for (const it of arr){ const a=it.attributes||{}; if(it.type!=='video') continue;
      const files=(a.video?.video_files||[]).filter(f=>f.link).sort((x,y)=>(y.width*y.height)-(x.width*x.height));
      out.push({id:a.id, slug:a.slug, title:a.title, desc:a.description, w:a.width, h:a.height, dur:a.duration, fps:a.fps, license:a.license, user:[a.user?.first_name,a.user?.last_name].filter(Boolean).join(' '), page:`https://www.pexels.com/video/${a.slug}-${a.id}/`, thumb:a.video?.thumbnail||a.image?.medium, best:files[0]?.link, best_wh:files[0]?`${files[0].width}x${files[0].height}`:null, files:files.map(f=>`${f.width}x${f.height} ${f.link}`).slice(0,4), tags:(a.tags||[]).map(t=>t.name).slice(0,15)});
    }
  }
  console.log(JSON.stringify(out,null,1));
} finally { await page.close(); browser.close(); }
