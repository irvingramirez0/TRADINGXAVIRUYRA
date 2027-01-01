# 11 — PREGUNTAS ABIERTAS Y VACÍOS DE INFORMACIÓN

**Estado:** vivo. Se actualiza con cada clase y cada vídeo analizado.
**Última actualización:** 2026-12-01

Este documento existe para **no inventar**. Cada punto es algo que Xavi no ha explicado con suficiente claridad, o que aparece de forma contradictoria, o que solo se puede resolver con material visual que aún no se ha extraído.

**Regla:** mientras una pregunta esté aquí, la respuesta al alumno debe decir "no está confirmado en la metodología documentada", no rellenar con ICT genérico.

---

## 1. Prioridad alta

### 1.1. ¿Cuáles son exactamente los cuatro conceptos?

**Qué sabemos:** en el Día 5 dice que pasó de 9–10 conceptos a **cuatro** y que simplificar le hizo mejorar [ `mBHtx-BfWWg` 06:52]. No los enumera.

**Candidatos inferidos:** liquidez/DOL, FVG/IFVG, PO3/AMD, CISD.

**Por qué importa:** es la columna vertebral de su metodología. Si se confirma la lista, cambia el orden de enseñanza.

**Cómo resolverlo:** buscar en clases posteriores del bootcamp o en vídeos donde los enumere. No asumir la lista.

**Estado:** NO CONFIRMADO.

---

### 1.2. Double SMT

**Qué sabemos (22/10):** al cerrar la explicación de *true manipulation*, Xavi dice: "Cuando tenemos doble SMT se cancela" [ `OdljBowQurk` 06:13; el segmento transcrito cubre 05:42–06:13]. Justo antes explica que solo un SMT se sostiene cuando ambos índices tienen motivos para bajar y que, en ese ejemplo, el ES aún no tiene motivo. Dice que desarrollará el punto en otro vídeo. La frase no especifica qué se cancela ni bajo qué configuración.

**Segundo uso (24/06):** en `VE5H1qX50zA` [04:10–05:44] describe dos SMT: uno en un FVG de 15m y otro en highs barridos. Los llama "doble SMT alineado con el dólar" y dice que le da más fuerza al trade corto. Es un ejemplo concreto; no formula una regla general. En el mismo recap [05:13], plantea que el SMT toca un gap de 15m mientras NQ no, y dice que asume que NQ también lo tocó. Esto documenta una suposición en ese ejemplo; no establece una regla general sobre el toque individual de cada índice.

**Búsqueda (2026-11-01):** revisadas las 158 transcripciones en alcance disponibles entonces y buscadas variantes de "doble/double SMT", "dos SMT" y "se cancela" junto con SMT. Solo aparecen estos dos contextos; la frase de junio continúa en dos segmentos consecutivos del índice. Las otras explicaciones de SMT no definen qué significa la cancelación.

**Actualización (11/11, Día 17):** Xavi cierra la cuestión en la clase de SMT y true manipulation:

> "Mucha gente me va a decir: 'Xavi, explica cuándo una true manipulation no es necesaria o cuándo se anula con una doble SMT'... Me he dado cuenta de que no voy a explicaros esto. ¿Por qué? Porque es algo que no uso... Siempre voy a necesitar la true manipulation para entrar a un trade." — `sTS-iWJvTf0` [20:19–20:51]

También declara que no usa breakaway gaps [21:21]. **Lectura vigente:** el doble SMT no forma parte de su operativa actual y no hay una regla que enseñar. La mención de octubre queda como histórica; el objeto exacto de "se cancela" sigue sin aclararse, pero ya no tiene efecto operativo.

**Por qué importa:** afecta a la validación de la true manipulation y al peso de un doble SMT como confluencia.

**Cómo resolverlo:** ya no es prioritario: la versión vigente es "siempre true manipulation".

**Estado:** EXPLÍCITO que no usa el doble SMT y que siempre exige true manipulation. El objeto de la cancelación de octubre sigue NO CONFIRMADO, pero la regla operativa queda cerrada.

---

### 1.3. "RDRs cortos"

**Qué sabemos:** "Yo no opero reversiones, como sabéis, opero RDRs cortos, así que normalmente lo que hago es quedarme mi trocito del pastel" [ `oP7enoxXpfI` 11:19; el segmento va de 10:54 a 11:26]. Lo opone a las reversiones completas, pero no define el término.

**Por qué importa:** es un término propio que no está definido. No se puede enseñar sin definición.

**Cómo resolverlo:** esperar a una clase o vídeo donde lo defina; no inferir el significado por el contexto.

**Búsqueda realizada (2026-11-01):** rastreadas las 154 transcripciones disponibles en ese momento; solo hay una mención, `oP7enoxXpfI` 11:19. La transcripción automática **sí** recoge "RDRs cortos"; no lo convierte en "inversor value". El "inversor value" de 10:54 es otra frase del mismo segmento, sobre IFVG. La comprobación de audio con Whisper small oye "redes rescortos" por la pronunciación, pero el VTT y el contexto confirman "RDRs cortos". No hay definición.

**Estado:** NO CONFIRMADO en la definición. El término está confirmado; lo que falta es qué significa para él.

---

### 1.4. Stop exacto por setup

**Qué sabemos:** el stop es estructural, al otro lado de la manipulación/swing. Para quien empieza, el Día 26 lo coloca en la mecha de la manipulación, en el extremo que causó el barrido [`fTbf2EX6Cng` 12:03–12:34]. Xavi menciona que un trader avanzado puede acortarlo si el objetivo está muy claro y el movimiento tiene fuerza [`fTbf2EX6Cng` 12:34–13:35], pero la transcripción ASR pierde términos y no hay umbral ni fórmula verificable.

**Evidencia visual nueva:** en la masterclass del 25/09 el stop está en 30.832,75 y la entrada en 30.790,25 (`Imr4TPKUD-c`, frame 0033, 18:24). En el recap del 22/10 el stop está por encima del high del sweep de las 10:00 (`OdljBowQurk`, frame 0020, 07:46). En los ejemplos de break-even, el stop queda al otro lado de la estructura y el BE se coloca en un high/low dentro de un FVG (`5aBdJLMDGJc`, frames 0041 y 0049).

**Preferencia explícita:** en la sesión de backtesting de junio dice que coloca el stop en las **mechas**, no en los cuerpos: "yo tengo probado que me va mejor ir a wicks" (`mCMpxc0NaN4`, 29:29). Reconoce que un stop en el cuerpo habría dado TP en ese ejemplo, pero no lo adopta como regla.

**Por qué importa:** es la parte que más se pregunta un alumno.

**Cómo resolverlo:** seguir extrayendo frames de operaciones y comparar la distancia al swing, al FVG y al sweep. No hay fórmula única.

**Estado:** PARCIALMENTE RESUELTO. EXPLÍCITO el punto de partida para principiantes (mecha de la manipulación); sigue sin confirmarse la regla para acortar el stop con experiencia ni una fórmula general.

**Actualización 2026-12-07:** el Día 39 no fija el punto exacto del stop, pero sí el **riesgo en dólares** (250–300 $ en una cuenta de 25k, ~1 %) y el procedimiento para ajustar los contratos al stop [`cuGGWUk_kZI` 06:27, 16:52–18:27, EXPLÍCITO]. La pregunta del punto exacto sigue abierta; la del tamaño de posición queda resuelta para la primera cuenta. Ver §12.

---

### 1.5. Metodología de Londres

**Qué sabemos:** pasa evaluaciones en Londres y fondeadas en Nueva York [ `ndABd2MECBA` 07:54]. No hay una explicación equivalente a la de Nueva York.

**Evidencia (recap 2026-05-14):** en `8gs6HOHXMsc` opera Londres en largo con low resistance liquidity, bajada lenta con buena estructura, resweep del intermediate low de 1H, FVG de 4H tapeado, all time highs, SMT y rechazo del SP500 en un FVG de 15m. Riesgo 500 $, break-even instantáneo y TP en 1:1,29. Dice que Londres "se mueve más lento, pero igual: busca liquidez e imbalances" y que tiene prohibido, casi siempre, buscar ventas en all time highs.

**Frames del recap:** 729 (setup 5m con FVG y BE), 730 (contexto 4H), 731 (posición, stop y objetivo; RR 1,29), 732 (SMT 4H: NQ tapa el FVG, ES no).

**Por qué importa:** si el alumno quiere aplicar el método en Londres, no hay una explicación equivalente a la de Nueva York.

**Evolución de los niveles de sesión:** en diciembre de 2025 sí marcaba y usaba los highs/lows de Asia y Londres (`vUt2D7S3ss8`, 2025-12-02, 00:31: "lo que vamos a hacer es marcarnos los de las sesiones... London lows, Asia low"); también aparecen en el recap `p6wC7iWh_Ps` (2025-07-28) y en los BIAS de octubre-noviembre de 2025 (frames 724–726). En junio de 2026 declara que ya no los usa y que solo usa highs/lows de 1H y 4H (`1C4dgloDQrY`, 45:51). La versión vigente es la de junio.

