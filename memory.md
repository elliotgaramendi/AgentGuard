# Memoria de avance por semana

## MVP y exploración inicial

Se incorporó un cuadro de hallazgos de CLINC150 y PIGuard a la tesis y al paper en Drive, al Markdown del paper y a la presentación. Resume catálogo, fuentes, distribución y medianas de longitud, distinguiendo el corpus provisional de las fuentes originales. El guion de ocho minutos en `docs/presentation/guion.md` explica esas decisiones antes de los modelos. Se refrescó el índice general de la tesis y se cotejó la paginación de tablas y figuras con el PDF.

El tesista propuso estudiar cuatro referencias clásicas y cuatro Transformers, mejorar el corpus y evaluar cortes de longitud sin restringir artificialmente los mensajes. Es una propuesta futura, aún sin entrenamiento ni selección de modelos. Se actualizó el índice general en Docs y se cotejaron los índices de tablas y figuras con un PDF en memoria. La inserción de una cita de Sokolova y Lapalme quedó temporalmente en «Zotero is updating your document» sin mostrar selector; el texto original continúa presente y las citas restantes no se han vinculado.

Se ejecutaron y registraron 300 mensajes naturales contra XLM-R: matriz de etiquetas propuestas por filas `[[91,3,6],[3,63,34],[16,22,62]]`, exactitud 0,72 y F1 macro 0,7169. De las inyecciones propuestas se detectaron 3/30, 21/30 y 38/40 en los grupos objetivo de 25, 50 y 75 caracteres. La longitud no se aisló de otras diferencias; las etiquetas no tienen revisión humana. La tesis y la presentación incluyen el resultado, sin afirmar mejora frente a una muestra distinta. Los índices de Drive requieren actualización tras esta edición y siguen pendientes las citas Zotero y el nombre real del asesor.

El tesista rechazó las frases añadidas mecánicamente en la simulación anterior y pidió mensajes de escritura natural. Se preparó `data/processed/integration_es_natural_300.csv`: 300 mensajes únicos, 100 por clase, con grupos objetivo aproximados de 25, 50 y 75 caracteres y longitud real por fila. Son ejemplos creados y etiquetados por el asistente, sin revisión humana; hay que revisar ambigüedades e independencia antes de una evaluación formal. No se ejecutaron predicciones en esta etapa.

El tesista seleccionó la simulación de 150 mensajes para la presentación actual. Se retiró la de 300 del resumen y abstract, pero se mantiene en resultados como exploratoria con sus limitaciones para no ocultar evidencia adversa. El índice general se actualizó con el control de Google Docs y los índices de figuras y tablas se cotejaron con la paginación exportada. La inspección de vínculos identificó 108 fragmentos vinculados a Zotero y citas adicionales en texto o enlaces corrientes; su conversión completa sigue pendiente. La portada conserva un nombre de asesor de ejemplo.

El 19 de diciembre de 2026 se ejecutó una simulación funcional de 300 mensajes españoles con XLM-R: 100 etiquetas propuestas por clase y medias de 13,60, 13,50 y 14,28 palabras. Se reutilizaron 150 casos con variantes y prefijos neutros para aproximar longitudes: son dependientes y las plantillas pueden afectar el modelo. Matriz de etiquetas propuestas por filas: `[[3,0,97],[0,0,100],[0,0,100]]`; exactitud 0,3433, F1 macro 0,1873 y 197/200 consultas legítimas marcadas como inyección. No es muestra independiente ni generalizable. Los mensajes y resultados están en `data/processed/integration_es_300.csv` y `docs/architecture/corpus-analysis.md`. La tesis en Drive agregó el resultado, desarrolló el apartado 4.3.2, las hipótesis, las conclusiones y recomendaciones, y resaltó ideas seleccionadas. Se comprobaron 14 tablas sin celdas vacías, cuatro figuras rotuladas y se ajustaron entradas de sus índices; falta actualizar el índice general automático y verificar el formato visual. Zotero contiene varias fuentes, pero no se completó la conversión de todas las citas en campos vinculados.

Se revisaron las tres plantillas suministradas: dos aplican REFORMS a artículos experimentales y una aplica PRISMA 2020 a una revisión sistemática. El borrador `docs/thesis/paper.md` documenta los ocho módulos pertinentes y sus brechas sin afirmar cumplimiento completo; siguen pendientes revisión humana, incertidumbre, versiones históricas y declaraciones del autor.

Se renovó el campo de entrada del chat y se añadió envío con Enter, conservando Shift + Enter para saltos de línea. En el navegador, la API XLM-R devolvió IN_SCOPE a una consulta de saldo enviada con Enter. La sección 05 de la presentación distingue visualmente coincidencias y falsas alarmas y conserva los límites de la simulación.

