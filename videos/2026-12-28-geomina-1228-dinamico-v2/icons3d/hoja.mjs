import {chromium} from 'playwright';
import {readdirSync, readFileSync} from 'node:fs';
const d = new URL('../assets/i3d/', import.meta.url);
const b = await chromium.launch({channel: 'chrome'});
const p = await b.newPage({viewport: {width: 1320, height: 440}});
await p.setContent('<body style="margin:0;background:#dde1e8;display:flex;flex-wrap:wrap">' + readdirSync(d).map(f => `<div style="width:220px;height:220px;background:url(data:image/webp;base64,${readFileSync(new URL(f, d)).toString('base64')}) 0 0/1760px 1320px"></div>`).join('') + '</body>');
await p.screenshot({path: process.argv[2]});
await b.close();
