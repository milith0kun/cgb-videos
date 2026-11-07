"""Meta → VideosCGB. Consultas GET y descargas; sin operaciones de publicación."""
from __future__ import annotations
import argparse
from datetime import datetime, timedelta
import hashlib
import json
import math
from pathlib import Path
import re
import sys
import time
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
from zoneinfo import ZoneInfo
import requests
from dotenv import dotenv_values

RAIZ = Path(__file__).resolve().parent.parent
VERSION = 'v26.0'
CAMPOS_CREDENCIALES = ('META_MARKETING_TOKEN','META_AD_ACCOUNT_ID','META_PAGE_TOKEN','META_PAGE_ID')
DOMINIOS_CDN = ('fbcdn.net','fbsbx.com','cdninstagram.com')


def normalizar_cuenta(cuenta):
    numero = str(cuenta).removeprefix('act_')
    if not re.fullmatch(r'\d{3,25}',numero): raise ValueError('ID de cuenta publicitaria inválido')
    return 'act_'+numero


def conectar(origen, destino):
    valores = dotenv_values(origen, interpolate=False)
    if not valores.get('META_MARKETING_TOKEN') or not valores.get('META_AD_ACCOUNT_ID'):
        raise ValueError('Falta el token de Marketing o la cuenta en el archivo de origen')
    normalizar_cuenta(valores['META_AD_ACCOUNT_ID'])
    seleccion = {k:valores[k] for k in CAMPOS_CREDENCIALES if valores.get(k)}
    seleccion['META_API_VERSION'] = VERSION
    texto = '# Credenciales privadas de publicidad. No compartir.\n'
    texto += '\n'.join(k+'='+json.dumps(v,ensure_ascii=False) for k,v in seleccion.items())+'\n'
    Path(destino).write_text(texto,encoding='utf-8')
    try: Path(destino).chmod(0o600)
    except OSError: pass
    return {'conectada':True,'variables':list(seleccion),'origen':str(Path(origen).resolve())}


def configuracion():
    datos = dotenv_values(RAIZ/'.env.meta',interpolate=False)
    if not datos.get('META_MARKETING_TOKEN') or not datos.get('META_AD_ACCOUNT_ID'):
        raise ValueError('Primero ejecuta npm run meta:conectar')
    return datos


def validar_cdn(url):
    partes=urlsplit(url)
    host=(partes.hostname or '').lower()
    if partes.scheme!='https' or partes.username or partes.password or partes.port not in (None,443) or not any(host==d or host.endswith('.'+d) for d in DOMINIOS_CDN):
        raise ValueError('La descarga no pertenece a un CDN HTTPS de Meta permitido')
    return url


def sanear(valor, secretos=()):
    if isinstance(valor,dict):
        return {k:sanear(v,secretos) for k,v in valor.items() if k.lower() not in {'access_token','token','authorization','appsecret_proof','client_secret','paging'}}
    if isinstance(valor,list): return [sanear(v,secretos) for v in valor]
    if isinstance(valor,str):
        for secreto in secretos:
            if secreto: valor=valor.replace(secreto,'[REDACTADO]')
        if valor.startswith('https://'):
            p=urlsplit(valor)
            if any((p.hostname or '')==d or (p.hostname or '').endswith('.'+d) for d in DOMINIOS_CDN):
                return urlunsplit((p.scheme,p.netloc,p.path,'',''))
            q=[(k,v) for k,v in parse_qsl(p.query) if k.lower() not in {'access_token','token','appsecret_proof'}]
            return urlunsplit((p.scheme,p.netloc,p.path,urlencode(q),p.fragment))
    return valor


class ErrorMeta(RuntimeError):
    def __init__(self, estado, codigo=None, subcodigo=None):
        self.estado,self.codigo,self.subcodigo=estado,codigo,subcodigo
        super().__init__(f'Meta rechazó la lectura: HTTP {estado}, código {codigo}, subcódigo {subcodigo}.')


