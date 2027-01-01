# Análisis de indicadores para la metodología de Xavi Ruyra

**Fecha:** 2026-12-20
**Objetivo:** decidir qué indicadores (TradingView / Pine Script v6, u otra plataforma) ayudan de verdad a operar la metodología de Xavi Ruyra y cuáles sobran o estorban.
**Base analizada:** `05_METHODOLOGY/00–12`, `04_ANALYSIS/` (estrategia completa y sesiones de backtesting), base de conocimiento (`07_KNOWLEDGE_BASE/xavi_ruyra.db`: 78 conceptos, 208 reglas, 709 evidencias, 54 operaciones) y documentación oficial de Pine Script v6.

---

## 1. Tesis

Los indicadores que ayudan con esta metodología **no son generadores de señales**: son **asistentes de dibujo, cálculo, estado y checklist**.

El método es explícitamente discrecional en las decisiones de mayor peso: daily bias, DOL, true manipulation, «día A+», alto/bajo protegido, rango de equilibrium y manipulation leg. Sus reglas más firmes son de **contexto** (hora de Nueva York, ventana 9:30–10:30, 9:41–9:43, noticias), de **estado** (FVG/IFVG respetado o invertido en su temporalidad), de **riesgo** (contratos MNQ/NQ, RR mínimo 1:1, límites de cuenta) y de **disciplina** (un trade al día, lockout, journal).

Por eso la propuesta prioriza:

1. una **compuerta temporal**,
2. una **mesa de riesgo**,
3. un **motor de zonas y liquidez**,

con **modo Discreción por defecto**, sellos de certeza (`EXPLÍCITO` / `OBSERVADO` / `INFERIDO` / `NO CONFIRMADO`) y todo parámetro sin umbral como input visible.

Lo que **no** debe construirse: flechas, scores, predictores, bots ni auto-gestión.

---

## 2. Criterios de diseño

### 2.1. Qué puede hacer un indicador y qué no

| Familia | Grado de automatización | Qué sí puede hacer el indicador | Qué NO debe hacer |
|---|---|---|---|
| Tiempo y sesiones | Determinista | Reloj NY con DST, ventana 9:30–10:30, key opens, minutos prohibidos, cuenta atrás, compuerta de alertas | Decidir fases del PO3 ni dirección |
| Riesgo y cuentas | Determinista (aritmética) | Contratos MNQ/NQ, riesgo en $, RR, límites diarios, presets de cuenta editables | Leer el bróker, ejecutar órdenes, «aprobar» un tamaño |
| FVG / IFVG | Determinista en su definición; semi en su calidad | Detectar la secuencia de 3 velas, estados intacto/tocado/invertido, validación por cierre de cuerpo en la TF del FVG | Emitir «señal»; convertir IFVG en entrada automática |
| Liquidez y niveles | Semi-automático | Dibujar swings, BSL/SSL, key levels FVG 15m/1H/4H, NWOG/NDOG, equal/LRL, PDH/PDL, candidatos a DOL y barridos | Presentar candidatos como verdad; rankear DOL por probabilidad |
| Contexto HTF / equilibrium | Semi-automático / discrecional | Mostrar evidencia de FVG respetados/invertidos por TF, línea 0.5 y zonas premium/descuento con anclaje manual | Convertir el bias en una flecha o elegir «el» rango verdadero |
| PO3 / Judas / 10:00 | Semi-automático | Sombrear ventanas, guardar open/high/low/close de la vela de 10:00, checklist de sweep y open low/high | Declarar «fase actual» o «setup confirmado» |
| A+ / narrativa / true manipulation | Discrecional | Registrar evidencia, mostrar listas a favor/en contra y fricción manual | Puntuar, ordenar por probabilidad o decidir |
| Gestión (BE, parciales, TP) | Semi-automático | Avisar de candidatos (BE estructural, FVG sin tocar, salida SMT) | Mover el stop, cerrar o poner parciales automáticamente |
| Journal y estadísticas | Manual + exportación | Exportar JSON/CSV, contar métricas, 30 días, 20 challenges | Persistir en Pine, gamificar rachas o payout |

### 2.2. Reglas de oro del proyecto aplicadas al diseño

- **Cero inventiva:** cada objeto o aviso lleva tooltip con documento, sección, `video_id` y timestamp; sello de certeza visible.
- **Lo no confirmado es un input**, no una constante: prominencia de swings, tolerancia de equal/relative, mínimo de extremos LRL, definición mecánica de sweep, edad 3–4 velas y su origen, TF de la vela de 10:00, «desplazamiento fuerte», BE 3m vs 5m, continuación 3m, Opex, 9:44, 10:58, backtesting 1 vs 2 años, etc.
- **Las tensiones se muestran, no se resuelven por invención**: 10:30 vs 10:58; 9:41–9:43 vs ejemplos operados a las 9:44; BE 3m+ (mayo) vs 5m+ (junio) vs FVG de 2m (noviembre) y no mover BE con stop protegido + LRL; «nunca continuación de 3m» vs inversores de 2m/3m; true manipulation «siempre» vs «cuando lo tengo clarísimo»; backtesting mínimo 1 año vs 2 años; 25k Flex 600 vs 1.000; consistencia 40 vs 50; Opex como ejemplo único.
- **Modo Discreción por defecto:** `puede_emitir_senal() = false`; sin flechas, triángulos, LONG/SHORT ni alertas de entrada; panel «CONTEXTO — ESTO NO ES UNA SEÑAL».
- **Conceptos excluidos** (no usar como filtros): RSI, MACD, medias móviles, Bandas de Bollinger, osciladores, volumen, order flow, Elliott, armónicos, patrones chartistas clásicos, fundamentales y breakaway gaps. Rejection Block es experimental.
- **No hay alerta de entrada.** Las alertas son de contexto (tiempo, toque/barrido, riesgo) y pasan siempre por la compuerta temporal.

### 2.3. Límites de Pine Script v6 que condicionan el diseño

| Tema | Límite / comportamiento |
|---|---|
| Dibujos | 500 líneas, 500 cajas, 500 etiquetas y 100 polilíneas por script; por defecto 50 si no se declara `max_*_count`. Al superar el cupo se borran los más antiguos. `xloc.bar_index` llega a ~10.000 barras atrás; usar `xloc.bar_time` para histórico antiguo |
| Tablas y plots | Máximo 9 tablas (una por posición) y 64 plots (`plot*`, `bgcolor`, `barcolor`, `fill`, `alertcondition` cuentan); actualizar tablas en `barstate.islast` |
| Peticiones | 40 llamadas únicas a `request.*()` (64 en Ultimate); tuplas ≤ 127; reutilizar llamadas idénticas |
| Multi-TF | `request.security` con `expresión[1]` + `lookahead_on` es el patrón no repintante (un periodo HTF de retraso). `lookahead_off` en realtime repinta; `lookahead_on` sin `[1]` es fuga de futuro |
| TF inferiores | `request.security_lower_tf` (array, con `calc_bars_count` acotado) o exigir el gráfico en la TF de entrada. 30s requiere plan Plus o superior; histórico por segundo, Premium o superior |
| Tiempo | `time(timeframe, session, timezone)`, `hour(time, tz)`, `minute(time, tz)`, `timestamp`, `str.format_time`; usar IANA `America/New_York` (nunca offset fijo) para resolver DST |
| Calendario | `request.economic` devuelve series macro por país/campo, **no** es una agenda: no da hora de FOMC/NFP/CPI. Solo slots manuales o app externa |
| Estado | `var` se reinicia al recargar; no hay persistencia, ni botones/checkboxes clicables en el gráfico, ni escritura de archivos |
| Alertas | Solo en realtime; guardan foto de inputs; `alert()` con `freq_once_per_bar_close`; webhooks desde Essential; límites de alertas técnicas según plan |
| Estrategia | `strategy` usa el broker emulador; `strategy.closedtrades` retiene 9.000 trades; las salidas parciales generan varios registros |
| Librerías | Las funciones exportadas no pueden depender de `input.*` ni de objetos globales de referencia; si usan `request.*`, activar `dynamic_requests`; todas las librerías publicadas son open-source |
| Entre scripts | No se pueden leer los dibujos de otro indicador; compartir estado con librería + plots (`input.source` lee hasta 10 plots, no de estrategias) o recalcular |

