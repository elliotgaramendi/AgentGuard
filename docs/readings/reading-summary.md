# Síntesis de las lecturas del curso

Estas síntesis presentan el tema principal de cada lectura y su posible relación con la tesis. Al final se propone una selección de seis lecturas complementarias para desarrollar los resúmenes del curso. Los títulos están traducidos para facilitar la elección; cada enlace conduce al documento original.

## Semana 2: ciencia del diseño

### 1. La ciencia del diseño en la investigación de sistemas de información

**Hevner et al. (2004)** · [Lectura original](01-hevner-design-science.pdf)

Los autores explican cómo investigar mediante la creación de un artefacto que atiende un problema relevante. Un artefacto puede ser un modelo, un método o un sistema; su aporte se sustenta al justificar su diseño y evaluar si sirve para el propósito planteado. También plantean que el trabajo debe apoyarse en el conocimiento existente y comunicar tanto el proceso como los resultados.

En nuestra tesis, esta perspectiva ayuda a explicar por qué el clasificador es un artefacto de investigación: se diseña para distinguir tres categorías de mensajes y se evalúa con datos y métricas. Es una base general para comprender el paradigma, más que una guía de entrenamiento.

### 2. Una metodología de investigación en ciencia del diseño

**Peffers et al. (2007)** · [Lectura original](02-peffers-dsrm.pdf)

Este trabajo propone una secuencia para desarrollar una investigación de diseño: identificar el problema, definir los objetivos de la solución, construir el artefacto, demostrar su uso, evaluarlo y comunicarlo. Las actividades pueden relacionarse entre sí e invitan a revisar la solución cuando los resultados muestran oportunidades de mejora.

Para nuestra tesis, permite ordenar el camino desde la necesidad de clasificar mensajes hasta el entrenamiento y la evaluación del modelo. Se parece a la lectura 1, pero pone más énfasis en el proceso; por eso, para una selección corta, bastaría escoger una de las dos según lo que necesitemos explicar.

## Semana 3: aporte y evaluación

### 3. Cómo presentar el aporte de una investigación de diseño

**Gregor y Hevner (2013)** · [Lectura original](03-gregor-hevner-positioning-dsr.pdf)

Los autores abordan una pregunta importante: ¿cómo demostrar que un artefacto aporta conocimiento? Para responderla, relacionan la novedad de la solución con el conocimiento previo sobre el problema y las soluciones existentes. También explican cómo presentar el trabajo para que otros investigadores comprendan qué se hizo y qué puede aprenderse de ello.

Nos ayuda a describir el aporte de la tesis más allá de decir que se entrenó un modelo: debemos explicar qué aporta reunir las tres categorías, cómo se compara la propuesta y qué muestran los resultados. Complementa las lecturas de metodología, pero se centra en comunicar la contribución.

### 4. Cómo planificar la evaluación de un artefacto

**Venable et al. (2016)** · [Lectura original](04-venable-feds.pdf)

El marco FEDS orienta la elección de una estrategia para evaluar artefactos de investigación. Propone pensar en el objetivo de la evaluación y en las condiciones en que se probará la solución, por ejemplo, mediante pruebas controladas o en un entorno de uso. La evaluación puede acompañar el desarrollo y también servir para valorar el artefacto final.

En nuestro caso, ayuda a justificar las pruebas con un conjunto de mensajes separado y la comparación con otros clasificadores. Es útil para comprender por qué evaluamos, aunque los detalles técnicos de métricas y separación de datos requieren otras lecturas.

## Semana 4: documentación de datos y modelos

### 5. Fichas para documentar conjuntos de datos

**Gebru et al. (2021)** · [Lectura original](05-gebru-datasheets.pdf)

Los autores proponen documentar cada conjunto de datos mediante una ficha que explique su motivación, composición, recolección, preparación, usos previstos y limitaciones. La idea es que quien utilice los datos pueda entender de dónde vienen y decidir si son adecuados para una tarea, en vez de trabajar únicamente con un archivo y sus etiquetas.

Esta lectura es especialmente útil para nuestro corpus: reuniremos mensajes de varias fuentes y necesitamos registrar sus clases, procedencia, transformaciones y restricciones. También nos ayudará a explicar qué parte se traducirá y a reconocer los límites de los datos antes de entrenar.

### 6. Fichas para describir modelos

**Mitchell et al. (2019)** · [Lectura original](06-mitchell-model-cards.pdf)

