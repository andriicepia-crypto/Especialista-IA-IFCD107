# Proyecto Final · Equipo 5 Green (IFCD107)

- **Equipo:** 5 Green — Cristina, Miguel, Fran (Francis), Andri (Andrii) y Anzhela
- **Brief 2:** Salud de cultivos — *«Detección de Hojas Enfermas en Cultivos de Patata y Cuándo No Fiarnos del Modelo»*
- **Datos:** `inventario_papas_pv.csv` (2.152 muestras de 536–538 hojas de `PlantVillage-Dataset`: `Potato___healthy`, `Potato___Early_blight`, `Potato___Late_blight`; respaldo sintético con `SEMILLA = 42` si no está el CSV local).
- **Carpeta del Sprint 16:** `sprint-16/`

## Cómo ejecutar el Sprint 16 paso a paso

1. **Evaluación final y mitigaciones (`sprint-16/04_evaluacion_final_patatas.ipynb`):**
   - Abrir en Google Colab y pulsar *Entorno de ejecución → Reiniciar y ejecutar todo*.
   - Evalúa una sola vez el candidato del Sprint 15 (`RandomForest_prof6`), calcula su intervalo de confianza al 95 %, analiza fallos por iluminación, aplica 3 mitigaciones mediante validación cruzada agrupada por hoja (`StratifiedGroupKFold`) y guarda el modelo mitigado en `demostrador/modelo/`.
2. **Demostrador ejecutable (`sprint-16/S16_01_demostrador_patatas.ipynb`):**
   - Ejecutar de arriba abajo en Colab para generar `demostrador/logica.py`, `demostrador/app.py`, `demostrador/api.py` y `demostrador/requirements.txt`.
   - **Opción A (Streamlit en local):**
     ```bash
     cd sprint-16/demostrador
     pip install -r requirements.txt
     streamlit run app.py
     ```
   - **Opción B (Plan B en Colab):** usar el formulario interactivo con `ipywidgets` en la celda A10 del cuaderno.
3. **Pruebas automáticas:**
   ```bash
   cd sprint-16
   pytest -q