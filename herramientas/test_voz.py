import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import voz


class VozTests(unittest.TestCase):
    def test_missing_script_is_not_spoken_as_filename(self):
        with self.assertRaises(FileNotFoundError):
            voz.leer_texto('guion-que-no-existe.txt')

    def test_explicit_engine_controls_default_voice(self):
        with patch.dict('os.environ', {}, clear=True):
            self.assertEqual(voz.elegir_voz('elevenlabs', None), None)
            self.assertEqual(voz.elegir_voz('edge', None), 'es-PE-CamilaNeural')
            self.assertEqual(voz.elegir_voz('deepgram', None), 'aura-2-celeste-es')

    def test_default_and_explicit_voice_without_engine(self):
        with patch.dict('os.environ', {}, clear=True):
            self.assertEqual(voz.resolver_voz(None, None), ('deepgram', 'aura-2-celeste-es'))
            self.assertEqual(voz.resolver_voz(None, 'es-PE-CamilaNeural')[0], 'edge')
        with patch.dict('os.environ', {'VOZ_MOTOR': 'edge'}, clear=True):
            self.assertEqual(voz.resolver_voz(None, None)[0], 'edge')
            self.assertEqual(voz.resolver_voz(None, 'aura-2-luciano-es')[0], 'deepgram')
            self.assertEqual(voz.resolver_voz('deepgram', None)[0], 'deepgram')

    def test_incompatible_configured_voice_does_not_change_engine(self):
        with patch.dict('os.environ', {'DEEPGRAM_VOZ': 'es-PE-CamilaNeural'}, clear=True):
            with self.assertRaisesRegex(ValueError, 'incompatible'):
                voz.resolver_voz('deepgram', None)

    def test_literal_text_still_supported(self):
        self.assertEqual(voz.leer_texto(' Una idea de minería. '), 'Una idea de minería.')

    def test_pronunciacion_institucional_autorizada_conserva_subtitulos(self):
        hablado,guion,mapa=voz.preparar('CIIP LATAM forma parte de CGB Academy.',voz.cargar_pronunciacion())
        self.assertEqual(hablado,'sip latám forma parte de Cegebé Académi.')
        self.assertEqual(guion[0:2],['CIIP','LATAM'])
        self.assertEqual(guion[-2: ],['CGB','Academy.'])
        self.assertEqual(mapa.count(5),1)


class VozCliTests(unittest.TestCase):
    def setUp(self):
        self.proyecto = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.enterContext(patch.dict('os.environ', {}, clear=True))
        self.enterContext(patch.object(voz, 'cargar_env'))
        self.enterContext(patch('sys.stdout', new_callable=io.StringIO))
        self.errores = self.enterContext(patch('sys.stderr', new_callable=io.StringIO))
        self.enterContext(patch.object(voz, 'deepgram_tts'))
        self.stt = self.enterContext(patch.object(voz, 'deepgram_stt'))
        self.stt.return_value = [{'text': 'Sip', 'start': 0.1, 'end': 0.4}]
        self.convertir = self.enterContext(patch.object(voz, 'a_mp3'))
        self.comando = self.enterContext(patch.object(voz.subprocess, 'run'))
        self.comando.return_value.stdout = '0.6'

    def ejecutar(self, *args):
        with patch('sys.argv', ['voz.py', str(self.proyecto), *args]):
            voz.main()

    def test_rechaza_motor_y_voz_incompatibles_antes_de_generar(self):
        with patch.object(voz, 'generar') as generar:
            for motor, nombre in [('deepgram', 'es-PE-CamilaNeural'), ('edge', 'aura-2-celeste-es'),
                                  ('elevenlabs', 'aura-2-celeste-es')]:
                with self.subTest(motor=motor), self.assertRaises(SystemExit) as error:
                    self.ejecutar('CIIP', '--motor', motor, '--voz', nombre)
                self.assertEqual(error.exception.code, 2)
            self.assertIn('incompatible', self.errores.getvalue())
            generar.assert_not_called()

    @unittest.skip("Deepgram ya no genera voz (regla del usuario 2026-12-18): solo transcribe")
    def test_collage_usa_timeline_sin_necesitar_archivos_html(self):
        src = self.proyecto / 'src'
        src.mkdir()
        (src / 'Root.tsx').touch()
        (src / 'Collage.tsx').touch()
        (self.proyecto / 'package.json').write_text('{"dependencies":{"remotion":"4.0.542"}}')
        (self.proyecto / 'guion').mkdir()
        guion = self.proyecto / 'guion/voz.txt'
        guion.write_text('CIIP', encoding='utf-8')
        with patch.object(voz, 'inyectar_en_subtitulos') as inyectar:
            self.ejecutar(str(guion), '--motor', 'deepgram')
            inyectar.assert_not_called()
        salida = self.proyecto / 'voz'
        self.assertEqual(self.comando.call_args_list[0].args[0][-1], str(salida / 'voz.wav'))
        timeline = json.loads((salida / 'timeline.json').read_text(encoding='utf-8'))
        self.assertEqual(timeline['palabras'], [{'w': 'CIIP', 's': 0.1, 'e': 0.4}])
        self.assertEqual(json.loads((salida / 'voz.nova3.json').read_text(encoding='utf-8')), self.stt.return_value)
        self.assertFalse((self.proyecto / 'assets').exists())

    def test_no_confunde_un_proyecto_cualquiera_con_el_estudio(self):
        src = self.proyecto / 'src'
        src.mkdir()
        (src / 'Root.tsx').touch()
        paquete = self.proyecto / 'package.json'
        paquete.write_text('{"dependencies":{"remotion":"4.0.542"}}')
        self.assertFalse(voz.es_collage_remotion(self.proyecto))
        (src / 'Collage.tsx').touch()
        for contenido in ['{}', '{', '[]', '{"dependencies":{"react":"19"}}']:
            paquete.write_text(contenido)
            with self.subTest(contenido=contenido):
                self.assertFalse(voz.es_collage_remotion(self.proyecto))

    @unittest.skip("Deepgram ya no genera voz (regla del usuario 2026-12-18): solo transcribe")
    def test_promo_separa_transcripcion_real_de_subtitulos(self):
        (self.proyecto / 'index.html').touch()
        self.ejecutar('CIIP', '--nombre', 'prueba')
        salida = self.proyecto / 'assets'
        self.assertEqual(json.loads((salida / 'prueba.nova3.json').read_text(encoding='utf-8')), self.stt.return_value)
        self.assertEqual(json.loads((salida / 'prueba.transcript.json').read_text(encoding='utf-8'))[0]['text'], 'CIIP')

    @unittest.skip("Deepgram ya no genera voz (regla del usuario 2026-12-18): solo transcribe")
    def test_sin_palabras_no_inventa_tiempos_ni_reemplaza_audio(self):
        (self.proyecto / 'index.html').touch()
        self.stt.return_value = []
        with self.assertRaisesRegex(SystemExit, 'Nova-3'):
            self.ejecutar('CIIP', '--motor', 'deepgram')
        self.convertir.assert_not_called()
        self.assertEqual(list((self.proyecto / 'assets').iterdir()), [])

    def test_deepgram_no_genera_voz(self):
        (self.proyecto / 'index.html').touch()
        with self.assertRaisesRegex(ValueError, 'solo se usa para transcribir'):
            self.ejecutar('CIIP', '--motor', 'deepgram')


if __name__ == '__main__':
    unittest.main()
