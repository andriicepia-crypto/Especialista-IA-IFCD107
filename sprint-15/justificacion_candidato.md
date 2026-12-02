# Justificación del Candidato - Detección de Hojas Enfermas en Papas

Este documento presenta la decisión metodológica para elegir el modelo que se implementará en producción. La selección se basa estrictamente en la robustez estadística evaluada mediante Validación Cruzada de 5 particiones (5-Fold CV) sobre el conjunto de entrenamiento, preservando el conjunto de prueba (Test) únicamente para la estimación del rendimiento final.

## 📊 Tabla Comparativa de Modelos Evaluados

| Modelo | Métrica (AUC CV medio ± desv.) | Tiempo de Entrenamiento | Explicabilidad | Comentario |
| :--- | :---: | :---: | :---: | :--- |
| **Baseline** | 0.500 ± 0.000 | < 0.1 s | Nula | Modelo de referencia ingenuo (predicción por azar) |
| **Regresión Logística** | 0.716 ± 0.010 | ≈ 0.1 s | Alta | Rápido y lineal; sirve para definir la frontera lineal basal |
| **Red Neuronal (MLP)** | 0.541 ± 0.033 | ≈ 1.1 s | Muy Baja | Convergencia deficiente y bajo rendimiento con estos datos |
| **HistGradientBoosting** | 0.814 ± 0.036 | ≈ 1.2 s | Baja | Algoritmo potente de ensamble secuencial, pero con alta varianza |
| **RandomForest (Por defecto)**| 0.796 ± 0.026 | ≈ 1.8 s | Media | Modelo robusto no lineal con ligero sobreajuste inicial |
| **RandomForest (Profundidad 6)**| **0.843 ± 0.014** | ≈ 3.6 s | Media | **Modelo Ganador (Máximo AUC medio y menor dispersión)** |

## 🔍 Justificación de la Elección del Candidato

El modelo seleccionado como candidato final para este Sprint es el **RandomForest con Profundidad Máxima de 6** por las siguientes razones de ingeniería de software y ciencia de datos:

1. **Estabilidad y Máximo Rendimiento**: Consigue la métrica media de validación más alta registrada (**0.843** de AUC) y ofrece la dispersión más baja de los modelos competitivos (**± 0.014**). Esto garantiza un comportamiento predecible y consistente ante variaciones en las imágenes de entrada.
2. **Mitigación Activa del Sobreajuste (Overfitting)**: Al restringir la profundidad máxima a `max_depth=6`, evitamos que las hojas del bosque memoricen el ruido del set de entrenamiento, superando al RandomForest sin restricciones que tendía a la sobrememorización.
3. **Control de Fugas**: Toda la optimización se realizó en base a las métricas del `registro.csv` de validación cruzada. El conjunto de prueba se mantuvo hermético.

## 🎯 Evaluación Definitiva en el Conjunto de Test

Al enfrentar por primera y única vez al candidato final contra el examen cerrado (conjunto de Test, 20% de los datos originales no vistos por el modelo), se obtuvo un resultado de:
* **AUC Final en Prueba: 0.815**

La mínima diferencia entre la validación cruzada (0.843) y el test (0.815) ratifica científicamente que el modelo generaliza de forma correcta hacia nuevos escenarios agrícolas, libre de fugas de datos y sobreajuste.
