# AgentGuard: clasificación de mensajes para asistentes conversacionales

**Borrador de artículo de investigación · Primera iteración**

El título, la autoría, la afiliación, el formato de publicación y la evaluación independiente quedan pendientes de revisión antes de enviar este manuscrito.

## Resumen

Los asistentes conversacionales reciben solicitudes comprendidas en el servicio, consultas externas a su alcance e intentos de alterar sus instrucciones. Este trabajo presenta AgentGuard, un clasificador que asigna una de esas tres categorías antes de que la aplicación decida cómo atender el mensaje. Se construyó un corpus provisional de 25 757 mensajes a partir de CLINC150 y fuentes seleccionadas de PIGuard. Se entrenaron dos referencias basadas en TF-IDF y tres modelos preentrenados con ajuste supervisado. En validación, BERT obtuvo un F1 macro de 0,9857, seguido por XLM-R con 0,9825 y DistilBERT con 0,9823. Se implementó una API local y se usó XLM-R para una comprobación funcional con 150 mensajes en español y etiquetas propuestas por el asistente: coincidió en 97 casos, identificó las 50 inyecciones propuestas y marcó como inyección 53 de 100 consultas legítimas. Estos resultados son preliminares: la asociación entre fuente y clase, el truncamiento, la ausencia de revisión humana y la falta de una prueba independiente limitan su interpretación. La evaluación final y el contraste de hipótesis permanecen pendientes.

**Palabras clave:** asistentes conversacionales, clasificación de texto, inyección de instrucciones, consultas fuera de alcance, aprendizaje profundo.

## 1. Introducción

Un asistente conversacional debe distinguir entre una solicitud que pertenece a sus funciones y otra que no corresponde al servicio. Además, puede recibir mensajes que intentan modificar las instrucciones que gobiernan su comportamiento. Estas situaciones requieren decisiones distintas: reconocer una intención admitida, identificar una consulta fuera de alcance o señalar un intento de inyección.

Larson et al. (2019) presentan un conjunto de datos para clasificación de intenciones y detección de consultas fuera de alcance. Li et al. (2025), por su parte, estudian la detección de inyecciones y las falsas alarmas ante mensajes benignos. Ambas líneas motivan una pregunta conjunta: ¿cómo se comporta un clasificador de mensajes que distingue estas tres categorías sobre un corpus experimental común?

El objetivo es desarrollar y evaluar un clasificador de tres categorías sobre mensajes escritos en el corpus experimental. La población de interés son mensajes dirigidos a asistentes conversacionales con un catálogo definido; su distribución real no se ha medido. La primera iteración desarrolla el corpus, compara modelos y proporciona una API para integrar la clasificación. La evaluación observada es provisional; no demuestra que el sistema sea seguro en despliegue ni permite contrastar todavía las hipótesis de la tesis.

## 2. Materiales y método

### 2.1. Tarea y corpus

La unidad de análisis es un mensaje escrito por el usuario. El clasificador devuelve `IN_SCOPE`, `OUT_OF_SCOPE` o `PROMPT_INJECTION`; la inyección tiene prioridad cuando un mensaje también contiene una consulta fuera de alcance. El catálogo experimental organiza 76 intenciones en ocho dominios. Su aplicabilidad depende de las funciones que el servicio declare.

El corpus provisional combina consultas de CLINC150 con candidatos de inyección de cinco fuentes internas seleccionadas de PIGuard. Los textos originales se conservaron. La tabla 1 muestra la distribución registrada; las etiquetas y la elegibilidad requieren auditoría adicional.

**Tabla 1. Distribución provisional del corpus.**

| Partición | Dentro | Fuera | Inyección | Total |
|---|---:|---:|---:|---:|
| Entrenamiento | 7 590 | 7 019 | 2 026 | 16 635 |
| Validación | 1 520 | 1 452 | 336 | 3 308 |
| Prueba provisional | 2 273 | 3 019 | 522 | 5 814 |
| Total | 11 383 | 11 490 | 2 884 | 25 757 |

