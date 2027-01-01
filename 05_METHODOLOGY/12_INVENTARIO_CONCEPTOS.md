# 12 — INVENTARIO DE CONCEPTOS

**Estado:** vivo. Se actualiza cuando se añade o reclasifica un concepto.
**Última actualización:** 2026-12-08
**Fuente:** tabla `concepts` de `07_KNOWLEDGE_BASE/xavi_ruyra.db`; definiciones ya documentadas en los documentos 01–09. Este documento no añade interpretación nueva: ordena y hace auditable lo que ya está registrado.

---

## 1. Para qué sirve

Es el inventario completo y la clasificación de los 75 conceptos registrados a 2026-12-07. Responde a tres preguntas: qué es CORE, qué es apoyo y qué queda fuera. No resuelve la lista de los "cuatro conceptos" que Xavi menciona en el Día 5: esa lista sigue sin confirmar y no se deduce de este inventario.

**Criterio de clasificación:**

- **CORE:** aparece en la construcción del bias, la zona o la entrada; sin él no se puede explicar la operativa.
- **SUPPORTING:** confluencia, filtro o herramienta de gestión; mejora la decisión pero no la sustituye.
- **CONTEXTUAL:** instrumento, tipo de cuenta, sesión o evento; condiciona la aplicación, no genera señal.
- **NOT USED:** él lo ha excluido explícitamente o no aparece en el corpus. Se registra para no atribuírselo.

---

## 2. Resumen

| Categoría | Conceptos |
|---|---|
| CORE | 19 |
| SUPPORTING | 24 |
| CONTEXTUAL | 21 |
| NOT USED | 11 |
| **Total** | **75** |

*Las tablas de §3 conservan el inventario base de 2026-11-21; las altas posteriores (Días 33–39) están en las secciones de actualización al final del documento.*

---

## 3. Inventario

### 3.1. CORE — núcleo operativo

Conceptos sin los cuales no se puede describir su operativa: construyen el bias, la zona o la entrada.