**Verificador de entorno (requisito, no accesorio):** zona horaria del gráfico, sesión del símbolo, si el open de 4H/1H coincide con las 10:00 NY, valor por punto, contrato continuo/rollover, barra de domingo y definición de día para PDH/PDL. Si no coincide, mostrar «dependiente de plataforma / no aplica» en vez de asumir.

---

## 3. Módulos núcleo (orden recomendado)

| # | Módulo | Qué resuelve | Esfuerzo |
|---|---|---|---|
| 1 | **XR Time** — reloj de Nueva York, compuerta temporal y de calendario | Sesión, ventana, key opens, minutos prohibidos, banderas de día y `is_blocked()` | Medio |
| 2 | **XR Risk** — mesa de riesgo, contratos, límites y cuentas de fondeo | Contratos MNQ/NQ, R/RR, auditor de stop/objetivo, límites, presets de firma y gestión asistida | Alto |
| 3 | **XR Core** — motor FVG/IFVG, contexto HTF, equilibrio y capa de honestidad | Motor único de zonas, contexto diario/4H/1H no repintante, equilibrium 0.5, sellos y presupuesto de dibujo | Alto |
| 4 | **XR Levels** — liquidez, key levels, DOL y alto/bajo protegido | Swings/BSL-SSL, key levels FVG 15m/1H/4H, NWOG/NDOG, equal/LRL, PDH/PDL, data highs/lows, DOL candidato, barridos | Alto |
| 5 | **XR Process** — análisis 9:20, plan del día, checklist y disciplina | Cuatro preguntas, narrativa, escenarios, checklist de 14 puntos con fricción, A+ manual, incertidumbre, adherencia | Medio |
| 6 | **XR Trigger** — ejecución asistida | Gate IFVG 30s–5m, manipulation leg, plantillas Judas/10:00/continuación, objetivo en FVG sin tocar, CISD residual opcional | Alto |

### 3.1. XR Time — reloj de Nueva York, compuerta temporal y de calendario

**Qué hace:** reloj con hora NY (y opcionalmente España), fase del día y cuenta atrás a la próxima apertura; marca la sesión NY AM 9:30–11:00 y la ventana de entradas 9:30–10:30; marca los key opens 9:30, 9:45, 10:00, 10:15 y 10:30; aviso de análisis 9:20; minutos prohibidos 9:41–9:43 (con 9:44 en toggle separado por la tensión del Día 35) y toggles para 9:29, 9:58/9:59, 10:13/10:14, 10:58 (este desactivado por defecto y marcado NO CONFIRMADO porque choca con el cierre de 10:30); slots manuales de noticias con hora NY y tipo (FOMC, NFP, CPI, Opex, otro); banderas de día (FOMC = no operar; Bank Holiday = no mercado; NFP, CPI y No News Monday = cautela; Opex = un solo ejemplo observado, no prohibición universal); banda de bloqueo de 3–5 minutos antes del dato; y una función central `is_blocked()` que silencia las alertas de todos los demás módulos fuera de ventana, en minuto prohibido, en FOMC/Bank Holiday, con lockout activo o en día cerrado.

**Por qué es el primero:** es el módulo de uso diario más inmediato y el que más errores evitables concentra. El error de entrar a las 9:43 está documentado (`Imr4TPKUD-c` 18:56–19:26, 36:39). Su base es EXPLÍCITA y barata, no decide dirección ni entrada, y es la compuerta que necesitan los demás módulos.

**MVP:** reloj NY con DST, sesión 9:30–11:00, ventana 9:30–10:30, key opens, aviso 9:20, 9:41–9:43, slots manuales de noticias, banderas FOMC/Bank Holiday/cautelas, diagnóstico de entorno e `is_blocked()`; sin plantillas PO3 ni modo Londres.

**Riesgos:** leer «en ventana» como «operable»; sobrebloquear por 10:58, Opex o cautelas; olvidar cargar noticias; error de sesión/DST; en TF altas no se aíslan minutos exactos; bandas que saturan el gráfico.

**Base:** `05_ENTRADAS.md` §1, §6, §7 (`vz4rhIi5Joo` 01:06; `j4f8fV13GQM` 00:37); `09_PROCESO_ANALISIS.md` §2.0, §3.2, §15.1; `04_PO3_AMD.md` §5, §7 y anexo Día 30 (`bA8NOWbfI-o` 07:02–07:33); `10_EVOLUCION.md` §3 y §10; `07_GESTION_RIESGO.md` §17–§18; `11_PREGUNTAS_ABIERTAS.md` §1.5, §5, §8, §14.1.

### 3.2. XR Risk — mesa de riesgo, contratos, límites y cuentas de fondeo

**Qué hace:**

- **Calculadora de contratos MNQ/NQ:** inputs de cuenta (25k/50k/100k/personalizada), fase/perfil, presupuesto de riesgo en $ o %, distancia al stop y valor por punto (`syminfo.pointvalue` con override); relación 1 NQ = 10 MNQ; `contratos = floor(riesgo$ / (puntos_stop × valor_punto))`; riesgo residual y equivalente en MNQ; aviso si sale 0. Perfiles: principiante 1 % (500 $ en 50k; 250–300 $ en 25k), intermedio 2 % solo en evaluación, fondeada 1 % con consistencia / 4 % sin consistencia solo con protección.
- **Procedimiento de tamaño y orden:** mostrar la secuencia «orden limitada → arrastrar stop a la invalidación → leer riesgo → bajar contratos hasta 250–300 $ → entrar a mercado → colocar SL/TP»; recordar que en la fondeada mostrada SL/TP se colocan con sell stop/sell limit y el BE se arrastra. La herramienta no coloca órdenes.
- **Proyector de R, RR y objetivos:** `R_pts = |entrada − stop|`, `R_$ = R_pts × valor_punto × contratos`, `RR = |objetivo − entrada| / R_pts`; RR mínimo 1:1; referencias 1:1, 1:1,5 (evaluación) y 1:2 (referencia usual, no techo); TP en zonas de conflicto (primer FVG 5m/15m); sin objetivo, solo proyecciones y leyenda «el nivel manda sobre el ratio».
- **Auditor de stop y objetivo:** checks FAIL/AVISO/PASS (nunca «entrar»): stop fuera de LRL; sin FVG/gap sin rellenar dentro del stop; sin key level, alto protegido o AR dentro del stop; aviso si la próxima apertura de 15m abriría un gap dentro del stop; objetivo en LRL/BR o FVG sin tocar.
- **Límites diarios y lockout:** 1 trade/día, 1 sesión/día, 1 SL/día (explícito solo para el plan 25k; configurable para otras fases); después del TP se acaba el día; si el DOL se cumple antes de entrar, se cierra el día; lockout si está confundido; logout tras error evitable; si el trade rompe reglas, registrar y valorar cierre inmediato; no cerrar por impulso solo porque va en negativo; reentrada excepcional con riesgo reducido y DOL claro se registra, no se bloquea en silencio.
- **Cuadro de límites de cuenta de fondeo:** presets editables con fuente y fecha. 50k de ejemplo: target 53.000, MLL 2.000, DLL 1.200 opcional, consistencia 40–50 % del target, trailing EOD con piso `min(max(inicio − MLL, máximo_balance_EOD − MLL), inicio)` → 51k→49k, 52k→50k, se detiene en 50k. 25k: 600 vs 1.000 de loss limit, 40 % de consistencia, target 1.250 observado. Lucid Live: MLL 2.000, sin DLL ni consistencia, payout diario mínimo 500, balance > 2.100 tras retirar, bonus 2.000 cada 20 días/4.000 de profit, cooldown 15 días, tamaños de contrato por tramo de balance.
- **Payout, escalado y gobierno de cuentas:** contar días ≥ umbral (150 $ en 50k; 100 $ en 25k), retiro elegible `min(50 % beneficio, máximo)` (50k: mínimo 500, máximo 2.000, split 90/10; tras retirar 2.000 la cuenta queda en 52.000 y repite ciclo), 2–3/4 payouts antes de escalar, escalar 1→5 dentro de la misma empresa, no copiar cuentas; 25k mínimo/máximo no confirmados → inputs.
- **Gestión asistida del trade:** BE candidato solo en high/low dentro de FVG/gap ≥ 5m (junio) o zona de conflicto (versión mayo 3m+ como opción), no en low random de 1m; si no hay gap relevante no se mueve; no mover con stop protegido + LRL a favor; parciales progresivos solo como ejemplo OBSERVADO (+500/+1.000 $), no regla; migrar TP a nuevo FVG de 15m; cronómetro de posición con observación 1–10 min habitual, raro > 20, máximo ~30, sin stop temporal duro. Todo es candidato/aviso, nunca ejecución automática.

