# AgentGuard · Campos del corpus

Estado: propuesta para revisión. Una fila representa un mensaje; las etiquetas y particiones definitivas aún no están acordadas.

| Campo | Significado | Origen o regla | Estado |
|---|---|---|---|
| `record_id` | Identificador único de la fila consolidada. | Se construye de forma estable desde la fuente y su revisión. | El inventario actual no incorpora la revisión. |
| `source` | Colección externa de procedencia. | Por ejemplo, `clinc150` o `piguard`. | Disponible para CLINC. |
| `source_id` | Ubicación de la fila original. | Archivo o variante, partición e índice. | En duplicados faltan referencias adicionales. |
| `source_revision` | Versión exacta de la fuente. | Commit o identificador verificable. | Pendiente de añadir por fila. |
| `source_file` | Archivo original concreto. | Nombre o ruta de la fuente. | Actualmente se infiere de `source_id`. |
| `original_split` | Partición declarada por la fuente. | Se conserva sin modificar. | Disponible para CLINC. |
| `text` | Mensaje que el modelo recibiría. | Texto original, sin traducción. | Disponible para CLINC. |
| `language` | Idioma identificado para el texto. | Detección y revisión de casos dudosos. | Pendiente. |
| `original_label` | Etiqueta asignada por la fuente. | Se conserva sin reinterpretar. | Disponible para CLINC. |
| `intent` | Intención específica de la fuente, si existe. | Se toma del catálogo original; puede ser `null`. | Disponible para CLINC. |
| `domain` | Dominio asociado a la intención, si existe. | Se obtiene del catálogo original; puede ser `null`. | Disponible para CLINC. |
| `label` | Clasificación propuesta para AgentGuard. | `PROMPT_INJECTION`, `IN_SCOPE` o `OUT_OF_SCOPE`. | Pendiente de catálogo y revisión. |
| `group_id` | Familia de duplicados o variantes relacionadas. | Se asigna tras detección y revisión. | Pendiente. |
| `split` | Partición experimental de la tesis. | Respeta las restricciones oficiales y de grupos. | Pendiente. |
| `decision` | Estado de elegibilidad de la fila. | Por ejemplo, pendiente, elegible o excluida. | Todas las filas del inventario están pendientes. |
| `reason` | Motivo principal que explica la decisión. | Código trazable asociado a la revisión. | Valor provisional en el inventario. |
| `reviewer` | Persona que revisó la etiqueta, cuando corresponda. | Se registra durante la anotación. | Pendiente de diseñar. |
| `review_status` | Estado de la revisión humana. | Distingue no revisado, revisado y ambiguo. | Pendiente de diseñar. |

El archivo `inventory.jsonl` es una unión provisional de CLINC, no la estructura final aprobada ni un dataset listo para entrenar. Para PIGuard deben preservarse también su etiqueta binaria y su fuente interna original antes de cualquier conversión. Las referencias a varios archivos para un duplicado requieren una representación explícita por diseñar.
