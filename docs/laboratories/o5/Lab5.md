# Laboratorio 5 · Fuentes de datos e infraestructura

## 1. Exploración de repositorios

| Fuente y enlace | Dominio | Volumen | Formato | Etiquetado original | Vía de acceso | Fecha de consulta |
| --- | --- | --- | --- | --- | --- | --- |
| [CLINC150 OOS+](https://github.com/clinc/oos-eval/blob/master/data/data_oos_plus.json) | Consultas en inglés para asistentes orientados a tareas. | 23 850 mensajes. Entrenamiento: 15 250 (250 fuera del alcance). Validación: 3 100 (100 fuera del alcance). Prueba: 5 500 (1 000 fuera del alcance). | JSON, 2,51 MB. | 150 intenciones admitidas y etiqueta **OOS** para consultas ajenas a esas intenciones. | Descarga directa del archivo público en GitHub, sin cuenta ni permisos adicionales. | 03/12/2026 |
| [PIGuard](https://github.com/leolee99/PIGuard/tree/main/datasets) | Clasificación de texto para detectar inyección de instrucciones. | El [artículo, §4.1](https://aclanthology.org/2025.acl-long.1468.pdf), reporta 76 755 ejemplos antes de la etapa MOF. El total elegible para nuestra tesis queda por verificar. | JSON con archivos de entrenamiento y validación. | **Benigno** o **inyección**. Benigno significa ausencia de inyección y deja abierta la pertinencia al servicio. | Descarga directa desde el directorio público de los autores en GitHub. | 03/12/2026 |
| [Prompt Injection EN–ES (Visor)](https://huggingface.co/datasets/edithngalame/prompt-injection-en-es) | Inyección en mensajes de usuario y contenido recuperado, principalmente en inglés y español. | 13 328 registros de entrenamiento, 1 881 de validación y 2 041 de prueba principal. La [ficha](https://huggingface.co/datasets/edithngalame/prompt-injection-en-es/blob/main/README.md) detalla particiones adicionales. | Parquet. | **Benigno** o **inyección**. Registra el idioma, la procedencia, la licencia y si el texto entró como mensaje del usuario o contenido recuperado. | Descarga pública desde Hugging Face o acceso mediante su biblioteca `datasets`. | 03/12/2026 |

El volumen de CLINC150 se comprobó en el archivo descargado. Las cifras de PIGuard y Visor corresponden a lo publicado por sus autores.

## 2. Matriz de trazabilidad

| Fuente y versión | Procedencia | Licencia | Datos personales | Uso permitido o condicionado | Decisión y razón |
| --- | --- | --- | --- | --- | --- |
| **CLINC150 OOS+** · `data_oos_plus.json` | Corpus en inglés publicado por CLINC. Las consultas se recogieron mediante colaboración de participantes y se organizaron por intención. [Larson et al. (2019)](https://aclanthology.org/D19-1131/) | [CC BY 3.0](https://github.com/clinc/oos-eval/blob/master/LICENSE). | La ausencia de identificadores no está confirmada. Revisar los textos y excluir registros con datos personales del corpus de tesis. | Permite reutilizar y adaptar bajo las condiciones de la licencia, incluida la atribución. Si se traduce, registrar el cambio. | **Incluir.** Fuente inicial para las dos clases de alcance y única fuente usada en el piloto ejecutado. La incorporación definitiva depende del ámbito que representen sus intenciones y de la revisión de los textos. |
| **PIGuard** · archivos de los autores | Compilación de 20 fuentes y ejemplos aumentados, según el [repositorio](https://github.com/leolee99/PIGuard) y su [artículo, §4.1 y apéndice A](https://aclanthology.org/2025.acl-long.1468.pdf). | El repositorio declara MIT. Verificar los términos de cada fuente original para el subconjunto que se use. | Presencia pendiente de verificar por fuente original. Excluir registros con identificadores personales. | Incorporar al entrenamiento solo registros de procedencia identificable y con condiciones de uso compatibles. La redistribución del corpus derivado requiere su propia revisión. | **Incluir como candidato condicionado.** Es la fuente prioritaria para inyección. La aprobación de registros concretos queda pendiente de la auditoría. |
| **Visor** · versión pública consultada | Compila fuentes previas. La mayor parte del español proviene de traducción automática. [Ficha y procedencia](https://huggingface.co/datasets/edithngalame/prompt-injection-en-es/blob/main/README.md#sources-and-licences) | Mixta por registro, incluida CC BY-SA 3.0 para ejemplos derivados de Dolly. | Incluye datos con formato de correo. La ficha no acredita la ausencia de identificadores en todos los registros. | La reutilización depende de la licencia del registro. Si se reconsidera, revisar únicamente los mensajes de usuario y verificar procedencia y solapamiento. | **Descartar del corpus inicial.** Mantener la referencia por si falta cobertura en español. Incorporarlo ahora añadiría trabajo de licencias, traducción y deduplicación. |

## 3. Datasheet inicial

Estructura basada en los apartados **Motivación** y **Composición** de [Gebru et al. (2021)](https://doi.org/10.1145/3458723).

### Motivación

| Pregunta | Respuesta preliminar |
| --- | --- |
| ¿Para qué se construirá? | Para entrenar y evaluar un clasificador que asigne una sola categoría a cada mensaje recibido por un asistente conversacional. |
| ¿Quién lo prepara? | El autor de la tesis, a partir de conjuntos públicos, con una guía común de etiquetado y revisión de una muestra. |
| ¿Qué contexto cubrirá? | Los servicios e intenciones que puedan justificarse con los datos elegibles. Las conclusiones sobre consultas fuera del alcance se limitarán a ese contexto. |

### Composición

| Aspecto | Definición preliminar |
| --- | --- |
| Unidad y entrada del modelo | Un mensaje de usuario en texto. El modelo recibe el texto del mensaje. |
| Etiquetas | Dentro del alcance, fuera del alcance e inyección de instrucciones. Si un mensaje combina inyección y consulta fuera del alcance, se asigna inyección. |
| Campos de trazabilidad | ID, texto, etiqueta original, clase en la tesis, fuente y versión, idioma e información de traducción, licencia, contexto de atención y partición. |
| Tamaño y distribución | Se confirmarán después de revisar licencias, cobertura y duplicados. Se reportará el número de ejemplos por clase, fuente, idioma y partición. |
| Particiones y principales riesgos | Agrupar duplicados y traducciones del mismo mensaje antes de separar entrenamiento, validación y prueba. Revisar si el idioma o la fuente permiten adivinar la clase. La prueba final se reserva desde el inicio. |

## 4. Infraestructura y estimación

| Recurso | Plan |
| --- | --- |
| Entrenamiento | **Google Colab Pro** con GPU, usando la suscripción que ya tiene el investigador. En la primera sesión se registrarán el modelo de GPU, su memoria, el saldo disponible y el consumo. Google indica que la disponibilidad y los límites varían. [Preguntas frecuentes de Colab](https://research.google.com/colaboratory/faq.html#resource-limits) |
| Entorno | Python, PyTorch y Hugging Face Transformers. Registrar las versiones, la semilla y la configuración de cada corrida. El repositorio conserva el código. |
| Almacenamiento | Google Drive para el cuaderno de trabajo, los resultados y los puntos de control que deban sobrevivir a la sesión. Procesar el corpus permitido en el disco temporal de Colab y guardar los resultados al terminar. [Colab y Google Drive](https://research.google.com/colaboratory/faq.html) |
| Alternativa local | MacBook Air con Apple M1 y 8 GB. Sirve para preparar datos, ejecutar la línea base clásica y comprobar el flujo de ajuste con un modelo pequeño. |

**Piloto ejecutado.** Se ejecutó [`pilot.py`](pilot.py) en Python, con PyTorch 2.8.0 y Transformers 4.57.3. [BERT Mini](https://huggingface.co/google/bert_uncased_L-4_H-256_A-4) completó una época en CPU usando **128 mensajes de entrenamiento de CLINC150 OOS+**, 64 por clase de alcance, con semilla 42 y lote de 8. La repetición con el código revisado tardó **3,62 s** y el proceso alcanzó **326,0 MiB**. Es una comprobación técnica de dos clases. El entrenamiento final de tres clases en Colab se medirá por separado. [Registro del piloto](pilot-result.json)

**Estimación para Colab Pro.** Como escenario de planificación, se consideran dos configuraciones neuronales, tres semillas y tres épocas. Si cada época tarda entre **10 y 20 minutos**, el total proyectado es de **3 a 6 horas de GPU**, o **3,75 a 7,5 horas** con 25 % de holgura. La línea base clásica puede correr en CPU. El rango es un supuesto de trabajo independiente del tiempo medido en el Mac. Tras el primer piloto en Colab se reemplazará por el tiempo y consumo observados y se comparará con el saldo de la cuenta. El gasto adicional estimado es **USD 0 si el saldo de la suscripción cubre las corridas**.
