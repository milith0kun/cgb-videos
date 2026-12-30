"""Banda sonora original (sintetizada con numpy) + efectos sincronizados + voz. Sale assets/mezcla.wav a −14 LUFS."""
import json, re, subprocess
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
P=Path(__file__).resolve().parent; K=P.parents[1]/"kits/explicativos/musica/sfx"; SR=48000; DUR=float(re.search(r"DUR=([\d.]+)",(P/"3d/tiempos.js").read_text(encoding="utf-8"))[1]); N=int(SR*DUR)
w=json.loads((P/"assets/tiempos.json").read_text(encoding="utf-8")) if (P/"assets/tiempos.json").exists() else []; rg=np.random.default_rng(4)
def W(s,n=0): return [x["start"] for x in w if re.sub(r"[^a-záéíóúñ]","",x["text"].lower())==s][n]
def tt(d): return np.arange(int(d*SR))/SR
def filt(x,f,t="low",o=2): return sosfilt(butter(o,f,t,fs=SR,output="sos"),x)
def env(n,a,d,s=0,r=.05):
    t=np.arange(n)/SR; T=n/SR; e=np.minimum(1,t/max(a,1e-4))*(s+(1-s)*np.exp(-np.maximum(0,t-a)/d)); return e*np.clip((T-t)/r,0,1)
hz=lambda m:440*2**((m-69)/12)
mus=np.zeros((N+SR*4,2)); fx=np.zeros((N+SR*4,2)); rv=np.zeros((N+SR*4,2))
def pon(b,x,t,g=1,p=0,rev=0):
    i=int(t*SR); 
    if i<0: x=x[-i:]; i=0
    x=x[:len(b)-i]; e=np.stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)],1)*g*1.3 if x.ndim==1 else x*g
    b[i:i+len(e)]+=e
    if rev: rv[i:i+len(e)]+=e*rev
# instrumentos
def pad(ms,d,br=900,a=.8):
    t=tt(d); o=np.zeros((len(t),2))
    for m in ms:
        for k,dt in enumerate((-.07,.05,.0,.09)):
            f=hz(m+dt); s=sum(np.sin(2*np.pi*f*h*t+k*1.7+h)/h**1.25 for h in range(1,9)); o[:,k%2]+=s
    o=filt(o.T,br).T; e=np.clip(t/a,0,1)*np.clip((d-t)/1.0,0,1); return o*e[:,None]*(1+.12*np.sin(2*np.pi*.23*t))[:,None]*.05
def marimba(m,d=.7): t=tt(d); f=hz(m); return (np.sin(2*np.pi*f*t)*np.exp(-t/.22)+.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t/.05)+.12*np.sin(2*np.pi*f*9.2*t)*np.exp(-t/.02))*np.clip(t/.002,0,1)
def pizz(m,d=.6):
    t=tt(d); f=hz(m); return sum(np.sin(2*np.pi*f*h*t)*np.exp(-t*(5+h*3.2))/h for h in range(1,10))*np.clip(t/.003,0,1)*.7
def campana(m,d=1.8): t=tt(d); f=hz(m); return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/q) for r,a,q in((1,1,.7),(2.01,.5,.45),(3.02,.25,.3),(5.4,.12,.12)))*.5
def bajo(m,d=.5): t=tt(d); f=hz(m); return np.tanh(1.6*(np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)))*env(len(t),.006,.35,.2,.06)
def bombo(): t=tt(.35); return np.sin(2*np.pi*(46*t+9*(1-np.exp(-t*26))/2.2))*np.exp(-t/.10)
def shaker(): n=int(.07*SR); return filt(rg.standard_normal(n),6500,"high")*env(n,.012,.02)*.35
def palma(): n=int(.22*SR); return filt(rg.standard_normal(n),[900,3800],"band")*env(n,.002,.06)*.6
def cuerda(m,d,g0=.3): # nota larga con crescendo
    t=tt(d); f=hz(m); v=1+.004*np.sin(2*np.pi*5.2*t); return filt(sum(np.sin(2*np.pi*f*h*np.cumsum(v)/SR)/h for h in range(1,12)),2600)*np.linspace(g0,1,len(t))*np.clip(t/.12,0,1)*np.clip((d-t)/.25,0,1)*.28