Los autores proponen las *model cards*, fichas que describen para qué se desarrolló un modelo, cómo se evaluó, cuáles fueron sus resultados y en qué condiciones podría fallar. La finalidad es que otras personas puedan interpretar sus resultados y tomar decisiones informadas sobre su uso.

En nuestra tesis serviría para presentar el clasificador elegido, sus categorías, sus métricas y sus limitaciones. Se complementa con la lectura 5: una documenta los datos y la otra el modelo que se obtiene a partir de ellos.

## Semana 5: revisión de literatura

### 7. PRISMA 2020: cómo comunicar una revisión sistemática

**Page et al. (2021)** · [Lectura original](07-page-prisma-2020.pdf)

PRISMA 2020 ofrece recomendaciones para informar una revisión sistemática de manera transparente. Entre sus elementos están la pregunta, las fuentes, las estrategias de búsqueda, los criterios de selección y el flujo de estudios identificados, excluidos e incluidos. Busca que quien lea pueda comprender qué se hizo y de dónde proceden las cifras.

Nos sirve para revisar y comunicar el proceso del Lab 6. Es importante distinguir el informe de la revisión del trabajo que realmente se realizó: un diagrama por sí solo no demuestra que se haya revisado cada artículo.

### 8. Tipos de revisión de literatura

**Grant y Booth (2009)** · [Lectura original](08-grant-booth-typology.pdf)

Los autores comparan distintos tipos de revisión de literatura y muestran que no todas tienen el mismo propósito ni siguen el mismo procedimiento. Las diferencias aparecen, entre otros aspectos, en la búsqueda, la selección, la evaluación y la síntesis de los estudios.

La lectura ayuda a elegir y describir correctamente el tipo de revisión que realizamos, sin llamar sistemático a un proceso por el solo hecho de tener una tabla o un diagrama. Frente a PRISMA, aporta una visión más amplia de las alternativas de revisión.

## Semana 6: calidad de las etiquetas

### 9. Cómo identificar posibles errores de etiquetado

**Northcutt et al. (2021)** · [Lectura original](09-northcutt-confident-learning.pdf)

El aprendizaje supervisado depende de etiquetas que indiquen la respuesta esperada para cada ejemplo. Si algunas están equivocadas, el modelo puede aprender asociaciones incorrectas y la evaluación también puede resultar engañosa. Los autores presentan *confident learning*, un enfoque que utiliza las probabilidades estimadas por un clasificador para identificar posibles problemas en las etiquetas.

En nuestro corpus podría orientar la revisión de mensajes dudosos, especialmente cuando una consulta parece fuera de alcance y a la vez contiene una instrucción maliciosa. La técnica señala candidatos para investigar; no convierte automáticamente una etiqueta en correcta ni reemplaza la revisión de los casos.

## Semanas 7 y 8: ajuste fino

### 10. Ajuste fino eficiente de modelos de lenguaje preentrenados

**Ding et al. (2023)** · [Lectura original](10-ding-parameter-efficient-fine-tuning.pdf)

El ajuste fino adapta un modelo previamente entrenado a una tarea nueva usando ejemplos de esa tarea. Los autores revisan técnicas de ajuste eficiente de parámetros, conocidas como PEFT, que buscan adaptar el modelo modificando o incorporando una parte reducida de sus parámetros, en lugar de actualizar todos.

La lectura nos permite entender opciones para adaptar modelos preentrenados a la clasificación de nuestros mensajes y considerar el costo de cómputo. No significa que debamos usar PEFT obligatoriamente: la elección dependerá del modelo, los recursos disponibles y la comparación con un ajuste completo cuando sea viable.

### 11. Revisión de métodos de ajuste fino eficiente en modelos grandes

**Wang et al. (2025)** · [Lectura original](11-wang-peft-survey.pdf)

Esta revisión aborda metodologías de ajuste fino eficiente para modelos grandes de lenguaje y organiza alternativas que buscan reducir el costo de adaptar un modelo a nuevas tareas. Puede servir para conocer desarrollos posteriores y comparar familias de técnicas sin entrenar cada alternativa.

Su tema se superpone con el de Ding et al. La diferencia es que esta lectura es más reciente y se enfoca en modelos grandes de lenguaje; antes de trasladar una técnica a nuestra tesis, habría que verificar que sea compatible con la arquitectura elegida. Si buscamos evitar repetición, conviene escoger una de las dos.

