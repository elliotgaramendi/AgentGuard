# AgentGuard · Arquitectura del clasificador

Un mensaje de usuario entra como texto original. El catálogo fijo permite clasificarlo como `IN_SCOPE`, `OUT_OF_SCOPE` o, con prioridad, `PROMPT_INJECTION`. Solo `text` alimentará al modelo. La aplicación decidirá cómo atender la solicitud.

## Ejecución

Con Git, Make y uv instalados, ejecutar desde la raíz del repositorio.

```sh
make corpus
make check
```

uv prepara el entorno de Python 3.12 o posterior con las versiones de [uv.lock](../../uv.lock). La ejecución regenera cinco CSV UTF-8. Leerlos con un lector CSV porque hay mensajes con saltos de línea. Evitar ejecutar fórmulas al abrir texto externo en una hoja de cálculo.

Para Colab, ejecutar `make colab` tras guardar los cambios en Git. El comando empaqueta la versión de HEAD en `artifacts/agentguard.zip`. Abrir [run.ipynb](../../notebooks/run.ipynb), subir el ZIP privado a /content y ejecutar las celdas con CPU. La preparación se reprodujo desde el ZIP en la Mac. Falta comprobar una sesión limpia en Google. Usar Drive para trabajos largos y artefactos privados.

## Tres capas

| Capa | Archivos | Responsabilidad |
|---|---|---|
| [raw](../../data/raw/) | JSON originales | Entradas fijadas. El proceso lee Full, Plus y train.json de PIGuard. |
| [consolidated](../../data/consolidated/) | messages.csv y exclusions.csv | Conservar procedencia, decisiones y familias. |
| [processed](../../data/processed/) | train.csv, validation.csv y test.csv | Proyectar solo id, text y label sin renumerar. |

| Campo de messages.csv | Regla |
|---|---|
| id | Entero asignado antes del filtrado según el orden fijo de los archivos, particiones e índices. Los huecos son válidos. |
| source | clinc150 o piguard seguido de la colección interna. |
| source_id | Variante, partición e índice de CLINC o archivo de origen e índice de PIGuard. Índices desde cero. |
| text | Texto original, sin traducir ni normalizar. |
| original_label | Intención, oos o etiqueta binaria original. |
| label | Etiqueta provisional de AgentGuard. |
| group_id | Menor ID de los representantes de la familia detectada antes de retirar copias de desarrollo. |
| split | train, validation o test. |

En exclusions.csv, `source` y `source_id` localizan la fila original, `reason` registra un único motivo y `duplicate_of` apunta al ID conservado cuando existe una copia exacta. Los motivos con prefijo `pending_` quedan pendientes de revisión. Los IDs son estables para estas entradas y orden. Una nueva revisión de los originales exige conservar la correspondencia previa.

## Código y decisiones

[config.toml](../../config.toml) fija rutas, revisiones, catálogo, excepciones y particiones. TOML es un formato de configuración legible. Python incluye un lector. uv gestiona el entorno y las dependencias de forma parecida a npm. El código y sus comentarios se escriben en inglés, con dos espacios de indentación.

| Módulo | Función |
|---|---|
| [records.py](../../src/data/records.py) | Lee ambas colecciones y asigna IDs antes de filtrar. |
| [filters.py](../../src/data/filters.py) | Aplica el [catálogo](clinc150-catalog.md), excepciones y selección de [PIGuard](piguard.md). |
| [duplicates.py](../../src/data/duplicates.py) | Elige representantes, agrupa variantes y asigna particiones. |
| [corpus.py](../../src/data/corpus.py) | Coordina el flujo y exporta los CSV. |

CLINC conserva sus particiones oficiales. Si una familia cruza particiones se prioriza prueba, después validación y por último entrenamiento. Se retiran de prueba las familias detectadas en el manifiesto del Lab 8. En CLINC quedan pendientes la revisión lingüística individual y los casos frontera.

En PIGuard se comparan positivos con negativos para detectar conflictos. Se incluyen las cinco fuentes seleccionadas como candidatas de investigación. Se conservan todos los idiomas y textos originales. Las condiciones individuales de tres fuentes no están aclaradas y requieren revisión para uso o distribución. No se asume que una etiqueta positiva sea correcta sin revisión. La evaluación principal en inglés requiere identificación de idioma y una referencia humana antes de entrenar.

La comparación de familias usa Unicode NFKC, minúsculas, espacios, comillas escapadas y sustitución de números enteros. Solo se eliminan como duplicados textos idénticos. Una familia puede incluir mensajes distintos. Falta revisar paráfrasis y calibrar similitud con pares de desarrollo.

Las familias de PIGuard vistas en la revisión o procedentes de la fuente del piloto se reservan para entrenamiento. Para las demás, SHA-256 de la semilla y la clave de familia asigna una posición de 0 a 149. Las primeras 100 posiciones corresponden a entrenamiento, las siguientes 20 a validación y las últimas 30 a prueba. Se toman como referencia las cantidades por intención de CLINC. La semilla 42 permite repetir la asignación. La regla es provisional y no impone cuotas exactas.

## De la consolidación al servicio

La siguiente etapa requiere revisión humana y cobertura por fuente. Luego se entrenarán dos referencias y tres candidatos en Colab sobre las mismas particiones. Se elegirá en validación y se congelará el paquete antes de la evaluación final.

FastAPI y Pydantic cargarán una vez el artefacto elegido con preprocesamiento, etiquetas y versiones. GET /health comprobará disponibilidad. POST /classify recibirá text y devolverá label, model_version y catalog_version. Se probará la paridad tras serializar, los límites de entrada y la independencia de la política de atención. El servicio será privado y no registrará mensajes.
# MVP implementation status

The provisional API accepts `text` and returns `label`, `model_version`, and `catalog_version`. Lab 2 illustrates scores, but those scores are not calibrated and are omitted for now. The current API supports a trusted scikit-learn joblib pipeline only. Its version strings and 12,000-character input limit are provisional. A Transformer adapter, artifact metadata, and final contract remain pending.

Run the local API with `uv run fastapi dev src/api/main.py`. Train the provisional baselines on a Colab runtime with `uv run python -m src.training.baselines`. This writes four models and validation reports under `artifacts/baselines/`. Select and export only after the evaluation protocol is fixed. Do not load untrusted joblib files.

Length is not equalized by modifying messages. TF-IDF uses its library normalization and Transformers should use dynamic batch padding, with truncation measured on training data. Neither approach eliminates source or length confounding.