class ClienteMeta:
    def __init__(self, token, cuenta, version=VERSION, sesion=None):
        self.token,self.cuenta=token,normalizar_cuenta(cuenta)
        if not re.fullmatch(r'v\d+\.0',version): raise ValueError('Versión de API inválida')
        self.version=version
        self.sesion=sesion or requests.Session()

    def leer(self,ruta,parametros=None):
        if not re.fullmatch(r'[a-zA-Z0-9_/-]+',ruta) or '..' in ruta: raise ValueError('Ruta de lectura inválida')
        url=f'https://graph.facebook.com/{self.version}/{ruta}'
        for intento in range(3):
            try:
                respuesta=self.sesion.get(url,params=dict(parametros or {}),headers={'Authorization':'Bearer '+self.token},timeout=(15,90))
            except requests.RequestException:
                if intento<2: time.sleep(2**intento); continue
                raise RuntimeError('No se pudo conectar con Meta. No se guardaron credenciales en el error.') from None
            try: cuerpo=respuesta.json()
            except (ValueError,requests.JSONDecodeError): raise RuntimeError('Meta devolvió una respuesta no válida') from None
            if respuesta.status_code in (429,500,502,503,504) and intento<2:
                time.sleep(2**intento); continue
            if respuesta.status_code>=400 or 'error' in cuerpo:
                error=cuerpo.get('error',{})
                raise ErrorMeta(respuesta.status_code,error.get('code'),error.get('error_subcode'))
            return cuerpo
        raise RuntimeError('Se agotaron los intentos de lectura')

    def todos(self,ruta,parametros,max_paginas=30):
        consulta=dict(parametros)
        filas=[]; vistos=set()
        for _ in range(max_paginas):
            cuerpo=self.leer(ruta,consulta)
            if not isinstance(cuerpo.get('data'),list): raise ValueError('Página de Meta sin lista de datos')
            filas.extend(cuerpo['data'])
            pagina=cuerpo.get('paging',{})
            if not pagina.get('next'): return filas
            siguiente=urlsplit(pagina['next'])
            if siguiente.scheme!='https' or siguiente.hostname!='graph.facebook.com' or siguiente.path != f'/{self.version}/{ruta}':
                raise ValueError('Meta devolvió una paginación no autorizada')
            cursor=pagina.get('cursors',{}).get('after')
            if not cursor or cursor in vistos: raise ValueError('Paginación incompleta o repetida')
            vistos.add(cursor); consulta['after']=cursor
        raise ValueError('Límite de páginas alcanzado: consulta incompleta')


def numero(valor):
    try:
        n=float(valor)
        return n if math.isfinite(n) else 0.0
    except (ValueError,TypeError): return 0.0


def resumir_metricas(fila):
    acciones={x['action_type']:numero(x.get('value')) for x in fila.get('actions',[])}
    def primera(tipos):
        return next((acciones[t] for t in tipos if t in acciones),0)
    gasto=numero(fila.get('spend')); impresiones=numero(fila.get('impressions'))
    conversaciones=primera(['onsite_conversion.messaging_conversation_started_7d','onsite_conversion.total_messaging_connection','onsite_conversion.messaging_first_reply'])
    leads=primera(['lead','onsite_conversion.lead_grouped','offsite_conversion.fb_pixel_lead'])
    enlaces=numero(fila.get('inline_link_clicks'))
    return {'gasto':gasto,'moneda':fila.get('account_currency'),'impresiones':int(impresiones),'alcance':int(numero(fila.get('reach'))),'frecuencia':numero(fila.get('frequency')),'clics':int(numero(fila.get('clicks'))),'clics_enlace':int(enlaces),'ctr_enlace_porcentaje':round(100*enlaces/impresiones,3) if impresiones else None,'conversaciones':int(conversaciones),'leads_meta':int(leads),'costo_conversacion':round(gasto/conversaciones,4) if conversaciones else None,'costo_lead_meta':round(gasto/leads,4) if leads else None}


