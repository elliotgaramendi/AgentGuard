# AgentGuard · Arquitectura inicial

Estado: propuesta para revisar. Las rutas futuras se crearán cuando se necesiten.

## Flujo

```text
VS Code + Git → código versionado → ejecución local ligera o Colab
                                      ↓
                           resultados pesados en Drive → API privada
```

VS Code permite editar y revisar. Git conserva la historia del código. Las verificaciones ligeras se realizan localmente. Colab ejecuta el procesamiento intensivo en recursos de Google. Drive conserva datos y artefactos de trabajos pesados cuando sea necesario. El respaldo privado del repositorio aún está pendiente.

## Responsabilidades previstas

| Elemento | Responsabilidad |
|---|---|
| `notebooks/run.ipynb` | Explicar y coordinar los pasos de una ejecución reproducible en Colab. |
| `src/` | Implementar las operaciones de datos, entrenamiento, evaluación y servicio en módulos pequeños. |
| Configuración versionada | Registrar rutas y decisiones necesarias para reproducir cada ejecución. |
| `data/raw/` | Conservar fuentes originales con su procedencia. |
| `data/processed/` | Guardar el corpus y sus particiones. |
| `artifacts/` | Guardar modelos, predicciones y resultados de ejecución. |

El tesista decidió incluir los datos en Git. Los pesos y otros artefactos permanecen excluidos. Las rutas de datos y artefactos podrán apuntar a Drive desde Colab cuando sea necesario. Las reglas de clasificación y evaluación deben poder probarse sin depender de la interfaz HTTP. La API recibe texto, devuelve una etiqueta y deja la decisión de atención a la aplicación.

El código nuevo usa indentación de dos espacios. Cada operación incorporará un comando sencillo y documentado para reproducirla, con entradas y salidas explícitas.

## Corpus final

Cada fila tendrá `id`, `text` y `label`. El texto original permanece en inglés. La procedencia, la revisión, las decisiones y las familias de duplicados deben poder auditarse por separado. La representación concreta de esa trazabilidad queda pendiente. Las particiones oficiales de CLINC se preservan. El corpus aún no se ha construido.

## Siguiente paso

Revisar esta estructura y después inspeccionar CLINC150 por separado, empezando por su procedencia, licencia y esquema. La integración con otras fuentes y la construcción del corpus vendrán después.
