# XR Suite — indicadores para la metodología de Xavi Ruyra

`XR_Suite.pine` es un **indicador único de Pine Script v6** que reúne todos los módulos de la propuesta de [docs/indicadores/2026-12-20-analisis-indicadores-xavi-ruyra.md](../docs/indicadores/2026-12-20-analisis-indicadores-xavi-ruyra.md):

| Módulo | Qué hace | Grupo de ajustes |
|---|---|---|
| **XR Time** | Reloj NY con DST, sesión 9:30–11:00, ventana 9:30–10:30, key opens, aviso 9:20, minutos prohibidos (por solape de barra), calendario manual (3 slots), banderas FOMC / Bank Holiday / NFP / CPI / Opex / No News Monday, compuerta `isBlocked` | `2 · Tiempo` |
| **XR Core** | Motor FVG/IFVG (TF del gráfico + 15m/1H/4H/D no repintante), estados intacta → tocada → invertida → rota, calidad del IFVG (opcional; observación NO CONFIRMADA), equilibrium 0.5 manual/auto, CISD 1m residual opcional | `3 · Core` |
| **XR Levels** | Swings BSL/SSL, key levels FVG 15m/1H/4H, NWOG/NDOG, equal/relative equal/LRL (heurístico), PDH/PDL opcional, data highs/lows manuales, vela 10:00, barridos (modo configurable), alto/bajo protegido candidato | `4 · Levels` |
| **XR Risk** | Calculadora de contratos MNQ/NQ/MES/ES, riesgo en $, RR (valida el lado del objetivo), auditor de stop y objetivo, BE candidato, límites diarios manuales, preset editable de cuenta de fondeo (MLL, DLL, consistencia, trailing EOD, payout) | `5 · Risk` |
| **XR Process** | Checklist de descarte de 14 puntos con fricción manual, narrativa, veredicto A+ manual, reto de 30 días | `6 · Process` |
| **XR Trigger** | Gate IFVG 30s–5m, manipulation leg manual, modo de plantilla con ventana orientativa (Judas / Open 10:00 / continuación), TP en FVG sin tocar, CISD opcional. **Entregado desactivado por defecto** | `7 · Trigger` |
| **XR SMT** | Divergencia NQ/ES en pivotes simultáneos (heurístico), checklist manual de true manipulation (4 condiciones), salida SMT proporcional | `8 · SMT` |

**Principio:** modo Discreción. El indicador **no** dibuja flechas, no emite LONG/SHORT y no tiene alertas de entrada. Es contexto, cálculo y checklist.

---

## 1. Cómo instalarlo

1. En TradingView, abre **Pine Editor** → **Nuevo** → **Indicador** (script vacío).
2. Borra el contenido de ejemplo y pega todo `XR_Suite.pine`.
3. Pulsa **Guardar** y luego **Añadir al gráfico**.
4. Recomendado: **NQ1!** o **MNQ1!** (y **ES1!** / **MES1!** en otro gráfico) en **1m** o **5m**. La zona horaria del gráfico da igual: el script trabaja siempre con `America/New_York`.
   - En TF de 5m o superior los minutos y la sesión/ventana se evalúan por **solape de la barra** con el intervalo (9:40–9:45 marca 9:41–9:43); en TF altas (1H/4H) el estado de ventana es aproximado (la compuerta de IFVG exige 30s–5m igualmente). Para exactitud máxima usa 1m.
   - 30s requiere plan Plus o superior; histórico por segundo, Premium o superior.
5. Todos los interruptores están en **Ajustes** (rueda del indicador): no hay botones clicables en el gráfico.

---

## 2. Ajustes que conviene revisar antes de operar