## Semana 9: selección con varios criterios

### 12. Aprendizaje automático y selección con múltiples criterios

**Wang et al. (2022)** · [Lectura original](12-wang-multi-objective-optimization.pdf)

Los autores presentan un marco que combina aprendizaje automático, optimización de varios objetivos y toma de decisiones con múltiples criterios, aplicado a problemas de ingeniería química. La idea general es que una solución puede ser buena en un aspecto y menos conveniente en otro, de modo que seleccionar una exige considerar esas diferencias.

En nuestra tesis, la idea ayuda a pensar en el equilibrio entre desempeño general, detección de inyecciones y costo. Sin embargo, el artículo trabaja en otro dominio y no obliga a adoptar su marco completo: podemos comparar las métricas de los modelos de una forma más simple y coherente con nuestros objetivos.

## Semana 10: evaluación confiable

### 13. Fuga de datos y reproducibilidad en aprendizaje automático

**Kapoor y Narayanan (2023)** · [Lectura original](13-kapoor-leakage.pdf)

La fuga de datos ocurre cuando el desarrollo o la evaluación de un modelo utiliza información que no debería estar disponible en esa etapa. Por ejemplo, si mensajes duplicados o variantes muy cercanas aparecen tanto en entrenamiento como en prueba, el resultado puede parecer mejor de lo que sería ante mensajes nuevos. Los autores estudian este problema y su relación con la reproducibilidad de la investigación.

Es una lectura central para nuestro proyecto porque combinaremos fuentes y consideraremos traducciones y variantes. Nos ayuda a diseñar la separación de entrenamiento, validación y prueba, y a comprobar que los resultados reflejen la capacidad del modelo para clasificar mensajes no vistos.

## Semana 11: comparación estadística

### 14. Comparación estadística de clasificadores en varios conjuntos de datos

**Demšar (2006)** · [Lectura original](14-demsar-statistical-comparisons.pdf)

El autor estudia cómo comparar el desempeño de clasificadores cuando se evalúan en varios conjuntos de datos. Presenta pruebas estadísticas y discute cómo interpretar las diferencias observadas entre algoritmos, considerando que una diferencia en una métrica no basta por sí sola para describir toda la incertidumbre de una comparación.

Puede ayudarnos a entender la evaluación de varios modelos. Debemos cuidar el contexto de aplicación: sus recomendaciones para múltiples conjuntos de datos no se trasladan automáticamente a una única partición de prueba; la prueba estadística debe elegirse según nuestro diseño real.

## Semana 12: explicabilidad y respuestas generadas

### 15. Retos de la inteligencia artificial explicable

**Longo et al. (2024)** · [Lectura original](15-longo-xai-2.pdf)

Este trabajo examina retos de la inteligencia artificial explicable: cómo producir explicaciones útiles sobre el comportamiento de los sistemas y cómo valorar si esas explicaciones responden a las necesidades de sus usuarios. Los autores presentan el tema como un problema interdisciplinario que involucra tanto aspectos técnicos como humanos.

Para nuestra tesis puede orientar el análisis de errores y la comunicación de los límites del clasificador. No implica que una explicación generada revele necesariamente la razón real de cada decisión ni que debamos incorporar una técnica de explicabilidad si queda fuera del alcance del estudio.

### 16. Alucinaciones en la generación de lenguaje natural

**Ji et al. (2023)** · [Lectura original](16-ji-hallucination-survey.pdf)

Los autores revisan las alucinaciones en sistemas que generan lenguaje: respuestas que pueden parecer convincentes, pero contienen información que no está respaldada por la fuente o que no corresponde a los hechos. El trabajo examina formas de describir, evaluar y abordar este comportamiento en tareas de generación.

La lectura ayuda a comprender riesgos del asistente en el que podría integrarse nuestro clasificador. Conviene distinguir sus funciones: el clasificador revisa el mensaje de entrada y esta investigación trata de la calidad del texto generado; nuestro modelo no garantiza que la respuesta posterior esté libre de alucinaciones.

## Semana 13: inteligencia artificial en investigación

### 17. Cómo incorporar la inteligencia artificial en la vida académica

**Lin (2023)** · [Lectura original](17-lin-embrace-ai.pdf)

El autor reflexiona sobre el uso de herramientas como ChatGPT en el trabajo académico y propone maneras de aprovecharlas en actividades de investigación y comunicación. También plantea que el uso de estas herramientas exige criterio por parte de la persona investigadora, especialmente al comprobar información y conservar la responsabilidad sobre el resultado.

