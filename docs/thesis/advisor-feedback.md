# Observaciones de la revisión de tesis

Comparé las revisiones 1703 y 2067 del 12 de diciembre de 2026 de la [tesis](https://docs.google.com/document/d/11OqN1tZTGYKOQcO8iQNaJPpo9-PThBVSwsOOqpWIL2Q/edit?tab=t.0). Drive devolvió cero hilos de comentarios. Los ocho pasajes añadidos están en el cuerpo del documento. Las citas conservan la escritura original. La comparación no permite atribuir cada frase al docente. Las explicaciones son propuestas para discutir.

### 1.5.1 · Hipótesis general

> El modelo propuesto clasifica mejor || Tiene un precisión mayor (Buscar un mejor planteamiento, debe ser distinto, que es la suma de los otros) (Que se diferencie mejor.)

El F1 macro promedia los tres F1. Mejorar las tres clases implica mejorar la media frente a la misma referencia. El inverso puede fallar. Conviene diferenciar los riesgos de las hipótesis específicas. Aclarar si «precisión» significa precision, exactitud o desempeño general.

### 1.5.1 · Pruebas

> Pruebas cross

Confirmar si significa validación cruzada, prueba entre fuentes o transferencia entre idiomas. Si es validación cruzada, usar solo desarrollo, agrupando variantes. La prueba final permanece reservada.

### 1.5.2 · Hipótesis específicas

> HE: Similar un interacción real con promps de diferentes clases y validar sus resultados, muestras testing, no permitir la fuga de datos.

Preparar una simulación con mensajes independientes de las tres clases y casos frontera, etiquetados previamente. Mezclar el orden no reproduce por sí solo una conversación real. Evitar fugas es una condición del diseño.

### 3.4 · Tabla 5, OE2

> (Analizar el entrenamiento, de los modelos candidatos, para ver el resultado del proceso) (¿Qué se hace? Entrenar para ¿Objetivo? el contraste de métricas)

OE2 trata del ajuste, pero P2 evalúa la política de atención. Vincular el entrenamiento con la selección en validación. Conservar el cambio de regla como prueba independiente de integración.

### 3.4 · Debajo de la matriz

> Que esté en la tesis trainig, eval, OE3: Testing

OE1 prepara y separa. OE2 entrena y selecciona en validación. OE3 compara versiones congeladas en prueba.

### 3.6 · Población

> (Definir una cantidad de la matriz del Modelo, y del dataset consolidado)

Separar población accesible, corpus elegible y muestra de prueba. Proponer una fila por mensaje con etiqueta real y cinco predicciones. Confirmar si «matriz» se refiere a esta tabla o a la matriz de confusión.

### 3.7 · Muestra

> (Validar todos los datasets y calcularlos para la población)

Contar cada origen y partición, justificar exclusiones y reconciliar totales. El [inventario inicial](model-prompt.md) aún no representa la muestra final.

### 3.9.1 · Idioma

> (Solo usar en inglés)

Conservar el inglés original. Revisar las menciones al español y la traducción en población, controles, figuras, metodología, resumen y plan. La evaluación independiente en español queda como extensión.

## Alternativa para discutir con el asesor

**HG.** El candidato seleccionado en validación obtendrá un F1 macro mayor que cada referencia en la prueba común.

**OE2.** Ajustar los modelos preentrenados y seleccionar el candidato que mejor distinga las tres clases en validación. **P2.** El modelo ajustado y exportado asigna una etiqueta válida por mensaje y conserva su predicción al cargarlo en la aplicación. Verificar con los mismos casos antes y después de exportar. Es una comprobación funcional.

**OE3.** Comparar el desempeño global, las inyecciones omitidas y las falsas alarmas de los cinco modelos en una prueba común. Mantener el F1 por clase como resultado descriptivo.

Si se requieren hipótesis específicas, discutir una sobre mayor exhaustividad en inyección y otra sobre menor proporción de falsas alarmas entre consultas legítimas, frente a cada referencia. Si falta sustento para anticipar ambas mejoras, formular preguntas de evaluación. Registrar también los errores entre consultas admitidas y externas.

Cuando se acuerde el diseño, revisar conjuntamente 1.2, 1.4, 1.5, trazabilidad, operacionalización, matriz y 3.10. El 99,17 % actual depende de seis comparaciones específicas. Si cambian, hay que revisar la familia de contrastes antes de abrir la prueba. La confianza y las réplicas son decisiones del protocolo, no cifras deducibles del corpus.
