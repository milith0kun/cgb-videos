from pathlib import Path
from subprocess import run
import json
base=Path(__file__).resolve().parents[1]/'assets'
words=json.loads((base/'transcript-original.json').read_text(encoding='utf-8-sig'))
segments=[(0,3.64,0,1.00,0,7),(3.85,7.77,3.97,1.04,7,15),(7.81,13.72,7.96,1.195,15,24),(13.81,19.60,12.96,1.175,24,36),(19.74,25.60,17.95,1.172,36,48),(25.72,33.28,22.96,1.12,48,61)]
fx=[]
for i,(a,b,t,r,j,k) in enumerate(segments):
    fx.append(f'[0:a]atrim=start={a}:end={b},asetpts=PTS-STARTPTS,atempo={r},afade=t=in:d=0.012,afade=t=out:st={(b-a)/r-0.036}:d=0.03,adelay={round(t*1000)}:all=1[c{i}]')
    for w in words[j:k]:
        for key in ['start','end']: w[key]=round((w[key]-a)/r+t,3)
fx.append(''.join(f'[c{i}]' for i in range(6))+'amix=inputs=6:normalize=0,apad,atrim=duration=30,volume=-3dB[voz]')
run(['ffmpeg','-v','error','-y','-i',base/'voz-original.mp3','-filter_complex',';'.join(fx),'-map','[voz]','-ar','48000','-b:a','256k',base/'voz.mp3'],check=True)
(base/'transcript.json').write_text(json.dumps(words,ensure_ascii=False,indent=2),encoding='utf8')
print(' '.join(str(w['start'])+' '+w['text'] for w in words))
