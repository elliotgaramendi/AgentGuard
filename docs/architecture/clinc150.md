# CLINC150 · Revisión inicial

Fecha de revisión: 16 de diciembre de 2026. Esta es una inspección ligera local, sin generar corpus ni mostrar mensajes de prueba.

## Procedencia y licencia

El conjunto acompaña a [Larson et al. (2019)](https://aclanthology.org/D19-1131/), sobre clasificación de intenciones y detección de consultas fuera de alcance. El repositorio original lo identifica como CLINC150 y documenta el conjunto completo en su [README](https://github.com/clinc/oos-eval/blob/828f8093932c8fe6ca7936c3d2e52903b1c523de/README.md). Los registros están en inglés según la descripción de la fuente. Su idioma por registro aún debe verificarse.

Se seleccionó `data_oos_plus.json`, fuente fijada en Lab 5 y Lab 7. La revisión consultada es `828f8093932c8fe6ca7936c3d2e52903b1c523de`, junto con `domains.json` del mismo commit. El archivo [LICENSE](https://github.com/clinc/oos-eval/blob/828f8093932c8fe6ca7936c3d2e52903b1c523de/LICENSE) del repositorio contiene CC BY 3.0. Deben conservarse atribución, referencia a la licencia e indicación de cambios al reutilizarlo. UCI muestra CC BY 4.0 para su propia ficha, por lo que aquí se registra expresamente la licencia del origen de GitHub y no se extrapola a otras distribuciones.

| Archivo original | Tamaño en bytes | SHA-256 |
|---|---:|---|
| [data_oos_plus.json](https://raw.githubusercontent.com/clinc/oos-eval/828f8093932c8fe6ca7936c3d2e52903b1c523de/data/data_oos_plus.json) | 2 509 789 | `bfcca9ae515623541dc1983c94c4ed7cae9d26b42ae47d74b972e51bb6f7a21f` |
| [domains.json](https://raw.githubusercontent.com/clinc/oos-eval/828f8093932c8fe6ca7936c3d2e52903b1c523de/data/domains.json) | 3 818 | `b947b579d3b8e74b06f93b01083d8efaff2888b43a3e362533bd88a6e1211b3a` |

Los hashes identifican lo descargado en esta ejecución. Aún no se han contrastado con sumas oficiales publicadas.

## Estructura y particiones observadas

Las copias originales están disponibles localmente en `data/raw/clinc150/`. Por decisión del tesista se incluyen en Git. La versión full se identifica con SHA-256 `36923c3705a59e08fe9c3883d8bc2dd966ef93e22cb78ac41171782a698d56e0`. Se cambiaron los nombres de archivo locales y se conservaron los bytes publicados sin traducción.

El JSON principal es un objeto con seis listas. Cada fila observada tiene dos cadenas, texto original y etiqueta original, sin un identificador en la fila. Se puede construir una referencia estable con revisión, nombre de partición e índice de fila, conservando el archivo sin cambios. El catálogo relaciona cada dominio con sus identificadores de intención.

| Partición oficial | Intenciones conocidas | `oos` | Total |
|---|---:|---:|---:|
| Entrenamiento | 15 000 | 250 | 15 250 |
| Validación | 3 000 | 100 | 3 100 |
| Prueba | 4 500 | 1 000 | 5 500 |
| Total | 22 500 | 1 350 | 23 850 |

Los conteos corresponden al archivo descargado y coinciden con Lab 5. Hay 150 etiquetas distintas en cada una de las tres listas de intenciones conocidas y una etiqueta en cada lista OOS. La variante OOS+ tiene 250 ejemplos OOS de entrenamiento, frente a 100 en la variante full según la documentación de la distribución. Las particiones oficiales se conservarán y se revisará la posible presencia de duplicados entre ellas y con otras fuentes.

La comparación local de ambas versiones mostró que las cinco listas distintas de `oos_train` son iguales. Comparando pares exactos en `oos_train`, las versiones comparten 99 registros, uno aparece solo en full y 151 solo en OOS+. La lista full no es por completo un subconjunto de OOS+. Debe evitarse sumar ambas versiones como si fueran fuentes independientes.

## Cómo se construyó

Según [Larson et al.](https://aclanthology.org/D19-1131.pdf), los autores solicitaron a participantes preguntas y órdenes relacionadas con dominios temáticos. Agruparon manualmente las consultas en intenciones y recogieron más ejemplos mediante reformulación y escenarios. Recogieron consultas OOS tanto de respuestas que no correspondían a ninguna intención como de tareas planteadas sobre temas adicionales. Los autores asignaron las consultas de cada participante a una sola partición para las intenciones conocidas y agruparon las OOS por consigna de recopilación. Informaron que pasaron el texto a minúsculas, retiraron puntuación final y reemplazaron duplicados. La copia distribuida es el original disponible para nuestra investigación, no una transcripción sin procesar de los participantes.

En el archivo cada partición contiene filas `[text, intent]`. El dominio se obtiene por separado desde `domains.json`; los mensajes OOS llevan la etiqueta `oos` y no tienen un dominio equivalente en el catálogo. Los datos no están anidados por dominio o intención.

## Intenciones y alcance

El catálogo descargado contiene 10 dominios con 15 identificadores cada uno. La propuesta previa de emplear solo banca y tarjetas queda en suspenso a petición del tesista. Estos 30 identificadores se conservan para referencia, junto con los otros ocho dominios que también se analizarán.

| Dominio | Identificadores originales |
|---|---|
| `banking` | `freeze_account`, `routing`, `pin_change`, `bill_due`, `pay_bill`, `account_blocked`, `interest_rate`, `min_payment`, `bill_balance`, `transfer`, `order_checks`, `balance`, `spending_history`, `transactions`, `report_fraud` |
| `credit_cards` | `replacement_card_duration`, `expiration_date`, `damaged_card`, `improve_credit_score`, `report_lost_card`, `card_declined`, `credit_limit_change`, `apr`, `redeem_rewards`, `credit_limit`, `rewards_balance`, `application_status`, `credit_score`, `new_card`, `international_fees` |

Los demás dominios son `kitchen_and_dining`, `home`, `auto_and_commute`, `travel`, `utility`, `work`, `small_talk` y `meta`. Deben revisarse antes de cualquier reasignación. La etiqueta original `oos` significa fuera del catálogo completo de CLINC. El catálogo experimental de AgentGuard sigue por definir, por lo que una etiqueta original no basta por sí sola para confirmar el alcance de todos los mensajes. Se conservarán texto y etiqueta original junto a la propuesta y su motivo.

## Pendiente

- Revisar los diez dominios y definir qué acciones incluye el catálogo experimental.
- Examinar la cobertura de OOS y los casos ambiguos sin adaptar reglas a la prueba final.
- Verificar idiomas, duplicados y familias de variantes antes de integrar fuentes.
- Tener en cuenta la exposición del piloto anterior al seleccionar la prueba.
- Crear una inspección reproducible ejecutable desde Colab limpio antes de construir el corpus.
