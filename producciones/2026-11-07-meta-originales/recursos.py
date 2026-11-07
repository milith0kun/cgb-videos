import json
from pathlib import Path
import re
import requests
base=Path(__file__).resolve().parent
urls=['https://www.deswik.com/','https://www.seequent.com/products-solutions/leapfrog-geo/','https://guidelines.n8n.design/logo','https://leds.cgbacademy.tech/taller/101126ta-azure-a-databricks']
resultados=[]
for url in urls:
    try:
        r=requests.get(url,timeout=35); r.encoding='utf-8'
        recursos=list(dict.fromkeys(re.findall(r'''(?:https?:)?//[^<>\s"']+\.(?:svg|png|webp)(?:\?[^<>\s"']*)?''',r.text)))
        resultado={'url':url,'estado':r.status_code,'recursos':recursos}
        if 'taller/' in url:
            texto=re.sub(r'<script[\s\S]*?</script>|<style[\s\S]*?</style>','',r.text)
            texto=re.sub(r'<[^>]+>',' ',texto)
            from html import unescape
            resultado['texto']=' '.join(unescape(texto).split())
        resultados.append(resultado)
    except requests.RequestException: resultados.append({'url':url,'estado':'inaccesible'})
(base/'fuentes-recursos.json').write_text(json.dumps(resultados,ensure_ascii=False,indent=2),encoding='utf-8')
for r in resultados:
    print(r['url'],r['estado'])
    for v in r.get('recursos',[]):
        if any(x in v.lower() for x in ['logo','leapfrog','n8n','symbol','brand','deswik']): print(v)
    if r.get('texto'): print(r['texto'][:9000])
