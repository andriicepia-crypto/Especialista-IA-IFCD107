# Proyecto Final · Equipo 5 Green

- **Equipo:** 5 Green (Cristina, Miguel, Fran, Andri, Anzhela)
- **Brief elegido:** Salud de cultivos — *«Detección de Hojas Enfermas en Cultivos de Papas»*
- **Base de datos:** `inventario_papas_pv.csv` (huella MD5: `dd7ab1f3`, 2.152 muestras; 80 % entrenamiento / 20 % test estratificado con `SEMILLA = 42`)
- **Carpeta del Sprint 15:** https://github.com/cCoolBoox/IFCD107-alumnado/tree/main/sprints/S15

## Cómo ejecutar el Sprint 15 (paso a paso)
1. Abrir el cuaderno del Sprint 15 en Google Colab (o en entorno local con Python 3.10+ y `scikit-learn 1.6.1`).
2. Asegurarse de tener accesible el fichero `/inventario_papas_pv.csv` (o ajustar `RUTA` en el Paso 4).
3. Ejecutar las celdas de arriba abajo respetando `SEMILLA = 42` y la validación cruzada estratificada de 5 particiones (`StratifiedKFold(n_splits=5)`):
   - **Pasos 1 a 6:** Configuración, sistema de registro (`registro.csv`), partición 80/20, `Baseline` (`AUC = 0.500 ± 0.000`) y `RegresionLogistica` (`AUC = 0.716 ± 0.010`).
   - **Sprint 15 · Paso 2:** Experimentos por integrante del equipo (`Francis`, `Miguel`, `Cristina`, `Andrii` y `Anzhela`).
   - **Sprint 15 · Paso 3:** Comprobación de las 5 preguntas antifugas, simulación de fuga controlada (`LogisticaConFuga` con `quimico_revelador`, `AUC = 0.965 ± 0.005`) y limpieza del registro.
   - **Sprint 15 · Paso 4:** Comparativa sin tocar test, regla de solape, gráfico de barras de error y generación de `justificacion_candidato.md`.
   - **Paso 9:** Evaluación única del candidato ganador (`RandomForest_prof6`) en el conjunto de test (`AUC = 0.8150`) y matriz de confusión.
4. Revisar `justificacion_candidato.md`, `registro.csv` y las 5 hojas individuales (`autoevaluacion_*.md`) en `sprint-15/`.

## Resumen de resultados (Sprint 15)
- **Mejor modelo en CV (5-Fold):** `RandomForest_prof6` (`n_estimators=200`, `min_samples_leaf=5`, `max_depth=6`) con **AUC = 0.8428 ± 0.0141**.
- **Resultado definitivo en Test (20 % reservado):** **AUC = 0.8150** (sin sobreajuste ni fuga de datos).

## Uso de IA en este sprint
- **Qué pedimos a la IA:** estructura del pipeline de validación cruzada, registro automático en `registro.csv`, simulación de variable con fuga y redacción base de `justificacion_candidato.md` y hojas de autoevaluación.
- **Qué comprobamos a mano:** ejecutamos todo el cuaderno de arriba abajo con `SEMILLA = 42`, verificamos que `X_test` e `y_test` no se usaran hasta el Paso 9, comprobamos la réplica exacta entre Francis y Anzhela (`0.832 ± 0.019`) y auditamos los duplicados en `registro.csv`.
- **Qué cambiamos:** corregimos la coherencia entre la elección del candidato (`RandomForest_prof6` frente a `HistGradientBoosting`) y las métricas reales obtenidas en validación cruzada y test.

## Revisión con la rúbrica (Sprint 15)
- **Corrección técnica (Nivel 4):** pipeline con `ColumnTransformer` dentro de cada *fold*, comparación justa bajo `roc_auc` con `SEMILLA = 42`, simulación de fuga y evaluación única sobre test (`AUC = 0.8150`).
- **Reproducibilidad (Nivel 4):** versiones del entorno registradas, huella de datos (`dd7ab1f3`), `registro.csv` completo y réplica verificada al tercer decimal.
- **Análisis y comunicación al cliente (Nivel 4):** selección justificada por rendimiento y estabilidad (`± 0.0141`) en `justificacion_candidato.md` y matriz de confusión clara (`Sana (0)` vs `Enferma (1)`).
- **IA responsable (Nivel 4):** auditoría de las 5 preguntas de fugas de datos, exclusión explícita de variables identificadoras (`archivo`, `subcarpeta`, `clave_hoja`) y declaración transparente del uso de IA.