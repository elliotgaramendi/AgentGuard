# Resumen de las presentaciones · Semanas 1 a 14

Guía de lectura basada en las presentaciones del curso. Las aplicaciones a la tesis son propuestas de interpretación, no resultados obtenidos.

## Semana 01 · Encuadre y propuesta

**Presentación:** [Sem01-Encuadre del curso, propuesta de proyecto y panorama de tesis en IA.pdf](<Sem01-Encuadre del curso, propuesta de proyecto y panorama de tesis en IA.pdf>)

La primera clase presenta cómo convertir una idea de inteligencia artificial en un proyecto de investigación. Para ello, el curso plantea una secuencia: identificar un problema concreto, revisar qué se ha estudiado, proponer una solución y explicar cómo se evaluará. Durante el semestre, los laboratorios ayudan a desarrollar esas partes y a mantenerlas conectadas con el documento de tesis.

Una propuesta de investigación necesita precisar **qué problema busca resolver, con qué datos trabajará, qué solución desarrollará y cómo comprobará sus resultados**. La presentación ilustra esta relación con proyectos de ámbitos distintos: monitoreo de señales fisiológicas, detección de derrames, bienestar animal y seguridad. Aunque cambian los problemas y las técnicas, todos necesitan justificar por qué sus datos y su evaluación permiten responder la pregunta planteada.

Los ejemplos también muestran que una cifra alta, por sí sola, no basta para afirmar que un modelo es adecuado. En un caso de detección de derrames, el modelo más rápido reconocía pocos casos reales; por eso, además de la velocidad, era necesario considerar el *recall* o exhaustividad: qué proporción de los derrames logra identificar. En otro estudio, el docente señala que trabajar con pocos animales de un solo lugar limita las conclusiones que pueden extenderse a otras poblaciones. La lección es elegir medidas y comparaciones que respondan al problema y reconocer los límites de los datos.

Al revisar tesis previas, la clase identifica dificultades frecuentes: problemas demasiado amplios, objetivos que no corresponden a las preguntas, datos insuficientes y modelos evaluados sin referencias de comparación. También advierte sobre propuestas técnicamente ambiciosas que no pueden completarse con el tiempo o los recursos disponibles. Para evitarlo, el título, el problema, los objetivos y las hipótesis deben apuntar al mismo resultado, mientras que el método y las métricas deben permitir comprobarlo.

La presentación distingue distintas formas de investigar. La **vía formal** estudia relaciones mediante razonamiento y demostraciones; la **empírica** observa fenómenos y contrasta afirmaciones con datos; y la **tecnológica o de diseño** construye y evalúa una solución para una necesidad. En un proyecto de IA pueden combinarse enfoques: se puede diseñar un artefacto y, después, obtener evidencia sobre su desempeño mediante pruebas. La elección depende de la pregunta y del aporte que se quiere lograr.

Para fundamentar la propuesta, el profesor recomienda explorar investigaciones anteriores en repositorios como RENATI, ALICIA y Cybertesis, así como en fuentes académicas como Scopus y arXiv. El **Lab 1** se orienta a explorar esos recursos; el **Lab 2**, a presentar la propuesta preliminar en un resumen gráfico que muestre el ámbito de aplicación, el alcance de la solución y el resultado esperado.

**Aplicación a nuestra tesis.** Nuestro problema se centra en mensajes que pueden estar dentro del alcance de un asistente, fuera de él o intentar alterar sus instrucciones. La solución propuesta es un clasificador que distinga esas tres categorías. Para evaluar si aporta, necesitaremos datos apropiados y una comparación con modelos de referencia sobre los mismos mensajes de prueba. Además del resultado general, el F1 de cada clase nos ayudará a ver si el modelo funciona de manera desigual entre categorías. La viabilidad dependerá de los datos que podamos usar y del cómputo disponible.

## Semana 02 · Paradigmas y ciencia del diseño

**Presentación:** [Sem02-Paradigmas_de_ciencia_del_diseño_y_experimentación_computacional.pdf](<Sem02-Paradigmas_de_ciencia_del_diseño_y_experimentación_computacional.pdf>)