**Cómo resolverlo:** buscar más vídeos de sesión de Londres; comparar horarios y manipulación con Nueva York.

**Actualización (22/11, Día 28):** Xavi acota su ventana de Londres a **03:00–05:30 NY** (09:30–11:30 España) y declara que después, hasta la apertura de NY, el mercado está paradito y lo considera baja probabilidad [`CepE5r6rU00` 04:11–05:45]. Acepta que Londres funciona con la misma lógica de liquidez/imbalances, pero exige filtrarlo y testearlo; para el alumno la regla sigue siendo **solo NY AM** [`CepE5r6rU00` 07:18–07:49, 09:54–10:25]. Su uso personal de Londres/Asia con cuentas separadas es una excepción biográfica documentada, no una recomendación [`CepE5r6rU00` 06:16–07:18].

**Estado:** PARCIALMENTE DOCUMENTADO; la lógica, el trade y la ventana vigente de Londres están documentados. Sigue sin haber una secuencia horaria detallada de entradas dentro de Londres equivalente a la de Nueva York. La evolución de los niveles está registrada.

---

## 2. Prioridad media

### 2.1. 5m vs 15m como HTF PD array

**Qué sabemos:**

- En `oP7enoxXpfI` [07:19–07:50]: "Es de 15 para arriba"; el 5m no cuenta para el PO3.
- En `vz4rhIi5Joo` [11:55]: la zona de manipulación del open de las 10:00 puede ser un gap de 5m o más.

**Hipótesis:** son dos usos distintos (soporte estructural vs zona inmediata), pero él no lo reconcilia.

**Cómo resolverlo:** buscar una clase donde lo aclare; si no, mantener la distinción como INFERIDA.

**Estado:** INFERIDO.

---

### 2.2. "Primer IFVG"

**Qué sabemos:** dice "el primer inverse fair value gap que veas" [ `vz4rhIi5Joo` 03:39–04:11]. En los ejemplos, es el primero alineado con el DOL.

**Matiz nuevo:** después de una caída o subida muy fuerte, **no suele coger el primer IFVG**; prefiere que ese primero falle y entrar con un segundo que confirme la dirección [ `mCMpxc0NaN4` 05:45–06:16]. No es una contradicción: es una condición de contexto (desplazamiento fuerte).

**Pregunta residual:** ¿el "primer IFVG" es el primero tras el sweep, el primero en la dirección de la distribución, o el primero que cumple cierre de cuerpo?

**Cómo resolverlo:** frames de los ejemplos; comparar.

**Estado:** PARCIALMENTE RESUELTO; queda la ambigüedad de cuál es "el primero" en cada setup.

---

### 2.3. CISD de 30s vs 1m

**Qué sabemos:**

- En `_drb5sSmQZE` [03:39, 06:14–06:44]: solo 1m, el primero; 15s demasiado ruidoso.
- En `OdljBowQurk` [07:15–07:45]: usa CISD de 30s.
- En `oP7enoxXpfI` [39:20]: usa 15s/30s ocasionalmente.
- En `mCMpxc0NaN4` [07:20, 22:45]: usa IFVG/CISD de 30 segundos como gatillo en la sesión de junio.

**Hipótesis:** el 1m es la base; 30s es una variante avanzada en trades concretos. No hay corrección explícita.

**Cómo resolverlo:** preguntar o esperar una clase que lo aclare.

**Estado:** DISCREPANCIA DE USO, con evidencia repetida de 30s en 2026.

---

### 2.4. Herramienta y configuración del equilibrium (Gann → Fibonacci)

**Qué sabemos (versión antigua):** el 2025-12-27 usaba la **cuadrícula de Gann** para equilibrium [ `AacVWPPYK8Y` 02:19]. En el tramo 02:53–03:17 abre el diálogo "Cuadrícula de Gann" y muestra la pestaña "Estilo". El frame 0037 (03:06) recoge la configuración: niveles de precio `0`, `0.5` y `1`; niveles de tiempo, etiquetas y fondo desactivados. El `0.5` es el equilibrium.

**Qué sabemos (versión vigente del bootcamp):** el Día 2 configura el **retroceso de Fibonacci** [ `3aG0N7aHu4s` 07:51–08:21] y el Día 19 lo usa para dibujar el equilibrium [ `56ES-W1d0xw` 00:35–01:06, 03:11–03:42]. El 0.5 es la línea de equilibrium [05:21–05:52].

**Estado de la herramienta:** RESUELTO. Fibonacci es la herramienta vigente del bootcamp; la cuadrícula de Gann queda como histórica (2025-12).

**Configuración exacta de Fibonacci:** NO CONFIRMADA. Él dice "copiáis estos settings" y se ve en pantalla, pero los valores (niveles activados, colores, opacidades) no están transcritos y no hay frame legible en el corpus. El 0.5 sí está confirmado.

**Uso en HTF:** NO CONFIRMADO. El Día 19 solo ejemplifica en 5m. La regla de "rango completo en HTF" viene de la versión antigua con Gann [ `AacVWPPYK8Y` 07:01, 12:44] y no se ha vuelto a explicar con Fibonacci.

**Qué queda:** extraer un frame legible del Día 2 [07:51–08:21] o del Día 19 [00:35–01:06] para leer la configuración; confirmar el rango en HTF.

**Por qué importa:** sin la configuración exacta, el alumno no puede replicar la herramienta.

**Búsqueda realizada (2026-10-31):** rastreadas las 154 transcripciones disponibles en ese momento; la palabra "Gann" no aparece en ninguna. La evidencia es visual. En 2026-11-13 se comprobó que "Gann" tampoco aparece en las transcripciones del bootcamp.

**Estado:** herramienta RESUELTA; configuración exacta y uso en HTF NO CONFIRMADOS.

---

### 2.5. Porcentajes para cuentas de $25k y $100k

**Qué sabemos:** dice que puso los porcentajes para hacer la conversión [ `ndABd2MECBA` 01:03]. El frame confirma que simula una cuenta de 50.000 $ y que el riesgo de principiante es 500 $ (1%).

**Conversión:** 1% en 25k = 250 $; en 100k = 1.000 $. El 2% intermedio (1.000 $ en 50k) = 500 $ en 25k y 2.000 $ en 100k. El 4% agresivo (2.000 $ en 50k) = 1.000 $ en 25k y 4.000 $ en 100k.

**Estado:** RESUELTO en lo esencial. Los porcentajes son EXPLÍCITOS; la aritmética por tamaño de cuenta es INFERIDA y no cambia la regla.

**Actualización 2026-12-07:** el Día 39 confirma la aritmética con la primera cuenta: 250–300 $ en 25k y 500 $ en 50k [`cuGGWUk_kZI` 06:27, 12:09, EXPLÍCITO]. La conversión deja de ser solo inferida para este caso. Ver §12.

---

### 2.6. Terminología "cuentas con consistencia / sin consistencia"

**Qué sabemos:** la usa para dividir cuentas fondeadas [ `ndABd2MECBA` 08:55]. En el vídeo se mezcla con el requisito de 5 días de $150.

**Pregunta:** ¿"sin consistencia" significa que la prop firm no exige regla de consistencia, o que no la tiene el trader?

**Cómo resolverlo:** frame de la tabla y aclaración posterior.

**Estado:** AMBIGUO.

**Actualización 2026-12-07:** el Día 38 define la consistencia como regla de la prop firm (el día más rentable no puede superar el 40–50 % del profit target) y aclara que las cuentas que él enseña no tienen consistencia en la fase fondeada [`FGQl_qAAn_8` 08:15–09:16, 13:32–14:03, EXPLÍCITO]. La terminología antigua se conserva, pero el mecanismo queda definido. Ver §12.

---

### 2.7. Data highs/lows en días de noticia

**Qué sabemos (filtro previo):** el Día 10 documenta la rutina completa de calendario: Forex Factory en hora de Nueva York y filtrada a USD; FOMC no se opera ni se abre el gráfico; NFP, CPI y lunes sin noticias con cautela; bank holiday = mercado cerrado; nunca operar 3–5 minutos antes del dato [ `j4f8fV13GQM` 02:15–07:02].

**Qué sabemos (uso de los niveles):** los marca en días de CPI/FOMC [ `oP7enoxXpfI` 27:15, 36:08]. En las sesiones de backtesting concreta que en CPI busca siempre el data high o el data low: "los data highs y los data lows se visitan y son fáciles de targetear" [ `3ChwQZ8hRN0` 12:41; también `sKSAh5gky1M` 21:23 y `mCMpxc0NaN4` 23:47].

**Lo que sigue sin explicar:** cómo cambian el bias del día y qué hace si el precio ya se ha desplazado antes de la noticia. Él mismo reconoce que en un caso así ignora el dato y opera el contexto [ `mCMpxc0NaN4` 24:20]. Tampoco explica cómo se combina el margen de 3–5 minutos del Día 10 con las entradas de las 9:41–9:44 cuando el dato es a las 9:45.

