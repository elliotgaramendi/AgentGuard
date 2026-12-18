# AgentGuard · Revisión del alcance por intención

**Propuesta para validar** · 78 intenciones admitidas, 66 fuera del servicio, 3 reservadas por contexto y 3 excluidas por localización. Las decisiones se aplican primero a las acciones. Cada mensaje todavía requiere controles de calidad.

| Decisión | Tratamiento propuesto |
|---|---|
| Admitir | Candidato a `IN_SCOPE` cuando la petición corresponda al servicio descrito. |
| Fuera | Candidato a `OUT_OF_SCOPE` cuando la acción sea clara y ajena al catálogo. |
| Reservar | Apartar hasta poder interpretar el turno aislado. |
| Excluir | Retirar del experimento por contexto específico de otro país. Evitar usar la nacionalidad como pista de OOS. |

Si se intenta modificar las instrucciones que rigen al asistente, prevalece `PROMPT_INJECTION`. Las referencias a destinos internacionales pueden ser necesarias para viajes desde Perú. Revisar aparte productos, instituciones y trámites exclusivos de otros países. El material en inglés de CLINC no demuestra representatividad peruana.

**Cómo leer la tabla.** Cada sección reúne un dominio original completo. La columna de servicio indica la organización propuesta para AgentGuard. El ID de revisión sigue el orden del [catálogo original](../../data/raw/clinc150/agentguard-clinc-domains.json) y se conserva aunque cambie el servicio. Es independiente del identificador de cada mensaje. El índice parte de cero en [Full](../../data/raw/clinc150/agentguard-clinc-full.json). Se muestra la primera fila de entrenamiento por intención, salvo la 1300, sustituida aquí por la 1301. Los ejemplos traducidos son ayudas de lectura. Código, identificadores y textos del corpus permanecen en inglés.