- **Calendario manual (`2 · Tiempo`)**: `Noticia 1/2/3 · tipo`, `hora NY` y `minuto`. El tipo por defecto es «Ninguna». Pine no puede leer Forex Factory; actualiza estos slots cada día.
- **Banderas de día**: `Bank Holiday`, `Opex`, `No News Monday` y `Lockout` son toggles manuales. `Opex` es un ejemplo único observado, no una prohibición universal. `FOMC` y `Bank Holiday` bloquean; `NFP`, `CPI`, `No News Monday` y `Opex` son cautela.
- **Minutos (`2 · Tiempo`)**: `9:41–9:43` activo por defecto. `9:44`, `9:29`, `9:58–9:59`, `10:13–10:14` y `10:58` están desactivados por defecto (tensiones o NO CONFIRMADOS). El modo `Continuación` de `XR Trigger` activa automáticamente 9:58–9:59 y 10:13–10:14.
- **Equilibrium (`3 · Core`)**: por defecto es **Manual**; si dejas los dos precios a 0, cae a **Auto (INFERIDO)** con el rango de las últimas `eqAutoLen` barras. Marca los precios del rango que tú elijas.
- **Core (`3 · Core`)**: `showHTFFVG` es el interruptor maestro de los FVG 15m/1H/4H/D. El FVG diario solo se usa para el contexto del panel (no se dibuja en intradía). `showIFVGQuality` (mecha > cuerpo) está **desactivado por defecto**: es una observación NO CONFIRMADA.
- **Levels (`4 · Levels`)**: `showLRL` y `showProtected` están desactivados por defecto (heurísticos NO CONFIRMADOS). `showEqual` y `showLRL` requieren `showSwings` activo (usan sus pivotes y alimentan también el BE). `equalTolTicks` = 0 (equal exacto al tick; súbelo solo si quieres relative equal) y `equalLookback` separa la ventana de equal de la de LRL. `sweepMode` elige la definición de barrido. La vela 10:00 usa `openHLPct` (umbral INFERIDO) y exige sweep (automático por mínimo/máximo de 10 barras o `sweep10Manual`).
- **Risk (`5 · Risk`)**: pon tu `Cuenta`, tu `Perfil / fase`, tu `Instrumento` y los tres precios (`Entrada`, `Stop`, `Objetivo`). Si usas NQ, la calculadora muestra el equivalente en MNQ (1 NQ = 10 MNQ). El objetivo debe estar en el lado correcto (largo: por encima de la entrada; corto: por debajo); si no, el RR no se calcula.
  - `enforceTradeLimit` (activo por defecto) bloquea con `tradesToday >= 1`; `enforceSlLimit` (desactivado) bloquea con `slToday >= 1` (explícito solo en el plan 25k).
  - `Fondeo`: activa «Mostrar cuadro de cuenta de fondeo» y ajusta balance, pico EOD, MLL, DLL, consistencia, días de payout, etc. El panel muestra piso MLL, distancias, consistencia máxima, retiro máximo (50 % beneficio, con mínimo y máximo) y si el payout es elegible. Es un ejemplo editable de 50k; 25k y Lucid Live se ajustan a mano.
- **Process (`6 · Process`)**: `Veredicto A+ del día` = «No operar» bloquea la compuerta y las alertas. La narrativa se muestra truncada a 80 caracteres.
- **Trigger (`7 · Trigger`)**: el módulo está **desactivado por defecto** (`showTrigger = false`). Actívalo si quieres gate IFVG, alertas de IFVG, TP candidato y CISD. `triggerMode` abre una ventana orientativa (Judas 9:30–9:45 · Open 10:00 10:00–10:15 · Continuación 9:30–10:30); `checkIfvgAge`, `checkDisplacement` (`dispAtrMult`) e `ifvgRecencyMin` son heurísticos y están poco o nada confirmados. `tpExtendHtf` permite TP en 1H/4H (extensión NO CONFIRMADA); por defecto solo 5m/15m.
- **SMT (`8 · SMT`)**: cambia `Símbolo correlacionado` si tu feed usa otro ticker (por ejemplo `CME_MINI:ES1!` o `MES1!`). `showSMTLabels` está desactivado por defecto; las etiquetas se rotulan «heurístico; requiere TM». La divergencia solo compara pivotes confirmados en la misma barra. La salida SMT proyecta el objetivo al correlacionado de forma proporcional (`esTarget = ES_entrada × objetivo / entrada`): usa `esEntryInput` (precio ES en la entrada) o, si es 0, el ES actual al ver el panel; es una aproximación marcada como heurístico INFERIDO.

---

## 3. Qué ves en el gráfico

- **Fondo de sesión/ventana**: azul claro = ventana 9:30–10:30 NY; gris = sesión 9:30–11:00; rojo = minuto prohibido.
- **Líneas verticales** en 9:30, 9:45, 10:00 (naranja), 10:15 y 10:30 NY (solo días de semana).
- **Cajas FVG/IFVG**: verde/rojo = FVG alcista/bajista; al invertirse cambia a naranja/lima con etiqueta `IFVG <TF>` (y `· débil (mecha>cuerpo; heurístico NO CONFIRMADO)` si activas la calidad). Los FVG de 15m/1H/4H se etiquetan como key level/condición; el FVG diario solo se usa para el contexto del panel. Las cajas activas se extienden hasta la última vela; al invertirse o romperse dejan de extenderse.
- **Equilibrium**: línea 0.5 y zonas premium (rojo tenue arriba) / descuento (verde tenue abajo).
- **Niveles**: líneas punteadas de swings BSL/SSL, equal/relative equal, LRL (si lo activas), PDH/PDL opcional, data highs/lows manuales y alto/bajo protegido candidato (si lo activas); al ser barridos se ponen grises y la etiqueta añade «· barrido».
- **Líneas de riesgo**: entrada (azul), stop (rojo discontinuo) y objetivo (verde discontinuo) si rellenas los precios.
- **SMT**: etiquetas en los pivotes donde NQ y ES divergen (pivotes simultáneos; heurístico).
- **Paneles**:
  - `top_right` **Principal** (activo): reloj NY/Madrid, sesión/ventana, próximo key open, minutos, noticias y banderas, estado, contexto FVG D/4H/1H, equilibrium, vela 10:00, IFVG reciente, entorno y guía.
  - `top_left` **Riesgo** (apagado por defecto): cuenta, riesgo, contratos, RR, BE candidato, auditor de stop/objetivo, límites y fondeo.
  - `bottom_right` **Niveles/DOL** (apagado): key levels con liquidez interna (heurística) y candidatos a DOL (sin ranking).
  - `bottom_left` **Proceso** (apagado): las cuatro preguntas, narrativa, escenarios y checklist de 14 puntos (12 manuales + 2 automáticos: 9:41–9:43 y FOMC).
  - `middle_right` **Trigger** (apagado): IFVG reciente, gate, velas hasta invertir, mecha>cuerpo, modo/ventana, leg manual, TP en FVG, vela 10:00 y CISD.
  - `middle_left` **SMT** (apagado): símbolo ES, checklist de true manipulation 4/4, precio en FVG 5m+ y salida SMT.