| Concepto | Definición operativa registrada | Primera fuente | Evidencias | Estado / certeza |
|---|---|---|---|---|
| **Liquidez (BSL/SSL)** | Dinero en forma de órdenes/stops que descansa por encima de los máximos (BSL) y por debajo de los mínimos (SSL). | `7HOAf7vHMqU` 1:08 | 3 | vigente / EXPLICITO |
| **Swing High / Swing Low** | Máximo o mínimo prominente en los extremos de un rango. En el Día 4: un high se forma con una vela alcista seguida de una bajista; se marca la mecha más alta de las dos. Un low se forma con una vela bajista… | `SuRgJd8ONIc` | 2 | vigente / EXPLICITO |
| **Fair Value Gap (FVG)** | Secuencia de tres velas consecutivas en la que las mechas de la primera y la tercera no se tocan; el espacio entre ambas es el FVG. La vela del medio es la referencia. | `u-fG6bYvK7k` 0:32 | 5 | vigente / EXPLICITO |
| **Inverse Fair Value Gap (IFVG)** | FVG que ha sido invertido: una vela cierra con el cuerpo completamente al otro lado del FVG. | `u-fG6bYvK7k` 6:11 | 4 | vigente / EXPLICITO |
| **Draw on Liquidity (DOL)** | Nivel de liquidez hacia el que se espera que vaya el precio: un high/low relevante dentro de un FVG/PD array. | `Urrb1b2kBso` 0:32 | 6 | vigente / EXPLICITO (3 históricas OBSERVADAS) |
| **Daily Bias** | Dirección que se espera para el día (compras o ventas), construida desde el respeto/inversión de FVG en 4H y 1H. | `Urrb1b2kBso` 0:32 | 6 | vigente / EXPLICITO (5 históricas OBSERVADAS) |
| **PD Array** | Para Xavi, un PD array es un fair value gap. | `F3anMVV-VlI` 8:48 | 2 | vigente / EXPLICITO |
| **PO3 (Power of 3)** | AMD (acumulación, manipulación, distribución) acompañado de tiempo. Se busca en aperturas concretas, especialmente cada open de 15 minutos. | `oP7enoxXpfI` 2:42 | 2 | vigente / EXPLICITO |
| **AMD (Acumulación, Manipulación, Distribución)** | Tres fases: acumulación (el precio se prepara), manipulación (movimiento contra el DOL para barrer liquidez) y distribución (movimiento hacia el DOL). | `oP7enoxXpfI` 2:42 | 2 | vigente / EXPLICITO |
| **Stacked PO3** | Secuencia de PO3 en aperturas consecutivas de 15m (9:30 → 9:45 → 10:00 → 10:15 → 10:30) mientras se respetan los key levels. | `oP7enoxXpfI` 6:17 | 2 | vigente / EXPLICITO |
| **Judas Swing** | Primer PO3 del día: acumulación en premarket, manipulación en el market open (9:30) y distribución en la dirección del DOL. | `vz4rhIi5Joo` 2:09 | 3 | vigente / EXPLICITO |
| **Open de las 10:00** | Apertura de la vela de las 10:00 NY, que coincide con el open de la vela de 4H y de 1H. Se busca un PO3 con liquidity sweep y entrada por IFVG/CISD. | `vz4rhIi5Joo` 9:23 | 2 | vigente / EXPLICITO |
| **Equilibrium (premium/descuento)** | Línea media de un rango que separa la zona premium (cara, arriba) de la zona de descuento (barata, abajo). En el bootcamp se dibuja con el retroceso de Fibonacci (0.5); la cuadrícula de Gann es la versión histórica de 2025. Compras en descuento; ventas en premium. | `AacVWPPYK8Y` 0:02; `56ES-W1d0xw` 0:35 | 8 | vigente / EXPLICITO (config. Fibonacci NO CONFIRMADA; Gann histórica) |
| **True Manipulation** | Situación en la que los dos índices correlacionados (NQ y ES) están en un punto donde tiene sentido que distribuyan. | `OdljBowQurk` 4:40 | 3 | vigente / EXPLICITO; las 3 referencias son del mismo vídeo |
| **Manipulation leg** | Tramo entre el último swing high/low formado antes de que el precio llegue a la zona de interés y el punto donde se produce la manipulación. | `1C4dgloDQrY` 16:51 | 1 | vigente / EXPLICITO |
| **Key Levels** | Zonas de conflicto donde se espera que el precio se frene o se dé la vuelta. Se identifican con FVG de 15m, 1H y 4H (nunca 5m) más liquidez (altos/bajos dentro del gap). Incluye NDOG, NWOG y altos/bajos de 1H y 4H. | `J7Dh-aj9-e0` 00:03 | 8 | vigente / EXPLICITO |

### 3.2. SUPPORTING — confluencias y herramientas

Refinan la decisión, pero no sustituyen a los CORE. Algunos son opcionales.

