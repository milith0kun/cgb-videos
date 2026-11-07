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

    def test_literal_text_still_supported(self):
        self.assertEqual(voz.leer_texto(' Una idea de minería. '), 'Una idea de minería.')

    def test_pronunciacion_institucional_autorizada_conserva_subtitulos(self):
        hablado,guion,mapa=voz.preparar('CIIP LATAM forma parte de CGB Academy.',voz.cargar_pronunciacion())
        self.assertEqual(hablado,'sip latám forma parte de Cegebé Académi.')
        self.assertEqual(guion[0:2],['CIIP','LATAM'])
        self.assertEqual(guion[-2: ],['CGB','Academy.'])
        self.assertEqual(mapa.count(5),1)


if __name__ == '__main__':
    unittest.main()