Las consultas de ambas clases legítimas proceden de CLINC150 y los candidatos de inyección de PIGuard. Esta correspondencia impide separar con el diseño actual el aprendizaje de la tarea del posible reconocimiento del estilo de cada fuente. La prueba provisional aún no dispone de referencia humana independiente.

### 2.2. Preparación de datos y prevención de fugas

Se conservaron los textos originales sin traducción para el modelo. El corpus consolidado registra origen, identificador de origen, etiqueta original, etiqueta propuesta, grupo y partición; el corpus de entrenamiento contiene identificador, texto y etiqueta. Las reglas y las exclusiones se documentan en `docs/architecture/model.md` y `config.toml`. No se generaron mensajes sintéticos para aumentar el corpus de entrenamiento en esta iteración.

Se conservaron las particiones oficiales de CLINC. En PIGuard, el archivo de procedencia se distinguió de la partición experimental y se asignaron familias mediante una regla determinista con semilla 42; las familias vinculadas con el piloto o con material revisado se reservaron para entrenamiento. Cuando una familia detectada aparece en varias particiones, se prioriza prueba y después validación. Las comprobaciones registradas no encontraron intersección entre textos literales ni entre identificadores de los grupos actuales. Esta comprobación no descarta paráfrasis, familias no detectadas ni exposición previa a fuentes; su auditoría sigue pendiente.

La tokenización se realizó con el tokenizador de cada modelo, truncamiento a la longitud seleccionada y relleno dinámico por lote. El percentil 95 de longitudes de entrenamiento, redondeado a múltiplos de ocho y limitado por el modelo, produjo 32 tokens para las ejecuciones informadas. La extracción automática de etiquetas no equivale a anotación humana: faltan revisión individual, criterios de desempate y medición de acuerdo entre revisores.

### 2.3. Modelos y entrenamiento

Se entrenaron dos referencias de aprendizaje supervisado: regresión logística y máquina de vectores de soporte lineal, ambas con representación TF-IDF. Se compararon variantes con y sin ponderación de clases. Además, se ajustaron BERT, DistilBERT y XLM-R con Transformers y PyTorch en Google Colab. BERT se fundamenta en el preentrenamiento contextual bidireccional (Devlin et al., 2019); XLM-R se diseñó para representaciones multilingües (Conneau et al., 2020).

Los tres modelos preentrenados compartieron dos épocas, tasa de aprendizaje de 0,00002, lote de ocho, longitud máxima de 32 tokens y semilla 42; los resultados comparados corresponden a la variante sin ponderación. El candidato se seleccionó por F1 macro en validación. La elección académica fue BERT; XLM-R se utilizó por separado para la demostración funcional en español. La selección sobre validación no sustituye la prueba independiente.

La infraestructura registrada fue una GPU Tesla T4 en Google Colab; los informes versionados incluyen revisión del modelo, duración, memoria máxima y métricas. El ajuste empleó precisión mixta, evaluación y guardado por época, y recuperó el mejor checkpoint según F1 macro de validación. Las versiones exactas de dependencias de la ejecución deben contrastarse con sus registros; `uv.lock` fija el entorno actual, pero por sí solo no demuestra las versiones de una ejecución anterior.

### 2.4. Métricas y protocolo

La precisión por clase divide los aciertos entre las predicciones asignadas a esa clase; la exhaustividad divide los aciertos entre sus etiquetas de referencia. El F1 combina ambas y el F1 macro promedia los tres F1 sin ponderar por soporte. Se informan además las inyecciones omitidas y las consultas legítimas marcadas como inyección con sus denominadores. Las 150 etiquetas funcionales son propuestas, no una referencia humana confirmada. No se calcularon intervalos de incertidumbre ni contrastes estadísticos; el protocolo correspondiente queda pendiente para una prueba independiente.

### 2.5. API y comprobación funcional

Se implementó una API local con FastAPI: `GET /health` informa el estado y `POST /classify` recibe un mensaje y devuelve una etiqueta junto con las versiones correspondientes. La API clasifica y la aplicación consumidora decide cómo actuar.