**Por qué es el segundo:** cada trade exige convertir el stop estructural en contratos MNQ/NQ y comprobar riesgo, RR y límites; es aritmética pura y ataca el error más caro, sobrelotear. Ejemplo documentado: stop de 1.325 en NQ → 2 contratos → 265 $ (`cuGGWUk_kZI` 17:24–17:56).

**MVP:** calculadora de contratos MNQ/NQ con 1 NQ = 10 MNQ, R/RR con mínimo 1:1, ticket manual y límites diarios (1 trade, 1 sesión, 1 SL configurable), auditor básico de stop contra FVG/gaps/LRL/key level con inputs manuales; sin cuentas de fondeo avanzadas ni BE/parciales.

**Riesgos:** falsa precisión por valor por punto/símbolo/cuenta; presets de firma tomados como universales; leer contratos como «tamaño aprobado»; subir el presupuesto para justificar más contratos; no lee bróker; reentrada y «1 SL/día» ambiguos; BE/parciales mal leídos como obligación; gamificación de payout; sobrebloqueo.

**Base:** `07_GESTION_RIESGO.md` §1–§6, §13–§17 (`ndABd2MECBA`, `5aBdJLMDGJc`, `fTbf2EX6Cng`, `FGQl_qAAn_8`, `cuGGWUk_kZI`, `t59Q6xmocJA`, `fSQbP8vxoKk`); `05_ENTRADAS.md` §3.7 y anexos Días 32–35; `01_LIQUIDEZ_BSL_SSL.md` §8.5, §15; `03_DOL_BIAS.md` §4.3–4.4; `11_PREGUNTAS_ABIERTAS.md` §2.8, §12, §14.1.

### 3.3. XR Core — motor FVG/IFVG, contexto HTF, equilibrio y capa de honestidad

**Qué hace:**

- **Motor FVG/IFVG en la TF del gráfico y HTF:** FVG alcista si `low[0] > high[2]` (zona `high[2]..low[0]`), bajista si `high[0] < low[2]` (zona `low[2]..high[0]`); sin filtro de color, orden ni tamaño. Estados: intacto → tocado/respetado (la mecha puede entrar; el cuerpo no cierra al otro lado) → invertido/IFVG (cierre de cuerpo completo al otro lado; la mecha no es inversión) → roto/invalidado. Validar en la TF del FVG; actualizar solo en barra cerrada.
- **Contexto HTF diario → 4H → 1H:** mostrar FVG respetados/invertidos por TF y un estado direccional cualitativo, sin convertirlo en flecha de bias; usar cierres confirmados y patrón no repintante `[1]` + `lookahead_on` o esperar cierre HTF; el daily bias es semi-automático/discrecional.
- **Equilibrium 0.5 con anclaje manual por defecto:** inputs de precio/tiempo o selección de swing; `mid = (high + low) / 2`; línea 0.5 y zonas premium (arriba) / descuento (abajo); resaltar FVG que solapan 0.5; avisar si el FVG está en la zona contraria; tocar 0.5 no es entrada (requiere reacción + IFVG). Modo auto con últimos swings confirmados en TF configurable (por defecto 5m para la regla explícita de 5m) marcado INFERIDO; opción de dos rangos si duda; configuración exacta de Fibonacci NO CONFIRMADA; Gann histórico 2025 no vigente.
- **Mapa de TF por función y guardarraíl:** key levels FVG 15m/1H/4H (nunca 5m); IFVG de entrada 30s–5m y 15m excluido como entrada (con tensión documentada en continuación: mostrar aviso, no bloquear en silencio); DOL en 4H/1H; condiciones 5m/15m; LRL 1–5m; equal 5m–diario; BE 5m+; continuación 5m/15m (Día 32 añade 1H/4H como opción). Si el usuario elige una TF fuera de su función documentada, mostrar aviso con fuente.
- **Capa de honestidad y modo Discreción:** por defecto `puede_emitir_senal() = false`; sin flechas, triángulos, LONG/SHORT ni alertas de entrada; cada objeto lleva tooltip con documento/sección/vídeo/timestamp y sello EXPLÍCITO/OBSERVADO/INFERIDO/NO CONFIRMADO; panel fijo «CONTEXTO — ESTO NO ES UNA SEÑAL»; lista visible de conceptos excluidos (RSI, MACD, medias, Bollinger, volumen, order flow, Elliott, armónicos, patrones clásicos, fundamentales, breakaway gap; Rejection Block experimental).
- **Presupuesto de dibujo y prioridad:** declarar `max_lines_count=500`, `max_boxes_count=500`, `max_labels_count=500`, `max_polylines_count=100`; cuotas reservadas por capa (HTF key levels/contexto con prioridad, LTF efímeros con cuota menor); desalojo por prioridad y antigüedad; `xloc.bar_time` para histórico antiguo; máximo 9 tablas, 64 plots, 40/64 peticiones y tuplas ≤ 127; actualizar tablas en `barstate.islast`.
- **Sellos de versión y registro de reglas:** cada regla/objeto guarda vigencia y fuente; conmutador histórico/vigente; mostrar tensiones (10:30 vs 10:58; 9:44; BE 3m vs 5m; continuación 3m vs 2m/3m; 1 vs 2 años; 25k Flex 600 vs 1.000; consistencia 40 vs 50; Opex; true manipulation «siempre» vs «cuando lo tengo clarísimo»).
- **No repintado y multi-TF:** evaluar en `barstate.isconfirmed`; HTF con `[1]` + `lookahead_on` o esperar cierre; no alertar con vela HTF en formación; para TF inferiores usar `request.security_lower_tf` con `calc_bars_count` acotado o exigir gráfico en la TF de entrada; 30s requiere plan con segundos; advertir el retraso de un periodo.

**Por qué es el tercero:** es el corazón técnico y metodológico (el IFVG es la condición obligatoria de entrada; el contexto HTF da dirección; el equilibrium 0.5 y el FVG alineado completan la zona). Un solo motor evita detecciones duplicadas, peticiones repetidas y estados contradictorios. Va después de Time y Risk porque esos son victorias rápidas independientes; Levels y Trigger no deben empezar antes de que Core esté calibrado.

**MVP:** FVG/IFVG en TF del gráfico (1m/5m), contexto 15m/1H/4H no repintante con estado cualitativo, equilibrium manual con dos rangos opcionales, capa de honestidad/sellos y presupuesto de dibujo; sin Levels, Trigger ni SMT.