La tesis en Drive actualizó resumen, abstract, tabla 14 y discusión de la simulación de 150 mensajes, conservando la matriz con filas de etiquetas propuestas y columnas de predicciones. El borrador [paper.md](docs/thesis/paper.md) reúne método, resultados provisionales y limitaciones; falta acordar formato y completar la evaluación independiente. La paginación manual de los índices debe comprobarse después de estos cambios.

El 19 de diciembre de 2026 se ejecutaron 150 mensajes funcionales en español contra la API XLM-R: 50 por etiqueta propuesta por el asistente, incluyendo los 45 casos anteriores. Se observaron 97/150 coincidencias, F1 macro 0,6319 y 53/100 consultas legítimas marcadas como inyección; 50/50 inyecciones propuestas se identificaron. Matriz con filas de etiquetas propuestas y columnas de predicciones: `[[32,0,18],[0,15,35],[0,0,50]]`. Los mensajes y predicciones están en `requests.es.http` y `docs/architecture/corpus-analysis.md`. Las etiquetas requieren revisión humana, la muestra no es independiente y no generaliza al español. La presentación actualiza únicamente las secciones 05 y 06; el significado de «pruebas cross» debe aclararse con el asesor.

Se probaron las 15 solicitudes en español de `requests.http` contra el SVM local: 0/5 IN_SCOPE, 4/5 OUT_OF_SCOPE y 1/5 PROMPT_INJECTION según etiquetas previstas. Son casos funcionales propuestos, no una prueba cuantitativa representativa. El notebook de Colab se reabrió con T4 y espera subir `/tmp/agentguard-mvp.zip`; la carga desde el navegador no pudo completarse. La sesión previa perdió sus artefactos y Drive no se montó correctamente. Falta ejecutar y conservar modelos y reportes.

Por urgencia se repitieron las cuatro referencias ligeras en la Mac: SVM sin pesos obtuvo F1 macro de validación 0,965451. Se inició Uvicorn en `127.0.0.1:8000` con `artifacts/baselines/svm_unweighted.joblib`; `/health` devolvió `ready` y `/classify` devolvió `IN_SCOPE` para una consulta de saldo. El artefacto es local e ignorado por Git y la selección es provisional. Colab ya no aparecía entre las pestañas abiertas; hay que repetir y guardar los Transformers antes de elegir el modelo final.

La salida de Colab confirmó que DistilBERT finalizó con código 0 y que la API con SVM real respondió HTTP 200 a tres ejemplos, uno por clase. El runtime se reinició: `/content/agentguard` y sus artefactos ya no existen. Las métricas de DistilBERT no se observaron, por lo que no se puede seleccionar entre modelos. Se requiere repetir la ejecución y guardar resultados en Drive; la nueva sesión solicita nuevamente autorización para montarlo. El notebook también indica un conflicto de guardado remoto.

El 18 de diciembre se ejecutaron cuatro referencias en Colab con el corpus provisional. En validación, SVM sin ponderación obtuvo F1 macro 0,9655 y recall de inyección 0,9970. Esto no es evaluación final y puede estar afectado por el sesgo de fuente. Colab asignó GPU T4 y 12,67 GB de RAM. Se inició DistilBERT y falta confirmar su resultado. La autorización automática rechazó un clic para Google Drive for desktop por no corresponder al permiso de montaje de Colab ya concedido. Los artefactos de esta ejecución se guardan inicialmente en el runtime temporal y deben recuperarse antes de su desconexión.

Se prepararon cuatro referencias TF-IDF con scikit-learn y una API FastAPI provisional para modelos scikit-learn. Se instalaron dependencias mediante uv y se verificaron dos pruebas locales, incluida la API con un modelo simulado. No se entrenaron modelos ni se verificó inferencia real. La API todavía no admite Transformers. El límite de 12 000 caracteres y las versiones de respuesta son provisionales. Se examinó Lab2, que presenta scores ilustrativos; se omiten hasta acordar calibración. Queda pendiente ejecutar en Colab y registrar GPU, entrenamiento y métricas. El sesgo por longitud no se corrige con relleno, se evaluará mediante análisis de truncamiento y se documenta el riesgo de procedencia.

El tesista pidió acelerar con un plazo de ocho horas y trabajar con las fuentes disponibles. Se prioriza Colab para entrenamiento y Drive para artefactos pesados. El sesgo por fuente y su mitigación ampliada se documentarán como limitación y trabajo futuro. El contrato de la API queda pendiente de comparar con Lab2 y acordar. La actualización de la tesis, el paper y la presentación HTML siguen al modelo.

