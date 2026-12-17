import { execFileSync } from 'node:child_process';
import { writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { transcribeWords, loadASR } from '../../../repos/explainroo/src/models.js';

process.env.EXPLAINROO_CACHE ||= 'C:/Users/User/.cache/explainroo';
process.env.EXPLAINROO_OFFLINE = '1';
const clips = process.argv.length > 2 ? process.argv.slice(2) : ['122559','122631','122749','122819'];
for (const id of clips) {
  const base = join(import.meta.dirname, id);
  const pcm = execFileSync('ffmpeg', [
    '-v', 'error', '-i', base + '.mp3', '-vn', '-ac', '1', '-ar', '16000', '-f', 'f32le', 'pipe:1'
  ], {maxBuffer: 16000000, windowsHide: true});
  const samples = new Float32Array(pcm.buffer.slice(pcm.byteOffset, pcm.byteOffset + pcm.length));
  let result;
  if (id === '122631') {
    // Las pausas de esta toma separan los tres bloques de habla.
    // Acotar el contexto evita que Whisper repita el diálogo del rodaje.
    const asr = await loadASR({language:'es'});
    const words = [];
    for (const [start, end] of [[0, 23.6], [23.6, 32.5], [32.5, 44.5], [44.5, samples.length/16000]]) {
      const slice = samples.slice(Math.round(16000*start), Math.round(16000*end));
      const r = await asr(slice, {language:'es', task:'transcribe', return_timestamps:'word',
        max_new_tokens: Math.ceil(6*(end-start)), no_repeat_ngram_size: 4});
      console.log(start, end, r.text);
      for (const c of r.chunks) {
        const t0 = +(start + (c.timestamp[0] ?? 0)).toFixed(2);
        const t1 = +(start + (c.timestamp[1] ?? c.timestamp[0] ?? 0)).toFixed(2);
        if (t0 < end) words.push({text:c.text.trim(), start:t0, end:Math.min(t1,end)});
      }
    }
    result = {text: words.map(w=>w.text).join(' '), words};
  } else {
    result = await transcribeWords(samples, {language:'es'});
  }
  writeFileSync(base + '.json', JSON.stringify(result, null, 2) + '\n');
  console.log(id, samples.length / 16000, result.words.length, result.text);
}
