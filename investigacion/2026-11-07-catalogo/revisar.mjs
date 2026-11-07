import { readFileSync, writeFileSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { spawnSync } from 'node:child_process';
const root = resolve(import.meta.dirname, '../..');
const configs = JSON.parse(readFileSync(join(import.meta.dirname, 'produccion.json'), 'utf8'));
for (const c of configs.filter(c => !process.argv[2] || c.key === process.argv[2])) {
  const dir = join(root, 'videos', c.folder), t = JSON.parse(readFileSync(join(dir, 'timeline.json'), 'utf8'));
  const times = [...new Set([0, .5, 1.5, ...t.scenes.flatMap(s => [s.start + Math.min(.9, s.duration / 3), s.start + s.duration * .7]), t.duration - .1].map(n => Math.round(n * 100) / 100))].sort((a,b)=>a-b);
  const r = spawnSync(process.execPath, [join(root, 'node_modules/hyperframes/dist/cli.js'), 'snapshot', '--at', times.join(',')], { cwd: dir, encoding: 'utf8' });
  writeFileSync(join(root, '_tmp', `snapshot-${c.key}-campana.log`), r.stdout + r.stderr);
  if (r.status !== 0) throw Error(r.stderr || r.stdout);
  console.log(c.key, (r.stdout.match(/snapshots saved to (.*)/) || [])[1]);
}
