# Plan de trabajo

## Ruta completa del MVP

Avance técnico provisional: código de referencias y API scikit-learn preparado y prueba local con modelo simulado aprobada. Ejecución en Colab, Transformers, selección, exportación real y evaluación siguen pendientes. El contrato definitivo requiere decisión sobre los scores ilustrados en Lab2.

Actualización: las cuatro referencias se ejecutaron en Colab y sus métricas de validación se registran en [corpus-analysis.md](docs/architecture/corpus-analysis.md). DistilBERT terminó con código 0, pero sus métricas y artefactos temporales no se recuperaron antes del reinicio del runtime. La API respondió a tres casos usando el SVM entrenado; falta repetir y conservar los artefactos, comparar los Transformers y probar el modelo seleccionado. La referencia humana y la auditoría permanecen pendientes.

Por urgencia se reconstruyeron las referencias ligeras localmente y se inició la API en `127.0.0.1:8000` con SVM sin pesos, la mejor referencia en validación. `GET /health` devolvió `ready` y `POST /classify` clasificó una consulta de saldo como `IN_SCOPE`. Es una selección provisional; faltan los tres Transformers y la evaluación independiente.

Se añadieron 15 consultas funcionales en español en `requests.http`. El SVM acertó 5 de 15 etiquetas esperadas: 0/5 incluidas, 4/5 fuera de alcance y 1/5 inyecciones. Es una muestra pequeña creada para integración, sin valor para estimar desempeño general. La carga del proyecto al nuevo runtime de Colab quedó pendiente por el selector de archivos; ningún nuevo Transformer se ha guardado.

Actualización de ejecución: el proyecto se cargó en Colab con T4 y Drive se montó correctamente. Se inició DistilBERT y se dejaron BERT y XLM-R en cola, con checkpoints y resultados previstos en `MyDrive/develop/agent-guard/models/`. La finalización y la integridad de cada modelo aún deben comprobarse. La API local continúa usando el SVM provisional.

La API también admite un directorio Transformer local con `model/` y el `report.json` de entrenamiento en su carpeta superior; recupera de este último la longitud de truncamiento usada en validación. El contrato existente se probó con un modelo simulado. Falta comprobar la carga y las predicciones con un Transformer real.

En el checkpoint 2080 de DistilBERT se observó F1 macro de validación 0,9782686011 tras la primera época. El checkpoint contiene pesos y estado de entrenamiento en Drive. Es una medida intermedia sobre el corpus provisional, no el resultado de prueba ni una selección final.

DistilBERT y BERT finalizaron en la T4 y sus modelos e informes están en Drive y en `artifacts/models/`. Sus F1 macro de validación fueron 0,9823 y 0,9857, respectivamente. La API local cargó ambos modelos. BERT acertó 11 de 15 ejemplos funcionales en inglés y marcó cuatro consultas legítimas como inyección; tanto BERT como DistilBERT marcaron todos los 15 ejemplos anteriores en español como inyección. Los ejemplos no son una prueba representativa. El límite de 32 tokens truncó 675 de 2 026 inyecciones de entrenamiento. XLM-R sigue en curso y la elección definitiva permanece pendiente.

XLM-R terminó con F1 macro de validación 0,9825. BERT se seleccionó entre los tres candidatos por su F1 macro de 0,9857 y está cargado en la API local. En 15 ejemplos funcionales en español, XLM-R acertó 10 y marcó cinco consultas legítimas como inyección; su entrenamiento truncó 714 de 2 026 inyecciones con el límite de 32 tokens. Los cinco modelos, sus reportes y los pesos están en `artifacts/`, con los pesos grandes versionados mediante Git LFS. Sigue pendiente la prueba independiente revisada y la auditoría del corpus.

Por decisión del tesista, la API carga XLM-R por defecto para la demostración en español; BERT conserva la selección académica por validación. Se crearon dos interfaces HTML locales: la presentación en `web/presentation/` y el chat en `web/chat/`. El chat se probó con la API real. Se actualizaron el resumen, abstract y capítulos de desarrollo y resultados en la tesis de Drive y se exportó una copia Word; siguen pendientes la referencia humana, el contraste de hipótesis y la evaluación independiente.

Plazo indicado por el tesista: ocho horas. El alcance se ajustará a los recursos y al tiempo efectivamente disponibles. No se anticipan resultados ni se considera validada la prueba antes de su revisión.