La segunda clase explica cómo puede producir conocimiento una investigación en ingeniería. Una forma es observar un fenómeno y contrastar una afirmación con datos; otra es diseñar una solución para un problema y estudiar si funciona. Esta última es la **ciencia del diseño**, que considera artefactos como modelos, métodos, arquitecturas o sistemas. Un artefacto aporta conocimiento cuando su construcción y evaluación permiten aprender algo que pueda orientar trabajos posteriores.

Diseñar una solución exige comprender primero el problema y las necesidades de quienes la usarán. Con esa base se construye una propuesta y se evalúa para identificar sus errores y mejorarla. Este proceso puede repetirse varias veces: por ejemplo, una primera versión de un clasificador podría revelar que confunde ataques con mensajes legítimos, lo que motivaría revisar sus datos o su configuración. La evaluación realizada durante esas mejoras se denomina **formativa**; la evaluación **sumativa** examina el desempeño de una versión definida para valorar el resultado alcanzado.

La clase presenta varios marcos para organizar este trabajo. Hevner relaciona el entorno donde existe el problema, el conocimiento previo y el ciclo de construcción y evaluación. Peffers propone actividades que van desde identificar el problema hasta comunicar los resultados. Wieringa distingue los **problemas de diseño**, que preguntan cómo crear o mejorar una solución, de las **preguntas de conocimiento**, que buscan comprender qué sucede o qué efecto tiene una intervención.

La experimentación computacional complementa el diseño porque permite responder preguntas mediante pruebas controladas. Para comparar dos modelos, por ejemplo, debemos definir los datos, las condiciones y las métricas; así podremos interpretar la diferencia observada. El profesor también advierte que no se debe cambiar una hipótesis después de ver los resultados para hacerla coincidir con ellos. Durante el desarrollo se puede mejorar el artefacto, pero la evaluación final requiere criterios claros y una separación adecuada de los datos.

El Lab 3 traslada estas ideas al proyecto propio: identifica el artefacto, la pregunta que se busca responder y la forma de evaluarlo. También relaciona objetivos, preguntas y afirmaciones. Una **proposición** puede describir una característica que se espera lograr al diseñar el artefacto; una **hipótesis** plantea un resultado que se someterá a contraste.

**Aplicación a nuestra tesis.** El artefacto será un clasificador de mensajes. La ciencia del diseño orienta cómo construirlo y justificar sus decisiones; la experimentación computacional permite comparar su desempeño con modelos de referencia. Así, la tesis busca aportar tanto una solución práctica como conocimiento sobre sus capacidades y limitaciones.

## Semana 03 · Planteamiento y formulación

**Presentación:** [Sem03-Situación problemática, formulación.pdf](<Sem03-Situación problemática, formulación.pdf>)

La tercera clase se concentra en construir el capítulo I como un argumento coherente. La **situación problemática** explica qué ocurre, a quién afecta y por qué merece investigarse. Para redactarla, el profesor propone avanzar de lo general a lo específico: presentar el contexto, incorporar evidencia y ejemplos concretos, y terminar con la necesidad que aborda el proyecto. Las fuentes y los datos deben respaldar cada afirmación relevante.

A partir de esa situación se formula el problema como una pregunta. La pregunta general expresa lo que se desea resolver o conocer, mientras que las específicas descomponen el trabajo en partes abordables. Los objetivos responden a esas preguntas: indican qué se hará para obtener una respuesta. Por ello, si una pregunta pide comparar el desempeño de modelos, su objetivo correspondiente debe describir esa comparación y no una actividad diferente.

La **justificación** explica por qué vale la pena realizar el estudio. La teórica presenta el conocimiento que se espera aportar; la práctica describe la solución o utilidad que podría resultar. No basta con decir que un tema es importante: es necesario precisar qué aportaría la investigación y a quién podría servirle. Las hipótesis, cuando corresponden, plantean resultados que se contrastarán con evidencia; las proposiciones pueden expresar lo que se espera lograr al diseñar una solución.

