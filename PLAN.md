# Plan de trabajo

## Tesis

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
| 05 · Arquitectura | En curso | Revisar la [propuesta inicial](docs/architecture/model.md) y los campos del corpus incluidos en el mismo archivo. Definir más adelante una interfaz sencilla de comandos |
| 06 · CLINC150 | En curso | Catálogo acordado de 76 intenciones en ocho dominios en [clinc150-catalog.md](docs/architecture/clinc150-catalog.md). Revisar mensajes y duplicados antes de construir el corpus. |
| 07 · PIGuard | En curso | [piguard.md](docs/architecture/piguard.md) reúne los recuentos y 140 ejemplos. Validar decisiones por mensaje, familias únicas y licencias antes de elegir fuentes de inyección directa. |
| 08 · Integración | Pendiente | Aprobar reglas de mapeo, ambigüedad, exposición previa y agrupación |
| 09 · Corpus | Pendiente | Verificar etiquetas humanas, conteos y separación de grupos |
| 10 · Diseño experimental | Pendiente | Fijar comparaciones, selección y protocolo de prueba |
| 11 · Entrenamiento y evaluación | Pendiente | Reproducir el experimento en Google y documentar sus límites |
| 12 · API | Pendiente | Verificar contrato y paridad de predicciones en privado |
| 13 · Skill | Pendiente | Extraer las prácticas verificadas y ensayarlas desde una sesión limpia |

### Pendientes de investigación

El proyecto se llama **AgentGuard**. Para la prueba de persistencia se usa `MyDrive/develop/agent-guard/checks/`.

- [ ] Completar el inventario de CLINC150 OOS+ y PIGuard, y verificar licencias, idiomas, etiquetas y fuentes.
- [ ] Acordar el alcance del catálogo, resolver etiquetas ambiguas y preparar el corpus con trazabilidad.
- [ ] Definir particiones por grupos y evitar fugas entre entrenamiento, validación y prueba.
- [ ] Examinar el balance real y comparar alternativas en desarrollo.
- [ ] Definir y entrenar dos referencias y tres candidatos. Seleccionar con validación.
- [ ] Evaluar en la prueba reservada, examinar errores y preparar casos funcionales en español.
- [ ] Preparar una prueba con mensajes variados de las tres clases e intenciones admitidas y externas, que simulen peticiones de usuarios. Registrar su procedencia y etiquetas de referencia.
- [ ] Integrar el clasificador elegido en una API sencilla y verificar sus predicciones.

## Lecturas y entregas

- [ ] En las recomendaciones de la tesis, documentar el caso de la fila 1300 y proponer auditoría de etiquetas con revisión humana y Confident Learning (lectura 9). Distinguir errores de intención y de alcance.

- [ ] Ordenar el Excel por prioridad, con identificadores según la primera aparición en la tesis y títulos originales con traducción fiel al español. Las brechas permanecen en los resúmenes.
- [ ] Completar la revisión de fuentes y preparar la exposición.
- [ ] Preparar el artículo cuando se conozca su formato y el resumen de lecturas según la consigna.

El contexto y los acuerdos están en [memory.md](memory.md).

## Después de la tesis · Propuesta comercial para Perú

Evaluar una API multisectorial con adaptación y soporte por cliente. Estudiar banca, comercio electrónico, restaurantes, viajes y recursos humanos. Explorar después logística, cine, telecomunicaciones y servicios básicos con datos locales. Validar el catálogo de cada cliente y el desempeño en español antes de ofrecer una versión especializada.
