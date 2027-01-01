# Journal de trading del grupo — diseño

**Fecha:** 2026-11-26
**Estado:** aprobado en conversación; pendiente de revisión del spec escrito
**Ámbito:** aplicación web nueva, independiente de este repositorio
**Ubicación prevista del código:** `C:\Users\Asus\Documents\JOURNAL-GRUPO` (repositorio git propio)

## 1. Objetivo

Un journal de trading para tres personas que **no anotan igual**. Cada una arma su propia
plantilla de entrada, pero todas las entradas comparten cuatro campos fijos (fecha, resultado,
riesgo y RR) que permiten sacar métricas comparables. Lo privado es privado; compartir con el
grupo es un acto voluntario de cada autor.

**Criterio de éxito:** registrar una operación completa en menos de un minuto desde el PC,
con 2–5 capturas pegadas, sin que la plantilla de nadie limite a los demás; y poder consultar
después mis métricas, mi curva de resultados y la comparación con lo que el grupo haya
compartido.

## 2. Decisiones tomadas con el usuario

| Tema | Decisión |
|---|---|
| Dónde vive | App web nueva e independiente. No toca el sitio Quartz ni el vault. |
| Personas | 2–3, grupo cerrado de confianza. |
| Relación con el diario de Notion | Lo **reemplaza** (`docs/superpowers/specs/2026-11-21-diario-trading-notion-design.md`). Sin migración de datos. |
| Plantillas | **Una por persona**, editable siempre. No hay catálogo común de campos variables. |
| Campos fijos | `fecha`, `resultado`, `riesgo $` (obligatorio), `riesgo %` (opcional), `rr`. Toda entrada los lleva. |
| Granularidad | Una entrada por operación. Reentrada = entrada nueva. |
| Quién ve qué | Privado por defecto. Cada autor decide qué comparte. |
| Grupo | Pestaña abierta por enlace, **solo lectura**. Escribir exige perfil + PIN. |
| Identidad | Perfil + PIN de 4 dígitos, creado dentro de la app. Los perfiles **no se borran nunca**. |
| Creación de perfiles | Requiere código de invitación. |
| PIN | Guardado hasheado; bloqueo temporal tras 5 fallos. Reinicio por otro miembro del grupo. |
| Tipos de campo | Texto corto, párrafo, número, fecha, hora, selección, sí/no, escala 1–5, imagen, calculado. |
| Edición de entradas | Editar y borrar siempre; borrar una entrada compartida la quita también del grupo. |
| Infraestructura | Supabase (Postgres + Storage) y Vercel, capa gratuita. |
| Móvil | Instalable como app (PWA). Uso principal en PC, compatible con móvil. |

## 3. Arquitectura

```
Navegador (Next.js App Router, PWA)
   │  cookie de sesión HttpOnly, firmada
   ▼
Servidor (Next.js Route Handlers en Vercel)
   │  clave de servicio de Supabase — nunca llega al navegador
   ▼
Supabase: Postgres (datos) + Storage (imágenes, almacén privado)
```

Tres reglas que sostienen el diseño:

1. **El navegador nunca habla con Supabase directamente.** No se usa la clave anónima ni RLS
   como frontera de seguridad. Todas las lecturas y escrituras pasan por el servidor, que
   verifica la sesión y decide qué devuelve.
2. **La sesión es una cookie HttpOnly firmada** con el `perfil_id`. Se emite al acertar el PIN y
   caduca a los 30 días. Incluye un `token_version` que se incrementa al reiniciar el PIN, para
   invalidar sesiones abiertas.
3. **Las imágenes viven en un almacén privado.** Se sirven con URLs firmadas de 60 segundos,
   generadas por el servidor solo después de comprobar que quien pide tiene derecho a verlas.

### Stack concreto

