import hashlib
import io
import json
from pathlib import Path
import re
import shutil
import zipfile
import requests

base=Path(__file__).resolve().parent
raiz=base.parent.parent
destino=raiz/'marca/software'; destino.mkdir(parents=True,exist_ok=True)
registros=[]
for nombre in ['python','r','power-bi','rstudio']:
    origen=raiz.parent/'BosetoCGBacademy/src/assets/logos/software'/f'{nombre}.svg'
    shutil.copyfile(origen,destino/f'{nombre}.svg')
    registros.append({'archivo':nombre+'.svg','fuente':str(origen),'tipo':'recurso de marca local'})
urls={
 'azure.svg':'https://raw.githubusercontent.com/devicons/devicon/master/icons/azure/azure-original.svg',
 'databricks.svg':'https://raw.githubusercontent.com/simple-icons/simple-icons/develop/icons/databricks.svg',
 'spark.svg':'https://raw.githubusercontent.com/devicons/devicon/master/icons/apachespark/apachespark-original.svg',
 'n8n.svg':'https://guidelines.n8n.design/downloads/logo/lockup/n8n-logo-black-accent.svg',
 'tradingview.svg':'https://raw.githubusercontent.com/simple-icons/simple-icons/develop/icons/tradingview.svg',
}
for nombre,url in urls.items():
    r=requests.get(url,timeout=35)
    if r.status_code==200 and '<svg' in r.text[:1500]:
        (destino/nombre).write_bytes(r.content)
        registros.append({'archivo':nombre,'fuente':url,'tipo':'marca oficial n8n' if nombre=='n8n.svg' else 'vector de marca de repositorio abierto, geometría sin alterar'})
    else: print('No disponible',nombre,r.status_code)

# Logo Deswik directamente desde el sitio del fabricante; no se toma del anuncio.
r=requests.get('https://www.deswik.com/',timeout=35)
from urllib.parse import urljoin
candidatos=re.findall(r'''(?:src|href)=["']([^"']+)["']''',r.text)
candidatos=[urljoin(r.url,x) for x in candidatos if ('logo' in x.lower() or 'deswik' in x.lower()) and re.search(r'\.(svg|png|webp)',x,re.I)]
print('Deswik candidatos',candidatos[:10])
for url in candidatos:
    if any(x in url.lower() for x in ['white','logo','brand']):
        rr=requests.get(url,timeout=25)
        if rr.status_code==200 and (rr.headers.get('Content-Type','').startswith('image/') or '<svg' in rr.text[:500]):
            extension='.svg' if '<svg' in rr.text[:500] else '.png'
            nombre='deswik'+extension
            (destino/nombre).write_bytes(rr.content)
            registros.append({'archivo':nombre,'fuente':url,'tipo':'fabricante Deswik'})
            break
for fila in registros:
    fila['sha256']=hashlib.sha256((destino/fila['archivo']).read_bytes()).hexdigest()
(destino/'FUENTES.json').write_text(json.dumps(registros,ensure_ascii=False,indent=2),encoding='utf-8')
print('Logos guardados:',[r['archivo'] for r in registros])