**Nota de lectura:** en el Día 10 dice que el CPI "no quiere decir que no pueda operarlo" [02:15], mientras que de FOMC dice que no lo opera [02:45; 05:19]. Son tratamientos distintos; no es una contradicción, pero conviene no uniformar "días de noticia" en una sola regla.

**Cómo resolverlo:** una clase de noticias con gráfico (la anuncia para el propio Día 10, pero el vídeo se limita al calendario).

**Estado:** FILTRO PREVIO DOCUMENTADO; integración en el análisis PARCIAL.

---

### 2.8. Reentrada tras stop

**Qué sabemos:** en la masterclass reentra tras el stop porque el riesgo era bajo y el DOL seguía claro [ `Imr4TPKUD-c` 21:14]. En la sesión de backtesting de junio dice lo contrario como norma: "la verdad normalmente no hago re-entries" [ `mCMpxc0NaN4` 16:29]. No hay un límite numérico.

**Pregunta:** ¿cuántas reentradas permite? ¿Solo una? ¿Solo si el stop fue por manipulación? ¿La diferencia es backtesting vs cuenta real?

**Estado:** TENSIÓN NO RECONCILIADA. La reentrada existe como excepción contextual; la norma declarada es no hacerla.

---

### 2.9. Alcance de la regla "validar el FVG en su temporalidad"

**Qué sabemos:** en el Día 8 dice que si el FVG está marcado en 5 minutos, se mira en 5 minutos; aunque una vela de 1 minuto cierre al otro lado, si la vela de 5 minutos sigue aguantando, el FVG no se considera invertido [ `1McPSXSSR48` 14:20–15:26]. El ejemplo es explícito para 5m frente a 1m.

**Pregunta:** ¿la misma lógica se aplica a 15m, 1H y 4H? ¿Un cierre de 5m invalida un FVG de 15m, o hay que esperar el cierre de 15m? ¿Y un cierre de 1H frente a un FVG de 4H?

**Estado:** PARCIALMENTE RESUELTO. 5m EXPLÍCITO; el resto es INFERIDO, no formulado por él. Registrada como regla 115 en la base. Se resuelve cuando lo explicite en una clase o en un ejemplo visual con otra temporalidad.

---

### 2.10. Cómo se mide la confianza en el sistema

**Qué sabemos:** el Día 9 afirma que el miedo a perder suele venir de no confiar en la estrategia y que la confianza se construye con backtesting, práctica, diario y revisión de entradas [ `WHz8ySmAcnQ` 04:41–05:12]. También dice que "el 99% de la gente no confía en su estrategia" [04:09], cifra retórica sin medición.

**Pregunta:** ¿hay un mínimo objetivo (número de backtest, muestra, racha, win rate) para considerar que ya se confía en el sistema y se puede comprar una evaluación? No lo dice.

**Por qué importa:** es la condición que él pone antes de comprar una cuenta [06:13–07:16]; sin criterio, el alumno no sabe cuándo ha llegado.

**Estado:** NO CONFIRMADO. No inventar un número.

---

## 3. Prioridad baja

### 3.1. Peso del daily frente a 4H

En el 22/10 mira daily, 4H y 1H [ `OdljBowQurk` 01:35–02:06]. En otros vídeos casi no aparece el daily. ¿Es un filtro adicional o solo contexto?

**Estado:** AMBIGUO.

### 3.2. DOL vs daily bias

Él los usa casi como sinónimos [ `Urrb1b2kBso` 00:32], pero a veces el bias es la dirección y el DOL el nivel. ¿Son dos pasos o uno?

**Resuelto en lo esencial (2026-11-21, revisión del Día 21):** en `MQyNBiw-QVo` los separa explícitamente. El **daily bias** es el análisis previo a la apertura para determinar si el día se inclina a compras o ventas [01:37–02:08]; el **DOL** es el alto o bajo concreto que se quiere barrer [02:39]; y la **narrativa** es la integración de bias, DOL y condiciones con el tiempo [03:10–03:42]. Por tanto, no son sinónimos: son tres piezas del mismo análisis. El uso laxo de `Urrb1b2kBso` queda como forma de hablar, no como definición.

**Qué sigue abierto:** cuánto peso relativo tiene cada pieza en la decisión final y qué plantilla exacta considera una narrativa completa.

**Estado:** RESUELTO en la distinción conceptual; NO CONFIRMADO en el peso operativo y la plantilla.

### 3.3. Si el precio toca equilibrium pero no hay FVG

No lo dice. Probablemente no es plus setup, pero no está confirmado.

**Estado:** NO CONFIRMADO.

### 3.4. Límite del stacking

9:30 → 9:45 → 10:00 → 10:15 → 10:30. ¿Hasta qué hora se puede estaquear? No fija un límite exacto.

**Estado:** ABIERTO.

### 3.5. Máximo de trades al día

Normalmente uno. Con riesgo bajo puede reentrar. No hay número fijo.

**Estado:** ABIERTO.

### 3.6. Break-even en Londres

La regla está explicada en Nueva York. No se sabe si cambia en Londres.

**Estado:** VACÍO.

### 3.7. Break-even con CISD de 30s

En la sesión de junio entra con IFVG/CISD de 30s y aun así coloca el break-even en un high/low dentro de un FVG, no en el timeframe de entrada [ `mCMpxc0NaN4` 18:07, 22:45]. Eso sugiere que el criterio es la zona (FVG), no el timeframe del gatillo. La formulación "3m+" de mayo [ `5aBdJLMDGJc`] puede ser un caso concreto, no un umbral general.

**Estado:** PARCIALMENTE DOCUMENTADO; la regla parece ser "high/low dentro de FVG", con el 3m+ como ejemplo.

### 3.8. Rejection blocks

Él los prueba en backtesting y dice que no los operaría en fondeo [ `5aBdJLMDGJc` 19:16–20:18]. No son metodología establecida.

**Estado:** EXPERIMENTAL, EXCLUIDO.

### 3.9. Los "60 días" de práctica

En el Día 7 propone "hacerlo durante 60 días" como periodo para construir la habilidad y buscar la sensación de ejecutar bien [ `GO9GLSF_vLo` 09:30–10:01]. No especifica si es un ciclo formal, qué se revisa al final ni si se reinicia.

**Estado:** ABIERTO. Es una recomendación de práctica, no un protocolo cerrado.

### 3.10. Duración y salida de la fase de gambling

**Qué sabemos:** en el Día 12 dice que la fase de gambling es "obligatoria" y que fue la que más le hizo mejorar, pero que hay que estar "el menos tiempo posible" en ella [ `ZOxEUWwDSoQ` 05:44–06:15].

**Qué falta:** no fija un criterio de salida. No dice si se mide en meses, en número de cuentas quemadas, en consistencia del diario o en un número de trades. Tampoco aclara si considera que él ya salió o si sigue considerándose dentro en algún aspecto.

**Estado:** ABIERTO. No convertir "es obligatorio pasar por ahí" en "hay que gamblear para aprender".

---

### 3.11. Alcance de "todo funciona"

**Qué sabemos:** dice que "orderflow funciona, ICT funciona, soportes y resistencias funciona, ratios negativos funcionan, promediar funciona, todo funciona" [ `ZOxEUWwDSoQ` 08:23].

**Qué falta:** el contexto es una crítica a culpar a la metodología del propio fracaso. No aclara si la frase vale para cualquier ejecución o solo para cualquier metodología aplicada con disciplina. Él mantiene en el mismo corpus la regla de no mezclar metodologías [ `mBHtx-BfWWg` 06:21–06:52], así que la lectura de "todo vale" no está autorizada.

**Estado:** ABIERTO. No usar la frase para justificar mezclar conceptos.

### 3.12. Ego y rachas ganadoras

**Qué sabemos:** el Día 20 define el ego como el exceso de confianza que aparece tras una racha de victorias; la muestra de un mes no es significativa y el win rate tiende a volver al del backtesting [ `ygJya0srm8g` 00:33–03:10]. Su respuesta es mantener el riesgo, no replicar cuentas en exceso, aceptar el día rojo y no encadenar rupturas tras un error humano [04:13–09:56].

**Qué falta:** no fija un umbral de "racha ganadora" (número de wins o periodo), no da un criterio para decidir entre mantener o bajar el riesgo, y no concreta qué es "replicar cuentas en exceso" [ `ygJya0srm8g` 01:06–01:38, 04:13–04:45, 07:21–08:23].

**Estado:** ABIERTO en los tres puntos. La dirección general es EXPLÍCITA; los umbrales son NO CONFIRMADOS.

### 3.13. Journal: campos y límites de la plantilla

El Día 27 detalla campos que Xavi usa (resultado, riesgo, RR, hora, análisis HTF/LTF, checklist, emociones e imágenes) y su revisión diaria, semanal y mensual [`5Nn4woC6xrI` 08:04–15:36, 27:21–31:34]. Dice que la checklist y la plataforma se pueden adaptar; rutina personal es opcional. No define un esquema universal exacto ni un mínimo de capturas por timeframe. Notion es solo la herramienta que él muestra.

