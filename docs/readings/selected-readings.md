# Resúmenes de lecturas del Seminario de Investigación

Estas seis lecturas exploran cómo preparar datos confiables, ajustar modelos de lenguaje y evaluar su desempeño. También abordan cómo reproducir los experimentos y utilizar la inteligencia artificial de forma responsable en la investigación académica.

## Lectura 5 · Fichas técnicas para conjuntos de datos

Gebru, T., Morgenstern, J., Vecchione, B., Vaughan, J. W., Wallach, H., Daumé III, H. y Crawford, K. (2021). [Datasheets for Datasets](https://doi.org/10.1145/3458723). *Communications of the ACM, 64*(12), 86–92.

### Contexto

Un modelo puede obtener buenos resultados en las pruebas y fallar en la práctica si los datos de entrenamiento y evaluación dejan fuera situaciones habituales. Sin información sobre cómo se seleccionaron los ejemplos, es difícil detectar esas ausencias.

### Objetivo

Gebru y sus colaboradores buscan que quienes crean conjuntos de datos puedan anticipar los riesgos de sus decisiones y que quienes los reutilizan sepan si son adecuados para una tarea concreta.

### Método

Durante cerca de dos años, los autores perfeccionaron una guía de preguntas. Primero la probaron con una colección de fotografías de rostros y otra de reseñas de películas. Luego la revisaron con equipos de dos empresas tecnológicas.

### Aporte

Los autores proponen **una ficha técnica que acompaña a cada conjunto de datos y una guía para elaborarla**. La guía abarca la motivación, la composición, la recolección, la preparación, los usos, la distribución y el mantenimiento. Antes de cada etapa, el equipo consulta las preguntas pertinentes y, al terminar, registra qué decidió y por qué.

### Resultados

Las primeras pruebas revelaron preguntas ambiguas y repetidas. Además, los equipos respondían con mayor frecuencia a las preguntas éticas cuando aparecían junto a la decisión correspondiente. Por ello, la guía aborda el consentimiento al describir la recolección de datos.

### Diagrama

**Figura 1. Selección y etiquetado de reseñas de cine en una escala de cinco estrellas**

```mermaid
flowchart TD
    A["Calificación de la reseña"] --> B["Hasta 2 estrellas"]
    A --> C["Más de 2 y menos de 4"]
    A --> D["4 estrellas o más"]
    B --> E["Negativa"]
    C --> F["Se excluye"]
    D --> G["Positiva"]
    classDef kept fill:#e8f4ff,stroke:#3274ac,color:#123555
    classDef removed fill:#fff3df,stroke:#b67825,color:#704308
    class E,G kept
    class F removed
```

*Adaptado de Gebru et al. (2021), apéndice A.*

### Conclusiones

La ficha de las reseñas de Pang y Lee muestra que la evaluación deja sin comprobar cómo clasificaría un modelo las opiniones intermedias. Para los autores, documentar estas decisiones justifica el tiempo invertido porque permite reconocer qué preguntas pueden responderse con los datos disponibles y cuáles requieren otros ejemplos.

<div style="break-before: page"></div>

## Lectura 9 · Detección de errores en las etiquetas de un conjunto de datos

Northcutt, C. G., Jiang, L. y Chuang, I. L. (2021). [Confident Learning: Estimating Uncertainty in Dataset Labels](https://doi.org/10.1613/jair.1.12125). *Journal of Artificial Intelligence Research, 70*, 1373–1411.

### Contexto

Cuando una reseña elogia un producto y lleva una sola estrella, es posible que el comprador se haya equivocado al puntuarlo. Si esa estrella se utiliza para enseñar a un clasificador a reconocer opiniones negativas, el modelo aprenderá de un ejemplo que podría estar mal etiquetado.

### Objetivo

Northcutt y sus colaboradores buscan estimar con qué frecuencia se confunden las etiquetas de cada clase e identificar los ejemplos que conviene revisar antes de entrenar un modelo.

### Método

Los autores evaluaron su propuesta con imágenes y textos. Para estudiar las reseñas de Amazon, prepararon muestras de entrenamiento con una proporción elevada de posibles errores. Entrenaron clasificadores de regresión logística con los datos originales de cada muestra y con versiones depuradas. Después midieron el porcentaje de aciertos sobre las mismas reseñas de prueba.

### Aporte

El método **Confident Learning** estima cuántos ejemplos de una clase podrían llevar la etiqueta de otra. Para ello, obtiene predicciones de modelos que no han visto el ejemplo evaluado durante su entrenamiento. Luego aplica umbrales de confianza propios de cada clase y ordena los casos sospechosos para facilitar su revisión.

### Resultados

En las pruebas con reseñas, las cinco variantes del método superaron al entrenamiento sin depuración. Al examinar los casos señalados, los autores encontraron que el sarcasmo podía llevar al modelo a cuestionar etiquetas correctas.

### Diagrama

**Figura 2. Cómo se identifica una etiqueta que merece revisión**

```mermaid
flowchart TD
    A["Etiqueta registrada"] --> C["Comparación con umbrales por clase"]
    B["Probabilidades predichas"] --> C
    C --> D["Estimación de errores entre clases"]
    D --> E["Casos ordenados para revisión"]
    classDef focus fill:#e8f4ff,stroke:#3274ac,color:#123555
    class E focus
```

*Adaptado de Northcutt et al. (2021), secciones 4 y 5.*

### Conclusiones

Los experimentos muestran que depurar las etiquetas puede mejorar la clasificación incluso cuando quedan menos ejemplos para entrenar. El caso del sarcasmo explica por qué una discrepancia con el modelo merece revisión antes de corregir la etiqueta.

<div style="break-before: page"></div>

## Lectura 13 · Fuga de datos en la investigación con aprendizaje automático

Kapoor, S. y Narayanan, A. (2023). [Leakage and the reproducibility crisis in machine-learning-based science](https://doi.org/10.1016/j.patter.2023.100804). *Patterns, 4*(9), 100804.

### Contexto

Para predecir un acontecimiento futuro, un modelo solo debería disponer de información conocida en el momento de la predicción. Si durante el entrenamiento recibe datos posteriores, puede parecer más preciso de lo que sería en condiciones reales. Esta ventaja indebida es una forma de fuga de datos.

### Objetivo

Kapoor y Narayanan investigan hasta qué punto la fuga de datos afecta a distintas disciplinas y cómo puede cambiar las conclusiones sobre la superioridad de un modelo frente a otro.

### Método

Los autores reunieron revisiones que habían documentado errores en estudios de aprendizaje automático. Después reprodujeron análisis sobre el inicio de guerras civiles y examinaron cómo se separaron los periodos de entrenamiento y prueba y cómo se estimaron los valores faltantes.

### Aporte

El artículo distingue **ocho tipos de fuga de datos** y propone una ficha para que los investigadores justifiquen sus decisiones. Una de sus preguntas exige explicar por qué la información utilizada para predecir habría estado disponible en el momento de hacer la predicción.

### Resultados

Las revisiones consultadas documentaron fugas en al menos 294 artículos de 17 disciplinas. En los estudios sobre guerras civiles, la amplia ventaja que se atribuía a los modelos más complejos frente a la regresión logística desapareció al corregir los errores de evaluación.

### Diagrama

**Figura 3. Cómo evitar que los datos de prueba influyan al completar valores faltantes**

```mermaid
flowchart TD
    A["Separar los datos"] --> B["Entrenamiento"]
    A --> C["Prueba"]
    B --> D["Calcular la media en entrenamiento"]
    D --> E["Completar los valores de prueba con esa media"]
    C --> E
    classDef focus fill:#e8f4ff,stroke:#3274ac,color:#123555
    class D focus
```

*Ejemplo de elaboración propia basado en Kapoor y Narayanan (2023), tipo de fuga L1.2.*

### Conclusiones

El estudio muestra que una ventaja atribuida al algoritmo puede deberse a la preparación de los datos. Para valorar si el modelo funcionará en condiciones reales, los autores recomiendan justificar tanto la información que recibe como la forma en que se evalúa.

<div style="break-before: page"></div>

## Lectura 10 · Ajuste fino eficiente de modelos de lenguaje

Ding, N., et al. (2023). [Parameter-efficient fine-tuning of large-scale pre-trained language models](https://doi.org/10.1038/s42256-023-00626-4). *Nature Machine Intelligence, 5*, 220–235.

### Contexto

Un mismo modelo de lenguaje puede adaptarse para clasificar textos o responder preguntas. El ajuste fino completo actualiza todos los parámetros del modelo para cada tarea. A medida que el modelo crece, entrenar y almacenar una versión completa por tarea resulta cada vez más costoso.

### Objetivo

Ding y sus colaboradores investigan en qué medida se puede conservar el desempeño del ajuste completo al entrenar solo una pequeña parte de los parámetros y qué factores influyen en la eficacia de cada técnica.

### Método

Los autores compararon distintas técnicas de ajuste en más de cien tareas de procesamiento del lenguaje natural. Utilizaron modelos de distintos tamaños y evaluaron tanto el desempeño en cada tarea como el consumo de memoria y los pasos de entrenamiento necesarios para estabilizar los resultados.

### Aporte

El estudio reúne estas técnicas bajo el término **delta-tuning** y las clasifica según qué cambia durante el entrenamiento. Algunas añaden componentes al modelo, otras seleccionan parámetros existentes y un tercer grupo representa los cambios mediante un número reducido de parámetros.

### Resultados

En la mayoría de los casos analizados, las técnicas eficientes alcanzaron resultados cercanos a los del ajuste completo. Sin embargo, por lo general necesitaron más pasos para estabilizarse. La rapidez del aprendizaje dependió más de cómo se incorporaban los cambios al modelo que de la cantidad de parámetros entrenables.

### Diagrama

**Figura 4. Tres formas de adaptar un modelo preentrenado**

```mermaid
flowchart TD
    A["¿Qué se entrena?"] --> B["Componentes nuevos"]
    A --> C["Parámetros seleccionados"]
    A --> D["Matrices pequeñas que<br/>representan el cambio"]
    B --> E["Adaptadores"]
    C --> F["BitFit"]
    D --> G["LoRA"]
    classDef focus fill:#e8f4ff,stroke:#3274ac,color:#123555
    class E,F,G focus
```

*Adaptado de Ding et al. (2023), figura 4.*

### Conclusiones

Ninguna técnica dominó todas las tareas. Para decidir cuál conviene, los resultados invitan a considerar en conjunto la calidad de las predicciones, la memoria disponible y el tiempo necesario para entrenar el modelo.

<div style="break-before: page"></div>

## Lectura 20 · Reproducibilidad en el aprendizaje automático

Pineau, J., Vincent-Lamarre, P., Sinha, K., Larivière, V., Beygelzimer, A., d’Alché-Buc, F., Fox, E. y Larochelle, H. (2021). [Improving Reproducibility in Machine Learning Research (A Report from the NeurIPS 2019 Reproducibility Program)](https://www.jmlr.org/papers/v22/20-303.html). *Journal of Machine Learning Research, 22*(164), 1–20.

### Contexto

Dos equipos pueden entrenar el mismo modelo con los mismos datos y obtener resultados distintos si desconocen cómo se dividieron los ejemplos o qué configuración se utilizó. Cuando el artículo omite esas decisiones, resulta difícil explicar la diferencia.

### Objetivo

Pineau y sus colaboradores examinan cómo una conferencia científica puede ayudar a que otros investigadores obtengan resultados similares a los publicados al utilizar el mismo código y los mismos datos.

### Método

Los autores analizaron el programa de reproducibilidad de la conferencia NeurIPS 2019. Compararon la disponibilidad del código con la de otras ediciones y conferencias, examinaron las respuestas de autores y revisores y recogieron la experiencia de equipos que intentaron reproducir estudios aceptados.

### Aporte

El programa combinó **tres medidas complementarias**. Una política animó a compartir el código, una lista de verificación ayudó a documentar los experimentos y un desafío invitó a otros equipos a comprobar los resultados.

### Resultados

En NeurIPS 2019, el 74,4 % de los artículos aceptados incluía código en su versión final. En la edición anterior, la proporción era inferior al 50 %. El aumento indica que más equipos facilitaron el acceso al código. Para saber si sus resultados podían reproducirse, hacía falta ejecutar los experimentos.

### Diagrama

**Figura 5. Qué permite comprobar cada medida del programa**

```mermaid
flowchart LR
    A["Lista de verificación"] --> B["¿Cómo se hizo el experimento?"]
    C["Código compartido"] --> D["¿Cómo se implementó el método?"]
    E["Desafío de reproducibilidad"] --> F["¿Se obtienen resultados similares?"]
    classDef focus fill:#e8f4ff,stroke:#3274ac,color:#123555
    class A,C,E focus
```

*Adaptado de Pineau et al. (2021), programa de NeurIPS 2019.*

### Conclusiones

El código facilita la comprobación de un resultado, aunque también puede repetir un error del estudio original. Por ello, los autores destacan el valor de describir el método con suficiente detalle para que otro equipo pueda implementarlo y examinar las decisiones que influyeron en el resultado.

<div style="break-before: page"></div>

## Lectura 17 · Uso de la inteligencia artificial en la investigación académica

Lin, Z. (2023). [Why and how to embrace AI such as ChatGPT in your academic life](https://doi.org/10.1098/rsos.230658). *Royal Society Open Science, 10*, 230658.

### Contexto

Un asistente de inteligencia artificial puede explicar un concepto difícil y, en la misma respuesta, recomendar un artículo que nunca se publicó. La facilidad con que combina información útil y referencias inventadas plantea un problema para quienes dependen de fuentes verificables en su trabajo académico.

### Objetivo

Lin examina qué tareas de investigación pueden beneficiarse de los modelos de lenguaje y qué responsabilidad conserva el investigador cuando recurre a ellos para producir o comunicar conocimiento.

### Método

En este artículo de perspectiva, Lin toma ChatGPT como caso de estudio. A partir de investigaciones previas y ejemplos de interacción, analiza cómo responde a distintas solicitudes y qué dificultades surgen al evaluar la información que genera.

### Aporte

El autor propone **una guía práctica para trabajar con modelos de lenguaje**. Recomienda explicar la tarea, proporcionar el contexto necesario y precisar el formato de la respuesta. A partir del primer resultado, el usuario puede señalar qué falta y pedir una revisión más específica.

### Resultados

Los ejemplos ilustran cómo el diálogo permite adaptar una explicación al nivel del lector o revisar la redacción de un texto. Sin embargo, por clara que sea la respuesta, el investigador debe comprobar si las referencias existen y respaldan lo afirmado.

### Diagrama

**Figura 6. Verificación de una referencia sugerida por un asistente**

```mermaid
flowchart TD
    A["Buscar la publicación original"] --> B{"¿Se localiza y respalda<br/>la afirmación?"}
    B -->|Sí| C["Citar la fuente comprobada"]
    B -->|No| D["Buscar otra fuente o<br/>retirar la afirmación"]
    classDef kept fill:#e8f4ff,stroke:#3274ac,color:#123555
    classDef removed fill:#fff3df,stroke:#b67825,color:#704308
    class C kept
    class D removed
```

*Ejemplo de elaboración propia basado en las recomendaciones de Lin (2023).*

### Conclusiones

Lin defiende que los investigadores expliquen de forma transparente cómo utilizaron la IA. También recomienda compartir, cuando sea posible, los datos, el código y los materiales del estudio para que otras personas puedan examinar la evidencia que sustenta sus conclusiones.