Nos interesa de forma práctica para actividades como comprender artículos, organizar ideas o apoyar la traducción. En la tesis, cualquier traducción o síntesis asistida necesita revisión y documentación; utilizar IA no sustituye la comprobación de fuentes ni convierte su salida en evidencia por sí sola.

### 18. Orientaciones para la IA generativa en educación e investigación

**Miao y Holmes (2023)** · [Lectura original](18-miao-holmes-unesco-genai.pdf)

Esta guía de la UNESCO examina oportunidades y riesgos de la inteligencia artificial generativa en educación e investigación. Además de posibles usos, aborda asuntos como la protección de datos, la participación humana y las condiciones necesarias para un uso responsable.

Complementa la lectura 17 con una mirada institucional y educativa. Para nuestro proyecto puede ayudar a reflexionar sobre el uso de herramientas externas y los datos que se les entregan. Si la prioridad es una selección breve y aplicada al trabajo cotidiano de investigación, la lectura 17 puede resultar más cercana.

## Semana 14: datos y reproducibilidad

### 19. Principios FAIR para la gestión de datos

**Wilkinson et al. (2016)** · [Lectura original](19-wilkinson-fair.pdf)

Los principios FAIR proponen que los datos científicos sean encontrables, accesibles, interoperables y reutilizables. Se refieren a facilitar que personas y sistemas puedan localizar y comprender los recursos, con información suficiente sobre su acceso y uso. Accesible no significa necesariamente que todo dato deba ser público o estar libre de restricciones.

En nuestra tesis, estos principios orientan la organización y documentación del corpus y de sus fuentes. Se relacionan con las fichas de datos de la lectura 5, aunque FAIR aborda la gestión y reutilización de recursos de forma más general.

### 20. Cómo mejorar la reproducibilidad en aprendizaje automático

**Pineau et al. (2021)** · [Lectura original](20-pineau-reproducibility.pdf)

Los autores analizan la dificultad de reproducir investigaciones de aprendizaje automático y presentan aprendizajes del programa de reproducibilidad de NeurIPS. El trabajo destaca la importancia de comunicar información suficiente sobre datos, modelos, configuraciones y procedimientos para que otras personas puedan comprender y examinar un resultado.

Es útil para documentar nuestras fuentes, preparación de datos, entrenamiento y evaluación. Complementa la lectura 13: la fuga de datos afecta la validez de los resultados, mientras que la reproducibilidad se ocupa de que el procedimiento y sus condiciones puedan comprobarse.

## Propuesta final: seis lecturas

La selección cubre el recorrido del proyecto desde los datos hasta el uso del modelo y, además, incluye los cuatro temas que más te interesaron. El orden propuesto permite avanzar gradualmente:

| Orden | Lectura | Motivo para elegirla |
| --- | --- | --- |
| 1 | **5. Datasheets for Datasets** | Documentar las fuentes, la composición y las transformaciones del corpus. |
| 2 | **9. Confident Learning** | Comprender cómo detectar posibles errores en las etiquetas de los mensajes. |
| 3 | **13. Leakage and the reproducibility crisis** | Preparar una evaluación confiable y evitar fugas entre entrenamiento y prueba. |
| 4 | **10. Parameter-efficient fine-tuning** | Entender cómo adaptar modelos preentrenados considerando los recursos disponibles. |
| 5 | **16. Hallucination in Natural Language Generation** | Comprender un riesgo del asistente que complementa, pero no resuelve, nuestro clasificador. |
| 6 | **17. AI in academic life** | Aplicar herramientas de IA al trabajo de investigación con revisión humana. |

**Alternativa actual:** La lectura 11, publicada en 2025, puede reemplazar a la 10 si prefieres enfocarte en una revisión más reciente de ajuste fino eficiente para modelos grandes. Recomiendo la 10 como punto de partida general; no hace falta seleccionar ambas para cubrir el mismo tema.

**Alternativa más centrada en la tesis:** La lectura 20 puede reemplazar a la 16 o la 17 si prefieres dedicar uno de los seis resúmenes a reproducibilidad experimental. Las lecturas 16 y 17 responden mejor a tus intereses, aunque se relacionan menos directamente con entrenar el clasificador.

Esta es una recomendación para elegir las seis lecturas del curso; no obliga a incorporar todas a las referencias de la tesis.