| Concepto | Definición operativa registrada | Primera fuente | Evidencias | Estado / certeza |
|---|---|---|---|---|
| **CISD (Change in State of Delivery)** | Cierre de una vela por encima del cuerpo de una vela alcista anterior (CISD alcista) o por debajo del cuerpo de una vela bajista anterior (CISD bajista). | `_drb5sSmQZE` 0:33 | 2 | vigente / EXPLICITO |
| **SMT (Smart Money Technique)** | Divergencia entre dos índices correlacionados: uno barre un high/low y el otro no. | `F3anMVV-VlI` 5:11 | 2 | vigente / EXPLICITO |
| **NWOG (New Week Opening Gap)** | Gap de apertura semanal. Funcionalmente actúa como un FVG. | `u-fG6bYvK7k` 10:24 | 1 | vigente / EXPLICITO |
| **NDOG (New Day Opening Gap)** | Gap de apertura diaria. | `Urrb1b2kBso` 2:06 | 1 | vigente / EXPLICITO |
| **Equal Highs / Equal Lows** | Dos o más highs/lows al mismo nivel o muy cercanos; generan una bolsa de liquidez. | `Urrb1b2kBso` 2:06 | 1 | vigente / EXPLICITO |
| **Low Resistance Liquidity (LRL)** | Muchos highs que están juntos o lows que no se han llegado a quitar nunca entre ellos. | `Urrb1b2kBso` 9:24 | 4 | vigente / EXPLICITO |
| **Internal / External Liquidity** | Liquidez interna: highs/lows dentro del rango. Liquidez externa: highs/lows fuera del rango. | `u-fG6bYvK7k` 13:00 | 1 | vigente / EXPLICITO |
| **Break-even estructural** | Mover el stop al precio de entrada solo cuando hay un high/low relevante dentro de un FVG/gap de 5 minutos o más, o en una zona de conflicto (FVG de 5m, 15m, 1H o 4H). La versión de mayo de 2026 decía 3m o más. | `5aBdJLMDGJc` 6:53 | 3 | vigente / EXPLICITO |
| **Displacement** | Movimiento impulsivo del precio que deja un FVG y muestra intención. | `oP7enoxXpfI` 10:24 | 1 | vigente / EXPLICITO |
| **Protected High / Low** | High/low que el precio no debería romper si la idea direccional es correcta; sirve de referencia para el stop y para la gestión. | `5aBdJLMDGJc` 6:22 | 1 | vigente / OBSERVADO |
| **Pattern trades** | Trades que a simple vista cumplen la estrategia pero que, por el contexto (normalmente un desplazamiento agresivo previo), no son ideales y suelen acabar en stop. | `1C4dgloDQrY` 27:47 | 1 | vigente / EXPLICITO |
| **PDH / PDL (previous day high/low)** | Alto y bajo de la última vela diaria cerrada; el precio tiende a visitarlos y reaccionar. Se marcan en gráfico diario. Es el tipo de liquidez que Xavi considera menos esencial ("skipeable"). | `OtYATAfCfRA` 1:36 | 1 | vigente / EXPLICITO |
| **Condiciones (escenarios condicionales)** | Criterios observables, normalmente FVG de 5m/15m, que permiten decidir qué hacer según el precio los respete o invalide; conectan contexto HTF y ejecución IFVG LTF. | `E3uwP18EYWI` 1:03 | 2 | vigente / EXPLICITO |
| **Sponsorship (gap patrocinado)** | Primer gap creado después de tocar un key level; el primer gap de cada temporalidad se evalúa por separado. Es una confluencia de bajo peso, no un requisito de entrada. | `E3uwP18EYWI` 18:44 | 3 | vigente / EXPLICITO; peso NO CONFIRMADO |
| **Trading Journal (diario de trading)** | Registro de operaciones, emociones y evolución; incluye campos HTF/LTF, hora, checklist e imágenes y se revisa semanal y mensualmente. | `5Nn4woC6xrI` 1:37 | 4 | vigente / EXPLICITO |
| **Narrativa (bias + DOL + condiciones)** | Integración del daily bias, el DOL y las condiciones con el tiempo para construir una historia operativa del día; no es una predicción rígida. | `MQyNBiw-QVo` 3:10 | 2 | vigente / EXPLICITO; plantilla NO CONFIRMADA |

### 3.3. CONTEXTUAL — contexto de aplicación

Instrumentos, cuentas, sesiones y eventos. No son señal por sí mismos.

