"""Compone la voz de 35 s: gancho + respuesta nueva + cuerpo aprobado + cierre nuevo; recorta pausas y acelera."""
import json,io,subprocess,sys,os
sys.stdout.reconfigure(encoding='utf-8')
A='../_tmp-voz-a/assets/';B='../_tmp-voz-b/assets/'
ld=lambda p:json.load(io.open(p,encoding='utf-8-sig'))
O=ld('assets/transcript-original.json');SA=ld(A+'transcript.json');SB=ld('../_tmp-voz-d/assets/transcript.json');SC=ld('../_tmp-voz-c/assets/transcript.json')
TEMPO=1.22;GAP=.15;JA=.28;JB=.3
iA=[i for i,w in enumerate(O) if w['text'].startswith('atacar')][0]
iP=[i for i,w in enumerate(O) if w['text'].startswith('reconocimiento')][0]
iC=[i for i,w in enumerate(O) if w['text'].startswith('corriges')][0]
# (archivo, desde, hasta, palabras)
parts=[('assets/voz-original.mp3',O[0]['start']-.05,O[iA]['end']+.12,O[:iA+1]),
       (A+'voz.mp3',SA[0]['start']-.05,SA[-1]['end']+.1,SA),
       ('../_tmp-voz-c/assets/voz.mp3',SC[0]['start']-.12,SC[-1]['end']+.08,SC),
       ('assets/voz-original.mp3',O[iP]['start']-.05,O[iC]['end']+.15,O[iP:iC+1]),
       ('../_tmp-voz-d/assets/voz.mp3',SB[0]['start']-.18,SB[-1]['end']+.25,SB)]
gaps=[0,JA,JA,.08,JB]
inp=[];fc='';words=[];cur=0
for k,(f,a,b,ws) in enumerate(parts):
    a=max(a,0);inp+=['-i',f]
    pad=gaps[k]
    fc+=f'[{k}:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,adelay={int(pad*1000)}:all=1[p{k}];'
    cur+=pad
    for w in ws: words.append({**w,'start':w['start']-a+cur,'end':w['end']-a+cur})
    cur+=b-a
fc+=''.join(f'[p{k}]' for k in range(len(parts)))+f'concat=n={len(parts)}:v=0:a=1[o]'
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y',*inp,'-filter_complex',fc,'-map','[o]','-ar','44100','assets/voz-raw-v3.wav'],check=True)
# recorte de pausas > .3 s y aceleración
cuts=[(a['end']+GAP/2,b['start']-GAP/2) for a,b in zip(words,words[1:]) if b['start']-a['end']>.3]
keep=[];c=max(words[0]['start']-.05,0)
for c0,c1 in cuts: keep.append((c,c0));c=c1
keep.append((c,words[-1]['end']+.25))
def mapt(t):
    acc=0
    for a,b in keep:
        if a<=t<=b: return acc+t-a
        if t<a: return acc
        acc+=b-a
    return acc
f2=''.join(f'[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[s{i}];' for i,(a,b) in enumerate(keep))
f2+=''.join(f'[s{i}]' for i in range(len(keep)))+f'concat=n={len(keep)}:v=0:a=1,atempo={TEMPO}[o]'
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i','assets/voz-raw-v3.wav','-filter_complex',f2,'-map','[o]','-b:a','192k','assets/voz-v3.mp3'],check=True)
out=[{**w,'start':round(mapt(w['start'])/TEMPO,3),'end':round(mapt(w['end'])/TEMPO,3)} for w in words]
io.open('assets/transcript-v3.json','w',encoding='utf-8').write(json.dumps(out,ensure_ascii=False,indent=1))
print(' | '.join('%s %.2f'%(w['text'],w['start']) for w in out))