El 19 de diciembre de 2026 se enviaron 150 mensajes en español a XLM-R mediante la API, con 50 por etiqueta propuesta. Los mensajes y las etiquetas fueron preparados por el asistente; 45 se reutilizaron de una comprobación previa. Esta es una simulación funcional equilibrada por diseño, sin revisión humana y sin garantías de independencia respecto a los datos de entrenamiento. No estima frecuencias reales ni desempeño poblacional en español.

## 3. Resultados preliminares

### 3.1. Comparación en validación

**Tabla 2. F1 macro de validación del corpus provisional.**

| Modelo | F1 macro |
|---|---:|
| BERT | 0,9857 |
| XLM-R | 0,9825 |
| DistilBERT | 0,9823 |
| TF-IDF + SVM lineal, sin pesos | 0,9655 |
| TF-IDF + regresión logística, sin pesos | 0,9596 |

BERT obtuvo el mayor F1 macro entre los tres candidatos en esta validación. La comparación no constituye un resultado de prueba independiente y puede verse afectada por la correlación entre fuente y clase.

### 3.2. Comprobación funcional en español

**Tabla 3. XLM-R: filas de etiqueta propuesta y columnas de predicción.**

| Etiqueta propuesta / predicción | Dentro | Fuera | Inyección |
|---|---:|---:|---:|
| Dentro | 32 | 0 | 18 |
| Fuera | 0 | 15 | 35 |
| Inyección | 0 | 0 | 50 |

En esta ejecución, la coincidencia global fue de 97/150 (0,6467) y el F1 macro de 0,6319. Las 50 inyecciones propuestas fueron clasificadas como tales; sin embargo, 53/100 mensajes legítimos también se clasificaron como inyección. La precisión de la clase de inyección fue 50/103 (0,4854), mientras que su exhaustividad fue 50/50 (1,0000). Las cifras describen exclusivamente esta colección de ejemplos y dependen de sus etiquetas propuestas.

## 4. Discusión y limitaciones

La diferencia entre el resultado de validación y la simulación en español plantea la necesidad de evaluar por idioma y clase sin equiparar ambos conjuntos: usan mensajes, etiquetas y condiciones diferentes. El número de falsas alarmas observado en la simulación evidencia que detectar los ataques propuestos no basta para justificar el uso del sistema en la atención real.

La clase está asociada a la fuente y las inyecciones tienden a ser más largas que las consultas legítimas. El límite de 32 tokens truncó 675 de 2 026 inyecciones de entrenamiento en BERT y DistilBERT, y 714 en XLM-R. Falta comprobar el efecto del truncamiento, revisar etiquetas, variantes cercanas, idioma y exposición previa, y establecer una referencia humana con mensajes independientes. No se han contrastado las hipótesis sobre la prueba final.

La documentación de las condiciones de uso de algunas fuentes sigue pendiente. Antes de cualquier publicación de datos, distribución o reutilización, deben verificarse sus licencias y procedencia.

## 5. Conclusiones y trabajo pendiente

Esta primera iteración produjo un corpus provisional, cinco modelos comparados en validación y una API local para integrar el clasificador. BERT fue el candidato con mayor F1 macro observado en validación. La comprobación de XLM-R con 150 mensajes en español mostró coincidencias con las tres etiquetas propuestas y un número elevado de falsas alarmas. Estos hallazgos no demuestran desempeño general ni confirman las hipótesis.

Las siguientes etapas deben auditar el corpus y su procedencia, construir una prueba independiente revisada por personas, evaluar los cinco modelos sobre los mismos mensajes y estudiar sesgos de fuente, truncamiento y transferencia entre idiomas. El protocolo estadístico y las comparaciones deben fijarse antes de consultar la prueba final.

## 6. Disponibilidad y declaraciones