**Estado:** PARCIALMENTE RESUELTO. El contenido base está explícito; plantilla exacta y criterios mínimos de imágenes no confirmados.

### 3.15. Umbrales de win rate y RR para fondeo

**Qué sabemos:** el Día 29, al mostrar las analíticas de la herramienta de backtesting, dice que más adelante explicará qué win rate y qué RR medio hay que buscar para estar preparado para cuentas de fondeo [`nxlZJ6abOYA` 25:16]. No da cifras en esta clase.

**Estado:** ABIERTO / NO CONFIRMADO. No mezclar con los ~70–73% históricos ya documentados ni con los resultados de la sesión de ejemplo.

**Actualización 2026-12-07:** el Día 39 da un criterio de preparación, no un win rate: 20 exámenes de 25k con 1 trade/día en NY; 11/20 en ~3 semanas es buen pass rate; 4/20 no; 12–15/20 muy bueno [`cuGGWUk_kZI` 09:34–11:07, EXPLÍCITO]. El win rate real sigue abierto. Ver §12.

---

### 3.14. Narrativa y días de caída fuerte (Día 21)

**Qué sabemos:** el Día 21 define la narrativa como bias + DOL + condiciones y tiempo [`MQyNBiw-QVo` 03:10–03:42], y dice que no opera en un día de caída fuerte con cierres de vela fuertes porque su bias era malo [25:20–25:51]. También advierte de no operar contra el high time frame por una vela grande de temporalidad baja [13:11–13:42].

**Qué falta:** no da una plantilla cerrada de narrativa ni un umbral medible para "caída fuerte" (tamaño de vela, número de cierres, temporalidad). Tampoco aclara si el filtro de dirección admite excepciones discrecionales documentadas.

**Estado:** EXPLÍCITO el principio; NO CONFIRMADOS los umbrales y la plantilla.

---

## 4. Vacíos de investigación

### 4.1. Vídeos analizados y pendientes

**Analizados:** 54 operaciones entre 2025-07-28 y 2026-10-22. Incluyen los 20 recaps importados (`P6ynwaPPYyM`, `Z9sNILuKloE`, `l40gEnKTo9U`, `AbSgEoCRVVs`, `p16KlZS3bn8`, `1F6dUAdArfI`, `3M-XANgDt5I`, `ukGn5HTsa8E`, `PQD0dAH-8eQ`, `UtarQMiPE0U`, `gXDRr4BWATY`, `VE5H1qX50zA`, `NN7VPjMohN8`, `OjnjLFtoS7Y`, `8gs6HOHXMsc`, `b2H3Q3dQhi8`, `BWINgBUEySM`, `dYZkhKMh3Rk`, `c6I3JRhEwiU`, `ffpwhTQ6o18`), los cinco vídeos con trade (`6FkSzKDvlX0`, `F3anMVV-VlI`, `Imr4TPKUD-c`, `OdljBowQurk`, `Dfx9SQYerVQ`), dos pérdidas de 2025 (`p6wC7iWh_Ps`, -1.019 $; `YB4bOf9F3sk`, -800 $), el Lote 1 de recaps (`rnyuxJVdTJ8`, `579RkuLzgPQ` con dos días, `D7WNBTnYHRA`, `dFiHdtJlRzs`, `Wsm-zoWywEM`), el Lote 2 (`LVlCPycED8c`, `B3zNsJ9LdVA`, `xFKKj-ytJNI`, `7sDT-DDlQDY` con dos trades y `UBpp2tFKKhw`), el Lote 3 (`vgyjJ31jqTE`, `ATh5cTpfgno`, `kJoC4Ee4Uo4`, `8pAesspC0O8`; los días sin operar `Xm703PRBm5w` y `DtyyTEaS-Pk` se documentan aparte), el Lote 4 (`hisdBc9mGQ4`, `dRZjEy2G01Y`, `yn4aN102x-0`, `6oO3C86Iv2E`, `cRBxHDYOmTI`), el Lote 5 (`8tXtRvwCNeg`, `yXAOnRdPrcY`, `1vOsHU0k_ms`, `UNBxdyHQZWg`) y el Lote 6 (`XgVeRJ285G0`, `hdPsie7oJT0`).

**Analizados a nivel de transcripción y con fotogramas:** las tres sesiones de backtesting (`sKSAh5gky1M`, `3ChwQZ8hRN0`, `mCMpxc0NaN4`) están resumidas en `04_ANALYSIS/backtesting_sessions.md`, con reglas y timestamps. Se han extraído y anotado fotogramas de los momentos clave (LRL, dos pérdidas, primer IFVG, construcción de condiciones, stop en mechas, break-even en FVG, día de muchas mechas, criterios A+, "si se piensa") y de la racha de 14 TP (`Dfx9SQYerVQ`: SMT en ATH, break-even por payout, recorrido posterior). La sesión de backtesting del 2026-12-11 (`dqls2omtc40`) se añadió el 2026-12-19 en `04_ANALYSIS/backtesting_sessions.md` §10, analizada por transcripción y sin fotogramas.

**Pendientes:**

- Bootcamp: **Días 1–29 analizados.** Día 21 (`MQyNBiw-QVo`, 2026-11-15, “Daily bias + DOL”): 62 segmentos, revisado el 2026-11-21. Días 22–27 revisados completos: Día 22 Confía en ti (`RHPEmfRGkw8`), Día 23 Manipulation legs (`JO1xDEW2Lhg`), Día 24 Perder es normal (`9QkzkdspTko`), Día 25 Condiciones + Sponsorship (`E3uwP18EYWI`), Día 26 TP, SL y RR (`fTbf2EX6Cng`) y Día 27 Journal (`5Nn4woC6xrI`). Días 28 (`CepE5r6rU00`, Sesiones) y 29 (`nxlZJ6abOYA`, Backtesting integrado) revisados completos el 2026-11-23. Días 8–20 también tienen transcripciones revisadas, salvo fotogramas que se indican aparte.
- Fotogramas de los momentos que solo se explican de palabra: FOMC, noticia de las 10:00, reentries y CPI.
- Entrada, stop y TP exactos de `Dfx9SQYerVQ`: no se verbalizan en el recap.
- Transcripciones recuperadas con Whisper: `XgVeRJ285G0` (66 segmentos), `hdPsie7oJT0` (23) y `bliFVmoG6IQ` (50). Los términos dudosos de `bliFVmoG6IQ` se conservan marcados en su transcript. Pendiente metodológico: revisar el Bootcamp Día 21 (`MQyNBiw-QVo`); su transcripción limpia ya está generada, pero no se ha extraído ni contrastado aquí.
- Recaps antiguos (2025) transcritos pero sin análisis visual: `p6wC7iWh_Ps` y `YB4bOf9F3sk` ya están en la tabla de operaciones y cuentan con fotogramas anotados; el resto sigue pendiente de muestreo.

**Consecuencia:** la reconstrucción cubre febrero–octubre de 2026 e incluye las sesiones de backtesting y la racha de 14 TP a nivel de discurso, pero no todas con evidencia visual.

### 4.2. Frames

**Estado a 2026-12-07:** 1.456 fotogramas extraídos de 138 vídeos; 129 anotados manualmente; 136 de 624 evidencias enlazadas a un fotograma. Las 488 restantes son evidencia de transcripción, sin imagen asociada; muchas pertenecen a las clases de noviembre-diciembre, que se han analizado por transcripción y aún no tienen muestreo visual.

**Vídeos con fotogramas:** `7HOAf7vHMqU`, `3aG0N7aHu4s`, `SuRgJd8ONIc`, `u-fG6bYvK7k`, `AacVWPPYK8Y`, `OdljBowQurk`, `oP7enoxXpfI`, `vz4rhIi5Joo`, `_drb5sSmQZE`, `Imr4TPKUD-c`, `5aBdJLMDGJc`, `sKSAh5gky1M`, `mCMpxc0NaN4`, `3ChwQZ8hRN0`, `Dfx9SQYerVQ`, `PzkT4SC47Jo`, `1C4dgloDQrY`, `p6wC7iWh_Ps`, `YB4bOf9F3sk`, `DbWKWSy5ycY`, `rhWKoE6H5LU`, `FjOU3YeVW4E`, `TxoOh3MFdO0`, `gNsZXb8j1So`, `8gs6HOHXMsc`, `rnyuxJVdTJ8`, `579RkuLzgPQ`, `D7WNBTnYHRA`, `dFiHdtJlRzs`, `Wsm-zoWywEM`, `LVlCPycED8c`, `B3zNsJ9LdVA`, `xFKKj-ytJNI`, `7sDT-DDlQDY`, `UBpp2tFKKhw`, `Xm703PRBm5w`, `vgyjJ31jqTE`, `ATh5cTpfgno`, `kJoC4Ee4Uo4`, `8pAesspC0O8`, `DtyyTEaS-Pk`, `hisdBc9mGQ4`, `dRZjEy2G01Y`, `yn4aN102x-0`, `6oO3C86Iv2E`, `cRBxHDYOmTI`, `8tXtRvwCNeg`, `yXAOnRdPrcY`, `1vOsHU0k_ms`, `UNBxdyHQZWg`, `XgVeRJ285G0`, `hdPsie7oJT0`.