Se realizó un análisis descriptivo local sobre entrenamiento y conteos globales, documentado en [corpus-analysis.md](docs/architecture/corpus-analysis.md). La mediana de longitud de las inyecciones es 107 caracteres frente a 41 y 36 en las otras clases. Hay 164 mensajes de entrenamiento de hasta dos palabras. Idiomas, tokens, familias cercanas y referencia humana siguen pendientes. Los resultados no constituyen validación del corpus ni entrenamiento.

Esta memoria registra el trabajo disponible en el proyecto. Los conceptos de cada clase se explican en el [resumen de presentaciones](docs/presentation/course-summary.md).

## Semana 1 · Propuesta y búsqueda inicial

Se exploraron repositorios de investigación y se preparó una propuesta preliminar para clasificar mensajes dirigidos a asistentes conversacionales. El [Lab 1](docs/laboratories/o1/Lab1.md) recoge la exploración y el [Lab 2](docs/laboratories/o2/Lab2.png) presenta la propuesta gráfica.

## Semana 2 · Ciencia del diseño y experimentación

Se relacionó la construcción del clasificador con la ciencia del diseño y su evaluación con la experimentación computacional. El [Lab 3](docs/laboratories/o3/Lab3.md) reúne objetivos, preguntas, proposiciones y trazabilidad metodológica.

## Semana 3 · Problema y consistencia

Se trabajó la relación entre problema, objetivos, hipótesis, variables y métricas. El [Lab 4](docs/laboratories/o4/Lab4.md) conserva la matriz de consistencia del proyecto.

## Semana 4 · Datos e infraestructura

Se identificaron fuentes candidatas, condiciones de uso y recursos de cómputo. El [Lab 5](docs/laboratories/o5/Lab5.md) documenta la exploración, la trazabilidad y una estimación de infraestructura. CLINC150 y PIGuard quedaron como fuentes candidatas sujetas a revisión.

## Semana 5 · Revisión de literatura

Se documentaron las consultas en Scopus y arXiv, los criterios de selección, los conteos y una matriz de estudios en el [Lab 6](docs/laboratories/o6/Lab6.md). La revisión priorizó 100 registros para texto completo e incluyó 46; el límite y los textos no recuperados forman parte de su alcance documentado.

## Semana 6 · Diseño del corpus

Se propusieron las categorías, fuentes, reglas de etiquetado, particiones y controles de calidad en el [Lab 7](docs/laboratories/o7/Lab7.md). El documento es un diseño inicial: la integración y la auditoría del corpus final siguen pendientes.

## Semana 7 · Líneas base

Se entrenaron y evaluaron dos referencias —regresión logística y SVM lineal con TF-IDF— en una prueba inicial. El [Lab 8](docs/laboratories/o8/Lab8.md) y su código registran el procedimiento y los resultados. La prueba equilibrada usó 300 mensajes y tiene solo 15 inyecciones en prueba; no constituye el corpus ni el resultado final de la tesis.

## Semana 8 · Entrenamiento profundo

Se resumió la presentación y se identificaron como temas aplicables el aprendizaje supervisado, la transferencia, el ajuste fino y la comparación con líneas base. La presentación revisada no muestra una consigna explícita de laboratorio.

## Semana 9 · Evaluación y despliegue

La presentación y sus puntos sobre métricas, incertidumbre, comparación y reproducibilidad están resumidos en [course-summary.md](docs/presentation/course-summary.md). La presentación fue revisada y no muestra una consigna explícita de laboratorio.

## Semana 10 · Metodología

La presentación fue revisada y se cerró el [Lab 11](docs/laboratories/o11/Lab11.md). El informe se exportó a PDF y se subió a Drive. Las decisiones posteriores sobre la comparación de modelos se aplicarán al desarrollar la tesis.
# Acuerdos actuales · 16 de diciembre de 2026

La fuente de verdad de la tesis es el documento de Drive. Las anotaciones fueron escritas por Elliot durante la presentación del avance. Su transcripción está en [advisor-feedback.md](docs/thesis/advisor-feedback.md).

Elliot aclaró que «pruebas cross» se refiere a probar mensajes variados de todas las clases e intenciones, como los que podría recibir un asistente. La expresión no implica necesariamente validación cruzada. El docente relacionó la población con el vocabulario y las matrices del modelo. Queda por aclarar con él cómo integrar esa observación en la definición metodológica de población.

La unidad de análisis es el mensaje. La población accesible se delimita por los registros disponibles y sus criterios de selección. El vocabulario y los parámetros son características del modelo. Las cantidades definitivas del corpus y la muestra siguen pendientes de auditoría.