1. **Exploración y calidad.** Analizar el entrenamiento, fuentes, longitudes, clases, idioma y duplicados. Resultados iniciales en [corpus-analysis.md](docs/architecture/corpus-analysis.md). Registrar sesgo por fuente y posponer su mitigación ampliada.
2. **Corpus y particiones.** Usar CLINC150 y PIGuard disponibles. Revisar mensajes ambiguos y exposición previa, conservar particiones oficiales y grupos. Documentar la referencia humana y congelar el corpus. Comparar ponderación solo con entrenamiento, sin exigir equilibrio artificial.
3. **Protocolo.** Fijar versiones, semillas, métricas, selección y contraste antes de consultar la prueba. Dos referencias TF-IDF y tres candidatos preentrenados son el diseño previsto. Seleccionar candidato por F1 macro en validación, desempatar por recall de inyección y latencia.
4. **Referencias.** Ejecutar regresión logística y SVM con TF-IDF, con y sin pesos, en Colab CPU o local si una medición lo permite. Ajustar vocabulario solo en entrenamiento.
5. **Transformers.** Usar Colab Pro, verificar GPU y memoria. Medir tokens, truncamiento y recursos. Entrenar DistilBERT, BERT y XLM-R según disponibilidad, comparando ponderación cuando sea viable. Guardar configuraciones y avances privados en Drive.
6. **Selección.** Comparar en validación con los mismos datos. Registrar métricas, latencia y recursos. Congelar modelo y protocolo.
7. **Evaluación.** Evaluar cinco modelos con la misma prueba revisada, matrices con filas de predicciones y columnas reales, métricas por clase, falsas alarmas e inyecciones omitidas. Documentar incertidumbre y limitaciones. Probar integración en español sin generalizar desempeño.
8. **Exportación.** Empaquetar modelo, preprocesamiento, etiquetas y versiones. Verificar paridad tras recargar.
9. **API.** Implementar FastAPI con health y classify, carga única, límites de entrada y sin registro de mensajes. Decidir el contrato de salida con el tesista tras revisar Lab2. Probar localmente y mantener el servicio privado.
10. **Reproducción y pruebas.** Comprobar integridad de particiones, métricas, serialización y contrato. Documentar ejecución limpia en Colab y prueba local de la API.
11. **Investigación posterior.** Actualizar tesis con evidencia observada, preparar paper y presentación HTML. Dejar para trabajo futuro fuentes más diversas, análisis ampliado de sesgos y dominios adicionales. La interfaz de chat queda fuera del MVP.

## Tesis

