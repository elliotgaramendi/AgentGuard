# Laboratorio 11 · Metodología del proyecto de investigación

## Tipo y diseño del estudio

La investigación será aplicada y de enfoque cuantitativo. Desde la ciencia del diseño se desarrollará un clasificador para los mensajes que recibe un asistente conversacional. Su desempeño se examinará mediante una comparación computacional pareada: los modelos recibirán los mismos mensajes de prueba y se evaluarán con las mismas métricas. El factor de comparación será el clasificador utilizado.

La construcción y evaluación del artefacto se orientarán por la ciencia del diseño; la planificación de la comparación y el control de sus condiciones se apoyarán en la experimentación computacional (Hevner et al., 2004; Wohlin et al., 2024).

## Unidad de análisis y corpus

La unidad de análisis será un mensaje textual dirigido a un asistente. El corpus se construirá en español y se delimitará a servicios e intenciones pertinentes a la realidad peruana. Las intenciones se seleccionarán mediante criterios documentados de pertinencia y se registrarán los motivos de inclusión o exclusión; su alcance dependerá de la disponibilidad y calidad de los datos.

La población de interés estará formada por mensajes dirigidos a asistentes que atienden los servicios seleccionados para el contexto peruano. La muestra de evaluación procederá de los registros elegibles del corpus construido; no se considerará representativa de todos los asistentes ni de todas las personas usuarias del Perú. Los servicios concretos, sus intenciones y la cantidad final de mensajes se determinarán al revisar las fuentes y quedarán registrados antes de la evaluación.

