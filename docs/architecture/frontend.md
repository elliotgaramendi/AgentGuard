# Arquitectura Frontend

> Define cómo organizar el código por funcionalidad, separar las reglas de negocio de los detalles técnicos y establecer cómo colaboran las capas de una aplicación frontend. Cada capa corresponde a una responsabilidad concreta y se incorpora cuando esa responsabilidad existe.

## 1. Principios

| Principio                          | Aplicación                                                                                                                                                           |
| ---------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Organización por funcionalidad** | Agrupa en cada feature la interfaz, las operaciones y las reglas que colaboran para una capacidad del producto.                                                      |
| **Independencia del dominio**      | Mantén las reglas del dominio y los casos de uso independientes de frameworks, transporte, interfaz y almacenamiento.                                                |
| **Dependencias hacia adentro**     | Cuando uses capas, haz que las externas dependan de las políticas internas. Define junto a ellas las interfaces que necesitan (puertos) e impleméntalas en el borde. |
| **Validación en los límites**      | Trata los datos externos como no confiables; valídalos al recibirlos y adáptalos al modelo interno cuando sus formas o significados difieran.                        |
| **Capas según responsabilidad**    | Separa una responsabilidad cuando tenga límites y comportamiento propios; evita capas vacías y abstracciones sin uso.                                                |

## 2. Estructura

```text
app/                         # Entradas de ruta, layouts y estilos globales de Next.js
public/                      # Recursos servidos directamente por URL
src/
├── features/                # Capacidades de negocio, una carpeta por capacidad
└── shared/                  # Código técnico transversal
    ├── ui/                  # Primitivos y composiciones visuales reutilizables
    │   ├── primitives/      # Componentes base, incluidos los de shadcn/ui
    │   ├── elements/        # Composiciones pequeñas compartidas
    │   ├── blocks/          # Componentes autónomos compartidos
    │   ├── sections/        # Composición compartida de bloques
    │   └── layouts/         # Estructuras visuales compartidas
    ├── hooks/               # Hooks genéricos
    ├── lib/                 # Utilidades puras
    ├── config/              # Configuración y variables de entorno
    ├── api/                 # Cliente HTTP base, interceptores y errores
    ├── store/               # Estado global y providers de aplicación
    ├── styles/              # Estilos globales, tokens y tema
    ├── assets/              # Recursos importados compartidos
    └── types/               # Declaraciones globales y module augmentation
```

Los recursos importados de una sola capacidad se guardan en ella; los recursos con URL pública directa van en `public/`.
Las integraciones y contratos propios de una feature permanecen en su
`infrastructure/`; reserva `shared/api/` para transporte reutilizado entre
features.

### Solicitudes HTTP de referencia

Documenta en `requests.http` los endpoints que consume el frontend.

### Configuración de APIs y variables de entorno

Centraliza el acceso y la validación del formato de las variables de entorno en
`src/shared/config/env.ts` o su equivalente; es el único módulo que lee
`process.env`. Cada feature deriva de ese objeto validado su propia
configuración y aplica las reglas que le corresponden. `shared/` no importa
código de las features. Usa `NEXT_PUBLIC_*` solo para
valores no sensibles que necesite el navegador: Next.js los incorpora al
bundle durante `next build`, por lo que su valor queda fijado al compilar.
Mantén las credenciales en el servidor, excluye los archivos `.env` con valores
reales del control de versiones y conserva `.env.example` con placeholders
descriptivos.

### Componentes y renderizado de Next.js

| Componente de Next.js | Responsabilidad                                                                                                     |
| --------------------- | ------------------------------------------------------------------------------------------------------------------- |
| `app/**/page.tsx`     | Declara una ruta, adapta sus parámetros y compone la vista de la feature.                                           |
| `app/**/layout.tsx`   | Compone UI y providers compartidos por una ruta y sus segmentos descendientes.                                      |
| Server Components     | Son el valor predeterminado en páginas y layouts; sirven para composición y trabajo que debe quedar en el servidor. |
| Client Components     | Encapsulan estado, eventos y APIs del navegador; limita `"use client"` al subárbol que necesita interactividad.     |

### Tecnologías

