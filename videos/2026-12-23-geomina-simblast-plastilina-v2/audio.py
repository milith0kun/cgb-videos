"""Banda sonora original (sintetizada con numpy) + efectos sincronizados + voz. Sale assets/mezcla.wav a −14 LUFS."""
import json, re, subprocess
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
P=Path(__file__).resolve().parent; K=P.parents[1]/"kits/explicativos/musica/sfx"; SR=48000; DUR=38.5; N=int(SR*DUR)
w=json.loads((P/"assets/tiempos.json").read_text(encoding="utf-8")); rg=np.random.default_rng(4)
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
# ---- música: Re menor (misterio) → Fa/Si♭ (descubrimiento) → Re mayor (cierre)
B=60/104
pon(mus,pad([38,45,50],5.9,420,1.2),0,.95,rev=.3)
pon(mus,pad([57,62,65],3.4,900,1.6),2.2,.45,rev=.4)
for i,(t,m) in enumerate([(1.05,74),(1.62,77),(2.2,76),(2.78,69),(3.36,74),(3.94,80)]): pon(mus,campana(m,1.6),t,.10,(-1)**i*.4,.6)
for i in range(8): pon(mus,pizz([50,53,57,53][i%4]),2.3+i*B/2,.16+.01*i,.2,.3)
pon(mus,subida(1.0),4.35,.45,rev=.3)
no=W("no"); pon(mus,golpe(),no-.02,.75,rev=.5); pon(mus,pad([38,50,57],1.9,500,.05),no,.7,rev=.3)
# tramo rítmico desde el desafío
T0=7.52; ac=[[50,57,62,65],[46,53,58,65],[53,57,60,65],[48,55,60,64]]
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
ritmo(T0,15.2,ac,.6)
# respiro mientras rueda la moneda
pon(mus,pad([46,58,62,65],2.9,800,.3),15.2,.5,rev=.4)
for i in range(10): pon(mus,pizz(62+[0,3,7,10,12][i%5]+(12 if i>4 else 0)),15.55+i*.145,.12,-.6+i*.12,.4)
pon(mus,subida(1.2),17.25,.5,rev=.3)
jk=W("jk"); pon(mus,golpe(48,1.4),jk-.02,.42,rev=.4)
for i,m in enumerate([65,69,72,77,81,84]): pon(mus,campana(m+0),jk+i*.07,.13,-.5+i*.2,.7)
ac2=[[53,60,65,69],[48,55,64,67],[50,57,65,69],[46,58,62,65]]
ritmo(jk,23.55,ac2,1.2)
pon(mus,subida(1.1),22.3,.5,rev=.2)
oc=W("ocho"); pon(mus,golpe(46,1.4),oc,.42,rev=.4)
ac3=[[53,60,65,69],[48,60,64,67],[50,57,65,69],[46,58,65,70]]
ritmo(oc,32.6,ac3,2)
for i,(b,m) in enumerate([(4,72),(5.5,74),(6,77),(8,79),(9.5,77),(10,76),(11,72)]): 
    if oc+b*B<32: pon(mus,cuerda(m,B*1.6,.7),oc+b*B,.13,.2,.4)
pon(mus,subida(1.5),33.05,.6,rev=.3); pon(mus,pad([48,55,60,64],1.9,900,.4),32.6,.5,rev=.3)
for i in range(7): pon(mus,bombo(),33.0+i*.22,.18+.03*i)
imp=34.55; pon(mus,golpe(44,2.2),imp,.7,rev=.5)
for b,(c) in enumerate([[50,57,62,66],[43,59,62,67]]): pon(mus,pad(c,1.35,1500,.05),imp+b*B,.6,rev=.3); pon(mus,bajo(c[0]-12,B),imp+b*B,.22); pon(mus,bombo(),imp+b*B,.4)
fin=imp+2*B; pon(mus,pad([38,50,57,62,66,69],38.4-fin,1700,.06),fin,.62,rev=.5); pon(mus,golpe(36.7,2.4),fin,.55,rev=.5)
for i,m in enumerate([74,78,81,86,90,93]): pon(mus,campana(m,2.2),fin+i*.085,.14,-.5+i*.2,.8)
# ---- efectos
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
t=tt(6.2); mina=filt(rg.standard_normal(len(t)),160)*2.2; pon(fx,mina*np.clip(t/.8,0,1)*np.clip((6.2-t)/1.4,0,1),0,.40)
t=tt(5.6); mo=np.tanh(2*sum(np.sin(2*np.pi*f*t+.5*np.sin(2*np.pi*3.1*t))/k for k,f in enumerate((41,62,83,124),1))); mo=filt(mo+.3*filt(rg.standard_normal(len(t)),300),420); e=np.exp(-((t-2.7)/1.5)**2); x=np.linspace(-.8,.9,len(t)); pon(fx,np.stack([mo*e*(1-x)/2,mo*e*(1+x)/2],1),2.6,.12)
E1=W("explosivo")+.60; pon(fx,kit("click/click-mecanico.wav"),.15,.4,.3)
for i in range(5): pon(fx,boom(1.7,.8),.21+i*.085,.30-.03*i,-.5+i*.25,.25)
pon(fx,boom(2.8,1.5),E1,.62,0,.4); pon(fx,golpe(58,.8),2.80,.5,-.2,.1)
def letras(t0,n,p,g=.10):
    for i in range(n): pon(fx,pop[(i*2)%6],t0+i*p,g*(.8+.2*rg.random()),-.4+.8*i/max(1,n-1),.1)