- Next.js 15 (App Router) + TypeScript + Tailwind CSS.
- `@supabase/supabase-js` con `SERVICE_ROLE_KEY` solo en el servidor.
- `bcryptjs` (o `argon2` si el runtime lo permite) para el hash del PIN.
- `zod` para validar toda entrada del usuario, incluida la definición de plantillas.
- Recharts para la curva de resultados.
- PWA con `manifest.json` + service worker mínimo (caché de la cáscara de la app).

## 4. Modelo de datos

### `perfiles`

| Columna | Tipo | Notas |
|---|---|---|
| `id` | uuid PK | |
| `nombre` | text unique | Nombre visible; 2–20 caracteres. |
| `color` | text | Color de acento del perfil. |
| `pin_hash` | text | Hash del PIN. Nunca el PIN en claro. |
| `token_version` | int, default 0 | Se incrementa al reiniciar el PIN. |
| `intentos_fallidos` | int, default 0 | |
| `bloqueado_hasta` | timestamptz null | Bloqueo tras 5 fallos: 60 s, duplicado en cada tanda. |
| `creado_en` | timestamptz | |

Sin borrado: no hay endpoint de borrado y la fila no se elimina.

### `plantillas`

Una fila por perfil (`perfil_id` único).

| Columna | Tipo | Notas |
|---|---|---|
| `perfil_id` | uuid PK, FK `perfiles` | |
| `campos` | jsonb | Array ordenado de definiciones de campo. |
| `actualizado_en` | timestamptz | |

Forma de cada campo en `campos`:

```json
{
  "id": "uuid",
  "tipo": "texto_corto | parrafo | numero | fecha | hora | seleccion | si_no | escala | imagen | calculado",
  "etiqueta": "String corto",
  "ayuda": "Texto opcional bajo el campo",
  "requerido": false,
  "opciones": ["solo en seleccion"],
  "min": 1, "max": 5,
  "formula": "solo en calculado"
}
```

**Edición siempre abierta.** Al quitar un campo, sus valores **no se borran** de las entradas:
se conservan en `datos` pero dejan de mostrarse. Si el campo se vuelve a crear con el mismo
`id`, los valores reaparecen. Los campos nuevos aparecen vacíos en las entradas antiguas.

### `entradas`

| Columna | Tipo | Notas |
|---|---|---|
| `id` | uuid PK | |
| `perfil_id` | uuid FK | Autor. |
| `fecha` | date | Obligatorio. Puede ser pasada (registro diferido). |
| `resultado` | text check | `win` \| `loss` \| `be`. Obligatorio. |
| `riesgo_usd` | numeric(12,2) | Obligatorio, > 0. |
| `riesgo_pct` | smallint null | 1 \| 2 \| 4, opcional. |
| `rr` | numeric(6,2) | Obligatorio, > 0. Ratio riesgo:beneficio planificado. No multiplica dinero. |
| `resultado_usd` | numeric(12,2) null | Real, con signo. Ausente en entradas anteriores a la migración 0010: cuenta cero. |
| `datos` | jsonb | Valores de los campos variables: `{ "<campo_id>": valor }`. |
| `compartida` | boolean, default false | |
| `creado_en` | timestamptz | |
| `actualizado_en` | timestamptz | |

Índices: `(perfil_id, fecha desc)` y `(compartida, fecha desc)`.

**Por qué así:** los cuatro fijos en columnas permiten filtrar, ordenar y calcular sin recorrer
JSON; los variables en JSON dan libertad total sin migraciones. Es el punto medio entre
comparabilidad y plantillas libres.

### `imagenes`

| Columna | Tipo | Notas |
|---|---|---|
| `id` | uuid PK | |
| `entrada_id` | uuid FK, on delete cascade | |
| `campo_id` | uuid null | Si la imagen cuelga de un campo de tipo `imagen`. |
| `ruta` | text | Ruta en el almacén privado. |
| `orden` | smallint | |
| `ancho`, `alto` | int null | Para reservar el espacio y evitar saltos. |
| `creado_en` | timestamptz | |

