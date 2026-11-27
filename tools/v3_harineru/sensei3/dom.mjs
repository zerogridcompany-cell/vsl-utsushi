import { getOrCreateTab } from '~/.claude/skills/surasura/scripts/connect.mjs';
const { page } = await getOrCreateTab('heygen\\.com');
const r=await page.evaluate(()=>[...document.querySelectorAll('button,[role=button],[role=radio],input')].filter(e=>e.offsetParent).map(e=>({t:e.tagName,txt:(e.innerText||e.value||'').slice(0,40),dis:e.disabled,aria:e.getAttribute('aria-label'),r:JSON.stringify(e.getBoundingClientRect().toJSON?e.getBoundingClientRect().toJSON():{})})));
console.log(JSON.stringify(r,null,0)); process.exit(0)