| Concepto | Definición operativa registrada | Primera fuente | Evidencias | Estado / certeza |
|---|---|---|---|---|
| **Data Highs / Lows** | Highs/lows que deja una noticia (CPI, FOMC, etc.) y que se usan como referencia de liquidez. | `oP7enoxXpfI` 27:15 | 1 | vigente / EXPLICITO |
| **Rejection Block** | Zona de rechazo que Xavi estaba probando en backtesting. | `5aBdJLMDGJc` 19:16 | 1 | experimental / EXPLICITO |
| **MNQ / MES** | Contratos micro de Nasdaq y SP500, con menor riesgo que NQ/ES. | `mBHtx-BfWWg` 0:35 | 1 | vigente / EXPLICITO |
| **Cuentas de fondeo** | Cuentas de empresas de fondeo que se pagan, se pasan en evaluación y luego generan payouts. | `3aG0N7aHu4s` | 1 | vigente / EXPLICITO |
| **Sesión de Londres** | Sesión europea; la usa para pasar evaluaciones. Se mueve más lenta que Nueva York, pero con la misma lógica de liquidez e imbalances. El recap de mayo de 2026 es la única operación documentada; la secuencia horaria no está confirmada. | `ndABd2MECBA` 7:54 | 5 | vigente / EXPLICITO (lógica); horario NO CONFIRMADO |
| **Prisa (psicología)** | Presión por alcanzar un resultado antes de una fecha autoimpuesta; se corrige con un objetivo de proceso (60 días) y revisando el motivo de cada objetivo. | `GO9GLSF_vLo` 1:08 | 4 | vigente / EXPLICITO |
| **Miedo a perder (psicología)** | Bloqueo o duda al ejecutar un setup por temor a perder. Se diagnostica (riesgo alto / desconfianza en el sistema) y se corrige bajando el riesgo o construyendo confianza con backtesting y diario. | `WHz8ySmAcnQ` 2:02 | 8 | vigente / EXPLICITO |
| **Gambling vs trading (psicología)** | Acepta que el trading es una apuesta, pero con estadística a favor; la frontera es seguir el plan. Cada trade es aleatorio; la ventaja está en la muestra. La fase de gambling es obligatoria y hay que acortarla. | `ZOxEUWwDSoQ` 1:05 | 9 | vigente / EXPLICITO |
| **Sesión de Nueva York** | Ventana en la que opera: 9:30–11:00 hora de Nueva York (15:30–17:00 en España). Su ventana de entradas declarada es 9:30–10:30. | `j4f8fV13GQM` 0:37 | 1 | vigente / EXPLICITO |
| **No News Monday** | Lunes sin noticias de impacto; lo trata como día de cautela porque el precio suele moverse lento. No lo prohíbe. | `j4f8fV13GQM` 5:19 | 1 | vigente / EXPLICITO |
| **Bank Holiday (festivo EE. UU.)** | Festivo en EE. UU. con el mercado cerrado; ese día no se opera. | `j4f8fV13GQM` 5:31 | 1 | vigente / EXPLICITO |
| **Revenge Trading (psicología)** | Después de una pérdida, subir el riesgo y reentrar para recuperarla; el bucle puede acabar en sobreoperar, sobrelotear y quemar la cuenta. No hay truco externo: la solución es que uno mismo pare. | `eH7QCo2d0TU` 00:02 | 7 | vigente / EXPLICITO |
| **FOMO (psicología)** | Miedo a perderse un movimiento que se sabe que va a ocurrir. Se evita no entrando si la estrategia no se ha presentado; el backtesting no tiene FOMO. | `2kBd2-bLuwU` 00:32 | 6 | vigente / EXPLICITO |
| **Ego (psicología)** | Exceso de confianza que aparece tras una racha de victorias y lleva a creer que el resultado está garantizado; puede relajar el filtro de entrada, subir el riesgo o replicar cuentas en exceso. | `ygJya0srm8g` 0:33 | 5 | vigente / EXPLICITO |

### 3.4. NOT USED — excluidos

Lo que no forma parte de su metodología. Se registran para no atribuírselos.

| Concepto | Definición operativa registrada | Primera fuente | Evidencias | Estado / certeza |
|---|---|---|---|---|
| **RSI** | Indicador de fuerza relativa. | — | 1 | no usado / OBSERVADO |
| **MACD** | Indicador de convergencia/divergencia de medias. | — | 1 | no usado / OBSERVADO |
| **Medias móviles** | Indicadores de media móvil. | — | 1 | no usado / OBSERVADO |
| **Bandas de Bollinger** | Indicador de volatilidad. | — | 1 | no usado / OBSERVADO |
| **Volumen** | Indicador de volumen. | `3aG0N7aHu4s` | 1 | no usado / EXPLICITO |
| **Order Flow** | Análisis de flujo de órdenes. | `mBHtx-BfWWg` 6:21 | 1 | no usado / EXPLICITO |
| **Elliott Wave** | Teoría de ondas. | — | 1 | no usado / OBSERVADO |
| **Armónicos** | Patrones armónicos. | — | 1 | no usado / OBSERVADO |
| **Patrones chartistas clásicos** | Patrones de gráfico clásicos. | — | 1 | no usado / OBSERVADO |
| **Fundamentales** | Análisis fundamental o macro como método direccional. | — | 1 | no usado / OBSERVADO |
| **Breakaway Gap** | Gap de ruptura. Xavi declara que no lo usa porque no sabe distinguirlo con seguridad y prefiere no complicarse. | `sTS-iWJvTf0` 21:21 | 1 | no usado / EXPLICITO |

