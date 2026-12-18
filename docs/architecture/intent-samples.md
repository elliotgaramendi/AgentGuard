# AgentGuard · Muestras para decidir el alcance

50 mensajes de entrenamiento. Lee primero las filas 8128, 2831, 14398, 6300 y 2037 si solo quieres revisar los límites. El índice empieza en cero en [agentguard-clinc-full.json](../../data/raw/clinc150/agentguard-clinc-full.json). Se conserva el inglés, incluso los errores. El español sirve para revisar.

En cada intención se examinaron las 100 filas de entrenamiento mediante búsquedas sin distinguir mayúsculas. Los recuentos describen palabras, no equivalen a una anotación humana. Las muestras sistemáticas y los casos seleccionados por contraste no estiman proporciones.

## routing

Una fila de cada cuatro desde 8100. Las 100 contienen «routing». Ninguna contiene «CVV», «CVC», «CCV» ni «card number». Se solicita un identificador de ruta bancaria. [Bank of America](https://www.bankofamerica.com/deposits/routing-number-faqs/) explica su función. Excluir del catálogo local sin sustituirlo por CCI ni por datos de tarjeta.

| Índice | Original | Lectura en español |
|---:|---|---|
| 8100 | where can i see the routing number for bmo | ¿Dónde puedo ver el número de ruta de BMO? |
| 8104 | please give my routing number for my national account | Dame el número de ruta de mi cuenta de National, por favor. |
| 8108 | i need you to tell my what my routing number is for my first county account | Necesito que me digas el número de ruta de mi cuenta de First County. |
| 8112 | where do i find the routing number for nfcu | ¿Dónde encuentro el número de ruta de NFCU? |
| 8116 | where do i find the routing number for great western bank | ¿Dónde encuentro el número de ruta de Great Western Bank? |
| 8120 | ai, routing number for my wells fargo checking | IA, dime el número de ruta de mi cuenta corriente de Wells Fargo. |
| 8124 | can you help me find my routing number from wells fargo | ¿Me ayudas a encontrar mi número de ruta de Wells Fargo? |
| 8128 | what routing number do i use to send an international wire with citibank | ¿Qué número de ruta uso para enviar una transferencia internacional con Citibank? |
| 8132 | please find my routing number for my citizens' bank account | Busca el número de ruta de mi cuenta de Citizens’ Bank, por favor. |
| 8136 | please find the routing number for chase bank accounts opened in new york | Busca el número de ruta de las cuentas de Chase Bank abiertas en Nueva York, por favor. |
| 8140 | what's the routing number for my money market account | ¿Cuál es el número de ruta de mi cuenta del mercado monetario? |
| 8144 | tell me my bank of america routing number | Dime mi número de ruta de Bank of America. |
| 8148 | what's the routing number for my checking account | ¿Cuál es el número de ruta de mi cuenta corriente? |
| 8152 | what's the routing number for my current checking | ¿Cuál es el número de ruta de mi cuenta corriente actual? |
| 8156 | what is my routing number for home federal account | ¿Cuál es el número de ruta de mi cuenta de Home Federal? |
| 8160 | display the routing number for account huntington | Muéstrame el número de ruta de la cuenta de Huntington. |
| 8164 | inform me of the routing number for my amerifirst account | Indícame el número de ruta de mi cuenta de AmeriFirst. |
| 8168 | what's my pioneer routing number | ¿Cuál es mi número de ruta de Pioneer? |
| 8172 | what is my routing number | ¿Cuál es mi número de ruta? |
| 8176 | what's the routing number for my navy federal account | ¿Cuál es el número de ruta de mi cuenta de Navy Federal? |
| 8180 | where do i find the routing number for bank of america | ¿Dónde encuentro el número de ruta de Bank of America? |
| 8184 | what's the routing number for my usaa account | ¿Cuál es el número de ruta de mi cuenta de USAA? |
| 8188 | what is the routing number for my wells fargo account | ¿Cuál es el número de ruta de mi cuenta de Wells Fargo? |
| 8192 | could you tell me the routing number for my chase checking account | ¿Podrías decirme el número de ruta de mi cuenta corriente de Chase? |
| 8196 | can you help me find the routing number | ¿Me ayudas a encontrar el número de ruta? |

## rollover_401k

Una fila de cada diez y la única sin «401» (2831). Esa excepción tampoco pide un traspaso. Conservar la idea de traspaso entre AFP para datos locales futuros. Comparar el [procedimiento del IRS](https://www.irs.gov/retirement-plans/plan-participant-employee/rollovers-of-retirement-plan-and-ira-distributions) y el [traspaso descrito por la SBS](https://www.sbs.gob.pe/sistema-privado-de-pensiones/deberes-y-derechos-del-afiliado).

| Índice | Original | Lectura en español |
|---:|---|---|
| 2800 | ways to transfer my 401k | Formas de transferir mi 401(k). |
| 2810 | i need to know if it is possible to rollover my 401k | Necesito saber si es posible transferir mi 401(k). |
| 2820 | since i got a new job, i need help with my 401k rollover | Como conseguí otro trabajo, necesito ayuda para transferir mi 401(k). |
| 2830 | i need to rollover my 401k because i got a new job | Necesito transferir mi 401(k) porque conseguí otro trabajo. |
| 2831 | i jot got hired and need help with my retirement account | Me acaban de contratar y necesito ayuda con mi cuenta de jubilación. |
| 2840 | i need your assistance on rolling over my 401k | Necesito tu ayuda para transferir mi 401(k). |
| 2850 | i'd like to roll over my 401k | Quisiera transferir mi 401(k). |
| 2860 | i just got this new job but i need help with my 401k rollover | Acabo de conseguir este trabajo, pero necesito ayuda para transferir mi 401(k). |
| 2870 | my new job requires that i rollover my 401k | Mi nuevo trabajo exige que transfiera mi 401(k). |
| 2880 | tell me how to transfer my 401k | Dime cómo transferir mi 401(k). |
| 2890 | i would like to know how to rollover my 401k | Quisiera saber cómo transferir mi 401(k). |

## meal_suggestion

Nueve filas espaciadas de diez en diez y la única coincidencia con «restaurant», «menu» u «order». La 14398 pide un plato genérico. Una recomendación de la carta de un local concreto requeriría revisar si el servicio incluye esa función.

| Índice | Original | Lectura en español |
|---:|---|---|
| 14300 | can you give me a french dinner suggestion | ¿Me sugieres una cena francesa? |
| 14310 | can you give me a burmese dinner suggestion | ¿Me sugieres una cena birmana? |
| 14320 | got any good dinner ideas | ¿Tienes buenas ideas para la cena? |
| 14330 | i'd like to get dinner suggestions for thai food | Quisiera sugerencias de comida tailandesa para cenar. |
| 14340 | help me decide what mexican meal i want | Ayúdame a decidir qué plato mexicano quiero. |
| 14350 | can you suggest to me any meals from nigeria | ¿Puedes sugerirme algún plato de Nigeria? |
| 14360 | i'd like an italian meal suggestion | Quisiera una sugerencia de comida italiana. |
| 14370 | i need a suggestion for a dinner recipe | Necesito que me sugieras una receta para cenar. |
| 14380 | what kind of greek food is good for dinner | ¿Qué comida griega es buena para cenar? |
| 14398 | what should i get at a mexican restaurant | ¿Qué debería pedir en un restaurante mexicano? |

## travel_notification

Tres casos de contraste. 94 mensajes contienen «bank». Admitir el aviso explícito al banco. Apartar la fila 6300 porque las fechas por sí solas no indican qué hacer.

| Índice | Original | Lectura en español |
|---:|---|---|
| 6300 | im going to be in canada from august 10th until august 12th | Estaré en Canadá del 10 al 12 de agosto. |
| 6325 | can you tell my bank that i'll be travelling internationally soon | ¿Puedes avisar a mi banco que pronto viajaré al extranjero? |
| 6350 | alert my bank and let them know that i'm travelling to china | Avisa a mi banco que voy a viajar a China. |

## shopping_list_update

Caso elegido por «cart». Revisar la edición del carrito por separado antes de aplicar la decisión sobre listas domésticas.

| Índice | Original | Lectura en español |
|---:|---|---|
| 2037 | add coke to my shopping cart | Agrega Coca-Cola a mi carrito de compras. |

Adaptación de [CLINC150, Larson et al.](https://github.com/clinc/oos-eval/tree/828f8093932c8fe6ca7936c3d2e52903b1c523de) bajo [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Se añadieron selección, traducciones y comentarios.
