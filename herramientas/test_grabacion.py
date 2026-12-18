import unittest

import grabacion


class Montaje(unittest.TestCase):
    def test_los_tiempos_se_trasladan_al_orden_del_montaje(self):
        tomas = {1: [{"text": "latam", "start": 5.0, "end": 5.4}],
                 2: [{"text": "fuera", "start": 0.2, "end": 0.5}, {"text": "hola", "start": 2.1, "end": 2.5}]}
        cortes = [{"toma": 2, "desde": 2, "hasta": 3}, {"toma": 1, "desde": 4.5, "hasta": 6}]
        r = grabacion.trasladar(cortes, tomas, {"latam": "LATAM"})
        self.assertEqual([(p["text"], p["start"]) for p in r], [("hola", 0.1), ("LATAM", 1.5)])

    def test_corrige_los_nombres_de_marca(self):
        tomas = {1: [{"text": t, "start": i, "end": i + 0.5} for i, t in enumerate(["CGV", "ZipLatam,", "Latam."])]}
        r = grabacion.trasladar([{"toma": 1, "desde": 0, "hasta": 4}], tomas, grabacion.correcciones_de_marca())
        self.assertEqual([p["text"] for p in r], ["CGB", "CIIP LATAM,", "LATAM."])

    def test_ajusta_todas_las_duraciones(self):
        html = (grabacion.voz.RAIZ / "plantillas/grabacion/index.html").read_text(encoding="utf-8")
        r = grabacion.ajustar_duraciones(html, 20)
        self.assertEqual(r.count('data-duration="20.000"'), 4)
        self.assertIn('data-start="20.000"', r)
        self.assertIn('data-duration="22.500"', r)


if __name__ == "__main__":
    unittest.main()