- La tesis y el paper de Drive, la presentación y `docs/presentation/guion.md` incluyen una síntesis de los hallazgos de CLINC150 y PIGuard. Se actualizaron el índice general y las páginas de tablas y figuras en la tesis.
- Se refrescó el índice general y se cotejaron las páginas de las 14 tablas y cuatro figuras con el PDF de Drive. El intento de insertar una cita con Zotero quedó en espera sin abrir el selector; las citas pendientes siguen sin vincular.
- Propuesta para iteraciones siguientes: evaluar cuatro referencias clásicas y cuatro Transformers sobre un corpus revisado, con longitudes y fuentes diversas, cortes por longitud y particiones independientes; las arquitecturas concretas y el protocolo quedan por decidir.
- Una nueva simulación con 300 mensajes de redacción natural se incorporó a la tesis y presentación: 216 coincidencias, 38/100 inyecciones omitidas y 3/30 inyecciones cortas detectadas. Las etiquetas necesitan revisión y los grupos no aíslan la longitud. Actualizar los índices de Drive tras la última edición.
- Se prepararon 300 mensajes funcionales en español, sin prefijos de relleno, en `data/processed/integration_es_natural_300.csv`: 30, 30 y 40 por clase para objetivos aproximados de 25, 50 y 75 caracteres. Las etiquetas propuestas requieren revisión; la ejecución del modelo está pendiente.
- El tesista eligió la simulación de 150 mensajes como comprobación principal. La de 300 queda identificada como exploratoria, con sus limitaciones, en resultados. El índice general se actualizó en Google Docs; las páginas de 14 tablas y cuatro figuras se cotejaron con PDF. Restan citas textuales o con enlaces comunes por vincular mediante Zotero y revisar el nombre del asesor.
- La tesis en Drive desarrolla métricas, hipótesis y conclusiones, e incorpora una simulación funcional de 300 mensajes dependientes y etiquetados por el asistente. Revisar el índice general automático y completar la vinculación de citas con Zotero; no se han confirmado las hipótesis.
- El borrador `docs/thesis/paper.md` se amplió con los módulos REFORMS de las plantillas suministradas y una matriz de pendientes. PRISMA corresponde a revisiones sistemáticas y no se declara aplicable a este artículo experimental.
- El chat admite Enter para enviar y Shift + Enter para una línea nueva; se comprobó una consulta real con XLM-R. La sección 05 destaca coincidencias y falsas alarmas de las 150 pruebas.
- La tesis de Drive incorpora las 150 pruebas en resumen, abstract y tabla 14; los índices de páginas deben volver a comprobarse tras la edición. Hay un borrador del artículo en [paper.md](docs/thesis/paper.md), pendiente de formato y evaluación independiente.
- La presentación actualiza la simulación funcional de XLM-R a 150 mensajes españoles con etiquetas propuestas: 97 coincidencias y 53 falsas alarmas entre 100 consultas legítimas. Falta revisión humana; no constituye prueba independiente ni confirma el significado de «cross».
- La presentación HTML resume los resultados observados, las observaciones registradas y una propuesta para las tres iteraciones siguientes. La auditoría y la prueba independiente siguen pendientes.
- La presentación incluye un flujo de desarrollo, cifras del corpus y un gráfico de validación en escala 0–1; su lectura en navegador se revisó para la exposición.
- La presentación y el chat local se actualizaron para la primera iteración. El repositorio privado `elliotgaramendi/AgentGuard` recibió la rama `main` y tres objetos Git LFS.
- Un clon limpio descargó los tres modelos desde GitHub y pasó `git lfs fsck`. Se ejecutaron `uv sync --locked` y la API en el puerto 8001; el chat clasificó la consulta de saldo como `IN_SCOPE`.
- La API XLM-R se probó con 45 casos funcionales en español: 15 por etiqueta propuesta, con 30 coincidencias y 15 falsas alarmas entre 30 consultas legítimas. Las etiquetas requieren revisión humana; no es una prueba independiente.
- La tesis en Drive incorpora la figura 3 del flujo de desarrollo y la figura 4 de F1 macro en validación, con la paleta de las tablas. La presentación identifica las figuras correspondientes.
- Los índices de las cuatro figuras y catorce tablas se contrastaron con la vista de impresión de Drive y muestran sus páginas. Son entradas manuales: deben revisarse si cambia la paginación. La portada aún requiere el nombre del asesor.
- El README incluye un inicio rápido con `uv sync --locked` y `uv run fastapi dev`; el arranque y una solicitud real se verificaron en el puerto 8002. Se añadió el enlace de GitHub al capítulo IV de la tesis.
- A solicitud del tesista, el repositorio `elliotgaramendi/AgentGuard` pasó a ser público. Su código, datos versionados, pesos LFS e historial son visibles en GitHub.
- [ ] Revisar con el docente las hipótesis propuestas y la relación entre el vocabulario del modelo y la población de mensajes.
- [ ] Actualizar la figura 1 del capítulo III cuando se decida el flujo práctico y revisar las figuras existentes por referencias a la traducción.
- [ ] Revisar en Drive las citas y la presentación de las tablas y figuras modificadas.
- [ ] Fijar el protocolo estadístico antes de consultar la prueba final, justificando comparaciones, incertidumbre y multiplicidad.
- [ ] Sustituir los recuentos y decisiones pendientes cuando el corpus haya sido auditado.

## Modelo

### Ruta de trabajo

Avanzar una etapa por vez. Explicar el objetivo y el cambio antes de ejecutarlo, mostrar la evidencia y registrar la decisión en [memory.md](memory.md). Revisar juntos el resultado antes de continuar. La lista de investigación posterior queda en espera.

