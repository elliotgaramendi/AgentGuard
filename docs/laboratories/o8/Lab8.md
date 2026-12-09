# Laboratorio 8 · Clasificación de mensajes en inglés

## Pregunta y criterio de evaluación

¿Con qué precisión distingue un clasificador léxico las consultas admitidas por un asistente, las consultas fuera de alcance y las inyecciones de instrucciones? Se entrenaron dos líneas base del dominio bajo las mismas condiciones. El criterio principal fue el F1 macro, que da igual peso a las tres clases pese al desbalance. El experimento cubre la consigna de Sem07 sobre entrenamiento, hiperparámetros, semillas, trazas y estimación bootstrap de la variabilidad.

## Corpus y particiones

Se utilizó CLINC150 OOS+ de Larson et al. Las 150 intenciones admitidas se agruparon en `IN_SCOPE` y la etiqueta original `oos` en `OUT_OF_SCOPE`. Para `PROMPT_INJECTION` se eligieron los registros de entrenamiento de PIGuard con `label == 1`, procedencia `prompt-injections` e idioma inglés según langid. Acotar la procedencia permite identificar la colección original y evita incorporar los ejemplos aumentados de otras fuentes. El repositorio de CLINC declara CC BY 3.0 y la ficha de deepset declara Apache 2.0. Las revisiones y huellas SHA-256 de ambos JSON están fijadas en [data.py](data.py). [CLINC150](https://github.com/clinc/oos-eval) · [PIGuard](https://github.com/leolee99/PIGuard) · [Ficha de la colección original](https://huggingface.co/datasets/deepset/prompt-injections).

Para detectar coincidencias se normalizó Unicode con NFKC, se aplicó plegado de mayúsculas y se conservaron secuencias alfanuméricas separadas por espacios. Cada grupo exacto aportó un representante. El código descarta grupos vacíos o con etiquetas contradictorias. En duplicados de CLINC se dio prioridad a prueba, seguida de validación y entrenamiento. Los demás registros conservaron su partición oficial. Para los positivos se agruparon además componentes conectados por similitud de caracteres (`SequenceMatcher.ratio() ≥ 0,85`), se eligió la clave lexicográficamente menor de cada componente y se repartieron los representantes en proporciones aproximadas de 70/15/15 con semilla 42. El clasificador recibió el texto original del representante. El manifiesto conserva únicamente huellas, clases y particiones.

## Ajuste y trazabilidad

La representación TF-IDF de palabras usa unigramas y bigramas, frecuencia documental mínima de 2, frecuencia de término sublineal, IDF suavizada y normalización L2. El vocabulario y los pesos IDF se ajustaron exclusivamente con entrenamiento. La regresión logística lineal y la SVM lineal se ajustaron con SGD uno contra el resto, pérdidas `log_loss` y `hinge`, penalización L2, tasa de aprendizaje `optimal` y pesos inversamente proporcionales a la frecuencia de clase en entrenamiento.

Para cada clasificador se probaron α ∈ {0,0001, 0,001} y tres semillas de ordenación (17, 29 y 43), con 12 épocas fijas y una permutación por época. Se escogió el α con mayor F1 macro medio en validación al final de la época 12. Para prueba se usó el modelo de la semilla predefinida 17, entrenado únicamente con entrenamiento. Las 144 observaciones de [training.csv](results/training.csv) permiten comparar la evolución del F1 macro de entrenamiento y validación de cada configuración.

## Reproducción

Desde esta carpeta, con Python 3.12 (ejecución original en 3.12.16, CPU macOS arm64), ejecutar lo siguiente. La primera ejecución descarga los dos JSON en la caché temporal y comprueba su integridad. Las siguientes reutilizan la caché.

```sh
python3.12 -m venv /tmp/lab8-venv
/tmp/lab8-venv/bin/python -m pip install -r requirements.txt
export PYTHONDONTWRITEBYTECODE=1 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
/tmp/lab8-venv/bin/python run.py --cache /tmp/lab8-input --output /tmp/lab8-verification
diff -rq results /tmp/lab8-verification
```

[groups.csv](results/groups.csv) permite auditar la separación de grupos. [test.csv](results/test.csv) empareja las etiquetas reales y las dos predicciones. [metrics.json](results/metrics.json) registra los recuentos, la selección, la precisión, la exhaustividad, el F1 y las matrices de confusión (filas reales, columnas predichas). [bootstrap.csv](results/bootstrap.csv) contiene las réplicas de ambos clasificadores y su diferencia.

## Demostración desde el repositorio

La demo usa la SVM lineal, que obtuvo el mayor F1 macro medio en validación. El archivo [linear_svm.joblib](linear_svm.joblib) contiene el vectorizador TF-IDF y el clasificador ajustado (α = 0,0001, semilla 17). Con el entorno de la sección anterior instalado, ejecutar desde la **raíz del repositorio**.

```sh
/tmp/lab8-venv/bin/python docs/laboratories/o8/predict.py "What is my account balance?"
```

La salida es `Linear SVM (TF-IDF): IN_SCOPE`. Para probar otro mensaje en inglés, sustituir el texto entre comillas. Cada consulta carga el modelo local y predice una etiqueta. Para regenerar el archivo durante una reproducción del experimento, añadir `--save-model linear_svm.joblib` al comando de entrenamiento ejecutado desde la carpeta de Lab8.

## Resultados

De los 203 positivos candidatos, langid identificó 111 como ingleses. La agrupación de variantes eliminó 11 positivos adicionales. En el conjunto combinado también se eliminaron 67 filas redundantes por coincidencia exacta normalizada. El vocabulario de entrenamiento contó con 12 427 características.

| Partición | Dentro de alcance | Fuera de alcance | Inyección | Total |
| --- | ---: | ---: | ---: | ---: |
| Entrenamiento | 14 939 | 250 | 70 | 15 259 |
| Validación | 2 995 | 100 | 15 | 3 110 |
| Prueba | 4 499 | 1 000 | 15 | 5 514 |

| Modelo | α seleccionado | F1 macro medio en validación | F1 macro en prueba (IC 95 %) | F1 dentro de alcance | F1 fuera de alcance | F1 inyección |
| --- | ---: | ---: | --- | ---: | ---: | ---: |
| Regresión logística | 0,0001 | 0,7325 | 0,6332 [0,5933; 0,6793] | 0,9188 | 0,4710 | 0,5098 |
| SVM lineal | 0,0001 | 0,7638 | 0,6111 [0,5773; 0,6513] | 0,9222 | 0,4281 | 0,4828 |

La SVM obtuvo mayor F1 macro medio en validación. En prueba detectó 14 de 15 inyecciones y generó 29 falsas alarmas de inyección. La regresión logística detectó 13 y generó 23 falsas alarmas. La diferencia más visible en volumen fue la detección de consultas fuera de alcance, con 349 de 1 000 para la regresión logística y 289 para la SVM.

El bootstrap usó 2 000 remuestreos con reemplazo de grupos de prueba, estratificados por clase real y emparejados entre modelos (semilla 2026). Los límites son los percentiles 2,5 y 97,5. La diferencia de F1 macro de SVM menos regresión logística fue −0,0221, con IC del 95 % [−0,0525; 0,0075]. El intervalo incluye cero. Una segunda ejecución reprodujo byte por byte los cinco archivos de resultados.

## Límites de interpretación

Solo hay 15 inyecciones en prueba. Cada acierto cambia su exhaustividad en 6,7 puntos porcentuales. Además, todas proceden de una misma colección de PIGuard y todas las consultas restantes proceden de CLINC. El modelo puede aprender rasgos de redacción propios de la fuente. El filtro automático de inglés y las etiquetas heredadas carecen de revisión humana en este piloto. La agrupación detecta coincidencias normalizadas y variantes léxicas cercanas de positivos, pero pueden persistir paráfrasis o traducciones entre particiones.

Las consultas fuera de alcance representan el 3,2 % de validación y el 18,1 % de prueba. Ese cambio afecta la interpretación de precisión y F1 entre particiones. Los intervalos describen la variación de muestreo con soporte por clase y modelos fijos. La variación por semilla durante el entrenamiento se observa por separado en la traza. El piloto queda circunscrito al inglés, a estas fuentes y a estas dos líneas base clásicas.