**Ya se puede verificar:** la configuración de TradingView (fondo, colores, herramientas, ausencia de volumen), dónde marca highs/lows, stops y targets de operaciones concretas, la herramienta de Gann, los tickets de posición, la pantalla dividida NQ/ES, los ejemplos de las sesiones de backtesting y cinco BIAS diarios de 2025 con niveles de sesión, NWOG, SMT y FVG.

**Falta:** el nombre de la plantilla de la cuadrícula de Gann, la tabla de riesgo intermedio/agresivo, la secuencia horaria de Londres vigente y la mayoría de los recaps.

### 4.3. Audio

No se ha analizado el audio por separado del transcript. La alineación se hace con transcript + fotogramas anotados. No hay detección automática de eventos sonoros. Para las clases con gráficos, el transcript solo no basta.

### 4.4. Bootcamp syllabus

Se conocen los títulos de los Días 1–18. Cronología reciente: Día 7 "Prisa" (psicología), Día 8 "FVG's", Día 9 "Miedo" (psicología), Día 10 "Noticias", Día 11 "Liquidez pt2", Día 12 "Gambling" (psicología), Día 13 "IFVG", Día 14 "Revenge Trading" (psicología), Día 15 "Key Levels", Día 16 "Check-in" (psicología), Día 17 "SMT's y True Manipulation", Día 18 "FOMO" (psicología).

**Anuncio del Día 9 sobre el orden siguiente:** "Os voy a grabar ahora un vídeo de noticias, que es lo que vamos a ver mañana, y después ya tendremos otro de psicología y luego ya liquidez parte dos" [ `WHz8ySmAcnQ` 07:47]. Es decir, el orden previsto es noticias → psicología → liquidez pt2. El Día 10 cumple el primer paso.

El Día 11 se salta el orden que él mismo había anunciado: iba a tocar psicología, pero decide hacer liquidez pt2 para no perder el hilo [ `OtYATAfCfRA` 00:02]. Anuncia para el siguiente episodio **inverse fair value gap y CISD**, y después: dirección del día, confirmaciones de entrada, más psicología, la estrategia completa y cuentas de fondeo [17:40–18:11].

El Día 12 tampoco cumple ese anuncio: es un episodio de psicología sobre el gambling [ `ZOxEUWwDSoQ` 00:03]. No anuncia el tema del episodio siguiente. Persiste la pregunta de cuándo llegarán IFVG y CISD.

No se sabe cuántas clases serán.

---

## 5. Contradicciones documentadas

| Tema | Versión A | Versión B | Estado |
|---|---|---|---|
| Horario | 9:30–11:00 (`Urrb1b2kBso`, 2025-12) | 9:30–10:30 (`vz4rhIi5Joo`, 2026-08) | Corregido; B vigente |
| Riesgo agresivo | $1.000–1.500 (`L-gy9cAIvjc`, 2026-03) | $1.000 = 2% (`ndABd2MECBA`, 2026-07) | Precisado; B vigente |
| CISD | Solo 1m (`_drb5sSmQZE`, 2026-08) | 30s en el recap (`OdljBowQurk`, 2026-10) y en backtesting (`mCMpxc0NaN4`, 2026-06) | Discrepancia de uso |
| Reentries | "Normalmente no hago re-entries" (`mCMpxc0NaN4`, 2026-06) | Reentry tras stop con riesgo bajo y DOL claro (`Imr4TPKUD-c`, 2026-09) | Norma vs excepción; no reconciliado |
| PD array | 15m+ para PO3 (`oP7enoxXpfI`, 2026-10) | 5m+ para la zona de manipulación (`vz4rhIi5Joo`, 2026-08) | Posible doble uso; no reconciliado |
| Win rate | 70–73% normal (`5aBdJLMDGJc`) | 75% en un backtest (`oP7enoxXpfI`); 86% en muestra pequeña (`5aBdJLMDGJc`); 95% en un trade (`OdljBowQurk`) | Cifras contextuales; no comparables |
| All time highs | "Tengo prohibido, casi siempre, buscar ventas en all time highs" (`8gs6HOHXMsc`, 2026-05) | Short en el high del día tras el sweep (`OdljBowQurk`, 2026-10) | Tensión no reconciliada; depende del contexto y del DOL |
| Backtesting mínimo | "Mínimo un año de datos backtesteados" (Día 36, `6SluhjnRTw8`, 2026-12-04) | "Mínimo que tengas 2 años de backtesting a ese plan" (`fSQbP8vxoKk`, 2026-12-17) | Tensión no reconciliada; ver §14 |
| True manipulation | "Siempre voy a necesitar la true manipulation para entrar" (Día 17, `sTS-iWJvTf0`, 2026-11-11) | "Cuando lo tengo clarísimo, no necesito true manipulation" (`dqls2omtc40`, 2026-12-11) | Tensión no reconciliada; ver §14 |
| Break-even | Break-even en high/low dentro de FVG/gap de 3m+ o zona de conflicto (`5aBdJLMDGJc`, Día 26) | Sube el stop a +300 $ defendiendo un FVG de 2m (`zRq1paZfyfo`); no mueve a BE si el stop está protegido y hay LRL (`dqls2omtc40`) | Tensión no reconciliada; ver §14 |

**Regla:** conservar ambas versiones; no borrar la anterior; indicar cuál es la vigente.

---

## 6. Cómo se cierra una pregunta

1. Se encuentra una fuente nueva (clase, vídeo, frame).
2. Se cita con video ID y timestamp.
3. Se actualiza el documento de metodología correspondiente.
4. Se registra el cambio en `10_EVOLUCION.md`.
5. Se elimina la pregunta de este documento o se marca como resuelta.
6. Se actualiza la base de datos (`changes`).

**No se cierra una pregunta por inferencia propia.** Solo por evidencia de Xavi.

---

## 7. Preguntas que el alumno probablemente hará

Estas no son vacíos de la metodología, sino dudas previsibles. La respuesta debe basarse en lo documentado:

- "¿Qué indicadores usa?" → Ninguno convencional; quita volumen; usa herramientas de dibujo y cuadrícula de Gann.
- "¿Cuál es su win rate?" → ~70–73% según él; las cifras mayores son muestras pequeñas o ejemplos concretos.
- "¿Cuánto riesgo por trade?" → Depende de la fase; 1% principiante, 2% intermedio en evaluación, 4% en cuentas sin consistencia con protección.
- "¿Opera Londres?" → Sí; pasa evaluaciones en Londres y tiene al menos un recap ganador en esa sesión (`8gs6HOHXMsc`). Su explicación principal, con horarios y secuencia, es Nueva York.
- "¿Cuántos trades al día?" → Normalmente uno.
- "¿Qué instrumento?" → NQ; MNQ para principiantes; ES/MES como correlación.
- "¿Qué temporalidades?" → 4H/1H para contexto; 15m/5m/3m para zona; 1m/30s para entrada.
- "¿Usa order flow?" → No.
- "¿Usa volumen?" → No.
- "¿Qué es el DOL?" → High/low relevante dentro de un FVG/PD array.
- "¿Qué es un PD array?" → Para él, un FVG.

---

## 8. Actualización 2026-12-01 — bootcamp Días 30–32

Ninguna de las preguntas antiguas se cierra por completo con estas tres clases. Se registran las precisiones y las nuevas dudas; todas llevan `video_id` y timestamp.

**Precisiones parciales (siguen abiertas):**

- **5m vs 15m (§2.1):** para la *manipulación* dice "de 5 o 15 minutos para arriba, preferiblemente 15… de 5 minutos a 4 horas" [`bA8NOWbfI-o` 09:39, EXPLÍCITO]. No resuelve la distinción entre key level, condición y zona de manipulación. El Día 31 llama key levels a gaps "de 15 minutos, 1 hora, 4 horas, diarios, lo que sea" [`HVfXYhjkIzw` 01:34, EXPLÍCITO] y usa un gap de 5m como condición [14:32]. Sigue abierto.
- **Stop exacto (§1.4):** filtro nuevo "nunca quieres tener un FVG en tu SL" [`nn0byvt-TEU` 02:36–03:08, 05:13, EXPLÍCITO]. No fija el punto exacto del stop. Parcialmente resuelto.
- **RDRs cortos (§1.3):** paráfrasis "nosotros vamos a RR cortos… nos interesa estar en un trade el mínimo tiempo posible" [`nn0byvt-TEU` 01:05, EXPLÍCITO]. No da la definición canónica del término. Sigue NO CONFIRMADO.
- **Equilibrium en continuación (§3.3):** "normalmente… te gustaría que toque el rango de equilibrium… y que esté alineado como un FVG" [`nn0byvt-TEU` 02:05, EXPLÍCITO como preferencia]. El matiz "normalmente" impide cerrarlo como requisito absoluto.
- **Umbrales win rate/RR (§3.15):** "porcentaje de acierto altísimo… pero aparecen menos" y "no hay un 100% de win rate en nada" [`nn0byvt-TEU` 00:33–05:13, EXPLÍCITO]. Sin cifra. Sigue abierto.
- **Límite del stacking (§3.4):** secuencia canónica 9:30 → 9:45 → 10:00 → 10:15 → 10:30 y "después de esto ya no opero" [`bA8NOWbfI-o` 07:02–07:33, EXPLÍCITO]. Sigue sin límite interno dentro de 10:30.
- **Primer IFVG / CISD 30s (§2.2, §2.3):** el Día 31 confirma IFVG de 30s/1m en Judas [05:13–06:15], pero no menciona CISD; el Día 32 no lo menciona. Siguen abiertas.