**Riesgos:** repintado por evaluar intrabar o `lookahead_on` sin `[1]`; falsa precisión; saturación; IFVG leído como señal; equilibrio auto con rango discrecional; validación 15m/1H/4H inferida; tensión 15m en continuación; `var` no persiste; librerías sin `input.*` en funciones exportadas; `dynamic_requests` si `request.*`.

**Base:** `02_FVG_IFVG.md` §1, §3–§4, §6.8–6.9 (`u-fG6bYvK7k`, `1McPSXSSR48`, `ICOx4rdFSLg`, `J7Dh-aj9-e0`); `03_DOL_BIAS.md` §2, §2.1 (`MQyNBiw-QVo`, `zcT31zmE5Uc`, `F3anMVV-VlI`); `06_EQUILIBRIO.md` §1–2, §3.1, §4.1, §5.1–5.2, §5.5 (`56ES-W1d0xw`); `11_PREGUNTAS_ABIERTAS.md` §2.9, §3.1, §7, §8; `00_MAPA_METODOLOGIA.md` §4; `09_PROCESO_ANALISIS.md` §10.

### 3.4. XR Levels — liquidez, key levels, DOL y alto/bajo protegido

**Qué hace:**

- **Swings y BSL/SSL multi-TF:** pivotes sobre velas cerradas en 15m/1H/4H (diario opcional); `left/right` como inputs de prominencia marcados NO CONFIRMADO; modo alternativo «Día 4» de dos velas con toggle «no exigir color» activado por defecto (para liquidez el color no importa); BSL = highs, SSL = lows; cada nuevo extremo crea zona; 15m/1H/4H pesan más que 1m/5m «pero no siempre»; refinar mecha a TF inferior (p. ej. 15m→5m) para localizar el extremo; estado intacto/barrido/roto.
- **Key levels FVG 15m/1H/4H con liquidez interna y sponsorship:** solo 15m/1H/4H, nunca 5m; mejor 1H/4H; 15m cuando el movimiento está esponsoreado por gap de 1H/4H; 15m «más como condiciones»; contar swings internos dentro del FVG; sponsorship básico = primer gap tras tocar key level, no obligatorio y con peso NO CONFIRMADO; marcar reacción fuerte en FVG de 1H (no exige revisitar el low interno) vs consolidación encima (puede exigir quitarlo antes de subir).
- **NWOG/NDOG:** NWOG = gap cierre viernes → apertura domingo/lunes; NDOG = gap de apertura diaria; lunes es NWOG y el resto NDOG; misma importancia; «sitios que suelen tener mucha liquidez»; no le gusta operar en contra; actúa como FVG; NDOG está en la lista explícita de excepciones que cambian DOL; NWOG es tipo de DOL/key level, no excepción de esa lista. Inputs de sesión/timezone NY; horas exactas NO CONFIRMADAS; manejar ausencia de barra de domingo; mostrar % relleno observado, no promesa.
- **Equal, relative equal y LRL:** equal = mechas exactamente iguales al tick (`math.round(precio/mintick)`), tolerancia 0 por defecto; relative equal = «casi iguales» con tolerancia configurable (ticks/puntos/%/ATR) marcada NO CONFIRMADO; se miran de 5m al diario y a mayor TF más importancia; equal low inválido si un low está más bajo; LRL = muchos highs juntos o lows que nunca se han quitado entre sí, normalmente 1–5m (1H posible pero raro y pesa más), varios highs seguidos en 15m/5m/1m; comprobar que no haya FVG relevante entre ellos (criterio NO CONFIRMADO); detectar en 5m/1m, no solo 15m+. La observación de marzo (LRL + ausencia de gap 15m con reacción) es OBSERVACIÓN, no ley.
- **PDH/PDL, data highs/lows y protocolo 8:30:** PDH/PDL = high/low de la última vela diaria cerrada; tipo que menos usa e «incluso skipeable»; capa opcional desactivada por defecto; badge de confluencia si coincide con FVG/key level. Data highs/lows = extremos alrededor de noticia, marcados por el usuario con timestamp; se marca mecha y, si no hay mecha, cuerpo; en noticias 8:30, a las 9:30 el precio suele buscar el data high/low y reaccionar al otro extremo; con noticia a las 10:00 se espera, se marcan alto/bajo y se busca barrido de un extremo al otro.
- **Panel de candidatos a DOL y conteo de «billetes»:** reunir candidatos (internal high/low dentro de FVG; high/low 1H/4H dentro de FVG; NWOG/NDOG; equal/relative equal; LRL; data high/low; BSL/SSL del rango) con lado, tipo, TF, precio, estado, distancia en puntos/ATR y sponsorship; high fuera de FVG no tiene fuerza ni peso como DOL; PD array = FVG; marcar INT/EXT; no ordenar por probabilidad inventada ni elegir automáticamente; aviso «DOL en ambos lados» y «DOL cumplido antes de entrar: cerrar día» (no «cerrar trade al tocar DOL»); conteo BSL vs SSL pendientes como heurística de «billetes», no señal.
- **Radar de barridos y máquina de estados:** registro central de niveles; evaluar en barra cerrada: tocado (mecha entra o iguala), barrido (mecha supera y cierre vuelve al lado original; para zonas, cruce del borde extremo y cierre de vuelta), roto/invertido (cierre de cuerpo al otro lado); como la definición mecánica de sweep no está cerrada, ofrecer modos configurables («mecha cruza y cierra de vuelta» por defecto, «cualquier cruce», «cierre más allá») marcados NO CONFIRMADO; barrido no es entrada; alerta solo como contexto y con la compuerta de XR Time.
- **Alto/bajo protegido y AR/BR (candidatos):** tres vías documentadas: (1) key level tocado; (2) apertura de las 10 con open high y expectativa de low close (no equiparar a «cierre bajista» genérico; leer la vela de las 10); (3) altos creados dentro de key levels que dejan baja resistencia al lado contrario; la identificación exacta se afina con backtesting y no hay umbral métrico; AR = alta resistencia (altos protegidos), BR/LRL = baja resistencia; avisar si stop u objetivo chocan con ellas, sin presentar el candidato como certeza.

**Por qué es el cuarto:** es el trabajo manual más pesado del método y alimenta DOL, bias, stop y target. La definición de FVG/BSL/SSL/equal es clara, pero «prominente», «casi iguales», LRL, sweep, sponsorship y sesión de gaps no tienen umbral documentado; por eso es detección asistida con inputs visibles, cuota de dibujo y validación manual, no verdad automática. Consume el motor FVG de Core y debe heredar su presupuesto y sellos.

**MVP:** swings/BSL-SSL 15m/1H/4H con refinamiento y toggle de color, key levels FVG 15m/1H/4H con conteo de liquidez interna, PDH/PDL opcional y máquina de estados básica con presupuesto de dibujo; NWOG/NDOG, equal/LRL, DOL y protegido después.

**Riesgos:** falsa precisión por prominencia/tolerancias; saturación; repintado; sesión/feed/rollover; niveles HTF desplazados por LTF; DOL/protegido como autoridad; barrido como señal; «billetes» como regla; sponsorship no confirmado; alertas excesivas.

**Base:** `01_LIQUIDEZ_BSL_SSL.md` §2–4, §6, §8–§10, §15 (`7HOAf7vHMqU`, `OtYATAfCfRA`, `1C4dgloDQrY`, `Urrb1b2kBso`, `PzkT4SC47Jo`, `QXdfdN2QMbI`); `09_PROCESO_ANALISIS.md` §2.2bis, §14.2 (`J7Dh-aj9-e0`); `03_DOL_BIAS.md` §3–§4, §6; `05_ENTRADAS.md` anexo Día 34; `11_PREGUNTAS_ABIERTAS.md` §2.1, §2.7, §7, §14.1, §14.3.

### 3.5. XR Process — análisis 9:20, plan del día, checklist y disciplina

**Qué hace:**