def referencias_medios(creativo):
    videos=set(); hashes=set(); imagenes=set()
    def visitar(objeto):
        if isinstance(objeto,dict):
            for clave,valor in objeto.items():
                if clave=='video_id' and str(valor).isdigit(): videos.add(str(valor))
                if clave in ('image_hash','hash') and isinstance(valor,str): hashes.add(valor)
                if clave in ('image_url','thumbnail_url','picture','url') and isinstance(valor,str):
                    try: validar_cdn(valor); imagenes.add(valor)
                    except ValueError: pass
                visitar(valor)
        elif isinstance(objeto,list):
            for valor in objeto: visitar(valor)
    visitar(creativo)
    return {'videos':sorted(videos),'hashes':sorted(hashes),'imagenes':sorted(imagenes)}


def descargar(url,destino,limite_mb=250):
    # No se envía el token de Graph a los hosts de medios ni a sus redirecciones.
    actual=url
    for _ in range(6):
        validar_cdn(actual)
        try: respuesta=requests.get(actual,stream=True,timeout=(15,90),allow_redirects=False)
        except requests.RequestException: raise RuntimeError('No se pudo descargar el medio de Meta') from None
        if respuesta.status_code in (301,302,303,307,308):
            from urllib.parse import urljoin
            actual=urljoin(actual,respuesta.headers.get('Location','')); respuesta.close(); continue
        if respuesta.status_code!=200:
            respuesta.close(); raise RuntimeError(f'Medio no disponible: HTTP {respuesta.status_code}')
        tipo=respuesta.headers.get('Content-Type','').split(';')[0]
        if not (tipo.startswith(('image/','video/')) or tipo=='application/octet-stream'):
            respuesta.close(); raise ValueError('El CDN no devolvió una imagen o un video')
        if numero(respuesta.headers.get('Content-Length'))>limite_mb*1024**2:
            respuesta.close(); raise ValueError(f'Medio supera el límite de {limite_mb} MB')
        destino=Path(destino); destino.parent.mkdir(parents=True,exist_ok=True)
        temporal=destino.with_suffix(destino.suffix+'.part')
        total=0
        try:
            with temporal.open('wb') as salida:
                for bloque in respuesta.iter_content(1024*1024):
                    total+=len(bloque)
                    if total>limite_mb*1024**2: raise ValueError('Medio supera el límite de descarga')
                    salida.write(bloque)
            if not total: raise ValueError('Medio vacío')
            temporal.replace(destino)
        finally:
            respuesta.close()
            if temporal.exists(): temporal.unlink()
        return {'archivo':str(destino),'bytes':total,'sha256':hashlib.sha256(destino.read_bytes()).hexdigest(),'mime':tipo}
    raise ValueError('Demasiadas redirecciones del CDN')