Los paneles se encienden en `1 · Módulos` (`showRiskPanel`, `showLevelsPanel`, `showProcessPanel`, `showTriggerPanel`, `showSMTPanel`). Son tablas de una columna; si abres varios a la vez pueden solaparse en pantallas pequeñas: se recomienda tener activos el Principal y, como mucho, uno o dos más.

---

## 4. Alertas

Al crear una alerta sobre el indicador, las alertas son **de contexto** y solo se disparan en tiempo real, en barra confirmada:

- Key open (si no está bloqueado), aviso de análisis 9:20 (salvo FOMC, Bank Holiday, lockout o veredicto «No operar») y aviso de minuto prohibido (cualquier toggle activo, incluido 9:29 fuera de sesión).
- IFVG detectado: solo con `XR Trigger` activo, en gráfico de 30s–5m, dentro de la ventana 9:30–10:30, sin bloqueos y con el modo de plantilla en su ventana.
- Toque de key level FVG 15m/1H/4H y barrido de nivel: con `XR Levels` activo, en ventana y sin bloqueos (no requieren `XR Trigger`).

**No existe alerta de entrada.** Las alertas de `alert()` guardan una foto de los ajustes; si cambias de símbolo o de inputs, tendrás que recrearlas.

---

## 5. Límites y notas técnicas

- **Pine v6**: `max_lines_count=500`, `max_boxes_count=500`, `max_labels_count=500`, `max_polylines_count=100`, `max_bars_back=1000`. La suite usa 5 `request.security` (15m, 1H, 4H, D y ES; PDH/PDL se toman del mismo request diario) y 6 `ta.pivothigh/pivotlow`.
- **Cupo de etiquetas**: `maxFvgChart` ≤ 40, `maxFvgHTF` ≤ 40 por TF y `maxLevels` ≤ 80; las etiquetas SMT y CISD se guardan en arrays con cupo (30 y 20) y se borra la más antigua.
- **No repintado**: los FVG HTF se detectan con `expresión[1..3]` + `lookahead_on` sobre velas HTF cerradas y los cambios de estado HTF solo se aplican al cerrar la vela HTF; los FVG del gráfico se crean y actualizan en `barstate.isconfirmed` y no se evalúan en su barra de creación.
- **Sin persistencia**: `var` se reinicia al recargar; los límites diarios, el veredicto A+, el lockout y la cuenta de fondeo son inputs manuales. Pine no lee el bróker ni coloca órdenes.
- **Calendario**: no hay agenda económica nativa; los slots son manuales. `request.economic` no se usa porque no es un calendario.
- **Heurísticos marcados**: prominencia de swings, tolerancia de equal/relative, mínimo de extremos y ventana de LRL, «sin quitar» (runMaxHigh/runMinLow), detección de barrido, open high/low de la vela 10:00, alto/bajo protegido candidato, SMT por pivotes simultáneos, salida SMT proporcional, CISD, velas hasta invertir el IFVG (máx. 3–4), desplazamiento fuerte, TF de la vela 10:00, leg manual y TF mayor con zona en la leg (aproximada) y recencia del IFVG. Todos son inputs o avisos, no verdades.
- **Lo que no está incluido**: journal persistente, backtest/replay automático, cartera de cuentas, Monte Carlo, scanner multiactivo, auto-trading, auto-BE, auto-parciales, puntuaciones de A+ ni generación de señales. Esas piezas necesitan app externa o no deben construirse (ver informe).

---

## 6. Estado de verificación

- Comprobaciones estáticas locales: paréntesis/corchetes/llaves balanceados, indentación múltiplo de 4, sin nombres duplicados, 0 incidencias (`check_pine.py`), identificadores revisados.
- Dos/tres rondas de revisión independiente (sintaxis Pine v6, lógica, fidelidad metodológica y límites/UX): los hallazgos de las rondas 1 y 2 se aplicaron y la ronda 3 comprueba los arreglos finales.
- **Pendiente**: compilar en TradingView (no hay compilador local de Pine). Si aparece cualquier error del compilador, pásalo tal cual y se corrige.

---

## 7. Referencias

- Propuesta y análisis: [docs/indicadores/2026-12-20-analisis-indicadores-xavi-ruyra.md](../docs/indicadores/2026-12-20-analisis-indicadores-xavi-ruyra.md)
- Metodología: `05_METHODOLOGY/00–12`
- Base de conocimiento: `07_KNOWLEDGE_BASE/xavi_ruyra.db`
- Documentación de Pine Script v6: https://www.tradingview.com/pine-script-docs/