def golpe(f=42,d=1.8): t=tt(d); return (np.sin(2*np.pi*(f*t+14*(1-np.exp(-t*18))/6))*np.exp(-t/.45)+.35*filt(rg.standard_normal(len(t)),700)*np.exp(-t/.12))
def subida(d): t=tt(d); u=t/d; n=filt(rg.standard_normal(len(t)),[500,7000],"band"); return n*u**2.4*.35
# ---- música: suspenso tecnológico en re menor, 100 ppm; abre a fa mayor cuando se presenta el programa
B=60/100
def pulso(m,d=.16,br=900): t=tt(d); f=hz(m); return filt(np.sign(np.sin(2*np.pi*f*t))*.5+np.sin(2*np.pi*f*t),br)*env(len(t),.004,.07,.0,.03)
def reloj(alto=1): t=tt(.05); return np.sin(2*np.pi*(2600 if alto else 1900)*t)*np.exp(-t/.007)*.6
def dron(m,d):
    t=tt(d); f=hz(m); o=sum(np.sin(2*np.pi*f*h*(1+k*.0015)*t+k)/h**1.4 for h in(1,2,3,5) for k in(-1,1)); return filt(o,340)*np.clip(t/1.2,0,1)*np.clip((d-t)/.6,0,1)*(1+.25*np.sin(2*np.pi*.31*t))*.3
def seq(t0,t1,ac,niv):
    n=int(round((t1-t0)/(B/4)))
    for i in range(n):
        t=t0+i*B/4; c=ac[int(i//16)%len(ac)]; u=i/n
        nota=c[1:][[0,2,1,2,0,2,1,3][i%8]%len(c[1:])]
        if niv>0: pon(mus,pulso(nota+(12 if i%8 in(3,7) and niv>1 else 0),.15,500+700*niv*(.5+.5*u)),t,(.13 if i%4 else .19)*min(1.2,.6+.35*niv),.45*np.sin(i*1.3),.22)
        if i%16==0: pon(mus,pad([x for x in c[1:]],min(4*B+.6,t1-t+.6),520+420*niv,.35),t,.55,rev=.3); pon(mus,bajo(c[0],min(4*B,t1-t)*.95),t,.30)
        if niv>=1 and i%8==0: pon(mus,bombo(),t,.42)
        if niv>=1.5 and i%8==4: pon(mus,palma(),t,.12,.1,.3)
        if i%4==2 or(niv>=1.5 and i%2==1): pon(mus,shaker(),t,.13*niv,.3)
def kit(r):
    sr,x=wavfile.read(K/r); x=x.astype(float)/(32768 if x.dtype==np.int16 else 1); x=x if x.ndim==1 else x.mean(1)
    return resample_poly(x,SR,sr) if sr!=SR else x
def norm(x): return x/max(1e-6,np.abs(x).max())
def masa(d=.7,s=1): # plastilina: ruido húmedo con chasquidos blandos
    t=tt(d); n=rg.standard_normal(len(t)); o=np.zeros(len(t))
    for _ in range(int(16*d)):
        i=rg.integers(0,max(1,len(t)-3000)); L=int(rg.uniform(.02,.07)*SR); k=np.arange(L)/SR; f=rg.uniform(180,620); g=np.sin(2*np.pi*(f*k+f*rg.uniform(1,5)*k*k*4))*np.sin(np.pi*np.arange(L)/L)**2; o[i:i+L]+=g[:len(o)-i]*rg.uniform(.3,1)
    return norm(o+.35*filt(n,[200,1100],"band")*np.sin(np.pi*t/d)**2*(.6+.4*np.sin(2*np.pi*13*t)))*s
def boom(d=2.2,s=1): # voladura: sub, golpe de aire, retumbo y piedras
    t=tt(d); f=30+46*np.exp(-t*7); su=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/(.42*s)); n=rg.standard_normal(len(t))
    cr=filt(n,[160,2600],"band")*np.exp(-t/.055); ru=filt(rg.standard_normal(len(t)),420)*np.exp(-t/(.5*s))*(1+.4*np.sin(2*np.pi*9*t)); o=np.tanh(2.2*(su+.9*cr+1.5*ru))
    for _ in range(int(26*s)):
        i=int((.25+rg.random()*(d-.5))*SR); L=int(.03*SR); k=np.arange(L)/SR; o[i:i+L]+=np.sin(2*np.pi*rg.uniform(300,1100)*k)*np.exp(-k/.006)*rg.uniform(.04,.16)
    return norm(o*np.clip((d-t)/.4,0,1))
def pasoS(): n=int(.11*SR); return norm(filt(rg.standard_normal(n),[120,900],"band")*env(n,.004,.025))
def metal(f=2300,d=.5): t=tt(d); return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/q) for r,a,q in((1,1,.12),(1.51,.6,.09),(2.33,.5,.06),(3.1,.3,.04)))*.45
def hoja(): n=int(.16*SR); u=np.arange(n)/n; return norm(filt(rg.standard_normal(n),[1500,8000],"band")*np.sin(np.pi*u)**1.5)
wh=lambda k:norm(kit(f"whoosh/{k}.wav")); pop=[norm(kit(f"pop/pop-{i}.wav")) for i in range(1,7)]
def escaneo(d=1.3): t=tt(d); u=t/d; f=220*2**(3.2*u); ph=2*np.pi*np.cumsum(f)/SR; return norm((np.sin(ph)+.5*np.sin(1.5*ph)+.3*np.sin(2.01*ph)*np.sin(2*np.pi*31*t))*np.sin(np.pi*u)**.8+.5*filt(rg.standard_normal(len(t)),[1500,9000],"band")*u**2*(1-u))
def polvoS(d,sube=1): # lluvia de partículas metálicas
    o=np.zeros(int(d*SR)+SR); 
    for i in range(int(46*d)):
        u=rg.random(); x=campana(74+[0,3,5,7,10,12,15][rg.integers(7)]+(12 if rg.random()<.4 else 0),.35)*rg.uniform(.15,.7)*(u if sube else 1-u); p=int(u*d*SR); o[p:p+len(x)]+=x
    return norm(o)