La clase conecta esas ideas con la medición. Un objetivo puede necesitar un **requerimiento**, como que un sistema entregue una categoría, y un **criterio de aceptación**, que indique cómo comprobar que cumple esa función. También puede tener un **criterio de éxito**, que permita valorar el resultado de la investigación mediante una métrica. Por ejemplo, producir una etiqueta válida comprueba una función; comparar el F1 con una referencia permite evaluar el desempeño de la clasificación.

El Lab 4 reúne estos elementos en una matriz de consistencia. Su utilidad es comprobar que las preguntas, objetivos, hipótesis, variables y medidas se relacionan entre sí antes de desarrollar la metodología.

**Aplicación a nuestra tesis.** El problema, los objetivos y las hipótesis deben referirse a las mismas tres categorías de mensajes. El desempeño se evaluará con F1 macro y F1 por clase; la justificación teórica explicará qué aprenderemos de esa clasificación, y la práctica, cómo podría incorporarse el modelo en un asistente.

## Semana 04 · Viabilidad, datos y ética

**Presentación:** [Sem04-Viabilidad, gobernanza de datos y ética de la investigación.pdf](<Sem04-Viabilidad, gobernanza de datos y ética de la investigación.pdf>)

La cuarta clase plantea que una investigación es viable cuando puede realizarse con los datos, el tiempo, el conocimiento y la infraestructura disponibles. Por ello, el alcance no debe definirse suponiendo que más adelante aparecerán los recursos: primero se comprueba qué fuentes existen, si pueden obtenerse, cómo están etiquetadas y cuánto cómputo requiere trabajar con ellas. Si una condición no se cumple, corresponde ajustar el proyecto.

La **gobernanza de datos** consiste en conocer y documentar de dónde procede cada conjunto y qué se puede hacer con él. Una fuente puede ser pública y, aun así, tener condiciones de licencia para su uso o redistribución. También es necesario revisar si contiene información personal y qué medidas corresponden para tratarla. Una matriz por fuente ayuda a registrar su procedencia, formato, acceso y restricciones, de modo que otra persona pueda entender cómo se construyó el corpus.

La clase presenta dos herramientas de documentación. Una *datasheet for datasets* describe el propósito, composición, origen, preparación y posibles usos de un conjunto de datos, junto con sus limitaciones. Una *model card* cumple una función semejante para el modelo: explica cómo fue entrenado y evaluado, para qué se propone y en qué situaciones podría fallar. No basta reportar un único valor global si el desempeño cambia entre grupos o clases relevantes.

El Lab 5 lleva estas decisiones a la práctica: se exploran fuentes candidatas y se documentan sus características, acceso y condiciones; después se describe la infraestructura prevista y se realiza una estimación razonable de recursos. Una estimación es una previsión, y debe actualizarse cuando existan mediciones reales.

**Aplicación a nuestra tesis.** CLINC150 y PIGuard son fuentes candidatas, pero debemos revisar qué registros son útiles y qué licencias aplican a sus fuentes originales. También necesitamos documentar cómo se formó cada clase y planificar el entrenamiento en Colab con recursos realistas.

## Semana 05 · Antecedentes y revisión de literatura

**Presentación:** [Sem05-Antecedentes_bases_teoricas_y_metodologias_de_revision_V1.pdf](<Sem05-Antecedentes_bases_teoricas_y_metodologias_de_revision_V1.pdf>)

La quinta clase explica para qué sirve el marco teórico y cómo construir una revisión de literatura. Los **antecedentes** muestran cómo otros investigadores abordaron problemas relacionados, qué datos y métodos emplearon y qué resultados obtuvieron. Las **bases teóricas** desarrollan los conceptos y principios que ayudan a comprender la solución propuesta; el **marco conceptual** precisa los términos que el lector necesita para interpretar la investigación.

Para que los antecedentes tengan un propósito, no basta enumerar autores. Es necesario agrupar los estudios por temas, identificar relaciones entre sus resultados y explicar qué enseñan para el proyecto. Un mapa de literatura ayuda a visualizar esas relaciones. La matriz conceptual organiza autores y conceptos para observar qué temas aparecen en cada trabajo y dónde podría existir una brecha que merezca estudiarse.