Las imágenes adjuntas a la entrada sin campo específico van con `campo_id = null` (zona de
"capturas" del formulario). Lo habitual son 2–5; el tope es 8 imágenes por entrada y 10 MB cada
una; se aceptan jpg,
png, webp y heic (convertido a webp en el servidor).

## 5. Identidad: perfil + PIN

### Lo que este esquema garantiza

- La sesión no se puede fabricar desde el navegador (cookie firmada, HttpOnly).
- No se puede leer lo privado de otro pidiéndolo directamente a la base: no hay acceso directo.
- El PIN no está legible en la base.
- Escribir o leer lo privado exige haber acertado un PIN.
- 5 fallos seguidos bloquean el perfil durante 60 segundos, duplicando el tiempo en cada tanda.

### Lo que este esquema no garantiza (dicho sin adornos)

- **El PIN identifica, no autentica.** Quien sepa tu PIN entra como tú. La privacidad se apoya
  en que no se lo cuentes a nadie, no en prueba de identidad.
- **El hash de un PIN de 4 dígitos es débil por naturaleza.** Solo hay 10 000 combinaciones, así
  que si la base de datos se filtrara, el hash de un PIN se rompe en segundos con fuerza bruta
  offline, por mucho que se use un hash lento. El hash protege contra leer los PIN a simple vista y
  contra filtraciones casuales, no contra un atacante decidido. Si algún día eso importa, la salida
  es la misma que abajo: cuentas reales. Se puede subir el mínimo de PIN a 6 dígitos sin cambiar
  nada más.
- **El reinicio de PIN por otro miembro es un agujero de confianza cerrado a la mitad.** Se
  eligió así para no perder el perfil. Durante la construcción se comprobó que exigir solo el PIN
  de quien reinicia permitía a cualquier miembro apropiarse del diario de otro sin conocer nada
  suyo, así que **ahora hacen falta los dos: el PIN propio y el PIN actual del perfil que se
  reinicia**. Lo que queda: si dos personas comparten PIN a propósito, pueden reiniciarse entre
  ellas. Eso ya es un acuerdo explícito entre ellas, no una puerta abierta.
- Si algún día la privacidad tiene que ser real entre vosotros, la salida es migrar a Supabase Auth
  (enlace al correo). El modelo admite el cambio: `perfiles` ganaría `auth_user_id` y el PIN pasaría
  a ser un atajo opcional. No se construye ahora.

### Flujos

**Crear perfil:** formulario con nombre, color, PIN (dos veces) y **código de invitación**
(variable de entorno `INVITACION_CODIGO`, comparada en el servidor). La app no dice si el nombre
existe o no al crear; solo "no se pudo crear con esos datos".

**Entrar:** elegir perfil → PIN → sesión. Antes de comprobar el PIN, el servidor pide permiso a
la base con `reservar_intento_pin`: una sola llamada que mira la fila con `for update skip locked`
y autoriza o deniega con el tiempo de espera. Así el bloqueo cuenta intentos, no escaneos de
JavaScript, y mil peticiones simultáneas no prueban mil PIN. Si el PIN no coincide,
`registrar_fallo_pin` sube el contador y calcula el bloqueo: 60 s al quinto fallo, doblando en cada
tanda de cinco, con techo de 24 h. El contador **solo lo reinicia un acierto**; al vencer un
bloqueo no se toca, para que el escalado no se quede plano.

**Reiniciar PIN:** dentro de la app, un miembro con sesión introduce el perfil a reiniciar, **su
propio PIN y el PIN actual de ese perfil**, y confirma. Se incrementa `token_version` del perfil
afectado, así que sus sesiones abiertas se caen.

**Salir:** borra la cookie.

## 6. Pantallas y rutas