- **Análisis 9:20 y narrativa:** panel a las 9:20 NY con las cuatro preguntas en orden (temporalidad diario/4H/1H; qué hace el precio; qué invalida y qué respeta; dónde están los key levels); separar daily bias (inclinación), DOL (nivel concreto) y narrativa (bias + DOL + condiciones + tiempo); campos editables de narrativa; evidencia de FVG por TF desde Core; sin bias automático.
- **Plan del día y tres escenarios de premercado sobre FVG de 1H:** (A) bajista: quita el high del FVG de 1H y baja; (B) alcista con retroceso: toca un gap de 15m y targetea ese high; (C) alcista de continuación: cruza el gap, cierra por encima y el objetivo es ese high. El usuario fija FVG de 1H, high de referencia y gap de 15m; motor de condiciones 4H→1H→5m; «cuando te invalida la condición es cuando entras, porque está el inverse FVG»; mostrar los tres escenarios sin preferencia y marcar que son ejemplo de backtest, no plantilla universal.
- **Checklist de descarte de 14 puntos con fricción manual:** mostrar la lista de `05_ENTRADAS.md` §7 (DOL claro; HTF PD array 15m+; true manipulation; liquidity sweep; estructura/LRL; 9:41–9:44; objetivo ya cumplido; día de baja probabilidad; gap que sostenía la idea invertido; entrada tarde; contra LRL; día de muchas mechas; «si se piensa, no se entra»; FOMC), cada punto con fuente y estado auto/manual; la lista como checklist es INFERIDA, los puntos 1–4 y 6–14 EXPLÍCITOS y 5 y 10 EXPLÍCITOS en ejemplos; el usuario debe marcar; añadir preguntas de duda/emoción («¿me enfadaría si pierdo?», «si dudo en negativo, no entro») y token de fricción; nunca PASS automático ni score.
- **Tarjeta «A+ del día» sin puntuación:** A+ se decide por día, no por setup; mostrar evidencia (FVG diario/4H/1H, key level tocado, PO3 alineado, sweep, true manipulation/SMT, LRL a favor, equilibrium, candidatos a DOL y si hay uno o dos lados) y la composición de ejemplo del Día 39 (key level, PO3, true manipulation con S&P 500 y SMT, «por ejemplo»); si el día está confuso, «apagas el ordenador»; cuando no hay nada claro, no forzar; veredicto manual A+ / no A+ / no operar; nunca score ni probabilidad.
- **Panel de incertidumbre:** filas rojas/ámbar con «DOL en ambos lados → no operar», «HTF no dice nada → día de no operar» (heurística INFERIDA si el usuario marca que no hay contexto claro), «objetivo cumplido antes de entrar → cerrar día», «equilibrium no tocado: preferente, no obligatorio» (con la tensión del Día 19 vs Día 29), «día dudoso → no A+»; dos listas de evidencia a favor/en contra sin suma ni porcentaje.
- **Calidad estructural del día y contexto de estructura:** contar gaps de premarket/5m/15m; si solo hay un gap y price action malo → día de baja probabilidad; si mucha mecha y no abre FVGs → día de baja probabilidad; aviso de «descuento por tiempo» (cada nuevo high sin romper el primer nivel encarece cortos, solo válido con estructura LRL/equal lows/subida lenta; si son velones verticales no buscar shorts); marcar como OBSERVADO/INFERIDO, no como regla mecánica con umbral.
- **Registro de adherencia, errores y reentrada:** registrar rupturas de regla (sobreoperar, fuera de ventana, contra equal/NWOG/LRL, riesgo no planificado, revenge, FOMO, mover BE por miedo, cerrar por miedo), prueba de las últimas 50 rupturas («¿cuántas salieron bien?»), reto de 30 días sin romper ninguna regla y foco en un error por semana; reentrada excepcional documentada con riesgo y DOL, no bloqueada en silencio; sin gamificación ni celebración de rachas.
- **Snapshot diario para el journal:** guardar/exportar la ficha del día (hora NY, estado HTF, key levels activos, escenario activo, checklist marcada, veredicto A+, DOL(s), reglas rotas, notas) en JSON/CSV o alerta; el journal persistente vive en app externa; registrar incluso días sin operar y el motivo de abstención.

**Por qué es el quinto:** convierte una rutina mental dispersa en un tablero repetible y añade fricción donde más falla la disciplina. Xavi dice que la psicología pesa más que la estrategia y que A+ se decide por día, no por setup; la secuencia completa de análisis es INFERIDA y no debe ser receta rígida. Consume estados de Time/Core/Levels/Risk, aunque puede arrancar en modo manual desde el primer día.

**MVP:** panel 9:20 con cuatro preguntas y narrativa editable, tres escenarios manuales, checklist de 14 puntos con fricción, tarjeta A+ manual y panel de incertidumbre; sin automatización de niveles ni journal persistente.

**Riesgos:** checklist teatral; sesgo de confirmación; «A+» o «checklist OK» como luz verde; toggles obsoletos; sobreanálisis; secuencia como receta rígida; autoinforme sesgado; sin botones/persistencia; gamificación.

**Base:** `03_DOL_BIAS.md` §1.1, §2.1, §4 (`MQyNBiw-QVo`, `zcT31zmE5Uc`); `09_PROCESO_ANALISIS.md` §1, §2.7–2.9, §5.3, §8, §18 (`PzkT4SC47Jo`, `mCMpxc0NaN4`, `dqls2omtc40`); `05_ENTRADAS.md` §7 (`3ChwQZ8hRN0`); `08_PSICOLOGIA_ERRORES.md` §3.5, §3.7, §3.9, §4, §13, §16.4 (`eH7QCo2d0TU`, `fSQbP8vxoKk`, `5Nn4woC6xrI`); `11_PREGUNTAS_ABIERTAS.md` §2.8, §3.12, §3.13, §14.1.

### 3.6. XR Trigger — ejecución asistida

**Qué hace:**

