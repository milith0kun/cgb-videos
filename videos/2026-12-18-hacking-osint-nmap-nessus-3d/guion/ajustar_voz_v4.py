"""Voz más pausada: parte de la voz cruda (44,2 s), recorta solo pausas largas y acelera poco."""
import json,io,subprocess,sys,difflib,unicodedata,re
sys.stdout.reconfigure(encoding='utf-8')
TEMPO=float(sys.argv[1]) if len(sys.argv)>1 else 1.1
GAP=float(sys.argv[2]) if len(sys.argv)>2 else .3
THR=float(sys.argv[3]) if len(sys.argv)>3 else .5
norm=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
V3=json.load(io.open('assets/transcript-v3.json',encoding='utf-8'))
DG=json.load(io.open('assets/raw-nova.json',encoding='utf-8'))
a=[norm(w['text']) for w in V3];b=[norm(w['word']) for w in DG]
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
raw=[None]*len(V3)
for blk in sm.get_matching_blocks():
    for k in range(blk.size): raw[blk.a+k]=(DG[blk.b+k]['start'],DG[blk.b+k]['end'])
# interpolar los no emparejados
for i,r in enumerate(raw):
    if r is None:
        j=i-1
        while j>=0 and raw[j] is None:j-=1
        k=i+1
        while k<len(raw) and raw[k] is None:k+=1
        t0=raw[j][1] if j>=0 else 0;t1=raw[k][0] if k<len(raw) else t0+.3
        n=1;m=1
        for x in range(j+1,k):pass
        cnt=k-j-1;pos=i-j-1
        s=t0+(t1-t0)*pos/cnt;e=t0+(t1-t0)*(pos+.8)/cnt
        raw[i]=(s,e)
words=[{**w,'start':raw[i][0],'end':raw[i][1]} for i,w in enumerate(V3)]
print('sin emparejar:',sum(1 for x in sm.get_matching_blocks() for _ in [0])-1,'bloques; palabras',len(V3),len(DG))
cuts=[(x['end']+GAP/2,y['start']-GAP/2) for x,y in zip(words,words[1:]) if y['start']-x['end']>THR]
keep=[];c=max(words[0]['start']-.05,0)
for c0,c1 in cuts: keep.append((c,c0));c=c1
keep.append((c,words[-1]['end']+.35))
def mapt(t):
    acc=0
    for x,y in keep:
        if x<=t<=y: return acc+t-x
        if t<x: return acc
        acc+=y-x
    return acc
f2=''.join(f'[0:a]atrim={x:.3f}:{y:.3f},asetpts=PTS-STARTPTS[s{i}];' for i,(x,y) in enumerate(keep))
f2+=''.join(f'[s{i}]' for i in range(len(keep)))+f'concat=n={len(keep)}:v=0:a=1,atempo={TEMPO}[o]'
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i','assets/voz-raw-v3.wav','-filter_complex',f2,'-map','[o]','-b:a','192k','assets/voz-v4.mp3'],check=True)
out=[{**w,'start':round(mapt(w['start'])/TEMPO,3),'end':round(mapt(w['end'])/TEMPO,3)} for w in words]
io.open('assets/transcript-v4.json','w',encoding='utf-8').write(json.dumps(out,ensure_ascii=False,indent=1))
print('palabras emparejadas con huecos:',sum(1 for r in raw if r is None))
print('fin voz',out[-1]['end'],'cortes',len(cuts))