---

## 4. Lectura del inventario

- **19 CORE, 24 SUPPORTING, 21 CONTEXTUAL y 11 NOT USED** a 2026-12-07. El núcleo documentado es amplio; la simplificación a cuatro conceptos es una afirmación suya, no una consecuencia de este recuento.
- **Condiciones**, **Sponsorship**, **Trading Journal** y **Narrativa** se añaden como SUPPORTING. Sponsorship queda definido en lo básico, pero Xavi le da poco peso práctico y no lo convierte en requisito de entrada. La narrativa queda definida, pero sin plantilla cerrada.
- **Daily Bias y DOL** mantienen su definición; el Día 21 (`MQyNBiw-QVo`) separa ambos términos y añade la narrativa como su integración. No es un concepto nuevo de dirección, sino el marco que los une.
- **Rejection Block** es el único concepto marcado como `experimental`: él lo prueba en backtesting y dice que no lo operaría en fondeo. No se enseña como parte de la metodología.
- **Protected High / Low** es el único SUPPORTING con certeza `OBSERVADO`: se infiere de cómo coloca el stop y el break-even, no de una definición explícita.
- **Equilibrium** tiene ocho evidencias: la definición antigua y la configuración visual de la cuadrícula de Gann (`AacVWPPYK8Y` 01:38 y frame 0037, 03:06, históricas) y seis del Día 19 (`56ES-W1d0xw`): la herramienta Fibonacci [00:35], para qué sirve el equilibrium [01:06], la combinación con swings y FVG [01:37], la implicación en cortos [04:19], el 0.5 con premium arriba/descuento abajo [05:21] y compras en descuento/ventas en premium [06:22]. La configuración exacta de Fibonacci sigue NO CONFIRMADA.
- **Daily Bias y DOL** se densificaron con cinco BIAS diarios de 2025 (frames 724–728). Son ejemplos históricos del método antiguo con niveles de Londres/Asia; no sustituyen la versión vigente de 2026.
- **Revisión CORE (2026-11-01):** Swing High/Low tiene 2 fuentes independientes (`SuRgJd8ONIc`, Día 4; `7HOAf7vHMqU`, Día 6). IFVG tiene 4 vídeos (`u-fG6bYvK7k`, `vz4rhIi5Joo`, `mCMpxc0NaN4`, `1McPSXSSR48`), pero la definición de inversión por cierre de cuerpo sigue anclada en el primero; los otros documentan usos contextuales o, en el Día 8, una mención introductoria. PD Array tiene 2 fuentes explícitas; la captura de `oP7enoxXpfI` es contexto y no etiqueta visualmente el PD array. PO3 y AMD tienen 2 fuentes independientes (`oP7enoxXpfI`, `vz4rhIi5Joo`), con definiciones apoyadas en audio. Stacked PO3 tiene 2 ejemplos del mismo vídeo, no confirmaciones independientes. Judas Swing tiene 3 referencias en 2 vídeos (`vz4rhIi5Joo`, `F3anMVV-VlI`). Manipulation leg conserva 1 fuente (`1C4dgloDQrY`); las menciones del vídeo no cuentan como fuentes independientes.
- **Sesión de Londres** pasa de 1 a 5 evidencias: el recap de 2026-05-14 (frames 729–732) y los BIAS de 2025 (frames 724–726). La lógica es la misma que Nueva York, más lenta; lo que falta es la secuencia horaria.
- Los **11 NOT USED** no son "conceptos de ICT que él usa poco": son excluidos o ausentes. Varios tienen certeza `OBSERVADO` porque la exclusión se deduce de su configuración y sus explicaciones, no de una frase única.
- La definición de **Break-even estructural** se actualizó a 5m+ (junio de 2026); la versión de 3m+ de mayo se conserva como antecedente en `10_EVOLUCION.md` y en la tabla `changes`.

---

## 5. Cómo se mantiene

1. Todo concepto nuevo se inserta primero en `concepts` con definición, fuente y certeza.
2. Se le asigna categoría solo si hay evidencia; si no, queda `UNKNOWN`.
3. Se añade aquí en la sección correspondiente.
4. Si cambia de categoría o de definición, se registra en `changes` y en `10_EVOLUCION.md`.
5. `validate_kb.py` comprueba que ningún concepto quede sin evidencia.