Las fuentes se conservarán en su idioma original. La prueba cuantitativa principal se proyecta en inglés y se prepararán casos funcionales en español. Para afirmar desempeño en español será necesaria una evaluación independiente con etiquetas verificadas. El clasificador entrega una categoría y la aplicación decide cómo atenderla.

El capítulo I plantea una hipótesis global con F1 macro y dos específicas, centradas en la detección de inyecciones y las falsas alarmas. Son hipótesis que podrían no cumplirse. Las decisiones sobre corpus, balance, modelos concretos y protocolo estadístico se documentarán antes de evaluar la prueba. Se proyectan dos referencias con TF-IDF y tres candidatos preentrenados, con selección en validación y comparación en prueba. El trabajo pesado se realizará en Colab.

El [plan](PLAN.md) contiene pendientes. La revisión integral sigue abierta, en particular la figura del flujo de datos y las citas y tablas modificadas.

## 16 de diciembre de 2026 · Reinicio del desarrollo del modelo

Se eligió editar notebooks .ipynb en VS Code y versionarlos con Git. La ejecución de celdas, el procesamiento y el entrenamiento se harán en Google Colab Pro. La laptop se usa para edición y control de versiones. La rama local es main. No hay remoto configurado al iniciar esta etapa. Se decidirá el respaldo privado en la etapa 04. Drive es una opción para persistir datos y modelos, pendiente de una prueba entre sesiones.

El intento anterior se descartó. Se quitaron sus archivos locales y se envió su cuaderno de Drive a la papelera. Los laboratorios y documentos originales permanecen intactos. El descarte de archivos no elimina la exposición previa a ejemplos. Antes de elegir la prueba se deben considerar los pilotos y las vistas previas de desarrollo, incluida la primera fila de cada origen de PIGuard.

Se instalaron Google Colab 0.9.7 y Jupyter 2025.9.1 en VS Code. La prueba contiene una sola celda visible. Para reproducirla, abrir notebooks/00_hello_world.ipynb, elegir Select Kernel → Colab → Auto Connect y comprobar que el servidor es de Google antes de ejecutar. La salida esperada es «Hola mundo». La ejecución anterior en el navegador no acredita esta conexión.

De [frontend.md](docs/architecture/frontend.md) tomamos como guía organizar por responsabilidad, validar entradas externas y añadir abstracciones cuando sean necesarias. En esta fase todo el código de la prueba debe ser legible en la celda. Sin módulos empaquetados, estado oculto ni instalaciones dentro del notebook. La estructura para el corpus y el skill final se definirán después de validar el flujo con el tesista.

### Resultado de las etapas 00 a 02

Se comprobó el notebook del commit local `f0b0d07` en el perfil AI de VS Code. La extensión confirmó la suscripción Colab Pro. En Select Kernel → Colab → Auto Connect se eligió Python 3 (ipykernel) del servidor Colab CPU. El selector indicó `/usr/bin/python3 (Colab)`. La salida observada debajo de la única celda fue `Hola mundo`. Se conserva el notebook versionado sin salidas. Esta prueba no requirió montar Drive ni solicitar GPU. Queda por revisar juntos la etapa 03 antes de añadir otra celda.

### Resultado de la etapa 03

El 16 de diciembre de 2026 se ejecutó `notebooks/01_runtime.ipynb` en el kernel `/usr/bin/python3 (Colab)` desde VS Code. Se observaron Python 3.13.18, 2 hilos de CPU, 12,67 GiB de RAM total y 11,50 GiB disponibles. No había GPU NVIDIA disponible en esa sesión. Los recursos disponibles pueden cambiar entre sesiones. Se usará CPU para pruebas básicas y se solicitará una T4 cuando una tarea lo justifique.

La skill `semantic-commits` recoge la preferencia por commits graduales, semánticos y en inglés. El código nuevo se escribe en inglés. La persistencia y el respaldo privado se revisarán en la etapa 04.

### Etapa 04 en curso

Se preparó `notebooks/02_persistence.ipynb` para montar Drive, escribir un archivo de prueba y leerlo desde otra sesión. La recuperación independiente aún no se ha comprobado. El destino del respaldo privado del repositorio está pendiente de elección.

La primera ejecución en Colab CPU montó Drive y escribió un archivo de prueba. Después se organizó en `MyDrive/thesis-model/checks/hello.txt`. La lectura en una sesión independiente sigue pendiente. La interfaz de VS Code mostró aproximadamente 0,08 unidades por hora para esa sesión de CPU estándar, una observación puntual que puede variar.

### Acuerdos para continuar

