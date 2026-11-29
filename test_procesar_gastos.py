import tempfile
import unittest
from pathlib import Path

from procesar_gastos import leer_gastos, resumir, validar_fila


class ValidarFilaTest(unittest.TestCase):
    def test_fila_valida(self):
        registro, error = validar_fila(
            {"fecha": "2026-11-03", "monto": "45.5", "categoria": "Comida", "descripcion": " tacos "},
            2,
        )
        self.assertIsNone(error)
        self.assertEqual(registro, {
            "fecha": "2026-11-03",
            "monto": 45.5,
            "categoria": "comida",
            "descripcion": "tacos",
        })

    def test_fecha_invalida(self):
        registro, error = validar_fila({"fecha": "03/11/2026", "monto": "10", "categoria": "ocio"}, 5)
        self.assertIsNone(registro)
        self.assertIn("línea 5", error)

    def test_monto_no_positivo(self):
        for monto in ["0", "-20", "nan", "abc"]:
            with self.subTest(monto=monto):
                registro, error = validar_fila(
                    {"fecha": "2026-11-03", "monto": monto, "categoria": "ocio"}, 3
                )
                self.assertIsNone(registro)
                self.assertIsNotNone(error)

    def test_categoria_no_valida(self):
        registro, error = validar_fila({"fecha": "2026-11-03", "monto": "10", "categoria": "viajes"}, 4)
        self.assertIsNone(registro)
        self.assertIn("no válida", error)


class LeerYResumirTest(unittest.TestCase):
    def test_lee_csv_y_separa_errores(self):
        contenido = (
            "fecha,monto,categoria,descripcion\n"
            "2026-11-01,100,comida,super\n"
            "2026-11-02,-5,ocio,mal\n"
            "2026-12-01,50.25,hogar,luz\n"
        )
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "gastos.csv"
            ruta.write_text(contenido, encoding="utf-8")
            registros, errores = leer_gastos(ruta)

        self.assertEqual(len(registros), 2)
        self.assertEqual(len(errores), 1)

    def test_resumen_total_y_por_mes(self):
        registros = [
            {"fecha": "2026-11-01", "monto": 100.0, "categoria": "comida", "descripcion": ""},
            {"fecha": "2026-11-15", "monto": 0.1, "categoria": "ocio", "descripcion": ""},
            {"fecha": "2026-12-01", "monto": 50.25, "categoria": "hogar", "descripcion": ""},
        ]
        resumen = resumir(registros)
        self.assertEqual(resumen["total"], 150.35)
        self.assertEqual(resumen["por_mes"], {"2026-11": 100.1, "2026-12": 50.25})


if __name__ == "__main__":
    unittest.main()
