"""Grafismo de los dos spots. Los tiempos corresponden al audio ya montado."""
import json,html,shutil,subprocess
from pathlib import Path
P=Path(__file__).resolve().parent
R=P.parents[1]
out=R/'entregas'/P.name
def save(file, data):
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(data if isinstance(data,str) else json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
def tiempo(t):
    s=round(t*1000)
    return f'00:00:{s//1000:02},{s%1000:03}'
def preparar(nombre):
    d=P/nombre
    a=d/'assets'
    g=nombre=='principal'
    fin=20 if g else 10.5
    shutil.copyfile(R/'marca/logos/ciip/ciip-horizontal-color-alt.png',a/'ciip.png')
    shutil.copyfile(P/'sonido'/f'{nombre}.wav',a/'mezcla.wav')
    if not (a/'voz.mp3').exists():
        subprocess.run(['ffmpeg','-v','error','-i',str(a/'mezcla.wav'),'-b:a','256k',str(a/'voz.mp3')],check=True)
    if g:
        frases=[
          (0,1.58,'Mientras tú deslizas la pantalla,',[.08,.33,.54,.96,1.08]),
          (1.58,2.71,'otras personas como tú',[1.58,1.82,2.21,2.46]),
          (2.71,3.87,'están aprendiendo a identificar',[2.71,2.88,3.32,3.43]),
          (3.87,5.44,'oportunidades de inversión.',[3.87,4.46,4.58]),
          (5.64,7.36,'¿Qué estás esperando para comenzar?',[5.69,5.78,5.94,6.29,6.56]),
          (7.42,8.34,'Aprende desde cero',[7.46,7.84,8.03]),
          (8.34,9.88,'sobre bolsa de valores y trading con',[8.34,8.49,8.79,8.92,9.20,9.36,9.66]),
          (9.88,11.02,'Python, TradingView,',[9.88,10.38]),
          (11.02,12.38,'MetaTrader 5, Excel',[11.02,11.69,12.00]),
          (12.38,13.67,'e inteligencia artificial.',[12.38,12.47,12.99]),
          (13.82,15.23,'Por ser alumno de CIIP LATAM,',[13.91,14.06,14.21,14.54,14.66,14.91]),
          (15.23,16.94,'tienes un 50 % de descuento',[15.23,15.47,15.60,15.98,16.32,16.48]),
          (16.94,18.23,'más beneficios especiales.',[16.94,17.14,17.62]),
          (18.23,20,'¡Matricúlate ya!',[18.29,18.78])]
        tools=[9.85,10.32,11.02,11.96,12.45]
        ta,tb=9.58,13.74
        qa,qb=5.44,7.36
        end=17.96
        captions=[
           (0,1.67,'hook','<div class="hero">Bolsa y <b>trading</b></div><div class="spoken"><span>Mientras tú deslizas</span><span>la pantalla,</span></div>'),
           (1.67,2.68,'line','otras personas <b>como tú</b>'),
           (2.68,3.86,'line','están aprendiendo<br>a <b>identificar</b>'),
           (3.86,5.44,'big','oportunidades<br><b>de inversión.</b>'),
           (7.36,8.43,'line','Aprende <b>desde cero</b>'),
           (8.43,9.80,'big','Bolsa de valores<br><b>y trading</b>'),
           (13.72,15.18,'big','Por ser alumno de<br><b>CIIP LATAM,</b>'),
           (15.18,end,'deal','<div class="for">PARA ALUMNOS DE CIIP LATAM</div><div class="num"><strong>50<span>%</span></strong><span>de<br>descuento</span></div><div class="extra">+ beneficios especiales</div>')]
    else:
        frases=[
          (0,1.04,'Aprende desde cero',[.08,.56,.8]),
          (1.04,2.93,'sobre la bolsa de valores y trading con',[1.04,1.26,1.40,1.71,1.81,2.16,2.33,2.64]),
          (2.93,4.05,'Python, TradingView,',[2.93,3.48]),
          (4.05,5.47,'MetaTrader 5, Excel',[4.05,4.75,5.00]),
          (5.47,6.69,'e inteligencia artificial.',[5.47,5.56,6.08]),
          (6.76,8.42,'¿Qué estás esperando para comenzar?',[6.85,6.93,7.08,7.43,7.70]),
          (8.43,10.5,'¡Matricúlate ya!',[8.55,9.02])]
        tools=[2.88,3.44,4.06,4.96,5.52]
        ta,tb=2.64,6.76
        qa,qb=6.76,8.43
        end=8.43
        captions=[(0,2.78,'hook short','<div class="hero">Bolsa de valores<br><b>y trading</b></div><div class="spoken">Aprende desde cero</div>')]
    captions+=[(qa,qb,'question','¿Qué estás esperando<br><b>para comenzar?</b>'),
               (end,fin,'close','<div class="small">BOLSA DE VALORES Y TRADING</div><div class="enrol">¡Matricúlate <b>ya!</b></div><svg class="under" width="700" height="45" viewBox="0 0 700 45"><path d="M13 28 Q300 -8 684 19" stroke="#4DC4D3" stroke-width="10" stroke-linecap="round" stroke-dasharray="700" fill="none"/></svg>')]
    captions.sort()
    words=[]
    for t,e,txt,ts in frases:
        assert len(txt.split())==len(ts),txt
        for w,s,f in zip(txt.split(),ts,ts[1:]+[e]):
            words.append(dict(id='w'+str(len(words)),text=w,start=s,end=f))
    save(d/'assets/transcript.json',words)
    save(d/'guion/voz.txt',' '.join(z[2] for z in frases)+'\n')
    save(d/'brief.json',dict(tipo='promo',marca='ciip',organizacion='CGB Academy',duracion=fin,formato='1080x1920',fps=30,estado='listo',origen='Voz y metraje de la presentadora. Montaje por fotogramas en plan.json.',comercial='La oferta del 50 % es la que pronuncia la presentadora. Vigencia pendiente de confirmación.' if g else 'Sin descuento, precio ni fecha.'))
    file='01-CIIP-Bolsa-y-trading-20s' if g else '02-CIIP-Trading-desde-cero-10s5'
    save(out/(file+'.srt'),'\n\n'.join(str(i+1)+'\n'+tiempo(s)+' --> '+tiempo(e)+'\n'+txt for i,(s,e,txt,_) in enumerate(frases))+'\n')
    # Las velas y la curva ilustran una serie ficticia sin ejes numéricos.
    ys=[210,192,214,170,124,164,190,148,115,65,91,116,174,154,107,127,92,76,54,84,137,124,164,133,83,113,91,53,78]
    bars=''
    for j,(y1,y2) in enumerate(zip(ys,ys[1:])):
        x=j*42-22
        h=abs(y1-y2)
        y=min(y1,y2)+21
        c='#4DC4D3' if y1>y2 else '#a1bee8'
        bars+=f'<g class="bar"><path d="M{x} {y-12-j%5*3}v{h+34+j%5*6}" stroke="{c}" stroke-width="3"/><rect x="{x-10}" y="{y}" width="20" height="{h}" rx="2" fill="{c}"/></g>'
    graph=f'''<svg class="market" width="1080" height="420" viewBox="0 0 1080 420" aria-hidden="true"><defs><pattern id="mesh" width="84" height="62" patternUnits="userSpaceOnUse"><path d="M0,62V0H84" fill="none" stroke="#97ddeb" stroke-width="2" opacity=".2"/></pattern><linearGradient id="area" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#4dc4d3" stop-opacity=".36"/><stop offset="1" stop-color="#4dc4d3" stop-opacity="0"/></linearGradient></defs><rect y="4" width="1080" height="412" fill="url(#mesh)"/><g opacity=".7">{bars}</g><path d="M-30 248 Q130 116 210 177T430 132T610 172T854 162T1120 96V420H-30Z" fill="url(#area)"/><path class="trend" d="M-30 248 Q130 116 210 177T430 132T610 172T854 162T1120 96" fill="none" stroke="#b8f5ff" stroke-linecap="round" stroke-width="5" stroke-dasharray="1450"/></svg>'''
    icons=['<img id="py-symbol" src="assets/python.svg">','<img id="tv-symbol" src="assets/tradingview.svg">']
    for lines in [
       '<path d="M13 26v27M32 6v48M51 13v26"/><path stroke-width="10" d="M13 34v10M32 16v24M51 20v12"/>',
       '<rect x="7" y="10" width="50" height="44" rx="4"/><path d="M9 24h46M9 39h46M23 24v29M40 24v29"/>',
       '<path d="M25 10Q28 34 49 35Q28 37 25 59Q22 37 3 35Q22 33 25 10ZM49 4Q50 16 60 17Q50 18 49 28Q48 18 38 17Q48 16 49 4Z"/>']:
        icons.append('<svg width="64" height="64" viewBox="0 0 64 64" stroke="#092a60" fill="none" stroke-width="4" stroke-linejoin="round" stroke-linecap="round">'+lines+'</svg>')
    names=['Python','TradingView','MetaTrader 5','Excel','Inteligencia artificial']
    rows=''.join(f'<div class="tool" id="tool{i}"><span class="symbol">{icon}</span><div>{name}</div><svg class="check" viewBox="0 0 42 42"><path d="m5 23 10 10L37 9" stroke="currentColor" stroke-linecap="round" stroke-width="6" fill="none"/></svg></div>' for i,(icon,name) in enumerate(zip(icons,names)))
    scenes=''
    js=''
    for i,(start,stop,cl,body) in enumerate(captions):
        ident='cap'+str(i)
        scenes+=f'<div class="cue {cl}" id="{ident}"><div class="copy">{body}</div></div>\n'
        js+=f"cue('#{ident}',{start},{stop},'{cl}');\n"
    body=(P/'diseno.html').read_text(encoding='utf-8')
    values={'dur':fin,'mode':'principal' if g else 'corto','caps':scenes,'graph':graph,'rows':rows,'anim':js,'ta':ta,'tb':tb,'beats':json.dumps(tools),'end':end,'qa':qa}
    for key,val in values.items():
        body=body.replace('@@'+key+'@@',str(val))
    omit='class="logo bright"' if g else 'class="logo dark"'
    save(d/'index.html','\n'.join(line for line in body.splitlines() if omit not in line))
    save(d/'package.json',{'private':True,'scripts':{'check':'hyperframes check'}})
    if (P/'PROMPT.md').exists(): shutil.copyfile(P/'PROMPT.md',d/'PROMPT.md')
for nombre in ('principal','corto'):
    preparar(nombre)
