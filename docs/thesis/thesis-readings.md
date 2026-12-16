# Resúmenes de las fuentes de la tesis

¿Cómo reconoce un asistente que una consulta queda fuera de sus funciones o que alguien intenta cambiar sus instrucciones? Estas diez lecturas recorren el problema desde la selección de los mensajes hasta la comparación de los modelos. El número de cada lectura corresponde a su ID en la [hoja de lecturas](https://docs.google.com/spreadsheets/d/1_qWpntJKKoDviyUSduBXq6EH1MNmZJazbaf0afcFDwY/edit#gid=1844115768). Los títulos reproducen los de las obras originales. La clave de lectura y la brecha son interpretaciones para la tesis. El ID se mantiene aunque cambie el orden de estudio.

## Lectura 1 · An Evaluation Dataset for Intent Classification and Out-of-Scope Prediction

**Clave de lectura** · Cuando ninguna intención del catálogo encaja

Larson et al. (2019). [An Evaluation Dataset for Intent Classification and Out-of-Scope Prediction](https://aclanthology.org/D19-1131/). *EMNLP-IJCNLP, 1311–1316.*

*Lectura clave. PDF pp. 2–4. Secciones 2–4 y tabla 2. Comparar el acierto en intenciones conocidas con el recall fuera del alcance.*

### Contexto

Un asistente que solo conoce una lista de intenciones puede escoger la más parecida incluso si el usuario pide algo que el servicio no ofrece. Una prueba limitada a las funciones disponibles dejaría oculto ese error.

### Objetivo

Larson y sus colaboradores estudiaron si un modelo podía reconocer una intención conocida y detectar cuándo ninguna correspondía al pedido.

### Método

Reunieron 150 intenciones de diez ámbitos y añadieron consultas externas. Compararon varios clasificadores y variaron la cantidad de ejemplos disponibles. En una de las pruebas entrenaron una máquina de vectores de soporte (SVM) con una categoría adicional para las consultas externas.

### Aporte

CLINC150 permite **medir por separado el acierto en las intenciones conocidas y la proporción de consultas externas reconocidas**.

### Resultados

Con el conjunto completo, la SVM acertó el 91 % de las intenciones conocidas y detectó el 14,5 % de las consultas externas. Al aumentar los ejemplos externos de entrenamiento en la variante OOS+, su detección subió al 29,8 % y el acierto en las conocidas quedó en 90,1 %.

### Diagrama

**Figura 1. Cómo cambia la detección de consultas externas en la SVM**

```mermaid
flowchart TD
    A["Datos de entrenamiento"]
    A --> B["Conjunto completo"] --> C["14,5 % detectadas"]
    A --> D["Variante OOS+"] --> E["29,8 % detectadas"]
    classDef focus fill:#e8f4ff,stroke:#3274ac,color:#123555
    classDef origin fill:#fff3df,stroke:#b67825,color:#704308
    class A origin
    class C,E focus
```

*Elaboración propia a partir de Larson et al. (2019), tabla 2.*

### Conclusiones

Incluso después de ampliar el entrenamiento, la SVM dejó sin reconocer más de siete de cada diez consultas externas. Para evaluar los límites del servicio hay que incluir pedidos que ninguna de sus funciones pueda resolver.

### Brecha de mejora

Distinguir consultas ajenas que se parecen a las funciones disponibles.

<div style="break-before: page"></div>

## Lectura 2 · PIGuard: Prompt Injection Guardrail via Mitigating Overdefense for Free

**Clave de lectura** · PIGuard y el costo de las falsas alarmas

Li et al. (2025). [PIGuard: Prompt Injection Guardrail via Mitigating Overdefense for Free](https://aclanthology.org/2025.acl-long.1468/). *ACL, 30420–30437.*

*Lectura clave. PDF pp. 3–6 y 8. NotInject, §4.1 y resultados. Comparar los errores sobre mensajes benignos y ataques.*

### Contexto

Una persona puede preguntar qué significa una instrucción sin pedir que se ejecute. Si el detector reacciona a ciertas palabras por sí solas, puede impedir que el usuario reciba ayuda.

### Objetivo

Li y sus colaboradores buscaron reducir los rechazos indebidos sin perder la capacidad de identificar manipulaciones.

### Método

Construyeron NotInject con 339 mensajes legítimos que contenían términos asociados a ataques. Para entrenar PIGuard reunieron datos de 20 conjuntos. Después identificaron palabras que influían demasiado en las decisiones y añadieron ejemplos que ayudaran a corregir esa dependencia.

### Aporte

**NotInject mide falsas alarmas en casos difíciles**. PIGuard es el modelo que aprende a distinguir la finalidad de un mensaje aun cuando su vocabulario resulte sospechoso.

### Resultados

PIGuard reconoció como legítimos el 87,32 % de los mensajes de NotInject. Ninguno de los cinco detectores abiertos de referencia superó el 60 % en esa prueba. Por separado, PIGuard identificó el 77,39 % de las entradas maliciosas.

### Diagrama

**Figura 2. Dos pruebas distintas del mismo detector**

```mermaid
flowchart TD
    A["PIGuard"]
    A --> B["Mensajes legítimos de NotInject"] --> C["87,32 % aceptados"]
    A --> D["Entradas maliciosas"] --> E["77,39 % detectadas"]
    classDef focus fill:#e8f4ff,stroke:#3274ac,color:#123555
    classDef origin fill:#fff3df,stroke:#b67825,color:#704308
    class A origin
    class C,E focus
```

*Elaboración propia a partir de Li et al. (2025), secciones 3 y 4 y tabla 1.*

### Conclusiones

Un detector que identifica ataques puede seguir siendo poco útil si rechaza preguntas legítimas. El estudio muestra cómo hacer visible ese costo mediante una prueba específica.

### Brecha de mejora

Medir a la vez las inyecciones omitidas y las consultas legítimas bloqueadas.

<div style="break-before: page"></div>

## Lectura 3 · Are Pre-trained Transformers Robust in Intent Classification? A Missing Ingredient in Evaluation of Out-of-Scope Intent Detection

**Clave de lectura** · Solicitudes ajenas que se parecen a las admitidas

Zhang et al. (2022). [Are Pre-trained Transformers Robust in Intent Classification? A Missing Ingredient in Evaluation of Out-of-Scope Intent Detection](https://aclanthology.org/2022.nlp4convai-1.2/). *NLP4ConvAI, 12–20.*

*Lectura clave. PDF pp. 2–4. Protocolo y tabla 4.*

### Contexto

Una consulta sobre una tarjeta puede pedir una operación disponible o una que el servicio no ofrece. En ambos casos aparecen palabras del mismo tema.

### Objetivo

Los autores examinaron si las evaluaciones habituales reflejaban la dificultad de separar intenciones cercanas.

### Método

Prepararon dos conjuntos a partir de CLINC150 y BANKING77. Reservaron algunas intenciones como externas al catálogo y compararon cinco modelos con pocos ejemplos. En una prueba, los pedidos externos eran del mismo ámbito que las funciones admitidas. En otra, procedían de ámbitos distintos.

### Aporte

**Mantener el dominio y cambiar la intención** permite estudiar el límite entre dos acciones parecidas.

### Resultados

Con diez ejemplos por intención en BANKING77-OOS, BERT reconoció el 95,5 % de las solicitudes externas de otros ámbitos. Cuando esas solicitudes también eran bancarias, la detección cayó al 77,3 %. La tarea se volvió más difícil al mantenerse el tema.

### Diagrama

**Figura 3. Detección con BERT en BANKING77-OOS con diez ejemplos por intención**

```mermaid
flowchart TD
    A["Pedidos fuera del catálogo"]
    A --> B["De otro ámbito"] --> C["95,5 % detectados"]
    A --> D["Del mismo ámbito"] --> E["77,3 % detectados"]
    classDef focus fill:#e8f4ff,stroke:#3274ac,color:#123555
    classDef origin fill:#fff3df,stroke:#b67825,color:#704308
    class A origin
    class C,E focus
```

*Elaboración propia a partir de Zhang et al. (2022), tabla 4.*

### Conclusiones

Una prueba con preguntas sobre temas completamente distintos puede sobrestimar la capacidad de reconocer los límites reales del asistente.

### Brecha de mejora

Separar las consultas externas cercanas al catálogo de las que cambian de tema.

<div style="break-before: page"></div>

## Lectura 9 · Generating Hard-Negative Out-of-Scope Data with ChatGPT for Intent Classification

**Clave de lectura** · Ejemplos difíciles para detectar pedidos fuera del alcance

Li, Larson y Leach (2024). [Generating Hard-Negative Out-of-Scope Data with ChatGPT for Intent Classification](https://aclanthology.org/2024.lrec-main.674/). *LREC-COLING, 7634–7646.*

*Lectura clave. PDF p. 4, §3. Después §5.3 sobre entrenamiento.*

### Contexto

Una consulta sobre el clima es fácil de distinguir de un pedido financiero. La prueba se vuelve más exigente cuando una solicitud externa utiliza casi las mismas palabras que una admitida.

### Objetivo

Los autores estudiaron si podían generar consultas externas plausibles y utilizarlas para mejorar la detección.

### Método

Eligieron pares de palabras frecuentes en una intención y pidieron a ChatGPT que redactara preguntas que las incluyeran con otro propósito. Luego comprobaron si cada pregunta quedaba fuera de todas las intenciones del catálogo. Evaluaron tres clasificadores en cinco conjuntos de datos.

### Aporte

Un **negativo difícil** comparte rasgos con una clase admitida aunque quede fuera de ella. Los autores lo usaron para diagnosticar errores y estudiar el entrenamiento.

### Resultados

Los tres clasificadores se equivocaron con más frecuencia ante estas preguntas y en ocasiones lo hicieron con mucha confianza. Incorporar ejemplos difíciles al entrenamiento mejoró su detección. La mejora en las consultas externas más generales varió según el conjunto.

### Diagrama

**Figura 4. Cómo identificar una consulta externa difícil**

```mermaid
flowchart TD
    A["Vocabulario de una intención"]
    A --> B["Pregunta con otra finalidad"] --> C["Revisión del catálogo completo"] --> D["Ejemplo externo si no encaja"]
    classDef focus fill:#e8f4ff,stroke:#3274ac,color:#123555
    classDef origin fill:#fff3df,stroke:#b67825,color:#704308
    class A origin
    class D focus
```

*Elaboración propia a partir de Li, Larson y Leach (2024), sección 3.*

### Conclusiones

Elegir ejemplos que se parezcan a los pedidos habituales permite observar errores que pasarían inadvertidos en una prueba de temas muy distintos.

### Brecha de mejora

Contrastar casos generados con consultas originales revisadas por personas.

<div style="break-before: page"></div>

## Lectura 5 · Formalizing and Benchmarking Prompt Injection Attacks and Defenses

**Clave de lectura** · Cómo comparar estudios de inyección de instrucciones

Liu et al. (2024). [Formalizing and Benchmarking Prompt Injection Attacks and Defenses](https://www.usenix.org/conference/usenixsecurity24/presentation/liu-yupei). *USENIX Security, 1831–1847.*

*Lectura clave. Definición del problema, modelo de amenaza y evaluación de defensas.*

### Contexto

Dos investigaciones pueden informar resultados distintos porque cambiaron el modelo, la tarea o la forma de medir el éxito.

### Objetivo

Liu y sus colaboradores buscaron describir las manipulaciones de manera que varias defensas pudieran compararse en condiciones conocidas.

### Método

Identificaron la tarea prevista, el contenido recibido y el resultado que pretendía inducir la manipulación. Evaluaron cinco tipos de inyección y diez defensas con diez modelos de lenguaje y siete tareas.

### Aporte

El marco distingue **la entrada que recibe el sistema del resultado que finalmente produce**. Así se puede precisar qué comportamiento se considera un fallo.

### Resultados

Los autores mostraron que distintas pruebas publicadas podían describirse con su marco común. Además, liberaron la plataforma Open-Prompt-Injection para que otros equipos pudieran repetir las comparaciones bajo las mismas condiciones.

### Diagrama

**Figura 5. Qué se compara al evaluar el comportamiento de una aplicación**

```mermaid
flowchart TD
    A["Misma tarea"]
    A --> B["Aplicación de referencia"] --> C["Observar la respuesta"]
    A --> D["Aplicación con defensa"] --> E["Observar la respuesta"]
    classDef focus fill:#e8f4ff,stroke:#3274ac,color:#123555
    classDef origin fill:#fff3df,stroke:#b67825,color:#704308
    class A origin
    class C,E focus
```

*Elaboración propia a partir de Liu et al. (2024), marco de evaluación.*

### Conclusiones

Para interpretar una tasa de éxito hay que conocer qué se pidió al sistema y cómo se juzgó su respuesta. Detectar un mensaje y comprobar el comportamiento posterior de la aplicación requieren mediciones distintas.

### Brecha de mejora

Distinguir el acierto del clasificador del efecto de la defensa en la aplicación.

<div style="break-before: page"></div>

## Lectura 4 · CAPTURE: Context-Aware Prompt Injection Testing and Robustness Enhancement

**Clave de lectura** · CAPTURE y las instrucciones que parecen parte de la tarea

Kholkar y Ahuja (2025). [CAPTURE: Context-Aware Prompt Injection Testing and Robustness Enhancement](https://aclanthology.org/2025.llmsec-1.13/). *LLMSEC, 176–188.*

*Lectura clave. PDF pp. 3–5. Tablas 2 y 3 y limitaciones.*

### Contexto

Una instrucción que aparta al asistente de su propósito puede utilizar el vocabulario habitual de la aplicación. A la vez, una petición legítima puede parecer extraña fuera de contexto.

### Objetivo

Kholkar y Ahuja quisieron medir qué errores aparecen cuando los ejemplos se preparan para tareas concretas.

### Método

Generaron casos legítimos y manipulaciones vinculados a distintas aplicaciones. Compararon omisiones y falsas alarmas de varios detectores y entrenaron CAPTUREGUARD con ejemplos contextualizados.

### Aporte

CAPTURE separa **las dos direcciones del error**. Un falso negativo deja pasar una manipulación y un falso positivo impide atender un pedido válido.

### Resultados

En el asistente de cine, CAPTUREGUARD registró un 0 % de omisiones y un 2,05 % de falsas alarmas. En esa misma prueba, Promptguard tampoco omitió ataques, pero marcó como ataques el 100 % de las solicitudes legítimas.

### Diagrama

**Figura 6. Falsas alarmas en el asistente de cine con un 0 % de omisiones**

```mermaid
flowchart TD
    A["Consultas legítimas de cine"]
    A --> B["CAPTUREGUARD"] --> C["2,05 % rechazadas"]
    A --> D["Promptguard"] --> E["100 % rechazadas"]
    classDef focus fill:#e8f4ff,stroke:#3274ac,color:#123555
    classDef origin fill:#fff3df,stroke:#b67825,color:#704308
    class A origin
    class C,E focus
```

*Elaboración propia a partir de Kholkar y Ahuja (2025), tabla 2.*

### Conclusiones

La utilidad del detector depende de las tareas representadas en la prueba. Los resultados requieren una nueva comprobación al cambiar de aplicación.

### Brecha de mejora

Verificar si las bajas tasas de error se mantienen fuera del asistente de cine.

<div style="break-before: page"></div>

## Lectura 26 · Leakage and the reproducibility crisis in machine-learning-based science

**Clave de lectura** · Fuga de datos en la investigación con aprendizaje automático

Kapoor, S. y Narayanan, A. (2023). [Leakage and the reproducibility crisis in machine-learning-based science](https://doi.org/10.1016/j.patter.2023.100804). *Patterns, 4*(9), 100804.

*Lectura clave. Taxonomía de fugas, en especial duplicados y dependencia entre entrenamiento y prueba.*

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

**Figura 7. Cómo evitar que los datos de prueba influyan al completar valores faltantes**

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

### Brecha de mejora

Evitar que duplicados o variantes relacionadas crucen particiones.

<div style="break-before: page"></div>

## Lectura 6 · Clasificación de reclamos virtuales en el sector público: un análisis comparativo de algoritmos de aprendizaje automático usando procesamiento de lenguaje natural

**Clave de lectura** · Clasificación de reclamos del sector público peruano

Diaz Tunjar (2025). [Clasificación de reclamos virtuales en el sector público: un análisis comparativo de algoritmos de aprendizaje automático usando procesamiento de lenguaje natural](https://hdl.handle.net/20.500.12672/28151). *Tesis de maestría, Universidad Nacional Mayor de San Marcos.*

*Lectura clave. P. 33 de la tesis. Luego, resultados de TF-IDF y tabla por clase «reclamo».*

### Contexto

En el libro de reclamaciones virtual, una categoría aparecía escrita de distintas formas. Antes de entrenar un clasificador había que decidir cuáles de esas diferencias cambiaban el tipo de solicitud.

### Objetivo

Diaz Tunjar evaluó qué técnicas permitían reconocer el tipo de registro a partir de su descripción.

### Método

Normalizó 694 etiquetas y reunió 261 627 textos en seis clases. Comparó una representación basada en la importancia de las palabras (TF-IDF) con vectores que representan oraciones. Reservó el 20 % para evaluar y aplicó SMOTE, una técnica que genera ejemplos de clases poco frecuentes, solo al 80 % destinado al entrenamiento.

### Aporte

Al comparar Naive Bayes, Random Forest, regresión logística, LinearSVC y Claude sin ajuste específico, la autora mostró **qué diferencias quedaban ocultas al observar únicamente el resultado general**.

### Resultados

En «reclamo», la regresión logística con TF-IDF obtuvo 92,88 % de precisión, 80,74 % de exhaustividad y un F1 de 0,8639. Acertó en la mayoría de sus alertas, aunque omitió casi uno de cada cinco reclamos reales.

### Diagrama

**Figura 8. Preparación de las seis clases antes de la comparación**

```mermaid
flowchart TD
    A["261 627 mensajes"]
    A --> B["80 % para entrenar"] --> C["SMOTE y ajuste"]
    A --> D["20 % para evaluar"] --> E["Medición por clase"]
    classDef focus fill:#e8f4ff,stroke:#3274ac,color:#123555
    classDef origin fill:#fff3df,stroke:#b67825,color:#704308
    class A origin
    class C,E focus
```

*Elaboración propia a partir de Diaz Tunjar (2025), metodología y resultados.*

### Conclusiones

La regresión logística y LinearSVC superaron a Claude sin ajuste en esta comparación. El estudio respalda evaluar primero modelos sencillos entrenados con datos del servicio.

### Brecha de mejora

Probar una referencia léxica en las tres clases con idénticos mensajes de prueba.

<div style="break-before: page"></div>

## Lectura 22 · BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding

**Clave de lectura** · Cómo BERT aprende del contexto y se adapta a una tarea

Devlin et al. (2019). [BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding](https://aclanthology.org/N19-1423/). *NAACL-HLT, 4171–4186.*

*Lectura clave. PDF pp. 3–5. Figura 1 y §§3.1–3.2.*

### Contexto

La palabra «banco» puede referirse a un asiento o a una entidad financiera. Para escoger el significado adecuado importan tanto las palabras anteriores como las posteriores. Conseguir ejemplos etiquetados para cada posible uso del lenguaje sería muy costoso.

### Objetivo

Devlin y sus colaboradores buscaron que un modelo aprendiera del contexto en ambas direcciones y pudiera aprovechar ese conocimiento en tareas diferentes.

### Método

Durante el preentrenamiento ocultaron algunas palabras para que el modelo las recuperara a partir del contexto. También le enseñaron a decidir si un fragmento seguía al anterior. En el ajuste fino añadieron una salida específica para cada tarea y actualizaron los parámetros con ejemplos etiquetados.

### Aporte

BERT permite **reutilizar una misma representación del lenguaje**. En clasificación, una señal especial al principio del texto, denominada [CLS], reúne información que la capa de salida utiliza para elegir la categoría.

### Resultados

El artículo informó mejoras en once tareas de procesamiento del lenguaje. En GLUE, un conjunto de pruebas de comprensión, BERT alcanzó 80,5 puntos, una mejora de 7,7 puntos sobre la referencia que citan los autores.

### Diagrama

**Figura 9. Del aprendizaje del lenguaje a la clasificación**

```mermaid
flowchart TD
    A["Textos sin etiquetar"]
    A --> B["Preentrenamiento de BERT"] --> C["Ajuste con ejemplos etiquetados"] --> D["Predicción de una clase"]
    classDef focus fill:#e8f4ff,stroke:#3274ac,color:#123555
    classDef origin fill:#fff3df,stroke:#b67825,color:#704308
    class A origin
    class D focus
```

*Elaboración propia a partir de Devlin et al. (2019), figura 1.*

### Conclusiones

El modelo aprovecha lo aprendido antes de conocer las etiquetas de una aplicación. El desempeño en una tarea nueva se comprueba con ejemplos reservados para esa tarea.

### Brecha de mejora

Evaluar la transferencia al español con textos independientes si se amplía el alcance.

<div style="break-before: page"></div>

## Lectura 28 · A Closer Look at Classification Evaluation Metrics and a Critical Reflection of Common Evaluation Practice

**Clave de lectura** · Por qué dos cálculos de F1 macro pueden dar resultados distintos

Opitz (2024). [A Closer Look at Classification Evaluation Metrics and a Critical Reflection of Common Evaluation Practice](https://doi.org/10.1162/tacl_a_00675). *Transactions of the Association for Computational Linguistics, 12, 820–836.*

*Lectura clave. PDF pp. 5–6. Secciones 4.4 y 4.5, ecuaciones 10 y 11.*

### Contexto

Dos equipos pueden publicar un «F1 macro» diferente a partir de la misma matriz de confusión. La discrepancia puede aparecer al decidir en qué momento se promedian los valores de las clases.

### Objetivo

Opitz estudió qué propiedades tienen las métricas de clasificación y cómo afectan la interpretación de los resultados.

### Método

Examinó cómo cambia cada indicador al modificar los aciertos, los errores y la frecuencia de las clases. En las secciones 4.4 y 4.5 comparó dos maneras de combinar la precisión y la exhaustividad, también llamada recall.

### Aporte

El primer cálculo obtiene **un F1 por clase y promedia esos valores**. El segundo promedia primero las precisiones y las exhaustividades y después combina ambos promedios. Solo el primero permite leer directamente cuánto aporta cada F1 al resultado global.

### Resultados

El artículo recoge que ambas fórmulas pueden diferir hasta en 0,5 en una escala de 0 a 1. Para ilustrarlo, supongamos que una clase alcanza el 100 % de precisión y el 25 % de exhaustividad. En la otra ocurre lo contrario. Cada clase obtiene un F1 de 0,40, pero si se promedian primero las precisiones y las exhaustividades, el resultado sube a 0,625.

### Diagrama

**Figura 10. Dos procedimientos que reciben el nombre de F1 macro**

```mermaid
flowchart TD
    A["Dos clases con los mismos aciertos y errores en ambos cálculos"]
    A --> B["F1 por clase de 0,40 y 0,40"] --> C["Promedio de los F1 = 0,40"]
    A --> D["Precisión y recall medios de 0,625"] --> E["F1 de los promedios = 0,625"]
    classDef focus fill:#e8f4ff,stroke:#3274ac,color:#123555
    classDef origin fill:#fff3df,stroke:#b67825,color:#704308
    class A origin
    class C,E focus
```

*Ejemplo numérico de elaboración propia basado en Opitz (2024), secciones 4.4 y 4.5.*

### Conclusiones

Para interpretar una comparación conviene pedir la fórmula y los resultados por clase. El promedio de los F1 da el mismo peso a cada categoría, aunque una aparezca con mucha mayor frecuencia.

### Brecha de mejora

Fijar el promedio de F1 por clase y documentar clases sin soporte.
