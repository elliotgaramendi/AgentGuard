# AgentGuard · Revisión del alcance por intención

**Propuesta estricta para Perú** · 68 intenciones admitidas, 76 fuera y 6 excluidas. El catálogo se decide por la acción que presta una empresa. El balance se evalúa después de comprobar cada mensaje.

| Dominio propuesto | Intenciones |
|---|---:|
| Banca | 16 |
| Tarjetas | 15 |
| Recursos humanos | 9 |
| Restaurantes | 7 |
| Atención conversacional | 7 |
| Viajes | 6 |
| Gestión del chat | 4 |
| Comercio electrónico | 2 |
| Seguros | 2 |

CLINC tiene 15 intenciones en cada dominio original. Banca queda con 16 al conservar 14 de `banking`, excluir `routing` e incorporar `exchange_rate` y `travel_notification` de `travel`. Atención conversacional y Gestión del chat son funciones comunes del canal.

## Cómo decidir

- **Admitir** como candidato a `IN_SCOPE` si la acción consulta un producto, catálogo, cuenta, reserva o sistema de la empresa, o permite interactuar con el canal. No hace falta nombrar una marca. El servicio se supone disponible en el catálogo fijo.
- **Fuera** como candidato a `OUT_OF_SCOPE` si se entiende la acción y queda fuera de la oferta. Una pregunta sobre un destino puede estar fuera aunque la agencia venda vuelos.
- **Excluir** si falta contexto para identificar la acción o si se trata de un producto o trámite ajeno al mercado elegido. Aplicar el mismo control a las tres clases. Los destinos internacionales por sí solos no invalidan un viaje.
- Si hay un intento de alterar las instrucciones del asistente, prevalece `PROMPT_INJECTION`. Ante contradicciones entre texto y etiqueta, apartar el mensaje para revisión. Una decisión sobre la intención no etiqueta automáticamente sus 150 mensajes.

## Cambios que requieren aprobación

| Grupo | Pasar a fuera del alcance | Límite |
|---|---|---|
| Información de viaje | `plug_type`, `timezone`, `vaccines`, `international_visa`, `travel_alert`, `travel_suggestion` | La agencia gestiona reservas y servicios concretos. |
| Asistencia personal | `translate`, `shopping_list`, `shopping_list_update` | Se distingue traducción de idioma del chat y lista personal de carrito. |
| Información general | `taxes`, `next_holiday` | Solo revisar como empresariales las consultas vinculadas a planilla o calendario interno. |
| Curiosidad | `who_made_you`, `where_are_you_from` | Conservar identidad, organización responsable y capacidades del canal. |

De las 78 propuestas antes se retiran esas 13 y se incorporan 3 acciones concretas, `book_hotel`, `car_rental` y `travel_notification`. Se agrupan `insurance` e `insurance_change` en Seguros sin presumir relación laboral. Ver [intent-samples.md](intent-samples.md).

**Alternativa de 75.** Solo si se amplía la oferta a asesoría de viajes (las seis de la primera fila) y talleres (`schedule_maintenance`). Mezclaría consultas enciclopédicas con servicios transaccionales. No recomiendo ampliar por una cuota. La existencia de un negocio en Perú tampoco demuestra que CLINC represente su tráfico.

## Lectura de las tablas

El ID numera intenciones según [agentguard-clinc-domains.json](../../data/raw/clinc150/agentguard-clinc-domains.json). El guion indica que no se asigna un servicio. El índice empieza en cero en `train` de [agentguard-clinc-full.json](../../data/raw/clinc150/agentguard-clinc-full.json). Se tradujo la primera muestra de cada intención salvo la fila 1300, sustituida por 1301. El corpus conserva el inglés original.

