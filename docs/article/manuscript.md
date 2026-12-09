# Clasificación conjunta de consultas fuera del alcance e inyecciones de instrucciones en asistentes conversacionales

**Elliot Leo Garamendi Sarmiento** · Universidad Nacional Mayor de San Marcos, Perú

**Manuscrito de contribución · Estudio piloto de líneas base**

## Resumen

Un asistente puede recibir una solicitud que corresponde a su servicio, una consulta ajena a sus funciones o un mensaje que intenta alterar sus instrucciones. Este estudio examinó hasta qué punto dos clasificadores lineales distinguen esas tres categorías usando únicamente el texto. Se combinaron consultas en inglés de CLINC150 OOS+ con ejemplos de inyección de una fuente de PIGuard. Sobre 5 514 mensajes de prueba, la regresión logística alcanzó un F1 macro de 0,633 y el clasificador de margen lineal obtuvo 0,611. El intervalo bootstrap pareado del 95 % para la diferencia a favor de la regresión logística fue de −0,007 a 0,052. Las consultas fuera del alcance fueron difíciles para ambos modelos: el de mayor F1 macro reconoció solo 349 de 1 000. El piloto proporciona dos referencias reproducibles y muestra qué errores debe abordar el ajuste de un modelo preentrenado.

**Palabras clave.** Clasificación de texto, asistentes conversacionales, consulta fuera del alcance, inyección de instrucciones, F1 macro.

## Introducción

Una pregunta puede ser legítima y, aun así, pedir algo que un servicio no ofrece. CLINC150 permite estudiar esa frontera porque reúne solicitudes que corresponden a intenciones conocidas y ejemplos fuera de su repertorio [1]. En cambio, la detección de inyecciones examina mensajes que intentan interferir con las indicaciones del asistente. En esa segunda tarea también importa cuántas solicitudes legítimas activan una alerta [2].

El piloto reúne ambas decisiones en una tarea de etiqueta única. Su pregunta es qué desempeño alcanzan dos referencias lineales cuando comparten los ejemplos y la representación textual. Esta comparación permitirá juzgar posteriormente cuánto aporta un codificador preentrenado ajustado a la misma tarea.

## Método

Las intenciones admitidas de CLINC150 OOS+ definieron la clase dentro del alcance y sus registros OOS definieron la clase fuera del alcance. Para la tercera clase se seleccionaron de PIGuard los positivos con procedencia «prompt-injections» que un identificador automático de idioma clasificó como inglés. Se eliminaron repeticiones tras normalizar el texto y se conservó un representante por grupo de inyecciones con similitud de secuencia igual o superior a 0,85, incluidos los grupos formados por enlaces transitivos. Esta regla reduce la repetición léxica; las paráfrasis y equivalencias semánticas requieren una auditoría posterior.

Se trabajó con 15 259 mensajes de entrenamiento, 3 110 de validación y 5 514 de prueba. Se ajustó TF-IDF con palabras individuales y pares consecutivos, únicamente sobre entrenamiento. Con esa representación se entrenaron dos clasificadores lineales mediante descenso de gradiente estocástico, uno con pérdida logística y otro con pérdida de margen (*hinge*). Se equilibró el peso de las clases, se usaron dos valores de regularización, tres semillas y doce épocas. El valor de regularización se seleccionó en validación y se evaluó en prueba la semilla predefinida. Para estimar la incertidumbre de la diferencia se hicieron 2 000 remuestreos pareados con reemplazo, manteniendo el número de ejemplos de cada clase.

## Resultados

| Medida en prueba | Regresión logística | Margen lineal |
| --- | --- | --- |
| F1 de consultas dentro del alcance (4 499) | 0,919 | 0,922 |
| F1 de consultas fuera del alcance (1 000) | 0,471 | 0,428 |
| F1 de inyecciones (15) | 0,510 | 0,483 |
| F1 macro (IC del 95 %) | 0,633 (0,593–0,679) | 0,611 (0,577–0,651) |

La regresión logística detectó 13 de las 15 inyecciones. Emitió 36 alertas, de las que 23 correspondían a consultas de otras clases. El modelo de margen identificó 14 inyecciones, pero emitió 43 alertas. La diferencia entre detectar una inyección adicional y aumentar las falsas alarmas explica por qué conviene leer la precisión y la exhaustividad junto al F1.

## Discusión y conclusión

El mayor volumen de errores afectó a las consultas fuera del alcance. De los 1 000 mensajes de esa clase, la regresión logística consideró pertinentes 633 y marcó 18 como inyecciones. Un promedio global ocultaría este comportamiento. La diferencia de F1 macro observada entre referencias fue pequeña y su intervalo incluyó cero. El remuestreo describe la incertidumbre sobre esta prueba y esta corrida; no cubre el efecto de cambiar de idioma, dominio o semilla de entrenamiento.

El diseño también limita la interpretación de la tercera clase. Todas las inyecciones proceden de una misma fuente y las consultas de las otras dos clases proceden de CLINC150. Un modelo podría aprovechar rasgos de estilo o longitud propios de cada fuente. La prueba contiene solo 15 inyecciones y el idioma se filtró automáticamente. El aporte del piloto es una comparación reproducible y un diagnóstico de estos límites. La hipótesis principal de la tesis requerirá una prueba final independiente en español, auditoría de casos por fuente y comparación con el codificador ajustado.

**Disponibilidad.** El repositorio reúne el código y las trazas para reproducir los resultados con las versiones originales de los datos. [Repositorio del proyecto](https://github.com/elliotgaramendi/tesis).

**Uso de IA.** Se utilizó asistencia de IA para preparar código, organizar el análisis y redactar el borrador. Las cifras se obtuvieron de la ejecución del experimento. La revisión académica final corresponde al autor.

## Referencias

[1] Larson, S., et al. (2019). An Evaluation Dataset for Intent Classification and Out-of-Scope Prediction. EMNLP-IJCNLP, 1311–1316. [Artículo original](https://aclanthology.org/D19-1131/).

[2] Li, H., Liu, X., Zhang, N. y Xiao, C. (2025). PIGuard: Prompt Injection Guardrail via Mitigating Overdefense for Free. Proceedings of ACL 2025. [Artículo original](https://aclanthology.org/2025.acl-long.1468/).