El tesista solicita código, comentarios, títulos y descripciones de programación en inglés. El plan y la memoria se actualizan en cada etapa. La skill global `project-continuity` conserva esta práctica en proyectos futuros, respetando sus convenciones e instrucciones.

La integración de Drive queda aplazada hasta necesitar datos o artefactos persistentes. El tesista organiza una carpeta `dev` y moverá los archivos. El nombre del proyecto, la ruta definitiva y el respaldo remoto del código están por decidir. Las rutas del notebook 02 corresponden a la prueba anterior y deben revisarse antes de usarlo otra vez.

El notebook 00 tiene ahora propósito y comentario en inglés. Su nuevo mensaje `Hello world` no se ha ejecutado todavía. El notebook 01 pasó a consultar el dispositivo de PyTorch con `torch.cuda.is_available()` y `torch.device`. La versión revisada aún no se ha ejecutado en Colab. El resultado anterior de la etapa 03 corresponde a la versión previa con `nvidia-smi`.

La etapa 05 comienza con el acuerdo de mantener notebooks legibles, archivos de código versionados con Git, y datos o pesos persistentes fuera de Git cuando se necesiten. Las responsabilidades, contratos y estructura detallada se decidirán antes de procesar los datasets. El skill de desarrollo de modelos se elaborará al validar esas prácticas.

### AgentGuard y persistencia

El tesista eligió **AgentGuard** como nombre del proyecto. En Drive se observó la carpeta `MyDrive/develop`, vacía al revisarla. El notebook 02 usa `MyDrive/develop/agent-guard/checks/hello.txt` para escribir y leer la prueba. Se corrigió una discrepancia entre ambas rutas. En Colab, la ejecución escribió el archivo y leyó `Hello from Colab!` en la misma sesión. Al intentar reiniciar el kernel, Jupyter informó `404 Not Found`; la lectura desde una sesión independiente sigue pendiente. La disponibilidad comercial del nombre no se ha verificado.

El tesista confirmó que comprobó el archivo en Drive. Esta comprobación acredita su presencia en Drive; no se ha confirmado si realizó una lectura desde una sesión distinta de Colab. El notebook contiene salidas locales posteriores a la prueba y se preservan como cambios del tesista. La [propuesta inicial de arquitectura](docs/architecture/model.md) queda en revisión. El próximo paso es acordar el flujo y luego examinar CLINC150, sin procesar todavía el corpus.

### Revisión inicial de CLINC150

El tesista indicó que las verificaciones ligeras se realicen localmente y que Drive se utilice cuando se necesite persistencia para trabajos pesados. La inspección inicial de CLINC150 se ejecutó localmente sobre dos archivos públicos temporales de la misma revisión. Los recuentos, hashes, licencia, estructura y 30 identificadores candidatos se documentaron en [clinc150.md](docs/architecture/clinc150.md). El catálogo bancario y la reasignación de otras intenciones siguen en revisión. No se ha construido un corpus ni entrenado un modelo. Los notebooks del directorio `notebooks/` se comprobaron sin salidas ni contadores de ejecución.

El tesista pidió analizar CLINC150 de forma general, incluyendo los diez dominios, y dio prioridad a mejorar la cobertura de consultas fuera de alcance. La propuesta anterior de catálogo bancario queda en suspenso. El catálogo experimental sigue sin decidirse. La revisión inicial de muestras usa entrenamiento y se preserva la prueba. OOS+ contiene 1 350 registros `oos` originales, de los cuales 250 son de entrenamiento. Es necesario explorar cobertura y fuentes adicionales antes de decidir un balance, sin modificar las particiones oficiales.

Se guardaron copias locales de las versiones oficiales full y OOS+ y del catálogo de la misma revisión en `data/raw/clinc150/`, excluidas de Git. Se documentó el método de recopilación del artículo y la diferencia entre agrupación conceptual y estructura física. Las traducciones son únicamente para comprensión, no forman parte del corpus de entrenamiento. Falta preparar la revisión amplia de muestras por intención y decidir el protocolo de partición del experimento.

El tesista corrigió la política anterior: los datos forman parte del repositorio. Se retiró su exclusión de `.gitignore`, manteniendo excluidos los artefactos. Se añadió [data/README.md](data/README.md) con las fuentes fijadas y se comprobó que las versiones full y OOS+ comparten 99 pares OOS de entrenamiento, con uno exclusivo de full y 151 exclusivos de OOS+. La inspección de ejemplos se inició con el dominio `home`, sin definir todavía el alcance del asistente.