**Regla:** este inventario no cierra preguntas abiertas. La lista de los cuatro conceptos, la definición de RDR y la regla general del double SMT siguen en `11_PREGUNTAS_ABIERTAS.md`.


---

## Actualización 2026-12-01 — Día 33 (`4UNnRvOSE30`)

- **Mech/MC Model** — CORE, EXPLÍCITO. Sistema de entrada: TP en un FVG sin tocar tras key level, de liquidez externa a interna [00:34, 04:44–05:46]. Nombre exacto NO CONFIRMADO por variantes de transcripción [00:02, 00:34].

---

## Actualización 2026-12-04 — Días 34–36 (`QXdfdN2QMbI`, `edF6Tay8FrY`, `6SluhjnRTw8`)

- **Reversión de las 10** — CORE, EXPLÍCITO. Cambio completo de tendencia (bajista→alcista o alcista→bajista) que normalmente se da a las 10:00 con liquidez a favor; no es mecánica y muchas veces las 10 son continuación [`QXdfdN2QMbI` 01:04–04:42]. Sustituye la mención pendiente de `4UNnRvOSE30` 00:02.
- **Alta resistencia / Baja resistencia (AR/BR)** — SUPPORTING, EXPLÍCITO. Marco de colocación: stop en alta resistencia (altos protegidos), TP en baja resistencia (LRL) [`QXdfdN2QMbI` 03:09–03:39]. La transcripción dice "AR y B"; se conserva la explicación de Xavi.
- **Alto protegido — criterios ampliados** — SUPPORTING, EXPLÍCITO. Pasa de una razón operativa (Día 30) a tres criterios: key level tocado, open high/low close en la vela de las 10 y alto creado dentro de un key level con baja resistencia al otro lado [`QXdfdN2QMbI` 03:39–04:09]. No se reclasifica: sigue SUPPORTING.
- **True manipulation — chequeo operativo** — CORE, EXPLÍCITO (precisión). El S&P 500 debe haber quitado el bajo y estar dentro de un gap de 5m/15m para distribuir; si no, el trade se descarta [`edF6Tay8FrY` 24:10–26:36]. No es un concepto nuevo: amplía el ya registrado desde `OdljBowQurk`.
- **A Plus Setup** — SUPPORTING, EXPLÍCITO. Término que usa para "setups de alta calidad" [`edF6Tay8FrY` 21:02]; sin criterios definidos. Se registra como término, no como concepto operativo cerrado.
- **Cuenta demo post-bootcamp (paper trading)** — CONTEXTUAL, EXPLÍCITO. Cuenta de 50.000 $, un trade al día en NY, 500 $ de riesgo y objetivo de 53.000 $ [`6SluhjnRTw8` 03:53–07:04]. Es una regla de proceso para el alumno, no una herramienta de señal.
- **20 challenges** — CONTEXTUAL, EXPLÍCITO. Veinte sesiones en modo prop firm para medir cuántas evaluaciones pasaría antes de comprar una cuenta [`6SluhjnRTw8` 12:09–12:40].
- **Journal de backtesting** — SUPPORTING, EXPLÍCITO. Versión concisa del journal: sin emociones, con análisis HTF y tipo de trade [`6SluhjnRTw8` 08:35–09:06]. Amplía el concepto ya registrado de Trading Journal; no lo sustituye.

**Recuento.** Estas incorporaciones no rehacen las tablas históricas §3: se añaden al inventario vivo de la base. El total de conceptos pasa de 62 a 68 en la tabla `concepts` tras el merge de 2026-12-04. Las clasificaciones son las asignadas en `populate_kb.py`; ninguna cambia de categoría un concepto anterior.

---

## Actualización 2026-12-05 — Día 37 (`eoUPglbL4Ss`)

