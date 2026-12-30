import os,sys,json,urllib.request
sys.stdout.reconfigure(encoding='utf-8')
d=open(sys.argv[1],'rb').read()
r=urllib.request.Request('https://api.deepgram.com/v1/listen?model=nova-3&language=es&smart_format=true&punctuate=true',data=d,headers={'Authorization':'Token '+os.environ['DEEPGRAM_API_KEY'],'Content-Type':'audio/mpeg'})
j=json.load(urllib.request.urlopen(r))
a=j['results']['channels'][0]['alternatives'][0]
print(a['transcript'])
print(' | '.join('%s %.2f'%(w['word'],w['start']) for w in a['words'] if w['word'] in('Tus','tus','Primero,','primero','Para','CIIP','corriges','Luego','Nessus','dominios')))
