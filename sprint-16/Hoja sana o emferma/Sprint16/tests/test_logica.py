import os
import sys

# Añadimos la carpeta demostrador al path para importar logica.py
RUTA_DEMO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "demostrador"))
sys.path.insert(0, RUTA_DEMO)

import logica

HOJA_VALIDA = {"ancho": 256, "alto": 256, "brillo": 115.0, "contraste": 40.0, "verdor": 8.0}


def test_hoja_valida_devuelve_probabilidad():
    modelo, meta = logica.cargar_modelo()
    r = logica.predecir_hoja(HOJA_VALIDA, modelo, meta)
    assert r["errores"] == []
    assert 0.0 <= r["probabilidad"] <= 1.0
    assert "fiabilidad" in r and "aviso" in r


def test_entrada_invalida_no_rompe():
    modelo, meta = logica.cargar_modelo()
    r = logica.predecir_hoja({**HOJA_VALIDA, "brillo": -25.0}, modelo, meta)
    assert len(r["errores"]) > 0
    assert "probabilidad" not in r


def test_falta_un_campo():
    _, meta = logica.cargar_modelo()
    incompleta = {k: v for k, v in HOJA_VALIDA.items() if k != "verdor"}
    errores = logica.validar_hoja(incompleta, meta)
    assert any("verdor" in e for e in errores)


def test_sentido_comun_enferma_vs_sana():
    modelo, meta = logica.cargar_modelo()
    hoja_enferma = {**HOJA_VALIDA, "brillo": 100.0, "contraste": 46.0, "verdor": -12.0}
    hoja_sana = {**HOJA_VALIDA, "brillo": 132.0, "contraste": 36.0, "verdor": 34.0}
    p_enf = logica.predecir_hoja(hoja_enferma, modelo, meta)["probabilidad"]
    p_san = logica.predecir_hoja(hoja_sana, modelo, meta)["probabilidad"]
    assert p_enf > p_san