- **Ciclo motivación–estancamiento (psicología)** — CONTEXTUAL, EXPLÍCITO. Etapas de motivación seguidas de estancamiento; la salida es journal y aprendizaje de errores, no esperar [`eoUPglbL4Ss` 02:36–03:38].
- **El 1% (mentalidad)** — CONTEXTUAL, EXPLÍCITO. En casi todo solo destaca una minoría; la respuesta es decidir ser de ella, no usar la estadística como excusa [`eoUPglbL4Ss` 08:46–10:27]. La cifra es retórica, NO CONFIRMADA como dato.
- **Ruido externo (psicología)** — CONTEXTUAL, EXPLÍCITO. Opiniones y exposes que cuestionan el método; la respuesta es el backtesting propio [`eoUPglbL4Ss` 05:09–07:44]. Refuerza el Día 12.

**Recuento.** El total de conceptos pasa de 68 a 71 en la tabla `concepts` tras el merge de 2026-12-05. Ninguna clasificación anterior cambia.

---

## Actualización 2026-12-07 — Días 38–39 (`FGQl_qAAn_8`, `cuGGWUk_kZI`)

- **Reglas de la cuenta de fondeo (MLL, DLL, consistencia, EOD trailing)** — SUPPORTING, EXPLÍCITO. Conjunto de límites de la prop firm: profit target, Maximum Loss Limit, Daily Loss Limit, consistencia y EOD trailing; ejemplo de 50k con target 53k, MLL 2k, DLL 1.2k, consistencia 40–50 % y trailing que se detiene en 50k [`FGQl_qAAn_8` 06:13–12:30]. Es una herramienta de contexto operativo, no una señal.
- **Programa live (prop firm)** — CONTEXTUAL, EXPLÍCITO. Programa al que la firma mueve al trader que retira mucho (5 retiros o más); opera con dinero real de la empresa y deja de poder comprar las cuentas normales [`FGQl_qAAn_8` 18:47–20:50, 31:10]. La cifra de 0,5 % es NO CONFIRMADA.
- **Gestión de riesgo de la primera cuenta fondeada (25k)** — SUPPORTING, EXPLÍCITO. Plan de la primera cuenta: 25k Flex (~48 €), 250–300 $ (~1 %), un trade/día, una sesión/día, un stop loss/día, solo A+; mismo riesgo tras pasar; payout con 5 días de 100 $ [`cuGGWUk_kZI` 05:14–09:03].
- **Cálculo de contratos con MNQ/NQ** — SUPPORTING, EXPLÍCITO. 1 NQ = 10 MNQ; el MNQ permite ajustar el riesgo con precisión y el NQ no admite decimales; se bajan los contratos hasta que el stop arriesgue 250–300 $ [`cuGGWUk_kZI` 12:40–16:21].

**Conceptos existentes que se amplían.** `Cuentas de fondeo` recibe la definición del modelo de negocio y las reglas de la 50k; `MNQ / MES` recibe la comparación MNQ vs NQ; `A Plus Setup` recibe un ejemplo de composición (key level, PO3, true manipulation con S&P 500 y SMT) [`cuGGWUk_kZI` 07:31]. No se reclasifica ninguno.

**Recuento.** El total de conceptos pasa de 71 a 75 en la tabla `concepts` tras el merge de 2026-12-07. Ninguna clasificación anterior cambia.

---

## Actualización 2026-12-08 — Día 40 (`wCDnch6E1z8`)

- **Sin conceptos nuevos.** El Día 40 es el cierre del bootcamp; no introduce, redefine ni reclasifica ningún concepto [`wCDnch6E1z8` 00:02–01:05, EXPLÍCITO].

**Recuento.** El total sigue en 75 conceptos (19 CORE, 24 SUPPORTING, 21 CONTEXTUAL, 11 NOT USED). Ninguna clasificación cambia.

---

## Actualización 2026-12-19 — vídeos sueltos (`0eNJIAZ8Alk`, `O-bX4mfGQwo`, `zRq1paZfyfo`, `t59Q6xmocJA`, `eHoSWGJ8q8I`, `lhQcPFVQdNs`, `dqls2omtc40`, `xFNEtlDUpqo`, `fSQbP8vxoKk`)