La sesión también compara formas de revisar literatura. La elección depende de la pregunta: una revisión que explora un campo amplio no se organiza exactamente igual que una que responde una pregunta muy delimitada. El marco SALSA resume cuatro actividades habituales: buscar estudios, valorar su pertinencia, sintetizar sus hallazgos y analizarlos. PRISMA, por su parte, es una **guía de reporte**: ayuda a explicar qué se buscó, cómo se seleccionaron los trabajos y cuántos llegaron a cada etapa.

El Lab 6 pide documentar una búsqueda, declarar criterios de inclusión y exclusión, mostrar un flujo con cifras reconstruibles y elaborar una matriz de antecedentes. Las cifras del diagrama deben corresponder a decisiones registradas; un estudio cuyo texto no se recuperó debe distinguirse de uno excluido tras haber sido evaluado.

**Aplicación a nuestra tesis.** La revisión reúne trabajos sobre clasificación de intenciones, consultas fuera del alcance e inyecciones. Al analizarlos buscamos identificar datos, modelos y métricas que orienten nuestra propuesta. En el Lab 6, la selección y su límite de 100 textos priorizados deben interpretarse según el procedimiento efectivamente documentado.

## Semana 06 · Construcción y validación del corpus

**Presentación:** [Sem06-Diseno_y_validacion_del_corpus_de_datos_muestreo_instrumento_d.pdf](<Sem06-Diseno_y_validacion_del_corpus_de_datos_muestreo_instrumento_d.pdf>)

La sexta clase se centra en cómo construir un corpus confiable para entrenar y evaluar un modelo. Un **corpus** es el conjunto de datos organizado para una tarea; en nuestro caso, estará formado por mensajes y sus etiquetas. Su construcción comienza con una definición clara de qué representa cada ejemplo y continúa con la selección de fuentes, preparación, etiquetado, revisión y documentación.

Las etiquetas necesitan reglas comprensibles. Un manual de anotación describe cada categoría, incluye ejemplos y explica cómo resolver casos ambiguos. Parte del etiquetado puede apoyarse en herramientas automáticas, pero sus decisiones deben revisarse. Si participan dos o más personas de forma independiente, se puede medir cuánto coinciden; si solo hay una, se puede documentar la revisión realizada, aunque no calcular acuerdo entre anotadores.

Antes de entrenar conviene explorar el corpus: cuántos ejemplos tiene cada clase, qué fuentes los aportan y si existen registros vacíos, repetidos o con etiquetas contradictorias. Estas comprobaciones ayudan a detectar desbalance y posibles sesgos. Por ejemplo, si todos los ataques vienen de una fuente y las consultas legítimas de otra, un modelo podría aprender diferencias de estilo entre fuentes en lugar de identificar el tipo de mensaje.

Después, los datos se dividen en **entrenamiento**, para ajustar el modelo; **validación**, para tomar decisiones de desarrollo; y **prueba**, para medir el resultado final. Es importante impedir la fuga de información: un duplicado o una variante muy parecida no debería aparecer tanto en entrenamiento como en prueba, porque facilitaría artificialmente la evaluación. El datasheet documenta cómo se realizó el proceso y qué límites conserva el corpus.

El Lab 7 pide describir las fuentes, la preparación, las reglas de etiquetado, los controles de calidad y las particiones. La presentación también analiza ejemplos de otros estudios para mostrar que la disponibilidad de datos y el acuerdo entre anotadores no siempre se reportan de forma suficiente.

**Aplicación a nuestra tesis.** Debemos establecer reglas para las tres clases, comprobar los registros elegibles de CLINC150 y PIGuard, revisar duplicados y documentar las particiones. Si una fuente domina una clase, esa limitación deberá aparecer al interpretar los resultados.

## Semana 07 · Tratamiento basado en ML y robustez

**Presentación:** [Sem07-Diseno_del_tratamiento_basado_en_ML_arquitectura_entrenamiento.pdf](<Sem07-Diseno_del_tratamiento_basado_en_ML_arquitectura_entrenamiento.pdf>)

La séptima clase explica cómo construir y evaluar las **líneas base**, es decir, modelos de referencia con los que se comparará la propuesta. Una comparación útil necesita una tarea común: los modelos deben recibir los mismos conjuntos de datos y evaluarse con las mismas métricas. Sus configuraciones y recursos también deben registrarse para entender las diferencias. Esto permite comprobar cuánto aporta el modelo profundo frente a alternativas más sencillas.