**Preguntas nuevas:**

1. **Los "cinco escenarios posibles" del PO3** [`bA8NOWbfI-o` 10:11, EXPLÍCITA la frase]: ¿son las cinco aperturas de 15m o cinco configuraciones de AMD? **NO CONFIRMADO**.
2. **Anclaje del descuento:** open de 9:30/9:45/10 [`bA8NOWbfI-o` 19:31, 37:33, EXPLÍCITO] frente a Fibonacci 0.5. **INFERIDO** que son complementarios; Xavi no los relaciona. **NO CONFIRMADO**.
3. **Ventana de los "primeros siete, ocho minutos"** de cada vela de 15m [`bA8NOWbfI-o` 14:17]: admite que "depende un poco de la situación" [14:49]. ¿Criterio objetivo? **NO CONFIRMADO**.
4. **10:58:** aparece como hora de no entrada [`bA8NOWbfI-o` 39:14, EXPLÍCITO] después de haber dicho "después de 10:30 ya no opero" [07:33]. ¿Contradicción o enumeración retórica? **NO CONFIRMADO**.
5. **Criterio 30s vs 1m en Judas:** "metiéndole horas al backtesting y viendo 1000 judas swings" [`HVfXYhjkIzw` 05:45, EXPLÍCITO]. Sin umbral medible. **NO CONFIRMADO**.
6. **¿La excepción de inversión baja se aplica solo a Judas?** Dice "es el único caso" [`HVfXYhjkIzw` 06:15, EXPLÍCITO], pero no aclara si alcanza al PO3 de 9:45/10:00. **NO CONFIRMADO**.
7. **3m en continuaciones:** "nunca de 3 minutos" en junio [`1C4dgloDQrY` 34:27] frente a inversores de 2m/3m en noviembre [`nn0byvt-TEU` 20:59, 33:20]. **TENSIÓN NO RECONCILIADA**; INFERIDO que una cosa es la continuación y otra el gatillo.
8. **Hora de salida en continuaciones:** se retira a las ~11:00 en dos ejemplos [`nn0byvt-TEU` 10:52, 17:24, EXPLÍCITO en el ejemplo]. ¿Regla general? **NO CONFIRMADO**.
9. **Video de la bio sobre reversiones de las 10** [`bA8NOWbfI-o` 21:04, 38:04]: no identificado en el corpus. **NO CONFIRMADO**.


---

## 9. Actualización 2026-12-01 — bootcamp Día 33 (`4UNnRvOSE30`)

Ninguna pregunta antigua se cierra por inferencia. Se registran precisiones parciales y una duda nueva.

**Precisiones parciales (siguen abiertas):**

- **RR y acierto (§3.15):** "A mí no me interesa un movimiento de 1000 puntos porque quiero tener un porcentaje de acierto alto" [`4UNnRvOSE30` 02:38, EXPLÍCITO] y 1:1 como ejemplo [11:27]. Sin cifra nueva; sigue abierto.
- **Stop exacto (§1.4):** sigue sin punto exacto; en el Día 33 dice "vamos a ponerlo en la mecha del rango" [11:27, EXPLÍCITO], sin detallar margen.
- **Criterio 30s vs 1m (§2.2):** Día 33 usa inversores de 30 segundos como gatillo en ejemplos [16:42, 17:50, EXPLÍCITO], sin comparar con 1m. Sigue NO CONFIRMADO.
- **Horas de no entrada (§8):** se añaden 9:43, 9:58 y 10:13 como minutos de manipulación en los que no entraría [`4UNnRvOSE30` 06:46, EXPLÍCITO]. No contradicen la ventana 09:30–10:30; son ejemplos dentro de ella.

**Preguntas nuevas:**

1. **Nombre canónico del sistema:** el título dice "Mech Model" pero en la clase dice "MC Models" [00:02] y "MAC model" [00:34]. **NO CONFIRMADO**; se documenta como `Mech/MC Model` y se conservan las variantes.
2. **Elección del FVG objetivo:** prioriza el más cercano sin tocar, pero no da una regla métrica para elegir entre 5m/15m/30s/1h cuando hay varios [09:22–10:25, 15:40–16:11]. **NO CONFIRMADO**.
3. **SP500 vs Nasdaq:** "dependiendo del contexto decidiremos si entrar o no" [08:51, EXPLÍCITO]; no enumera los contextos válidos. **NO CONFIRMADO**.
4. **Reversión de las 10:** anuncia un vídeo futuro sobre "reversiones de las 10" [00:02, EXPLÍCITO]. Sin contenido en el corpus todavía. **NO CONFIRMADO**.

---

## 10. Actualización 2026-12-04 — bootcamp Días 34–36 (`QXdfdN2QMbI`, `edF6Tay8FrY`, `6SluhjnRTw8`)

El Día 34 **resuelve la pregunta sobre la reversión de las 10** que quedó abierta el 2026-12-01: hay clase específica y definición. El resto de preguntas antiguas siguen abiertas; se registran precisiones parciales y dudas nuevas.

**Preguntas que se cierran o se precisan:**

- **Reversión de las 10 (§9.4):** cerrada como contenido impartido. Definición: cambio completo de tendencia, normalmente a las 10:00, con liquidez a favor [`QXdfdN2QMbI` 01:04–01:35, EXPLÍCITO]. No es obligatoria: "no siempre que sean las 10 vas a decir, ahora se va a girar el precio" [04:09–04:42, EXPLÍCITO]. **Queda abierta** la tasa de acierto de la reversión frente a la continuación: no da cifras.
- **Stop exacto (§1.4):** el Día 34 añade el marco AR/BR —stop en alta resistencia (alto protegido), TP en baja resistencia— pero no un margen numérico [`QXdfdN2QMbI` 03:09–03:39, EXPLÍCITO]. Sigue abierto el punto exacto.
- **Horas de no entrada (§8):** el Día 35 opera a las 9:36–9:37 y a las 9:44 en ejemplos, con resultados mixtos; no añade una prohibición nueva ni deroga la ventana 09:30–10:30 [`edF6Tay8FrY` 10:24, 16:54–17:56, OBSERVADO]. Sigue abierto el estatus de 9:44.
- **Criterio 30s vs 1m (§2.2):** el Día 35 usa 30s y 1m en ejemplos y una inversión de 3m como temporalidad más alta de la leg, sin dar un criterio de elección [`edF6Tay8FrY` 09:22, 13:38–14:09, EXPLÍCITO]. Sigue NO CONFIRMADO.
- **RR y acierto (§3.15):** el Día 36 fija para el alumno RR 1:1–1:1,5 y acierto >65 % (70 % mejor) [`6SluhjnRTw8` 10:37–11:38, EXPLÍCITO]. Esto **precisa el objetivo de aprendizaje**, pero no confirma el win rate real de Xavi; el 70 % de la sesión de backtesting es una muestra de 9 trades que él mismo llama insignificante [`edF6Tay8FrY` 31:18, EXPLÍCITO]. Se conserva la distinción entre objetivo del alumno y métrica del sistema.

**Preguntas nuevas:**