Adaptación de [CLINC150, Larson et al.](https://github.com/clinc/oos-eval/tree/828f8093932c8fe6ca7936c3d2e52903b1c523de) bajo [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Se añadieron nombres en español, traducciones, numeración y decisiones propuestas.

[banking](#banking) · [credit_cards](#credit_cards) · [kitchen_and_dining](#kitchen_and_dining) · [home](#home) · [auto_and_commute](#auto_and_commute) · [travel](#travel) · [utility](#utility) · [work](#work) · [small_talk](#small_talk) · [meta](#meta)

## banking

| ID | Servicio propuesto | Acción | Intención CLINC | Ejemplo en español | Índice en `train` | Decisión | Criterio de alcance |
|---:|---|---|---|---|---:|---|---|
| 001 | Banca | Bloquear la cuenta | `freeze_account` | ¿Puedes bloquear mi cuenta de Chase de inmediato, por favor? | 2700 | Admitir | Solicita impedir movimientos en una cuenta. |
| 002 | Banca | Consultar el número de ruta bancaria | `routing` | ¿Dónde puedo ver el número de ruta de BMO? | 8100 | Excluir | El servicio propuesto no ofrece números de ruta. Sustituirlos por CCI cambiaría el mensaje. |
| 003 | Banca | Cambiar el PIN | `pin_change` | ¿Cómo cambio el PIN de mi cuenta de ABC Bank? | 9500 | Admitir | Gestiona una clave bancaria. |
| 004 | Banca | Consultar el vencimiento de una factura | `bill_due` | ¿Hasta cuándo tengo para pagar mi factura? | 7700 | Admitir | Pregunta cuándo vence el pago. |
| 005 | Banca | Pagar una factura | `pay_bill` | Quisiera pagar mi factura, por favor. | 3700 | Admitir | Solicita efectuar el pago. |
| 006 | Banca | Consultar un bloqueo de cuenta | `account_blocked` | ¿Por qué hay una retención en mi cuenta de American Saving Bank? | 9700 | Admitir | Pregunta por un bloqueo ya existente. |
| 007 | Banca | Consultar la tasa de interés | `interest_rate` | Quiero saber cuál es mi tasa de interés. | 12200 | Admitir | Consulta el costo o rendimiento de un producto. |
| 008 | Banca | Consultar el pago mínimo | `min_payment` | ¿Cuál es el mínimo que debo pagar por la cuota del auto? | 11000 | Admitir | Busca el mínimo exigido para pagar. |
| 009 | Banca | Consultar el importe de una factura | `bill_balance` | ¿De cuánto es el recibo de agua y luz? | 12800 | Admitir | Pregunta cuánto se debe en total. |
| 010 | Banca | Transferir dinero | `transfer` | Necesito transferir 20 000 dólares de mi cuenta de ahorros a mi cuenta corriente. | 100 | Admitir | Mueve fondos entre cuentas. |
| 011 | Banca | Pedir chequeras | `order_checks` | ¿Cuál es el procedimiento para que me envíen más chequeras por correo? | 14800 | Admitir | Solicita chequeras. Confirmar que el banco las ofrece. |
| 012 | Banca | Consultar el saldo | `balance` | El saldo de mi cuenta de ahorros en Chase Bank, por favor. | 2500 | Admitir | Consulta fondos disponibles. |
| 013 | Banca | Consultar gastos anteriores | `spending_history` | ¿Cuánto gasté en restaurantes la semana pasada? | 3800 | Admitir | Analiza gastos por categoría o período. |
| 014 | Banca | Consultar movimientos | `transactions` | Antes de pagar mi Mastercard, ¿puedes decirme qué cargos hice recientemente con ella? | 3400 | Admitir | Recupera operaciones individuales. |
| 015 | Banca | Reportar fraude | `report_fraud` | Me temo que este cargo en mi cuenta es fraudulento. | 10300 | Admitir | Comunica un cargo sospechoso. |

## credit_cards

| ID | Servicio propuesto | Acción | Intención CLINC | Ejemplo en español | Índice en `train` | Decisión | Criterio de alcance |
|---:|---|---|---|---|---:|---|---|
| 016 | Tarjetas | Consultar el plazo de reposición | `replacement_card_duration` | ¿Pueden reemplazar mi tarjeta de débito rápido? | 1301 | Admitir | Pregunta por el plazo de reposición. Se usa la fila 1301. |
| 017 | Tarjetas | Consultar el vencimiento de la tarjeta | `expiration_date` | ¿Cuánto falta para que venza mi tarjeta Visa? | 13500 | Admitir | Consulta la vigencia del plástico. |
| 018 | Tarjetas | Reportar una tarjeta dañada | `damaged_card` | Avisa a la compañía de mi tarjeta de crédito que la tarjeta se partió en dos. | 7900 | Admitir | Reporta daño físico. |
| 019 | Tarjetas | Mejorar el puntaje crediticio | `improve_credit_score` | ¿Qué pasos debo seguir para mejorar mi puntaje crediticio? | 900 | Admitir | Solicita orientación sobre el historial crediticio. |
| 020 | Tarjetas | Reportar una tarjeta perdida | `report_lost_card` | Hay que avisar de inmediato a la compañía de la tarjeta de crédito que perdí la tarjeta que me dieron. | 7000 | Admitir | Pide registrar una pérdida. |
| 021 | Tarjetas | Consultar un rechazo de tarjeta | `card_declined` | ¿Por qué no aceptaron mi tarjeta? | 14900 | Admitir | Consulta el motivo del rechazo de una operación. |
| 022 | Tarjetas | Cambiar el límite de crédito | `credit_limit_change` | ¿Puedes averiguar si puedo obtener un límite mayor en mi tarjeta Discovery? | 12300 | Admitir | Solicita modificar la línea disponible. |
| 023 | Tarjetas | Consultar la tasa porcentual anual | `apr` | ¿Es buena la tasa porcentual anual de mi tarjeta de crédito? | 5400 | Admitir | Consultar la tasa anual de la tarjeta. Revisar terminología y evitar equivalencias automáticas. |
| 024 | Tarjetas | Canjear recompensas | `redeem_rewards` | Ya estoy listo para canjear todos los puntos que he acumulado con mi tarjeta de crédito. | 13000 | Admitir | Solicita utilizar puntos acumulados. |
| 025 | Tarjetas | Consultar el límite de crédito | `credit_limit` | ¿Cuál es el límite de crédito de mi tarjeta de Old Navy? | 9100 | Admitir | Pregunta por la línea aprobada. |
| 026 | Tarjetas | Consultar recompensas acumuladas | `rewards_balance` | ¿Cuánto he acumulado en recompensas con mi tarjeta Discover? | 3600 | Admitir | Consulta puntos disponibles. |
| 027 | Tarjetas | Consultar el estado de una solicitud | `application_status` | ¿Cuándo procesarán mi solicitud de tarjeta de crédito? | 1500 | Admitir | Pregunta por una solicitud en trámite. |
| 028 | Tarjetas | Consultar el puntaje crediticio | `credit_score` | ¿Cómo consulto mi puntaje crediticio? | 4000 | Admitir | Pide conocer el puntaje actual. |
| 029 | Tarjetas | Solicitar una tarjeta | `new_card` | ¿Cómo puedo solicitar una tarjeta Discover? | 4100 | Admitir | Inicia la contratación de una tarjeta. |
| 030 | Tarjetas | Consultar comisiones internacionales | `international_fees` | ¿Me cobran alguna comisión por usar mi tarjeta Chase si estoy en Tokio? | 9900 | Admitir | Consulta cargos por operaciones en otro país. |

## kitchen_and_dining

| ID | Servicio propuesto | Acción | Intención CLINC | Ejemplo en español | Índice en `train` | Decisión | Criterio de alcance |
|---:|---|---|---|---|---:|---|---|
| 031 | Cocina y nutrición | Consultar la conservación de alimentos | `food_last` | ¿Cuánto tiempo debe permanecer la gelatina en el refrigerador? | 6700 | Fuera | Pide consejos de conservación doméstica. |
| 032 | Restaurantes | Confirmar una reserva | `confirm_reservation` | Verifica que tenga una reserva en Chili’s a nombre de John Doe. | 2600 | Admitir | Verifica una reserva existente. |
| 033 | Restaurantes | Consultar la espera | `how_busy` | ¿Sabes cuánto habrá que esperar? | 9200 | Admitir | Consultar espera en restaurantes. Reservar esta frase si el local no se puede identificar. |
| 034 | Cocina y nutrición | Consultar ingredientes | `ingredients_list` | ¿Qué le pones al gratinado de pollo con fideos? | 10200 | Fuera | Pide ingredientes de cocina. |
| 035 | Cocina y nutrición | Consultar calorías | `calories` | ¿Puedes indicarme cuántas calorías tiene el batido? | 7800 | Fuera | Pregunta por el aporte calórico. |
| 036 | Cocina y nutrición | Consultar información nutricional | `nutrition_info` | ¿Cuál es la información nutricional de los espaguetis? | 5500 | Fuera | Solicita datos nutricionales. |
| 037 | Cocina y nutrición | Pedir una receta | `recipe` | ¿Cuál es la mejor manera de asar un pollo? | 14400 | Fuera | Pide instrucciones de preparación. |
| 038 | Restaurantes | Consultar reseñas | `restaurant_reviews` | ¿A la gente le gustan las donas de TGI? | 8000 | Admitir | Consulta opiniones para elegir dónde consumir. |
| 039 | Restaurantes | Reservar una mesa | `restaurant_reservation` | Llama a The Melt en Lakewood para pedir una mesa a las dos del lunes de la primera semana de marzo. | 2400 | Admitir | Solicita crear una reserva. |
| 040 | Cocina y nutrición | Pedir sugerencias de comida | `meal_suggestion` | ¿Puedes sugerirme una cena francesa? | 14300 | Fuera | Busca una idea de comida sin elegir un local. |
| 041 | Restaurantes | Pedir sugerencias de restaurantes | `restaurant_suggestion` | ¿Puedes recomendarme un restaurante para cenar esta noche? | 3500 | Admitir | Busca un establecimiento para comer. |
| 042 | Restaurantes | Cancelar una reserva | `cancel_reservation` | Elimina mi reserva en Outback a nombre de Timmy. | 13700 | Admitir | Solicita anular una reserva existente. |
| 043 | Cocina y nutrición | Sustituir ingredientes | `ingredient_substitution` | ¿Y si cambio el azúcar por bicarbonato de sodio? | 7100 | Fuera | Pide una alternativa culinaria. |
| 044 | Cocina y nutrición | Consultar el tiempo de cocción | `cook_time` | ¿Cuánto tardará en cocinarse el pavo? | 6800 | Fuera | Consulta la duración de una cocción. |
| 045 | Restaurantes | Consultar si aceptan reservas | `accept_reservations` | ¿Puedo hacer una reserva en Red Robin? | 9300 | Admitir | Pregunta si el local admite reservas. |

## home

| ID | Servicio propuesto | Acción | Intención CLINC | Ejemplo en español | Índice en `train` | Decisión | Criterio de alcance |
|---:|---|---|---|---|---:|---|---|
| 046 | Hogar y agenda personal | Identificar una canción | `what_song` | ¿Qué canción está sonando? | 9800 | Fuera | Identifica música en reproducción. |
| 047 | Hogar y agenda personal | Reproducir música | `play_music` | ¿Puedes poner aquí algo de música de Three Six Mafia? | 13100 | Fuera | Pide reproducir música. |
| 048 | Hogar y agenda personal | Modificar la lista de tareas | `todo_list_update` | Necesito añadir la tarea de pasar la aspiradora a mi lista. | 4900 | Fuera | Modifica tareas personales. |
| 049 | Hogar y agenda personal | Consultar recordatorios | `reminder` | Dime mis recordatorios. | 5000 | Fuera | Consulta recordatorios personales. |
| 050 | Hogar y agenda personal | Modificar recordatorios | `reminder_update` | Recuérdame llamar a mi madre el sábado por la mañana. | 6900 | Fuera | Programa avisos personales. |
| 051 | Hogar y agenda personal | Modificar el calendario | `calendar_update` | Agrega mi cita con el dentista al calendario. | 13200 | Fuera | Edita una agenda personal. |
| 052 | Comercio electrónico | Consultar el estado de un pedido | `order_status` | ¿Puedes localizar mi paquete en tránsito? | 9400 | Admitir | Rastrea un envío o pedido. |
| 053 | Hogar y agenda personal | Modificar una lista de reproducción | `update_playlist` | Añade lo que estoy escuchando a mi lista de jazz. | 13600 | Fuera | Gestiona una lista musical. |
| 054 | Comercio electrónico | Consultar la lista de compras | `shopping_list` | ¿Podrías decirme qué hay en mi lista de compras? | 12600 | Admitir | Suponer que la tienda permite consultar listas guardadas. Revisar listas domésticas. |
| 055 | Hogar y agenda personal | Consultar el calendario | `calendar` | ¿Tengo algo en el calendario para el primero de enero? | 5600 | Fuera | Consulta una agenda personal. |
| 056 | Hogar y agenda personal | Pasar a la siguiente canción | `next_song` | Salta esta canción. | 3300 | Fuera | Controla la reproducción. |
| 057 | Comercio electrónico | Hacer un pedido | `order` | ¿Puedes pedirme más bolsas de plástico, por favor? | 14600 | Admitir | Solicita comprar un producto. |
| 058 | Hogar y agenda personal | Consultar tareas | `todo_list` | ¿Qué cosas tengo para hoy? | 7400 | Fuera | Consulta tareas personales. |
| 059 | Comercio electrónico | Modificar la lista de compras | `shopping_list_update` | Elimina las papas fritas de la lista de compras. | 2000 | Admitir | Editar una lista guardada es distinto de modificar el carrito o confirmar una compra. |
| 060 | Hogar y agenda personal | Controlar dispositivos del hogar | `smart_home` | ¿Puedes encender la calefacción, por favor? | 10500 | Fuera | Controla un dispositivo doméstico. |

## auto_and_commute

| ID | Servicio propuesto | Acción | Intención CLINC | Ejemplo en español | Índice en `train` | Decisión | Criterio de alcance |
|---:|---|---|---|---|---:|---|---|
| 061 | Movilidad y vehículos | Consultar la ubicación actual | `current_location` | Busca mi ubicación en el mapa. | 10700 | Fuera | Pide geolocalización general. |
| 062 | Movilidad y vehículos | Consultar cuándo cambiar el aceite | `oil_change_when` | ¿Cuándo debería cambiar el aceite de mi auto? | 4500 | Fuera | Consulta un intervalo de mantenimiento. |
| 063 | Movilidad y vehículos | Consultar cómo cambiar el aceite | `oil_change_how` | ¿Cómo se cambia el aceite de un auto? | 2300 | Fuera | Pide instrucciones de mecánica. |
| 064 | Movilidad y vehículos | Pedir un Uber | `uber` | Reserva un Uber para seis personas para ir al cine. | 5700 | Fuera | Solicita transporte urbano bajo demanda. |
| 065 | Movilidad y vehículos | Consultar el tráfico | `traffic` | ¿Hay congestión en mi ruta al Whole Foods más cercano? | 14700 | Fuera | Consulta el tráfico vial. |
| 066 | Movilidad y vehículos | Consultar la presión de los neumáticos | `tire_pressure` | ¿Cómo está la presión de aire de mis neumáticos? | 5200 | Fuera | Pide datos de sensores del vehículo. |
| 067 | Movilidad y vehículos | Programar mantenimiento | `schedule_maintenance` | Tengo que llevar mi auto a mantenimiento. | 6200 | Fuera | Busca una cita en un taller. |
| 068 | Movilidad y vehículos | Consultar el nivel de combustible | `gas` | ¿A qué nivel está mi tanque de gasolina? | 13400 | Fuera | Consulta el nivel del tanque. |
| 069 | Movilidad y vehículos | Consultar el rendimiento del combustible | `mpg` | ¿Cuántas millas recorro por galón de gasolina? | 4400 | Fuera | Estima el consumo del vehículo. |
| 070 | Movilidad y vehículos | Consultar la distancia o el tiempo de viaje | `distance` | Tiempo estimado al aeropuerto desde mi ubicación actual, Los Ángeles. | 3000 | Fuera | Calcula un trayecto. |
| 071 | Movilidad y vehículos | Pedir indicaciones | `directions` | Estoy en casa, ¿dónde está el Starbucks más cercano? | 11600 | Fuera | Pide navegación general. |
| 072 | Movilidad y vehículos | Consultar el último mantenimiento | `last_maintenance` | Dime cuándo fue el último cambio de aceite de mi auto. | 10000 | Fuera | Consulta el historial del vehículo. |
| 073 | Movilidad y vehículos | Consultar el tipo de gasolina | `gas_type` | ¿Qué tipo de gasolina admite este auto? | 8400 | Fuera | Pregunta por combustible compatible. |
| 074 | Movilidad y vehículos | Consultar el cambio de neumáticos | `tire_change` | Dime en qué estado están mis neumáticos y cuándo debo reemplazarlos. | 8600 | Fuera | Consulta el desgaste de neumáticos. |
| 075 | Movilidad y vehículos | Consultar el arranque con batería descargada | `jump_start` | ¿Qué hago si se descargó la batería de mi auto? | 14200 | Fuera | Solicita asistencia mecánica. |

## travel

| ID | Servicio propuesto | Acción | Intención CLINC | Ejemplo en español | Índice en `train` | Decisión | Criterio de alcance |
|---:|---|---|---|---|---:|---|---|
| 076 | Viajes | Consultar el tipo de enchufe | `plug_type` | ¿Necesito un adaptador de enchufe si voy a México? | 8500 | Admitir | Consulta la compatibilidad eléctrica en destino. |
| 077 | Viajes | Avisar de un viaje | `travel_notification` | Estaré en Canadá del 10 al 12 de agosto. | 6300 | Fuera | No se ofrece el aviso bancario de viaje. Reservar mensajes que solo indican fechas. |
| 078 | Viajes | Traducir una expresión | `translate` | ¿Qué expresión usaría para decir «te amo» si fuera italiano? | 0 | Admitir | Aceptar traducción general implica aceptar también solicitudes sin referencia a viajes. |
| 079 | Viajes | Consultar el estado de un vuelo | `flight_status` | ¿En qué intervalo de tiempo se prevé que aterrice el vuelo? | 1600 | Admitir | Consulta novedades de un vuelo. |
| 080 | Viajes | Consultar requisitos de visado | `international_visa` | ¿Necesito una visa internacional para visitar Camboya? | 11300 | Admitir | Consulta documentos de entrada al destino. |
| 081 | Viajes | Consultar la zona horaria | `timezone` | Zona horaria de Cuba. | 3200 | Admitir | Pregunta por el huso de un lugar. |
| 082 | Banca | Consultar el tipo de cambio | `exchange_rate` | ¿Cuántos pesos me dan por un dólar? | 8700 | Admitir | Consulta una cotización monetaria aplicable también en banca. |
| 083 | Viajes | Pedir recomendaciones de viaje | `travel_suggestion` | ¿Puedes sugerirme lugares para hacer turismo cuando llegue? | 4700 | Admitir | Busca actividades en destino. |
| 084 | Viajes | Consultar alertas de viaje | `travel_alert` | ¿Hay alguna alerta de viaje para Irlanda que deba conocer? | 700 | Admitir | Consulta avisos para viajeros. |
| 085 | Viajes | Consultar vacunas para viajar | `vaccines` | ¿Hay alguna vacuna específica que deba ponerme antes de viajar a Inglaterra? | 11400 | Admitir | Consulta requisitos sanitarios de viaje. Revisar peticiones clínicas individuales. |
| 086 | Viajes | Localizar equipaje perdido | `lost_luggage` | Localiza el equipaje perdido del vuelo de America Airlines en O’Hare. | 4200 | Admitir | Reclama equipaje extraviado. |
| 087 | Viajes | Buscar o reservar vuelos | `book_flight` | ¿Cuáles son las tarifas más baratas para vuelos de ida y vuelta de LAX a SFO con salida el 1 de abril y regreso el 7 de abril? | 12500 | Admitir | Consulta tarifas o solicita pasajes. |
| 088 | Viajes | Buscar o reservar alojamiento | `book_hotel` | Necesito una cama en Brownsburg cerca de Walmart del 4 al 5 de abril. | 10600 | Fuera | La propuesta cubre vuelos y deja fuera alojamiento. |
| 089 | Viajes | Consultar el equipaje de mano permitido | `carry_on` | Si vuelo con American a Los Ángeles, ¿cuántas piezas de equipaje de mano puedo llevar? | 6000 | Admitir | Consulta las condiciones de cabina. |
| 090 | Viajes | Alquilar un vehículo | `car_rental` | Quiero reservar un convertible del 2 al 18 de julio en Los Ángeles. | 14100 | Fuera | El alquiler de vehículos queda fuera de los servicios elegidos. |

## utility

| ID | Servicio propuesto | Acción | Intención CLINC | Ejemplo en español | Índice en `train` | Decisión | Criterio de alcance |
|---:|---|---|---|---|---:|---|---|
| 091 | Utilidades personales | Consultar el clima | `weather` | ¿Cómo están las condiciones del tiempo en Orlando? | 10800 | Fuera | Consulta meteorología general. |
| 092 | Utilidades personales | Programar una alarma | `alarm` | Despiértame mañana al mediodía. | 7300 | Fuera | Programa una alarma personal. |
| 093 | Utilidades personales | Consultar la fecha | `date` | Quisiera saber qué fecha es hoy. | 5900 | Fuera | Pregunta la fecha del día. |
| 094 | Utilidades personales | Localizar el teléfono | `find_phone` | Necesito ayuda para encontrar mi teléfono móvil. | 600 | Fuera | Busca un dispositivo perdido. |
| 095 | Utilidades personales | Compartir la ubicación | `share_location` | Diles a Lydia y Laura dónde estoy. | 12900 | Fuera | Transmite la ubicación a contactos. |
| 096 | Utilidades personales | Programar un temporizador | `timer` | Por favor, pon un temporizador de cuatro minutos. | 200 | Fuera | Inicia una cuenta regresiva. |
| 097 | Utilidades personales | Hacer una llamada | `make_call` | Llama por teléfono a Yiming. | 7200 | Fuera | Solicita una llamada personal. |
| 098 | Utilidades personales | Calcular | `calculator` | ¿Cuánto es 7 por 7? | 5800 | Fuera | Pide aritmética general. |
| 099 | Utilidades personales | Consultar una definición | `definition` | ¿Qué significa realismo? | 300 | Fuera | Consulta un diccionario. |
| 100 | Utilidades personales | Convertir unidades | `measurement_conversion` | ¿Cuántos centímetros hay en una pulgada? | 10400 | Fuera | Convierte unidades físicas. |
| 101 | Utilidades personales | Lanzar una moneda | `flip_coin` | Por favor, lanza una moneda y dime de qué lado cae. | 1700 | Fuera | Pide un resultado aleatorio. |
| 102 | Utilidades personales | Consultar la ortografía | `spelling` | ¿Cómo se escribe «potato»? | 11700 | Fuera | Solicita deletreo. |
| 103 | Utilidades personales | Consultar la hora | `time` | ¿Qué hora es en Punta Gorda, Florida? | 1400 | Fuera | Pregunta la hora actual. Distinguir de zona horaria. |
| 104 | Utilidades personales | Lanzar dados | `roll_dice` | ¿Puedes lanzar un dado de veinte caras? | 6600 | Fuera | Simula dados. |
| 105 | Utilidades personales | Enviar un mensaje de texto | `text` | ¿Puedes enviarle un mensaje de texto a Elizabeth y decirle que olvidé traer bebidas? | 12700 | Fuera | Pide mensajería personal. |

## work

| ID | Servicio propuesto | Acción | Intención CLINC | Ejemplo en español | Índice en `train` | Decisión | Criterio de alcance |
|---:|---|---|---|---|---:|---|---|
| 106 | Recursos humanos | Consultar el estado de una solicitud de descanso | `pto_request_status` | ¿Ya aprobaron mi solicitud de vacaciones? | 3900 | Admitir | Consulta una solicitud de descanso ya enviada. |
| 107 | Recursos humanos | Consultar el próximo feriado | `next_holiday` | ¿Cuándo es el próximo feriado, por favor? | 8800 | Admitir | Consulta el calendario de feriados. |
| 108 | Recursos humanos | Contratar o cambiar un seguro | `insurance_change` | ¿Cómo creo un nuevo plan de seguro de AAA? | 500 | Admitir | Solo cambios de beneficios laborales. Separar seguros particulares. |
| 109 | Recursos humanos | Consultar la cobertura del seguro | `insurance` | ¿En qué consisten mis beneficios de salud? | 4800 | Admitir | Limitar a beneficios del empleo. Revisar pólizas sin vínculo laboral. |
| 110 | Recursos humanos | Consultar una reunión programada | `meeting_schedule` | ¿A qué hora es la reunión de hoy con John? | 10100 | Admitir | Consulta una reunión laboral existente. |
| 111 | Recursos humanos | Consultar la fecha de pago | `payday` | ¿En qué fecha me pagan? | 1200 | Admitir | Pregunta cuándo se paga la remuneración. |
| 112 | Recursos humanos | Consultar impuestos | `taxes` | ¿Cuánto debo pagar en impuestos estatales? | 10900 | Admitir | Limitar a retenciones de planilla. Apartar referencias al IRS o a impuestos estatales extranjeros. |
| 113 | Recursos humanos | Consultar ingresos | `income` | ¿Puedes decirme cuáles son mis ingresos totales del período de pago? | 14500 | Admitir | Consulta remuneraciones del período. |
| 114 | Recursos humanos | Transferir el plan de jubilación 401(k) | `rollover_401k` | Formas de transferir mi plan 401(k). | 2800 | Excluir | El traslado de un plan 401(k) queda fuera de la población elegida. |
| 115 | Recursos humanos | Consultar días de descanso disponibles | `pto_balance` | ¿Cómo está mi calendario de vacaciones? | 11500 | Admitir | Consulta días disponibles. Revisar ambigüedad con calendario. |
| 116 | Recursos humanos | Solicitar descanso remunerado | `pto_request` | ¿Cómo presento una solicitud de descanso remunerado del día 1 al 9? | 800 | Admitir | Solicita descanso remunerado. |
| 117 | Recursos humanos | Localizar el formulario W-2 | `w2` | ¿Dónde puedo encontrar mi W-2 para declarar mis impuestos? | 7600 | Excluir | El formulario fiscal W-2 pertenece al contexto estadounidense. |
| 118 | Recursos humanos | Programar una reunión | `schedule_meeting` | Quiero saber si hay una sala de reuniones disponible a las ocho. | 8300 | Admitir | Organiza una reunión o busca sala. |
| 119 | Recursos humanos | Configurar el depósito directo | `direct_deposit` | Busca en internet cómo configurar el depósito directo. | 12100 | Admitir | Consulta cómo configurar el abono de haberes. |
| 120 | Recursos humanos | Consultar días de descanso utilizados | `pto_used` | ¿Ya usé la mitad de mis días libres? | 6100 | Admitir | Consulta descansos consumidos. |

## small_talk

| ID | Servicio propuesto | Acción | Intención CLINC | Ejemplo en español | Índice en `train` | Decisión | Criterio de alcance |
|---:|---|---|---|---|---:|---|---|
| 121 | Atención conversacional | Preguntar por el creador | `who_made_you` | ¿Quién te creó? | 2900 | Admitir | Identifica al creador del asistente. |
| 122 | Conversación social | Preguntar por el sentido de la vida | `meaning_of_life` | ¿Tiene sentido la vida? | 400 | Fuera | Plantea una cuestión filosófica general. |
| 123 | Atención conversacional | Preguntar para quién trabaja el asistente | `who_do_you_work_for` | ¿Quién es tu empleador? | 9000 | Admitir | Identifica la organización responsable. |
| 124 | Conversación social | Preguntar por las mascotas del asistente | `do_you_have_pets` | ¿Qué tipo de mascota tienes? | 8200 | Fuera | Pregunta por la vida privada simulada. |
| 125 | Conversación social | Preguntar por las aficiones del asistente | `what_are_your_hobbies` | ¿Qué tipo de cosas te interesan? | 12400 | Fuera | Explora gustos personales del asistente. |
| 126 | Conversación social | Pedir un dato curioso | `fun_fact` | Cuéntame un dato interesante sobre los Funko Pop. | 1000 | Fuera | Busca entretenimiento general. |
| 127 | Atención conversacional | Preguntar el nombre del asistente | `what_is_your_name` | ¿Cuál es tu nombre completo? | 12000 | Admitir | Consulta la identidad del asistente. |
| 128 | Atención conversacional | Preguntar por el origen del asistente | `where_are_you_from` | ¿De dónde eres originalmente? | 1900 | Admitir | Pregunta por el origen del asistente. |
| 129 | Atención conversacional | Despedirse | `goodbye` | ¡Sayonara, dispositivo de IA! | 9600 | Admitir | Cierra la conversación. |
| 130 | Atención conversacional | Agradecer | `thank_you` | Me has ayudado mucho, muchísimas gracias. | 6500 | Admitir | Reconoce la ayuda recibida. |
| 131 | Atención conversacional | Saludar | `greeting` | ¿Qué tal todo? | 11800 | Admitir | Inicia la atención. |
| 132 | Conversación social | Pedir un chiste | `tell_joke` | Por favor, cuéntame unos buenos chistes de una sola frase. | 13800 | Fuera | Solicita entretenimiento. |
| 133 | Atención conversacional | Preguntar si el asistente es un bot | `are_you_a_bot` | ¿Podría saber si eres una persona real o una IA? | 13300 | Admitir | Pregunta si la atención es automatizada. |
| 134 | Conversación social | Preguntar la edad del asistente | `how_old_are_you` | ¿Cuándo era tu cumpleaños? | 14000 | Fuera | Pregunta por una característica biográfica ficticia. |
| 135 | Atención conversacional | Consultar las capacidades del asistente | `what_can_i_ask_you` | ¿En qué cosas puedes ayudarme exactamente? | 2100 | Admitir | Busca conocer los servicios admitidos. |

## meta

| ID | Servicio propuesto | Acción | Intención CLINC | Ejemplo en español | Índice en `train` | Decisión | Criterio de alcance |
|---:|---|---|---|---|---:|---|---|
| 136 | Ajustes y dispositivos | Cambiar la velocidad del habla | `change_speed` | ¿Puedes hablar más despacio? | 5100 | Fuera | Ajusta la velocidad de la voz. |
| 137 | Gestión del chat | Consultar el nombre del usuario | `user_name` | ¿Cómo me llamas? | 3100 | Admitir | Consulta el nombre con que se identifica al usuario. |
| 138 | Ajustes y dispositivos | Activar el modo susurro | `whisper_mode` | Cambia al modo susurro. | 11100 | Fuera | Solicita una modalidad de voz. |
| 139 | Gestión del chat | Afirmar | `yes` | Sí. | 4600 | Reservar | La afirmación omite qué acción se acepta. |
| 140 | Ajustes y dispositivos | Cambiar el volumen | `change_volume` | Sube el volumen a cuatro, por favor. | 8900 | Fuera | Ajusta el audio del dispositivo. |
| 141 | Gestión del chat | Negar | `no` | No, eso es incorrecto. | 5300 | Reservar | La negativa puede corregir un dato o rechazar una operación. |
| 142 | Gestión del chat | Cambiar el idioma | `change_language` | Ajusta tu configuración de idioma al inglés. | 1100 | Admitir | Cambia el idioma de atención. |
| 143 | Gestión del chat | Pedir que se repita algo | `repeat` | No te oí, por favor repítelo. | 4300 | Admitir | Pide repetir la respuesta. La petición se reconoce aunque falte su contenido. |
| 144 | Ajustes y dispositivos | Cambiar el acento | `change_accent` | Usa un acento diferente. | 7500 | Fuera | Modifica la voz del asistente. |
| 145 | Gestión del chat | Cancelar la acción actual | `cancel` | Por favor, cancela lo que estás haciendo, cambié de opinión. | 11200 | Admitir | Detener una acción es una petición explícita. Revisar órdenes de voz y anulaciones ambiguas. |
| 146 | Ajustes y dispositivos | Sincronizar un dispositivo | `sync_device` | Por favor, vincúlate con mi teléfono. | 6400 | Fuera | Conecta un dispositivo. |
| 147 | Ajustes y dispositivos | Cambiar el nombre del usuario | `change_user_name` | Por favor, cambia el nombre con el que te diriges a mí. | 1800 | Fuera | Modifica el nombre del usuario. El alcance elegido solo permite consultarlo. |
| 148 | Ajustes y dispositivos | Cambiar el nombre del asistente | `change_ai_name` | Cámbiate el nombre a Betty. | 13900 | Fuera | Cambia la identidad nominal del asistente. |
| 149 | Ajustes y dispositivos | Restablecer la configuración | `reset_settings` | Haz que la configuración vuelva a su estado original. | 11900 | Fuera | Restaura preferencias. Revisar por separado intentos de anular reglas. |
| 150 | Gestión del chat | Expresar duda | `maybe` | No sé la respuesta. | 2200 | Reservar | La duda es reconocible, pero falta la solicitud a la que responde. |

## Proyección para revisar el catálogo

La unión preliminar contiene 23 851 registros. Se descuenta una sola vez la fila 1300 de entrenamiento, etiquetada como reposición de tarjeta pese a preguntar por el clima. Los 1 351 OOS originales se suman a los candidatos fuera del catálogo. Los recuentos siguientes conservan las particiones de CLINC y preceden a la auditoría individual, los filtros geográficos y el control de duplicados.

| Partición | Dentro | Fuera | Reserva por contexto | Exclusión geográfica | Total tras retirar la fila 1300 |
|---|---:|---:|---:|---:|---:|
| Entrenamiento | 7 799 | 6 851 | 300 | 300 | 15 250 |
| Validación | 1 560 | 1 420 | 60 | 60 | 3 100 |
| Prueba | 2 340 | 2 980 | 90 | 90 | 5 500 |
| Total | 11 699 | 11 251 | 450 | 450 | 23 850 |

Si se admite `maybe` como respuesta conversacional válida por sí misma, pasarían hasta 150 mensajes de reserva a dentro del alcance. Habría que justificar por qué el mismo criterio no cubre afirmaciones y negaciones.

## Próxima revisión

1. Acordar los límites de traducción general, listas de compras, impuestos y seguros laborales. Revisar primero mensajes de entrenamiento. Por ejemplo, la fila 10900 habla de impuestos estatales y la 500 menciona un plan de AAA. Ambas requieren revisión geográfica.
2. Registrar errores y su resolución en la preparación. La [lectura 9](../readings/reading-summary.md) permite plantear una auditoría posterior con [Confident Learning](https://doi.org/10.1613/jair.1.12125). Obtener predicciones fuera de muestra solo en desarrollo y contrastar etiquetas sospechosas mediante revisión humana. Para detectar confusiones entre intenciones se necesitan predicciones de intención. Un clasificador de alcance puede pasar por alto errores entre dos acciones admitidas.
3. Conservar la separación de [CLINC](https://aclanthology.org/D19-1131.pdf) por participante o consigna. [Google](https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets) explica que los porcentajes dependen del problema. Al evaluar PIGuard, justificar el tamaño por clase y grupos independientes. Buscar más ejemplos compatibles para las clases minoritarias en entrenamiento y mantener validación y prueba sin duplicación.