mas=W("más"); letras(.42,4,.025,.12); letras(.62,9,.022,.09); letras(2.10,7,.022,.09); letras(2.35,9,.022,.09)
pon(fx,pop[4],4.05,.25,-.2,.1); pon(fx,wh("whoosh-largo-1"),3.8,.14)
pon(fx,wh("whoosh-corto-2"),5.38,.2); letras(no-.05,2,.06,.16); letras(W("necesariamente"),8,.045,.08)
for i in range(4): pon(fx,wh("whoosh-corto-1"),no+i*.24,.05,(-1)**i*.4)
pon(fx,boom(1.9,.9),6.72,.55,-.1,.3)
for a in(7.68,7.86,8.02): pon(fx,pasoS(),a,.14,.4)
ing=W("ingeniería"); res=W("resultados"); efi=W("eficientes")
for a in(ing,ing+.55,res,efi,efi+.45): pon(fx,pasoS(),a+.2,.2,.4); pon(fx,pop[2],a+.02,.10,.4)
letras(efi-.05,6,.05); letras(efi+.6,8,.04,.07)
inc,inn,cos,ope=W("incrementar"),W("innecesariamente"),W("costos"),W("operacionales")
for i,a in enumerate([inc-.1,inc+.3,inc+.7,inn,inn+.35,cos,cos+.16,cos+.32,ope,ope+.14,ope+.28,ope+.42,ope+.56]): pon(fx,metal(1900+120*(i%5)),a+.12,.13,-.5,.25)
letras(cos-.05,4,.05); letras(ope,8,.035,.06)
for i,a in enumerate((inc,inn+.1,inn+.55,cos)): pon(fx,filt(boom(1.8,1),700),a,.30+.05*i,.4,.5)
# moneda: caída, rodar y giro final
pon(fx,wh("whoosh-medio-2"),15.2,.15); 
for a,g in((15.55,.32),(15.74,.18),(15.90,.10)): pon(fx,metal(1750,.6),a,g,-.4,.3)
t=tt(1.45); ro=filt(rg.standard_normal(len(t)),[700,2600],"band")*(.55+.45*np.sin(2*np.pi*np.cumsum(np.linspace(15,6,len(t)))/SR))+.10*np.sin(2*np.pi*1750*t); x=np.linspace(-.6,.3,len(t)); e=np.clip(t/.05,0,1)*np.linspace(1,.6,len(t)); pon(fx,np.stack([ro*e*(1-x)/2,ro*e*(1+x)/2],1),15.55,.22)
for i in range(11): pon(fx,pasoS(),15.7+i*.15,.12,-.3+i*.05)
t=.0; dt=.06
for i in range(7): pon(fx,metal(1500,.15),16.95+t,.10*(1-i/9),.1); t+=dt; dt*=.72