- **Gate de IFVG (30s–5m):** al recibir un evento IFVG de Core, mostrar badges PASS/AVISO/BLOQUEO: TF dentro de 30s–5m (15m excluido como entrada general; si es continuación, mostrar tensión y no bloquear en silencio); edad 3–4 velas desde creación o primer toque (ambas NO CONFIRMADAS, desactivadas por defecto); vela de inversión con mecha > cuerpo = «débil» (observación del recap, alcance NO CONFIRMADO; toggle); hora NY dentro de 9:30–10:30; bloqueos 9:41–9:43 y 9:44 con toggle/nota de tensión; avisos configurables 9:29/10:58 con nota de tensión; 9:42/9:59/10:14 solo en modo continuación y 9:43/9:58/10:13 en Mech/MC; «desplazamiento fuerte» y «primer IFVG trampa» como heurística configurable desactivada por defecto.
- **Manipulation leg y selector de IFVG de la TF más alta:** leg = tramo entre el último swing high/low formado antes de que el precio llegue a la zona y el extremo de la manipulación; Día 23 precisa que es el swing high al swing low del movimiento que quitó el último low y que puede haber legs distintas según TF; para principiantes no superar 5m; el IFVG válido es el de mayor TF dentro de la leg; excepción Judas: bastan 30s/1m; continuación: esperar la TF más alta. Modo manual recomendado (dos anclas con `input.price/time`); modo asistido con pivotes configurables NO CONFIRMADO; mostrar varias legs candidatas, no una sola verdad ni stop definitivo.
- **Plantilla Judas 9:30–9:45:** sombrear ventana; fijar open 9:30; la manipulación debe tocar un key level (no basta quitar un high); la manipulación de 9:29 no cuenta; ventana normalmente 9:30–9:45; rebalanceo si el IFVG confirma; excepción de inversión en 30s/1m solo para Judas; si no hay Judas claro, no forzar; mostrar preguntas de stacking (liquidez a favor, key levels pendientes, aperturas restantes) sin convertirlas en semáforo.
- **Plantilla y validador del Open de las 10:00:** marcar 10:00 NY como open de 4H/1H (con diagnóstico de alineación); guardar open/high/low/close y color de la vela de referencia (1m por defecto defendible, TF exacta no fijada → input); «ante la duda, esperar a que cierre la vela de las 10»; secuencia acumulación → liquidity sweep → open low + cierre alcista / open high + cierre bajista; «open high/low» se lee en 1m y solo cuenta con sweep; zona = key level, zona de conflicto o gap de 5m+; entrada con IFVG de 1m; si las 10 no manipulan el bajo, la distribución no fue buena y el bajo no queda protegido; tarjeta reversión vs continuación con narrativa, HTF, liquidez y S&P 500, sin predicción.
- **Continuación:** activar modo continuación; exigir estructura previa y al menos un gap de 5m o 15m reciente sin tapar; gaps de 3m no válidos para continuación; Día 32 añade que la mayoría son 5m/15m y también 1H o superiores (5m–4H) → opción configurable con aviso de versión; no entrar en continuación de 5m si en minutos abre una vela de 15m que creará un gap de 15m (ejemplo 9:56); esperar la inversión de la TF más alta de la leg; bloquear 9:42/9:59/10:14 en este modo; «tendencia + primer retroceso» heurístico.
- **Objetivo Mech/MC en FVG sin tocar:** tras key level tocado, buscar FVG «sin filear» = que no se ha tocado nunca (mecha posterior no entra en la zona), en dirección del trade y por delante del precio; listar candidatos ordenados por distancia con TF, proponer el más cercano como TP y calcular RR con el stop de Risk; Día 33 ejemplifica en 5m/15m (y Día 34 muestra TP en FVG 15m; no afirmar 1H/4H sin marcarlo como extensión configurable); si durante el trade se crea un FVG de 15m nuevo, avisar para migrar TP; al tocar objetivo, avisar «objetivo tocado: BE» (BE solo como candidato, ver Risk); key level obligatorio: si falta, mostrar «falta key level».
- **CISD 1m como badge residual opcional (desactivado por defecto):** CISD alcista = cierre por encima del cuerpo de una vela alcista anterior; bajista = cierre por debajo del cuerpo de una vela bajista anterior; marcar el cuerpo, no la mecha; si hay varios, el cuerpo más alto (alcista) o más bajo (bajista); esperar el cierre; «solo de 1 minuto y el primero»; 15s demasiado ruidoso; el Día 13 lo excluye del bootcamp («1 de cada 100»); vela de referencia no documentada → lookback configurable marcado INFERIDO; nunca puerta de entrada ni requisito.

**Por qué es el sexto:** es donde más valor operativo puede aportar (elegir IFVG, leg, ventana y objetivo) y donde más fácil se cruza a señal. El IFVG es condición obligatoria pero no suficiente; la leg, «primer IFVG», desplazamiento fuerte, edad 3–4 velas y TF de la vela de 10:00 tienen definiciones discrecionales o NO CONFIRMADAS. Se entrega desactivado por defecto, como validador/checklist de contexto que depende de Core, Levels, Time y Risk. Nunca flechas ni «PASS = entrar».

**MVP:** Gate IFVG en TF del gráfico con TF/ventana/9:41–9:43 y avisos; leg manual con dos anclas; plantillas de ventana Judas y 10:00 con lectura de vela; TP candidato en FVG sin tocar de 5m/15m; CISD y modo continuación desactivados; sin gestión automática.

**Riesgos:** convertir «PASS» en luz verde; sobreoperar las cinco aperturas/PO3; forzar Judas o 10:00; repintado intrabar; 30s/1m requieren plan/datos; leg discrecional; tensión 15m/continuación 3m; CISD mal entendido; salidas automáticas; prometer stop exacto.

**Base:** `02_FVG_IFVG.md` §6.8.1–6.8.6, §7 (`ICOx4rdFSLg`, `O-bX4mfGQwo`); `05_ENTRADAS.md` §2–§4, §3.6 y anexos Días 32–35 (`vz4rhIi5Joo`, `HVfXYhjkIzw`, `Urrb1b2kBso`, `1C4dgloDQrY`, `nn0byvt-TEU`, `4UNnRvOSE30`, `QXdfdN2QMbI`, `edF6Tay8FrY`); `09_PROCESO_ANALISIS.md` §4.2–4.3, §5.2–5.5, §14.3 (`JO1xDEW2Lhg`); `07_GESTION_RIESGO.md` §6, §13–§14; `03_DOL_BIAS.md` §7.2 (`sTS-iWJvTf0`).

---

## 4. Módulos secundarios

| Módulo | Qué aporta | Por qué después |
|---|---|---|
| **XR SMT** — divergencia NQ/ES, true manipulation y salida SMT | Compara NQ y ES en la misma hora para señalar divergencias SMT, ordena el checklist de true manipulation y vigila la salida SMT sin emitir señal | Necesita segundo símbolo, feed y alineación temporal propios; true manipulation es discrecional y el SMT no es obligatorio ni señal. Es el secundario con más valor si operas con ES/MES en pantalla: la salida SMT (ES llega al objetivo, NQ no, y ya hay 1:1) es un uso EXPLÍCITO de Xavi (`1C4dgloDQrY` 38:07–39:39) |
| **XR Journal** — journal exportable, backtest, estadísticas y adherencia | Exporta cada trade/día por JSON/CSV, calcula métricas por setup/hora/día, cuenta 30 días y pass rate de 20 challenges/exámenes | Pine no persiste ni lee el bróker; el journal real, las emociones, las capturas y la revisión viven en PWA/Notion/Supabase; es post-sesión y no debe gamificar. Incluye el protocolo de backtest con fecha aleatoria y replay dual (`dqls2omtc40` 00:02–00:33; `nxlZJ6abOYA` 01:34–04:08) y los umbrales de preparación 4/20, 11/20 y 12–15/20 (`cuGGWUk_kZI` 09:34–11:07) |
| **XR Calibration & Rules** — QA de detectores, sensibilidad y trazabilidad | Mide precisión/recall de swings, FVG, equal, LRL y barridos contra etiquetado manual; analiza sensibilidad a parámetros no confirmados; mantiene linaje de reglas/versiones | Es requisito de calidad antes de confiar en Levels/Trigger, no un panel de usuario. Primero hay que etiquetar ground truth con Asus y probar no repintado |
| **XR Replay & Training** — replay dual NQ/ES y entrenador de decisiones | Prepara replay con dos gráficos, intervalos enlazados, sesión NY y fecha aleatoria; plantea decisiones en modo ciego y las compara con la rúbrica documentada sin puntuar A+ | TradingView no permite controlar Bar Replay desde Pine; útil para validar la metodología y entrenar la decisión discrecional después de tener protocolo y journal |
| **XR Portfolio & Monte Carlo** — cartera de cuentas de fondeo y simulador de evaluación | Vista agregada de cuentas (con/sin consistencia, MLL/DLL/trailing, payout menos coste de evaluaciones, escalado 1→5 en la misma empresa) y simulación Monte Carlo con estadísticas propias | Requiere primero datos reales del journal y reglas de firma confirmadas; no debe prometer probabilidad de pasar ni convertirse en predictor. Las cuentas individuales ya las cubre XR Risk |

---

## 5. Qué NO construir