| Etapa | Estado | Evidencia para cerrar |
|---|---|---|
| 00 · Entorno | Completada | VS Code para editar, Git local para versionar y Colab Pro para ejecutar |
| 01 · Conexión | Completada | VS Code muestra un kernel remoto de Colab seleccionado |
| 02 · Prueba mínima | Completada | El notebook [00_hello_world.ipynb](notebooks/00_hello_world.ipynb) ejecutó su celda en Colab. La salida original fue `Hola mundo`, después se cambió a `Hello world` |
| 03 · Recursos | Completada | Registrar en Google las versiones, la RAM y el acelerador disponibles |
| 04 · Persistencia | En curso | Escritura y lectura en la misma sesión observadas y archivo comprobado por el tesista en Drive. Falta lectura desde una sesión independiente y respaldo privado del código |
| 05 · Arquitectura | Completada | [model.md](docs/architecture/model.md) documenta tres capas, contratos de 8/4/3 campos, código y comandos. |
| 06 · Catálogo | Completada | [CLINC150](docs/architecture/clinc150-catalog.md) con 76 intenciones y ocho dominios. |
| 07 · Consolidación inicial | Completada en Mac | Código 96dcab7 y datos 54ce9e1. Dos ejecuciones reproducen cinco CSV idénticos. |
| 08 · Cobertura | En curso | Revisar muestras, idioma y etiquetas de las cinco fuentes de [PIGuard](docs/architecture/piguard.md). Las condiciones de tres fuentes siguen sin aclarar. |
| 09 · Auditoría | Pendiente | Revisar idioma, etiquetas, ambigüedades, conflictos, familias cercanas y exposición al piloto. Separar NotInject y verificar el flujo de cantidades. |
| 10 · Referencia humana | Pendiente | Anotar prueba sin predicciones. Registrar revisor, dudas y desacuerdos. Incluir tres clases, límites de alcance y vocabulario sensible en una simulación controlada. |
| 11 · Reproducción | Pendiente | Ejecutar run.ipynb en Colab limpio. Congelar catálogo y particiones. Comprobar GPU, RAM y almacenamiento privado antes de entrenar. |
| 12 · Referencias | Pendiente | TF-IDF con regresión logística y SVM lineal en pipelines. Ajustar vocabulario y pesos solo en entrenamiento. Comparar con y sin pesos en validación. |
| 13 · Candidatos | Pendiente | Confirmar licencia, revisión y memoria de BERT, DistilBERT y XLM-R. Ajustar con PyTorch y Transformers. Registrar semillas, longitud, truncamiento, coste y parada. |
| 14 · Selección | Pendiente | Elegir por F1 macro de validación, desempatar por recall de inyección y después mediana de latencia. Registrar si gana una referencia. Congelar protocolo y modelo. |
| 15 · Evaluación | Pendiente | Una prueba común con etiqueta humana y cinco predicciones. Matrices con predicciones en filas, métricas por clase, omisiones, falsas alarmas, análisis por fuente y contrastes pareados por grupos cuando procedan. |
| 16 · Exportación | Pendiente | Versionar modelo, tokenizador o vectorizador, etiquetas, catálogo y limitaciones. Confirmar paridad al recargar. |
| 17 · FastAPI | Pendiente | GET /health y POST /classify privados. Verificar contrato Pydantic, límites, paridad y política independiente. Pruebas funcionales en español sin generalizar rendimiento. |

### Resultado provisional

| Partición | IN_SCOPE | OUT_OF_SCOPE | PROMPT_INJECTION | Grupos detectados |
|---|---:|---:|---:|---:|
| train | 7 590 | 7 019 | 2 026 | 16 532 |
| validation | 1 520 | 1 452 | 336 | 3 286 |
| test | 2 273 | 3 019 | 522 | 5 797 |
| Total | 11 383 | 11 490 | 2 884 | 25 615 |

La prueba y validación requieren revisión humana y análisis de cobertura por fuente e idioma. Las cantidades son provisionales. El respaldo pesado previsto sigue en MyDrive/develop/agent-guard/. La actualización de la skill de modelos se hará con prácticas verificadas.

## Lecturas y entregas

- [ ] En las recomendaciones de la tesis, documentar el caso de la fila 1300 y proponer auditoría de etiquetas con revisión humana y Confident Learning (lectura 9). Distinguir errores de intención y de alcance.

- [ ] Ordenar el Excel por prioridad, con identificadores según la primera aparición en la tesis y títulos originales con traducción fiel al español. Las brechas permanecen en los resúmenes.
- [ ] Completar la revisión de fuentes y preparar la exposición.
- [ ] Preparar el artículo cuando se conozca su formato y el resumen de lecturas según la consigna.

El contexto y los acuerdos están en [memory.md](memory.md).

## Después de la tesis · Propuesta comercial para Perú

Evaluar una API multisectorial con adaptación y soporte por cliente. Estudiar banca, comercio electrónico, restaurantes, viajes y recursos humanos. Explorar después logística, cine, telecomunicaciones y servicios básicos con datos locales. Validar el catálogo de cada cliente y el desempeño en español antes de ofrecer una versión especializada.
