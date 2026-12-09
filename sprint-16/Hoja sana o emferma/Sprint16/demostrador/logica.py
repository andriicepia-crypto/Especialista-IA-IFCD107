"""Lógica del demostrador de hojas de patata: cargar el modelo, validar entrada, detectar baja fiabilidad y predecir."""
import json
import os

import joblib
import pandas as pd

CARPETA = os.path.dirname(os.path.abspath(__file__))


def cargar_modelo(carpeta=None):
    """Devuelve (modelo, metadatos). Lanza FileNotFoundError claro si faltan los archivos."""
    carpeta = carpeta or os.path.join(CARPETA, "modelo")
    ruta_modelo = os.path.join(carpeta, "modelo_patatas.joblib")
    ruta_meta = os.path.join(carpeta, "metadatos.json")
    if not (os.path.exists(ruta_modelo) and os.path.exists(ruta_meta)):
        raise FileNotFoundError("Falta el modelo. Ejecuta primero el notebook S16_01 para crear la carpeta 'modelo/'.")
    with open(ruta_meta, encoding="utf8") as f:
        return joblib.load(ruta_modelo), json.load(f)


def validar_hoja(hoja, meta):
    """Devuelve una lista de errores en español (lista vacía = entrada válida)."""
    errores = []
    for campo, regla in meta["campos"].items():
        if campo not in hoja or hoja[campo] in (None, ""):
            errores.append(f"Falta el campo '{campo}'.")
            continue
        valor = hoja[campo]
        try:
            numero = float(valor)
        except (TypeError, ValueError):
            errores.append(f"'{campo}' debe ser un número (has escrito '{valor}').")
            continue
        if not regla["min"] <= numero <= regla["max"]:
            errores.append(f"'{campo}' debe estar entre {regla['min']} y {regla['max']} (has escrito {valor}).")
    return errores


def evaluar_fiabilidad(hoja, probabilidad):
    """Regla de cuándo NO fiarse del modelo (zona dudosa o mala calidad de imagen)."""
    motivos = []
    if 0.35 <= probabilidad <= 0.65:
        motivos.append("probabilidad en zona dudosa (entre 35 % y 65 %)")
    if float(hoja["contraste"]) < 15.0:
        motivos.append("contraste muy bajo (< 15), posible foto borrosa o con niebla")
    if float(hoja["brillo"]) < 45.0 or float(hoja["brillo"]) > 215.0:
        motivos.append("iluminación extrema (brillo fuera de [45, 215])")
    if motivos:
        return "NO FIABLE (revisión humana recomendada): " + "; ".join(motivos)
    return "FIABLE"


def nivel_alerta(probabilidad):
    """Traduce la probabilidad de enfermedad a una etiqueta comprensible."""
    if probabilidad < 0.35:
        return "sana (riesgo bajo)"
    if probabilidad <= 0.65:
        return "dudosa (revisar hoja)"
    return "enferma (alerta alta)"


def predecir_hoja(hoja, modelo, meta):
    """Valida y predice. Devuelve un diccionario; si hay errores, solo {'errores': [...]}."""
    errores = validar_hoja(hoja, meta)
    if errores:
        return {"errores": errores}
    fila = pd.DataFrame([hoja])[list(meta["campos"])]
    probabilidad = float(modelo.predict_proba(fila)[0, 1])
    fiabilidad = evaluar_fiabilidad(hoja, probabilidad)
    return {
        "errores": [],
        "probabilidad": round(probabilidad, 3),
        "nivel": nivel_alerta(probabilidad),
        "fiabilidad": fiabilidad,
        "tasa_base": meta["tasa_enfermas_base"],
        "aviso": (f"Estimación orientativa (AUC test: {meta['auc_test']}, F1_macro: {meta['f1_macro_test']}). "
                  f"Estado de confianza: {fiabilidad}. "
                  + meta["limitaciones"]),
    }