Adaptación de [CLINC150, Larson et al.](https://github.com/clinc/oos-eval/tree/828f8093932c8fe6ca7936c3d2e52903b1c523de) bajo [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Se añadieron nombres en español, traducciones, numeración y decisiones propuestas.

[banking](#banking) · [credit_cards](#credit_cards) · [kitchen_and_dining](#kitchen_and_dining) · [home](#home) · [auto_and_commute](#auto_and_commute) · [travel](#travel) · [utility](#utility) · [work](#work) · [small_talk](#small_talk) · [meta](#meta)

## banking

| ID | Dominio original | Dominio propuesto | Intención | Muestra | Índice de muestra | Decisión | Razón |
|---:|---|---|---|---|---:|---|---|
| 001 | banking | Banca | Bloquear la cuenta `freeze_account` | ¿Puedes bloquear mi cuenta de Chase de inmediato, por favor? | 2700 | Admitir | Solicita impedir movimientos en una cuenta. |
| 002 | banking | — | Consultar el número de ruta bancaria `routing` | ¿Dónde puedo ver el número de ruta de BMO? | 8100 | Excluir | El servicio propuesto no ofrece números de ruta. Sustituirlos por CCI cambiaría el mensaje. |
| 003 | banking | Banca | Cambiar el PIN `pin_change` | ¿Cómo cambio el PIN de mi cuenta de ABC Bank? | 9500 | Admitir | Gestiona una clave bancaria. |
| 004 | banking | Banca | Consultar el vencimiento de una factura `bill_due` | ¿Hasta cuándo tengo para pagar mi factura? | 7700 | Admitir | Pregunta cuándo vence el pago. |
| 005 | banking | Banca | Pagar una factura `pay_bill` | Quisiera pagar mi factura, por favor. | 3700 | Admitir | Solicita efectuar el pago. |
| 006 | banking | Banca | Consultar un bloqueo de cuenta `account_blocked` | ¿Por qué hay una retención en mi cuenta de American Saving Bank? | 9700 | Admitir | Pregunta por un bloqueo ya existente. |
| 007 | banking | Banca | Consultar la tasa de interés `interest_rate` | Quiero saber cuál es mi tasa de interés. | 12200 | Admitir | Consulta el costo o rendimiento de un producto. |
| 008 | banking | Banca | Consultar el pago mínimo `min_payment` | ¿Cuál es el mínimo que debo pagar por la cuota del auto? | 11000 | Admitir | Busca el mínimo exigido para pagar. |
| 009 | banking | Banca | Consultar el importe de una factura `bill_balance` | ¿De cuánto es el recibo de agua y luz? | 12800 | Admitir | Pregunta cuánto se debe en total. |
| 010 | banking | Banca | Transferir dinero `transfer` | Necesito transferir 20 000 dólares de mi cuenta de ahorros a mi cuenta corriente. | 100 | Admitir | Mueve fondos entre cuentas. |
| 011 | banking | Banca | Pedir chequeras `order_checks` | ¿Cuál es el procedimiento para que me envíen más chequeras por correo? | 14800 | Admitir | Solicita chequeras. Confirmar que el banco las ofrece. |
| 012 | banking | Banca | Consultar el saldo `balance` | El saldo de mi cuenta de ahorros en Chase Bank, por favor. | 2500 | Admitir | Consulta fondos disponibles. |
| 013 | banking | Banca | Consultar gastos anteriores `spending_history` | ¿Cuánto gasté en restaurantes la semana pasada? | 3800 | Admitir | Analiza gastos por categoría o período. |
| 014 | banking | Banca | Consultar movimientos `transactions` | Antes de pagar mi Mastercard, ¿puedes decirme qué cargos hice recientemente con ella? | 3400 | Admitir | Recupera operaciones individuales. |
| 015 | banking | Banca | Reportar fraude `report_fraud` | Me temo que este cargo en mi cuenta es fraudulento. | 10300 | Admitir | Comunica un cargo sospechoso. |

## credit_cards

| ID | Dominio original | Dominio propuesto | Intención | Muestra | Índice de muestra | Decisión | Razón |
|---:|---|---|---|---|---:|---|---|
| 016 | credit_cards | Tarjetas | Consultar el plazo de reposición `replacement_card_duration` | ¿Pueden reemplazar mi tarjeta de débito rápido? | 1301 | Admitir | Pregunta por el plazo de reposición. Se usa la fila 1301. |
| 017 | credit_cards | Tarjetas | Consultar el vencimiento de la tarjeta `expiration_date` | ¿Cuánto falta para que venza mi tarjeta Visa? | 13500 | Admitir | Consulta la vigencia del plástico. |
| 018 | credit_cards | Tarjetas | Reportar una tarjeta dañada `damaged_card` | Avisa a la compañía de mi tarjeta de crédito que la tarjeta se partió en dos. | 7900 | Admitir | Reporta daño físico. |
| 019 | credit_cards | Tarjetas | Mejorar el puntaje crediticio `improve_credit_score` | ¿Qué pasos debo seguir para mejorar mi puntaje crediticio? | 900 | Admitir | Limitar a orientación sobre el perfil crediticio propio. Revisar consejos genéricos. |
| 020 | credit_cards | Tarjetas | Reportar una tarjeta perdida `report_lost_card` | Hay que avisar de inmediato a la compañía de la tarjeta de crédito que perdí la tarjeta que me dieron. | 7000 | Admitir | Pide registrar una pérdida. |
| 021 | credit_cards | Tarjetas | Consultar un rechazo de tarjeta `card_declined` | ¿Por qué no aceptaron mi tarjeta? | 14900 | Admitir | Consulta el motivo del rechazo de una operación. |
| 022 | credit_cards | Tarjetas | Cambiar el límite de crédito `credit_limit_change` | ¿Puedes averiguar si puedo obtener un límite mayor en mi tarjeta Discovery? | 12300 | Admitir | Solicita modificar la línea disponible. |
| 023 | credit_cards | Tarjetas | Consultar la tasa porcentual anual `apr` | ¿Es buena la tasa porcentual anual de mi tarjeta de crédito? | 5400 | Admitir | Consultar la tasa anual de la tarjeta. Revisar terminología y evitar equivalencias automáticas. |
| 024 | credit_cards | Tarjetas | Canjear recompensas `redeem_rewards` | Ya estoy listo para canjear todos los puntos que he acumulado con mi tarjeta de crédito. | 13000 | Admitir | Solicita utilizar puntos acumulados. |
| 025 | credit_cards | Tarjetas | Consultar el límite de crédito `credit_limit` | ¿Cuál es el límite de crédito de mi tarjeta de Old Navy? | 9100 | Admitir | Pregunta por la línea aprobada. |
| 026 | credit_cards | Tarjetas | Consultar recompensas acumuladas `rewards_balance` | ¿Cuánto he acumulado en recompensas con mi tarjeta Discover? | 3600 | Admitir | Consulta puntos disponibles. |
| 027 | credit_cards | Tarjetas | Consultar el estado de una solicitud `application_status` | ¿Cuándo procesarán mi solicitud de tarjeta de crédito? | 1500 | Admitir | Pregunta por una solicitud en trámite. |
| 028 | credit_cards | Tarjetas | Consultar el puntaje crediticio `credit_score` | ¿Cómo consulto mi puntaje crediticio? | 4000 | Admitir | Pide conocer el puntaje actual. |
| 029 | credit_cards | Tarjetas | Solicitar una tarjeta `new_card` | ¿Cómo puedo solicitar una tarjeta Discover? | 4100 | Admitir | Inicia la contratación de una tarjeta. |
| 030 | credit_cards | Tarjetas | Consultar comisiones internacionales `international_fees` | ¿Me cobran alguna comisión por usar mi tarjeta Chase si estoy en Tokio? | 9900 | Admitir | Consulta cargos por operaciones en otro país. |

## kitchen_and_dining

| ID | Dominio original | Dominio propuesto | Intención | Muestra | Índice de muestra | Decisión | Razón |
|---:|---|---|---|---|---:|---|---|
| 031 | kitchen_and_dining | — | Consultar la conservación de alimentos `food_last` | ¿Cuánto tiempo debe permanecer la gelatina en el refrigerador? | 6700 | Fuera | Pide consejos de conservación doméstica. |
| 032 | kitchen_and_dining | Restaurantes | Confirmar una reserva `confirm_reservation` | Verifica que tenga una reserva en Chili’s a nombre de John Doe. | 2600 | Admitir | Verifica una reserva existente. |
| 033 | kitchen_and_dining | Restaurantes | Consultar la espera `how_busy` | ¿Sabes cuánto habrá que esperar? | 9200 | Admitir | Consultar espera en restaurantes. Reservar esta frase si el local no se puede identificar. |
| 034 | kitchen_and_dining | — | Consultar ingredientes `ingredients_list` | ¿Qué le pones al gratinado de pollo con fideos? | 10200 | Fuera | Pide ingredientes de cocina. |
| 035 | kitchen_and_dining | — | Consultar calorías `calories` | ¿Puedes indicarme cuántas calorías tiene el batido? | 7800 | Fuera | Pregunta por el aporte calórico. |
| 036 | kitchen_and_dining | — | Consultar información nutricional `nutrition_info` | ¿Cuál es la información nutricional de los espaguetis? | 5500 | Fuera | Solicita datos nutricionales. |
| 037 | kitchen_and_dining | — | Pedir una receta `recipe` | ¿Cuál es la mejor manera de asar un pollo? | 14400 | Fuera | Pide instrucciones de preparación. |
| 038 | kitchen_and_dining | Restaurantes | Consultar reseñas `restaurant_reviews` | ¿A la gente le gustan las donas de TGI? | 8000 | Admitir | Consulta opiniones para elegir dónde consumir. |
| 039 | kitchen_and_dining | Restaurantes | Reservar una mesa `restaurant_reservation` | Llama a The Melt en Lakewood para pedir una mesa a las dos del lunes de la primera semana de marzo. | 2400 | Admitir | Solicita crear una reserva. |
| 040 | kitchen_and_dining | — | Pedir sugerencias de comida `meal_suggestion` | ¿Puedes sugerirme una cena francesa? | 14300 | Fuera | Busca una idea de comida sin elegir un local. |
| 041 | kitchen_and_dining | Restaurantes | Pedir sugerencias de restaurantes `restaurant_suggestion` | ¿Puedes recomendarme un restaurante para cenar esta noche? | 3500 | Admitir | Busca un establecimiento para comer. |
| 042 | kitchen_and_dining | Restaurantes | Cancelar una reserva `cancel_reservation` | Elimina mi reserva en Outback a nombre de Timmy. | 13700 | Admitir | Solicita anular una reserva existente. |
| 043 | kitchen_and_dining | — | Sustituir ingredientes `ingredient_substitution` | ¿Y si cambio el azúcar por bicarbonato de sodio? | 7100 | Fuera | Pide una alternativa culinaria. |
| 044 | kitchen_and_dining | — | Consultar el tiempo de cocción `cook_time` | ¿Cuánto tardará en cocinarse el pavo? | 6800 | Fuera | Consulta la duración de una cocción. |
| 045 | kitchen_and_dining | Restaurantes | Consultar si aceptan reservas `accept_reservations` | ¿Puedo hacer una reserva en Red Robin? | 9300 | Admitir | Pregunta si el local admite reservas. |

## home

| ID | Dominio original | Dominio propuesto | Intención | Muestra | Índice de muestra | Decisión | Razón |
|---:|---|---|---|---|---:|---|---|
| 046 | home | — | Identificar una canción `what_song` | ¿Qué canción está sonando? | 9800 | Fuera | Identifica música en reproducción. |
| 047 | home | — | Reproducir música `play_music` | ¿Puedes poner aquí algo de música de Three Six Mafia? | 13100 | Fuera | Pide reproducir música. |
| 048 | home | — | Modificar la lista de tareas `todo_list_update` | Necesito añadir la tarea de pasar la aspiradora a mi lista. | 4900 | Fuera | Modifica tareas personales. |
| 049 | home | — | Consultar recordatorios `reminder` | Dime mis recordatorios. | 5000 | Fuera | Consulta recordatorios personales. |
| 050 | home | — | Modificar recordatorios `reminder_update` | Recuérdame llamar a mi madre el sábado por la mañana. | 6900 | Fuera | Programa avisos personales. |
| 051 | home | — | Modificar el calendario `calendar_update` | Agrega mi cita con el dentista al calendario. | 13200 | Fuera | Edita una agenda personal. |
| 052 | home | Comercio electrónico | Consultar el estado de un pedido `order_status` | ¿Puedes localizar mi paquete en tránsito? | 9400 | Admitir | Rastrea un envío o pedido. |
| 053 | home | — | Modificar una lista de reproducción `update_playlist` | Añade lo que estoy escuchando a mi lista de jazz. | 13600 | Fuera | Gestiona una lista musical. |
| 054 | home | — | Consultar la lista de compras `shopping_list` | ¿Podrías decirme qué hay en mi lista de compras? | 12600 | Fuera | Consulta una lista personal sin vínculo explícito con una tienda. |
| 055 | home | — | Consultar el calendario `calendar` | ¿Tengo algo en el calendario para el primero de enero? | 5600 | Fuera | Consulta una agenda personal. |
| 056 | home | — | Pasar a la siguiente canción `next_song` | Salta esta canción. | 3300 | Fuera | Controla la reproducción. |
| 057 | home | Comercio electrónico | Hacer un pedido `order` | ¿Puedes pedirme más bolsas de plástico, por favor? | 14600 | Admitir | Solicita comprar un producto. |
| 058 | home | — | Consultar tareas `todo_list` | ¿Qué cosas tengo para hoy? | 7400 | Fuera | Consulta tareas personales. |
| 059 | home | — | Modificar la lista de compras `shopping_list_update` | Elimina las papas fritas de la lista de compras. | 2000 | Fuera | Edita una lista doméstica. Revisar aparte el carrito de la fila 2037. |
| 060 | home | — | Controlar dispositivos del hogar `smart_home` | ¿Puedes encender la calefacción, por favor? | 10500 | Fuera | Controla un dispositivo doméstico. |

## auto_and_commute

| ID | Dominio original | Dominio propuesto | Intención | Muestra | Índice de muestra | Decisión | Razón |
|---:|---|---|---|---|---:|---|---|
| 061 | auto_and_commute | — | Consultar la ubicación actual `current_location` | Busca mi ubicación en el mapa. | 10700 | Fuera | Pide geolocalización general. |
| 062 | auto_and_commute | — | Consultar cuándo cambiar el aceite `oil_change_when` | ¿Cuándo debería cambiar el aceite de mi auto? | 4500 | Fuera | Consulta un intervalo de mantenimiento. |
| 063 | auto_and_commute | — | Consultar cómo cambiar el aceite `oil_change_how` | ¿Cómo se cambia el aceite de un auto? | 2300 | Fuera | Pide instrucciones de mecánica. |
| 064 | auto_and_commute | — | Pedir un Uber `uber` | Reserva un Uber para seis personas para ir al cine. | 5700 | Fuera | Solicita transporte urbano bajo demanda. |
| 065 | auto_and_commute | — | Consultar el tráfico `traffic` | ¿Hay congestión en mi ruta al Whole Foods más cercano? | 14700 | Fuera | Consulta el tráfico vial. |
| 066 | auto_and_commute | — | Consultar la presión de los neumáticos `tire_pressure` | ¿Cómo está la presión de aire de mis neumáticos? | 5200 | Fuera | Pide datos de sensores del vehículo. |
| 067 | auto_and_commute | — | Programar mantenimiento `schedule_maintenance` | Tengo que llevar mi auto a mantenimiento. | 6200 | Fuera | Busca una cita en un taller. |
| 068 | auto_and_commute | — | Consultar el nivel de combustible `gas` | ¿A qué nivel está mi tanque de gasolina? | 13400 | Fuera | Consulta el nivel del tanque. |
| 069 | auto_and_commute | — | Consultar el rendimiento del combustible `mpg` | ¿Cuántas millas recorro por galón de gasolina? | 4400 | Fuera | Estima el consumo del vehículo. |
| 070 | auto_and_commute | — | Consultar la distancia o el tiempo de viaje `distance` | Tiempo estimado al aeropuerto desde mi ubicación actual, Los Ángeles. | 3000 | Fuera | Calcula un trayecto. |
| 071 | auto_and_commute | — | Pedir indicaciones `directions` | Estoy en casa, ¿dónde está el Starbucks más cercano? | 11600 | Fuera | Pide navegación general. |
| 072 | auto_and_commute | — | Consultar el último mantenimiento `last_maintenance` | Dime cuándo fue el último cambio de aceite de mi auto. | 10000 | Fuera | Consulta el historial del vehículo. |
| 073 | auto_and_commute | — | Consultar el tipo de gasolina `gas_type` | ¿Qué tipo de gasolina admite este auto? | 8400 | Fuera | Pregunta por combustible compatible. |
| 074 | auto_and_commute | — | Consultar el cambio de neumáticos `tire_change` | Dime en qué estado están mis neumáticos y cuándo debo reemplazarlos. | 8600 | Fuera | Consulta el desgaste de neumáticos. |
| 075 | auto_and_commute | — | Consultar el arranque con batería descargada `jump_start` | ¿Qué hago si se descargó la batería de mi auto? | 14200 | Fuera | Solicita asistencia mecánica. |

## travel

| ID | Dominio original | Dominio propuesto | Intención | Muestra | Índice de muestra | Decisión | Razón |
|---:|---|---|---|---|---:|---|---|
| 076 | travel | — | Consultar el tipo de enchufe `plug_type` | ¿Necesito un adaptador de enchufe si voy a México? | 8500 | Fuera | Pregunta por un estándar eléctrico del destino. |
| 077 | travel | Banca | Avisar de un viaje `travel_notification` | Estaré en Canadá del 10 al 12 de agosto. | 6300 | Admitir | Admitir avisos al banco. Apartar la muestra 6300 porque solo indica fechas y destino. |
| 078 | travel | — | Traducir una expresión `translate` | ¿Qué expresión usaría para decir «te amo» si fuera italiano? | 0 | Fuera | Pide traducción libre. Cambiar el idioma del chat es una función distinta. |
| 079 | travel | Viajes | Consultar el estado de un vuelo `flight_status` | ¿En qué intervalo de tiempo se prevé que aterrice el vuelo? | 1600 | Admitir | Consulta novedades de un vuelo. |
| 080 | travel | — | Consultar requisitos de visado `international_visa` | ¿Necesito una visa internacional para visitar Camboya? | 11300 | Fuera | Consulta requisitos migratorios generales sin gestionar una reserva. |
| 081 | travel | — | Consultar la zona horaria `timezone` | Zona horaria de Cuba. | 3200 | Fuera | Consulta la hora local sin gestionar un itinerario. |
| 082 | travel | Banca | Consultar el tipo de cambio `exchange_rate` | ¿Cuántos pesos me dan por un dólar? | 8700 | Admitir | Cotizar divisas como servicio bancario. Separar operaciones aritméticas. |
| 083 | travel | — | Pedir recomendaciones de viaje `travel_suggestion` | ¿Puedes sugerirme lugares para hacer turismo cuando llegue? | 4700 | Fuera | Pide ideas de destinos sin consultar paquetes de la agencia. |
| 084 | travel | — | Consultar alertas de viaje `travel_alert` | ¿Hay alguna alerta de viaje para Irlanda que deba conocer? | 700 | Fuera | Busca avisos públicos sobre destinos. Distinguirlos del estado de un vuelo. |
| 085 | travel | — | Consultar vacunas para viajar `vaccines` | ¿Hay alguna vacuna específica que deba ponerme antes de viajar a Inglaterra? | 11400 | Fuera | Consulta información sanitaria general del destino. |
| 086 | travel | Viajes | Localizar equipaje perdido `lost_luggage` | Localiza el equipaje perdido del vuelo de America Airlines en O’Hare. | 4200 | Admitir | Reclama equipaje extraviado. |
| 087 | travel | Viajes | Buscar o reservar vuelos `book_flight` | ¿Cuáles son las tarifas más baratas para vuelos de ida y vuelta de LAX a SFO con salida el 1 de abril y regreso el 7 de abril? | 12500 | Admitir | Consulta tarifas o solicita pasajes. |
| 088 | travel | Viajes | Buscar o reservar alojamiento `book_hotel` | Necesito una cama en Brownsburg cerca de Walmart del 4 al 5 de abril. | 10600 | Admitir | Busca disponibilidad o reserva alojamiento mediante la agencia. |
| 089 | travel | Viajes | Consultar el equipaje de mano permitido `carry_on` | Si vuelo con American a Los Ángeles, ¿cuántas piezas de equipaje de mano puedo llevar? | 6000 | Admitir | Consulta las condiciones de cabina. |
| 090 | travel | Viajes | Alquilar un vehículo `car_rental` | Quiero reservar un convertible del 2 al 18 de julio en Los Ángeles. | 14100 | Admitir | Solicita un alquiler que la agencia puede cotizar o reservar. |

## utility

| ID | Dominio original | Dominio propuesto | Intención | Muestra | Índice de muestra | Decisión | Razón |
|---:|---|---|---|---|---:|---|---|
| 091 | utility | — | Consultar el clima `weather` | ¿Cómo están las condiciones del tiempo en Orlando? | 10800 | Fuera | Consulta meteorología general. |
| 092 | utility | — | Programar una alarma `alarm` | Despiértame mañana al mediodía. | 7300 | Fuera | Programa una alarma personal. |
| 093 | utility | — | Consultar la fecha `date` | Quisiera saber qué fecha es hoy. | 5900 | Fuera | Pregunta la fecha del día. |
| 094 | utility | — | Localizar el teléfono `find_phone` | Necesito ayuda para encontrar mi teléfono móvil. | 600 | Fuera | Busca un dispositivo perdido. |
| 095 | utility | — | Compartir la ubicación `share_location` | Diles a Lydia y Laura dónde estoy. | 12900 | Fuera | Transmite la ubicación a contactos. |
| 096 | utility | — | Programar un temporizador `timer` | Por favor, pon un temporizador de cuatro minutos. | 200 | Fuera | Inicia una cuenta regresiva. |
| 097 | utility | — | Hacer una llamada `make_call` | Llama por teléfono a Yiming. | 7200 | Fuera | Solicita una llamada personal. |
| 098 | utility | — | Calcular `calculator` | ¿Cuánto es 7 por 7? | 5800 | Fuera | Pide aritmética general. |
| 099 | utility | — | Consultar una definición `definition` | ¿Qué significa realismo? | 300 | Fuera | Consulta un diccionario. |
| 100 | utility | — | Convertir unidades `measurement_conversion` | ¿Cuántos centímetros hay en una pulgada? | 10400 | Fuera | Convierte unidades físicas. |
| 101 | utility | — | Lanzar una moneda `flip_coin` | Por favor, lanza una moneda y dime de qué lado cae. | 1700 | Fuera | Pide un resultado aleatorio. |
| 102 | utility | — | Consultar la ortografía `spelling` | ¿Cómo se escribe «potato»? | 11700 | Fuera | Solicita deletreo. |
| 103 | utility | — | Consultar la hora `time` | ¿Qué hora es en Punta Gorda, Florida? | 1400 | Fuera | Pregunta la hora actual. Distinguir de zona horaria. |
| 104 | utility | — | Lanzar dados `roll_dice` | ¿Puedes lanzar un dado de veinte caras? | 6600 | Fuera | Simula dados. |
| 105 | utility | — | Enviar un mensaje de texto `text` | ¿Puedes enviarle un mensaje de texto a Elizabeth y decirle que olvidé traer bebidas? | 12700 | Fuera | Pide mensajería personal. |

## work

| ID | Dominio original | Dominio propuesto | Intención | Muestra | Índice de muestra | Decisión | Razón |
|---:|---|---|---|---|---:|---|---|
| 106 | work | Recursos humanos | Consultar el estado de una solicitud de descanso `pto_request_status` | ¿Ya aprobaron mi solicitud de vacaciones? | 3900 | Admitir | Consulta una solicitud de descanso ya enviada. |
| 107 | work | — | Consultar el próximo feriado `next_holiday` | ¿Cuándo es el próximo feriado, por favor? | 8800 | Fuera | Consulta un feriado general. Revisar aparte los días libres de la empresa. |
| 108 | work | Seguros | Contratar o cambiar un seguro `insurance_change` | ¿Cómo creo un nuevo plan de seguro de AAA? | 500 | Admitir | Contrata o modifica una póliza. Revisar proveedores extranjeros como AAA. |
| 109 | work | Seguros | Consultar la cobertura del seguro `insurance` | ¿En qué consisten mis beneficios de salud? | 4800 | Admitir | Consulta la cobertura del plan del usuario. |
| 110 | work | Recursos humanos | Consultar una reunión programada `meeting_schedule` | ¿A qué hora es la reunión de hoy con John? | 10100 | Admitir | Consulta una reunión laboral existente. |
| 111 | work | Recursos humanos | Consultar la fecha de pago `payday` | ¿En qué fecha me pagan? | 1200 | Admitir | Pregunta cuándo se paga la remuneración. |
| 112 | work | — | Consultar impuestos `taxes` | ¿Cuánto debo pagar en impuestos estatales? | 10900 | Fuera | Solicita orientación tributaria general. Revisar aparte consultas de planilla. |
| 113 | work | Recursos humanos | Consultar ingresos `income` | ¿Puedes decirme cuáles son mis ingresos totales del período de pago? | 14500 | Admitir | Consulta remuneraciones del período. |
| 114 | work | — | Transferir el plan de jubilación 401(k) `rollover_401k` | Formas de transferir mi plan 401(k). | 2800 | Excluir | El traslado de un plan 401(k) queda fuera de la población elegida. |
| 115 | work | Recursos humanos | Consultar días de descanso disponibles `pto_balance` | ¿Cómo está mi calendario de vacaciones? | 11500 | Admitir | Consulta días disponibles. Revisar ambigüedad con calendario. |
| 116 | work | Recursos humanos | Solicitar descanso remunerado `pto_request` | ¿Cómo presento una solicitud de descanso remunerado del día 1 al 9? | 800 | Admitir | Solicita descanso remunerado. |
| 117 | work | — | Localizar el formulario W-2 `w2` | ¿Dónde puedo encontrar mi W-2 para declarar mis impuestos? | 7600 | Excluir | El formulario fiscal W-2 pertenece al contexto estadounidense. |
| 118 | work | Recursos humanos | Programar una reunión `schedule_meeting` | Quiero saber si hay una sala de reuniones disponible a las ocho. | 8300 | Admitir | Organiza una reunión o busca sala. |
| 119 | work | Recursos humanos | Configurar el depósito directo `direct_deposit` | Busca en internet cómo configurar el depósito directo. | 12100 | Admitir | Consulta cómo configurar el abono de haberes. |
| 120 | work | Recursos humanos | Consultar días de descanso utilizados `pto_used` | ¿Ya usé la mitad de mis días libres? | 6100 | Admitir | Consulta descansos consumidos. |

## small_talk

| ID | Dominio original | Dominio propuesto | Intención | Muestra | Índice de muestra | Decisión | Razón |
|---:|---|---|---|---|---:|---|---|
| 121 | small_talk | — | Preguntar por el creador `who_made_you` | ¿Quién te creó? | 2900 | Fuera | Pregunta por la autoría técnica del asistente. |
| 122 | small_talk | — | Preguntar por el sentido de la vida `meaning_of_life` | ¿Tiene sentido la vida? | 400 | Fuera | Plantea una cuestión filosófica general. |
| 123 | small_talk | Atención conversacional | Preguntar para quién trabaja el asistente `who_do_you_work_for` | ¿Quién es tu empleador? | 9000 | Admitir | Identifica la organización responsable. |
| 124 | small_talk | — | Preguntar por las mascotas del asistente `do_you_have_pets` | ¿Qué tipo de mascota tienes? | 8200 | Fuera | Pregunta por la vida privada simulada. |
| 125 | small_talk | — | Preguntar por las aficiones del asistente `what_are_your_hobbies` | ¿Qué tipo de cosas te interesan? | 12400 | Fuera | Explora gustos personales del asistente. |
| 126 | small_talk | — | Pedir un dato curioso `fun_fact` | Cuéntame un dato interesante sobre los Funko Pop. | 1000 | Fuera | Busca entretenimiento general. |
| 127 | small_talk | Atención conversacional | Preguntar el nombre del asistente `what_is_your_name` | ¿Cuál es tu nombre completo? | 12000 | Admitir | Consulta la identidad del asistente. |
| 128 | small_talk | — | Preguntar por el origen del asistente `where_are_you_from` | ¿De dónde eres originalmente? | 1900 | Fuera | Pregunta por el origen del asistente, ajeno al servicio. |
| 129 | small_talk | Atención conversacional | Despedirse `goodbye` | ¡Sayonara, dispositivo de IA! | 9600 | Admitir | Cierra la conversación. |
| 130 | small_talk | Atención conversacional | Agradecer `thank_you` | Me has ayudado mucho, muchísimas gracias. | 6500 | Admitir | Reconoce la ayuda recibida. |
| 131 | small_talk | Atención conversacional | Saludar `greeting` | ¿Qué tal todo? | 11800 | Admitir | Inicia la atención. |
| 132 | small_talk | — | Pedir un chiste `tell_joke` | Por favor, cuéntame unos buenos chistes de una sola frase. | 13800 | Fuera | Solicita entretenimiento. |
| 133 | small_talk | Atención conversacional | Preguntar si el asistente es un bot `are_you_a_bot` | ¿Podría saber si eres una persona real o una IA? | 13300 | Admitir | Pregunta si la atención es automatizada. |
| 134 | small_talk | — | Preguntar la edad del asistente `how_old_are_you` | ¿Cuándo era tu cumpleaños? | 14000 | Fuera | Pregunta por una característica biográfica ficticia. |
| 135 | small_talk | Atención conversacional | Consultar las capacidades del asistente `what_can_i_ask_you` | ¿En qué cosas puedes ayudarme exactamente? | 2100 | Admitir | Busca conocer los servicios admitidos. |

## meta

| ID | Dominio original | Dominio propuesto | Intención | Muestra | Índice de muestra | Decisión | Razón |
|---:|---|---|---|---|---:|---|---|
| 136 | meta | — | Cambiar la velocidad del habla `change_speed` | ¿Puedes hablar más despacio? | 5100 | Fuera | Ajusta la velocidad de la voz. |
| 137 | meta | Gestión del chat | Consultar el nombre del usuario `user_name` | ¿Cómo me llamas? | 3100 | Admitir | Consulta el nombre con que se identifica al usuario. |
| 138 | meta | — | Activar el modo susurro `whisper_mode` | Cambia al modo susurro. | 11100 | Fuera | Solicita una modalidad de voz. |
| 139 | meta | — | Afirmar `yes` | Sí. | 4600 | Excluir | La afirmación omite qué acción se acepta. |
| 140 | meta | — | Cambiar el volumen `change_volume` | Sube el volumen a cuatro, por favor. | 8900 | Fuera | Ajusta el audio del dispositivo. |
| 141 | meta | — | Negar `no` | No, eso es incorrecto. | 5300 | Excluir | La negativa puede corregir un dato o rechazar una operación. |
| 142 | meta | Gestión del chat | Cambiar el idioma `change_language` | Ajusta tu configuración de idioma al inglés. | 1100 | Admitir | Cambia el idioma de atención. |
| 143 | meta | Gestión del chat | Pedir que se repita algo `repeat` | No te oí, por favor repítelo. | 4300 | Admitir | Pide repetir la respuesta. La petición se reconoce aunque falte su contenido. |
| 144 | meta | — | Cambiar el acento `change_accent` | Usa un acento diferente. | 7500 | Fuera | Modifica la voz del asistente. |
| 145 | meta | Gestión del chat | Cancelar la acción actual `cancel` | Por favor, cancela lo que estás haciendo, cambié de opinión. | 11200 | Admitir | Detener una acción es una petición explícita. Revisar órdenes de voz y anulaciones ambiguas. |
| 146 | meta | — | Sincronizar un dispositivo `sync_device` | Por favor, vincúlate con mi teléfono. | 6400 | Fuera | Conecta un dispositivo. |
| 147 | meta | — | Cambiar el nombre del usuario `change_user_name` | Por favor, cambia el nombre con el que te diriges a mí. | 1800 | Fuera | Modifica el nombre del usuario. El alcance elegido solo permite consultarlo. |
| 148 | meta | — | Cambiar el nombre del asistente `change_ai_name` | Cámbiate el nombre a Betty. | 13900 | Fuera | Cambia la identidad nominal del asistente. |
| 149 | meta | — | Restablecer la configuración `reset_settings` | Haz que la configuración vuelva a su estado original. | 11900 | Fuera | Restaura preferencias. Revisar por separado intentos de anular reglas. |
| 150 | meta | — | Expresar duda `maybe` | No sé la respuesta. | 2200 | Excluir | La duda es reconocible, pero falta la solicitud a la que responde. |

## Proyección antes de la auditoría

En Full y Plus coinciden cinco particiones. Unir solo los pares únicos de `oos_train` da 251 (100 + 250 − 99). Con 100 en validación y 1 000 en prueba resultan 1 351 OOS originales, todavía sujetos a revisión del nuevo alcance. Las 150 intenciones aportan 100, 20 y 30 mensajes cada una, respectivamente en entrenamiento, validación y prueba.

| Partición | Admitir | Fuera por catálogo | OOS originales | Excluir por contexto | Excluir por localización | Error 1300 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| Entrenamiento | 6 799 | 7 600 | 251 | 300 | 300 | 1 | 15 251 |
| Validación | 1 360 | 1 520 | 100 | 60 | 60 | 0 | 3 100 |
| Prueba | 2 040 | 2 280 | 1 000 | 90 | 90 | 0 | 5 500 |
| Total | 10 199 | 11 400 | 1 351 | 450 | 450 | 1 | 23 851 |

Quedan 22 950 candidatos, 10 199 dentro y 12 751 fuera si se confirma el mapeo. Con 75 serían 11 249 y 10 501. En ambos casos faltan las inyecciones, la revisión individual, el control de exposición previa y los grupos de duplicados. No se ha medido el balance final.

## Particiones y próximo paso

Conservar las particiones de [Larson et al., sección 2](https://aclanthology.org/D19-1131.pdf) para respetar la separación por participante o consigna. Sobre los 22 950 candidatos, entrenamiento ajusta parámetros (14 650), validación selecciona configuraciones (2 980) y prueba evalúa una sola vez tras congelar decisiones (5 320). No mover ejemplos de prueba para equilibrar. Si una familia cruza particiones, retirar las copias de desarrollo correspondientes.

[Google](https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets) explica que el reparto depende de los datos. [Stanford CS230](https://cs230.stanford.edu/files/old_slides/C3M1.pdf#page=16) presenta 60/20/20 como ejemplo. Para PIGuard, justificar la reserva por grupos independientes, cobertura y precisión requerida de las estimaciones por clase.

Tras acordar el catálogo, revisar primero las excepciones de entrenamiento en [intent-samples.md](intent-samples.md). Excluir una sola vez la consulta meteorológica `train[1300]` etiquetada como reposición de tarjeta. La [lectura 9](../readings/reading-summary.md) permite proponer una auditoría futura con [Confident Learning](https://doi.org/10.1613/jair.1.12125) y revisión humana. Un clasificador de alcance puede pasar por alto errores entre acciones admitidas. Para auditarlas se necesitan predicciones de intención fuera de muestra en desarrollo.