ck=norm(kit("click/click-mecanico.wav")); cs=norm(kit("click/click-suave.wav")); pon(fx,ck,17.25,.2); pon(fx,wh("whoosh-corto-3"),17.3,.14); pon(fx,cs,17.85,.2)
sb=W("simblast"); letras(sb-.35,10,.035,.08); imp2=W("importancia"); letras(imp2,10,.03,.05)
d1=W("diseño")
for i in range(7): pon(fx,cs,d1+i*.055,.09,.4)
pon(fx,ck,23.33,.35,-.3)
for i in range(5): pon(fx,boom(1.8,.9),23.42+i*.075,.32,-.5+i*.25,.25)
pon(fx,boom(3.0,1.6),23.72,.80,0,.45); pon(fx,wh("whoosh-largo-2"),23.95,.2); pon(fx,metal(420,.8),24.45,.14,0,.4)
letras(24.35,16,.012,.05); pon(fx,pop[4],oc,.24); letras(oc+.2,10,.035,.05); d2=W("diseño",1); ma=W("mallas"); ca=W("cálculo"); ta=W("taller"); gr=W("gratuito")
for a,n in((25.15,9),(25.4,9),(26.05,8),(26.45,8)): letras(a,n,.02,.05)
pon(fx,wh("whoosh-corto-3"),25.65,.14,.4); pon(fx,pop[3],ma-.12,.14,-.4); pon(fx,pop[2],ca-.12,.14,.4)
for i in range(7): pon(fx,cs,ma+i*.055,.08,-.4)
for i in range(3): pon(fx,cs,ca+.1+i*.11,.12,.4)
pon(fx,wh("whoosh-medio-3"),32.55,.22); letras(W("inscríbete"),10,.03,.07)
for a,p in((34.58,-.6),(34.70,.6),(35.08,-.3),(35.30,.4)): pon(fx,filt(boom(1.6,.9),1100),a,.26,p,.5)
pon(fx,wh("whoosh-corto-2"),34.1,.2); pon(fx,ck,34.55,.42); pon(fx,golpe(60,.8),34.55,.4); letras(34.72,6,.04,.10)
for i in range(16): pon(fx,campana(86+[0,4,7,12][i%4],.7),34.7+i*.055,.035,rg.uniform(-.8,.8),.5)
pon(fx,norm(kit("swoosh/swish-arriba.wav")) if (K/"swoosh/swish-arriba.wav").exists() else wh("whoosh-corto-3"),35.1,.12); pon(fx,pop[5],35.2,.22,0,.2); letras(36.15,16,.022,.04)
# ---- reverberación y mezcla
n=int(1.9*SR); ir=np.stack([filt(rg.standard_normal(n),5200)*np.exp(-np.arange(n)/SR/.42) for _ in(0,1)],1); ir/=np.sqrt((ir**2).sum(0)); rv=np.stack([fftconvolve(rv[:,c],ir[:,c])[:len(mus)] for c in(0,1)],1)
sr,v=wavfile.read(P/"assets/voz-montada.wav"); v=v.astype(float)/32768; v=np.pad(v,(0,max(0,N-len(v))))[:N]
v=filt(v,85,"high"); v/=np.sqrt(np.mean(v[np.abs(v)>.02]**2))/.16
e=np.sqrt(np.maximum(0,filt(v**2,5))); du=1/(1+np.clip(e/.05,0,1.0)*1.25); du=filt(du,3); du[:SR//2]=1
f=np.ones(N); f[-int(.5*SR):]=np.linspace(1,0,int(.5*SR))
m=(mus[:N]+rv[:N]*.5)*.55; m/=np.sqrt(np.mean(m**2))/.050; s=fx[:N]*.62
mix=np.stack([v,v],1)*.95+m*du[:,None]*1.25+s*(.45+.55*du)[:,None]; mix*=f[:,None]
rms=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); hab=e>.03
print("dB durante la voz: voz %.1f música %.1f efectos %.1f"%(rms(v[hab]),rms((m*du[:,None]*1.25)[hab]),rms(s[hab])))
mix=np.tanh(mix/1.15)*1.15; mix/=max(1,np.abs(mix).max()/.97)
wavfile.write(P/"assets/mezcla-cruda.wav",SR,(mix*32767).astype(np.int16))
r=subprocess.run(["ffmpeg","-hide_banner","-i",str(P/"assets/mezcla-cruda.wav"),"-af","loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr
j=json.JSONDecoder().raw_decode(r[r.rindex("{"):])[0]; subprocess.run(["ffmpeg","-y","-loglevel","error","-i",str(P/"assets/mezcla-cruda.wav"),"-af",f"loudnorm=I=-14:TP=-1.2:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true","-ar","48000",str(P/"assets/mezcla.wav")],check=True); print(j["input_i"],j["input_tp"])
