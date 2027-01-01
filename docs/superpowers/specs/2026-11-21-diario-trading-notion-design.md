# Diario de trading en Notion — diseño

**Fecha:** 2026-11-21
**Estado:** aprobado en conversación; pendiente de implementación
**Ámbito:** espacio de Notion del usuario (`Irving Ramírez's Notion`), página privada nueva

## 1. Objetivo

Un diario donde registrar cada operación **en 20–30 segundos** y analizar los resultados después, alineado con la metodología del vault `12_VAULT/` del repo:

- Riesgo por fase: 1 % / 2 % / 4 % según cuenta (`reglas/riesgo-1-principiante-2-intermedio-4-solo-con-proteccion.md`).
- RR objetivo 1:1 habitual y 1:1,5 en evaluación (`reglas/target-habitual-1-1-1-1-5-en-evaluacion.md`).
- Ventana operativa 9:30–10:30 NY (`reglas/horario-9-3010-30.md`).
- Un trade al día, con reentrada permitida tras stop (`reglas/un-trade-al-dia-despues-del-tp-fuera.md`).
- Stop estructural al otro lado de la manipulación (`reglas/stop-estructural-al-otro-lado-de-la-manipulacion.md`).
- Filtro final "si se piensa, no se entra" (`reglas/si-se-piensa-no-se-entra.md`).

**Criterio de éxito:** registrar un trade completo sin salir del diario y sin escribir más de un puñado de palabras.

## 2. Decisiones tomadas con el usuario

| Tema | Decisión |
|---|---|
| Formato | Tabla con propiedades + página del trade para análisis e imágenes |
| Granularidad | Una fila por trade (reentrada = segunda fila, misma fecha) |
| Riesgo | Select `1 % / 2 % / 4 %` **y** número en dólares |
| RR | Solo select `1:1 / 1:1.5 / Otro` (sin precios) |
| Instrumento | Solo MNQ; no se crea columna de instrumento |
| Cuenta / fase | **No** se registra (el riesgo % ya la insinúa) |
| Checklist | 8 checkboxes redactados en positivo + fórmula de puntuación |
| Imágenes | Se pegan en la página del trade (bloques de imagen), no en propiedades |
| Navegación | Página `Diario de Trading` con resumen arriba y base con vistas debajo |
| Ubicación | Página privada nueva en el espacio (el usuario la mueve si quiere) |

## 3. Modelo de datos — base `Trades`

Padre: la página `Diario de Trading` (así la base queda **inline**, con la página por encima).

| Propiedad | Tipo | Detalle |
|---|---|---|
| `Trade` | TITLE | Texto corto opcional (ej. `IFVG 15m`). Sin formato automático posible: ver §7. |
| `Fecha` | DATE | |
| `Día` | FORMULA | Día de la semana en español a partir de `Fecha`. |
| `Resultado` | SELECT | `Win` (verde) · `Loss` (rojo) · `Break-even` (gris) |
| `Riesgo %` | SELECT | `1 %` · `2 %` · `4 %` |
| `Riesgo $` | NUMBER, formato dólar | Riesgo real en dólares |
| `RR` | SELECT | `1:1` · `1:1.5` · `Otro` |
| `Hora` | SELECT | `9:30` … `10:30` en pasos de 5 min (13 opciones) |
| `Checklist` | FORMULA número 0–8 | Suma de las 8 casillas. Ver §7. |
| `1 Entrada a tiempo` | CHECKBOX | No entré antes de mi gatillo |
| `2 Riesgo del plan` | CHECKBOX | No arriesgué más de lo que dice el plan |
| `3 1000 veces` | CHECKBOX | Lo tomaría 1000 veces más sin importar el resultado |
| `4 HTF/DOL claro` | CHECKBOX | Tenía HTF claro y DOL limpio |
| `5 Sin nervios` | CHECKBOX | Estuve tranquilo durante el trade |
| `6 Dejé correr` | CHECKBOX | No cerré antes de tiempo |
| `7 Backtesting` | CHECKBOX | Lo tomaría en backtesting |
| `8 Bien con el trade` | CHECKBOX | Me siento bien con el trade, no con el resultado |

