import os,sys,json,io,urllib.request,difflib,unicodedata,re
sys.stdout.reconfigure(encoding='utf-8')
d=open('assets/voz-raw-v3.wav','rb').read()
r=urllib.request.Request('https://api.deepgram.com/v1/listen?model=nova-3&language=es&smart_format=false&punctuate=false',data=d,headers={'Authorization':'Token '+os.environ['DEEPGRAM_API_KEY'],'Content-Type':'audio/wav'})
j=json.load(urllib.request.urlopen(r))
dg=j['results']['channels'][0]['alternatives'][0]['words']
json.dump(dg,io.open('assets/raw-nova.json','w',encoding='utf-8'),ensure_ascii=False)
print(len(dg))