Las tecnologías de la tabla son opciones, no requisitos. Para HTTP, empieza
con `fetch` y añade una biblioteca solo cuando una necesidad concreta lo
justifique. Declara las dependencias directas con **versiones exactas** en
`package.json` y conserva el lockfile.

| Tecnología                | Categoría       | Responsabilidad                                          |
| ------------------------- | --------------- | -------------------------------------------------------- |
| **Next.js**               | `Framework`     | Rutas y renderizado de la aplicación.                    |
| **React**                 | `Biblioteca UI` | Composición de interfaces.                               |
| **Tailwind CSS**          | `Interfaz`      | Estilos utilitarios y tokens semánticos.                 |
| **shadcn/ui**             | `Interfaz`      | Componentes de interfaz.                                 |
| **Lucide React**          | `Interfaz`      | Iconografía.                                             |
| **next-themes**           | `Interfaz`      | Gestión de tema claro, oscuro y preferencia del sistema. |
| **TanStack Table**        | `Interfaz`      | Estado y comportamiento de tablas de datos.              |
| **Sonner**                | `Interfaz`      | Notificaciones transitorias.                             |
| **fetch**                 | `HTTP`          | API nativa de la plataforma para transporte HTTP.        |
| **Axios**                 | `HTTP`          | Biblioteca cliente con configuración e interceptores.    |
| **TanStack Query**        | `Datos`         | Lecturas, mutaciones y caché del servidor.               |
| **Zustand**               | `Estado`        | Estado compartido de interfaz.                           |
| **Zod**                   | `Validación`    | Validación en runtime y tipos inferidos.                 |
| **React Hook Form**       | `Formulario`    | Estado y validación de formularios con Zod.              |
| **React Markdown**        | `Contenido`     | Renderizado de contenido Markdown.                       |
| **remark-gfm**            | `Contenido`     | Soporte de GitHub Flavored Markdown, incluidas tablas.   |
| **DOMPurify**             | `Seguridad`     | Sanitización de HTML no confiable.                       |
| **date-fns**              | `Fecha`         | Operaciones y formato de fechas.                         |
| **Vitest**                | `Testing`       | Pruebas unitarias y de integración.                      |
| **React Testing Library** | `Testing`       | Pruebas de componentes React.                            |
| **Playwright**            | `Testing`       | Pruebas de recorridos E2E.                               |
| **ESLint**                | `Testing`       | Detección de errores y consistencia del código.          |

## 3. Clean Architecture ligera

Una feature representa una capacidad con límites propios. Mantén sus reglas, casos de uso, integraciones y presentación dentro de su carpeta; la estructura siguiente es la referencia para una feature individual.

### Capas y dependencias

```mermaid
flowchart LR
    Framework["Next.js · React"] --> UI["ui"]
    UI --> Application["application"]
    Application --> Domain["domain"]
    Infrastructure["infrastructure"] -. "implementa los puertos declarados por" .-> Application
```

El gráfico representa dependencias de código, no el orden de una solicitud: `ui` invoca casos de uso, `application` depende de las reglas de `domain` y `infrastructure` implementa los puertos de `application`. Las reglas internas no importan Next.js, React ni el transporte HTTP.

Si una operación solo conecta la interfaz con una biblioteca, sin coordinación ni reglas propias de aplicación, la UI puede llamar directamente al adaptador de infraestructura. No se crea un caso de uso o puerto que únicamente reenvíe la llamada; se extraen cuando existan reglas o una frontera que lo justifique.

Las Server Actions de Next.js son adaptadores de entrada de la interfaz y viven en `ui/actions/`; no son casos de uso agnósticos. Se pueden invocar directamente mediante solicitudes: valida la entrada y comprueba la identidad y autorización que requiera cada operación en el servidor. Por ejemplo, iniciar sesión debe admitir usuarios aún no autenticados.

### Estructura de una feature