def guardar_json(ruta,valor,secretos=()):
    ruta=Path(ruta); ruta.parent.mkdir(parents=True,exist_ok=True)
    ruta.write_text(json.dumps(sanear(valor,secretos),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


def periodo(dias):
    if not 1<=dias<=90: raise ValueError('El periodo debe tener entre 1 y 90 días')
    ayer=datetime.now(ZoneInfo('America/Lima')).date()-timedelta(days=1)
    return {'since':str(ayer-timedelta(days=dias-1)),'until':str(ayer)}


def metricas(cliente,ruta,rango,nivel):
    return cliente.todos(ruta,{'level':nivel,'fields':'campaign_id,campaign_name,adset_id,ad_id,ad_name,spend,impressions,reach,frequency,clicks,inline_link_clicks,actions,account_currency,date_start,date_stop','time_range':json.dumps(rango),'limit':'200'})


def listar(cliente,rango,salida):
    cuenta=cliente.leer(cliente.cuenta,{'fields':'id,name,currency,timezone_name,account_status'})
    campanas=cliente.todos(cliente.cuenta+'/campaigns',{'fields':'id,name,status,effective_status,objective,start_time,stop_time','effective_status':'["ACTIVE"]','limit':'100'})
    campanas=[c for c in campanas if c.get('effective_status')=='ACTIVE']
    consulta_error=None
    try:
        filas=metricas(cliente,cliente.cuenta+'/insights',rango,'campaign')
        por_id={f['campaign_id']:f for f in filas}
    except (ErrorMeta,RuntimeError,ValueError) as e:
        consulta_error=str(e); por_id={}
    for c in campanas:
        c['metricas']=resumir_metricas(por_id[c['id']]) if c['id'] in por_id else None
    informe={'consulta':datetime.now(ZoneInfo('America/Lima')).isoformat(),'cuenta':cuenta,'periodo':rango,'metricas_error':consulta_error,'campanas':campanas}
    guardar_json(salida/'campanas-activas.json',informe,[cliente.token])
    lineas=['# Campañas activas de Meta','',f'Consulta: {informe["consulta"]}. Periodo de métricas: {rango["since"]} a {rango["until"]}, según zona horaria de la cuenta. Se excluye el día de hoy.','', '| Campaña | ID | Objetivo | Gasto | Conversaciones | Leads Meta |','|---|---|---|---:|---:|---:|']
    for c in campanas:
        m=c.get('metricas') or {}
        lineas.append(f'| {c["name"].replace("|","/")} | {c["id"]} | {c.get("objective","")} | {m.get("gasto","sin datos")} {m.get("moneda","") or ""} | {m.get("conversaciones","—")} | {m.get("leads_meta","—")} |')
    if consulta_error: lineas+=['',f'Métricas no disponibles: {consulta_error}']
    lineas+=['','No se suman alias equivalentes de conversión. Conversaciones y leads son resultados atribuidos por Meta: no equivalen a matrículas. Una diferencia de costo no prueba que la creatividad sea su causa.','', 'Para recuperar una campaña: `npm run meta:recuperar -- <ID> --descargar`. Los archivos de esta carpeta son privados y no forman parte de las entregas públicas.']
    (salida/'CAMPANAS-ACTIVAS.md').write_text('\n'.join(lineas)+'\n',encoding='utf-8')
    return informe


def recuperar(cliente,campana_id,rango,salida,con_descargas=False,token_pagina=None):
    if not re.fullmatch(r'\d{5,25}',campana_id): raise ValueError('ID de campaña inválido')
    campana=cliente.leer(campana_id,{'fields':'id,name,status,effective_status,objective,account_id'})
    if normalizar_cuenta(campana['account_id'])!=cliente.cuenta: raise ValueError('La campaña no pertenece a la cuenta configurada')
    if campana.get('effective_status')!='ACTIVE': raise ValueError('La campaña ya no está efectivamente activa; actualiza la lista')
    carpeta=salida/campana_id; carpeta.mkdir(parents=True,exist_ok=True)
    anuncios=cliente.todos(campana_id+'/ads',{'fields':'id,name,status,effective_status,adset_id,creative{id}','limit':'100'})
    conjuntos=cliente.todos(campana_id+'/adsets',{'fields':'id,name,status,effective_status,optimization_goal,destination_type','limit':'100'})
    advertencias=[]
    try: rendimiento=metricas(cliente,campana_id+'/insights',rango,'ad')
    except (ErrorMeta,RuntimeError,ValueError) as e: rendimiento=[]; advertencias.append(str(e))
    por_anuncio={f['ad_id']:f for f in rendimiento}
    try:
        retencion=cliente.todos(campana_id+'/insights',{'level':'ad','fields':'ad_id,video_play_actions,video_p25_watched_actions,video_p50_watched_actions,video_p75_watched_actions,video_p95_watched_actions,video_p100_watched_actions,video_thruplay_watched_actions,video_avg_time_watched_actions','time_range':json.dumps(rango),'limit':'100'})
    except (ErrorMeta,RuntimeError,ValueError) as e: retencion=[]; advertencias.append('Retención de video no disponible: '+str(e))
    creativos={}; medios=[]; fallos=[]; descargados={}
    for anuncio in anuncios:
        anuncio['metricas']=resumir_metricas(por_anuncio[anuncio['id']]) if anuncio['id'] in por_anuncio else None
        creativo_id=(anuncio.get('creative') or {}).get('id')
        if not creativo_id or creativo_id in creativos: continue
        try:
            creativo=cliente.leer(creativo_id,{'fields':'id,name,body,title,object_type,object_story_spec,asset_feed_spec,image_hash,image_url,thumbnail_url,video_id,effective_object_story_id,call_to_action_type'})
            creativos[creativo_id]=creativo
            refs=referencias_medios(creativo)
            # Recuperar las imágenes originales por hash, no limitarse al thumbnail.
            if refs['hashes']:
                try:
                    imagenes=cliente.todos(cliente.cuenta+'/adimages',{'fields':'hash,url,url_128,width,height','hashes':json.dumps(refs['hashes']),'limit':'100'})
                    refs['imagenes']+=list(dict.fromkeys(x['url'] for x in imagenes if x.get('url')))
                except (ErrorMeta,ValueError,RuntimeError) as e: advertencias.append(f'Imágenes por hash {creativo_id}: {e}')
            for indice,url in enumerate(dict.fromkeys(refs['imagenes'])):
                ref={'creativo_id':creativo_id,'tipo':'imagen','url':url}
                if con_descargas:
                    try:
                        if url not in descargados:
                            extension=Path(urlsplit(url).path).suffix.lower()
                            if extension not in ('.png','.jpg','.jpeg','.webp'): extension='.jpg'
                            descargados[url]=descargar(url,carpeta/'materiales'/f'{creativo_id}-imagen-{indice}{extension}',30)
                        ref.update(descargados[url])
                    except (ValueError,RuntimeError,OSError) as e: ref['error']=str(e)
                medios.append(ref)
            for video_id in refs['videos']:
                ref={'creativo_id':creativo_id,'tipo':'video','video_id':video_id}
                video=None
                for lector in [cliente]+([ClienteMeta(token_pagina,cliente.cuenta,cliente.version)] if token_pagina else []):
                    try:
                        video=lector.leer(video_id,{'fields':'id,title,description,length,source,permalink_url'})
                        if video.get('source'): break
                    except (ErrorMeta,RuntimeError,ValueError) as e: ref['lectura_error']=str(e)
                if video:
                    ref['duracion_segundos']=video.get('length'); ref['titulo']=video.get('title'); ref['permalink_url']=video.get('permalink_url')
                if video and video.get('source'):
                    ref['original_disponible']=True
                    if con_descargas:
                        try:
                            if video_id not in descargados: descargados[video_id]=descargar(video['source'],carpeta/'materiales'/f'{video_id}.mp4')
                            ref.update(descargados[video_id])
                        except (ValueError,RuntimeError,OSError) as e: ref['error']=str(e)
                else:
                    ref['original_disponible']=False
                    ref['nota']='No se obtuvo el original. No confundir la miniatura con el video.'
                medios.append(ref)
        except (ErrorMeta,RuntimeError,ValueError) as e: fallos.append({'creativo_id':creativo_id,'error':str(e)})
    informe={'consulta':datetime.now(ZoneInfo('America/Lima')).isoformat(),'periodo':rango,'campana':campana,'conjuntos':conjuntos,'anuncios':anuncios,'creativos':list(creativos.values()),'metricas_originales':rendimiento,'retencion_video':retencion,'medios':medios,'fallos':fallos,'advertencias':advertencias}
    guardar_json(carpeta/'campana.json',informe,[cliente.token,token_pagina])
    activos=[a for a in anuncios if a.get('effective_status')=='ACTIVE']
    texto=f'# {campana["name"]}\n\nID: {campana_id}. Consulta: {informe["consulta"]}.\n\nAnuncios: {len(anuncios)}; efectivamente activos: {len(activos)}. Creativos recuperados: {len(creativos)}.\n\n'
    texto+='| Anuncio | ID | Estado efectivo | Gasto | Costo conversación | Costo lead Meta |\n|---|---|---|---:|---:|---:|\n'
    for a in anuncios:
        m=a.get('metricas') or {}
        texto+=f'| {a["name"].replace("|","/")} | {a["id"]} | {a.get("effective_status","")} | {m.get("gasto","—")} | {m.get("costo_conversacion","—")} | {m.get("costo_lead_meta","—")} |\n'
    texto+='\n## Material recuperado\n\n'
    for m in medios: texto+=f'- {m["tipo"]}: {Path(m["archivo"]).name if m.get("archivo") else m.get("nota") or m.get("error") or "referencia disponible; descargar para revisar"}\n'
    texto+='\n## Antes de crear variantes\n\nAbrir flyers, extraer fotogramas de cada video original y revisar la secuencia completa y su voz. Registrar oferta, curso, precio, fechas y CTA; verificar vigencia con la ficha o la campaña. Separar observaciones de hipótesis. Si falta el video original, registrar la limitación y no afirmar que se revisó.\n\n'+ '\n'.join('- '+a for a in advertencias)
    (carpeta/'RESUMEN.md').write_text(texto,encoding='utf-8')
    return informe


def main():
    sys.stdout.reconfigure(encoding='utf-8'); sys.stderr.reconfigure(encoding='utf-8')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('accion',choices=['conectar','listar','recuperar'])
    parser.add_argument('campanas',nargs='*')
    parser.add_argument('--origen',default=str(RAIZ.parent/'CGB Leads/.env.local'))
    parser.add_argument('--dias',type=int,default=14)
    parser.add_argument('--todas-activas',action='store_true')
    parser.add_argument('--descargar',action='store_true')
    args=parser.parse_args()
    if args.accion=='conectar':
        resultado=conectar(Path(args.origen),RAIZ/'.env.meta')
        print('Conexión privada configurada; variables seleccionadas: '+', '.join(resultado['variables']))
        return
    datos=configuracion(); cliente=ClienteMeta(datos['META_MARKETING_TOKEN'],datos['META_AD_ACCOUNT_ID'],datos.get('META_API_VERSION') or VERSION)
    fecha=datetime.now(ZoneInfo('America/Lima')).date().isoformat()
    salida=RAIZ/'.meta'/fecha
    salida.mkdir(parents=True,exist_ok=True)
    rango=periodo(args.dias)
    if args.accion=='listar' or args.todas_activas:
        informe=listar(cliente,rango,salida)
        print(f'Campañas efectivamente activas: {len(informe["campanas"])}')
        for c in informe['campanas']: print(c['id']+' · '+c['name'])
        print('Informe: '+str(salida/'CAMPANAS-ACTIVAS.md'))
        if args.accion=='listar': return
    ids=[c['id'] for c in informe['campanas']] if args.todas_activas else args.campanas
    if not ids: parser.error('Indica los IDs o --todas-activas')
    errores=[]
    for campana_id in ids:
        try:
            informe=recuperar(cliente,campana_id,rango,salida,args.descargar,datos.get('META_PAGE_TOKEN'))
            print(f'{campana_id}: {len(informe["anuncios"])} anuncios, {len(informe["creativos"])} creativos, {len(informe["medios"])} referencias de medios. Fallos: {len(informe["fallos"])}.')
        except (RuntimeError,ValueError,OSError) as e: errores.append((campana_id,str(e))); print(f'{campana_id}: {e}',file=sys.stderr)
    if errores: sys.exit(1)


if __name__=='__main__':
    try: main()
    except (RuntimeError,ValueError,OSError) as e:
        print(str(e),file=sys.stderr); sys.exit(1)
