"""Música suave original (numpy) + efectos sincronizados + voz. Sale assets/mezcla.wav a −14 LUFS."""
import json, re, subprocess
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
P=Path(__file__).resolve().parent; K=P.parents[1]/"kits/explicativos/musica/sfx"; SR=48000; DUR=61.5; N=int(SR*DUR)
w=json.loads((P/"assets/transcript.json").read_text(encoding="utf-8")); rg=np.random.default_rng(4)
def W(s,n=0): return [x["start"] for x in w if re.sub(r"[^a-záéíóúñ0-9]","",x["text"].lower())==s][n]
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
p1,p2,p3,p4,p5=[W("paso",i) for i in range(5)]; fin=W("configura"); menos=W("menos"); solo=W("y",[i for i,x in enumerate([a for a in w if a["text"].lower()=="y"]) if x["start"]>menos][0]); q=W("cuéntanos")
EV=[(c-.25,"aire",.34,(-.4,.4)[i%2]) for i,c in enumerate([W("con"),p1,p2,p3,p4,p5,fin,menos,solo,q])]
EV+=[(.5,"pop",.3,-.4),(1.2,"pop",.3,.4),(1.9,"pop",.3,.3),(W("con")+.05,"golpe",.5,0),(W("cinco"),"pop",.25,-.3),(W("cinco")+.18,"pop",.25,0),(W("cinco")+.36,"pop",.25,.3)]
EV+=[(p1+.4+i*.55,"tecla",.22,0) for i in range(3)]
EV+=[(W("webhook")-.4,"pop",.35,.3),(W("recibir")+.1,"clic",.45,0),(W("organizar")-.1,"papel",.35,0),(W("información"),"pop",.25,.2),(W("información")+.18,"pop",.25,.2),(W("información")+.36,"pop",.25,.2),
 (W("decidir")+.2,"campana",.18,-.4),(W("camino")+.2,"golpe",.3,.4),(W("inteligencia")-.2,"aire",.2,0),(W("clasifique")-.1,"pop",.28,.3),(W("clasifique")+.15,"pop",.28,.3),(W("clasifique")+.4,"pop",.28,.3),
 (W("google"),"pop",.32,.3),(W("gmail"),"pop",.32,.3),(W("crm"),"pop",.32,-.3),(W("registrar")-.1,"clic",.4,0),(W("enviar")-.1,"clic",.4,0),(W("gestionar"),"clic",.4,0),
 (W("actívalo"),"clic",.6,0),(W("listo"),"golpe",.55,0),(W("listo")+.05,"campana",.3,0),(menos,"golpe",.35,-.3),(W("menos",1),"golpe",.35,.3),(W("más"),"golpe",.4,0),(W("primero"),"campana",.22,0),(W("primero")+.3,"pop",.3,0)]
EV+=[(fin+.3+i*.2,"tecla",.2,0) for i in range(8)]
SON={"clic":lambda:norm(kit("click/click-mecanico.wav")),"tecla":lambda:norm(kit("click/click-mecanico.wav"))[:int(.05*SR)],"golpe":lambda:norm(golpe(70,.5)),"aire":lambda:wh("whoosh-largo-2"),"papel":lambda:wh("whoosh-largo-2"),"pop":lambda:pop[3],"campana":lambda:campana(86,1.6)}
for a,n,g,p in EV: pon(fx,SON[n](),a,g,p,.12)
def pit(f,d=.06): t=tt(d); return np.sin(2*np.pi*f*t)*np.exp(-t/.02)*np.clip(t/.002,0,1)
for k,a in enumerate([p1,p2,p3,p4,p5]):
    pon(fx,pit(880,.12),a+.05,.16); pon(fx,pit(1320,.14),a+.17,.16,0,.3)
    for i in range(9): pon(fx,pit(1900+(i*370)%900),a+1.5+i*.11,.05,-.3+.6*(i%2))
for i in range(8): pon(fx,pit(880*2**(i/12),.16),W("prueba")-.2+i*.22,.14,0,.3)
ac=[[50,57,62,66],[47,54,59,62],[43,50,59,62],[45,52,57,61]]
ritmo(.05,p1,ac,.7); ritmo(p1,fin,ac,1); ritmo(fin,DUR-.8,ac,1.4)
# ---- reverberación y mezcla
n=int(1.9*SR); ir=np.stack([filt(rg.standard_normal(n),5200)*np.exp(-np.arange(n)/SR/.42) for _ in(0,1)],1); ir/=np.sqrt((ir**2).sum(0)); rv=np.stack([fftconvolve(rv[:,c],ir[:,c])[:len(mus)] for c in(0,1)],1)
HAY=(P/"assets/voz-montada.wav").exists(); v=wavfile.read(P/"assets/voz-montada.wav")[1].astype(float)/32768 if HAY else np.zeros(N); v=np.pad(v,(0,max(0,N-len(v))))[:N]
v=filt(v,85,"high")
if HAY: v/=np.sqrt(np.mean(v[np.abs(v)>.02]**2))/.16
e=np.sqrt(np.maximum(0,filt(v**2,5))); du=1/(1+np.clip(e/.05,0,1.0)*1.25); du=filt(du,3); du[:SR//2]=1
f=np.ones(N); f[-int(.5*SR):]=np.linspace(1,0,int(.5*SR))
m=(mus[:N]+rv[:N]*.5)*.55; m/=np.sqrt(np.mean(m**2))/.030; s=fx[:N]*.62

mix=np.stack([v,v],1)*.95+m*du[:,None]*1.25+s*(.45+.55*du)[:,None]; mix*=f[:,None]
rms=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); hab=e>.03
if HAY: print("dB durante la voz: voz %.1f música %.1f efectos %.1f"%(rms(v[hab]),rms((m*du[:,None]*1.25)[hab]),rms(s[hab])))
mix=np.tanh(mix/1.15)*1.15; mix/=max(1,np.abs(mix).max()/.97)
wavfile.write(P/"assets/mezcla-cruda.wav",SR,(mix*32767).astype(np.int16))
r=subprocess.run(["ffmpeg","-hide_banner","-i",str(P/"assets/mezcla-cruda.wav"),"-af","loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr
j=json.JSONDecoder().raw_decode(r[r.rindex("{"):])[0]; subprocess.run(["ffmpeg","-y","-loglevel","error","-i",str(P/"assets/mezcla-cruda.wav"),"-af",f"loudnorm=I=-14:TP=-1.2:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true","-ar","48000",str(P/"assets/mezcla.wav")],check=True); print(j["input_i"],j["input_tp"])