```text
src/features/<feature>/
├── domain/                       # Modelos y reglas del negocio, cuando existan
├── application/
│   ├── use-cases/                # Operaciones de aplicación
│   └── ports/                    # Contratos que necesita la aplicación
├── infrastructure/
│   ├── clients/                  # Transporte HTTP y configuración del servicio
│   ├── api/                      # Adaptadores que traducen operaciones a endpoints
│   ├── schemas/                  # Validación de respuestas externas
│   └── mappers/                  # Conversión de DTOs a modelos internos
├── ui/
│   ├── actions/                  # Server Actions que adaptan solicitudes de UI
│   ├── elements/                 # Elementos visuales propios de la feature
│   ├── blocks/                   # Componentes autónomos que componen elementos
│   ├── sections/                 # Regiones de pantalla y sus estados
│   ├── views/                    # Pantallas conectadas a los datos de la feature
│   ├── types/                    # Modelos de vista y estados de UI
│   ├── hooks/                    # Coordinación React de la capacidad
│   ├── queries/                  # Consultas y mutaciones de datos remotos
│   ├── providers/                # Contexto y dependencias de UI
│   └── store/                    # Estado de interfaz compartido, si se necesita
├── config/                       # Configuración propia de la feature
└── assets/                       # Recursos propios de la feature
```

### Cuando una macro-feature agrupa varias features

Si una capacidad amplia contiene features con límites propios, cada una conserva la estructura anterior. La carpeta padre solo las agrupa; no introduce una capa nueva.

```text
src/features/<macro-feature>/
├── <feature-a>/                  # Feature completa con su propia arquitectura
├── <feature-b>/                  # Otra feature completa e independiente
└── shared/                       # Solo código realmente compartido entre ambas
```

Evita que una feature hermana importe archivos internos de otra. Comparte lo común desde `shared/` bajo la macro-feature; si también lo usan features no relacionadas, ubícalo en `src/shared/`.

### Contratos e integraciones

Usa OpenAPI versionado y verificado como fuente del contrato externo cuando
esté disponible. Valida la forma de la respuesta en `infrastructure/schemas/`;
sin OpenAPI, usa el schema Zod como fuente del contrato y deriva de él el tipo
TypeScript. El mapper convierte el DTO externo al modelo interno antes de que
la respuesta llegue a `application`. Mantén las reglas de negocio en
`domain/` o `application/` y los tipos de entrada y salida junto al caso de uso
o puerto que los define.

`clients/` resuelve el transporte HTTP y su configuración; `api/` traduce cada
operación a endpoints e implementa los puertos de aplicación. Usa `fetch` por
defecto; añade Axios solo si su configuración o interceptores comunes lo
justifican. Así, la aplicación depende de contratos propios y no del formato
del proveedor.

### Casos de uso y estado

Un caso de uso es una operación de aplicación, cercana a un *application
service*: valida entradas de negocio, coordina la operación mediante puertos y
devuelve un resultado. Se parece a un thunk en su rol de orquestación, pero no
gestiona estado de UI ni depende de Redux. TanStack Query administra caché y
revalidación de datos remotos desde la UI; Zustand, si se necesita, guarda
estado de interfaz compartido. Ninguno reemplaza los casos de uso.

Para formularios complejos, React Hook Form puede gestionar los campos y Zod
validar sus datos. Mantén las reglas de negocio en los casos de uso y muestra
los errores junto al campo o acción correspondiente.

### Otras decisiones de interfaz

- Distingue fechas de calendario de instantes: no conviertas unas en otros;
  para instantes, conserva su zona o desplazamiento. Usa date-fns para el
  formato que requiera el producto.
- Usa TanStack Table cuando la interfaz necesite tablas con estado o
  interacciones. Ejecuta filtros, ordenamiento y paginación en la capa que
  administra los datos.
- Usa Sonner para notificaciones transitorias cuando la operación necesite
  comunicar un resultado fuera del contexto inmediato.

### Recorrido de una solicitud

```mermaid
flowchart LR
    UI["Vista o query de la feature"] --> Query["Hook de query"]
    Query --> UseCase["Caso de uso"]
    UseCase --> Port["Puerto de application"]
    Port --> Adapter["Adaptador de API"]
    Adapter --> Client["Cliente HTTP"]
    Client --> Service["Servicio externo"]
    Service -. "respuesta JSON" .-> Adapter
    Adapter --> Schema["Schema"]
    Schema --> Mapper["Mapper"]
    Mapper -. "modelo interno" .-> UseCase
    UseCase -. "resultado" .-> Query
    Query -. "estado de UI" .-> UI
```