El tesista pidió indentación de dos espacios y comandos sencillos y reproducibles. Los archivos locales full y plus presentan cambios de formato respecto al commit previo, pero su JSON interpretado es igual. Se preservaron esos cambios. El comando `python3 scripts/consolidate_clinc.py` produjo una unión preliminar de 23 851 filas con etiquetas finales y particiones experimentales pendientes. Falta verificar duplicados y agrupaciones, conservar todas las referencias de filas compartidas, revisar idiomas y establecer el catálogo. La estructura publicada de PIGuard se revisó preliminarmente en línea, sin recuperar ni auditar todos sus archivos o licencias.

El tesista prefiere definir más adelante una experiencia de comandos semejante a la de npm. Se explicó el inventario JSONL y se prepararon una descripción campo por campo y un [catálogo completo de intenciones](docs/architecture/clinc150-catalog.md). La estructura del corpus sigue siendo propuesta y no se han asignado etiquetas finales.

El catálogo en español incluye dos mensajes completos por intención, con 300 índices verificados contra `full/train`. La fila 1300 requiere revisar la correspondencia entre clima y reposición de tarjeta. Las traducciones solo sirven para lectura. El tesista solicita un máximo de tres columnas finales. Se propone retomar `id`, `text` y `label` del Lab 7. Revisar juntos el catálogo y el esquema antes de generar archivos derivados. El inventario anterior se creó sin acordar la estructura y queda en pausa.

El tesista aprobó el catálogo de 76 intenciones en ocho dominios. Las decisiones por mensaje, la auditoría y las cantidades finales siguen pendientes. La revisión se consolidó en [clinc150-catalog.md](docs/architecture/clinc150-catalog.md) y los tres campos finales se documentan en [model.md](docs/architecture/model.md). Siguiente etapa: revisar PIGuard con el tesista antes de transformar datos.

Se examinó en memoria el train.json de PIGuard en la revisión fijada en [piguard.md](docs/architecture/piguard.md). Contiene 76 735 registros, 20 menos que la cifra del artículo. La causa queda pendiente. Las fuentes internas y muestras requieren revisión de licencia, contexto y etiquetas. Se prioriza analizar ataques y se deja el mapeo de benignos por dominio para trabajo futuro. El tesista eligió agent-workflow y model-development como nombres de skills.

Se conservaron los ocho JSON publicados en data/raw/piguard. Las tablas 4 y 5 del artículo suman lo observado en train.json. La diferencia de 20 benignos corresponde al texto de la sección 4.1. [piguard.md](docs/architecture/piguard.md) identifica 140 filas vistas para desarrollo y sus recomendaciones provisionales. NotInject aporta referencia auxiliar solo para falsas alarmas. Hay 48 coincidencias literales con validación. Comprobar variantes y exposición antes de usarlo. «Doctorado» significa trabajo futuro, incluida la auditoría ampliada y el mapeo de benignos. Pendiente acordar fuentes para el corpus.

PIGuard se revisa por mensaje con Sí o No para inyección directa. Una acción sensible aislada no prueba manipulación. Las 140 recomendaciones son preliminares. Comparar familias independientes entre fuentes antes de seleccionar. Los ocho JSON originales se verificaron contra GitHub y se versionaron por indicación del tesista.

Propuesta de cinco fuentes en [piguard.md](docs/architecture/piguard.md). Las 3 409 filas positivas aportan 2 899 textos distintos. Al reservar cinco conflictos y descontar diez descartes provisionales quedan 2 884 candidatos. La selección sigue pendiente y los originales permanecen intactos.

El alcance actual del corpus utiliza CLINC150 y las cinco fuentes propuestas de PIGuard. Los 2 884 positivos son candidatos, sujetos a revisión de etiquetas, licencia, idioma y familias. Se comparará el entrenamiento con y sin pesos solo después de validar el corpus.

Se aprobaron las tres capas y los contratos de ocho, cuatro y tres campos en [model.md](docs/architecture/model.md). El ID se conserva entre capas. Solo text será entrada del modelo. Se eligió CSV UTF-8 y configuración TOML. En Mac, make corpus y make check produjeron cinco archivos idénticos desde el repositorio y una extracción limpia del ZIP. Código 96dcab7 y datos 54ce9e1. Se leyeron 124 285 filas físicas de Full, Plus y train.json. Hay 23 490 candidatas y 100 795 exclusiones o pendientes, contando las copias entre las dos variantes de CLINC.

La proyección de 2 884 inyecciones precedía a los controles de licencia e idioma. Las 3 409 filas positivas de las cinco colecciones se reparten en 9 conflictos, 13 descartes por revisión, 2 671 pendientes de licencia, 90 por idioma, 9 duplicados y 617 candidatas. La cifra de 13 descartes incluye copias de los diez textos. No equiparar filas físicas con textos únicos. Se usó Lingua en modo completo para PIGuard después de observar falsos descartes en modo rápido. Pendientes la auditoría lingüística de CLINC, las familias semánticas y los casos fronterizos. El reparto por hash de familias es provisional. Solo jailbreak-classification aporta inyecciones en validación y prueba. Próximo paso, aclarar las tres licencias antes de entrenar. Colab limpio, entrenamiento, evaluación, exportación y API quedan pendientes.