Entrenar un modelo implica tomar decisiones, como los valores de sus hiperparámetros y la semilla que controla componentes aleatorios del proceso. Una sola ejecución puede dar una impresión incompleta si el resultado cambia al repetirla. Por eso, la clase presenta herramientas como varias semillas y el **bootstrap**, que permite estimar la variabilidad de una métrica mediante remuestreo. La elección concreta debe responder a la pregunta y al diseño, sin convertir cada técnica de la presentación en una obligación automática.

La guía **REFORMS** organiza lo que conviene informar en estudios de aprendizaje automático: objetivo, fuentes de datos, particiones, preprocesamiento, modelo, evaluación, resultados y límites. La presentación menciona otras guías para ámbitos específicos, como predicción clínica o imágenes médicas; son ejemplos de cómo el reporte se adapta al dominio y no necesariamente corresponden a nuestra investigación.

Además del desempeño, el profesor muestra otras preguntas posibles: si un componente del modelo aporta algo —mediante una ablación—, si sus probabilidades son confiables —calibración— o cuánto cuesta ejecutarlo. También trata sesgo y explicabilidad. Cada análisis tiene sentido cuando ayuda a responder una pregunta del proyecto y cuando existen datos adecuados para realizarlo.

El Lab 8 solicita un informe sobre las líneas base y su entrenamiento, con registro de configuraciones, semillas y trazas, además de una estimación de la variabilidad mediante bootstrap. El informe debe permitir comprender qué se hizo y cómo se obtuvieron los resultados.

**Aplicación a nuestra tesis.** Podemos usar clasificadores clásicos con TF-IDF como referencias y compararlos con el modelo preentrenado ajustado. Todos deberán resolver la misma tarea de tres clases con la misma prueba. El F1 macro y el F1 por clase permitirán analizar el resultado global y el comportamiento de cada categoría.

## Semana 08 · Fusión y entrenamiento profundo

**Presentación:** [Sem08-Fusion_y_Entrenamiento_DL.pdf](<Sem08-Fusion_y_Entrenamiento_DL.pdf>)

La octava clase presenta estrategias para combinar datos, entrenar modelos profundos y evaluar sus resultados. Gran parte de la presentación se dedica a la **fusión multimodal**, que consiste en aprovechar más de un tipo de información, como imágenes y texto. Estas modalidades pueden combinarse antes de procesarlas, durante el aprendizaje de sus representaciones o después, al reunir las decisiones de modelos independientes. La opción elegida depende de los datos, el problema y los recursos disponibles.

El profesor muestra mecanismos como concatenación, compuertas y atención cruzada. Todos buscan relacionar información, pero lo hacen en momentos o formas diferentes. Por ejemplo, una compuerta puede regular cuánto aporta cada señal, mientras que la atención cruzada permite que una representación considere información de otra. También se presentan arquitecturas en paralelo y en cascada: en esta última, una etapa recibe la salida de otra.

Aunque nuestra tesis trabaja con texto y no necesita fusionar imágenes o audio, la parte de **entrenamiento** sí es directamente útil. En aprendizaje supervisado, el modelo aprende a partir de ejemplos con etiquetas. La transferencia de aprendizaje permite partir de un modelo que ya aprendió representaciones generales; el **ajuste fino** adapta sus parámetros a una tarea concreta. También se describen técnicas como LoRA, que modifican solo una parte reducida de los parámetros, y la destilación, que busca transferir comportamiento de un modelo mayor a otro más pequeño. Son alternativas que se eligen según la necesidad y el cómputo disponible.

La presentación diferencia el ajuste fino de mecanismos como RAG y las bases vectoriales. El ajuste fino modifica el modelo mediante entrenamiento; RAG recupera información externa para utilizarla al generar una respuesta. Son soluciones para necesidades diferentes y no es necesario incorporarlas todas en un mismo proyecto.