**Semántica de la checklist:** marcar = conducta correcta. `8/8` significa trade perfecto en ejecución, con independencia del resultado. Permite medir disciplina separada de P&L.

**Fórmula `Checklist`:**
`if(prop("1 Entrada a tiempo"),1,0) + … + if(prop("8 Bien con el trade"),1,0)`

**Fórmula `Día`:** `formatDate(prop("Fecha"), "dddd")`, con verificación de idioma (§8). Si Notion devuelve inglés (`Friday`), se envuelve en una cadena de `if`/`replace` que traduzca a `lunes…domingo`.

## 4. Contenido de la página de cada trade

Cuatro encabezados fijos, sin campos obligatorios:

- `HTF` — análisis de temporalidad alta (gap diario, estructura H1/H4, DOL)
- `LTF` — gatillo (ej. FVG 15m → iFVG de la manipulation leg → LRL)
- `Imágenes` — capturas pegadas con Ctrl+V
- `Notas` — qué falló, si algo falló

**Cómo se consigue sin fricción:** Notion solo permite guardar contenido por defecto de una fila mediante *plantillas de base de datos*, que no expone la API. Paso único de 10 segundos en la UI: abrir una fila nueva con esos cuatro encabezados → menú de la fila → *Guardar como plantilla* → marcarla como predeterminada. Se documenta en la página y se ofrece hacerlo junto con el usuario.

## 5. Página `Diario de Trading`

1. Un `toggle` "Cómo se usa (20 s)" con los pasos y la nota de la plantilla (§4).
2. La base `Trades` inline.
3. Vistas sobre esa base:

| Vista | Configuración |
|---|---|
| `Esta semana` | Filtro de fecha = esta semana; agrupada por `Resultado` |
| `Este mes` | Filtro de fecha = este mes; agrupada por `Resultado`; fila de cálculo: media de `Checklist` |
| `Solo pérdidas` | `Resultado` = Loss, ordenada por `Fecha` descendente |
| `Checklist < 8` | `Checklist` < 8 |
| `Todas` | Tabla por defecto, `Fecha` descendente |

Si la API de vistas no admite filtros relativos de fecha, se crean las vistas con orden y agrupación y se documenta el filtro para añadirlo en dos clics en la UI.

## 6. Flujo de registro

1. `Diario de Trading` → `+` en la tabla.
2. Escribir `Fecha` y el título corto; elegir `Resultado`, `Riesgo %`, `Riesgo $`, `RR`, `Hora`.
3. Marcar las 8 casillas.
4. Abrir la fila: pegar HTF, LTF y las imágenes.

## 7. Límites conocidos (declarados, no ocultos)

- **Título automático:** Notion no puede rellenar la propiedad título con una fórmula. Si no se escribe nada, la fila aparece como "Sin título". Alternativa si molesta: escribir solo la fecha o el setup; no hay solución por API.
- **`Checklist` se muestra como número** (`6`) y no como `6/8`, para poder filtrar `< 8` y sacar la media del mes. Se avisó al usuario en el diseño (se mostró `8/8` en el preview).
- **Plantilla de página:** requiere un paso manual en la UI (§4).
- **Sin columna de cuenta/fase:** decisión explícita del usuario; si más adelante quiere separar rendimiento por cuenta, se añade un select sin migrar datos.
- **`Riesgo $` no se calcula:** es el riesgo real declarado, no `%` × saldo. Evita inventar el tamaño de cuenta.

## 8. Verificación antes de dar por terminado

1. Leer la base creada y confirmar: 9 propiedades propias + 8 checkboxes, tipos y opciones exactas de §3.
2. Crear una fila de prueba con `Fecha` conocida y las 8 casillas marcadas; comprobar que `Día` sale en español y `Checklist` = 8.
3. Desmarcar una casilla: `Checklist` = 7 y la vista `Checklist < 8` la recoge.
4. Borrar la fila de prueba salvo que el usuario quiera conservarla como ejemplo.
5. Confirmar que la base es inline bajo la página y que las cinco vistas existen.

## 9. Fuera de alcance

- Gráficas de curva de capital o estadísticas por instrumento.
- Cálculo de drawdown o de progreso hacia payout.
- Sincronización automática desde el broker.
- Duplicar el diario en el vault del repo.
