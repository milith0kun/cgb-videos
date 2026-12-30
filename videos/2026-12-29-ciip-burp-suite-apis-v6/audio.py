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
# ---- música y efectos de ESTE video. EV: (segundo, "sonido", volumen, paneo). Con voz, usar W("palabra") en lugar de números.
B=60/104
def ritmo(t0,t1,ac,nivel,mel=None,may=0):
    n=int((t1-t0)/B+.01)
    for b in range(n):
        t=t0+b*B; c=ac[(b//4)%len(ac)]
        if b%4==0:
            pon(mus,pad(c[1:],min(4*B+.5,t1-t+.4),700+nivel*500,.25),t,.42+.08*nivel,rev=.25)
        if b%2==0 or nivel>1: pon(mus,bajo(c[0]-12,B*.9),t,.17+.03*nivel)
        for h in range(2 if nivel<2 else 4):
            k=(b*(2 if nivel<2 else 4)+h); m=c[1+[0,1,2,1,2,0,1,2][k%8]]+12
            pon(mus,(marimba if (k+b)%3 else pizz)(m),t+h*B/(2 if nivel<2 else 4),.12+.015*nivel,.5*np.sin(k),.25)
        if nivel>=1 and b%2==0: pon(mus,bombo(),t,.30+.08*nivel)
        for h in(0,1): pon(mus,shaker(),t+(h+.0)*B/2,.16*(1.4 if h else 1)*min(nivel+.5,1.6),.3)
        if nivel>=2 and b%2==1: pon(mus,palma(),t,.16,-.1,.2)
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
def letras(t0,n,p=.022,g=.09):
    for i in range(n): pon(fx,pop[(i*2)%6],t0+i*p,g,-.4+.8*i/max(1,n-1),.1)
T1=W("las")-.2; T2=W("con",1)-.2; T3=W("aprende")-.2; TA=W("auditoría")-.2; TB=W("burp",1)-.2; TI=W("asistida")-.1; TD=W("este")-.15; TH=W("con",3)-.1; T4=W("inscríbete")-.3; FA=W("falla"); PU=W("sorteo")+.35
CORTES=[T1,FA-.05,T2,T3,TA,TB,TI,TD,TH,T4]
EV=[(c-.2,"papel",.38,(-.4,.4)[i%2]) for i,c in enumerate(CORTES)]
EV+=[(.1,"clic",.45,.2),(.16,"moneda",.14,.2),(W("detrás"),"aire",.3,0),(W("apis")-.2,"golpe",.4,0),(FA+.02,"rasgar",.5,.4),(FA+.05,"golpe",.55,0),
    (W("burp")-.25,"golpe",.42,0),(W("inteligencia")-.2,"aire",.18,.5),(W("identificar")+.35,"clic",.45,0),(W("vulnerabilidades")+.1,"campana",.22,0),
    (W("taller")-.2,"pop",.3,0),(W("gratuito")-.15,"golpe",.7,0),(TA+.1,"golpe",.5,0),(W("web")-.15,"golpe",.42,-.4),(W("apis",1)-.35,"golpe",.42,.4),
    (TB+.05,"pop",.3,0),(TB+.1,"aire",.24,0),(W("inteligencia",1)-.15,"golpe",.42,0),(W("artificial",1)-.15,"golpe",.42,0),
    (W("este")+.66,"golpe",.5,0),(W("enero")-.1,"pop",.35,0),(TH+.45,"golpe",.3,0),(W("sorteo")-.15,"golpe",.45,-.3),(W("sorteo")+.3,"golpe",.4,.3),(W("becas")+.2,"campana",.2,0),(PU+1.2,"clic",.5,.3),(PU+1.25,"moneda",.2,.3)]
EV+=[(W("este")-.01+i*.14,"papel",.3,(-.5,.5,-.2)[i]) for i in range(3)]
EV+=[(TH+.3+i*.16,"pop",.28,(-.5,.5,-.5,.5)[i]) for i in range(4)]
EV+=[(W("sorteo")+.05+i*.13,"tecla",.18,0) for i in range(14)]
SON={"clic":lambda:norm(kit("click/click-mecanico.wav")),"tecla":lambda:norm(kit("click/click-mecanico.wav"))[:int(.05*SR)],"golpe":lambda:norm(golpe(70,.5)),"rasgar":lambda:norm(subida(.35))*.9,"aire":lambda:wh("whoosh-largo-2"),"moneda":lambda:metal(1900),"papel":lambda:wh("whoosh-largo-2"),"pop":lambda:pop[3],"campana":lambda:campana(86,1.6)}
for a,n,g,p in EV: pon(fx,SON[n](),a,g,p,.35 if "volad" in n else .1)
letras(.1,22); letras(W("detrás")+.05,22,.03,.06); letras(W("taller")-.2,6,.06,.08); letras(T4+.2,11,.03,.07)
ritmo(.1,T1-.2,[[50,57,62,65],[48,55,60,64]],.8)
ritmo(T1,FA-.15,[[53,60,65,69],[48,60,64,67]],1)
pon(mus,pad([38,44,50,53],T2-FA,600,.2),FA,.7,rev=.3); ritmo(FA+.4,T2-.25,[[38,50,53,56]],.4)
ritmo(T2,T3-.25,[[50,57,62,65],[46,53,58,65],[48,55,60,64],[53,60,65,69]],1.6)
ritmo(T3,DUR-1.0,[[53,60,65,69],[48,60,64,67],[50,57,65,69],[46,58,65,70]],2)
for i,m in enumerate([74,78,81,86,90,93]): pon(mus,campana(m,2.2),PU+1.3+i*.085,.12,-.5+i*.2,.8)
# ---- reverberación y mezcla
n=int(1.9*SR); ir=np.stack([filt(rg.standard_normal(n),5200)*np.exp(-np.arange(n)/SR/.42) for _ in(0,1)],1); ir/=np.sqrt((ir**2).sum(0)); rv=np.stack([fftconvolve(rv[:,c],ir[:,c])[:len(mus)] for c in(0,1)],1)
HAY=(P/"assets/voz-montada.wav").exists(); v=wavfile.read(P/"assets/voz-montada.wav")[1].astype(float)/32768 if HAY else np.zeros(N); v=np.pad(v,(0,max(0,N-len(v))))[:N]
v=filt(v,85,"high")
if HAY: v/=np.sqrt(np.mean(v[np.abs(v)>.02]**2))/.16
e=np.sqrt(np.maximum(0,filt(v**2,5))); du=1/(1+np.clip(e/.05,0,1.0)*1.25); du=filt(du,3); du[:SR//2]=1
f=np.ones(N); f[-int(.5*SR):]=np.linspace(1,0,int(.5*SR))
m=(mus[:N]+rv[:N]*.5)*.55; m/=np.sqrt(np.mean(m**2))/.050; s=fx[:N]*.62
m=m*0  # sin música de fondo (pedido del usuario): quedan voz y efectos
mix=np.stack([v,v],1)*.95+m*du[:,None]*1.25+s*(.45+.55*du)[:,None]; mix*=f[:,None]
rms=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); hab=e>.03
if HAY: print("dB durante la voz: voz %.1f música %.1f efectos %.1f"%(rms(v[hab]),rms((m*du[:,None]*1.25)[hab]),rms(s[hab])))
mix=np.tanh(mix/1.15)*1.15; mix/=max(1,np.abs(mix).max()/.97)
wavfile.write(P/"assets/mezcla-cruda.wav",SR,(mix*32767).astype(np.int16))
r=subprocess.run(["ffmpeg","-hide_banner","-i",str(P/"assets/mezcla-cruda.wav"),"-af","loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr
j=json.JSONDecoder().raw_decode(r[r.rindex("{"):])[0]; subprocess.run(["ffmpeg","-y","-loglevel","error","-i",str(P/"assets/mezcla-cruda.wav"),"-af",f"loudnorm=I=-14:TP=-1.2:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true","-ar","48000",str(P/"assets/mezcla.wav")],check=True); print(j["input_i"],j["input_tp"])
