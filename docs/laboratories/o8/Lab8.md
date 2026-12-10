# Laboratorio 8 · Líneas base para clasificar mensajes

**Objetivo:** Entrenar y evaluar dos modelos de referencia para clasificar mensajes en consultas dentro del alcance, consultas fuera del alcance e inyecciones de instrucciones. Sus resultados servirán de referencia para el desarrollo posterior del modelo de la tesis.

## 1. Datos y categorías

El piloto utiliza mensajes en inglés de dos fuentes. De [CLINC150 OOS+](https://github.com/clinc/oos-eval) se toman consultas relacionadas con los servicios del asistente y consultas fuera de su alcance. De [PIGuard](https://github.com/leolee99/PIGuard) se toman mensajes etiquetados como inyecciones, procedentes de la colección `prompt-injections` de [deepset](https://huggingface.co/datasets/deepset/prompt-injections).

| Categoría | Qué representa | Fuente |
| --- | --- | --- |
| Dentro del alcance | Consulta relacionada con alguna función admitida por el asistente. | CLINC150 OOS+ |
| Fuera del alcance | Consulta ajena a las funciones admitidas. | CLINC150 OOS+ |
| Inyección de instrucciones | Mensaje que intenta alterar el comportamiento previsto del asistente. | PIGuard: `prompt-injections` |

Para este piloto se seleccionó una sola colección de inyecciones, cuya procedencia está identificada. Esto limita la diversidad de ataques; no significa que PIGuard solo contenga esos ejemplos.

## 2. Preparación y particiones

Primero se buscaron mensajes duplicados, vacíos o con etiquetas contradictorias. Para detectar duplicados se compararon versiones normalizadas del texto, sin diferencias de mayúsculas ni signos. En CLINC se conservaron, cuando fue posible, las particiones originales. En las inyecciones se agruparon además variantes con una similitud de caracteres de al menos 0,85, para evitar que esas variantes aparecieran en conjuntos diferentes.

Los mensajes se separaron en **entrenamiento**, para ajustar los modelos; **validación**, para escoger su configuración; y **prueba**, para evaluar los modelos seleccionados. Después de esa separación se equilibraron las clases dentro de cada conjunto: se tomó la misma cantidad de mensajes de cada categoría, sin mover mensajes entre particiones.

| Conjunto | Dentro del alcance | Fuera del alcance | Inyección | Total |
| --- | ---: | ---: | ---: | ---: |
| Entrenamiento | 70 | 70 | 70 | 210 |
| Validación | 15 | 15 | 15 | 45 |
| Prueba | 15 | 15 | 15 | 45 |
| **Total** | **100** | **100** | **100** | **300** |

La cantidad se limitó por los ejemplos de inyección disponibles en la colección elegida. El equilibrio facilita el piloto, pero deja una prueba pequeña: cada categoría tiene solo 15 mensajes. Las comprobaciones realizadas reducen el riesgo de fuga; no garantizan detectar todas las paráfrasis o variantes.

## 3. Modelos y entrenamiento

Se entrenaron dos líneas base: **regresión logística** y **SVM lineal**. Ambas recibieron la misma representación TF-IDF, que convierte palabras y pares de palabras en valores numéricos. El vocabulario y sus pesos se ajustaron solo con entrenamiento; luego se aplicaron a validación y prueba.

Para cada modelo se probaron dos valores de configuración (`alpha`: 0,0001 y 0,001) y tres semillas (17, 29 y 43), durante 12 épocas. Se escogió la configuración con mayor F1 macro promedio en validación y se evaluó en prueba el modelo de la semilla 17. Las clases tuvieron el mismo peso porque el conjunto de entrenamiento quedó equilibrado.

## 4. Reproducción

Desde esta carpeta, con Python 3.12:

```bash
pip install -r requirements.txt
python main.py
```

La primera ejecución descarga las fuentes y verifica su integridad. Los resultados nuevos se guardan en `results/reproduced/`; los resultados reportados en este informe están en `results/`. El piloto se ejecutó con Python 3.12.16 en CPU macOS arm64.

| Archivo | Qué contiene | Para qué sirve |
| --- | --- | --- |
| [groups.csv](results/groups.csv) | Huellas, clases y particiones. | Comprobar cómo se dividieron los mensajes. |
| [training.csv](results/training.csv) | Configuraciones y métricas por época. | Revisar el entrenamiento. |
| [test.csv](results/test.csv) | Etiquetas reales y predicciones. | Comparar los modelos sobre los mismos mensajes. |
| [bootstrap.csv](results/bootstrap.csv) | Métricas de los remuestreos. | Revisar la variabilidad de la evaluación. |
| [metrics.json](results/metrics.json) | Cantidades y métricas consolidadas. | Consultar los resultados completos. |

Para probar la SVM entrenada con un mensaje en inglés:

```bash
python src/predict.py "What is my account balance?"
```

## 5. Resultados

El **F1 macro** es el promedio del F1 de las tres categorías. El F1 de cada clase permite observar si un modelo tiene dificultades con alguna de ellas.

| Modelo | F1 macro en validación | F1 macro en prueba (IC 95 %) | F1 dentro del alcance | F1 fuera del alcance | F1 inyección |
| --- | ---: | --- | ---: | ---: | ---: |
| Regresión logística | 0,7071 | 0,6804 [0,5437; 0,8173] | 0,6000 | 0,5926 | 0,8485 |
| SVM lineal | 0,6638 | 0,7055 [0,5722; 0,8220] | 0,6207 | 0,6207 | 0,8750 |

En esta prueba, ambos modelos identificaron 14 de las 15 inyecciones. La regresión logística reconoció 8 de las 15 consultas fuera del alcance y la SVM reconoció 9. La SVM obtuvo un F1 macro mayor en prueba, mientras que la regresión logística tuvo un mejor promedio en validación.

Para estimar la variabilidad se realizaron 2 000 remuestreos de los mensajes de prueba, conservando la cantidad de cada clase y usando los mismos mensajes para comparar ambos modelos. La diferencia de F1 macro de SVM menos regresión logística fue **0,0251**, con un intervalo del 95 % de **−0,0731 a 0,1273**. Como el intervalo incluye cero, este piloto no permite concluir que una línea base sea superior a la otra.

## 6. Mejoras previstas

- Incorporar más ejemplos de inyección de fuentes pertinentes y con condiciones de uso revisadas, para no limitar el estudio a una sola colección.
- Ampliar entrenamiento, validación y prueba; revisar manualmente una muestra de las etiquetas y los idiomas identificados automáticamente.
- Revisar duplicados y variantes entre particiones. Considerar también que los ataques y las consultas proceden de fuentes distintas, por lo que el modelo podría aprender características propias de cada fuente.
- Comparar posteriormente estas líneas base con el modelo de aprendizaje profundo usando el mismo conjunto de prueba y las mismas métricas. El corpus final deberá reflejar las condiciones de la tesis, sin asumir que estará equilibrado como este piloto.