La solicitud sigue el puerto definido por la aplicación hasta su adaptador; la respuesta se valida y se convierte antes de regresar como modelo interno. En Next.js, una página de servidor puede invocar un caso de uso. Si el navegador necesita un servicio con credenciales privadas, usa un Route Handler como BFF y conserva las credenciales en el servidor. Cada Route Handler es un endpoint público: valida la entrada y verifica la identidad y autorización requeridas por la operación. El acceso directo desde el navegador aplica solo a servicios diseñados para ser públicos.

## 4. Capas visuales

Organiza los componentes por alcance y responsabilidad: los primitives son genéricos, la composición de producto pertenece a su feature y se comparte cuando más de una feature la necesita. El árbol muestra capas posibles, no carpetas obligatorias.

```text
shared/ui/
├── primitives/      # Componentes base de shadcn/ui
├── elements/        # Composiciones pequeñas realmente compartidas
├── blocks/          # Composiciones de aplicación compartidas
└── layouts/         # Estructura reutilizable entre features

src/features/<feature>/ui/
├── elements/        # Composiciones pequeñas propias de la feature
├── blocks/          # Componentes autónomos propios de la feature
├── sections/        # Regiones que componen bloques y sus estados
└── views/           # Pantallas de entrada de la feature
```

### Composición en Next.js

```text
app/**/page.tsx → view → sections → blocks/elements → shared/ui/primitives
```

El punto de entrada monta la vista de la feature. La vista puede componer secciones y estas bloques o elementos cuando cada nivel aporta una responsabilidad distinta; una pantalla sencilla puede omitir niveles.

### shadcn/ui y componentes propios

Usa la CLI de shadcn y el alias `ui` configurado en `components.json` para añadir primitives a la carpeta compartida de UI. El alias define dónde se generan los componentes y cómo se escriben sus importaciones. Compónlos en la feature que los usa y mueve una composición a UI compartida solo cuando varias features realmente la necesiten.

### Apariencia global

Define los tokens semánticos en una hoja global y haz que los componentes consuman esos roles en lugar de valores de color fijos. Si la interfaz ofrece temas, resuelve la preferencia del usuario y del sistema en una capa de tema compartida, sin acoplar los componentes a una biblioteca concreta.

Nombra cada composición por su propósito. Si comparte nombre con el primitive que envuelve, alias el primitive para distinguir la base de la composición. shadcn distribuye el código fuente de sus componentes; prefiere variantes, props y composición en el punto de uso, y modifica el código fuente solo cuando el cambio corresponde al componente base.

| Capa              | Responsabilidad                                                                                                 |
| ----------------- | --------------------------------------------------------------------------------------------------------------- |
| **`primitives/`** | Componentes base genéricos de shadcn/ui, sin identidad de producto ni reglas de negocio.                        |
| **`elements/`**   | Composiciones pequeñas sobre primitives; las que son propias del producto pertenecen a su feature.              |
| **`blocks/`**     | Componentes autónomos que reciben datos y emiten callbacks; compártelos solo si más de un feature los usa.      |
| **`sections/`**   | Componen bloques y resuelven carga, error, vacío y variantes; compártelas solo cuando sirvan a varios features. |
| **`views/`**      | Conectan hooks y queries; hay una vista de entrada por ruta.                                                    |
| **`layouts/`**    | Estructura visual reutilizable, sin contenido propio de una capacidad.                                          |

En Next.js, `page.tsx` y `layout.tsx` son Server Components por defecto. Mantén la vista en el servidor si no necesita estado, eventos ni APIs del navegador; cuando sí los necesite, coloca `"use client"` en el límite interactivo más cercano. Las vistas componen secciones y estas bloques o elementos solo cuando cada nivel aporta una responsabilidad clara.

> **Separación de variantes:** si cambia la fuente o forma de los datos, resuélvelo en un adaptador; si solo cambia la presentación, resuélvelo en la composición visual correspondiente.

