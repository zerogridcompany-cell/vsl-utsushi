import { connect, openLoginTab } from '~/.claude/skills/surasura/scripts/connect.mjs';
const { context } = await connect();
for(const p of context.pages()) if(/accounts\.google/.test(p.url())) await p.close();
await openLoginTab('https://app.heygen.com/login'); process.exit(0)