| Ruta | Quién | Qué hace |
|---|---|---|
| `/` | cualquiera | Redirige a `/grupo`. |
| `/grupo` | cualquiera con el enlace | Lista de entradas compartidas, solo lectura. Con perfil activo, además botón "nueva entrada". |
| `/entrar` | cualquiera | Elegir perfil + PIN. |
| `/entrar/crear` | cualquiera con código | Crear perfil. |
| `/diario` | con sesión | Mis entradas, más recientes primero. Filtros por resultado y por fecha. |
| `/entradas/nueva` | con sesión | Formulario generado desde mi plantilla + los cuatro fijos. |
| `/entradas/[id]` | autor o (si compartida) cualquiera | Ver detalle. El autor puede editar y borrar. |
| `/plantilla` | con sesión | Constructor de mi plantilla. |
| `/estadisticas` | con sesión | Mis métricas y curva. Pestaña de comparativa con el grupo. |
| `/perfiles` | con sesión | Reiniciar el PIN de otro perfil. |

En la cabecera, siempre visible: `[Nombre] · Mi diario · Plantilla · Estadísticas · Grupo ·
Cambiar perfil`.

## 7. Formulario de entrada

Un solo formulario, generado en este orden:

1. **Los cuatro fijos**, siempre los mismos: fecha (por defecto hoy), resultado (tres botones
   grandes), riesgo $, riesgo % (opcional), RR.
2. **Campos de mi plantilla**, en el orden que yo los haya puesto.
3. **Zona de capturas**: pegar con Ctrl+V, arrastrar y soltar, o elegir archivo. En móvil, cámara
   o galería. Las capturas se ven como miniaturas reordenables y se pueden borrar antes de guardar.

Guardado con un botón visible y `Ctrl+Enter` como atajo. Se puede guardar sin rellenar ningún
campo variable: lo único obligatorio es `fecha`, `resultado`, `riesgo $` y `rr`; `riesgo %` es
opcional. La pantalla de grupo es la única que
no permite editar nada.

## 8. Plantillas y campos

Validadas con `zod` en el servidor: tipo conocido, etiqueta no vacía, opciones no vacías en
`seleccion`, `min < max` en `escala`. Máximo 30 campos por plantilla, 20 opciones por selección.

**Campos calculados.** No se ejecuta código arbitrario. Una fórmula es una expresión aritmética
sobre campos numéricos y los fijos (`riesgo_usd`, `riesgo_pct`, `rr`), con números, paréntesis y
los operadores `+ - * /`. Se aceptan además dos funciones: `si(condicion, a, b)` y
`max(a, b)`. Se analiza con un parser propio de lista blanca; cualquier otro nombre, propiedad o
llamada invalida la fórmula al guardar la plantilla, con el error señalado en el campo.

## 9. Estadísticas

Calculadas en el servidor sobre las entradas del autor; las del grupo, solo sobre las compartidas.
No se guardan agregados: se calculan al pedir la pantalla, que es barato a esta escala.

**Mis métricas básicas:** número de operaciones, win rate, media del RR del plan, resultado
acumulado en dólares y racha actual (victorias o derrotas consecutivas).

**Resultado real vs. RR (corrección 2026-12-01):** el RR es el ratio *planificado*
(1:1,5 se anota `1.5`), no un multiplicador del dinero. La app guarda `resultado_usd` con signo:
lo que se ganó o perdió de verdad. El acumulado y la curva usan **solo** ese campo; una entrada
sin él cuenta cero, nunca `riesgo_usd × rr`. Así una operación cerrada antes de tiempo no se
contabiliza como un TP perfecto. La migración es `0010_resultado_usd.sql`.

**Curva de resultados:** para cada operación, en orden de fecha, una suma acumulada de
`resultado_usd` (positivo o negativo; ausente = 0). Eje X por operación; se puede cambiar a por día.

**Comparativa de grupo:** tabla con una fila por autor y las mismas métricas, calculadas solo sobre
lo que cada uno haya compartido. Si alguien no ha compartido nada, aparece con ceros y un aviso
explícito, no oculto.

Los números siempre se muestran con su denominador (`3 de 7`), no solo el porcentaje.

## 10. Seguridad y privacidad — detalle de implementación