Por último, el docente propone evaluar las arquitecturas con líneas base, métricas y pruebas apropiadas. Los ejemplos multimodales consideran, entre otros escenarios, la ausencia de una modalidad o la presencia de ruido. El principio general que podemos rescatar es comprobar si el sistema mantiene su desempeño bajo condiciones relevantes para su uso y declarar los límites de esa evaluación.

**Aplicación a nuestra tesis.** Nuestro alcance es textual. La decisión central será seleccionar un modelo preentrenado adecuado, ajustarlo con mensajes etiquetados y compararlo con referencias sencillas. La presentación ofrece opciones para evaluar ese proceso, pero no exige agregar modalidades ni construir un sistema de agentes.

## Semana 09 · Evaluación y despliegue de proyectos de IA

**Presentación:** [Evaluación y despliegue del desarrollo en IA](Sem09_Reporte_Evaluacion_Despliegue_IA.pdf).

Esta clase parte de una pregunta: **¿qué estamos evaluando?** Un modelo puede evaluarse por su desempeño y su costo; un sistema de software, por características como su funcionamiento o facilidad de uso; y un framework, por su capacidad para orientar un proceso completo. Identificar el objeto evita escoger métricas que no responden a la contribución del proyecto.

Cuando existen varios modelos, la elección puede depender de más de un criterio. Por ejemplo, uno puede alcanzar mayor F1, mientras otro requiere menos memoria. La presentación explica métodos de decisión multicriterio para estudiar estos compromisos y comprobar si la elección cambia cuando se modifican las prioridades. Es una opción útil cuando el proyecto realmente necesita combinar varios criterios; no todos los estudios requieren ese procedimiento.

El profesor también diferencia obtener un buen resultado de poder reproducirlo o utilizar el artefacto. Un repositorio con código, versiones y configuración documentada permite repetir las pruebas. Si el alcance lo requiere, el modelo puede empaquetarse o exponerse mediante una aplicación; el nivel de despliegue debe corresponder al objetivo y a los recursos del proyecto.

Otra parte de la clase se dedica a la **incertidumbre**: una métrica puede variar si cambia la muestra de evaluación o el entrenamiento. El bootstrap ayuda a estimar esa variabilidad mediante remuestreo; la permutación y las simulaciones responden preguntas distintas. Antes de escoger una técnica, debemos precisar qué queremos estimar o comparar.

**Aplicación a nuestra tesis.** Nuestro objeto principal de evaluación es el clasificador. Compararemos su F1 con modelos de referencia y documentaremos las condiciones del experimento. Si medimos tiempo o recursos, serán información adicional; no necesitamos adoptar una selección multicriterio compleja si nuestra pregunta principal se resuelve con el F1.

## Semana 10 · Metodología de investigación

**Presentación:** [Metodología de la investigación](Semana10_Metodologia_Investigacion.pdf).

Esta clase explica cómo convertir los objetivos de una tesis en un procedimiento de investigación. La ciencia del diseño organiza la construcción y validación de un artefacto, mientras que la experimentación permite comparar tratamientos o modelos y examinar sus resultados. Ambas pueden complementarse cuando se diseña una solución y se la evalúa con datos.

La metodología debe precisar **qué se estudiará, qué se hará con ello y cómo se medirá**. Eso incluye la unidad de análisis, las fuentes, el tratamiento, los modelos de comparación, las variables y los indicadores. Una proposición de diseño describe una solución y el efecto que se espera de ella en un contexto; para evaluarla, sus condiciones y resultados esperados deben ser suficientemente claros.

La clase también muestra que una prueba estadística no se elige por costumbre: depende de la pregunta, de si las observaciones están relacionadas y de los supuestos que se puedan sostener. Al reportar una comparación, conviene incluir la medida observada, su incertidumbre y, cuando corresponda, el contraste estadístico y el tamaño de la diferencia.

Un riesgo importante es la **fuga de datos**. Ocurre cuando información que debería estar reservada para la evaluación influye en el entrenamiento o en decisiones del modelo. Por ejemplo, ajustar el procesamiento usando todo el conjunto antes de separarlo puede hacer que la prueba deje de ser independiente. Documentar las particiones y el orden de procesamiento ayuda a prevenirlo.