- **Bot de señales, flechas LONG/SHORT o alertas automáticas de entrada:** la metodología no da una regla mecánica de entrada; el IFVG es condición necesaria pero no suficiente; faltan DOL claro, true manipulation, contexto HTF, día A+ y juicio. Xavi advierte de dependencia y sobreoperar (`08_PSICOLOGIA` §1, §3.7; `09_PROCESO` §1, §8), y un indicador Pine no ejecuta órdenes.
- **Marcadores automáticos de compra/venta, semáforo verde o «CHECKLIST OK = entrar»:** A+ se decide por día y no tiene criterio métrico; la secuencia de análisis es INFERIDA y la lista de 14 puntos mezcla reglas y juicio (`dqls2omtc40` 19:59–20:42).
- **Score de A+, probabilidad de ganar, predictor de precio o IA de predicción:** no hay umbrales; el autor dice que cada trade es aleatorio y la ventaja solo existe en la muestra; su 70–73 % es personal y no trasladable.
- **Ranking de DOL por probabilidad o «mejor DOL» automático:** «relevante» es discrecional; el panel debe listar candidatos con fuente, no elegir.
- **Detección automática de true manipulation, «DOL claro», «día A+», «estructura fuerte», «reacción fuerte», «día de baja probabilidad» o «confundido»:** son juicio o estado humano sin definición mecánica.
- **Auto-trading, auto-stop, auto-BE, auto-parciales, auto-cierre o bloqueo de órdenes:** Pine indicator no puede ejecutar ni leer el bróker; BE, parciales y salida SMT son contextuales y a veces ejemplos observados.
- **RSI, MACD, medias móviles, Bollinger, osciladores, volumen, order flow, Elliott, armónicos, patrones clásicos, fundamentales o breakaway gap:** excluidos explícitamente o ausentes en su configuración (`12_INVENTARIO` §3.4; `09_PROCESO` §10; `00_MAPA` §4).
- **Rejection Block como filtro o regla:** es el único concepto experimental; Xavi lo prueba en backtesting y dice que no lo operaría en fondeo.
- **Calendario económico automático fingido en Pine o usar `request.economic` como agenda:** devuelve series macro, no la agenda ni horas de FOMC/NFP/CPI. Solo slots manuales o app externa.
- **Scanner multiactivo de activos arbitrarios o watchlist grande:** no es regla de la metodología; consume peticiones (40/64) y diluye el foco NQ/ES/MNQ/MES; si se hace, solo como utilidad separada con lista fija pequeña.
- **Optimizador de parámetros, curve-fitting o backtest que elija umbrales por rendimiento:** los parámetros no confirmados son inputs visibles, no constantes optimizadas.
- **Gamificación de rachas, payout o «días restantes» para operar:** puede incentivar sobreoperar y perseguir payout.
- **Embudo de seis pasos como compuerta obligatoria o receta rígida:** la secuencia completa es INFERIDA y Xavi advierte de no imponer una secuencia ICT ni rayarse con el bias.
- **CISD como puerta principal o sustituto del IFVG:** el Día 13 lo excluye del bootcamp (1 de cada 100 trades); solo badge residual opcional.
- **IFVG de 15m como entrada general:** excluido explícitamente (Día 13: 30s–5m; nunca 15m); la tensión con continuación se muestra, no se convierte en permiso general.
- **BE en cualquier low o al llegar a 1:1 / TP automático en 1:1:** el BE solo va a high/low dentro de FVG/gap ≥ 5m o zona de conflicto; el nivel manda sobre el ratio.
- **«1 SL/día» universal, dos pérdidas en fondeo, Opex como prohibición universal o 10:58 como bloqueo duro:** el 1 SL/día es explícito solo en el plan 25k; dos pérdidas es de backtesting; Opex es un solo ejemplo; 10:58 choca con «después de 10:30 no opero». Deben ser toggles con fuente.
- **Equilibrium automático presentado como «el» rango verdadero ni alto/bajo protegido automático como certeza:** anclaje manual por defecto y candidatos con aviso.
- **Botones clicables, checkboxes nativos y persistencia en Pine:** no existen; toggles en Ajustes y persistencia/UX de un clic exige app externa.
- **Monolito único que lo haga todo y además emita señales:** choca con límites de peticiones/dibujos y mezcla estados; mejor suite con librería compartida y módulos.
- **Predictor de fondeo o Monte Carlo como promesa de probabilidad:** no hay distribución estable ni muestra suficiente; Monte Carlo solo como simulación con datos propios y advertencia.
- **Automatizar «añadirse al movimiento» o entrada incremental:** el texto no especifica si es sumarse al movimiento o añadir contratos; no construir hasta aclararlo.
- **Double SMT como regla:** el Día 17 dice que no usa doble SMT y siempre exige true manipulation.

---

## 6. Hoja de ruta recomendada

**Principio de secuencia:** primero fundaciones y verdad; después victorias rápidas de tiempo y riesgo; luego el motor de zonas y niveles; después proceso; al final ejecución asistida y medición. Las alertas de entrada no se construyen nunca; las de contexto solo se añaden cuando existe el estado que las alimenta y siempre pasan por `is_blocked()` y `barstate.isconfirmed`.

- **Fase 0 — Fundaciones y verdad:** `XR_Certeza` (modo Discreción, sellos, tooltips), `XR Core Lib` (UDT/enums de zonas, niveles, sesión y estado), `XR Draw Lib` (cuotas y prioridades), registro de versiones/tensiones, verificador de entorno y test harness con NQ/MNQ y ES/MES en 1m/5m/15m. Sin señales ni dibujos de niveles todavía. Dependencia: ninguna.
- **Fase 1 — XR Time + XR Risk (victorias rápidas en paralelo):** reloj NY, sesión/ventana, aviso 9:20, 9:41–9:43, key opens, slots manuales de calendario, banderas y `is_blocked()`; calculadora MNQ/NQ, R/RR, ticket manual, límites diarios y auditor básico con inputs manuales. Alertas: solo recordatorios de tiempo/estado, nunca entrada, ya filtradas por `is_blocked()`.
- **Fase 2 — XR Core:** FVG/IFVG en TF del gráfico, contexto diario/4H/1H no repintante, equilibrium manual, capa de honestidad y presupuesto de dibujo. Antes de exponer estados a otros módulos: calibrar detector con etiquetado manual (precisión/recall y sensibilidad) y probar no repintado. Dependencia: Fase 0.
- **Fase 3 — XR Levels:** swings/BSL-SSL, key levels FVG 15m/1H/4H, PDH/PDL, NWOG/NDOG básico, equal/LRL asistido, DOL candidato, barridos y alto/bajo protegido. Consume Core y Time; alertas de toque/barrido solo como contexto y con `freq_once_per_bar_close`. Añadir aquí el export/CSV de niveles y estados para portabilidad. Dependencia: Core.
- **Fase 4 — XR Process y journal mínimo:** análisis 9:20, narrativa, escenarios, checklist de 14 puntos con fricción, A+ manual, incertidumbre, calidad estructural, adherencia/30 días. Export mínimo JSON/CSV por `strategy`/alerta para no perder evidencia. Dependencia: Time, Core, Levels, Risk; puede arrancar en modo manual antes.
- **Fase 5 — XR Trigger y gestión asistida:** gate IFVG, leg manual/asistida, plantillas Judas/10:00/continuación, TP FVG sin tocar, BE/parciales/migración TP como candidatos (coordinados con XR Risk), CISD opcional off. Entrega desactivado por defecto. Dependencia: Core, Levels, Time, Risk. Alertas: solo avisos de contexto/checklist; nunca «entrar».
- **Fase 6 — Medición y avanzado:** XR SMT (NQ/ES, true manipulation, salida SMT), XR Journal + app externa (persistencia, ingesta, capturas, calendario externo, estadísticas, 30 días), XR Calibration & Rules (QA continuo), XR Replay & Training (dual, fecha aleatoria, pass rate 20 challenges/exámenes), XR Portfolio & Monte Carlo. Scanner NQ/ES/MNQ/MES solo si se pide y tras validar presupuesto de peticiones; nunca scanner de activos arbitrarios. Dependencia: fases 0–5 y datos propios.