## 5. Testing

La estrategia prioriza pruebas rápidas sobre reglas e interfaces y reserva los recorridos completos para los flujos de mayor riesgo. La pirámide orienta la distribución, no impone cuotas: cada nivel comprueba un límite distinto y no es necesario repetir el mismo escenario en todos.

Incluye pruebas automatizadas enfocadas en cada cambio de código. Cubre los comportamientos modificados, los errores y los casos límite pertinentes; añade una prueba de regresión para cada defecto corregido. Prefiere verificar resultados y acciones observables antes que detalles internos de implementación.

```text
                         ┌──────────────────────┐
                         │ E2E · Playwright     │  Pocos flujos críticos
                    ┌────┴──────────────────────┴────┐
                    │ Integración · límites reales   │  Colaboraciones relevantes
               ┌────┴────────────────────────────────┴─────┐
               │ Unitarias + UI · Vitest + Testing Library │  Feedback rápido
               └───────────────────────────────────────────┘
```

| Nivel             | Qué responde                                                               | Alcance habitual                                                                                              | Base                                     |
| ----------------- | -------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | ---------------------------------------- |
| **Unitaria**      | ¿Una regla o transformación produce el resultado esperado?                 | Funciones, reglas de dominio y casos de uso aislados, incluidos errores y límites pertinentes.                | Vitest                                   |
| **Componente/UI** | ¿La interfaz presenta los estados y responde a las acciones esperadas?     | Renderizado, interacción y comunicación observables de un componente.                                         | Vitest + React Testing Library           |
| **Integración**   | ¿Colaboran correctamente las partes conectadas a través de un límite real? | Capas, adaptadores, validación de datos o componentes cuya colaboración sea relevante para el comportamiento. | Vitest; Testing Library si interviene UI |
| **E2E**           | ¿Se puede completar un recorrido crítico desde la interfaz?                | Flujo en navegador con rutas y dependencias simuladas o en un entorno de prueba autorizado, según el riesgo.  | Playwright                               |

### Ubicación y alcance

```text
src/features/<feature>/
├── application/
│   └── <use-case>.test.ts
├── infrastructure/
│   └── <adapter>.test.ts
└── ui/
    └── <component>.test.tsx

tests/
└── integration/

e2e/
├── mocked/<feature>/            # Recorridos con dependencias controladas
└── real/<feature>/              # Recorridos contra un entorno de prueba autorizado
```

Coloca las pruebas unitarias y de componentes junto al código que protegen; cuando una macro-feature agrupe varias features, conserva las pruebas específicas dentro de cada una. Agrupa en `tests/integration/` solo las pruebas que comprueban colaboraciones entre capas o límites que convenga mantener fuera de una feature. Mantén los E2E en `e2e/`, organizados por feature y modalidad: `mocked/` para dependencias controladas y `real/` para servicios en un entorno de prueba autorizado, nunca para producción.

## 6. Integridad de datos y tolerancia a fallos

Protege la integridad en los límites: valida la forma de los datos externos y las invariantes del producto antes de usarlos. El adaptador clasifica los fallos de transporte y contrato; el caso de uso determina el resultado de la operación y la UI comunica un estado seguro y comprensible. No ocultes fallos con valores inventados ni conviertas una respuesta parcial en éxito.

| Situación                            | Respuesta arquitectónica                                                                                                                                                                  |
| ------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Respuesta externa válida**         | Valida el contrato y las invariantes; adapta al modelo interno cuando difiera del contrato externo.                                                                                       |
| **Contrato inválido**                | Detén la operación y reporta un error de integración explícito; no uses datos parciales ni coerciones silenciosas como resultado exitoso.                                                 |
| **Fallo transitorio o timeout**      | Propaga un error reconocible. Reintenta con límites solo si el fallo es transitorio y la operación es segura para repetirse.                                                              |
| **Escritura con resultado incierto** | No asumas que el servicio no la procesó. Usa idempotencia si está disponible o consulta el estado antes de repetir; comunica la incertidumbre cuando no pueda resolverse automáticamente. |
| **Dato opcional ausente**            | Aplica un valor alternativo solo si el contrato y el significado del producto lo permiten.                                                                                                |
| **Consulta sin resultados**          | Presenta un estado vacío, distinto de carga, error y éxito con resultados.                                                                                                                |
| **Error no recuperable**             | Conserva contexto técnico útil para diagnóstico sin exponer credenciales, datos personales ni detalles internos a la interfaz.                                                            |

