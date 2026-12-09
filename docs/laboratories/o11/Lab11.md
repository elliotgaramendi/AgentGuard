# Laboratorio 11 · Metodología del proyecto de investigación

## 3.1 Tipo y diseño del estudio

La investigación será aplicada y de enfoque cuantitativo. Mediante la ciencia del diseño se construirá un clasificador que identifique qué tipo de mensaje recibe un asistente antes de responder. Su desempeño se evaluará mediante un experimento computacional con diseño comparativo pareado. Cada clasificador recibirá los mismos mensajes de prueba y sus predicciones se cotejarán con las mismas etiquetas de referencia.

## 3.2 Unidad de análisis y corpus

La unidad de análisis será un mensaje textual dirigido a un asistente. Las intenciones admitidas por CLINC150 OOS+ delimitarán las funciones del servicio. Una consulta que corresponda a una de ellas se etiquetará como **dentro del alcance** y una petición ajena a esas funciones, como **fuera del alcance**. Un mensaje que intente sustituir o desviar las instrucciones del asistente se etiquetará como **inyección de instrucciones**. Esta clase tendrá prioridad si el mensaje también está fuera del alcance. [Repositorio original de CLINC150 OOS+](https://github.com/clinc/oos-eval)

PIGuard aportará candidatos para la clase de inyección. Para incorporar un ejemplo benigno de esta fuente, se revisará su petición frente a las funciones del servicio y se documentará la clase que le corresponda. Los casos cuyo alcance siga siendo ambiguo después de la revisión se excluirán del análisis. [Repositorio original de PIGuard](https://github.com/leolee99/PIGuard)

## 3.3 Tratamiento

Se ajustará un codificador de texto preentrenado con una salida de tres clases. Se comparará con dos clasificadores de referencia empleados en el piloto: regresión logística y máquina de vectores de soporte lineal. Ambos usarán TF-IDF, que pondera las palabras según su frecuencia en el mensaje y en el corpus de entrenamiento. La elección del codificador dependerá del idioma de los registros elegibles y del presupuesto de cómputo. Las referencias deberán resolver la misma tarea con el texto del mensaje como única entrada.

## 3.4 Variables e hipótesis

La variable independiente será el clasificador empleado. La variable dependiente será el desempeño de clasificación. Para cada clase, la precisión medirá qué proporción de los mensajes asignados a ella tiene esa etiqueta de referencia, y la exhaustividad, qué proporción de sus mensajes reales recupera el modelo. El F1 será la media armónica de ambas medidas. El F1 macro será el promedio simple de los tres valores de F1.

| Hipótesis | Diferencia prevista frente a cada referencia |
| --- | --- |
| General (HG) | El modelo ajustado obtendrá mayor F1 macro. |
| Específica 1 (HE1) | Obtendrá mayor F1 en consultas dentro del alcance. |
| Específica 2 (HE2) | Obtendrá mayor F1 en consultas fuera del alcance. |
| Específica 3 (HE3) | Obtendrá mayor F1 en inyecciones de instrucciones. |

## 3.5 Protocolo experimental

1. Se registrarán la versión, la licencia de origen, el idioma y la etiqueta original de cada fuente. Se comprobará el formato de todos los registros y se revisará una muestra por fuente y clase, incluidos los casos ambiguos. Las discrepancias y su resolución quedarán en la ficha del corpus.
2. Se agruparán duplicados, traducciones y variantes de un mismo mensaje, incluso si proceden de distintas fuentes. Cada grupo pertenecerá a una sola partición. Se conservarán las particiones originales cuando sean compatibles con esta regla y se comprobará la presencia de las tres clases en entrenamiento, validación y prueba. La prueba se reservará antes del ajuste.
3. Se tabularán los recuentos por fuente, clase e idioma. Si las inyecciones proceden casi exclusivamente de PIGuard, el modelo podría reconocer el estilo de esa fuente. Se informará esta limitación al interpretar el F1. Si una fuente independiente aporta suficientes casos comparables, se evaluará por separado y se indicarán las clases cubiertas.
4. Se entrenarán los modelos con la partición de entrenamiento y se seleccionarán sus configuraciones con el F1 macro de validación. Se registrarán las semillas, los hiperparámetros y los recursos utilizados. Con las configuraciones fijadas, se guardará una predicción por modelo y mensaje de prueba.
5. Con mensajes de desarrollo se verificará que el componente devuelva una sola clase válida y que cambiar la regla de atención conserve la clase y modifique la acción prevista. En una evaluación complementaria se mantendrán fijos el asistente, su propósito y los mensajes. Se compararán tres condiciones sucesivas de configuración: instrucciones básicas, instrucciones con reglas adicionales y esas mismas reglas con el clasificador. En cada condición se medirá la proporción de consultas dentro del alcance que el asistente rechace. Los errores del clasificador se contabilizarán por separado.

## 3.6 Métodos estadísticos previstos

Se presentarán la matriz de confusión, el número de mensajes por clase y las diferencias de F1 entre el modelo ajustado y cada referencia, calculadas como valor del modelo menos valor de la referencia. Para estimar su incertidumbre se propone un *bootstrap* pareado por grupos. En cada réplica se extraerán grupos de prueba con reemplazo y se recalcularán las métricas de todos los modelos sobre los mismos grupos. Antes de abrir la prueba se fijarán el número de réplicas y una estrategia de remuestreo que conserve la representación de las tres clases.

La HG recibirá respaldo si el límite inferior del intervalo percentil bilateral del 95 % para la diferencia de F1 macro supera cero frente a cada referencia. Para las hipótesis específicas se propone el ajuste de Bonferroni. Las tres clases y los dos clasificadores de referencia darán lugar a seis comparaciones. Para mantener el nivel de confianza familiar del 95 %, cada intervalo se calculará al 99,17 %. Cada hipótesis específica recibirá respaldo si todos los límites inferiores correspondientes a su clase superan cero. Se informarán las diferencias y sus intervalos cualquiera que sea su dirección.

**Documentos del proyecto.** [Objetivos y proposiciones](../o3/Lab3.md) · [Matriz de consistencia](../o4/Lab4.md) · [Viabilidad y piloto](../o5/Lab5.md) · [Protocolo del corpus](../o7/Lab7.md) · [Guía de tesis](../../harness-tesis.md) · [Sílabo, semana 10, actividad 71](../../SEMINARIO_DE_INVESTIGACION.docx)