def alerta(): t=tt(.32); return norm((np.sign(np.sin(2*np.pi*466*t))*(t<.12)+np.sign(np.sin(2*np.pi*370*t))*((t>.15)&(t<.28)))*1.); 
def digito(m=81): t=tt(.12); return np.sin(2*np.pi*hz(m)*t)*np.exp(-t/.03)
def rompe(d=1.1): t=tt(d); n=rg.standard_normal(len(t)); g=np.repeat(rg.random(int(d*60)+2),SR//60)[:len(t)]; return norm(filt(n*(g>.45),[900,9000],"band")*np.exp(-t/.4)+.5*np.sin(2*np.pi*(900*t-300*t*t))*(g>.5)*np.exp(-t/.3))
PI=W("oro",1)+.02; IMP=PI+.40; DIS=W("ahí")-.05; SCAN=W("sobreestimas")-.12; EQ=W("ley")-.05; VAL=W("por",1)+.10; PRO=W("apréndelo"); SOF=W("con")-.05; GR=W("python")+.35; CTA=W("solicita")
TX=json.loads((P/"assets/tiempos.json").read_text(encoding="utf-8")); CIE=next(x["start"] for x in TX if x["text"]=="350")+.18; LEY=next(x["start"] for x in TX if x["text"]=="0.1"); MIL=next(x["start"] for x in TX if x["text"]=="1000")-.05; N9=next(x["start"] for x in TX if x["text"]=="9"); N100=next(x["start"] for x in TX if x["text"]=="100")
Dm,Bb,Gm,A,F,Cc=[38,50,53,57,62],[34,50,53,58,62],[31,50,55,58,62],[33,49,52,57,61],[41,53,57,60,65],[36,52,55,60,64]
pon(mus,golpe(40,2.4),.02,.55,rev=.4); pon(mus,dron(26,IMP+.8),0,.9,rev=.2); 
for i in range(int(SCAN/B)): pon(mus,reloj(i%2==0),i*B+.02,.16,.4*(-1)**i,.5)
seq(3.0,SCAN,[Dm,Bb],.8); seq(SCAN,IMP-.55,[Gm,A],1.2)
pon(mus,subida(2.2),IMP-2.25,.55); pon(mus,golpe(36,3),IMP,1.15,rev=.6); pon(mus,dron(26,3.4),IMP,1.1)
seq(VAL,PRO-.05,[Dm,Bb],1.2); pon(mus,subida(1.0),PRO-.95,.35)
seq(PRO+.05,SOF-.1,[F,Cc,Bb],1.0); seq(SOF,CIE-.1,[Dm,Bb,F],1.9); seq(CIE,CTA-.15,[Bb,Cc,F],2.0)
pon(mus,subida(1.2),CTA-1.2,.4); pon(mus,golpe(41,2.6),CTA,.8,rev=.5); pon(mus,pad([41,53,57,60,65,69],DUR-CTA-.05,1500,.08),CTA,.85,rev=.5)
for i,m in enumerate([65,69,72,77,81,84]): pon(mus,campana(m,2.2),CTA+.05+i*.10,.15,-.5+i*.2,.8)
# ---- efectos: (segundo, sonido, volumen, paneo, reverberación)
S1=lambda:norm(kit("click/click-mecanico.wav"))
EV=[(.10,campana(86,1.6),.16,.2,.8),(W("imagina")-.15,wh("whoosh-largo-2"),.50,0,.2),(W("millones")-.25,digito(76),.20,0,.4),(SCAN,escaneo(1.5),.42,0,.35),(SCAN+.66,wh("whoosh-largo-2"),.42,-.2,.2),
 (EQ,digito(74),.26,-.2,.4),(LEY,digito(77),.26,.2,.4),(LEY+.1,alerta(),.10,.2,.3),(MIL,campana(74,1.4),.24,0,.6),(PI-1.0,polvoS(1.35),.26,0,.4),(PI-.30,wh("whoosh-largo-2"),.36,0,.1),(IMP,boom(2.6,1.3),.62,0,.35),(IMP,metal(900,.5),.20,0,.6),
 (DIS,rompe(1.2),.34,0,.4),(DIS+.12,polvoS(.9,0),.22,0,.5),(VAL-.45,wh("whoosh-largo-2"),.36,.3,.2),(VAL+.10,alerta(),.10,-.3,.3),(VAL+.55,alerta(),.10,.3,.3),(VAL+.65,escaneo(2.0),.22,0,.3),(PRO-.62,campana(81,1.6),.24,0,.7),(PRO-.48,campana(86,1.6),.22,.2,.7),
 (PRO-.2,escaneo(1.0),.24,0,.4),(W("modelamiento")-.05,S1(),.16,0,.2),(W("geomina"),campana(77,1.8),.18,0,.7),(SOF-.35,wh("whoosh-largo-2"),.46,0,.2),(GR-.07,wh("whoosh-largo-2"),.30,0,.2),(CIE-.18,wh("whoosh-largo-2"),.44,0,.2),(CIE+.15,escaneo(1.3)[::-1],.24,0,.4),(CTA,boom(1.8,.8),.34,0,.3)]
for n in("leapfrog","datamine","vulcan","qgis","dips","python"): t=W(n); EV+=[(t-.32,wh("whoosh-largo-2")[:int(.5*SR)]*np.linspace(1,0,int(.5*SR))**.5,.20,.4 if len(n)%2 else -.4,.1),(t-.02,pop[2],.30,0,.2),(t,campana(79,1.0),.10,0,.6)]
for t in(CIE+.06,N9,N100,W("clases")-.1): EV+=[(t,pop[3],.32,0,.2),(t,digito(81),.16,0,.5)]
for i in range(16): EV.append((W("modelamiento")-.45+i*.085,pop[i%6],.07,-.4+.05*i,.2))
for t,x,g,p,r in EV: pon(fx,x,t,g,p,r)
# ---- reverberación y mezcla
n=int(1.9*SR); ir=np.stack([filt(rg.standard_normal(n),5200)*np.exp(-np.arange(n)/SR/.42) for _ in(0,1)],1); ir/=np.sqrt((ir**2).sum(0)); rv=np.stack([fftconvolve(rv[:,c],ir[:,c])[:len(mus)] for c in(0,1)],1)
HAY=(P/"assets/voz-montada.wav").exists(); v=wavfile.read(P/"assets/voz-montada.wav")[1].astype(float)/32768 if HAY else np.zeros(N); v=np.pad(v,(0,max(0,N-len(v))))[:N]
v=filt(v,85,"high")
if HAY: v/=np.sqrt(np.mean(v[np.abs(v)>.02]**2))/.16
e=np.sqrt(np.maximum(0,filt(v**2,5))); du=1/(1+np.clip(e/.05,0,1.0)*1.25); du=filt(du,3); du[:SR//2]=1
f=np.ones(N); f[-int(.5*SR):]=np.linspace(1,0,int(.5*SR))
m=(mus[:N]+rv[:N]*.5)*.55; m/=np.sqrt(np.mean(m**2))/.050; s=fx[:N]*.62
mix=np.stack([v,v],1)*.95+m*du[:,None]*1.25+s*(.45+.55*du)[:,None]; mix*=f[:,None]
rms=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); hab=e>.03
if HAY: print("dB durante la voz: voz %.1f música %.1f efectos %.1f"%(rms(v[hab]),rms((m*du[:,None]*1.25)[hab]),rms(s[hab])))
mix=np.tanh(mix/1.15)*1.15; mix/=max(1,np.abs(mix).max()/.97)
wavfile.write(P/"assets/mezcla-cruda.wav",SR,(mix*32767).astype(np.int16))
r=subprocess.run(["ffmpeg","-hide_banner","-i",str(P/"assets/mezcla-cruda.wav"),"-af","loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr
j=json.JSONDecoder().raw_decode(r[r.rindex("{"):])[0]; subprocess.run(["ffmpeg","-y","-loglevel","error","-i",str(P/"assets/mezcla-cruda.wav"),"-af",f"loudnorm=I=-14:TP=-1.2:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true","-ar","48000",str(P/"assets/mezcla.wav")],check=True); print(j["input_i"],j["input_tp"])
