import json
d=json.load(open('analisis/transcript.json',encoding='utf-8-sig'))
w=d if isinstance(d,list) else d['words']
def m(t):
    if t<2.70: return None
    if t<29.60+0.05: return t-2.70
    if t>=29.74: return t-2.84
    return None
words=[]
for x in w:
    s=m(x['start']+0.001); e=m(x['end']-0.001)
    if s is None: continue
    if e is None: e=s+0.2
    words.append([x['text'],round(s,2),round(e,2)])
for i in range(len(words)-1):  # unir huecos pequeños
    if words[i+1][1]-words[i][2]<0.5: words[i][2]=max(words[i][2],words[i+1][1]-0.01)
# corrección ortográfica por si la salida perdió acentos
fix={'tambin':'también','Adems,':'Además,','prcticos':'prácticos','programacin':'programación','Inscrbete':'Inscríbete','Especializacin':'Especialización'}
for x in words:
    x[0]=fix.get(x[0],x[0])
open('analisis/palabras_out.json','w',encoding='utf-8').write(json.dumps(words,ensure_ascii=False))
html=open('src/plantilla2.html',encoding='utf-8').read().replace('/*PALABRAS*/',json.dumps(words,ensure_ascii=False))
open('index.html','w',encoding='utf-8').write(html)
print(len(words),words[:3],words[-2:])
