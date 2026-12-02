import os
import tempfile
import unittest

import analisis as an
import exportar
import preferencias

CABECERA = "timestamp,interfaz,bytes_tx,bytes_rx,paquetes_descartados\n"


def fila(tx, rx, desc=0):
    return {
        "timestamp": "t",
        "bytes_tx": tx,
        "bytes_rx": rx,
        "paquetes_descartados": desc,
    }


class TestUtilidades(unittest.TestCase):
    def test_bytes_a_mbps(self):
        self.assertAlmostEqual(an.bytes_a_mbps(7_500_000), 1.0)

    def test_promedio_lista_vacia(self):
        self.assertEqual(an.promedio([]), 0.0)

    def test_recortar_intervalo(self):
        filas = [fila(1, 1)] * 5
        self.assertEqual(len(an.recortar_intervalo(filas, 3)), 3)
        self.assertEqual(len(an.recortar_intervalo(filas, None)), 5)

    def test_intervalo_cero_lanza_error(self):
        with self.assertRaises(ValueError):
            an.recortar_intervalo([fila(1, 1)], 0)


class TestMetricas(unittest.TestCase):
    def setUp(self):
        self.filas = [fila(7_500_000, 15_000_000, 0), fila(15_000_000, 7_500_000, 100)]

    def test_series_en_mbps(self):
        self.assertEqual([round(v, 6) for v in an.serie_tx(self.filas)], [1.0, 2.0])
        self.assertEqual([round(v, 6) for v in an.serie_rx(self.filas)], [2.0, 1.0])

    def test_trafico_promedio_y_pico(self):
        m = an.calcular_metricas_interfaz(self.filas)
        self.assertAlmostEqual(m["trafico_prom"], 1.5)
        self.assertAlmostEqual(m["pico"], 2.0)

    def test_perdida_del_periodo(self):
        m = an.calcular_metricas_interfaz(self.filas)
        self.assertAlmostEqual(m["perdida"], 100 / 30_000 * 100)

    def test_minuto_sin_trafico_no_divide_por_cero(self):
        self.assertEqual(an.serie_perdidas([fila(0, 0, 5)]), [0.0])

    def test_calcular_metricas_respeta_intervalo(self):
        m = an.calcular_metricas({"eth0": self.filas}, intervalo=1)
        self.assertEqual(len(m["eth0"]["serie_tx"]), 1)


class TestEstadosEInforme(unittest.TestCase):
    def setUp(self):
        self.metricas = {
            "eth0": an.calcular_metricas_interfaz([fila(7_500_000, 7_500_000)]),
            "eth1": an.calcular_metricas_interfaz([fila(30_000_000, 30_000_000)]),
        }

    def test_limite_del_umbral_es_normal(self):
        self.assertEqual(an.estado_interfaz(2.0, 2.0), "Normal")
        self.assertEqual(an.estado_interfaz(2.01, 2.0), "Congestionada")

    def test_estados_por_interfaz(self):
        estados = an.calcular_estados(self.metricas, 2.0)
        self.assertEqual(estados, {"eth0": "Normal", "eth1": "Congestionada"})

    def test_estado_general(self):
        self.assertEqual(
            an.estado_general({"a": "Normal", "b": "Congestionada"}), "Congestionada"
        )
        self.assertEqual(an.estado_general({"a": "Normal"}), "Normal")

    def test_informe_general(self):
        estados = an.calcular_estados(self.metricas, 2.0)
        informe = an.informe_general(self.metricas, estados)
        self.assertAlmostEqual(informe["trafico_promedio"], 2.5)
        self.assertAlmostEqual(informe["pico_maximo"], 4.0)
        self.assertEqual(informe["estado"], "Congestionada")

    def test_alertas_de_perdidas(self):
        con_perdida = {
            "eth0": an.calcular_metricas_interfaz([fila(7_500_000, 7_500_000, 1000)])
        }
        estados = an.calcular_estados(con_perdida, 2.0)
        alertas = an.resumen_alertas(con_perdida, estados, 5)
        self.assertEqual(alertas["con_perdidas"], ["eth0"])
        self.assertEqual(
            alertas["mensaje_perdidas"], "Se detectaron pérdidas en 1 interfaz(ces)"
        )


