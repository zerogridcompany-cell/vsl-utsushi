import { connect } from '~/.claude/skills/surasura/scripts/connect.mjs';
const { browser } = await connect();
for(const c of browser.contexts()) for(const p of c.pages()) console.log(p.url().slice(0,120));
process.exit(0)