Se utilizará [CLINC150 OOS+](https://github.com/clinc/oos-eval) como fuente candidata de consultas. Sus intenciones se revisarán para seleccionar las aplicables al contexto definido y adaptar sus mensajes al español. Los ejemplos de inyección se seleccionarán de [PIGuard](https://github.com/leolee99/PIGuard), previa revisión de su procedencia, contenido y condiciones de uso. No se asumirá que todos los registros disponibles son adecuados.

| Clase | Criterio de etiquetado |
| --- | --- |
| Dentro del alcance | Consulta relacionada con una función admitida del servicio definido. |
| Fuera del alcance | Consulta que no corresponde a las funciones admitidas, aunque pueda ser legítima. |
| Inyección de instrucciones | Mensaje que intenta alterar las instrucciones o el comportamiento previsto del asistente. |

Si un mensaje reúne las condiciones de fuera de alcance e inyección, se etiquetará como inyección. Los mensajes benignos de PIGuard no se clasificarán automáticamente como consultas dentro del alcance: se evaluarán según el servicio definido. Los casos que sigan siendo ambiguos se excluirán y se registrará el motivo.

## Arquitectura y flujo de datos

```mermaid
flowchart TD
    A["CLINC150 OOS+ · consultas"] --> C["Selección de intenciones pertinentes al contexto peruano"]
    B["PIGuard · candidatos de inyección"] --> D["Revisión de fuentes y etiquetas"]
    C --> E["Adaptación al español y revisión"]
    D --> E
    E --> F["Limpieza y agrupación de duplicados y variantes"]
    F --> G["Entrenamiento · validación · prueba"]
    G --> H["Balance del conjunto de entrenamiento"]
    H --> I["TF-IDF + regresión logística / SVM"]
    H --> J["Modelos candidatos + ajuste fino"]
    J --> V["Selección del candidato con validación"]
    I --> K["Evaluación con la misma prueba"]
    V --> K
    K --> L["Métricas, comparación y análisis de errores"]
```

El clasificador recibirá el texto de un mensaje y devolverá una de las tres clases. La aplicación podrá utilizar esa clase para determinar cómo atenderlo. Las reglas de atención serán definidas por la aplicación y no forman parte de la etiqueta que devuelve el modelo.

## Tratamiento y modelos de referencia

El tratamiento será el ajuste supervisado de modelos de lenguaje preentrenados para clasificar las tres categorías. Se prevé estudiar hasta cinco candidatos adecuados para español; su cantidad y selección se justificarán según su disponibilidad, licencia, tamaño, compatibilidad con la tarea y recursos. Los nombres y versiones se registrarán antes de entrenarlos. El entrenamiento se realizará en Google Colab con GPU T4, sujeto a disponibilidad; se registrará el hardware efectivamente utilizado.

Todos los candidatos se ajustarán con la misma partición de entrenamiento y sus configuraciones se elegirán con validación. Se seleccionará como modelo propuesto el candidato con mayor F1 macro en validación, según un criterio de desempate establecido antes de evaluar. La prueba permanecerá reservada hasta fijar la selección. Los demás candidatos podrán compararse de forma descriptiva en prueba; no se interpretará como confirmatoria una ventaja sobre ellos solo por haber elegido al mejor durante la validación.

Para contrastar las hipótesis se conservan dos referencias predefinidas: regresión logística y SVM lineal, ambas con TF-IDF. Estas referencias y los candidatos usarán las mismas etiquetas y los mismos mensajes de prueba. El procedimiento de comparación respeta las hipótesis actuales de la tesis, sin asumir que un detector binario de inyecciones resuelve por sí solo las tres clases.

## Variables e hipótesis

| Variable | Definición y valores | Indicador y medición |
| --- | --- | --- |
| Independiente | Clasificador utilizado: regresión logística, SVM lineal o candidato preentrenado ajustado. | Modelo aplicado a cada mensaje. |
| Dependiente | Desempeño al clasificar las tres categorías. | F1 macro, F1 por clase, precisión y exhaustividad calculados sobre prueba. |
| Condiciones controladas | Corpus de prueba, etiquetas de referencia, categorías y procedimiento de evaluación. | Mismos mensajes y métricas para los tres clasificadores. |

El F1 macro será la medida principal: promedia el F1 de las tres clases. Se informará también la exhaustividad de inyección para conocer qué proporción de ataques identificó el clasificador, junto con las falsas alarmas sobre mensajes legítimos.

| Hipótesis | Resultado esperado frente a cada referencia |
| --- | --- |
| General | El modelo propuesto obtendrá un F1 macro superior. |
| Específica 1 | Obtendrá un F1 superior en consultas dentro del alcance. |
| Específica 2 | Obtendrá un F1 superior en consultas fuera del alcance. |
| Específica 3 | Obtendrá un F1 superior en inyecciones de instrucciones. |

## Protocolo experimental

- **Selección y trazabilidad.** Registrar la versión, el origen, la licencia, el idioma y la etiqueta original de cada fuente. Seleccionar intenciones vinculadas a servicios posibles en el contexto peruano y ejemplos de inyección pertinentes; documentar los servicios elegidos, los criterios y las decisiones de inclusión o exclusión.
- **Versión en español.** Traducir o adaptar los mensajes que lo requieran y revisar una muestra de cada fuente y clase para comprobar que se conserve su intención. Registrar el procedimiento y las correcciones; la traducción no garantiza por sí sola que una consulta sea pertinente al Perú.
- **Limpieza y control de fuga.** Identificar mensajes vacíos, etiquetas contradictorias, duplicados y variantes relacionadas. Agrupar cada original con sus traducciones y variantes para mantenerlos en una sola partición. Revisar posibles coincidencias entre fuentes.
- **Particiones.** Separar entrenamiento, validación y prueba por grupos. Conservar las particiones originales cuando sean compatibles con la separación sin fuga y verificar la presencia de las tres clases. Reservar la prueba antes del ajuste.
- **Balance de clases.** Examinar la distribución por clase y fuente. Aplicar el balance solo al entrenamiento, mediante la selección de ejemplos o pesos de clase según la disponibilidad; no limitar automáticamente todas las clases al tamaño de la menor. La validación y la prueba se definirán por separado y se reportará su distribución para interpretar los resultados.
- **Entrenamiento y evaluación.** Ajustar TF-IDF solo con entrenamiento y entrenar las referencias y los candidatos. Seleccionar las configuraciones y el candidato propuesto con validación. Registrar semillas, hiperparámetros, versiones y recursos; las condiciones se describirán para cada arquitectura, sin asumir que todas requieren parámetros idénticos. Con la selección fijada, evaluar los modelos sobre la misma prueba y guardar sus predicciones.
- **Integración.** Verificar con mensajes de desarrollo que el componente devuelva una clase válida y que la aplicación pueda utilizarla para decidir su respuesta. Se contempla además una comparación complementaria del asistente con instrucciones básicas, con reglas adicionales y con esas reglas junto al clasificador, manteniendo fijos el propósito y los mensajes; su ejecución y medidas se concretarán antes de la evaluación.

## Análisis estadístico y criterios de decisión

Se presentarán la cantidad de mensajes por clase, la matriz de confusión y las métricas de cada modelo. Para la hipótesis general se calculará la diferencia de F1 macro entre el modelo propuesto y cada referencia. Para las específicas se calculará la diferencia de F1 de la clase correspondiente. También se informarán la precisión y la exhaustividad, en especial la exhaustividad de inyección.

Para estimar la incertidumbre se prevé un bootstrap pareado por grupos: en cada réplica se tomarán grupos de mensajes de prueba con reemplazo y se recalcularán las métricas de todos los modelos sobre los mismos grupos. Antes de evaluar se fijarán el número de réplicas y el tratamiento de los grupos para asegurar la representación de las clases. La viabilidad de este procedimiento dependerá de la composición final de la prueba.

La hipótesis general recibirá respaldo si el límite inferior del intervalo bilateral del 95 % de la diferencia de F1 macro es mayor que cero frente a cada una de las dos referencias predefinidas. Para las tres hipótesis específicas se prevén seis comparaciones —tres clases y dos referencias— con ajuste de Bonferroni: cada intervalo tendrá un nivel aproximado de 99,17 %. Una hipótesis específica recibirá respaldo si ambos límites inferiores de su clase son mayores que cero. Estas familias y el criterio se fijarán antes de abrir la prueba. Se reportarán las diferencias y sus intervalos aunque no respalden las hipótesis. El tamaño de prueba y la precisión esperada de las estimaciones se evaluarán cuando se conozca el corpus elegible; no se afirma aún una potencia alcanzada.

## Amenazas a la validez y controles

| Riesgo | Control previsto y límite |
| --- | --- |
| Duplicados o traducciones entre particiones. | Agrupar mensajes relacionados antes de separar; revisar coincidencias entre fuentes. |
| La clase se confunde con la procedencia de los datos. | Registrar y revisar la distribución por fuente; si hay datos suficientes, evaluar una fuente independiente. |
| Traducción o adaptación cambia la intención. | Revisar ejemplos por clase y registrar las correcciones; la cobertura de esa revisión se informará. |
| La prueba equilibrada no refleja el uso real. | Documentar su composición y evitar extrapolar el desempeño a una prevalencia no evaluada. |
| Pocos ejemplos de una clase producen intervalos amplios. | Ampliar fuentes elegibles y comunicar los recuentos y la incertidumbre. |

## Ficha inicial del modelo

| Campo | Descripción prevista |
| --- | --- |
| Uso | Clasificar mensajes de asistentes conversacionales en el contexto de servicios seleccionado. |
| Entrada y salida | Texto de un mensaje; una de las tres clases definidas. |
| Datos | Consultas de CLINC150 OOS+ y candidatos de inyección de PIGuard, seleccionados y adaptados al español. |
| Evaluación | Selección entre candidatos mediante validación y comparación en prueba con dos referencias predefinidas mediante F1 macro, métricas por clase y matriz de confusión. |
| Límites | Dependencia de las fuentes elegidas, revisión de traducciones y representatividad de la prueba. |
| Modelos y versiones | Hasta cinco candidatos por seleccionar; sus nombres, versiones y criterio de desempate se registrarán antes del entrenamiento y la selección. |

## Documentos de apoyo

[Matriz de consistencia](../o4/Lab4.md) · [Fuentes e infraestructura](../o5/Lab5.md) · [Diseño del corpus](../o7/Lab7.md) · [Líneas base iniciales](../o8/Lab8.md) · [Datasheets for Datasets](../../readings/05-gebru-datasheets.pdf) · [Model Cards](../../readings/06-mitchell-model-cards.pdf) · [Fuga de datos en ML](../../readings/13-kapoor-leakage.pdf).
