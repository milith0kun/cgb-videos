import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

RUTA = Path(__file__).with_name('meta_campanas.py')
modulo = None
if RUTA.exists():
    spec = importlib.util.spec_from_file_location('meta_campanas', RUTA)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)


class Respuesta:
    def __init__(self, datos, estado=200):
        self.datos = datos
        self.status_code = estado
    def json(self):
        return self.datos


class Sesion:
    def __init__(self, paginas):
        self.paginas = iter(paginas)
        self.llamadas = []
    def get(self, url, **opciones):
        self.llamadas.append((url, opciones))
        return Respuesta(next(self.paginas))


class PruebasMeta(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(modulo, 'Falta el conector de campañas de Meta')

    def test_copia_solo_credenciales_de_publicidad(self):
        with tempfile.TemporaryDirectory() as tmp:
            origen, destino = Path(tmp)/'origen', Path(tmp)/'destino'
            origen.write_text('META_MARKETING_TOKEN=secreto-marketing\nMETA_AD_ACCOUNT_ID=123456\nMETA_PAGE_TOKEN=secreto-pagina\nMONGODB_URI=privado\nMETA_WHATSAPP_TOKEN=privado-whatsapp\n')
            modulo.conectar(origen,destino)
            texto=destino.read_text()
            self.assertIn('secreto-marketing',texto)
            self.assertNotIn('MONGODB',texto)
            self.assertNotIn('WHATSAPP',texto)

    def test_cuenta_rechaza_rutas_y_normaliza_prefijo(self):
        self.assertEqual(modulo.normalizar_cuenta('123456'),'act_123456')
        with self.assertRaises(ValueError): modulo.normalizar_cuenta('123/ads')

    def test_paginacion_usa_cursores_sin_propagar_token_de_url(self):
        sesion=Sesion([{'data':[{'id':'1'}],'paging':{'next':'https://graph.facebook.com/v26.0/act_123/campaigns?after=dos&access_token=no-copiar','cursors':{'after':'dos'}}},{'data':[{'id':'2'}]}])
        cliente=modulo.ClienteMeta('secreto','act_123',sesion=sesion)
        self.assertEqual(len(cliente.todos('act_123/campaigns',{'fields':'id'})),2)
        self.assertNotIn('access_token',sesion.llamadas[1][1]['params'])
        self.assertEqual(sesion.llamadas[1][1]['params']['after'],'dos')
        self.assertEqual(sesion.llamadas[0][1]['headers']['Authorization'],'Bearer secreto')

    def test_rechaza_paginacion_hacia_otro_dominio(self):
        sesion=Sesion([{'data':[],'paging':{'next':'https://intruso.example/robar','cursors':{'after':'dos'}}}])
        with self.assertRaises(ValueError): modulo.ClienteMeta('secreto','act_123',sesion=sesion).todos('act_123/campaigns',{})
        self.assertEqual(len(sesion.llamadas),1)

    def test_pagina_incompleta_no_se_presenta_como_completa(self):
        sesion=Sesion([{'data':[{'id':'1'}],'paging':{'next':'https://graph.facebook.com/v26.0/act_123/campaigns'}}])
        with self.assertRaises(ValueError): modulo.ClienteMeta('secreto','act_123',sesion=sesion).todos('act_123/campaigns',{})

    def test_redacta_tokens_y_firmas_de_cdn(self):
        datos={'access_token':'secreto','nested':{'image_url':'https://scontent.xx.fbcdn.net/imagen.jpg?oh=firma&oe=expira','texto':'secreto dentro'}}
        salida=json.dumps(modulo.sanear(datos,['secreto']))
        self.assertNotIn('secreto',salida)
        self.assertNotIn('firma',salida)
        self.assertNotIn('expira',salida)
        self.assertIn('imagen.jpg',salida)

    def test_acciones_equivalentes_no_se_suman_dos_veces(self):
        fila={'spend':'100','impressions':'2000','inline_link_clicks':'40','actions':[{'action_type':'onsite_conversion.messaging_conversation_started_7d','value':'10'},{'action_type':'onsite_conversion.total_messaging_connection','value':'10'},{'action_type':'lead','value':'3'},{'action_type':'onsite_conversion.lead_grouped','value':'3'}]}
        m=modulo.resumir_metricas(fila)
        self.assertEqual(m['conversaciones'],10)
        self.assertEqual(m['leads_meta'],3)
        self.assertEqual(m['costo_conversacion'],10)
        self.assertEqual(m['ctr_enlace_porcentaje'],2)

    def test_sin_resultados_costo_es_desconocido(self):
        self.assertIsNone(modulo.resumir_metricas({'spend':'20'})['costo_lead_meta'])

    def test_recupera_medios_estaticos_y_dinamicos(self):
        creativo={'image_url':'https://scontent.xx.fbcdn.net/a.jpg','object_story_spec':{'video_data':{'video_id':'123456'}},'asset_feed_spec':{'videos':[{'video_id':'789012'}],'images':[{'hash':'hash-imagen'}]}}
        medios=modulo.referencias_medios(creativo)
        self.assertEqual(set(medios['videos']),{'123456','789012'})
        self.assertIn('hash-imagen',medios['hashes'])
        self.assertEqual(len(medios['imagenes']),1)

    def test_descarga_rechaza_destinos_locales(self):
        for url in ['http://scontent.xx.fbcdn.net/a','https://127.0.0.1/a','https://example.com/a']:
            with self.assertRaises(ValueError): modulo.validar_cdn(url)

    def test_periodo_incluye_catorce_dias_completos_en_peru(self):
        from datetime import date
        rango=modulo.periodo(14)
        self.assertEqual((date.fromisoformat(rango['until'])-date.fromisoformat(rango['since'])).days,13)

    def test_mime_descargado_no_sustituye_tipo_de_medio(self):
        class Medio:
            status_code=200
            headers={'Content-Type':'image/jpeg'}
            def iter_content(self, tamano): return iter([b'imagen-prueba'])
            def close(self): pass
        with tempfile.TemporaryDirectory() as tmp, patch.object(modulo.requests,'get',return_value=Medio()):
            datos=modulo.descargar('https://scontent.xx.fbcdn.net/a.jpg',Path(tmp)/'a.jpg')
            self.assertNotIn('tipo',datos)
            self.assertEqual(datos['mime'],'image/jpeg')


if __name__=='__main__': unittest.main()
