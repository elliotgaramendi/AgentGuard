# AgentGuard · Arquitectura inicial

Estado: propuesta para revisar. Las rutas futuras se crearán cuando se necesiten.

## Flujo

```text
VS Code + Git → código versionado → Colab → resultados en Drive
                                      ↓
                                modelo evaluado → API privada
```

VS Code permite editar y revisar. Git conserva la historia del código. Colab ejecuta el trabajo en recursos de Google. Drive conserva datos y artefactos entre sesiones. El respaldo privado del repositorio aún está pendiente.

## Responsabilidades previstas

| Elemento | Responsabilidad |
|---|---|
| `notebooks/run.ipynb` | Explicar y coordinar los pasos de una ejecución reproducible en Colab. |
| `src/` | Implementar las operaciones de datos, entrenamiento, evaluación y servicio en módulos pequeños. |
| Configuración versionada | Registrar rutas y decisiones necesarias para reproducir cada ejecución. |
| `data/raw/` | Conservar fuentes originales con su procedencia. |
| `data/processed/` | Guardar el corpus y sus particiones. |
| `artifacts/` | Guardar modelos, predicciones y resultados de ejecución. |

Los datos y pesos permanecen fuera de Git. Las rutas de datos y artefactos podrán apuntar a Drive desde Colab. Las reglas de clasificación y evaluación deben poder probarse sin depender de la interfaz HTTP. La API recibe texto, devuelve una etiqueta y deja la decisión de atención a la aplicación.

## Siguiente paso

Revisar esta estructura y después inspeccionar CLINC150 por separado, empezando por su procedencia, licencia y esquema. La integración con otras fuentes y la construcción del corpus vendrán después.
