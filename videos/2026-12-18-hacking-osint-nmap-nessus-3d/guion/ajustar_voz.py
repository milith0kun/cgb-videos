import json,io,subprocess,sys
sys.stdout.reconfigure(encoding='utf-8')
T=json.load(io.open('transcript-original.json',encoding='utf-8-sig'))
TEMPO=1.22;GAP=.15
# segmentos a conservar (en tiempo original)
segs=[];start=0.05;p=T[0]['start']
cuts=[]  # (inicio_corte, fin_corte)
for a,b in zip(T,T[1:]):
    g=b['start']-a['end']
    if g>.3: cuts.append((a['end']+GAP/2,b['start']-GAP/2))
keep=[];cur=max(T[0]['start']-.05,0)
for c0,c1 in cuts: keep.append((cur,c0));cur=c1
keep.append((cur,T[-1]['end']+.25))
def mapt(t):
    acc=0
    for a,b in keep:
        if a<=t<=b: return (acc+t-a)
        acc+=b-a
    # t dentro de un corte: pegarlo al final del tramo previo
    acc=0
    for a,b in keep:
        if t<a: return acc
        acc+=b-a
    return acc
fc=''.join(f'[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[s{i}];' for i,(a,b) in enumerate(keep))
fc+=''.join(f'[s{i}]' for i in range(len(keep)))+f'concat=n={len(keep)}:v=0:a=1,atempo={TEMPO}[o]'
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i','voz-original.mp3','-filter_complex',fc,'-map','[o]','-b:a','192k','voz.mp3'],check=True)
out=[{**w,'start':round(mapt(w['start'])/TEMPO,3),'end':round(mapt(w['end'])/TEMPO,3)} for w in T]
io.open('transcript.json','w',encoding='utf-8').write(json.dumps(out,ensure_ascii=False,indent=1))
for w in out: print(w['start'],w['end'],w['text'])
