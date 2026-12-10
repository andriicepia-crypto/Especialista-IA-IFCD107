# Sprint 16 · Evaluación Final, Mitigación y Demostrador Funcional
**Equipo 5 Green** · Proyecto: *Detección de Hojas Enfermas en Cultivos de Patata*

Este directorio contiene el cierre, evaluación final, pruebas automáticas y demostrador interactivo (web y API) del modelo de clasificación binaria (`hoja_sana` vs. `hoja_enferma`) desarrollado a lo largo del proyecto sobre el conjunto de datos **PlantVillage-Dataset** (`inventario_papas_pv.csv`, `SEMILLA = 42`).

---

## 1. Evolución del Proyecto y Relación con Sprints Anteriores

El demostrador de este sprint empaqueta y mejora los artefactos construidos en las etapas previas del equipo:
* **Ingesta y Preparación de Datos (Sprints anteriores):** Extracción de métricas visuales tabulares (`ancho`, `alto`, `brillo`, `contraste`, `verdor`) a partir de 2.152 imágenes (~538 hojas de patata), identificando un fuerte desbalanceo natural hacia la clase enferma (~93 % de los registros).
* **Modelado y Selección de Candidato (Sprint 15):** Entrenamiento y comparación de modelos tabulares, seleccionando `RandomForest_prof6` (`modelo_candidato.joblib`) como mejor equilibrio entre capacidad discriminativa y generalización.
* **Evaluación Final y Mitigación (Sprint 16):** Aplicación de ajustes de umbral y reglas de abstención/confianza (`NO FIABLE` ante bajo contraste `< 15`, iluminación extrema o zonas de probabilidad dudosa) para reducir riesgos operativos y derivar casos inciertos a revisión humana.

---

## 2. Estructura de Carpetas del Sprint 16

Para que la aplicación local y las pruebas automáticas funcionen sin errores de rutas, el directorio del Sprint 16 mantiene la siguiente organización:

```text
Sprint16/
├── README.md                                  # Documentación principal del sprint
├── Hoja sana o emferma                        # Carpeta con los archivos para app
│   ├── README.md                              # Documentación principal de la app
│   ├── 04_evaluacion_final_patatas.ipynb      # Notebook de evaluación final, mitigación y métricas
│   ├── S16_01_demostrador_patatas.ipynb       # Notebook de construcción y verificación del demostrador
│   ├── inventario_papas_pv.csv                # Dataset tabular de referencia (PlantVillage)
│   ├── modelo_candidato.joblib                # Modelo base heredado del Sprint 15
│   ├── demostrador/                           # Aplicación local (Streamlit + FastAPI)
│       ├── app.py                             # Interfaz web interactiva (entrada manual y subida de foto)
│       ├── api.py                             # Endpoint REST para inferencia programática
│       ├── logica.py                          # Validación de rangos, inferencia y reglas de fiabilidad
│       ├── requirements.txt                   # Dependencias necesarias para ejecutar el demostrador
│       └── modelo/                            # Artefactos finales exportados desde evaluación
│           ├── modelo_patatas.joblib          # Modelo final mitigado listo para producción local
│           └── metadatos.json                 # Esquema de campos, umbrales, tasa base y reglas de aviso
│   ├── tests/                                 # Batería de pruebas automáticas
│       └── test_logica.py                     # Tests unitarios con pytest (casos válidos, límites y errores)
│   └── docs/                                  # Evidencias gráficas, autoevaluaciones y documentación
        └── figuras/
            └── analisis_errores_s16.png       # Gráfica comparativa antes/después de la mitigación

├── autoevaluacion_andrii.md
├── autoevaluacion_anzhela.md
├── autoevaluacion_cristina.md
├── autoevaluacion_fran.md
├── autoevaluacion_miguel.md
```

---

## 3. Guía Rápida para Arrancar la App en Local

Cualquier miembro del equipo puede ejecutar el demostrador en su ordenador siguiendo estos pasos desde la terminal:

### Paso 1: Situarse en la carpeta del demostrador
```bash
cd ruta/a/Sprint16/demostrador
```

### Paso 2: Crear y activar un entorno virtual (recomendado)
* **En Windows (CMD / PowerShell):**
  ```cmd
  python -m venv .venv
  .venv\Scripts\activate
  ```
* **En macOS / Linux:**
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

### Paso 3: Instalar dependencias
Instala las librerías requeridas (incluyendo `pillow` y `numpy` para el cálculo automático de métricas al subir fotografías `.jpg`/`.png`):
```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt pillow numpy
```

### Paso 4: Ejecutar las pruebas automáticas (opcional)
Desde la raíz `Sprint16/`, verifica que toda la lógica de validación y predicción pasa los tests:
```bash
cd ..
python -m pytest -q
cd demostrador
```

### Paso 5: Lanzar la aplicación web con Streamlit
```bash
python -m streamlit run app.py
```
*(Si es la primera vez que ejecutas Streamlit y solicita un correo electrónico en consola, pulsa simplemente `Enter` para dejarlo en blanco).*

Abre en tu navegador la dirección local indicada (habitualmente **`http://localhost:8501`**).

---

## 4. Funcionalidades del Demostrador y Limitaciones Conocidas

* **Doble modo de entrada:** Permite introducir manualmente las 5 variables numéricas o subir una fotografía (`.jpg`, `.jpeg`, `.png`) para calcular automáticamente `ancho`, `alto`, `brillo`, `contraste` e índice de verdor (`G - R`).
* **Sistema de alerta y fiabilidad:** Evalúa si los valores están dentro de rango y comprueba condiciones de calidad de imagen (`contraste < 15`, luz extrema o probabilidad dudosa), etiquetando el resultado como **`NO FIABLE`** cuando se recomienda revisión humana.
* **Limitación de dominio y desbalanceo:** El modelo es una herramienta **orientativa** válida únicamente para hojas de patata bajo las condiciones de *PlantVillage-Dataset*. Debido al fuerte desbalanceo hacia la clase enferma (~93 %) y al uso de 5 métricas globales agregadas (sin análisis espacial de manchas ni segmentación de fondo), fotografías externas con fondos distintos o iluminación no controlada pueden generar falsas alertas de enfermedad.