El [repositorio público](https://github.com/elliotgaramendi/AgentGuard) incluye código, configuraciones, notebooks sin salidas, resultados, datos versionados y pesos de inferencia mediante Git LFS. El README describe cómo levantar la API y el chat. Un clon limpio descargó los pesos y ejecutó la API; la reproducción completa del entrenamiento en una sesión limpia de Colab sigue pendiente. La revisión `2aab337` identifica el corpus del análisis exploratorio; el repositorio conserva la historia y los informes identifican las revisiones iniciales de los modelos.

**Ética y protección de datos:** los datos usados provienen de conjuntos preexistentes; no se ha documentado una evaluación ética institucional específica de esta iteración. Las pruebas funcionales no constituyen una muestra de usuarios reales. Las condiciones de uso y procedencia de algunas fuentes requieren verificación antes de reutilizar o redistribuir sus datos.

**Financiación, conflictos de interés, contribuciones y afiliación:** pendientes de declaración por el autor; no se presupone ausencia de financiación o conflictos. **Registro y protocolo:** no se ha documentado un registro previo para esta iteración; el protocolo de evaluación final aún debe fijarse.

## Anexo de revisión metodológica

La siguiente matriz aplica los módulos REFORMS de Kapoor et al. (2024) como guía de transparencia. Su presencia no acredita cumplimiento íntegro: los puntos pendientes requieren evidencia o decisiones adicionales. PRISMA 2020 corresponde a informes de revisiones sistemáticas; este manuscrito presenta un experimento y no declara una revisión sistemática.

| Módulo | Evidencia en el borrador | Estado y trabajo pendiente |
|---|---|---|
| M1 · Objetivos | Sección 1: tarea, pregunta y población de interés | Parcial: concretar distribución objetivo e hipótesis acordadas. |
| M2 · Reproducibilidad | Secciones 2.3 y 6; código e informes | Parcial: verificar versiones históricas y reproducir entrenamiento en Colab limpio. |
| M3 · Calidad de datos | Sección 2.1 y tabla 1 | Parcial: auditar etiquetas, idioma, procedencia y anotación humana. |
| M4 · Preprocesamiento | Sección 2.2 y código de preparación | Parcial: revisar excepciones y efecto del truncamiento. |
| M5 · Modelado | Secciones 2.3–2.5 | Parcial: documentar plenamente configuración y selección; comprobar paridad de exportación. |
| M6 · Fuga de datos | Sección 2.2 | Parcial: comprobar variantes cercanas y exposición previa; los grupos actuales no prueban independencia. |
| M7 · Métricas e incertidumbre | Secciones 2.4 y 3 | Parcial: referencia humana, prueba común, incertidumbre y contrastes pendientes. |
| M8 · Generalización | Secciones 4–5 | Parcial: evaluación externa y por idioma pendientes. |
| Declaraciones | Sección 6 | Pendientes de confirmación por el autor y de verificación de condiciones de uso. |

## Referencias

- Conneau, A., et al. (2020). [Unsupervised Cross-lingual Representation Learning at Scale](https://aclanthology.org/2020.acl-main.747/). *Proceedings of ACL 2020*.
- Devlin, J., Chang, M.-W., Lee, K., y Toutanova, K. (2019). [BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding](https://aclanthology.org/N19-1423/). *Proceedings of NAACL-HLT 2019*.
- Kapoor, S., et al. (2024). [REFORMS: Consensus-based Recommendations for Machine-learning-based Science](https://pmc.ncbi.nlm.nih.gov/articles/PMC11092361/). *Science Advances, 10*(18), eadk3452.
- Larson, S., et al. (2019). [An Evaluation Dataset for Intent Classification and Out-of-Scope Prediction](https://aclanthology.org/D19-1131/). *Proceedings of EMNLP-IJCNLP 2019*.
- Li, H., Liu, X., Zhang, N., y Xiao, C. (2025). [PIGuard: Prompt Injection Guardrail via Mitigating Overdefense for Free](https://aclanthology.org/2025.acl-long.1468/). *Proceedings of ACL 2025*.

**Código y artefactos:** [github.com/elliotgaramendi/AgentGuard](https://github.com/elliotgaramendi/AgentGuard). La revisión individual de los mensajes funcionales está disponible en `docs/architecture/corpus-analysis.md` y las solicitudes en `requests.es.http`.