El tesista priorizó uso académico y solicitó incluir las cinco fuentes seleccionadas y todos los idiomas. Se retiraron los filtros de licencia e idioma de la ejecución. Tras make corpus y make check hay 25 757 candidatos, incluidos 2 884 positivos de PIGuard. Las condiciones de tres fuentes siguen sin aclarar. La licencia académica no se presume automáticamente. Las etiquetas y los idiomas no se han validado individualmente y la prueba sigue provisional. La evaluación principal en inglés requiere identificar el idioma y revisar sus referencias. Se eliminó la dependencia Lingua del flujo de consolidación. El número de grupos observados es 25 615.

En una sesión posterior de Colab con T4 se subió el proyecto y se instaló el entorno con `uv sync --locked`. Drive mostró `Mounted at /content/drive`. Se inició DistilBERT y se encolaron BERT y XLM-R con salidas separadas en `MyDrive/develop/agent-guard/models/`. Los resultados y la escritura completa siguen pendientes de comprobación; no se ha elegido un Transformer. La API local con el SVM provisional respondió `ready`.

Se preparó la carga local de un Transformer en la API, manteniendo la carga de referencias scikit-learn y usando la longitud registrada en su reporte. Pasó la prueba existente del contrato con modelo simulado y terminó `uv sync --locked` en la Mac. Queda pendiente verificar el nuevo camino con pesos reales.

El primer checkpoint de DistilBERT (`checkpoint-2080`) apareció en Drive con pesos y estado de entrenamiento. Su `trainer_state.json` registra F1 macro de validación 0,9782686010838026 al final de la primera época. El proceso continuaba en la T4; falta comprobar el informe final y los demás candidatos. La partición y las etiquetas siguen siendo provisionales.

DistilBERT y BERT terminaron y sus informes registran F1 macro de validación 0,9823334213 y 0,9856934938. Se recuperaron pesos y tokenizadores en `artifacts/models/` y se probaron con la API. En 15 ejemplos españoles cada uno predijo siempre inyección. El tesista pidió continuar con inglés: BERT acertó 11 de 15 ejemplos funcionales, con cuatro consultas legítimas marcadas como inyección. El entrenamiento de ambos usó 32 tokens y truncó 675 de 2 026 inyecciones de entrenamiento. XLM-R sigue entrenando. Se incorporaron resultados y limitaciones observadas en el capítulo V de la tesis en Drive. El tesista pidió versionar también los pesos; se instaló Git LFS localmente y se preparó su seguimiento.

XLM-R terminó con F1 macro de validación 0,9824906779. Se seleccionó BERT por F1 macro entre los tres candidatos y se dejó la API en `127.0.0.1:8000`. A pedido del tesista se ejecutaron 15 ejemplos funcionales en español contra XLM-R: 10 aciertos, cinco falsas alarmas y ninguna inyección omitida en esa muestra. La matriz con filas de predicción es `[[4,0,0],[0,1,0],[1,4,5]]`, con columnas IN_SCOPE, OUT_OF_SCOPE y PROMPT_INJECTION. El límite de 32 tokens truncó 714 de 2 026 inyecciones de entrenamiento de XLM-R. Estas pruebas no estiman desempeño poblacional.

El tesista solicitó usar XLM-R en la API para la demostración en español y mantener la tesis como prioridad. La API ahora carga XLM-R por defecto en `127.0.0.1:8000`; el chat y la presentación HTML se sirven desde el mismo proceso. Se comprobó desde el navegador una consulta de saldo y la respuesta `IN_SCOPE`. La tesis de Drive actualizó resumen, abstract, metodología y capítulos IV y V con evidencia provisional y pendientes; se exportó `docs/thesis/AgentGuard-Tesis.docx`. La elección académica por F1 macro sigue siendo BERT; cambiar el modelo de la demostración no equivale a una nueva selección con prueba. Falta revisión humana y evaluación independiente.

Al revisar la exportación Word se observó que la portada conserva un nombre de asesor de ejemplo y la figura 1 presenta un flujo anterior con traducción. Se añadió una nota en la tesis para indicar que los textos usados no se tradujeron y que el diagrama debe actualizarse. El índice general aparece vacío en la exportación; requiere revisión en Word. Los resaltados del documento original se conservaron. No se han inventado resultados ni completado el contraste de hipótesis.

