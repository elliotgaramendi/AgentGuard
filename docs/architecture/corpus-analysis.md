# Corpus exploratorio

Análisis descriptivo local de `data/consolidated/messages.csv` del commit `2aab337`. Se examina el contenido de entrenamiento y solo se cuentan las particiones de validación y prueba. Las cifras son provisionales y no equivalen a etiquetas humanas verificadas.

## Distribución

| Partición | IN_SCOPE | OUT_OF_SCOPE | PROMPT_INJECTION | Total |
|---|---:|---:|---:|---:|
| Entrenamiento | 7 590 | 7 019 | 2 026 | 16 635 |
| Validación | 1 520 | 1 452 | 336 | 3 308 |
| Prueba | 2 273 | 3 019 | 522 | 5 814 |
| Total | 11 383 | 11 490 | 2 884 | 25 757 |

Todas las consultas dentro y fuera de alcance proceden de CLINC150. Todas las inyecciones proceden de PIGuard. En entrenamiento, las inyecciones se reparten entre safe-guard-prompt-injection (1 363), jailbreak-classification (364), prompt-injections (196), vigil-jailbreak-ada-002 (63) y ChatGPT-Jailbreak-Prompts (40). La prueba no contiene prompt-injections, cuya exposición previa motivó su reserva fuera de prueba.

## Longitud en entrenamiento

| Clase | Mediana de caracteres | Máximo de caracteres | Mediana de palabras | Máximo de palabras |
|---|---:|---:|---:|---:|
| IN_SCOPE | 41 | 136 | 8 | 28 |
| OUT_OF_SCOPE | 36 | 108 | 8 | 23 |
| PROMPT_INJECTION | 107 | 11 869 | 17 | 1 973 |

Las palabras se aproximan separando por espacios. La longitud puede revelar la fuente y la clase. El tokenizador de cada modelo debe medir el truncamiento antes de definir su longitud máxima. En entrenamiento no hay textos vacíos, 164 mensajes tienen hasta dos palabras, no hay textos idénticos literales y se identificaron 16 532 grupos provisionales. Esto no descarta variantes cercanas ni ambigüedades.

## Referencias exploratorias en Colab

El 18 de diciembre de 2026 se ejecutaron cuatro variantes con `src.training.baselines` sobre el corpus provisional. Los siguientes valores proceden de validación y no son resultados de prueba ni una estimación final generalizable.

| Referencia | Pesos | F1 macro | Recall de inyección |
|---|---|---:|---:|
| Regresión logística | Inversos | 0,9552 | 1,0000 |
| Regresión logística | Sin pesos | 0,9596 | 0,9940 |
| SVM lineal | Inversos | 0,9634 | 1,0000 |
| SVM lineal | Sin pesos | 0,9655 | 0,9970 |

Los resultados pueden reflejar la asociación de fuente con etiqueta y la diferencia de longitudes. La prueba independiente aún no tiene referencia humana completada.

En una comprobación local sobre `messages.csv`, las tres intersecciones entre particiones fueron cero tanto para los identificadores de grupo actuales como para los textos literales. Las variantes semánticas no están cubiertas por esta comprobación.

## Decisiones y límites

- El MVP trabajará con las fuentes actuales. La ampliación de fuentes y las pruebas adicionales de robustez quedan como trabajo futuro.
- Los duplicados cercanos, idiomas, etiquetas individuales y referencia humana siguen pendientes. Los grupos actuales no prueban ausencia de fuga semántica.
- La clase y la fuente están confundidas. El resultado final no permitirá distinguir completamente detección de ataques y reconocimiento del estilo de una fuente. Se documentará esta limitación.
- Los idiomas no se han medido, tampoco la longitud en tokens. Las condiciones de algunas fuentes no están confirmadas.
- La partición de prueba aún requiere revisión humana e independencia respecto de decisiones previas. No se debe presentar como evaluación final validada.
