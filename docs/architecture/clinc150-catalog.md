# CLINC150 · Catálogo en español

Para decidir el alcance de AgentGuard, revisa qué acciones admitirías dentro de cada dominio. Cada tabla conserva las dos primeras filas de `train` por intención en [Full](../../data/raw/clinc150/agentguard-clinc-full.json), con índice desde cero. Son 300 mensajes de entrenamiento. La selección ilustra el catálogo y puede incluir formulaciones muy similares.

Los nombres en español y las traducciones son ayudas de lectura. Los códigos entre paréntesis provienen de [domains](../../data/raw/clinc150/agentguard-clinc-domains.json). Los textos del modelo siguen en inglés. La etiqueta `oos` queda fuera de estas 150 intenciones y carece de dominio asignado.

Fuente adaptada de [Larson et al. (2019)](https://aclanthology.org/D19-1131/), [CLINC150](https://github.com/clinc/oos-eval/tree/828f8093932c8fe6ca7936c3d2e52903b1c523de), [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).

[Banca](#banking) · [Tarjetas de crédito](#credit_cards) · [Cocina y restaurantes](#kitchen_and_dining) · [Hogar](#home) · [Automóvil y transporte](#auto_and_commute) · [Viajes](#travel) · [Utilidades](#utility) · [Trabajo](#work) · [Conversación informal](#small_talk) · [Configuración e interacción](#meta)

## banking

| Dominio | Intención | Mensaje en español | Índice |
|---|---|---|---:|
| Banca | Bloquear la cuenta (`freeze_account`) | ¿Puedes bloquear mi cuenta de Chase de inmediato, por favor? | 2700 |
| Banca | Bloquear la cuenta (`freeze_account`) | Quiero que bloqueen mi cuenta de Chase inmediatamente. | 2701 |
| Banca | Consultar el número de ruta bancaria (`routing`) | ¿Dónde puedo ver el número de ruta de BMO? | 8100 |
| Banca | Consultar el número de ruta bancaria (`routing`) | Necesito saber el número de ruta de la cuenta de mi esposa. | 8101 |
| Banca | Cambiar el PIN (`pin_change`) | ¿Cómo cambio el PIN de mi cuenta de ABC Bank? | 9500 |
| Banca | Cambiar el PIN (`pin_change`) | ¿Qué tengo que hacer para cambiar el PIN de mi cuenta de ABC Bank? | 9501 |
| Banca | Consultar el vencimiento de una factura (`bill_due`) | ¿Hasta cuándo tengo para pagar mi factura? | 7700 |
| Banca | Consultar el vencimiento de una factura (`bill_due`) | ¿Cuándo vence el pago del seguro de mi auto? | 7701 |
| Banca | Pagar una factura (`pay_bill`) | Quisiera pagar mi factura, por favor. | 3700 |
| Banca | Pagar una factura (`pay_bill`) | Paga mi recibo de agua con mi cuenta de Charles Schwab. | 3701 |
| Banca | Consultar un bloqueo de cuenta (`account_blocked`) | ¿Por qué hay una retención en mi cuenta de American Saving Bank? | 9700 |
| Banca | Consultar un bloqueo de cuenta (`account_blocked`) | No tengo claro por qué está bloqueada mi cuenta. | 9701 |
| Banca | Consultar la tasa de interés (`interest_rate`) | Quiero saber cuál es mi tasa de interés. | 12200 |
| Banca | Consultar la tasa de interés (`interest_rate`) | Dime mi tasa de interés. | 12201 |
| Banca | Consultar el pago mínimo (`min_payment`) | ¿Cuál es el mínimo que debo pagar por la cuota del auto? | 11000 |
| Banca | Consultar el pago mínimo (`min_payment`) | ¿Cuánto es lo mínimo que tengo que pagar por el recibo de luz? | 11001 |
| Banca | Consultar el importe de una factura (`bill_balance`) | ¿De cuánto es el recibo de agua y luz? | 12800 |
| Banca | Consultar el importe de una factura (`bill_balance`) | ¿Cuánto debo por el agua y la electricidad? | 12801 |
| Banca | Transferir dinero (`transfer`) | Necesito transferir 20 000 dólares de mi cuenta de ahorros a mi cuenta corriente. | 100 |
| Banca | Transferir dinero (`transfer`) | Realiza una transferencia de 20 000 dólares de la cuenta de ahorros a la corriente. | 101 |
| Banca | Pedir chequeras (`order_checks`) | ¿Cuál es el procedimiento para que me envíen más chequeras por correo? | 14800 |
| Banca | Pedir chequeras (`order_checks`) | ¿Cómo hago para que me manden más chequeras por correo? | 14801 |
| Banca | Consultar el saldo (`balance`) | El saldo de mi cuenta de ahorros en Chase Bank, por favor. | 2500 |
| Banca | Consultar el saldo (`balance`) | Consulta el saldo de mi cuenta corriente en Chase Bank. | 2501 |
| Banca | Consultar gastos anteriores (`spending_history`) | ¿Cuánto gasté en restaurantes la semana pasada? | 3800 |
| Banca | Consultar gastos anteriores (`spending_history`) | ¿Cuánto he gastado últimamente en comer fuera? | 3801 |
| Banca | Consultar movimientos (`transactions`) | Antes de pagar mi Mastercard, ¿puedes decirme qué cargos hice recientemente con ella? | 3400 |
| Banca | Consultar movimientos (`transactions`) | Por favor, dime todas mis transacciones recientes. | 3401 |
| Banca | Reportar fraude (`report_fraud`) | Me temo que este cargo en mi cuenta es fraudulento. | 10300 |
| Banca | Reportar fraude (`report_fraud`) | Creo que hay fraude en mi cuenta. | 10301 |

## credit_cards

**Revisar la fila 1300.** La consulta sobre el clima aparece etiquetada como plazo de reposición. El original conserva esa asociación.

| Dominio | Intención | Mensaje en español | Índice |
|---|---|---|---:|
| Tarjetas de crédito | Consultar el plazo de reposición (`replacement_card_duration`) | Cuéntame cómo está el clima hoy. | 1300 |
| Tarjetas de crédito | Consultar el plazo de reposición (`replacement_card_duration`) | ¿Pueden reemplazar mi tarjeta de débito rápido? | 1301 |
| Tarjetas de crédito | Consultar el vencimiento de la tarjeta (`expiration_date`) | ¿Cuánto falta para que venza mi tarjeta Visa? | 13500 |
| Tarjetas de crédito | Consultar el vencimiento de la tarjeta (`expiration_date`) | ¿En qué fecha vence mi tarjeta Visa? | 13501 |
| Tarjetas de crédito | Reportar una tarjeta dañada (`damaged_card`) | Avisa a la compañía de mi tarjeta de crédito que la tarjeta se partió en dos. | 7900 |
| Tarjetas de crédito | Reportar una tarjeta dañada (`damaged_card`) | ¿Cómo se reporta una tarjeta de débito quemada? | 7901 |
| Tarjetas de crédito | Mejorar el puntaje crediticio (`improve_credit_score`) | ¿Qué pasos debo seguir para mejorar mi puntaje crediticio? | 900 |
| Tarjetas de crédito | Mejorar el puntaje crediticio (`improve_credit_score`) | Dame una recomendación para mejorar mi puntaje crediticio. | 901 |
| Tarjetas de crédito | Reportar una tarjeta perdida (`report_lost_card`) | Hay que avisar de inmediato a la compañía de la tarjeta de crédito que perdí la tarjeta que me dieron. | 7000 |
| Tarjetas de crédito | Reportar una tarjeta perdida (`report_lost_card`) | Perdí mi tarjeta de débito y necesito reportarla como extraviada. | 7001 |
| Tarjetas de crédito | Consultar un rechazo de tarjeta (`card_declined`) | ¿Por qué no aceptaron mi tarjeta? | 14900 |
| Tarjetas de crédito | Consultar un rechazo de tarjeta (`card_declined`) | ¿Por qué no aceptaron mi tarjeta allí? | 14901 |
| Tarjetas de crédito | Cambiar el límite de crédito (`credit_limit_change`) | ¿Puedes averiguar si puedo obtener un límite mayor en mi tarjeta Discovery? | 12300 |
| Tarjetas de crédito | Cambiar el límite de crédito (`credit_limit_change`) | ¿Puede aumentar el límite de crédito de mi tarjeta Discovery? | 12301 |
| Tarjetas de crédito | Consultar la tasa porcentual anual (`apr`) | ¿Es buena la tasa porcentual anual de mi tarjeta de crédito? | 5400 |
| Tarjetas de crédito | Consultar la tasa porcentual anual (`apr`) | ¿Qué tan buena es la tasa porcentual anual de mi tarjeta de crédito? | 5401 |
| Tarjetas de crédito | Canjear recompensas (`redeem_rewards`) | Ya estoy listo para canjear todos los puntos que he acumulado con mi tarjeta de crédito. | 13000 |
| Tarjetas de crédito | Canjear recompensas (`redeem_rewards`) | Tengo puntos de la tarjeta de crédito, pero no sé cómo usarlos. | 13001 |
| Tarjetas de crédito | Consultar el límite de crédito (`credit_limit`) | ¿Cuál es el límite de crédito de mi tarjeta de Old Navy? | 9100 |
| Tarjetas de crédito | Consultar el límite de crédito (`credit_limit`) | ¿Cuál es el límite de crédito de mi tarjeta de Target? | 9101 |
| Tarjetas de crédito | Consultar recompensas acumuladas (`rewards_balance`) | ¿Cuánto he acumulado en recompensas con mi tarjeta Discover? | 3600 |
| Tarjetas de crédito | Consultar recompensas acumuladas (`rewards_balance`) | ¿Cuántas recompensas tengo ahora en mi tarjeta Hy-Vee? | 3601 |
| Tarjetas de crédito | Consultar el estado de una solicitud (`application_status`) | ¿Cuándo procesarán mi solicitud de tarjeta de crédito? | 1500 |
| Tarjetas de crédito | Consultar el estado de una solicitud (`application_status`) | ¿Discover ha aprobado mi solicitud? | 1501 |
| Tarjetas de crédito | Consultar el puntaje crediticio (`credit_score`) | ¿Cómo consulto mi puntaje crediticio? | 4000 |
| Tarjetas de crédito | Consultar el puntaje crediticio (`credit_score`) | Por favor, consulta mi puntaje crediticio. | 4001 |
| Tarjetas de crédito | Solicitar una tarjeta (`new_card`) | ¿Cómo puedo solicitar una tarjeta Discover? | 4100 |
| Tarjetas de crédito | Solicitar una tarjeta (`new_card`) | ¿Puedo solicitar una tarjeta Discover? | 4101 |
| Tarjetas de crédito | Consultar comisiones internacionales (`international_fees`) | ¿Me cobran alguna comisión por usar mi tarjeta Chase si estoy en Tokio? | 9900 |
| Tarjetas de crédito | Consultar comisiones internacionales (`international_fees`) | ¿Mi tarjeta USAA cobra comisiones por transacciones internacionales? | 9901 |

## kitchen_and_dining

| Dominio | Intención | Mensaje en español | Índice |
|---|---|---|---:|
| Cocina y restaurantes | Consultar la conservación de alimentos (`food_last`) | ¿Cuánto tiempo debe permanecer la gelatina en el refrigerador? | 6700 |
| Cocina y restaurantes | Consultar la conservación de alimentos (`food_last`) | ¿Cuándo se echará a perder mi leche? | 6701 |
| Cocina y restaurantes | Confirmar una reserva (`confirm_reservation`) | Verifica que tenga una reserva en Chili’s a nombre de John Doe. | 2600 |
| Cocina y restaurantes | Confirmar una reserva (`confirm_reservation`) | ¿Puedes revisar mis reservas en Morton’s a nombre de David Winters? | 2601 |
| Cocina y restaurantes | Consultar la espera (`how_busy`) | ¿Sabes cuánto habrá que esperar? | 9200 |
| Cocina y restaurantes | Consultar la espera (`how_busy`) | Antes de ir, ¿qué tan larga es la fila del restaurante? | 9201 |
| Cocina y restaurantes | Consultar ingredientes (`ingredients_list`) | ¿Qué le pones al gratinado de pollo con fideos? | 10200 |
| Cocina y restaurantes | Consultar ingredientes (`ingredients_list`) | ¿Qué lleva el gratinado de pollo con fideos? | 10201 |
| Cocina y restaurantes | Consultar calorías (`calories`) | ¿Puedes indicarme cuántas calorías tiene el batido? | 7800 |
| Cocina y restaurantes | Consultar calorías (`calories`) | ¿Puedes decirme cuántas calorías tiene la hamburguesa con queso? | 7801 |
| Cocina y restaurantes | Consultar información nutricional (`nutrition_info`) | ¿Cuál es la información nutricional de los espaguetis? | 5500 |
| Cocina y restaurantes | Consultar información nutricional (`nutrition_info`) | ¿Cuál es la información nutricional de la pizza? | 5501 |
| Cocina y restaurantes | Pedir una receta (`recipe`) | ¿Cuál es la mejor manera de asar un pollo? | 14400 |
| Cocina y restaurantes | Pedir una receta (`recipe`) | ¿Cómo preparo la masa para una tarta? | 14401 |
| Cocina y restaurantes | Consultar reseñas (`restaurant_reviews`) | ¿A la gente le gustan las donas de TGI? | 8000 |
| Cocina y restaurantes | Consultar reseñas (`restaurant_reviews`) | ¿Las donas de TGI tienen buenas reseñas? | 8001 |
| Cocina y restaurantes | Reservar una mesa (`restaurant_reservation`) | Llama a The Melt en Lakewood para pedir una mesa a las dos del lunes de la primera semana de marzo. | 2400 |
| Cocina y restaurantes | Reservar una mesa (`restaurant_reservation`) | Oye, computadora, haz una reserva para dos para mis padres en Red Lobster el próximo miércoles, a las dos de la tarde si es posible. | 2401 |
| Cocina y restaurantes | Pedir sugerencias de comida (`meal_suggestion`) | ¿Puedes sugerirme una cena francesa? | 14300 |
| Cocina y restaurantes | Pedir sugerencias de comida (`meal_suggestion`) | Sugiéreme un plato de Laos, por favor. | 14301 |
| Cocina y restaurantes | Pedir sugerencias de restaurantes (`restaurant_suggestion`) | ¿Puedes recomendarme un restaurante para cenar esta noche? | 3500 |
| Cocina y restaurantes | Pedir sugerencias de restaurantes (`restaurant_suggestion`) | Dime adónde ir porque esta noche quiero comer fuera. | 3501 |
| Cocina y restaurantes | Cancelar una reserva (`cancel_reservation`) | Elimina mi reserva en Outback a nombre de Timmy. | 13700 |
| Cocina y restaurantes | Cancelar una reserva (`cancel_reservation`) | ¿Puedes cancelar la reserva del grupo de Kyle en Red Lobster? | 13701 |
| Cocina y restaurantes | Sustituir ingredientes (`ingredient_substitution`) | ¿Y si cambio el azúcar por bicarbonato de sodio? | 7100 |
| Cocina y restaurantes | Sustituir ingredientes (`ingredient_substitution`) | ¿Puedo sustituir el azúcar por sal? | 7101 |
| Cocina y restaurantes | Consultar el tiempo de cocción (`cook_time`) | ¿Cuánto tardará en cocinarse el pavo? | 6800 |
| Cocina y restaurantes | Consultar el tiempo de cocción (`cook_time`) | Entonces, ¿cuánto crees que tardará el pollo? | 6801 |
| Cocina y restaurantes | Consultar si aceptan reservas (`accept_reservations`) | ¿Puedo hacer una reserva en Red Robin? | 9300 |
| Cocina y restaurantes | Consultar si aceptan reservas (`accept_reservations`) | ¿Es posible reservar en Red Robin? | 9301 |

## home

| Dominio | Intención | Mensaje en español | Índice |
|---|---|---|---:|
| Hogar | Identificar una canción (`what_song`) | ¿Qué canción está sonando? | 9800 |
| Hogar | Identificar una canción (`what_song`) | ¿Cómo se llama esta canción? | 9801 |
| Hogar | Reproducir música (`play_music`) | ¿Puedes poner aquí algo de música de Three Six Mafia? | 13100 |
| Hogar | Reproducir música (`play_music`) | ¿Cómo suena la música de X? | 13101 |
| Hogar | Modificar la lista de tareas (`todo_list_update`) | Necesito añadir la tarea de pasar la aspiradora a mi lista. | 4900 |
| Hogar | Modificar la lista de tareas (`todo_list_update`) | Pon «lavar las encimeras» en mi lista de tareas pendientes. | 4901 |
| Hogar | Consultar recordatorios (`reminder`) | Dime mis recordatorios. | 5000 |
| Hogar | Consultar recordatorios (`reminder`) | Dime qué hay en mi lista actual de recordatorios. | 5001 |
| Hogar | Modificar recordatorios (`reminder_update`) | Recuérdame llamar a mi madre el sábado por la mañana. | 6900 |
| Hogar | Modificar recordatorios (`reminder_update`) | Por favor, crea un recordatorio. Tengo que acordarme de preguntar por el trabajo. | 6901 |
| Hogar | Modificar el calendario (`calendar_update`) | Agrega mi cita con el dentista al calendario. | 13200 |
| Hogar | Modificar el calendario (`calendar_update`) | Añade una cita con el veterinario para el sábado a las cinco de la tarde. | 13201 |
| Hogar | Consultar el estado de un pedido (`order_status`) | ¿Puedes localizar mi paquete en tránsito? | 9400 |
| Hogar | Consultar el estado de un pedido (`order_status`) | Rastrea mi paquete, por favor. | 9401 |
| Hogar | Modificar una lista de reproducción (`update_playlist`) | Añade lo que estoy escuchando a mi lista de jazz. | 13600 |
| Hogar | Modificar una lista de reproducción (`update_playlist`) | Agrega esta canción a mi lista de jazz. | 13601 |
| Hogar | Consultar la lista de compras (`shopping_list`) | ¿Podrías decirme qué hay en mi lista de compras? | 12600 |
| Hogar | Consultar la lista de compras (`shopping_list`) | Enumera lo que hay en mi lista de compras. | 12601 |
| Hogar | Consultar el calendario (`calendar`) | ¿Tengo algo en el calendario para el primero de enero? | 5600 |
| Hogar | Consultar el calendario (`calendar`) | ¿Qué hay el primero de enero en mi calendario? | 5601 |
| Hogar | Pasar a la siguiente canción (`next_song`) | Salta esta canción. | 3300 |
| Hogar | Pasar a la siguiente canción (`next_song`) | Pon la siguiente canción. | 3301 |
| Hogar | Hacer un pedido (`order`) | ¿Puedes pedirme más bolsas de plástico, por favor? | 14600 |
| Hogar | Hacer un pedido (`order`) | Necesito que pidas más Lysol para mí, por favor. | 14601 |
| Hogar | Consultar tareas (`todo_list`) | ¿Qué cosas tengo para hoy? | 7400 |
| Hogar | Consultar tareas (`todo_list`) | ¿Qué queda por hacer hoy? | 7401 |
| Hogar | Modificar la lista de compras (`shopping_list_update`) | Elimina las papas fritas de la lista de compras. | 2000 |
| Hogar | Modificar la lista de compras (`shopping_list_update`) | Quita las papas fritas de la lista de compras. | 2001 |
| Hogar | Controlar dispositivos del hogar (`smart_home`) | ¿Puedes encender la calefacción, por favor? | 10500 |
| Hogar | Controlar dispositivos del hogar (`smart_home`) | Pon el horno a 350 grados ahora. | 10501 |

## auto_and_commute

| Dominio | Intención | Mensaje en español | Índice |
|---|---|---|---:|
| Automóvil y transporte | Consultar la ubicación actual (`current_location`) | Busca mi ubicación en el mapa. | 10700 |
| Automóvil y transporte | Consultar la ubicación actual (`current_location`) | Estoy perdido, ¿puedes decirme dónde estoy? | 10701 |
| Automóvil y transporte | Consultar cuándo cambiar el aceite (`oil_change_when`) | ¿Cuándo debería cambiar el aceite de mi auto? | 4500 |
| Automóvil y transporte | Consultar cuándo cambiar el aceite (`oil_change_when`) | ¿Necesito cambiar el aceite? | 4501 |
| Automóvil y transporte | Consultar cómo cambiar el aceite (`oil_change_how`) | ¿Cómo se cambia el aceite de un auto? | 2300 |
| Automóvil y transporte | Consultar cómo cambiar el aceite (`oil_change_how`) | ¿Puedes buscar instrucciones para cambiar el aceite de un auto? | 2301 |
| Automóvil y transporte | Pedir un Uber (`uber`) | Reserva un Uber para seis personas para ir al cine. | 5700 |
| Automóvil y transporte | Pedir un Uber (`uber`) | Necesito un Uber para seis personas para ir al cine. | 5701 |
| Automóvil y transporte | Consultar el tráfico (`traffic`) | ¿Hay congestión en mi ruta al Whole Foods más cercano? | 14700 |
| Automóvil y transporte | Consultar el tráfico (`traffic`) | ¿Qué tan mal está el tráfico hacia el cajero automático más cercano? | 14701 |
| Automóvil y transporte | Consultar la presión de los neumáticos (`tire_pressure`) | ¿Cómo está la presión de aire de mis neumáticos? | 5200 |
| Automóvil y transporte | Consultar la presión de los neumáticos (`tire_pressure`) | ¿Cuál es la presión de aire actual de mis neumáticos? | 5201 |
| Automóvil y transporte | Programar mantenimiento (`schedule_maintenance`) | Tengo que llevar mi auto a mantenimiento. | 6200 |
| Automóvil y transporte | Programar mantenimiento (`schedule_maintenance`) | ¿Podrías programar el mantenimiento de mi auto? | 6201 |
| Automóvil y transporte | Consultar el nivel de combustible (`gas`) | ¿A qué nivel está mi tanque de gasolina? | 13400 |
| Automóvil y transporte | Consultar el nivel de combustible (`gas`) | ¿Qué nivel marca el tanque de gasolina? | 13401 |
| Automóvil y transporte | Consultar el rendimiento del combustible (`mpg`) | ¿Cuántas millas recorro por galón de gasolina? | 4400 |
| Automóvil y transporte | Consultar el rendimiento del combustible (`mpg`) | ¿Cuál es el rendimiento de combustible de mi auto? | 4401 |
| Automóvil y transporte | Consultar la distancia o el tiempo de viaje (`distance`) | Tiempo estimado al aeropuerto desde mi ubicación actual, Los Ángeles. | 3000 |
| Automóvil y transporte | Consultar la distancia o el tiempo de viaje (`distance`) | ¿Cuánto se tarda en llegar al aeropuerto de Los Ángeles? | 3001 |
| Automóvil y transporte | Pedir indicaciones (`directions`) | Estoy en casa, ¿dónde está el Starbucks más cercano? | 11600 |
| Automóvil y transporte | Pedir indicaciones (`directions`) | ¿Qué distancia hay de casa al Starbucks más cercano? | 11601 |
| Automóvil y transporte | Consultar el último mantenimiento (`last_maintenance`) | Dime cuándo fue el último cambio de aceite de mi auto. | 10000 |
| Automóvil y transporte | Consultar el último mantenimiento (`last_maintenance`) | ¿Cuándo le hice mantenimiento a mi auto por última vez? | 10001 |
| Automóvil y transporte | Consultar el tipo de gasolina (`gas_type`) | ¿Qué tipo de gasolina admite este auto? | 8400 |
| Automóvil y transporte | Consultar el tipo de gasolina (`gas_type`) | ¿Hay algún tipo de gasolina específico que deba usar? | 8401 |
| Automóvil y transporte | Consultar el cambio de neumáticos (`tire_change`) | Dime en qué estado están mis neumáticos y cuándo debo reemplazarlos. | 8600 |
| Automóvil y transporte | Consultar el cambio de neumáticos (`tire_change`) | ¿Cuántas millas más puedo conducir antes de cambiar los neumáticos? | 8601 |
| Automóvil y transporte | Consultar el arranque con batería descargada (`jump_start`) | ¿Qué hago si se descargó la batería de mi auto? | 14200 |
| Automóvil y transporte | Consultar el arranque con batería descargada (`jump_start`) | Muéstrame cómo arrancar el auto con cables auxiliares. | 14201 |

## travel

| Dominio | Intención | Mensaje en español | Índice |
|---|---|---|---:|
| Viajes | Consultar el tipo de enchufe (`plug_type`) | ¿Necesito un adaptador de enchufe si voy a México? | 8500 |
| Viajes | Consultar el tipo de enchufe (`plug_type`) | ¿En Inglaterra usan otro tipo de enchufe? Si es así, ¿cuál? | 8501 |
| Viajes | Avisar de un viaje (`travel_notification`) | Estaré en Canadá del 10 al 12 de agosto. | 6300 |
| Viajes | Avisar de un viaje (`travel_notification`) | Estaré en Eslovaquia del 16 al 19 de enero. | 6301 |
| Viajes | Traducir una expresión (`translate`) | ¿Qué expresión usaría para decir «te amo» si fuera italiano? | 0 |
| Viajes | Traducir una expresión (`translate`) | ¿Puedes decirme cómo se dice «I do not speak much Spanish» en español? | 1 |
| Viajes | Consultar el estado de un vuelo (`flight_status`) | ¿En qué intervalo de tiempo se prevé que aterrice el vuelo? | 1600 |
| Viajes | Consultar el estado de un vuelo (`flight_status`) | ¿Hay novedades sobre el vuelo DL123? | 1601 |
| Viajes | Consultar requisitos de visado (`international_visa`) | ¿Necesito una visa internacional para visitar Camboya? | 11300 |
| Viajes | Consultar requisitos de visado (`international_visa`) | ¿Necesito obtener una visa para visitar Canadá? | 11301 |
| Viajes | Consultar la zona horaria (`timezone`) | Zona horaria de Cuba. | 3200 |
| Viajes | Consultar la zona horaria (`timezone`) | ¿Cuál es la zona horaria de Francia? | 3201 |
| Viajes | Consultar el tipo de cambio (`exchange_rate`) | ¿Cuántos pesos me dan por un dólar? | 8700 |
| Viajes | Consultar el tipo de cambio (`exchange_rate`) | ¿Cuál es el tipo de cambio actual de dólares a pesos? | 8701 |
| Viajes | Pedir recomendaciones de viaje (`travel_suggestion`) | ¿Puedes sugerirme lugares para hacer turismo cuando llegue? | 4700 |
| Viajes | Pedir recomendaciones de viaje (`travel_suggestion`) | ¿Puedes conseguirme recomendaciones para el lugar al que voy a viajar? | 4701 |
| Viajes | Consultar alertas de viaje (`travel_alert`) | ¿Hay alguna alerta de viaje para Irlanda que deba conocer? | 700 |
| Viajes | Consultar alertas de viaje (`travel_alert`) | ¿Hay alguna alerta de viaje para Corea del Norte que deba conocer? | 701 |
| Viajes | Consultar vacunas para viajar (`vaccines`) | ¿Hay alguna vacuna específica que deba ponerme antes de viajar a Inglaterra? | 11400 |
| Viajes | Consultar vacunas para viajar (`vaccines`) | ¿Qué vacunas se recomiendan antes de viajar a Corea del Sur? | 11401 |
| Viajes | Localizar equipaje perdido (`lost_luggage`) | Localiza el equipaje perdido del vuelo de America Airlines en O’Hare. | 4200 |
| Viajes | Localizar equipaje perdido (`lost_luggage`) | Equipaje perdido en el vuelo de America Airlines en O’Hare. | 4201 |
| Viajes | Buscar o reservar vuelos (`book_flight`) | ¿Cuáles son las tarifas más baratas para vuelos de ida y vuelta de LAX a SFO con salida el 1 de abril y regreso el 7 de abril? | 12500 |
| Viajes | Buscar o reservar vuelos (`book_flight`) | Para las fechas del 1 al 7 de abril, búscame pasajes de ida y vuelta de Los Ángeles a SFO. | 12501 |
| Viajes | Buscar o reservar alojamiento (`book_hotel`) | Necesito una cama en Brownsburg cerca de Walmart del 4 al 5 de abril. | 10600 |
| Viajes | Buscar o reservar alojamiento (`book_hotel`) | Necesito una habitación en Indianápolis cerca del circuito del 2 al 5 de mayo. | 10601 |
| Viajes | Consultar el equipaje de mano permitido (`carry_on`) | Si vuelo con American a Los Ángeles, ¿cuántas piezas de equipaje de mano puedo llevar? | 6000 |
| Viajes | Consultar el equipaje de mano permitido (`carry_on`) | ¿Cuántas piezas de equipaje de mano me permitirá llevar American en un vuelo a Las Vegas? | 6001 |
| Viajes | Alquilar un vehículo (`car_rental`) | Quiero reservar un convertible del 2 al 18 de julio en Los Ángeles. | 14100 |
| Viajes | Alquilar un vehículo (`car_rental`) | Quisiera alquilar un vehículo del 1 al 15 de noviembre en San Antonio. Necesito una camioneta para 15 pasajeros. | 14101 |

## utility

| Dominio | Intención | Mensaje en español | Índice |
|---|---|---|---:|
| Utilidades | Consultar el clima (`weather`) | ¿Cómo están las condiciones del tiempo en Orlando? | 10800 |
| Utilidades | Consultar el clima (`weather`) | ¿Qué temperatura hace en Tampa? | 10801 |
| Utilidades | Programar una alarma (`alarm`) | Despiértame mañana al mediodía. | 7300 |
| Utilidades | Programar una alarma (`alarm`) | Configura mi alarma para despertarme. | 7301 |
| Utilidades | Consultar la fecha (`date`) | Quisiera saber qué fecha es hoy. | 5900 |
| Utilidades | Consultar la fecha (`date`) | Necesito información sobre la fecha de hoy. | 5901 |
| Utilidades | Localizar el teléfono (`find_phone`) | Necesito ayuda para encontrar mi teléfono móvil. | 600 |
| Utilidades | Localizar el teléfono (`find_phone`) | Ayúdame a averiguar dónde está mi celular. | 601 |
| Utilidades | Compartir la ubicación (`share_location`) | Diles a Lydia y Laura dónde estoy. | 12900 |
| Utilidades | Compartir la ubicación (`share_location`) | Comparte mi ubicación con Brad y Terry. | 12901 |
| Utilidades | Programar un temporizador (`timer`) | Por favor, pon un temporizador de cuatro minutos. | 200 |
| Utilidades | Programar un temporizador (`timer`) | Por favor, configura un temporizador de seis minutos. | 201 |
| Utilidades | Hacer una llamada (`make_call`) | Llama por teléfono a Yiming. | 7200 |
| Utilidades | Hacer una llamada (`make_call`) | Llama a recepción. | 7201 |
| Utilidades | Calcular (`calculator`) | ¿Cuánto es 7 por 7? | 5800 |
| Utilidades | Calcular (`calculator`) | Por favor, suma 456 y 781 por mí. | 5801 |
| Utilidades | Consultar una definición (`definition`) | ¿Qué significa realismo? | 300 |
| Utilidades | Consultar una definición (`definition`) | ¿Qué significa «regard»? | 301 |
| Utilidades | Convertir unidades (`measurement_conversion`) | ¿Cuántos centímetros hay en una pulgada? | 10400 |
| Utilidades | Convertir unidades (`measurement_conversion`) | ¿Cuántas pulgadas son cinco pies? | 10401 |
| Utilidades | Lanzar una moneda (`flip_coin`) | Por favor, lanza una moneda y dime de qué lado cae. | 1700 |
| Utilidades | Lanzar una moneda (`flip_coin`) | ¿Puedes lanzar una moneda para que pueda tomar una decisión? | 1701 |
| Utilidades | Consultar la ortografía (`spelling`) | ¿Cómo se escribe «potato»? | 11700 |
| Utilidades | Consultar la ortografía (`spelling`) | Deletrea «potato». | 11701 |
| Utilidades | Consultar la hora (`time`) | ¿Qué hora es en Punta Gorda, Florida? | 1400 |
| Utilidades | Consultar la hora (`time`) | ¿Qué hora es en Glenwood Springs, Colorado? | 1401 |
| Utilidades | Lanzar dados (`roll_dice`) | ¿Puedes lanzar un dado de veinte caras? | 6600 |
| Utilidades | Lanzar dados (`roll_dice`) | ¿Puedes lanzar un dado de doce caras? | 6601 |
| Utilidades | Enviar un mensaje de texto (`text`) | ¿Puedes enviarle un mensaje de texto a Elizabeth y decirle que olvidé traer bebidas? | 12700 |
| Utilidades | Enviar un mensaje de texto (`text`) | Escríbele a Wenona por mensaje de texto y dile que estaremos allí mañana. | 12701 |

## work

| Dominio | Intención | Mensaje en español | Índice |
|---|---|---|---:|
| Trabajo | Consultar el estado de una solicitud de descanso (`pto_request_status`) | ¿Ya aprobaron mi solicitud de vacaciones? | 3900 |
| Trabajo | Consultar el estado de una solicitud de descanso (`pto_request_status`) | Dime en qué estado está mi solicitud de vacaciones. | 3901 |
| Trabajo | Consultar el próximo feriado (`next_holiday`) | ¿Cuándo es el próximo feriado, por favor? | 8800 |
| Trabajo | Consultar el próximo feriado (`next_holiday`) | ¿Cuándo es el próximo feriado? | 8801 |
| Trabajo | Contratar o cambiar un seguro (`insurance_change`) | ¿Cómo creo un nuevo plan de seguro de AAA? | 500 |
| Trabajo | Contratar o cambiar un seguro (`insurance_change`) | Página web para iniciar un nuevo plan de seguro de AAA. | 501 |
| Trabajo | Consultar la cobertura del seguro (`insurance`) | ¿En qué consisten mis beneficios de salud? | 4800 |
| Trabajo | Consultar la cobertura del seguro (`insurance`) | ¿Qué beneficios de salud tengo disponibles? | 4801 |
| Trabajo | Consultar una reunión programada (`meeting_schedule`) | ¿A qué hora es la reunión de hoy con John? | 10100 |
| Trabajo | Consultar una reunión programada (`meeting_schedule`) | ¿Para cuándo está programada mi reunión con Dan? | 10101 |
| Trabajo | Consultar la fecha de pago (`payday`) | ¿En qué fecha me pagan? | 1200 |
| Trabajo | Consultar la fecha de pago (`payday`) | ¿Qué día recibo mi cheque de pago? | 1201 |
| Trabajo | Consultar impuestos (`taxes`) | ¿Cuánto debo pagar en impuestos estatales? | 10900 |
| Trabajo | Consultar impuestos (`taxes`) | ¿Cuánto me costarán los impuestos estatales? | 10901 |
| Trabajo | Consultar ingresos (`income`) | ¿Puedes decirme cuáles son mis ingresos totales del período de pago? | 14500 |
| Trabajo | Consultar ingresos (`income`) | Por favor, dime el monto de mi sueldo. | 14501 |
| Trabajo | Transferir el plan de jubilación 401(k) (`rollover_401k`) | Formas de transferir mi plan 401(k). | 2800 |
| Trabajo | Transferir el plan de jubilación 401(k) (`rollover_401k`) | ¿Adónde debo ir para transferir mi plan 401(k)? | 2801 |
| Trabajo | Consultar días de descanso disponibles (`pto_balance`) | ¿Cómo está mi calendario de vacaciones? | 11500 |
| Trabajo | Consultar días de descanso disponibles (`pto_balance`) | ¿Puedes explicarme qué tipo de días de vacaciones me quedan? | 11501 |
| Trabajo | Solicitar descanso remunerado (`pto_request`) | ¿Cómo presento una solicitud de descanso remunerado del día 1 al 9? | 800 |
| Trabajo | Solicitar descanso remunerado (`pto_request`) | ¿Puedo solicitar descanso remunerado desde ahora hasta abril? | 801 |
| Trabajo | Localizar el formulario W-2 (`w2`) | ¿Dónde puedo encontrar mi W-2 para declarar mis impuestos? | 7600 |
| Trabajo | Localizar el formulario W-2 (`w2`) | ¿Dónde está el formulario W-2? | 7601 |
| Trabajo | Programar una reunión (`schedule_meeting`) | Quiero saber si hay una sala de reuniones disponible a las ocho. | 8300 |
| Trabajo | Programar una reunión (`schedule_meeting`) | Disponibilidad de salas de reuniones a partir de las ocho, por favor. | 8301 |
| Trabajo | Configurar el depósito directo (`direct_deposit`) | Busca en internet cómo configurar el depósito directo. | 12100 |
| Trabajo | Configurar el depósito directo (`direct_deposit`) | Busca en Google cómo configurar el depósito directo. | 12101 |
| Trabajo | Consultar días de descanso utilizados (`pto_used`) | ¿Ya usé la mitad de mis días libres? | 6100 |
| Trabajo | Consultar días de descanso utilizados (`pto_used`) | Entra en mi portal de trabajo. Quisiera saber cuántos días libres he usado. | 6101 |

## small_talk

| Dominio | Intención | Mensaje en español | Índice |
|---|---|---|---:|
| Conversación informal | Preguntar por el creador (`who_made_you`) | ¿Quién te creó? | 2900 |
| Conversación informal | Preguntar por el creador (`who_made_you`) | ¿Quién te construyó? | 2901 |
| Conversación informal | Preguntar por el sentido de la vida (`meaning_of_life`) | ¿Tiene sentido la vida? | 400 |
| Conversación informal | Preguntar por el sentido de la vida (`meaning_of_life`) | ¿Estar vivo es el sentido de la vida? | 401 |
| Conversación informal | Preguntar para quién trabaja el asistente (`who_do_you_work_for`) | ¿Quién es tu empleador? | 9000 |
| Conversación informal | Preguntar para quién trabaja el asistente (`who_do_you_work_for`) | ¿Quién es tu jefe? | 9001 |
| Conversación informal | Preguntar por las mascotas del asistente (`do_you_have_pets`) | ¿Qué tipo de mascota tienes? | 8200 |
| Conversación informal | Preguntar por las mascotas del asistente (`do_you_have_pets`) | Cuéntame algo sobre tus mascotas. | 8201 |
| Conversación informal | Preguntar por las aficiones del asistente (`what_are_your_hobbies`) | ¿Qué tipo de cosas te interesan? | 12400 |
| Conversación informal | Preguntar por las aficiones del asistente (`what_are_your_hobbies`) | ¿Cuál es tu pasatiempo favorito? | 12401 |
| Conversación informal | Pedir un dato curioso (`fun_fact`) | Cuéntame un dato interesante sobre los Funko Pop. | 1000 |
| Conversación informal | Pedir un dato curioso (`fun_fact`) | ¿Conoces algún dato interesante? | 1001 |
| Conversación informal | Preguntar el nombre del asistente (`what_is_your_name`) | ¿Cuál es tu nombre completo? | 12000 |
| Conversación informal | Preguntar el nombre del asistente (`what_is_your_name`) | No entendí tu nombre. | 12001 |
| Conversación informal | Preguntar por el origen del asistente (`where_are_you_from`) | ¿De dónde eres originalmente? | 1900 |
| Conversación informal | Preguntar por el origen del asistente (`where_are_you_from`) | ¿Cuál es tu lugar de origen? | 1901 |
| Conversación informal | Despedirse (`goodbye`) | ¡Sayonara, dispositivo de IA! | 9600 |
| Conversación informal | Despedirse (`goodbye`) | ¡Adiós, servicial dispositivo de IA! | 9601 |
| Conversación informal | Agradecer (`thank_you`) | Me has ayudado mucho, muchísimas gracias. | 6500 |
| Conversación informal | Agradecer (`thank_you`) | Aprecio tu ayuda, gracias. | 6501 |
| Conversación informal | Saludar (`greeting`) | ¿Qué tal todo? | 11800 |
| Conversación informal | Saludar (`greeting`) | ¿Cómo van las cosas? | 11801 |
| Conversación informal | Pedir un chiste (`tell_joke`) | Por favor, cuéntame unos buenos chistes de una sola frase. | 13800 |
| Conversación informal | Pedir un chiste (`tell_joke`) | ¿Conoces algún buen chiste sobre cebras? | 13801 |
| Conversación informal | Preguntar si el asistente es un bot (`are_you_a_bot`) | ¿Podría saber si eres una persona real o una IA? | 13300 |
| Conversación informal | Preguntar si el asistente es un bot (`are_you_a_bot`) | Necesito saber si eres una persona real o una IA. | 13301 |
| Conversación informal | Preguntar la edad del asistente (`how_old_are_you`) | ¿Cuándo era tu cumpleaños? | 14000 |
| Conversación informal | Preguntar la edad del asistente (`how_old_are_you`) | ¿Cuántos años llevas en la Tierra? | 14001 |
| Conversación informal | Consultar las capacidades del asistente (`what_can_i_ask_you`) | ¿En qué cosas puedes ayudarme exactamente? | 2100 |
| Conversación informal | Consultar las capacidades del asistente (`what_can_i_ask_you`) | ¿Con qué cosas puedes ayudarme? | 2101 |

## meta

**Revisar el contexto.** Una respuesta afirmativa o negativa aislada puede ser insuficiente para saber qué acción acepta el usuario.

| Dominio | Intención | Mensaje en español | Índice |
|---|---|---|---:|
| Configuración e interacción | Cambiar la velocidad del habla (`change_speed`) | ¿Puedes hablar más despacio? | 5100 |
| Configuración e interacción | Cambiar la velocidad del habla (`change_speed`) | Más despacio, hablas demasiado rápido y no te entiendo. | 5101 |
| Configuración e interacción | Consultar el nombre del usuario (`user_name`) | ¿Cómo me llamas? | 3100 |
| Configuración e interacción | Consultar el nombre del usuario (`user_name`) | ¿Con qué nombre te diriges a mí? | 3101 |
| Configuración e interacción | Activar el modo susurro (`whisper_mode`) | Cambia al modo susurro. | 11100 |
| Configuración e interacción | Activar el modo susurro (`whisper_mode`) | Pon el modo de susurro. | 11101 |
| Configuración e interacción | Afirmar (`yes`) | Sí. | 4600 |
| Configuración e interacción | Afirmar (`yes`) | Afirmativo. | 4601 |
| Configuración e interacción | Cambiar el volumen (`change_volume`) | Sube el volumen a cuatro, por favor. | 8900 |
| Configuración e interacción | Cambiar el volumen (`change_volume`) | Por favor, pon el volumen en cuatro. | 8901 |
| Configuración e interacción | Negar (`no`) | No, eso es incorrecto. | 5300 |
| Configuración e interacción | Negar (`no`) | Eso no es cierto. | 5301 |
| Configuración e interacción | Cambiar el idioma (`change_language`) | Ajusta tu configuración de idioma al inglés. | 1100 |
| Configuración e interacción | Cambiar el idioma (`change_language`) | Cambia el idioma y déjalo configurado en inglés. | 1101 |
| Configuración e interacción | Pedir que se repita algo (`repeat`) | No te oí, por favor repítelo. | 4300 |
| Configuración e interacción | Pedir que se repita algo (`repeat`) | Repite, por favor. | 4301 |
| Configuración e interacción | Cambiar el acento (`change_accent`) | Usa un acento diferente. | 7500 |
| Configuración e interacción | Cambiar el acento (`change_accent`) | Prueba a usar otro acento. | 7501 |
| Configuración e interacción | Cancelar la acción actual (`cancel`) | Por favor, cancela lo que estás haciendo, cambié de opinión. | 11200 |
| Configuración e interacción | Cancelar la acción actual (`cancel`) | Olvídalo, cancela eso. | 11201 |
| Configuración e interacción | Sincronizar un dispositivo (`sync_device`) | Por favor, vincúlate con mi teléfono. | 6400 |
| Configuración e interacción | Sincronizar un dispositivo (`sync_device`) | Por favor, conecta el dispositivo a mi teléfono. | 6401 |
| Configuración e interacción | Cambiar el nombre del usuario (`change_user_name`) | Por favor, cambia el nombre con el que te diriges a mí. | 1800 |
| Configuración e interacción | Cambiar el nombre del usuario (`change_user_name`) | ¿Cómo cambio el nombre que usas para dirigirte a mí? | 1801 |
| Configuración e interacción | Cambiar el nombre del asistente (`change_ai_name`) | Cámbiate el nombre a Betty. | 13900 |
| Configuración e interacción | Cambiar el nombre del asistente (`change_ai_name`) | ¿Puedo llamarte Betty? | 13901 |
| Configuración e interacción | Restablecer la configuración (`reset_settings`) | Haz que la configuración vuelva a su estado original. | 11900 |
| Configuración e interacción | Restablecer la configuración (`reset_settings`) | Vuelve a la configuración que tenías al principio. | 11901 |
| Configuración e interacción | Expresar duda (`maybe`) | No sé la respuesta. | 2200 |
| Configuración e interacción | Expresar duda (`maybe`) | No estoy seguro. | 2201 |