- La clave de servicio de Supabase vive solo en variables de entorno del servidor en Vercel.
- El almacén de imágenes es privado; nunca se expone una URL pública permanente.
- La cookie de sesión es `Secure`, `HttpOnly`, `SameSite=Lax`, firmada con HMAC y con caducidad.
- Toda ruta de escritura verifica que el `perfil_id` de la sesión coincide con el autor del recurso.
- Las imágenes se validan por tipo real del archivo (no por extensión), se re-codifican y se les
  quitan los metadatos EXIF antes de guardarlas.
- Las respuestas de entrada no distinguen "perfil no existe" de "PIN incorrecto".
- Las páginas de datos privados llevan `noindex`.

## 11. Lo que hay que saber antes de publicarlo

1. **Todo lo compartido es público de facto para quien tenga el enlace.** Elegido así por el usuario.
   Se avisa en la propia pestaña Grupo con una línea discreta: "Lo que se comparte aquí es visible
   para cualquiera que tenga el enlace".
2. **Las imágenes de una entrada compartida también quedan visibles por enlace.** Al dejar de
   compartir, vuelven a ser privadas.
3. **El reinicio de PIN necesita el PIN actual del perfil** (ver §5). Ya no basta con ser del
   grupo: hay que conocer el PIN de quien lo olvidó. Si nadie lo sabe, ese perfil queda sin
   acceso, y los perfiles no se borran.
4. **Los perfiles no se borran.** Un perfil creado por error con el código de invitación se queda
   para siempre. Por eso el código de invitación es obligatorio.

## 12. Fuera de alcance

- Comentarios en las entradas compartidas.
- Notificaciones o avisos por correo.
- Sincronización con el broker o importación de operaciones.
- Importación de datos desde Notion o desde `06_TRADES/`.
- Comparaciones más allá de la tabla del grupo (ranking, retos, ligas).
- Roles o permisos por perfil más allá de "autor" y "visitante".

## 13. Verificación antes de dar por terminado

1. Crear dos perfiles con el código de invitación y comprobar que sin el código no se puede.
2. Dar a cada perfil una plantilla distinta; comprobar que el formulario de cada uno muestra solo
   sus campos y que los cuatro fijos aparecen siempre.
3. Registrar una entrada con imágenes desde el PC pegando con Ctrl+V y desde el móvil eligiendo de
   la galería; comprobar que las imágenes no se abren con un tercero sin sesión.
4. Compartir una entrada y comprobar que aparece en `/grupo` sin sesión, y que las no compartidas
   no aparecen de ninguna forma (ni por API ni por URL directa).
5. Intentar acceder a la entrada privada de otro perfil con sesión propia: debe fallar con un
   mensaje que no revele si existe.
6. Cinco PIN incorrectos seguidos: bloqueo durante 60 segundos.
7. Reiniciar el PIN desde otro perfil con el PIN actual del afectado, y comprobar que la sesión
   anterior del afectado se cae. Repetir con un PIN equivocado del afectado: debe fallar sin
   tocar nada, aunque quien lo intenta tenga sesión y PIN válidos.
8. Cambiar la plantilla (añadir un campo, quitar otro) y comprobar que las entradas antiguas
   conservan sus valores y que el campo readded recupera los suyos.
9. Comprobar que la curva de resultados coincide con el cálculo manual de cinco operaciones de
   ejemplo.
10. Borrar una entrada compartida y comprobar que desaparece del grupo y que sus imágenes dejan de
    servirse.
11. Instalar la app en el móvil y comprobar que abre sin barra de navegador.

## 14. Orden de construcción previsto

1. Proyecto, conexión con Supabase y esquema de base de datos.
2. Perfiles, PIN, sesión y código de invitación.
3. Plantillas y constructor.
4. Formulario de entrada con los cuatro fijos.
5. Imágenes: subida, miniaturas y URLs firmadas.
6. Listado propio, detalle, edición y borrado.
7. Pestaña de grupo y compartir.
8. Estadísticas y curva.
9. PWA, pulido y verificación completa de §13.