El Lab 11 reúne la metodología del proyecto: tipo y diseño, unidad de análisis, tratamiento, variables, protocolo experimental y análisis previstos. Su propósito es que otra persona comprenda qué se hará y cómo se responderán las preguntas de investigación.

**Aplicación a nuestra tesis.** La unidad de análisis es el mensaje. El tratamiento es el modelo ajustado para tres categorías y se comparará con referencias sobre los mismos mensajes de prueba. Debemos especificar la preparación de datos y el análisis de F1 sin usar la prueba para escoger la configuración.

## Semana 11 · Análisis estadístico de resultados

**Presentación:** [Análisis estadístico en IA](Semana11_Analisis_Estadistico_IA.pdf).

Esta sesión desarrolla cómo comparar resultados sin quedarse solo con cuál número es mayor. El análisis comienza describiendo los datos y las medidas obtenidas; después, según la pregunta, puede estimar la incertidumbre de la diferencia o realizar un contraste. La **unidad de comparación** importa: un mensaje, una ejecución con una semilla y un conjunto de datos son unidades distintas, y no deben tratarse como si fueran intercambiables.

La clase distingue el análisis de una variable de respuesta, como el F1 macro, de un análisis que considera varias medidas simultáneamente. También presenta pruebas paramétricas y no paramétricas. Su elección depende de la estructura de los datos, de si las comparaciones son pareadas y de sus supuestos; no existe una prueba universal para todos los experimentos de IA.

Además de preguntar si existe evidencia de una diferencia, interesa saber **cuánto difieren los modelos**. Un intervalo de confianza ayuda a expresar la incertidumbre de esa diferencia y una medida de efecto puede ayudar a interpretar su magnitud. El bootstrap genera muestras a partir de los datos disponibles para estimar la variabilidad; debe aplicarse respetando la unidad y el carácter pareado de la comparación cuando corresponda.

La lectura de Demšar trata la comparación de clasificadores en **varios conjuntos de datos**. La clase advierte que, cuando solo se dispone de un conjunto, no se pueden trasladar sus procedimientos sin revisar cómo se generan las observaciones y si son independientes. El Lab 12 organiza un flujo para consolidar, analizar y reportar las comparaciones.

**Aplicación a nuestra tesis.** Como los clasificadores evaluarán los mismos mensajes, debemos conservar sus predicciones emparejadas y elegir un análisis apropiado para comparar F1. No asumiremos que distintas semillas o particiones equivalen automáticamente a datasets independientes.

## Semana 12 · Resultados, discusión y conclusiones

**Presentación:** [Análisis, discusión y conclusiones](Semana12_Analisis_Discusion_Conclusiones.pdf).

La sesión distingue tres partes que responden preguntas diferentes. Los **resultados** muestran qué se observó; la **discusión** interpreta qué significan esos hallazgos y cómo se relacionan con otros estudios; y las **conclusiones** responden a los objetivos de la investigación. Mantener esa diferencia evita repetir los mismos números sin explicar su importancia.

Al presentar resultados, una tabla sirve para consultar valores exactos y una figura puede ayudar a observar distribuciones o comparaciones. En ambos casos, el lector debe saber qué se midió, con qué datos y bajo qué condiciones. Si se establecieron criterios o umbrales antes de evaluar, la decisión debe contrastarse con ellos, incluyendo la incertidumbre cuando corresponda.

La discusión comienza con el hallazgo principal, lo compara con antecedentes pertinentes y propone explicaciones compatibles con la evidencia. Si dos estudios obtienen resultados distintos, puede ser por sus datos, categorías o configuraciones; no debemos atribuir una causa como si estuviera demostrada cuando el diseño no permite comprobarla. También se explican las implicancias prácticas y las limitaciones.

Las conclusiones deben responder a los objetivos con base en lo encontrado, incluso si una hipótesis no se respalda. Las recomendaciones, en cambio, proponen acciones posteriores: por ejemplo, evaluar con otra fuente de datos o estudiar un tipo de error que el experimento no resolvió.

**Aplicación a nuestra tesis.** Presentaremos F1 macro y por clase, y examinaremos las confusiones entre categorías. Luego compararemos los hallazgos con estudios relevantes, teniendo en cuenta las diferencias de corpus y particiones. Las conclusiones dependerán de los resultados reales, no de la mejora que esperamos obtener.