- **Opex (vencimiento de opciones)** — CONTEXTUAL, EXPLÍCITO. Día de vencimiento de opciones; el precio se mueve mal y decide evitar la sesión [`eHoSWGJ8q8I` 00:02–01:35]. Un solo ejemplo.
- **Lucid Live (programa live de Lucid Trading)** — CONTEXTUAL, EXPLÍCITO. Programa live de Lucid: cuentas live de 50k = 2.000 $ de MLL; sin DLL ni consistencia; payouts diarios; bonus recurrente de 2.000 $/cuenta cada 20 días con 4.000 $; cooldown de 15 días; colchón de 2.100 $ [`t59Q6xmocJA` 04:40–09:51].
- **Reto de 30 días sin romper una regla** — CONTEXTUAL, EXPLÍCITO. 30 días sin romper ninguna regla para medir la disciplina [`fSQbP8vxoKk` 00:32, 12:24–12:54].

**Conceptos existentes que se amplían.** `Programa live (prop firm)` recibe el detalle del programa Lucid Live; `Ruido externo (psicología)` recibe las tres prioridades (plan, journal, cero ruido); `A Plus Setup` recibe el criterio de A+ por día (no por setup) [`dqls2omtc40` 19:59–20:42]; `Sesión de Londres` recibe tres ejemplos de operativa en Londres sin cambio de la regla del alumno; `Inverse Fair Value Gap (IFVG)` recibe el criterio de señal débil (mecha > cuerpo); `Break-even estructural` recibe un ejemplo de BE estructural en backtesting. No se reclasifica ningún concepto.

**Reglas nuevas (12).** Empezar con una sola cuenta y una sola empresa; escalar las cuentas dentro de la misma empresa (1 → 2 → … → 5); no empezar copiando cuentas ajenas; reto de 30 días sin romper una regla; seguir el plan, revisar el journal y eliminar el ruido; si dudas en negativo, dejar que el trade haga lo suyo y anotarlo; si te das cuenta de que un trade rompe tus reglas, ciérralo al momento; un IFVG con mecha más grande que el cuerpo es una señal débil; evitar operar en día de Opex; A+ se decide por día, no por setup; si el stop está protegido y hay LRL a favor, no hace falta ir a break-even; Lucid Live: mantener el balance por encima de 2.100 $ tras retirar para conservar el MLL de 2.000 $.

**Recuento.** Tras el merge de 2026-12-19 el total de conceptos pasa de 75 a 78 (19 CORE, 24 SUPPORTING, 24 CONTEXTUAL, 11 NOT USED); las reglas pasan de 196 a 208. Ninguna clasificación anterior cambia.

## Actualización 2026-12-31 — vídeo de backtesting (`4n-gbAD_ujk`)

- **Trailing (stop dinámico)** — SUPPORTING, EXPLÍCITO. Mover el stop a favor: trailing agresivo tras mechas grandes en un data high (rejection block) y hard trail para asegurar el 1:1 [`4n-gbAD_ujk` 23:01–23:31, 45:08–45:41].

**Conceptos existentes que se amplían.** `Break-even estructural` recibe el ejemplo del gap de 15/30 minutos [28:20] y el BE tras tocar un gap de 3 minutos [44:05]; `Reversión de las 10` recibe el ejemplo de esperar alineado al HTF [19:57] y de no ir a BE si se busca la reversión completa [20:27]; `SMT` recibe la entrada discrecional con SMT y cierre de vela sin inversión completa de 1m [15:14]; `FOMO` recibe el «Xavi, estás actuando en FOMO» [31:32–32:20]; `Internal / External Liquidity`, `Rejection Block`, `Condiciones`, `Continuación` y `Open de las 10:00` reciben ejemplos. No se reclasifica ningún concepto.

**Reglas nuevas (7).** Trailing agresivo tras mechas grandes en un data high (rejection block); hard trail al 1:1 cuando no se espera la reversión; tras un Judas Swing, cerrar el 1:1 y no estirar el TP a 1:10; en acumulación del HTF, fijar condiciones de 15 minutos; backtesting con mes al azar y resultado publicado sin editar; en backtesting como capital propio, buscar RR alto en los días claros; las entradas discrecionales pueden fallar: asumir el stop.

**Recuento.** Tras el merge de 2026-12-31 el total de conceptos pasa de 78 a 79 (19 CORE, 25 SUPPORTING, 24 CONTEXTUAL, 11 NOT USED); las reglas pasan de 208 a 215. Ninguna clasificación anterior cambia.
