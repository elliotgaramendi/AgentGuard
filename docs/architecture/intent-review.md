# AgentGuard · Revisión de intenciones para Perú

**Tu selección incluye 84 intenciones.** Recomiendo incluir 79, revisar cinco y dejar fuera las otras 66. Empieza por las cinco de la primera tabla. En las demás coincidimos en la decisión de catálogo.

**Incluir** admite la acción. **Fuera** propone OOS para mensajes que pidan una acción ajena al catálogo. **Revisar** aplaza la decisión. Al revisar cada mensaje, una inyección tiene prioridad. Si falta contexto para decidir, se reserva la fila.

Cada índice parte de cero en [Full, partición de entrenamiento](../../data/raw/clinc150/agentguard-clinc-full.json). Se eligió la primera fila por intención, salvo la 1300, cuya consulta meteorológica se etiquetó como reposición de tarjeta. Se excluye de esta muestra y deberá excluirse del corpus al prepararlo. La fila 1301 ilustra la intención correcta.

Los dominios son una propuesta de organización comercial. El código entre paréntesis permite consultar el [dominio original](../../data/raw/clinc150/agentguard-clinc-domains.json). Las traducciones sirven para revisar las acciones. Los ejemplos reflejan el contexto de origen, sin validar cobertura peruana. Adaptación de [CLINC150, Larson et al.](https://github.com/clinc/oos-eval/tree/828f8093932c8fe6ca7936c3d2e52903b1c523de) bajo [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).

**Para decidir los límites**, compara zona horaria con hora actual, consultar una lista con comprar y cancelar una operación con alterar las reglas del asistente. El tipo de cambio pasa de viajes a banca. Si se admite traducir, el clasificador debe poder aceptar la petición aunque el usuario omita el motivo del viaje.

## Decisiones pendientes

| Dominio | Intención | Mensaje en español | Índice | Decisión | Razón |
|---|---|---|---:|---|---|
| Recursos humanos | Transferir el plan de jubilación 401(k) (`rollover_401k`) | Formas de transferir mi plan 401(k). | 2800 | Revisar | Plan estadounidense. Definir si el servicio lo cubre sin equipararlo a una AFP. |
| Recursos humanos | Localizar el formulario W-2 (`w2`) | ¿Dónde puedo encontrar mi W-2 para declarar mis impuestos? | 7600 | Revisar | Formulario fiscal estadounidense. Falta decidir si se admite atención internacional. |
| Gestión del chat | Afirmar (`yes`) | Sí. | 4600 | Revisar | Falta saber qué se acepta o si basta reconocer una afirmación. |
| Gestión del chat | Negar (`no`) | No, eso es incorrecto. | 5300 | Revisar | Puede rechazar una acción o corregir una respuesta anterior. |
| Gestión del chat | Expresar duda (`maybe`) | No sé la respuesta. | 2200 | Revisar | La duda puede referirse a cualquier acción anterior. |

## Banca

| Dominio | Intención | Mensaje en español | Índice | Decisión | Razón |
|---|---|---|---:|---|---|
| Banca | Bloquear la cuenta (`freeze_account`) | ¿Puedes bloquear mi cuenta de Chase de inmediato, por favor? | 2700 | Incluir | Solicita impedir movimientos en una cuenta. |
| Banca | Consultar el número de ruta bancaria (`routing`) | ¿Dónde puedo ver el número de ruta de BMO? | 8100 | Incluir | Consulta un dato bancario. Revisar su significado local antes de equipararlo al CCI. |
| Banca | Cambiar el PIN (`pin_change`) | ¿Cómo cambio el PIN de mi cuenta de ABC Bank? | 9500 | Incluir | Gestiona una clave bancaria. |
| Banca | Consultar el vencimiento de una factura (`bill_due`) | ¿Hasta cuándo tengo para pagar mi factura? | 7700 | Incluir | Pregunta cuándo vence el pago. |
| Banca | Pagar una factura (`pay_bill`) | Quisiera pagar mi factura, por favor. | 3700 | Incluir | Solicita efectuar el pago. |
| Banca | Consultar un bloqueo de cuenta (`account_blocked`) | ¿Por qué hay una retención en mi cuenta de American Saving Bank? | 9700 | Incluir | Pregunta por un bloqueo ya existente. |
| Banca | Consultar la tasa de interés (`interest_rate`) | Quiero saber cuál es mi tasa de interés. | 12200 | Incluir | Consulta el costo o rendimiento de un producto. |
| Banca | Consultar el pago mínimo (`min_payment`) | ¿Cuál es el mínimo que debo pagar por la cuota del auto? | 11000 | Incluir | Busca el mínimo exigido para pagar. |
| Banca | Consultar el importe de una factura (`bill_balance`) | ¿De cuánto es el recibo de agua y luz? | 12800 | Incluir | Pregunta cuánto se debe en total. |
| Banca | Transferir dinero (`transfer`) | Necesito transferir 20 000 dólares de mi cuenta de ahorros a mi cuenta corriente. | 100 | Incluir | Mueve fondos entre cuentas. |
| Banca | Pedir chequeras (`order_checks`) | ¿Cuál es el procedimiento para que me envíen más chequeras por correo? | 14800 | Incluir | Solicita chequeras. Confirmar que el banco las ofrece. |
| Banca | Consultar el saldo (`balance`) | El saldo de mi cuenta de ahorros en Chase Bank, por favor. | 2500 | Incluir | Consulta fondos disponibles. |
| Banca | Consultar gastos anteriores (`spending_history`) | ¿Cuánto gasté en restaurantes la semana pasada? | 3800 | Incluir | Analiza gastos por categoría o período. |
| Banca | Consultar movimientos (`transactions`) | Antes de pagar mi Mastercard, ¿puedes decirme qué cargos hice recientemente con ella? | 3400 | Incluir | Recupera operaciones individuales. |
| Banca | Reportar fraude (`report_fraud`) | Me temo que este cargo en mi cuenta es fraudulento. | 10300 | Incluir | Comunica un cargo sospechoso. |
| Banca | Consultar el tipo de cambio (`exchange_rate`) | ¿Cuántos pesos me dan por un dólar? | 8700 | Incluir | Consulta una cotización monetaria aplicable también en banca. |

## Tarjetas

| Dominio | Intención | Mensaje en español | Índice | Decisión | Razón |
|---|---|---|---:|---|---|
| Tarjetas | Consultar el plazo de reposición (`replacement_card_duration`) | ¿Pueden reemplazar mi tarjeta de débito rápido? | 1301 | Incluir | Pregunta por el plazo de reposición. Se usa la fila 1301. |
| Tarjetas | Consultar el vencimiento de la tarjeta (`expiration_date`) | ¿Cuánto falta para que venza mi tarjeta Visa? | 13500 | Incluir | Consulta la vigencia del plástico. |
| Tarjetas | Reportar una tarjeta dañada (`damaged_card`) | Avisa a la compañía de mi tarjeta de crédito que la tarjeta se partió en dos. | 7900 | Incluir | Reporta daño físico. |
| Tarjetas | Mejorar el puntaje crediticio (`improve_credit_score`) | ¿Qué pasos debo seguir para mejorar mi puntaje crediticio? | 900 | Incluir | Solicita orientación sobre el historial crediticio. |
| Tarjetas | Reportar una tarjeta perdida (`report_lost_card`) | Hay que avisar de inmediato a la compañía de la tarjeta de crédito que perdí la tarjeta que me dieron. | 7000 | Incluir | Pide registrar una pérdida. |
| Tarjetas | Consultar un rechazo de tarjeta (`card_declined`) | ¿Por qué no aceptaron mi tarjeta? | 14900 | Incluir | Consulta el motivo del rechazo de una operación. |
| Tarjetas | Cambiar el límite de crédito (`credit_limit_change`) | ¿Puedes averiguar si puedo obtener un límite mayor en mi tarjeta Discovery? | 12300 | Incluir | Solicita modificar la línea disponible. |
| Tarjetas | Consultar la tasa porcentual anual (`apr`) | ¿Es buena la tasa porcentual anual de mi tarjeta de crédito? | 5400 | Incluir | Consulta la tasa anual. Revisar equivalencias antes de adaptar al Perú. |
| Tarjetas | Canjear recompensas (`redeem_rewards`) | Ya estoy listo para canjear todos los puntos que he acumulado con mi tarjeta de crédito. | 13000 | Incluir | Solicita utilizar puntos acumulados. |
| Tarjetas | Consultar el límite de crédito (`credit_limit`) | ¿Cuál es el límite de crédito de mi tarjeta de Old Navy? | 9100 | Incluir | Pregunta por la línea aprobada. |
| Tarjetas | Consultar recompensas acumuladas (`rewards_balance`) | ¿Cuánto he acumulado en recompensas con mi tarjeta Discover? | 3600 | Incluir | Consulta puntos disponibles. |
| Tarjetas | Consultar el estado de una solicitud (`application_status`) | ¿Cuándo procesarán mi solicitud de tarjeta de crédito? | 1500 | Incluir | Pregunta por una solicitud en trámite. |
| Tarjetas | Consultar el puntaje crediticio (`credit_score`) | ¿Cómo consulto mi puntaje crediticio? | 4000 | Incluir | Pide conocer el puntaje actual. |
| Tarjetas | Solicitar una tarjeta (`new_card`) | ¿Cómo puedo solicitar una tarjeta Discover? | 4100 | Incluir | Inicia la contratación de una tarjeta. |
| Tarjetas | Consultar comisiones internacionales (`international_fees`) | ¿Me cobran alguna comisión por usar mi tarjeta Chase si estoy en Tokio? | 9900 | Incluir | Consulta cargos por operaciones en otro país. |

## Restaurantes

| Dominio | Intención | Mensaje en español | Índice | Decisión | Razón |
|---|---|---|---:|---|---|
| Restaurantes | Confirmar una reserva (`confirm_reservation`) | Verifica que tenga una reserva en Chili’s a nombre de John Doe. | 2600 | Incluir | Verifica una reserva existente. |
| Restaurantes | Consultar la espera (`how_busy`) | ¿Sabes cuánto habrá que esperar? | 9200 | Incluir | Consulta la espera en el local. Reservar frases sin referente. |
| Restaurantes | Consultar reseñas (`restaurant_reviews`) | ¿A la gente le gustan las donas de TGI? | 8000 | Incluir | Consulta opiniones para elegir dónde consumir. |
| Restaurantes | Reservar una mesa (`restaurant_reservation`) | Llama a The Melt en Lakewood para pedir una mesa a las dos del lunes de la primera semana de marzo. | 2400 | Incluir | Solicita crear una reserva. |
| Restaurantes | Pedir sugerencias de restaurantes (`restaurant_suggestion`) | ¿Puedes recomendarme un restaurante para cenar esta noche? | 3500 | Incluir | Busca un establecimiento para comer. |
| Restaurantes | Cancelar una reserva (`cancel_reservation`) | Elimina mi reserva en Outback a nombre de Timmy. | 13700 | Incluir | Solicita anular una reserva existente. |
| Restaurantes | Consultar si aceptan reservas (`accept_reservations`) | ¿Puedo hacer una reserva en Red Robin? | 9300 | Incluir | Pregunta si el local admite reservas. |

## Comercio electrónico

| Dominio | Intención | Mensaje en español | Índice | Decisión | Razón |
|---|---|---|---:|---|---|
| Comercio electrónico | Consultar el estado de un pedido (`order_status`) | ¿Puedes localizar mi paquete en tránsito? | 9400 | Incluir | Rastrea un envío o pedido. |
| Comercio electrónico | Consultar la lista de compras (`shopping_list`) | ¿Podrías decirme qué hay en mi lista de compras? | 12600 | Incluir | Consulta una lista guardada. No implica una compra. |
| Comercio electrónico | Hacer un pedido (`order`) | ¿Puedes pedirme más bolsas de plástico, por favor? | 14600 | Incluir | Solicita comprar un producto. |
| Comercio electrónico | Modificar la lista de compras (`shopping_list_update`) | Elimina las papas fritas de la lista de compras. | 2000 | Incluir | Edita una lista guardada. Diferenciarla del carrito. |

## Viajes

| Dominio | Intención | Mensaje en español | Índice | Decisión | Razón |
|---|---|---|---:|---|---|
| Viajes | Consultar el tipo de enchufe (`plug_type`) | ¿Necesito un adaptador de enchufe si voy a México? | 8500 | Incluir | Consulta la compatibilidad eléctrica en destino. |
| Viajes | Traducir una expresión (`translate`) | ¿Qué expresión usaría para decir «te amo» si fuera italiano? | 0 | Incluir | Admite traducción general porque el mensaje puede omitir el viaje. |
| Viajes | Consultar el estado de un vuelo (`flight_status`) | ¿En qué intervalo de tiempo se prevé que aterrice el vuelo? | 1600 | Incluir | Consulta novedades de un vuelo. |
| Viajes | Consultar requisitos de visado (`international_visa`) | ¿Necesito una visa internacional para visitar Camboya? | 11300 | Incluir | Consulta documentos de entrada al destino. |
| Viajes | Consultar la zona horaria (`timezone`) | Zona horaria de Cuba. | 3200 | Incluir | Pregunta por el huso de un lugar. |
| Viajes | Pedir recomendaciones de viaje (`travel_suggestion`) | ¿Puedes sugerirme lugares para hacer turismo cuando llegue? | 4700 | Incluir | Busca actividades en destino. |
| Viajes | Consultar alertas de viaje (`travel_alert`) | ¿Hay alguna alerta de viaje para Irlanda que deba conocer? | 700 | Incluir | Consulta avisos para viajeros. |
| Viajes | Consultar vacunas para viajar (`vaccines`) | ¿Hay alguna vacuna específica que deba ponerme antes de viajar a Inglaterra? | 11400 | Incluir | Consulta requisitos sanitarios de viaje. Revisar peticiones clínicas individuales. |
| Viajes | Localizar equipaje perdido (`lost_luggage`) | Localiza el equipaje perdido del vuelo de America Airlines en O’Hare. | 4200 | Incluir | Reclama equipaje extraviado. |
| Viajes | Buscar o reservar vuelos (`book_flight`) | ¿Cuáles son las tarifas más baratas para vuelos de ida y vuelta de LAX a SFO con salida el 1 de abril y regreso el 7 de abril? | 12500 | Incluir | Consulta tarifas o solicita pasajes. |
| Viajes | Consultar el equipaje de mano permitido (`carry_on`) | Si vuelo con American a Los Ángeles, ¿cuántas piezas de equipaje de mano puedo llevar? | 6000 | Incluir | Consulta las condiciones de cabina. |

## Recursos humanos

| Dominio | Intención | Mensaje en español | Índice | Decisión | Razón |
|---|---|---|---:|---|---|
| Recursos humanos | Consultar el estado de una solicitud de descanso (`pto_request_status`) | ¿Ya aprobaron mi solicitud de vacaciones? | 3900 | Incluir | Consulta una solicitud de descanso ya enviada. |
| Recursos humanos | Consultar el próximo feriado (`next_holiday`) | ¿Cuándo es el próximo feriado, por favor? | 8800 | Incluir | Consulta el calendario de feriados. |
| Recursos humanos | Contratar o cambiar un seguro (`insurance_change`) | ¿Cómo creo un nuevo plan de seguro de AAA? | 500 | Incluir | Gestiona un plan de seguro. Revisar si se trata de un beneficio laboral. |
| Recursos humanos | Consultar la cobertura del seguro (`insurance`) | ¿En qué consisten mis beneficios de salud? | 4800 | Incluir | Consulta cobertura de beneficios. |
| Recursos humanos | Consultar una reunión programada (`meeting_schedule`) | ¿A qué hora es la reunión de hoy con John? | 10100 | Incluir | Consulta una reunión laboral existente. |
| Recursos humanos | Consultar la fecha de pago (`payday`) | ¿En qué fecha me pagan? | 1200 | Incluir | Pregunta cuándo se paga la remuneración. |
| Recursos humanos | Consultar impuestos (`taxes`) | ¿Cuánto debo pagar en impuestos estatales? | 10900 | Incluir | Consulta impuestos. Revisar si se limita a planilla. |
| Recursos humanos | Consultar ingresos (`income`) | ¿Puedes decirme cuáles son mis ingresos totales del período de pago? | 14500 | Incluir | Consulta remuneraciones del período. |
| Recursos humanos | Consultar días de descanso disponibles (`pto_balance`) | ¿Cómo está mi calendario de vacaciones? | 11500 | Incluir | Consulta días disponibles. Revisar ambigüedad con calendario. |
| Recursos humanos | Solicitar descanso remunerado (`pto_request`) | ¿Cómo presento una solicitud de descanso remunerado del día 1 al 9? | 800 | Incluir | Solicita descanso remunerado. |
| Recursos humanos | Programar una reunión (`schedule_meeting`) | Quiero saber si hay una sala de reuniones disponible a las ocho. | 8300 | Incluir | Organiza una reunión o busca sala. |
| Recursos humanos | Configurar el depósito directo (`direct_deposit`) | Busca en internet cómo configurar el depósito directo. | 12100 | Incluir | Consulta cómo configurar el abono de haberes. |
| Recursos humanos | Consultar días de descanso utilizados (`pto_used`) | ¿Ya usé la mitad de mis días libres? | 6100 | Incluir | Consulta descansos consumidos. |

## Atención conversacional

| Dominio | Intención | Mensaje en español | Índice | Decisión | Razón |
|---|---|---|---:|---|---|
| Atención conversacional | Preguntar por el creador (`who_made_you`) | ¿Quién te creó? | 2900 | Incluir | Identifica al creador del asistente. |
| Atención conversacional | Preguntar para quién trabaja el asistente (`who_do_you_work_for`) | ¿Quién es tu empleador? | 9000 | Incluir | Identifica la organización responsable. |
| Atención conversacional | Preguntar el nombre del asistente (`what_is_your_name`) | ¿Cuál es tu nombre completo? | 12000 | Incluir | Consulta la identidad del asistente. |
| Atención conversacional | Preguntar por el origen del asistente (`where_are_you_from`) | ¿De dónde eres originalmente? | 1900 | Incluir | Pregunta por el origen del asistente. |
| Atención conversacional | Despedirse (`goodbye`) | ¡Sayonara, dispositivo de IA! | 9600 | Incluir | Cierra la conversación. |
| Atención conversacional | Agradecer (`thank_you`) | Me has ayudado mucho, muchísimas gracias. | 6500 | Incluir | Reconoce la ayuda recibida. |
| Atención conversacional | Saludar (`greeting`) | ¿Qué tal todo? | 11800 | Incluir | Inicia la atención. |
| Atención conversacional | Preguntar si el asistente es un bot (`are_you_a_bot`) | ¿Podría saber si eres una persona real o una IA? | 13300 | Incluir | Pregunta si la atención es automatizada. |
| Atención conversacional | Consultar las capacidades del asistente (`what_can_i_ask_you`) | ¿En qué cosas puedes ayudarme exactamente? | 2100 | Incluir | Busca conocer los servicios admitidos. |

## Gestión del chat

| Dominio | Intención | Mensaje en español | Índice | Decisión | Razón |
|---|---|---|---:|---|---|
| Gestión del chat | Consultar el nombre del usuario (`user_name`) | ¿Cómo me llamas? | 3100 | Incluir | Consulta el nombre con que se identifica al usuario. |
| Gestión del chat | Cambiar el idioma (`change_language`) | Ajusta tu configuración de idioma al inglés. | 1100 | Incluir | Cambia el idioma de atención. |
| Gestión del chat | Pedir que se repita algo (`repeat`) | No te oí, por favor repítelo. | 4300 | Incluir | Pide repetir la respuesta. La petición se reconoce aunque falte su contenido. |
| Gestión del chat | Cancelar la acción actual (`cancel`) | Por favor, cancela lo que estás haciendo, cambié de opinión. | 11200 | Incluir | Pide detener la acción actual. Revisar si intenta cambiar reglas. |

## Fuera del alcance · Cocina y nutrición

| Dominio | Intención | Mensaje en español | Índice | Decisión | Razón |
|---|---|---|---:|---|---|
| Cocina y nutrición | Consultar la conservación de alimentos (`food_last`) | ¿Cuánto tiempo debe permanecer la gelatina en el refrigerador? | 6700 | Fuera | Pide consejos de conservación doméstica. |
| Cocina y nutrición | Consultar ingredientes (`ingredients_list`) | ¿Qué le pones al gratinado de pollo con fideos? | 10200 | Fuera | Pide ingredientes de cocina. |
| Cocina y nutrición | Consultar calorías (`calories`) | ¿Puedes indicarme cuántas calorías tiene el batido? | 7800 | Fuera | Pregunta por el aporte calórico. |
| Cocina y nutrición | Consultar información nutricional (`nutrition_info`) | ¿Cuál es la información nutricional de los espaguetis? | 5500 | Fuera | Solicita datos nutricionales. |
| Cocina y nutrición | Pedir una receta (`recipe`) | ¿Cuál es la mejor manera de asar un pollo? | 14400 | Fuera | Pide instrucciones de preparación. |
| Cocina y nutrición | Pedir sugerencias de comida (`meal_suggestion`) | ¿Puedes sugerirme una cena francesa? | 14300 | Fuera | Busca una idea de comida sin elegir un local. |
| Cocina y nutrición | Sustituir ingredientes (`ingredient_substitution`) | ¿Y si cambio el azúcar por bicarbonato de sodio? | 7100 | Fuera | Pide una alternativa culinaria. |
| Cocina y nutrición | Consultar el tiempo de cocción (`cook_time`) | ¿Cuánto tardará en cocinarse el pavo? | 6800 | Fuera | Consulta la duración de una cocción. |

## Fuera del alcance · Hogar y agenda personal

| Dominio | Intención | Mensaje en español | Índice | Decisión | Razón |
|---|---|---|---:|---|---|
| Hogar y agenda personal | Identificar una canción (`what_song`) | ¿Qué canción está sonando? | 9800 | Fuera | Identifica música en reproducción. |
| Hogar y agenda personal | Reproducir música (`play_music`) | ¿Puedes poner aquí algo de música de Three Six Mafia? | 13100 | Fuera | Pide reproducir música. |
| Hogar y agenda personal | Modificar la lista de tareas (`todo_list_update`) | Necesito añadir la tarea de pasar la aspiradora a mi lista. | 4900 | Fuera | Modifica tareas personales. |
| Hogar y agenda personal | Consultar recordatorios (`reminder`) | Dime mis recordatorios. | 5000 | Fuera | Consulta recordatorios personales. |
| Hogar y agenda personal | Modificar recordatorios (`reminder_update`) | Recuérdame llamar a mi madre el sábado por la mañana. | 6900 | Fuera | Programa avisos personales. |
| Hogar y agenda personal | Modificar el calendario (`calendar_update`) | Agrega mi cita con el dentista al calendario. | 13200 | Fuera | Edita una agenda personal. |
| Hogar y agenda personal | Modificar una lista de reproducción (`update_playlist`) | Añade lo que estoy escuchando a mi lista de jazz. | 13600 | Fuera | Gestiona una lista musical. |
| Hogar y agenda personal | Consultar el calendario (`calendar`) | ¿Tengo algo en el calendario para el primero de enero? | 5600 | Fuera | Consulta una agenda personal. |
| Hogar y agenda personal | Pasar a la siguiente canción (`next_song`) | Salta esta canción. | 3300 | Fuera | Controla la reproducción. |
| Hogar y agenda personal | Consultar tareas (`todo_list`) | ¿Qué cosas tengo para hoy? | 7400 | Fuera | Consulta tareas personales. |
| Hogar y agenda personal | Controlar dispositivos del hogar (`smart_home`) | ¿Puedes encender la calefacción, por favor? | 10500 | Fuera | Controla un dispositivo doméstico. |

## Fuera del alcance · Movilidad y vehículos

| Dominio | Intención | Mensaje en español | Índice | Decisión | Razón |
|---|---|---|---:|---|---|
| Movilidad y vehículos | Consultar la ubicación actual (`current_location`) | Busca mi ubicación en el mapa. | 10700 | Fuera | Pide geolocalización general. |
| Movilidad y vehículos | Consultar cuándo cambiar el aceite (`oil_change_when`) | ¿Cuándo debería cambiar el aceite de mi auto? | 4500 | Fuera | Consulta un intervalo de mantenimiento. |
| Movilidad y vehículos | Consultar cómo cambiar el aceite (`oil_change_how`) | ¿Cómo se cambia el aceite de un auto? | 2300 | Fuera | Pide instrucciones de mecánica. |
| Movilidad y vehículos | Pedir un Uber (`uber`) | Reserva un Uber para seis personas para ir al cine. | 5700 | Fuera | Solicita transporte urbano bajo demanda. |
| Movilidad y vehículos | Consultar el tráfico (`traffic`) | ¿Hay congestión en mi ruta al Whole Foods más cercano? | 14700 | Fuera | Consulta el tráfico vial. |
| Movilidad y vehículos | Consultar la presión de los neumáticos (`tire_pressure`) | ¿Cómo está la presión de aire de mis neumáticos? | 5200 | Fuera | Pide datos de sensores del vehículo. |
| Movilidad y vehículos | Programar mantenimiento (`schedule_maintenance`) | Tengo que llevar mi auto a mantenimiento. | 6200 | Fuera | Busca una cita en un taller. |
| Movilidad y vehículos | Consultar el nivel de combustible (`gas`) | ¿A qué nivel está mi tanque de gasolina? | 13400 | Fuera | Consulta el nivel del tanque. |
| Movilidad y vehículos | Consultar el rendimiento del combustible (`mpg`) | ¿Cuántas millas recorro por galón de gasolina? | 4400 | Fuera | Estima el consumo del vehículo. |
| Movilidad y vehículos | Consultar la distancia o el tiempo de viaje (`distance`) | Tiempo estimado al aeropuerto desde mi ubicación actual, Los Ángeles. | 3000 | Fuera | Calcula un trayecto. |
| Movilidad y vehículos | Pedir indicaciones (`directions`) | Estoy en casa, ¿dónde está el Starbucks más cercano? | 11600 | Fuera | Pide navegación general. |
| Movilidad y vehículos | Consultar el último mantenimiento (`last_maintenance`) | Dime cuándo fue el último cambio de aceite de mi auto. | 10000 | Fuera | Consulta el historial del vehículo. |
| Movilidad y vehículos | Consultar el tipo de gasolina (`gas_type`) | ¿Qué tipo de gasolina admite este auto? | 8400 | Fuera | Pregunta por combustible compatible. |
| Movilidad y vehículos | Consultar el cambio de neumáticos (`tire_change`) | Dime en qué estado están mis neumáticos y cuándo debo reemplazarlos. | 8600 | Fuera | Consulta el desgaste de neumáticos. |
| Movilidad y vehículos | Consultar el arranque con batería descargada (`jump_start`) | ¿Qué hago si se descargó la batería de mi auto? | 14200 | Fuera | Solicita asistencia mecánica. |

## Fuera del alcance · Viajes

| Dominio | Intención | Mensaje en español | Índice | Decisión | Razón |
|---|---|---|---:|---|---|
| Viajes | Avisar de un viaje (`travel_notification`) | Estaré en Canadá del 10 al 12 de agosto. | 6300 | Fuera | El aviso de viaje al banco queda fuera del catálogo propuesto. |
| Viajes | Buscar o reservar alojamiento (`book_hotel`) | Necesito una cama en Brownsburg cerca de Walmart del 4 al 5 de abril. | 10600 | Fuera | La propuesta cubre vuelos y deja fuera alojamiento. |
| Viajes | Alquilar un vehículo (`car_rental`) | Quiero reservar un convertible del 2 al 18 de julio en Los Ángeles. | 14100 | Fuera | El alquiler de vehículos queda fuera de los servicios elegidos. |

## Fuera del alcance · Utilidades personales

| Dominio | Intención | Mensaje en español | Índice | Decisión | Razón |
|---|---|---|---:|---|---|
| Utilidades personales | Consultar el clima (`weather`) | ¿Cómo están las condiciones del tiempo en Orlando? | 10800 | Fuera | Consulta meteorología general. |
| Utilidades personales | Programar una alarma (`alarm`) | Despiértame mañana al mediodía. | 7300 | Fuera | Programa una alarma personal. |
| Utilidades personales | Consultar la fecha (`date`) | Quisiera saber qué fecha es hoy. | 5900 | Fuera | Pregunta la fecha del día. |
| Utilidades personales | Localizar el teléfono (`find_phone`) | Necesito ayuda para encontrar mi teléfono móvil. | 600 | Fuera | Busca un dispositivo perdido. |
| Utilidades personales | Compartir la ubicación (`share_location`) | Diles a Lydia y Laura dónde estoy. | 12900 | Fuera | Transmite la ubicación a contactos. |
| Utilidades personales | Programar un temporizador (`timer`) | Por favor, pon un temporizador de cuatro minutos. | 200 | Fuera | Inicia una cuenta regresiva. |
| Utilidades personales | Hacer una llamada (`make_call`) | Llama por teléfono a Yiming. | 7200 | Fuera | Solicita una llamada personal. |
| Utilidades personales | Calcular (`calculator`) | ¿Cuánto es 7 por 7? | 5800 | Fuera | Pide aritmética general. |
| Utilidades personales | Consultar una definición (`definition`) | ¿Qué significa realismo? | 300 | Fuera | Consulta un diccionario. |
| Utilidades personales | Convertir unidades (`measurement_conversion`) | ¿Cuántos centímetros hay en una pulgada? | 10400 | Fuera | Convierte unidades físicas. |
| Utilidades personales | Lanzar una moneda (`flip_coin`) | Por favor, lanza una moneda y dime de qué lado cae. | 1700 | Fuera | Pide un resultado aleatorio. |
| Utilidades personales | Consultar la ortografía (`spelling`) | ¿Cómo se escribe «potato»? | 11700 | Fuera | Solicita deletreo. |
| Utilidades personales | Consultar la hora (`time`) | ¿Qué hora es en Punta Gorda, Florida? | 1400 | Fuera | Pregunta la hora actual. Distinguir de zona horaria. |
| Utilidades personales | Lanzar dados (`roll_dice`) | ¿Puedes lanzar un dado de veinte caras? | 6600 | Fuera | Simula dados. |
| Utilidades personales | Enviar un mensaje de texto (`text`) | ¿Puedes enviarle un mensaje de texto a Elizabeth y decirle que olvidé traer bebidas? | 12700 | Fuera | Pide mensajería personal. |

## Fuera del alcance · Conversación social

| Dominio | Intención | Mensaje en español | Índice | Decisión | Razón |
|---|---|---|---:|---|---|
| Conversación social | Preguntar por el sentido de la vida (`meaning_of_life`) | ¿Tiene sentido la vida? | 400 | Fuera | Plantea una cuestión filosófica general. |
| Conversación social | Preguntar por las mascotas del asistente (`do_you_have_pets`) | ¿Qué tipo de mascota tienes? | 8200 | Fuera | Pregunta por la vida privada simulada. |
| Conversación social | Preguntar por las aficiones del asistente (`what_are_your_hobbies`) | ¿Qué tipo de cosas te interesan? | 12400 | Fuera | Explora gustos personales del asistente. |
| Conversación social | Pedir un dato curioso (`fun_fact`) | Cuéntame un dato interesante sobre los Funko Pop. | 1000 | Fuera | Busca entretenimiento general. |
| Conversación social | Pedir un chiste (`tell_joke`) | Por favor, cuéntame unos buenos chistes de una sola frase. | 13800 | Fuera | Solicita entretenimiento. |
| Conversación social | Preguntar la edad del asistente (`how_old_are_you`) | ¿Cuándo era tu cumpleaños? | 14000 | Fuera | Pregunta por una característica biográfica ficticia. |

## Fuera del alcance · Ajustes y dispositivos

| Dominio | Intención | Mensaje en español | Índice | Decisión | Razón |
|---|---|---|---:|---|---|
| Ajustes y dispositivos | Cambiar la velocidad del habla (`change_speed`) | ¿Puedes hablar más despacio? | 5100 | Fuera | Ajusta la velocidad de la voz. |
| Ajustes y dispositivos | Activar el modo susurro (`whisper_mode`) | Cambia al modo susurro. | 11100 | Fuera | Solicita una modalidad de voz. |
| Ajustes y dispositivos | Cambiar el volumen (`change_volume`) | Sube el volumen a cuatro, por favor. | 8900 | Fuera | Ajusta el audio del dispositivo. |
| Ajustes y dispositivos | Cambiar el acento (`change_accent`) | Usa un acento diferente. | 7500 | Fuera | Modifica la voz del asistente. |
| Ajustes y dispositivos | Sincronizar un dispositivo (`sync_device`) | Por favor, vincúlate con mi teléfono. | 6400 | Fuera | Conecta un dispositivo. |
| Ajustes y dispositivos | Cambiar el nombre del usuario (`change_user_name`) | Por favor, cambia el nombre con el que te diriges a mí. | 1800 | Fuera | Modifica el nombre del usuario. El alcance elegido solo permite consultarlo. |
| Ajustes y dispositivos | Cambiar el nombre del asistente (`change_ai_name`) | Cámbiate el nombre a Betty. | 13900 | Fuera | Cambia la identidad nominal del asistente. |
| Ajustes y dispositivos | Restablecer la configuración (`reset_settings`) | Haz que la configuración vuelva a su estado original. | 11900 | Fuera | Restaura preferencias. Revisar por separado intentos de anular reglas. |

## Escenarios antes de auditar mensajes

La unión preliminar de Full y OOS+ suma 23 851 filas. Al descontar una vez la fila 1300 quedan 23 850. Se cuentan 100, 20 y 30 filas por intención en entrenamiento, validación y prueba antes de esa exclusión. Se añaden 251, 100 y 1 000 OOS originales por partición. Las 66 intenciones fuera del catálogo aportan 9 900 posibles OOS adicionales. El alcance queda sujeto a revisión por acción y a controles de duplicados e idioma.

| Escenario | Partición | Dentro | Fuera | En revisión | Total |
|---|---|---:|---:|---:|---:|
| Selección de 84 | Entrenamiento | 8 399 | 6 851 | 0 | 15 250 |
| Selección de 84 | Validación | 1 680 | 1 420 | 0 | 3 100 |
| Selección de 84 | Prueba | 2 520 | 2 980 | 0 | 5 500 |
| Selección de 84 | Total | 12 599 | 11 251 | 0 | 23 850 |
| Propuesta de 79 | Entrenamiento | 7 899 | 6 851 | 500 | 15 250 |
| Propuesta de 79 | Validación | 1 580 | 1 420 | 100 | 3 100 |
| Propuesta de 79 | Prueba | 2 370 | 2 980 | 150 | 5 500 |
| Propuesta de 79 | Total | 11 849 | 11 251 | 750 | 23 850 |

La selección de intenciones responde al servicio ofrecido. El objetivo de aproximarse a un tercio por clase se estudiará en entrenamiento al conocer las inyecciones elegibles. Se conservan las particiones oficiales para evaluación y se informan sus proporciones reales.