Mantén separados los estados de **carga, éxito, vacío y error**. Un fallback solo corresponde a información opcional y segura; nunca debe convertir una operación fallida en una respuesta con apariencia de éxito. La interfaz ofrece una acción de recuperación únicamente cuando exista una recuperación válida.

Trata como no confiable el contenido recibido, aunque su estructura sea válida. Renderiza texto y Markdown sin habilitar HTML incrustado por defecto; si un requisito exige aceptar HTML, sanitízalo con una lista permitida antes de insertarlo y no expongas mecanismos de inserción directa a contenido no confiable.

## 7. Convenciones de nombrado

Elige nombres por propósito y responsabilidad, y mantén el mismo criterio en todo el código. Usa sufijos cuando aclaren el rol de un módulo; no los añadas automáticamente si la carpeta o el contexto ya lo hacen evidente.

| Alcance                         | Convención                                                                                        | Ejemplos                                                                                                             |
| ------------------------------- | ------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| Carpetas y módulos              | `kebab-case`, con nombres basados en la capacidad o responsabilidad.                              | `account-settings/`, `search-results/`                                                                               |
| Componentes y tipos             | `PascalCase`; el archivo de un componente React usa el mismo nombre del componente.               | `ResultSection.tsx`, `SearchResult`                                                                                  |
| Funciones y hooks               | `camelCase`; los hooks comienzan con `use`.                                                       | `formatResult`, `useSearch`                                                                                          |
| Constantes de módulo            | `UPPER_SNAKE_CASE` para constantes realmente fijas del módulo.                                    | `MAX_PAGE_SIZE`                                                                                                      |
| Casos de uso y modelos internos | Nombra los casos de uso con verbo y objeto; usa el término del dominio para los modelos internos. | `search-customer.ts`, `SearchResult`                                                                                 |
| Contratos y módulos técnicos    | Identifica los DTO externos y añade sufijos de rol cuando aporten claridad.                       | `SearchResultDto`, `search.schema.ts`, `search.mapper.ts`, `search.api.ts`, `search.queries.ts`, `feature.config.ts` |
| Pruebas                         | Usa `.test` para unitarias, de UI e integración; `.spec` para recorridos E2E.                     | `ResultSection.test.tsx`, `search-flow.spec.ts`                                                                      |

Evita repetir en un componente o símbolo local el nombre de la feature que ya aporta su carpeta; añade un prefijo solo si resuelve una ambigüedad real. Incluye una variante en el nombre cuando distinga un contrato o comportamiento diferente, no solo por una diferencia incidental de implementación. Evita nombres vagos como `utils`, `helpers` o `data` para módulos cuando puedas nombrar la responsabilidad concreta.

Conserva los nombres que un framework o generador exige, como `page.tsx` y `layout.tsx` en Next.js. Mantén explícita la diferencia entre DTO externo y modelo interno: deriva el tipo del contrato externo y nombra el modelo interno con el lenguaje del dominio, sin añadir `Model` por rutina.

## 8. Evolución de la arquitectura

```text
Necesidad o cambio
      ↓
Identificar la capacidad y la responsabilidad afectadas
      ↓
Reutilizar un límite adecuado o crear el mínimo que falta
      ↓
Comprobar dependencias y casos de error
      ↓
Actualizar implementación, pruebas y documentación
      ↓
Registrar la decisión si cambia un límite o contrato
```

Evoluciona de forma incremental: añade una capa o abstracción solo cuando una responsabilidad no encaje en los límites existentes o deba cambiar y probarse por separado. Conserva las reglas y contratos dentro de la feature que los posee; comparte una capacidad cuando varias features dependen del mismo comportamiento estable, no solo porque sus implementaciones se parezcan. Registra el motivo y las consecuencias de los cambios que alteren límites, contratos o dirección de dependencias.