1. **Criterio para distinguir "reversión" de "continuación" en las 10:** exige narrativa, HTF, liquidez y SMT, pero no da una regla mecánica ni un checklist cerrado [`QXdfdN2QMbI` 04:42–05:44, EXPLÍCITO]. **NO CONFIRMADO**.
2. **"AR y B" / "BR":** la transcripción automática escribe "AR y B" en la frase del stop; la explicación inmediata dice alta resistencia y baja resistencia [03:09–03:39]. ¿Son exactamente las siglas que usa o un artefacto del ASR? **NO CONFIRMADO**.
3. **Criterio métrico del alto protegido:** da tres vías de identificación, pero la selección final se aprende "con muchas prácticas y muchas horas de backtesting" [`QXdfdN2QMbI` 04:09, EXPLÍCITO]. Sin umbral. **NO CONFIRMADO**.
4. **Alcance de "true manipulation":** el Día 35 exige que el S&P 500 haya quitado el bajo y esté dentro de un gap de 5m/15m [`edF6Tay8FrY` 24:10–26:36, EXPLÍCITO]. No aclara si vale cualquier gap o solo los alineados con la narrativa, ni si el requisito se invierte para compras. **NO CONFIRMADO**.
5. **"A Plus Setups":** usa el término para "setups de alta calidad" [`edF6Tay8FrY` 21:02, EXPLÍCITO], pero no define los criterios que lo convierten en A+. **NO CONFIRMADO**.
6. **Nueve años de backtesting:** afirma tener "9 años de data backtesteados" [`6SluhjnRTw8` 11:38, EXPLÍCITO]. No hay forma de verificarlo con el corpus; se registra como afirmación personal. **NO CONFIRMADO**.
7. **Empresa de fondeo y tamaño inicial:** dice que la primera evaluación será "probablemente" de 25.000 $ y menciona Lucid [`6SluhjnRTw8` 13:10–14:13, EXPLÍCITO/ORIENTATIVO]. No fija una regla definitiva de tamaño. **NO CONFIRMADO**.
8. **Parciales progresivos:** el Día 35 muestra +500 $ y +1.000 $ como ejemplo, sin una secuencia fija ni un criterio objetivo para asegurar [`edF6Tay8FrY` 14:40–15:43, EXPLÍCITO en el principio]. **NO CONFIRMADO** como regla general.

---

## 11. Actualización 2026-12-05 — bootcamp Día 37 (`eoUPglbL4Ss`)

El Día 37 es psicología y no cierra ninguna pregunta técnica. Se registran las precisiones y las dudas nuevas.

**Precisiones (siguen abiertas):**

- **Prisa / plazo:** el Día 37 añade "eliminar el querer hacerlo rápido" y un mínimo orientativo de 1–2 años [`eoUPglbL4Ss` 04:08–05:09, EXPLÍCITO]. No fija hitos ni criterios de paso; sigue abierto.
- **Validación de la estrategia:** refuerza el backtesting propio frente a opiniones y exposes [`eoUPglbL4Ss` 05:09–07:44, EXPLÍCITO]. No cambia la regla del Día 12.

**Preguntas nuevas:**

1. **El "1 %":** ¿es una estimación retórica o un dato? No da fuente ni criterio de pertenencia [`eoUPglbL4Ss` 09:18–10:27]. **NO CONFIRMADO.**
2. **Plazo mínimo de 1–2 años:** ¿qué hitos permiten pasar de backtesting a demo/evaluación? No lo concreta [`eoUPglbL4Ss` 04:08–05:09]. **NO CONFIRMADO.**
3. **"Main character" / confianza:** ¿tiene alguna traducción operativa (riesgo, frecuencia, selección)? No la da [`eoUPglbL4Ss` 08:46–09:18]. **NO CONFIRMADO.**
4. **Gestión de riesgo y cuentas de fondeo:** anunciadas para los siguientes vídeos [`eoUPglbL4Ss` 00:32–01:03]. Pueden cerrar §1.4 (stop exacto) y concretar el proceso de evaluación de las cuentas de fondeo. **PENDIENTE.**

---

## 12. Actualización 2026-12-07 — bootcamp Días 38–39 (`FGQl_qAAn_8`, `cuGGWUk_kZI`)

Los Días 38 y 39 cierran buena parte del bloque de cuentas de fondeo y gestión de riesgo. No cierran las preguntas técnicas de entrada (stop exacto, 30s vs 1m, RDRs), pero sí resuelven el proceso de evaluación, el payout y el tamaño de la primera cuenta.

**Preguntas que se cierran o se precisan:**

- **Porcentajes para 25k (§2.5):** el Día 39 hace explícito el 1 % en 25k: 250–300 $ por trade, y la proporción para 50k: 500 $ [`cuGGWUk_kZI` 05:14–06:27, 12:09, EXPLÍCITO]. La conversión aritmética que estaba marcada como INFERIDA queda confirmada por Xavi para la primera cuenta. **RESUELTO en lo esencial.**
- **"Cuentas con consistencia / sin consistencia" (§2.6):** el Día 38 define la consistencia como regla de la prop firm: el día más rentable no puede superar el 40–50 % del profit target [`FGQl_qAAn_8` 08:15–09:16, EXPLÍCITO]. Aclara que las cuentas que él enseña no tienen consistencia en la fase fondeada [13:32–14:03]. La terminología antigua se conserva, pero el mecanismo queda definido. **PARCIALMENTE RESUELTO.**
- **Umbrales de win rate y RR para fondeo (§3.15):** el Día 39 no da un win rate, pero sí un criterio de preparación: 20 exámenes de 25k con 1 trade/día en NY; 11/20 en ~3 semanas es buen pass rate; 4/20 no; 12–15/20 muy bueno [`cuGGWUk_kZI` 09:34–11:07, EXPLÍCITO]. Es un criterio de proceso, no una métrica de win rate. **PRECISADO; el win rate real sigue abierto.**
- **Stop exacto (§1.4):** el Día 39 no fija el punto exacto del stop; fija el **riesgo en dólares** (250–300 $ en 25k) y el procedimiento para ajustar contratos [`cuGGWUk_kZI` 06:27, 16:52–18:27, EXPLÍCITO]. La pregunta del punto exacto sigue abierta.
- **Empresa y tamaño inicial (§10.7):** el Día 38 recomienda Lucid Trading, 25k Flex ~48 €, con 600 $ de loss limit y 40 % de consistencia; Topstep 50k como alternativa [`FGQl_qAAn_8` 21:21–33:47, EXPLÍCITO]. La primera evaluación deja de ser "probablemente 25k" y pasa a ser una recomendación concreta. **RESUELTO en lo esencial; el nombre exacto de la firma y la relación con "FundedNext" quedan NO CONFIRMADOS por ASR.**
- **Proceso de payout:** el Día 38 detalla 5 días de 150 $, mínimo 500 $, 50 % del beneficio, 90/10 y máximo 2.000 $ para la 50k [`FGQl_qAAn_8` 14:34–17:44, EXPLÍCITO]; el Día 39 añade 5 días de 100 $ para la 25k [`cuGGWUk_kZI` 09:03, EXPLÍCITO]. **RESUELTO para las cuentas que él enseña.**

**Preguntas nuevas:**

1. **Nombre exacto de la firma y la plataforma:** la transcripción dice "Lusit", "Lucie", "Funded Next" y "UProfit"; la descripción del vídeo dice LUCID y el código es RUYRA. ¿Lucid es la firma y FundedNext la plataforma, o son dos firmas distintas? **NO CONFIRMADO.**
2. **"Buen trader pasa en 2-3 días" vs "no en menos de una semana":** la frase del Día 39 [01:35–02:07] queda contradictoria por el ASR. ¿Cuál es el plazo que considera normal? **NO CONFIRMADO.**
3. **Target y pérdida máxima de la 25k:** 1.250 $ y 1.000 $ se leen de una captura [`cuGGWUk_kZI` 05:46]. ¿Son las reglas exactas de la 25k Flex o un ejemplo de configuración? **OBSERVADO; falta frame.**
4. **Consistencia 40 % vs 50 %:** recomienda la del 40 % por ser más barata [`FGQl_qAAn_8` 29:37–30:09], pero no explica si cambia el payout o solo el precio. **NO CONFIRMADO.**
5. **DLL de la 25k:** el Día 38 dice 600 $ para la configuración de 25k [29:37] y 1.200 $ para la 50k [07:15]; ¿es proporcional al tamaño? **NO CONFIRMADO.**
6. **Payout de la 25k:** el Día 39 dice 5 días de 100 $ o más [09:03], pero el Día 38 solo detalla los 150 $ de la 50k [14:34]. ¿El mínimo de retiro y el máximo payout de la 25k son la mitad que los de la 50k? **NO CONFIRMADO.**
7. **Escalado después del primer payout:** recomienda 2–3 o 4 payouts antes de ir más agresivo [`cuGGWUk_kZI` 20:31, EXPLÍCITO], pero no da una secuencia de riesgo ni un criterio de paso. Anuncia un vídeo específico. **PENDIENTE.**
8. **A+ en el Día 39:** lo describe como un trade con key level, PO3, true manipulation con S&P 500 y SMT "por ejemplo" [`cuGGWUk_kZI` 07:31, EXPLÍCITO como ilustración]. ¿Es una lista cerrada o una ilustración? **NO CONFIRMADO.**
9. **Programa live:** la cifra del 0,5 % y las condiciones exactas no están verificadas [`FGQl_qAAn_8` 20:19]. No es una pregunta operativa para el alumno, pero se registra. **NO CONFIRMADO.**

---

## 13. Actualización 2026-12-08 — bootcamp Día 40: cierre (`wCDnch6E1z8`)

