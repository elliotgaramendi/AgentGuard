# Laboratorio 3

[Hoja de cálculo en Drive](https://docs.google.com/spreadsheets/d/1tqXCkFD3QSS6FuemZOQvCP4WCokRTlVeAdWTdEUzKnw/edit)

## Matriz de objetivos

| ID del objetivo | Objetivo | Hipótesis o proposición | Pregunta |
| --- | --- | --- | --- |
| OG | Desarrollar y evaluar un modelo de aprendizaje profundo que clasifique los mensajes dirigidos a asistentes conversacionales en una de tres categorías: consulta dentro del alcance, consulta fuera del alcance o inyección de instrucciones. | HG. Al clasificar mensajes en las tres categorías sobre el mismo conjunto de prueba, el modelo propuesto obtendrá un F1 macro superior al de los clasificadores de referencia. | ¿En qué medida un modelo basado en aprendizaje profundo distingue entre consultas dentro del alcance, consultas fuera del alcance e inyecciones de instrucciones en mensajes dirigidos a asistentes conversacionales? |
| OE1 | Preparar un conjunto de datos con mensajes de distintas fuentes y aplicar criterios de etiquetado consistentes para las tres categorías. | Prop1. Una guía común de etiquetado permite aplicar las mismas reglas a mensajes de distintas fuentes. Si un mensaje es a la vez una consulta fuera del alcance y una inyección de instrucciones, se etiqueta como inyección. | ¿Cómo organizar mensajes de distintas fuentes en un conjunto de datos con etiquetas consistentes para las tres categorías? |
| OE2 | Adaptar un modelo preentrenado mediante ajuste fino para que asigne a cada mensaje una de las tres categorías. | Prop2. Un clasificador ajustado para tres clases e integrado como componente independiente permite que la aplicación cambie su regla de atención sin cambiar la clase que entrega el modelo para el mismo mensaje. | ¿Cómo adaptar un modelo preentrenado mediante ajuste fino para que asigne a cada mensaje una de las tres categorías? |
| OE3 | Comparar el desempeño del modelo propuesto con el de los clasificadores de referencia sobre el mismo conjunto de prueba, mediante el F1 macro y el F1 por clase. | HE1. El modelo propuesto obtendrá un F1 superior al de los clasificadores de referencia en la clasificación de consultas dentro del alcance.<br><br>HE2. El modelo propuesto obtendrá un F1 superior al de los clasificadores de referencia en la clasificación de consultas fuera del alcance.<br><br>HE3. El modelo propuesto obtendrá un F1 superior al de los clasificadores de referencia en la detección de inyecciones de instrucciones. | ¿Cómo se compara el desempeño del modelo propuesto con el de los clasificadores de referencia en las tres categorías, al evaluarlos sobre el mismo conjunto de prueba mediante el F1 macro y el F1 por clase? |

## Trazabilidad metodológica

| Relación | Metodología | Diseño |
| --- | --- | --- |
| OG · PG · HG | Ciencia del diseño y experimentación computacional. El punto de entrada de DSRM (Peffers et al., 2007) está centrado en el problema: distinguir las consultas dentro del alcance, las consultas fuera del alcance y las inyecciones de instrucciones antes de que el asistente responda. | Diseño integrador. Construimos el clasificador y comparamos su desempeño global con el de los clasificadores de referencia mediante el F1 macro. |
| OE1 · PE1 · Prop1 | Ciencia del diseño (Wieringa, 2014). | Construcción del conjunto de datos. Preparamos los mensajes y revisamos que los casos equivalentes se etiqueten con la misma regla. |
| OE2 · PE2 · Prop2 | Ciencia del diseño (Wieringa, 2014). | Construcción y demostración del clasificador. Adaptamos el modelo y comprobamos que devuelva una sola clase por mensaje y que la aplicación pueda usarla para aplicar sus reglas de atención. |
| OE3 · PE3 · HE1–HE3 | Experimentación computacional (Wohlin et al., 2024). | Comparación con los mismos mensajes. Todos los modelos clasifican el mismo conjunto de prueba. Con sus predicciones calculamos el F1 de cada clase. |

| Código | Significado |
| --- | --- |
| OG | Objetivo general |
| OEx | Objetivo específico número x |
| PG | Pregunta general |
| PEx | Pregunta específica número x |
| HG | Hipótesis general |
| HEx | Hipótesis específica número x |
| Propx | Proposición de diseño número x |