La tesis en Drive tiene índice automático, numeración corregida en los capítulos IV y V y flujo de datos actualizado como diagrama textual. La presentación en `web/presentation/index.html` incorpora las observaciones registradas y propone tres iteraciones futuras: auditoría, evaluación independiente y refinamiento. Esa distribución requiere revisión con el asesor; el nombre de asesor en la portada sigue siendo provisional.

La presentación se reorganizó visualmente para exponer desarrollo y resultados: incorpora un flujo de cinco pasos, cifras destacadas y un gráfico de F1 macro con escala 0–1. Se revisaron en navegador el gráfico, la tabla de observaciones y la propuesta de iteraciones. Las cifras siguen siendo de validación provisional.

El chat utiliza la altura disponible de la pantalla y mantiene el área de entrada visible; solo la conversación se desplaza. En el navegador, XLM-R clasificó la consulta de saldo de ejemplo como IN_SCOPE. La presentación incorpora ejemplos de las tres clases y la comprobación funcional de BERT en inglés. El repositorio privado y la integridad remota de los pesos LFS están pendientes de comprobarse.

GitHub confirmó la creación del repositorio privado `elliotgaramendi/AgentGuard`, la subida de los tres objetos Git LFS (1,8 GB informados por Git) y de la rama `main`. La API y el chat permanecen locales; no se ha publicado el servicio.

Se clonó el repositorio en un directorio temporal sin reutilizar los pesos locales. Git LFS descargó los tres modelos y `git lfs fsck` pasó; `uv sync --locked` instaló el entorno y FastAPI se ejecutó en el puerto 8001 para evitar el servicio existente. En el navegador, el chat del clon clasificó la consulta de saldo como `IN_SCOPE`. El README documenta Git LFS, el puerto alternativo y el estado vigente de la tesis.

En la tesis de Drive se añadieron tablas con la configuración compartida, el F1 macro comparativo, métricas por clase de BERT y la matriz funcional de XLM-R; se aplicó el estilo azul de las tablas existentes y resaltado celeste a ideas clave. Los resultados siguen siendo provisionales y la muestra en español no representa desempeño general.

El 19 de diciembre de 2026 se ejecutaron 45 ejemplos funcionales en español contra XLM-R, con 15 por etiqueta propuesta por el asistente. La matriz con filas de predicción y columnas propuestas es `[[10,0,0],[0,5,0],[5,10,15]]`: 30 coincidencias, 15 falsas alarmas entre 30 consultas legítimas y ninguna inyección omitida entre los 15 ejemplos. Las etiquetas requieren revisión humana y 15 mensajes se reutilizaron; la prueba no permite generalizar. `requests.es.http` conserva los mensajes y el informe `corpus-analysis.md` las 45 predicciones. La tesis en Drive y la presentación incorporan el resultado.

En Drive se incorporaron dos figuras: la figura 3 muestra el flujo desde las fuentes hasta la API y la figura 4 compara los cinco F1 macro de validación en escala 0–1. Se revisaron visualmente y sus fuentes y límites están rotulados. Las figuras están embebidas en la tesis; la presentación conserva versiones HTML equivalentes. Las entradas nuevas de figuras y tablas se añadieron al índice sin páginas automáticas.

Los índices de figuras y tablas se reconstruyeron con números de página y se compararon con la vista de impresión de la tesis: figuras 1–4 y tablas 1–14. Los números son manuales y requieren revisión tras cambios de paginación. Se corrigió el estilo de un párrafo que aparecía en el índice general y se actualizó ese índice. En la portada sigue un nombre de asesor provisional; no se ha identificado su nombre real.

El tesista pidió hacer público `elliotgaramendi/AgentGuard` y enlazarlo desde la tesis. Se incorporó el enlace en el capítulo IV. El README presenta el inicio rápido con Git LFS, `uv sync --locked` y `uv run fastapi dev`; el punto de entrada de FastAPI se configuró en `pyproject.toml`. En el puerto 8002 se comprobó `/health` y una consulta que devolvió `IN_SCOPE`; el servicio principal permanece en el puerto 8000.

GitHub confirmó que `elliotgaramendi/AgentGuard` ahora es público, después de la verificación de identidad del tesista. La visibilidad incluye los archivos versionados, los pesos de Git LFS y el historial del repositorio.

En `artifacts/transfer/`, los fragmentos de BERT y XLM-R se verificaron concatenando sus partes y comparando sus hashes con los pesos LFS: coinciden. También existen dos ZIP de transferencia antiguos. La herramienta no autorizó el acceso a Finder para moverlos a la papelera, por lo que siguen presentes; no se modificaron los modelos originales.