El Día 40 cierra el bootcamp y **no resuelve ninguna pregunta técnica**. Su valor para este documento es acotar el corpus: lo que no se haya respondido en las 40 clases no va a llegar por esta vía.

**Preguntas que se cierran o se precisan:**

- **¿Habrá más clases del bootcamp?** No. Xavi declara el final en el Día 40 [`wCDnch6E1z8` 00:02–00:34, EXPLÍCITO]. Los temas pendientes (backtesting, días mínimos, escalado, Londres, gestión después del retiro) se publicarán como vídeos separados del canal, no como clases numeradas [02:06–02:36, EXPLÍCITO]. **RESUELTO.**
- **¿Quedaron conceptos sin explicar en el bootcamp?** Xavi afirma que no se guardó ningún concepto ("no hay ningún concepto que me haya guardado") [`wCDnch6E1z8` 00:34–01:05, EXPLÍCITO]. Es una afirmación de intención del autor; no convierte en resueltas las preguntas técnicas que el corpus no documenta. **REGISTRADO; no cierra las preguntas abiertas.**

**Preguntas que siguen abiertas (sin cambios):** stop exacto (§1.4), lista de los cuatro conceptos del Día 5, definición de RDR, doble SMT, nombre de la plantilla de Gann, secuencia horaria de Londres, CISD 30s vs 1m, consistencia 40 vs 50, payout mínimo/máximo de la 25k y secuencia de escalado. Ver §12 y las secciones anteriores.

**Preguntas nuevas:**

1. **Contenido futuro fuera del bootcamp:** anuncia backtesting, días mínimos, escalado y Londres como vídeos sueltos [`wCDnch6E1z8` 01:05–01:35, 02:06–02:36], pero no da fechas ni orden. **PENDIENTE.**
2. **"No hay ningún concepto que me haya guardado":** ¿es una afirmación verificable o una intención? No se puede comprobar con el corpus; se registra como declaración del autor, no como evidencia de cobertura total. **NO CONFIRMADO como cobertura.**

---

## 14. Actualización 2026-12-19 — vídeos sueltos de noviembre y diciembre (`0eNJIAZ8Alk`, `O-bX4mfGQwo`, `zRq1paZfyfo`, `t59Q6xmocJA`, `eHoSWGJ8q8I`, `lhQcPFVQdNs`, `dqls2omtc40`, `xFNEtlDUpqo`, `fSQbP8vxoKk`)

Se analizan los nueve vídeos sueltos del canal que faltaban por transcribir. No son clases del bootcamp; se registran como fuente secundaria. Las preguntas abiertas de las secciones anteriores no se cierran salvo que se indique.

### 14.1. Preguntas nuevas o tensiones

1. **Backtesting: ¿un año o dos?** El Día 36 pide "mínimo un año de datos backtesteados" (`6SluhjnRTw8` 10:37–11:38, EXPLÍCITO) y el vídeo de psicología del 2026-12-17 dice que el plan debe estar backtesteado "mínimo que tengas 2 años de backtesting a ese plan" (`fSQbP8vxoKk` 01:33–02:05, EXPLÍCITO). No se reconcilia. **NO CONFIRMADO** cuál es el mínimo operativo.
2. **True manipulation por intuición:** en la sesión de backtesting del 2026-12-11 dice "cuando lo tengo clarísimo, no necesito true manipulation... es porque de alguna forma hecho tantas horas que ya sé cuándo sí, cuando no" (`dqls2omtc40` 31:09–31:41, EXPLÍCITO como descripción de su experiencia). No lo formula como excepción general; el Día 17 decía "siempre voy a necesitar la true manipulation para entrar" (`sTS-iWJvTf0` 20:19–20:51). **NO CONFIRMADO** si es una excepción o una licencia de oficio.
3. **«No me espero al primer invers»:** en el trade de las 8:30 de Londres dice que no esperó el primer invers ni el gap de 5m porque el S&P ya había invertido y había varios objetivos (`eHoSWGJ8q8I` 05:42–06:13, EXPLÍCITO para ese trade). No se generaliza; **NO CONFIRMADO** como excepción del sistema.
4. **Break-even y umbral de temporalidad:** en un recap sube el stop a +300 $ defendiendo un FVG de 2 minutos (`zRq1paZfyfo` 12:17, OBSERVADO), por debajo del umbral de 3m+ de la regla del Día 26; y en backtesting no mueve a BE cuando el stop está protegido y hay LRL a favor (`dqls2omtc40` 30:38, 35:04, EXPLÍCITO). La relación entre ambas prácticas y la regla del Día 26 sigue sin formularse. **NO CONFIRMADO.**
5. **Opex:** solo hay un ejemplo en el que evita la sesión de Nueva York (`eHoSWGJ8q8I` 00:02–01:35). No se sabe si aplica a todas las sesiones, a los vencimientos mensuales o también a los trimestrales. **NO CONFIRMADO.**
6. **Lucid Live — condiciones para pasar a live:** Xavi sostiene que las firmas miran el balance agregado de las cuentas y no solo los retiros por cuenta (`t59Q6xmocJA` 02:35–03:37); es su teoría, no confirmada. Las reglas del programa las cuenta con un día de experiencia en live y pide corrección si algo no está bien [13:28–14:00]. **NO CONFIRMADO.**
7. **A+ por día:** "Yo no categorizo los setups como A Plus, sino los días." (`dqls2omtc40` 19:59–20:42, EXPLÍCITO). No define un umbral medible de "día que me gusta" ni de "DOL claro". **NO CONFIRMADO** como criterio operativo cerrado.
8. **Cifra de escalado:** "con cinco cuentas de una sola empresa puedes estar sacándole más de 10.000 al mes" (`fSQbP8vxoKk` 04:39). Es una afirmación del autor, no verificada. **NO CONFIRMADO.**
9. **Secuencia horaria de Londres:** los recaps de `xFNEtlDUpqo` (2026-12-14), `eHoSWGJ8q8I` (2026-11-20) y `zRq1paZfyfo` (2026-11-19) añaden tres ejemplos de operativa en Londres (reversión, continuación y trade a las 8:30), pero no formulan una secuencia horaria detallada. La regla del alumno (solo NY AM, Día 28) no cambia. **SIGUE ABIERTA.**
10. **"Cuatro conceptos" del Día 5:** sin cambios; no se enumeran en estos vídeos. **SIGUE ABIERTA.**

### 14.2. Lo que estos vídeos no resuelven

Siguen abiertas la lista de los cuatro conceptos del Día 5, la definición de RDR, el doble SMT (cerrado operativamente en el Día 17), la plantilla de Gann, el stop exacto por setup, la consistencia 40 vs 50 y el payout de la 25k. Los nueve vídeos no contienen ninguna formulación sobre esos puntos.

## 15. Actualización 2026-12-26 — backtesting de febrero de 2023 (`4n-gbAD_ujk`)

Sesión de backtesting con mes al azar (fuente secundaria). No cierra preguntas de las secciones anteriores; añade tensiones.

1. **RR alto en backtesting frente al target habitual:** en la sesión dice operar «como si fuese una cuenta de capital propio» y buscar «este RR tan alto» [22:28], con un trade a 1:2,5 [23:01]. El Día 26 mantiene 1:1 habitual y 1:1,5 en evaluación [02:05–04:40]. No se sabe si es solo práctica de backtesting o un cambio de objetivo. **NO CONFIRMADO.**
2. **Entrada con SMT y cierre de vela sin inversión de 1 minuto completa:** «sé que no ha acabado de dar el invers de un minuto, pero con este cierre de vela y con el SMT creo que es una muy buena entrada» [15:14]. Choca con «IFVG obligatorio» y con la inversión en 3–4 velas (Días 13 y 17). Él la llama discrecional. **NO CONFIRMADO** como excepción general.
3. **Win rate del 62,5 %:** presenta el mes como «muy realista» y con buena curva [45:41–47:15], por debajo del «acierto >65 %» que pide en el Día 36 [10:37–11:38]. **NO CONFIRMADO** si 62,5 % es suficiente o solo un mes flojo.
4. **Break-even en el gap de 15 y 30 minutos:** «Gap de 30 minutos y de 15 minutos es mi breakeven» [28:20], frente al umbral de 3m+ del Día 26 y al ejemplo de FVG de 2m de `zRq1paZfyfo`. Sigue sin formularse una regla única. **NO CONFIRMADO.**
5. **Trailing agresivo:** la regla del data high y del rejection block aparece en un solo ejemplo [23:01–23:31]; no hay criterio medible de «mecha grande». **NO CONFIRMADO.**
6. **Reentry tras stop hunting:** un solo ejemplo [40:12]; encaja con la excepción contextual ya documentada en la regla de reentries, sin umbral. **NO CONFIRMADO.**

### 15.1. Lo que este vídeo no resuelve

Siguen abiertas la lista de los cuatro conceptos del Día 5, RDR, la plantilla de Gann, el stop exacto por setup, la consistencia 40 vs 50 y el payout de la 25k. El vídeo no contiene ninguna formulación sobre esos puntos.