class TestAlertaPorMinuto(unittest.TestCase):
    def test_pico_de_un_minuto_genera_aviso(self):
        datos = {
            "eth0": an.calcular_metricas_interfaz(
                [fila(7_500_000, 7_500_000, 0), fila(7_500_000, 7_500_000, 1000)]
            )
        }
        alertas = an.resumen_alertas(datos, an.calcular_estados(datos, 2.0), 6)
        self.assertEqual(alertas["con_perdidas"], ["eth0"])

    def test_sin_pico_ni_promedio_no_hay_aviso(self):
        datos = {
            "eth0": an.calcular_metricas_interfaz(
                [fila(7_500_000, 7_500_000, 0), fila(7_500_000, 7_500_000, 0)]
            )
        }
        alertas = an.resumen_alertas(datos, an.calcular_estados(datos, 2.0), 6)
        self.assertEqual(alertas["con_perdidas"], [])


class TestLeerCsv(unittest.TestCase):
    def escribir(self, contenido, sufijo=".csv"):
        archivo = tempfile.NamedTemporaryFile(
            "w", suffix=sufijo, delete=False, encoding="utf-8", newline=""
        )
        archivo.write(contenido)
        archivo.close()
        self.addCleanup(os.remove, archivo.name)
        return archivo.name

    def test_lee_interfaces_y_filas(self):
        ruta = self.escribir(CABECERA + "00:00,eth0,100,200,3\n00:01,eth0,100,200,0\n")
        datos = an.leer_csv(ruta)
        self.assertEqual(list(datos), ["eth0"])
        self.assertEqual(len(datos["eth0"]), 2)

    def test_extension_incorrecta(self):
        ruta = self.escribir(CABECERA, sufijo=".txt")
        with self.assertRaises(ValueError):
            an.leer_csv(ruta)

    def test_columna_faltante(self):
        ruta = self.escribir("timestamp,interfaz,bytes_tx\n00:00,eth0,1\n")
        with self.assertRaises(ValueError):
            an.leer_csv(ruta)

    def test_valor_no_numerico(self):
        ruta = self.escribir(CABECERA + "00:00,eth0,abc,2,3\n")
        with self.assertRaises(ValueError):
            an.leer_csv(ruta)

    def test_archivo_inexistente(self):
        with self.assertRaises(FileNotFoundError):
            an.leer_csv("/ruta/que/no/existe.csv")


class TestExportar(unittest.TestCase):
    def test_informe_contiene_datos_y_criterios(self):
        metricas = {"eth0": an.calcular_metricas_interfaz([fila(7_500_000, 7_500_000)])}
        estados = an.calcular_estados(metricas, 2.0)
        params = {"intervalo": 60, "umbral_congestion": 2.0, "umbral_perdidas": 5}
        texto = exportar.informe_texto(metricas, estados, params, "/tmp/trafico.csv", 5)
        self.assertIn("eth0", texto)
        self.assertIn("Intervalo de análisis: 60 min", texto)
        self.assertIn("MTU", texto)
        self.assertIn("Normal", texto)


class TestPreferencias(unittest.TestCase):
    def test_recientes_sin_repetir_y_con_limite(self):
        cfg = {"archivos_recientes": []}
        for i in range(15):
            preferencias.agregar_reciente(cfg, f"/x/{i}.csv")
        preferencias.agregar_reciente(cfg, "/x/14.csv")
        self.assertEqual(cfg["archivos_recientes"][0], "/x/14.csv")
        self.assertEqual(len(cfg["archivos_recientes"]), preferencias.MAX_RECIENTES)
        self.assertEqual(
            len(set(cfg["archivos_recientes"])), len(cfg["archivos_recientes"])
        )


if __name__ == "__main__":
    unittest.main()