## Semana 13 · Redacción científica y manuscrito

**Presentación:** [Redacción científica con IA](Semana13_Redaccion_Cientifica_IA.pdf).

Esta clase explica cómo organizar el informe de tesis y transformarlo, más adelante, en un manuscrito. Cada capítulo tiene una función: la introducción plantea el problema y los objetivos; el marco teórico presenta el conocimiento previo; la metodología explica el procedimiento; y los resultados y la discusión muestran e interpretan la evidencia. La estructura y el formato finales deben seguir las indicaciones de la institución.

Para un artículo científico, la presentación desarrolla la estructura **IMRyD**: introducción, métodos, resultados y discusión. Un artículo suele ser más breve que una tesis y se concentra en una contribución definida. Adaptarlo no significa copiar todos los capítulos, sino seleccionar la información necesaria para que el lector comprenda la pregunta, pueda valorar el método y entienda los hallazgos.

Las tablas y figuras deben tener una función clara y poder interpretarse con sus títulos, unidades y leyendas. El texto es suficiente para comunicar pocas cifras; una tabla ayuda cuando se necesitan valores exactos y una figura cuando interesa mostrar patrones o distribuciones. Las citas deben respaldar la afirmación a la que se vinculan y permitir localizar la fuente original.

La clase señala que la inteligencia artificial puede apoyar tareas como ordenar ideas, mejorar redacción o resumir fuentes, pero la responsabilidad por el contenido sigue siendo de los autores. Por eso se deben comprobar referencias, cifras y afirmaciones contra los documentos originales, además de declarar el uso de IA cuando lo requieran las normas aplicables.

También se diferencia una **revista** de su editorial y de una base de indexación. Antes de elegir dónde enviar un artículo, conviene revisar que la revista publique investigaciones del tema y verificar sus requisitos, indexación, costos y tiempos en sus fuentes oficiales.

**Aplicación a nuestra tesis.** Mantendremos la coherencia entre capítulos y comprobaremos que cada fuente sustente lo que se afirma. El artículo se preparará después de conocer el formato solicitado y de contar con resultados que comunicar.

## Semana 14 · Publicación y principios FAIR

**Presentación:** [Publicación y repositorios FAIR](Semana14_Publicacion_Repositorios_FAIR.pdf).

La última presentación explica cómo hacer que una investigación pueda encontrarse, consultarse y reutilizarse. Una publicación puede incluir el artículo y, cuando sea posible, los materiales que respaldan sus resultados: código, datos, modelos y documentación. La forma de compartirlos depende de sus licencias y de las condiciones de privacidad y acceso.

Los principios **FAIR** proponen que los recursos sean localizables, accesibles, interoperables y reutilizables. En términos prácticos, esto significa describirlos con metadatos, proporcionar una vía clara de acceso, usar formatos adecuados y explicar las condiciones de uso. Accesible no significa necesariamente que todos los datos deban ser públicos: puede existir acceso condicionado cuando hay restricciones justificadas.

Un identificador persistente, como un DOI, ayuda a localizar y citar una publicación o una versión de un artefacto. Repositorios como Zenodo pueden archivar código y otros materiales; ORCID ayuda a distinguir la identidad de los investigadores. La presentación también describe preprints, que son versiones difundidas antes o al margen de la publicación definitiva; su uso debe considerar las políticas de la revista elegida.

Para favorecer la reproducibilidad, el proyecto debe indicar qué datos se usaron, cómo preparar el entorno, qué versiones y semillas se emplearon y cómo ejecutar el análisis. También debe incluir licencias y evitar publicar credenciales o datos personales. La presentación propone un laboratorio de publicación de artefactos; su alcance y obligatoriedad se revisarán cuando corresponda esa semana.

**Aplicación a nuestra tesis.** Organizaremos el código y las instrucciones para que el experimento pueda repetirse, respetando las condiciones de cada dataset. Para las tareas pesadas se prevé Google Colab con GPU T4, sujeto a disponibilidad; registraremos la configuración y los recursos que realmente se utilicen.