**MVP aconsejado si hay que empezar ya:** (1) capa de honestidad y sellos; (2) XR Time con `is_blocked()`; (3) calculadora de contratos MNQ/NQ + R/RR + límites diarios; (4) motor FVG/IFVG en la TF del gráfico con estados; (5) mapa básico de swings/BSL-SSL y key levels FVG 15m/1H/4H; (6) export mínimo del journal. Sin flechas ni alertas de entrada.

---

## 7. Decisiones abiertas (dependen de Asus)

1. **¿Qué es «Alltra»?** En el corpus aparecen **Altra App** (web gratuita de backtesting que Xavi usa en el Día 29, `nxlZJ6abOYA` 01:02–01:34; `09_PROCESO_ANALISIS.md` §15.2) y **Altrady** (cuenta de backtesting alternativa que menciona en el Día 36, `6SluhjnRTw8` 07:04–08:35; §16.2). Ninguna es una plataforma de programación de indicadores: Altra App es backtesting/replay y Altrady es un terminal (cripto) con gráficos de TradingView. Confirmar nombre exacto, si es charting/backtesting/journal, activos, timeframes, feed y si permite indicadores propios.
2. **¿Qué plan de TradingView usa?** Condiciona intervalos de 30s (Plus+), histórico por segundo (Premium+), webhooks (Essential+), cupo de indicadores por gráfico y alertas.
3. **¿Qué cuenta de fondeo y fase usa?** Firma/plan (25k Flex, 50k, Lucid Live, otra), fase (principiante/intermedio/fondeada) y reglas exactas; resolver 25k Flex 600 vs 1.000, consistencia 40 vs 50, target 1.250 observado, payout mínimo/máximo 25k y Lucid Live.
4. **¿Opera con alertas o webhooks?** ¿Solo visual o notificaciones push? ¿Qué eventos quiere: aviso 9:20, apertura, toque/barrido de nivel, IFVG, riesgo, lockout? Por principio no habrá alertas de entrada.
5. **¿Prefiere un script único o una suite de indicadores + librería?** ¿Acepta 4–6 indicadores (Core, Levels, Time, Risk, Process, Trigger) o quiere reducir el número por el cupo de su plan?
6. **¿Qué preguntas abiertas quiere fijar como inputs configurables y con qué defaults?** Lista mínima: prominencia de swings (left/right), tolerancia relative equal/LRL, mínimo de extremos LRL, definición mecánica de sweep, sponsorship, liquidez interna, TF de la vela de 10:00, edad 3–4 y origen, «desplazamiento fuerte», BE 3m vs 5m, continuación 3m vs 2m/3m, Opex, 9:44, 10:58, 1 vs 2 años y «reacción fuerte».
7. **¿Quiere estadísticas propias y journal persistente?** ¿App externa (PWA/Notion/Supabase/Sheets), quién la mantiene y cómo se ingresan datos (manual, CSV de TradingView, bróker)?
8. **¿Versión vigente o conmutador histórico?** ¿Solo reglas 2026 o comparar 2025 (Londres/Asia, Gann, ventana 9:30–11:00, BE 3m, corte 11:25)? ¿Modo Londres opcional 03:00–05:30 NY, apagado por defecto?
9. **¿Opera solo NQ/ES/MNQ/MES o también otros activos?** Determina si el SMT y un scanner fijo tienen sentido.
10. **¿Cómo contar la reentrada y el «1 SL/día»?** ¿Solo plan 25k? ¿Un stop tras BE/parciales cuenta? ¿Permite reentrada excepcional con riesgo reducido y DOL claro? ¿Dos pérdidas solo en backtest?
11. **¿Qué significa «añadirse al movimiento» en continuación?** ¿Sumarse al movimiento o añadir contratos? No se construirá hasta aclararlo.
12. **¿Qué feed/contrato usa para NQ/ES?** Continuo vs vencimiento, rollover, barra de domingo, sesión del exchange. Sin esto, NWOG/NDOG, PDH/PDL y la vela de las 10 pueden mentir.
13. **¿Quiere calibración con etiquetado manual y cuánto tiempo puede dedicar a marcar ground truth?** ¿Acepta que los parámetros no confirmados arranquen desactivados o conservadores?
14. **¿Nivel de limpieza visual y cuántos niveles simultáneos quiere ver?** ¿Panel plegable con pestañas? ¿Incluimos «pattern trades» y «descuento por tiempo» como avisos heurísticos apagados por defecto o los dejamos fuera hasta tener más ejemplos?

---

## 8. Anexo: evidencia empírica de las 54 operaciones

De la capa `trade_metrics`/`trades` de la base de conocimiento:

- **Sesión:** 53 de 54 operaciones son de Nueva York (1 de Londres). Refuerza que el reloj/compuerta de NY sea el módulo nº 1.
- **Instrumento:** NQ en 31 fichas, NQ con referencia SP500/SPX en 7, SP500/MES en 10; el SMT y la true manipulation se apoyan en NQ + ES/SPX.
- **Resultado:** 28 TP, 14 SL, 8 MIXED, 3 BE, 1 UNKNOWN; 49 fichas con 1 trade y 5 con 2 trades.
- **Errores registrados:** 38 sin error, 4 BAD_CONDITIONS, 2 EARLY_ENTRY, 2 NO_SETUP, 2 WRONG_BIAS, 1 REVENGE, 1 ACCOUNT_MGMT, 1 EARLY_BE, 1 MOVED_STOP, 1 OVERSIZE, 1 UNKNOWN. Los errores de contexto/condiciones y de entrada temprana son los más repetidos.
- **Setups etiquetados:** 32 UNKNOWN, 7 SMT_FVG, 4 SMT, 2 IFVG, 2 PO3, 2 CISD, 2 NWOG, 1 JUDAS, 1 CONTINUATION, 1 FVG. En las descripciones de contexto aparecen de forma recurrente FVG/IFVG, SMT, NWOG, PO3, equilibrium y key levels.
- **R múltiple disponible:** en TP (n=4) media 1,61 (min 1,01, max 2,08); en SL (n=4) media −0,91 (min −1,27, max −0,40). La mayoría de fichas no traen R calculado; es una muestra pequeña y no debe usarse como promesa.

**Lectura:** los datos empíricos respaldan priorizar la compuerta temporal y la mesa de riesgo (uso diario, errores evitables), y después el motor FVG/IFVG y el mapa de liquidez (núcleo del método). El SMT y la salida SMT son muy relevantes en la operativa real de Xavi, pero dependen de un segundo símbolo y de juicio, por lo que se colocan como módulo secundario de alta prioridad.

---

## 9. Fuentes

- Documentos del repositorio: `05_METHODOLOGY/00_MAPA_METODOLOGIA.md` a `12_INVENTARIO_CONCEPTOS.md`; `04_ANALYSIS/1C4dgloDQrY_estrategia_completa.md`; `04_ANALYSIS/backtesting_sessions.md`; `07_KNOWLEDGE_BASE/xavi_ruyra.db`.
- Documentación oficial de Pine Script v6: [limitaciones](https://www.tradingview.com/pine-script-docs/writing/limitations/), [otros marcos temporales y datos](https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data/), [repintado](https://www.tradingview.com/pine-script-docs/concepts/repainting/), [tiempo](https://www.tradingview.com/pine-script-docs/concepts/time/), [alertas](https://www.tradingview.com/pine-script-docs/concepts/alerts/), [librerías](https://www.tradingview.com/pine-script-docs/concepts/libraries/), [estrategias](https://www.tradingview.com/pine-script-docs/concepts/strategies/), [tablas](https://www.tradingview.com/pine-script-docs/visuals/tables/), [líneas y cajas](https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes/).
- Búsquedas web sobre «Alltra»: sin coincidencias de una plataforma de charting con ese nombre; solo resultados genéricos ([cTrader](https://ctrader.com/zh/download), [TradingView review](https://www.stockbrokers.com/review/tools/tradingview), [Altrady](https://www.altrady.com/)).
