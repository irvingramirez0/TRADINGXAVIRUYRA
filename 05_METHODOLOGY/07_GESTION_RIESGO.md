# 07 — GESTIÓN DE RIESGO, BREAK-EVEN Y CUENTAS DE FONDEO

**Estado:** vigente.
**Última actualización:** 2026-12-07
**Fuente principal:** `ndABd2MECBA` (2026-07-18) — estructura general; `FGQl_qAAn_8` (2026-12-06) — reglas de la prop firm y payout; `cuGGWUk_kZI` (2026-12-07) — gestión de la primera cuenta fondeada (25k).
**Fuentes de contraste:** `L-gy9cAIvjc` (2026-03-07) — versión anterior, se conserva como historia; `5aBdJLMDGJc` (2026-05-16) — break-even; `6FkSzKDvlX0` (2026-05-19) — pérdida y revenge trading; `T9kUqk-NzRM` (2026-06-28) — cautela ante cambios por presión de payout; `mBHtx-BfWWg` (2026-10-30) — perfil de estrategia.

---

## 1. Principio general

> "Al final el trading es 100% gestión de riesgo." — `mBHtx-BfWWg` [aproximado, Día 5]

La gestión de riesgo de Xavi no es un porcentaje fijo universal: **depende de la fase en la que esté el trader y del tipo de cuenta**. Él lo dice explícitamente:

> "No toda la gestión de riesgo que yo utilizo estándar, es decir, 1% de riesgo aquí y 2% de riesgo aquí... sino que os voy a decir cómo cambia mi riesgo, cómo lo ajusto según en la situación en la que estoy." — `L-gy9cAIvjc` [00:04–00:36]

Esto sigue siendo válido en la versión de julio de 2026: la lógica es la misma, los números y la estructura se refinan.

**Certeza:** EXPLÍCITO.

---

## 2. Perfil de la estrategia (punto de partida)

Todo el esquema de riesgo está calibrado sobre su estrategia:

| Parámetro | Valor | Fuente |
|---|---|---|
| Win rate normal | ~70–73% | `mBHtx-BfWWg`; `5aBdJLMDGJc` [31:10] |
| RR habitual | 1:1 | `5aBdJLMDGJc`; `ndABd2MECBA` |
| RR en evaluación (intermedio) | 1:1,5 | `ndABd2MECBA` [05:50] |
| Trades por día | 1 | `ndABd2MECBA`; `5aBdJLMDGJc` |
| Tiempo en el trade | corto | `mBHtx-BfWWg` |
| Instrumento | MNQ para empezar; NQ después | `mBHtx-BfWWg` |

> "Mi estrategia... bajo el perfil de tener un 70% de win rate." — `ndABd2MECBA` [01:34]

**Certeza:** EXPLÍCITO.

**Advertencia:** el 70–73% es **su** win rate con **su** estrategia y **su** operativa de un trade al día. No es una promesa ni una estadística trasladable sin backtesting. Él mismo rebaja el 86% de una muestra pequeña a "73, 72% que es mi win rate normal" [ `5aBdJLMDGJc` 31:10].

### 2.1. El objetivo suele estar en el nivel, no a 1:1 exacto

En los tickets visibles de las sesiones de backtesting, el TP no se calcula a 1:1 exacto: se coloca en el high/low de liquidez.

- `sKSAh5gky1M` [11:02–11:06]: entrada 21.418,38; stop 21.451,79 (33,41 puntos); objetivo 21.364,04 (54,34 puntos) = **1:1,63**.
- `mCMpxc0NaN4` [29:29–29:33]: entrada 14.686,25; stop 14.651,50 (34,75 puntos); objetivo 14.740,75 (54,50 puntos) = **1:1,57**.
- `PzkT4SC47Jo` [14:00]: short del 6 de marzo de 2024 con stop 29,25 puntos y objetivo 62,75 puntos = **1:2,15**. El panel de FX Replay marca el trade cerrado con +62,75 puntos. El objetivo está en los lows de la LRL, no a 1:1 (`03_FRAMES/PzkT4SC47Jo/be_sin_miedo.jpg`).

**Certeza:** OBSERVADO en tres operaciones. No lo formula como regla. La referencia declarada sigue siendo 1:1; cuando el nivel de liquidez está más lejos, el objetivo se coloca en el nivel y el RR sube.

---

## 3. Fase 1 — Principiante

**Definición:** nunca ha tenido un payout, o solo ha tenido uno "con suerte".

> "Gente que no ha tenido nunca ningún payout o ha conseguido algún payout con suerte... un payout con una noticia como CPI, un payout gambleando, un payout yendo super agresivo, sin saber exactamente qué hacían." — `ndABd2MECBA` [01:03–01:34]

### 3.1. Evaluación

| Parámetro | Valor |
|---|---|
| Cuenta de referencia | $50.000 |
| Riesgo por trade | $500 = **1%** |
| RR | 1:1 o 1:1,5 |
| Trades por día | **1** |
| Sesiones por día | **1** |
| Setups | solo **A+** |
| Trades necesarios para pasar | ~6 (para llegar a $3.000) |

> "Un trade al día y una sesión al día. Sobre todo una sesión al día." — `ndABd2MECBA` [02:05]

> "Solo A plus setups... simplemente vas a necesitar asegurar seis trades para poder pasar la cuenta, solo seis, ya que tienes que llegar a $3,000." — `ndABd2MECBA` [02:05–02:36]

La razón de una sola sesión: construir hábitos y no dispersarse operando mañana, tarde y noche.

> "Tenéis que entrar en los buenos hábitos de entender que lo más efectivo y lo más eficiente para pasar una cuenta y más si estás empezando es un trade al día, una sesión al día." — `ndABd2MECBA` [02:05]

**Certeza:** EXPLÍCITO.

### 3.2. Fase fondeada

Se mantiene **exactamente el mismo riesgo**:

> "Vas a seguir literalmente la misma gestión del riesgo. Si tú eres capaz de pasar una cuenta con este riesgo, en la fondeada deberías hacer lo mismo." — `ndABd2MECBA` [03:06]

> "500 de riesgo donde vas a tener que confiar en el sistema. Piensa que nada ha cambiado." — `ndABd2MECBA` [03:06]

**Certeza:** EXPLÍCITO.

### 3.3. Cuándo pasar a intermedio

No es por tiempo ni por resultados puntuales: es por **consistencia demostrada con retiros**.

> "Antes de pasar de esta fase a la que vamos a ver ahora, retires con una misma cuenta... al menos dos veces." — `ndABd2MECBA` [03:37]

Ejemplo que él da:

1. Llegar a **$3.000** de balance.
2. Retirar **$1.500**.
3. Quedarse **$1.500** en la cuenta.
4. Volver a construir hasta **$3.000**.
5. Retirar otros **$1.500**.

> "Llegáis a 3,000, retiráis 1500 y luego con estos 1500 volvéis a llegar a 3,000 para retirar 1500." — `ndABd2MECBA` [04:17–04:49]

Alternativa aceptada: llegar a $2.000 y retirar $1.000, dos veces [04:49].

**Certeza:** EXPLÍCITO.

---

## 4. Fase 2 — Intermedio

**Definición:** ya ha retirado varias veces, tiene confianza y busca escalar.

### 4.1. Evaluación

| Parámetro | Valor |
|---|---|
| Riesgo por trade | $1.000 = **2%** |
| RR | **1:1,5** |
| TP | $1.500, priorizado en dólares |
| Objetivo | pasar o quemar la cuenta en **2 días** |
| Colchón necesario | $1.000–3.000 de retiros previos |
| Sesión de evaluación | Londres |
| Sesión de cuentas fondeadas | Nueva York |

> "Arriesgo $1,000 por cada trade en una evaluación. Esto implica un riesgo de 2%... estiro los RRs y busco un 1 a 1,5." — `ndABd2MECBA` [05:50]

> "Pongo el TP en base a los dólares... priorizar siempre los $1,500 de take profit. ¿Por qué hacemos esto? Para pasar o quemar la cuenta en dos días." — `ndABd2MECBA` [05:50–06:22]

Él mismo reconoce que priorizar dólares está "mal hecho" en términos de ejecución, pero lo usa **solo en evaluación** porque el objetivo es pasar rápido, no operar óptimo [06:22].

> "Es algo que está mal hecho porque si tú te centras en los dólares, la mayoría de veces vas a operar mal." — `ndABd2MECBA` [06:22]

**Certeza:** EXPLÍCITO.

### 4.2. Advertencia psicológica

> "Cuando empezamos a permitirnos arriesgar $1,000, 1200, $900 por trade, empezamos a asociar este riesgo con gamblear, con no seguir nuestras reglas... el hecho de que tú te permitas subir el riesgo del doble porque estás más avanzado no significa que seas mejor que el mercado." — `ndABd2MECBA` [07:24]

> "Tienes que ser agresivo, pero ir con cabeza y sobre todo pillar aún mejores setups que los que pillabas antes." — `ndABd2MECBA` [07:24]

**Certeza:** EXPLÍCITO.

### 4.3. Separación de sesiones

> "Si ya tienes dos, tres, cuatro payouts y quieres empezar a priorizar la sesión de Nueva York para operar cuentas que ya tienes fondeadas, lo que puedes hacer es intentar pasar evaluaciones en Londres." — `ndABd2MECBA` [07:54]

- **Londres:** evaluaciones.
- **Nueva York:** cuentas fondeadas.
- Recomienda backtestear antes de adoptar Londres.

**Certeza:** EXPLÍCITO.

---

## 5. Fase fondeada — dos tipos de cuenta

Xavi divide las cuentas fondeadas en dos grupos, según la **regla de consistencia de la prop firm** (no según la consistencia del trader):

> "Lo primero que hago es dividir las cuentas que tienen consistencia con las cuentas que no tienen consistencia." — `ndABd2MECBA` [08:55]

### 5.1. Cuentas con consistencia

| Parámetro | Valor |
|---|---|
| Riesgo | $500 = 1% |
| Setups | solo plus / A+ |
| Objetivo | construir balance poco a poco |
| Trato | como cuenta de capital propio |

> "Es clavada a esto... 500 de riesgo y simplemente confiar en el sistema. Nada ha cambiado... la voy a tratar como una cuenta de capital propio... sin ninguna prisa." — `ndABd2MECBA` [08:55–09:25]

**Certeza:** EXPLÍCITO.

### 5.2. Cuentas sin consistencia

| Parámetro | Valor |
|---|---|
| Riesgo | $2.000 = 4% |
| TP principal | $3.250 |
| Días adicionales | 4 días de $150 |
| Max payout | ~$2.000 |
| Requisito | estar protegido por cuentas con consistencia |

> "$2,000 de riesgo para construir un colchón rápido... un take profit de $3,250... las prop firms... te hacen tener 5 días de consistencia, cinco winning days de $150... un día positivo de 3,250 y luego 4 días positivos de $150... consigo retirar los 2000 de máximo payout." — `ndABd2MECBA` [09:25–10:27]

> "Es super importante que para tú tener esta gestión del riesgo en cuentas sin consistencia, necesitas estar protegido con otras cuentas." — `ndABd2MECBA` [09:25]

**Regla de protección:** si solo tienes cuentas sin consistencia y no tienes un colchón en cuentas con consistencia, **no** apliques el riesgo de $2.000.

> "Si vosotros tenéis dos cuentas de 50k... que no tenga consistencia en Fondeada y no tenéis respaldadas estas cuentas con cuentas... con consistencia... yo no haría lo de arriesgar $2,000." — `ndABd2MECBA` [10:59]

**Certeza:** EXPLÍCITO.

### 5.3. Lógica de cartera

La combinación que él describe:

- Cuentas con consistencia → colchón lento y estable.
- Cuentas sin consistencia → intentos agresivos de max payout.
- Si se queman las agresivas, las consistentes siguen generando retiros y financian más evals.
- El resultado mensual se calcula sumando payouts y restando coste de evals [11:30–12:01].

**Certeza:** EXPLÍCITO.

---

## 6. Break-even

Fuente: `5aBdJLMDGJc` (2026-05-16). Es una **regla de gestión**, no una obligación.

### 6.1. Regla central

El break-even solo se mueve a un **high/low que esté dentro de un FVG/gap relevante**, normalmente de **3 minutos o más**. En junio de 2026 concreta el umbral en **5 minutos o más**, o una zona de conflicto.

> "¿Este low está dentro de algo? No... ¿Este low entra algo de algo? Sí, porque está justo dentro de un gap de 5 minutos. Aquí va nuestro break even." — `5aBdJLMDGJc` [28:35]

> "Normalmente yo suelo mirar de 3 minutos hacia arriba." — `5aBdJLMDGJc` [11:31]

> "Si yo aquí por algún motivo tengo un low, un low random de un minuto, no voy a ir break even aquí. ¿Para qué?" — `1C4dgloDQrY` [24:08]

**Evolución del umbral:** mayo de 2026 dice 3m o más; junio de 2026 dice 5m o más, o zona de conflicto (FVG de 5m, 15m, 1H o 4H) [ `1C4dgloDQrY` 24:08–24:38; 35:30]. La versión de junio es la más reciente con un número explícito; agosto no da cifra, habla de "zona de valor". Se conservan las tres.

Si el high/low no está dentro de ninguna zona, **no** se mueve a break-even:

> "Todos estos lows son lows irrelevantes. No son lows que estén dentro de ningún fair value gap... Si el precio te llega aquí y se gira y te hace stop, no es que tendrías que haber ido break even, es que simplemente tu dirección del día no ha sido la correcta." — `5aBdJLMDGJc` [06:53–07:23]

**Certeza:** EXPLÍCITO.

### 6.2. Cuándo sí mover

1. **El low/high está dentro de un FVG/gap de 3m o más** [06:53–07:23, 11:01]. En la sesión de junio se ve el caso: entrada 14.191,25, stop 14.161,25 y BE en el high interior del FVG, no en el high de la vela de entrada (`03_FRAMES/mCMpxc0NaN4/be_fvg_2226.jpg`).
2. **El precio llega a una zona de conflicto** (FVG) aunque la convicción sea alta: proteger [07:54–08:25].
3. **El SP500 quita su high/low primero** y el NQ aún no: se puede mover a BE [14:37–15:08].
4. **El high/low es relevante** aunque el trade tenga mucha convicción: si está dentro de un FVG de 4H/1H, se protege [09:26–09:57].
5. **SMT como salida:** si el ES alcanza la zona objetivo y el NQ todavía no, y ya hay 1:1, cierra el trade; si no lo hay, mueve a BE y deja correr [ `1C4dgloDQrY` 38:07–39:39].

### 6.3. Cuándo no mover

- **No hay ningún gap relevante en el camino**: dejar correr hasta TP o stop.

> "No voy break even porque es o mi idea del trade es correcta o mi idea del trade es incorrecta. No hay nada aquí que pueda frenar mi trade." — `5aBdJLMDGJc` [30:39]

- **El low/high es irrelevante** (no está en ninguna zona): no tiene sentido proteger ahí [06:53–07:23].
- **La estructura es fuerte y no hay conflicto**: dejar correr [10:28–11:01].
- **Es miedo, no estructura:** en el backtest de marzo lo dice sin rodeos: "No vayáis break even por miedo. Si vuestra idea del trade es correcta, os va a aguantar las zonas y os va a dar TP" [ `PzkT4SC47Jo` 14:00]. Si el high está protegido por gaps y hay mucha LRL, no mueve el stop aunque pudiera salvar el trade [ `PzkT4SC47Jo` 26:07].

### 6.4. Efecto sobre el win rate

> "86% de win rate casi. Obviamente es un win rate tan alto porque hemos hecho pocos trades. Yo creo que si seguimos haciendo trades, este win rate se va a ajustar al 73, 72% que es mi win rate normal." — `5aBdJLMDGJc` [31:10]

El break-even no convierte perdedores en ganadores: **evita stops que no tenían sentido estructural**. Si el precio se gira en una zona irrelevante, el problema era la dirección del día, no la falta de BE.

**Certeza:** EXPLÍCITO.

### 6.5. Reglas de tiempo y número de trades

- **Un trade al día.**
- **Después del TP, se acaba el día** [10:28–11:01].
- **10:21 puede ser una buena hora de entrada** [10:28].
- **Después de las 11:10 ya no es su horario** [26:33].
- Si se salta un trade por no cumplir condiciones, no se fuerza el siguiente [26:33–27:04].

**Certeza:** EXPLÍCITO.

### 6.6. Excepción por payout

En el recap de la racha de 14 take profits (`Dfx9SQYerVQ`, 2026-06-03) va a break-even aunque él mismo reconoce que no era la mejor zona:

> "No considero que sea un día para ir break even. Yo he ido break even porque este es un día del payout y porque llevo 14 wins seguidas y simplemente quería asegurar... tampoco era la mejor zona de BreakEven." — `Dfx9SQYerVQ` [01:06–01:38]

Es una **excepción discrecional**: protege el payout o una racha, no la estructura. No convierte el BE en una regla automática. El fotograma del momento (`03_FRAMES/Dfx9SQYerVQ/be_payout_66.jpg`) muestra el 5m del día: la caída desde el máximo y la mecha de las 10:00.

### 6.7. Tensión posterior sobre BE por presión de payout

En `T9kUqk-NzRM` (2026-06-28) recomienda no tocar el stop-loss ni el take-profit bajo presión de una fecha importante. También describe que adelantar el break-even a un día del payout puede acabar en frustración y una reentrada con más riesgo [09:01–10:08].

Esto limita la lectura de la excepción de §6.6, pero **no la revoca formalmente**: la excepción del 3 de junio fue una decisión discrecional para proteger un payout y una racha de 14 wins; el vídeo del 28 de junio advierte contra cambiar el plan por la presión de una fecha y contra la espiral de reentrada. No convertir la excepción en una regla técnica ni en una orden automática de mover BE antes de un payout.

**Certeza:** explícita para la recomendación y la advertencia; no hay retractación explícita de la excepción anterior.

### 6.8. Límites en backtesting

En las sesiones de backtesting aparecen límites que no siempre formula como reglas de fondeo:

- **FOMC:** no operar o reducir el riesgo al mínimo; solo aceptar algo que encante [ `sKSAh5gky1M` 27:40; `3ChwQZ8hRN0` 05:18].
- **Dos pérdidas seguidas:** en la sesión de enero dice "si nos llevamos dos loses... para casa" [ `sKSAh5gky1M` 11:34]. No está confirmado como límite de fondeo.
- **Después de un TP, no quedarse en el mercado** [ `3ChwQZ8hRN0` 04:46].
- **Si se piensa demasiado, no entrar** [ `3ChwQZ8hRN0` 24:10].

**Certeza:** EXPLÍCITO en el contexto del backtesting; su traslado a fondeo es INFERIDO.

---

## 7. La pérdida de $8.098 — errores y reglas

Fuente: `6FkSzKDvlX0` (2026-05-19). Es el caso práctico que da contenido a las reglas anteriores.

### 7.1. Qué pasó

- Cuatro cuentas Lucid fondeadas esa misma mañana + una cuenta grande.
- Pérdida de **$8.098** en cuatro cuentas, más **$3.790** en la cuenta grande.
- Máxima asignación Lucid ($250k en cinco cuentas) quemada.

> "Hemos perdido 8.098 dólares en cuatro funded... En total hemos perdido max allocation en Lucid, cinco cuentas, 250k funded, fuera." — `6FkSzKDvlX0` [00:33–01:07]

### 7.2. Cadena de errores

1. **Error de configuración del copy trading.** La cuenta líder seleccionada era la cuenta grande, no las evals que quería operar.

   > "En Trade Copia te puedes vincular estas cuatro cuentas, pero cuando entras en Trade Bait tienes que seleccionar la Leader Account... en mi caso era la cuenta tocha." — `6FkSzKDvlX0` [02:38–03:40]

2. **No cerrar al ver −$500.** Esperó a que se diera la vuelta y cerró en −$800.

   > "Ahí ya primer error, no cerrar instantáneamente... he pensado: 'Bua, no puedo cerrar, que es espero que se dé la vuelta'." — `6FkSzKDvlX0` [03:40–04:11]

3. **Reentrada en las cuatro cuentas para recuperar.** Stop de $2.000 por cuenta; las cuatro quemadas.

4. **Revenge trading.** Intentó recuperar el día sin stop, "gambleando", y quemó otra cuenta.

   > "Me he calentado muchísimo y qué he empezado a hacer, pues intentar recuperar... haciendo el tonto, gambleando, intentando sacar max con sin stop." — `6FkSzKDvlX0` [05:44–06:14]

### 7.3. Reglas que extrae

- **Logout inmediato tras un error evitable.**

  > "He perdido 800 por un error mío... ahí era logout y me voy." — `6FkSzKDvlX0` [08:18–08:50]

- **Un payout no es tuyo hasta que está solicitado y aprobado.**

  > "Hasta que no esté el payout requesteado y aprobado, no es tu dinero." — `6FkSzKDvlX0` [07:16]

- **No hacer revenge trading.** Lo dice explícitamente: "eso ni de coña lo hagáis" [10:21].
- **Normalizar que las cuentas se pueden quemar** no es excusa para picarse [10:21].
- **El riesgo agresivo tiene doble cara:** puede dar ROI alto o quemar varias cuentas a la vez [09:51–10:52].
- **Reset:** paró, esperó Nueva York y operó bien; hizo TP en tres cuentas [06:14–06:45].

**Certeza:** EXPLÍCITO / OBSERVADO.

---

## 8. Evolución de la gestión de riesgo

| Fecha | Video | Versión |
|---|---|---|
| 2026-03-07 | `L-gy9cAIvjc` | Dos perfiles: lento (1%, 1 trade/día, A+) y agresivo ($1.000–1.500 por trade, RR 1:1 o 1:1,5). Break-even no se trata. Buffer mínimo $1.000; ideal llegar a $4.000 y retirar $2.000. |
| 2026-05-16 | `5aBdJLMDGJc` | Regla de break-even basada en FVG/gap de 3m+. Un trade/día; 10:21 válido; después de 11:10 no. WR normal 72–73%. |
| 2026-05-19 | `6FkSzKDvlX0` | Caso real de pérdida: copy trading mal configurado, no cerrar, reentrada, revenge trading. Regla de logout. |
| 2026-07-18 | `ndABd2MECBA` | Versión actual: estructura por fases (principiante / intermedio), separación evaluación Londres vs fondeada NY, dos tipos de cuenta fondeada (con/sin consistencia), cifras concretas. |

**Versión vigente:** `ndABd2MECBA` (2026-07-18) para la estructura general; `5aBdJLMDGJc` (2026-05-16) para break-even; `6FkSzKDvlX0` para las reglas de corte tras error.

**Cambios relevantes respecto a marzo:**

- El perfil agresivo ya no es "1k–1.5k según el día": se separa en **$1.000 (2%) en evaluación** y **$2.000 (4%) en cuentas sin consistencia**, con requisito de protección.
- Se añade la **separación Londres/Nueva York**.
- Se añade la **regla de dos payouts** antes de subir de fase.
- Se mantiene el 1% y el 1:1 para el perfil conservador.

---

## 9. Errores que él señala

- **Arriesgar más de lo que el sistema justifica** por haber pasado una eval [ `ndABd2MECBA` 07:24].
- **Confundir subir el riesgo con ser mejor trader** [07:24].
- **Operar varias sesiones al día** siendo principiante [02:05].
- **Priorizar dólares sobre estructura en una cuenta normal** (solo aceptable en evaluación agresiva) [06:22].
- **Usar cuentas sin consistencia como únicas cuentas** [10:59].
- **Mover break-even a un low/high irrelevante** [ `5aBdJLMDGJc` 06:53–07:23].
- **No mover break-even en una zona de conflicto** [07:54–08:25].
- **Reentrar tras un stop por calentón** [ `6FkSzKDvlX0` 05:44].
- **No cerrar inmediatamente un error de configuración** [03:40–04:11].
- **Contar un payout antes de que esté aprobado** [07:16].
- **Hacer revenge trading** [10:21].
- **Tener prisa por retirar** [ `L-gy9cAIvjc` 15:47].

---

## 10. Evidencia

| Afirmación | Video | Timestamp | Tipo |
|---|---|---|---|
| Trading = 100% gestión de riesgo | `mBHtx-BfWWg` | Día 5 | EXPLÍCITO |
| Perfil: WR ~70%, RR 1:1, 1 trade/día | `ndABd2MECBA` | 01:34; 02:05 | EXPLÍCITO |
| Principiante: $500 = 1%, RR 1:1–1:1,5 | `ndABd2MECBA` | 01:34 | EXPLÍCITO |
| Una sesión y un trade al día | `ndABd2MECBA` | 02:05 | EXPLÍCITO |
| Solo A+; ~6 trades para pasar | `ndABd2MECBA` | 02:05–02:36 | EXPLÍCITO |
| Fondeada conservadora = mismo riesgo | `ndABd2MECBA` | 03:06 | EXPLÍCITO |
| Dos payouts antes de subir de fase | `ndABd2MECBA` | 03:37–04:49 | EXPLÍCITO |
| Intermedio: $1.000 = 2%, RR 1:1,5 | `ndABd2MECBA` | 05:50 | EXPLÍCITO |
| TP en dólares solo en evaluación | `ndABd2MECBA` | 05:50–06:22 | EXPLÍCITO |
| Evaluaciones en Londres, fondeadas en NY | `ndABd2MECBA` | 07:54 | EXPLÍCITO |
| Cuentas con consistencia: $500, A+ | `ndABd2MECBA` | 08:55–09:25 | EXPLÍCITO |
| Cuentas sin consistencia: $2.000, TP $3.250 | `ndABd2MECBA` | 09:25–10:27 | EXPLÍCITO |
| Requisito de protección con cuentas consistentes | `ndABd2MECBA` | 09:25; 10:59 | EXPLÍCITO |
| Break-even solo en low/high dentro de FVG 3m+ | `5aBdJLMDGJc` | 06:53–07:23; 11:31 | EXPLÍCITO |
| Si no hay gap relevante, no mover BE | `5aBdJLMDGJc` | 30:39 | EXPLÍCITO |
| SP500 quita su high/low primero → BE | `5aBdJLMDGJc` | 14:37–15:08 | EXPLÍCITO |
| Zona de conflicto → proteger | `5aBdJLMDGJc` | 07:54–08:25 | EXPLÍCITO |
| WR normal 72–73% | `5aBdJLMDGJc` | 31:10 | EXPLÍCITO |
| 10:21 válido; después de 11:10 no | `5aBdJLMDGJc` | 10:28; 26:33 | EXPLÍCITO |
| Pérdida de $8.098 por copy trading mal configurado | `6FkSzKDvlX0` | 00:33–03:40 | OBSERVADO |
| No cerrar al ver −$500 | `6FkSzKDvlX0` | 03:40–04:11 | OBSERVADO |
| Reentrada y revenge trading | `6FkSzKDvlX0` | 05:44–06:14 | OBSERVADO |
| Logout tras error evitable | `6FkSzKDvlX0` | 08:18–08:50 | EXPLÍCITO |
| Payout no es tuyo hasta aprobado | `6FkSzKDvlX0` | 07:16 | EXPLÍCITO |
| Versión anterior: $1.000–1.500 agresivo | `L-gy9cAIvjc` | 05:14 | EXPLÍCITO (histórico) |
| Versión anterior: buffer $1.000 / retirar $2.000 de $4.000 | `L-gy9cAIvjc` | 11:36–12:06 | EXPLÍCITO (histórico) |
| BE discrecional por payout/racha | `Dfx9SQYerVQ` | 01:06–01:38 | EXPLÍCITO |
| FOMC: no operar o riesgo mínimo | `sKSAh5gky1M`; `3ChwQZ8hRN0` | 27:40; 05:18 | EXPLÍCITO |
| Dos pérdidas y parar (backtesting) | `sKSAh5gky1M` | 11:34 | EXPLÍCITO (contexto) |
| Después del TP, fuera del mercado | `3ChwQZ8hRN0` | 04:46 | EXPLÍCITO |
| Si se piensa, no se entra | `3ChwQZ8hRN0` | 24:10 | EXPLÍCITO |

---

## 11. Preguntas abiertas

- **Porcentaje exacto en cuentas de $25k/$100k:** resuelto en lo esencial. El frame de `ndABd2MECBA` 01:03 confirma 500 $ = 1% en 50k. La conversión es aritmética: 250 $ en 25k y 1.000 $ en 100k para el 1%; 500 $/2.000 $ para el 2%; 1.000 $/4.000 $ para el 4%.
- **"Cuentas sin consistencia" vs "con consistencia":** la terminología se refiere a la regla de la prop firm, pero en el vídeo se mezcla con el requisito de 5 días de $150. Precisar con un frame de la tabla.
- **Break-even en Londres:** la regla está explicada en NY; no se ha documentado si cambia en Londres.
- **Break-even con CISD de 30s:** en la sesión de junio entra con CISD/IFVG de 30s y mueve el BE usando highs/lows dentro de FVG; el criterio de 3m+ parece seguir aplicando a la **zona**, no a la temporalidad de entrada. Queda como INFERIDO.
- **Break-even por payout:** en `Dfx9SQYerVQ` (2026-06-03) va a BE aunque él mismo dice que no era la mejor zona, solo para asegurar el payout y la racha de 14 wins. Es una **excepción discrecional**, no una regla estructural.
- **Reentrada tras stop:** la permite si el riesgo es bajo y el DOL sigue claro (masterclass), pero no hay un límite numérico; en junio dice que normalmente no hace reentries.
- **Máximo de cuentas simultáneas:** no fija un número; depende del colchón.
- **Rejection blocks:** él los prueba en backtesting y dice que no los operaría en fondeo [ `5aBdJLMDGJc` 19:16–20:18]. **No son parte de la metodología establecida.**

**Actualización 2026-12-07.** Los Días 38 y 39 cierran varias de estas preguntas: el porcentaje de la 25k queda explícito (250–300 $, ~1 %) y la proporción con la 50k (500 $) [`cuGGWUk_kZI` 06:27, 12:09]; la consistencia se define como regla de la prop firm (40–50 % del profit target) y se aclara que las cuentas que él enseña no la tienen en fondeada [`FGQl_qAAn_8` 08:15–09:16, 13:32–14:03]; el payout de la 50k queda detallado (5 días de 150 $, mínimo 500 $, 50 % del beneficio, 90/10, máximo 2.000 $) y el de la 25k (5 días de 100 $) [`FGQl_qAAn_8` 14:34–17:44; `cuGGWUk_kZI` 09:03]. Siguen abiertos: el punto exacto del stop, el nombre canónico de la firma/plataforma (Lucid vs FundedNext), el criterio de consistencia 40 vs 50, el mínimo y máximo payout de la 25k y la secuencia de escalado después del primer payout. Ver `11_PREGUNTAS_ABIERTAS.md` §12.

---

## 12. Cómo enseñarlo (cuando toque)

1. Principio: el riesgo se adapta a la fase, no es un porcentaje universal.
2. Perfil de la estrategia: WR, RR, un trade al día.
3. Fase principiante: 1%, 1:1–1:1,5, una sesión, A+, seis trades.
4. Fase fondeada conservadora: mismo riesgo, confiar en el sistema.
5. Cómo saber que estás listo para subir: dos payouts en la misma cuenta.
6. Fase intermedia: 2%, 1:1,5, Londres para evals, NY para fondeadas.
7. Cuentas fondeadas: con consistencia vs sin consistencia; regla de protección.
8. Break-even: solo en lows/highs dentro de FVG 3m+; cuándo no mover.
9. Errores reales: la pérdida de $8.098 y la regla de logout.
10. Psicología: no contar el payout hasta que esté aprobado; no revenge trading.
11. Cuentas de fondeo: evaluación, MLL/DLL, consistencia, EOD trailing, payout y programa live (Día 38).
12. Primera cuenta fondeada: 25k, 250–300 $, un trade/sesión/SL, A+, 20 exámenes y cálculo de contratos con MNQ/NQ (Día 39).

No enseñar el riesgo como una tabla fija. Enseñar **por qué** cambia: fase, tipo de cuenta, colchón y objetivo.

---

## 13. Actualización — Bootcamp Días 22 y 26

### Break-even y cierre según estructura

En el Día 22 reitera que el break-even se mueve cuando el precio llega a un **key level o zona de conflicto**; no se decide por la cantidad de dólares flotante ni por la emoción [`RHPEmfRGkw8` 11:52]. Esto confirma la regla estructural de §6; no sustituye sus criterios previos.

También desaconseja cerrar un trade que va cerca del TP solo por ver una ganancia monetaria alta: si el plan mantiene el TP y no ha aparecido una zona de gestión, deja que el sistema llegue a TP o SL [`RHPEmfRGkw8` 11:52–12:54]. El subtítulo tiene omisiones en la frase sobre no tocar el trade; no se registra una regla más estricta que lo explícito sobre no cerrar por dólares o emoción.

### Riesgo-beneficio, TP y stop

El Día 26 define **1:1 como RR mínimo** y rechaza arriesgar más de lo que se puede ganar. Presenta 1:1, 1:1,5 y 1:2 como ratios usuales; 1:1,5 se usa en evaluaciones, y el ratio se adapta a las condiciones del trade y a su propio perfil psicológico [`fTbf2EX6Cng` 02:05–04:40, 09:56–10:26]. Dice que suele usar como máximo 1:2, pero en el mismo vídeo muestra un ejemplo 1:2,22; por tanto, 1:2 es una referencia usual, no un techo absoluto confirmado.

El TP va en **zonas de conflicto**, como el primer FVG de 5m/15m que pueda frenar o cambiar la dirección, y se acorta cuando hay una condición de mayor temporalidad en el camino [`fTbf2EX6Cng` 10:26–15:07]. En un ejemplo, al tocar el objetivo de liquidez mueve el stop a break-even y deja correr si el precio continúa [`fTbf2EX6Cng` 16:47–17:17]. Esto documenta una gestión por objetivo alcanzado; no la convierte en automatismo para todos los trades.

Para un principiante, vuelve a ubicar el stop en la **mecha de la manipulación**, es decir, en el extremo que causó el barrido [`fTbf2EX6Cng` 12:03–12:34]. Añade que traders avanzados pueden acortarlo cuando el objetivo y la fuerza del movimiento son muy claros, pero el fragmento tiene términos perdidos por ASR; no se extrae una fórmula para esa excepción [`fTbf2EX6Cng` 12:34–13:35]. El cálculo de contratos y la cantidad de riesgo quedan pendientes para una clase posterior.

**Certeza:** EXPLÍCITO en los principios de RR mínimo, target, stop en la mecha y protección al tocar objetivo. No confirmado el umbral avanzado para acortar el stop.

---

## 14. Actualización 2026-12-04 — asegurar parciales cuando se busca RR alto (Día 35)

En la sesión de backtesting del Día 35, Xavi muestra una gestión intermedia entre el break-even y el cierre total: cuando el RR objetivo es muy alto y no está seguro de que el precio llegue al TP, **asegura parciales de forma progresiva**. En el ejemplo, arriesga 700 $ con un TP de 2.340 $; mueve el stop a +500 $, luego a +1.000 $, y el precio lo saca con ~1:1,5. Lo resume así: "cuando vas a por un RR tan alto, lo mejor es irte asegurando dinero" [`edF6Tay8FrY` 14:40–15:43, EXPLÍCITO]. En otro trade, tras un 1:1, protege el 1:1 con el stop cerca y deja correr hacia data highs, aceptando que el retroceso lo saque: "yo ya he ganado" [21:32–22:35, EXPLÍCITO/OBSERVADO].

Esto no sustituye la regla estructural del break-even ni el RR mínimo 1:1: es una pauta de gestión para trades con objetivo ambicioso. No da una secuencia numérica fija de parciales; los valores (+500 $, +1.000 $) son del ejemplo. Se conserva como práctica documentada, no como regla obligatoria.

**Certeza:** EXPLÍCITO en el principio de asegurar parciales cuando se busca RR alto; la secuencia concreta es OBSERVADA en el ejemplo y no se generaliza.

---

## 15. Diciembre 6 — Bootcamp Día 38: cuentas de fondeo, reglas y elección de firma

**Fuente:** `FGQl_qAAn_8` (2026-12-06, 35:48). **Certeza:** EXPLÍCITO salvo indicación. Las cifras son el ejemplo de una cuenta de 50.000 $ y cambian según la firma y el tipo de cuenta; no se presentan como universales.

### 15.1. Qué es una cuenta de fondeo y de dónde sale el dinero

Xavi la presenta como una oportunidad para "capitalizarte" y "ganar mucho dinero teniendo poco dinero" [00:33], pero insiste en que la mayoría pierde y en que la empresa no regala nada: se paga una evaluación y la cuenta es **dinero falso** (paper trading) tanto en la evaluación como después de fondearte; los payouts se pagan con el dinero de los exámenes fallidos [02:34–05:09]. "Las empresas de fondeo son como un casino... la casa siempre gana" [04:07]; "todo el dinero que ganan es dinero de la gente que quema cuentas" [05:09]. "Quemar la cuenta" significa perderla [05:40].

La empresa no tiene obligación de pagarte y puede limitarte si ganas mucho; por eso él insiste en elegir firmas con historial y en no fiarse del ruido de internet [23:23–23:54].

### 15.2. Reglas de la cuenta de 50k (ejemplo)

| Regla | Valor | Fuente |
|---|---|---|
| Profit target | 53.000 $ (3.000 $ de beneficio) | [06:13] |
| MLL (Maximum Loss Limit) | 2.000 $; si la cuenta baja de 50.000 a 48.000 se pierde | [06:43] |
| DLL (Daily Loss Limit) | 1.200 $ (opcional; ejemplo de FundedNext); si se alcanza, no se opera hasta el día siguiente y quedan 800 $ de margen | [07:15–07:45] |
| Consistencia | 40–50 %: el día más rentable no puede superar ese porcentaje del profit target; 50 % → 1.500 $; 40 % → 1.200 $ | [08:15–09:16] |
| EOD trailing | El piso sube con el balance: 51.000 → 49.000; 52.000 → 50.000; en 50.000 se detiene | [09:46–12:30] |
| Cuenta fondeada | Sin profit target; MLL 2.000 $; DLL opcional; sin consistencia en las cuentas que él enseña; trailing EOD igual | [13:01–14:03] |

El **EOD trailing** es la parte que más cuesta ver: el límite de pérdida total no es fijo en 48.000, sino que "te persigue" hacia arriba con el balance hasta que el balance supera los 52.000; a partir de ahí el piso se queda en 50.000 y ya no sube [11:27–12:30]. En la evaluación importa menos porque al llegar a 53.000 se pasa; en la fondeada es lo que permite "aprovechar" la cuenta [12:30].

**Matiz de lectura:** en la tabla de la 50k Flex [28:04] la consistencia aparece como un guion y la transcripción añade "quiere decir que lo tiene"; en la explicación previa [14:03] dice que las cuentas que él enseña **no** tienen consistencia en fondeada. Se conserva la versión explícita [14:03] y se marca la lectura de la tabla como NO CONFIRMADA.

**Certeza:** EXPLÍCITO. Las cifras son del ejemplo de 50k y de la configuración que muestra; no son universales.

### 15.3. Payouts

- **5 días de 150 $ o más** para poder retirar; no tienen que ser consecutivos: "puedes hacer 150 dólares un día, al día siguiente perder 150, al otro ganar... cuenta si tienes cinco positivos en total" [14:34–15:05].
- **Mínimo de retiro:** 500 $ en las cuentas de 50k [15:37].
- **Se puede retirar la mitad del beneficio:** para retirar 500 $ hay que haber ganado 1.000 $ [15:37–16:09].
- **Split 90/10:** la empresa se queda el 10 %, el trader el 90 % [16:09].
- **Máximo payout:** 2.000 $ en la cuenta de 50k; para retirar 2.000 $ hay que llegar a 54.000 $ (4.000 $ de beneficio); tras el retiro la cuenta queda en 52.000 $ y se repite el ciclo de 5 días de 150 $ [16:41–17:44].

**Certeza:** EXPLÍCITO. El "50 % del balance" que dice al principio se corrige a sí mismo: es el 50 % del beneficio, no del balance [14:03–15:37].

### 15.4. El programa live

Cuando el trader retira mucho —más de cinco retiros con la misma cuenta o un volumen alto— la firma lo mueve a un **programa live**: deja de poder comprar las cuentas normales y opera con dinero real de la empresa (ejemplo: 10.000 $) [18:47–20:50, 31:10]. Xavi dice que él está en ese programa en Lucid y en Topstep porque les ha retirado mucho [31:10–33:17]. La cifra de "0,5 % de los traders" es suya y no está verificada [20:19]. No es una meta para el alumno; es un límite del negocio: la firma puede dejar de venderte las cuentas que todo el mundo compra.

**Certeza:** EXPLÍCITO en la existencia y el mecanismo; la cifra 0,5 % es NO CONFIRMADA.

### 15.5. Qué firma y qué cuenta recomienda

- **Lucid Trading** (en la transcripción aparece como "Lusit"/"Lucie"; el código es **RUYRA**) [21:21, 29:06].
- **Cuenta 25k Flex** para empezar: unos 48 € con el código; configuración más barata: **600 $ de loss limit activado y consistencia del 40 %** [28:36–30:09].
- **50k Flex:** 3.000 $ de target, 1.200 $ de DLL, 2.000 $ de MLL, consistencia 40/50 %; fondeada con 5 días de 150 $ y sin consistencia [27:33–28:04].
- **Topstep 50k** como alternativa para quien no puede usar Lucid (Ecuador, Colombia): 85 $ + IVA = 102 $; no tiene afiliación con Topstep [23:54–24:26, 32:12–33:47].
- Criterio de elección: empresas con más tiempo, más pagos y mejores experiencias; no fiarse del ruido ni de la afiliación del creador [23:23–23:54].

**Certeza:** EXPLÍCITO. El nombre exacto de la firma y la relación con "FundedNext" que aparece en la transcripción quedan **NO CONFIRMADOS** por el ASR; el enlace de la descripción del vídeo es `lucidtrading.com/ref/3499`.

### 15.6. Evidencia

| Afirmación | Video | Timestamp | Tipo |
|---|---|---|---|
| La cuenta de fondeo es dinero falso; los payouts salen de exámenes fallidos | `FGQl_qAAn_8` | 02:34–05:09 | EXPLÍCITO |
| Quemar la cuenta = perderla | `FGQl_qAAn_8` | 05:40 | EXPLÍCITO |
| 50k: target 53k, MLL 2k, DLL 1.2k | `FGQl_qAAn_8` | 06:13–07:45 | EXPLÍCITO |
| Consistencia 40–50 % del profit target | `FGQl_qAAn_8` | 08:15–09:16 | EXPLÍCITO |
| EOD trailing: 51k→49k, 52k→50k, se detiene en 50k | `FGQl_qAAn_8` | 09:46–12:30 | EXPLÍCITO |
| Fondeada: sin target, MLL 2k, sin consistencia, trailing EOD | `FGQl_qAAn_8` | 13:01–14:03 | EXPLÍCITO |
| Payout: 5 días de 150 $, mínimo 500 $, 50 % del beneficio, 90/10, máximo 2.000 $ | `FGQl_qAAn_8` | 14:34–17:44 | EXPLÍCITO |
| Programa live tras 5 retiros o retiros altos; ~0,5 % de traders | `FGQl_qAAn_8` | 18:47–20:50 | EXPLÍCITO (cifra NO CONFIRMADA) |
| Lucid Trading; código RUYRA; 25k Flex ~48 € | `FGQl_qAAn_8` | 21:21, 28:36–30:09 | EXPLÍCITO |
| Configuración 25k: 600 $ loss limit + 40 % consistencia | `FGQl_qAAn_8` | 29:37–30:09 | EXPLÍCITO |
| Topstep 50k como alternativa (~102 $ con IVA) | `FGQl_qAAn_8` | 32:12–33:47 | EXPLÍCITO |
| Elegir firma por historial de pagos, no por afiliación | `FGQl_qAAn_8` | 23:23–23:54 | EXPLÍCITO |

---

## 16. Diciembre 7 — Bootcamp Día 39: gestión de riesgo de la primera cuenta fondeada (25k)

**Fuente:** `cuGGWUk_kZI` (2026-12-07, 21:12). **Certeza:** EXPLÍCITO salvo indicación. Es la aplicación práctica de las reglas del Día 38 y la clase que el Día 36 había anunciado.

### 16.1. Principio: no hay prisa; primero la habilidad

Xavi distingue dos escenarios y avisa de que la gestión cambia según el dinero y la experiencia. Para la primera cuenta fondeada el mensaje es: "No hay prisa y nos centramos en construir la habilidad" [03:09–03:41]. Critica al que copia la agresividad del Xavi de Instagram: "el Xavi tiene más dinero, el Xavi tiene más experiencia... cuando él estaba en tu situación no estaba haciendo lo que está haciendo ahora" [02:38–03:09]. La comparación con otros traders es un error psicológico, no una estrategia.

### 16.2. Plan para la primera cuenta (25k)

| Parámetro | Valor | Fuente |
|---|---|---|
| Cuenta | 25k Flex (unos 48 € con el código RUYRA) | [05:14] |
| Profit target | 1.250 $ | [05:46] |
| Pérdida máxima | 1.000 $ | [05:46] |
| Riesgo por trade | 250–300 $ (~1 %) | [06:27] |
| Trades por día | 1 | [06:27–06:59] |
| Sesiones por día | 1 (Nueva York si se quiere) | [06:27–06:59] |
| Stop losses por día | 1 | [06:27–06:59] |
| Setups | solo A+ | [06:59–07:31] |
| Tras pasar la evaluación | mismo riesgo (250–300 $) | [08:33–09:03] |
| Payout 25k | 5 días de 100 $ o más | [09:03] |

El A+ lo describe como "un trade que cumple con todos los criterios... que tiene el key level, que tiene el PO3, que tiene la true manipulation con el S&P 500 y tiene un SMT, por ejemplo" [07:31]. Si el día está confuso, "apagas el ordenador" [07:31]. Si gana, se va; si pierde, se va; si sale break-even, puede esperar a que aparezca algo muy claro [06:59–07:31].

**Certeza:** EXPLÍCITO. El target de 1.250 $ y la pérdida máxima de 1.000 $ los lee de una captura de la cuenta; son OBSERVADOS en pantalla, no una regla universal.

### 16.3. Si la cuenta es de 50k

La proporción es directa: "si es una de 25 y arriesgamos 250, en una de 50 arriesgarías 500" [12:09]. El resto del plan no cambia: un trade, una sesión, un stop loss, solo A+, y mantener el mismo riesgo al pasar a la fondeada. Si se empieza con más capital, puede comprarse la cuenta de 50k o la de 90 €, pero la gestión es la misma [11:39–12:09].

### 16.4. Cómo saber si se está preparado: 20 exámenes de 25k

Antes de comprar la primera evaluación, Xavi propone recrear el plan en backtesting con **20 cuentas de 25.000 $**, un trade al día, solo Nueva York y el mismo riesgo [09:34–10:37]. El criterio no es el win rate aislado, sino cuántas de esas 20 se pasan y en cuánto tiempo:

- **11 de 20 en ~3 semanas** es un pass rate de "50 y poco por ciento" y está "superbién" [10:37].
- **4 de 20** significa que aún no se está preparado [10:37].
- **12–15 de 20** es muy bueno [10:37].
- No tardar cuatro meses; un mes para las primeras cuentas es aceptable, pero intentar no llegar a tres [11:07].

**Certeza:** EXPLÍCITO. Los umbrales son suyos y se presentan como orientación, no como fórmula estadística.

### 16.5. Cálculo de contratos: MNQ vs NQ

- **MNQ** es el micro Nasdaq; **NQ** es el Nasdaq "grande" o mini. "Un contrato del NQ equivale a 10 unidades del MNQ" [14:17].
- En el ejemplo, el mismo stop en NQ son 1.750 $ y en MNQ 170–201 $; por eso el NQ se usa cuando se quiere arriesgar mucho y el MNQ cuando se quiere arriesgar poco [14:49–15:19].
- El NQ no admite decimales: el mínimo es un contrato. Si se quiere arriesgar el equivalente a 0,7 NQ, se usan 7 MNQ [15:50].
- Para cuentas de 25k se prioriza el MNQ porque permite ajustar el riesgo con precisión [16:21].

**Procedimiento en plataforma:** se elige una orden limitada, se arrastra el stop a donde se cree que se invalida el trade, se lee el riesgo en dólares y se bajan los contratos hasta que quede en 250–300 $; entonces se entra a mercado y se colocan stop y take profit [16:52–18:27]. En la cuenta fondeada que muestra **no se pueden arrastrar** el stop y el take profit: se colocan con "vender" (sell stop) y "vender" (sell limit) desde el menú [18:57–20:00]. El break-even sí se puede mover arrastrando y confirmando [20:00].

**Certeza:** EXPLÍCITO en la proporción 1 NQ = 10 MNQ y en el procedimiento; las cifras concretas (1.750 $, 170–201 $, 265 $, 500 $) son del ejemplo y no se generalizan. El nombre de la plataforma no se confirma en la transcripción.

### 16.6. Escalado después del primer payout

Con esta gestión recomienda sacar **dos o tres payouts, o incluso cuatro**, antes de plantearse ir más agresivo: "yo empecé así, por eso os lo estoy recomendando" [20:31]. Después de esos payouts ya hay experiencia y se puede probar a escalar; anuncia un vídeo específico sobre cómo escalar después del primer payout y dice que con él se acaba el bootcamp [20:31–21:02].

**Certeza:** EXPLÍCITO. No fija una secuencia numérica de escalado; el vídeo queda pendiente.

### 16.7. Psicología: no compararse y construir la habilidad

El Día 39 insiste en que la comparación con traders que muestran 20 cuentas pasadas en dos días es engañosa: ellos tienen más experiencia, más payouts y más dinero; el alumno está en otra fase [02:38–03:09]. La gestión propuesta es lenta a propósito: "no hay prisa y nos centramos en construir la habilidad" [03:09–03:41]. Es la misma idea del Día 37 (eliminar la prisa) aplicada al tamaño de cuenta y al número de trades.

### 16.8. Evidencia

| Afirmación | Video | Timestamp | Tipo |
|---|---|---|---|
| Primera cuenta: 25k Flex (~48 €), target 1.250 $, pérdida máxima 1.000 $ | `cuGGWUk_kZI` | 05:14–05:46 | EXPLÍCITO / OBSERVADO |
| Riesgo 250–300 $ (~1 %), 1 trade, 1 sesión, 1 SL/día | `cuGGWUk_kZI` | 06:27–06:59 | EXPLÍCITO |
| Solo A+; si está confuso, apaga el ordenador | `cuGGWUk_kZI` | 06:59–07:31 | EXPLÍCITO |
| Tras pasar, mismo riesgo | `cuGGWUk_kZI` | 08:33–09:03 | EXPLÍCITO |
| Payout 25k: 5 días de 100 $ o más | `cuGGWUk_kZI` | 09:03 | EXPLÍCITO |
| 20 exámenes de 25k; 11/20 en 3 semanas es bueno; 4/20 no | `cuGGWUk_kZI` | 09:34–10:37 | EXPLÍCITO |
| 1 NQ = 10 MNQ; usar MNQ para precisión | `cuGGWUk_kZI` | 12:40–16:21 | EXPLÍCITO |
| Ajustar contratos hasta 250–300 $ de riesgo; entrar a mercado y colocar SL/TP | `cuGGWUk_kZI` | 16:52–18:27 | EXPLÍCITO |
| En fondeada no se arrastran SL/TP; se usan sell stop/sell limit | `cuGGWUk_kZI` | 18:57–20:00 | EXPLÍCITO |
| 2–3 o 4 payouts antes de escalar | `cuGGWUk_kZI` | 20:31 | EXPLÍCITO |
| No compararse con traders experimentados; construir la habilidad | `cuGGWUk_kZI` | 02:38–03:41 | EXPLÍCITO |

---

## 17. Noviembre 19 — Programa Lucid Live (`t59Q6xmocJA`, 2026-11-19)

Vídeo suelto del canal, fuera del bootcamp. Xavi explica el programa live de Lucid Trading, al que dice haberse movido hace un día. **Es información de plataforma**, no una regla de entrada; las cifras son suyas y él mismo pide que se le corrija si algo no está bien explicado [13:28–14:00].

### 17.1. Cuándo mueven a live y qué es

- "Me he decidido mover a live" [00:02]; le dejaron hacer su último retiro de 6.000 $ antes de moverlo [00:33–01:03].
- Al entrar, la firma ofrece aceptar el programa live o quedarse con una parte de los profits y un cooldown de 15 días [00:33–01:03].
- Su explicación del motivo: la firma mueve a live cuando ve que el trader retira más de lo que invierte [01:33–02:04].
- Regla general que cita de "la mayoría" de las firmas: mueven a live si se hacen más de cinco retiros con una sola cuenta [02:35]. **Su teoría** —que miran el balance agregado de todas las cuentas y no solo los retiros por cuenta— es propia y no está confirmada; él dice que lo movieron en la primera ronda de payouts con cinco cuentas [03:06–03:37]. **NO CONFIRMADO.**

### 17.2. Reglas del programa Lucid Live según él

| Tema | Lo que dice | Timestamp |
|---|---|---|
| Límites | Sin daily loss limit y sin consistencia | 04:40–05:11 |
| Único límite | MLL de 2.000 $ por cuenta | 05:11 |
| Tamaño real | Una live de 50k son 2.000 $ operables; cinco cuentas = 10.000 $ reales | 05:11 |
| Payouts | Payouts diarios; mínimo de retiro de 500 $ por cuenta | 04:40–05:44 |
| Colchón | Tras el primer retiro, mantener el balance por encima de 2.100 $ para conservar 2.000 $ de MLL | 06:15–07:19 |
| Bonus | Recurrente: cada 20 días operados y 4.000 $ de profit, 2.000 $ de bonus por cuenta; los días con 1 $ cuentan | 07:19–09:21 |
| Split | 90/10, como en las cuentas de fondeo | 08:21 |
| Cooldown | 15 días si se queman las cuentas live; hasta 2 meses si la firma considera que fue a propósito | 09:21–09:51 |
| Tamaño de contratos | 0–2.000 $: 2 minis o 20 micros; 2.000–4.000 $: 3 minis; más de 4.000 $: 4 minis | 12:57–13:28 |

**Certeza:** EXPLÍCITO como explicación del autor; las reglas de plataforma pueden cambiar y no están verificadas contra la letra de Lucid. El vídeo del Día 38 ya había presentado el programa live [18:47–20:50]; aquí solo se añade detalle del programa concreto.

### 17.3. Número de cuentas y escalado (`fSQbP8vxoKk`, 2026-12-17)

El vídeo de psicología del 2026-12-17 completa la parte de cuentas con una secuencia explícita: **empezar con una sola cuenta y una sola empresa** [04:08–04:39, 08:16–08:47]; si se escala, dentro de la misma empresa: "Es una empresa, una cuenta. Sacas payout, misma empresa, dos cuentas. Y con la misma hasta que no tengas cinco cuentas" [04:39]. Afirma que con cinco cuentas de una sola empresa se pueden sacar más de 10.000 $ al mes —cifra **NO CONFIRMADA**—. No recomienda empezar copiando cuentas ajenas [04:39–05:12]. Matiz sobre el backtesting: pide un plan backtesteado "mínimo... 2 años" [01:33–02:05], frente al "mínimo un año" del Día 36 [10:37–11:38]; se conserva como tensión en `11_PREGUNTAS_ABIERTAS.md` §14.

---

## 18. Noviembre 20 — Día de Opex (`eHoSWGJ8q8I`, 2026-11-20)

En el recap del 2026-11-20, Xavi dice: "es el vencimiento de opciones, por lo tanto, no me gusta" [00:02]; "un día donde el precio suele moverse muy mal, suele haber mucha volatilidad, muchos movimientos raros" [00:34]. Tras revisar la sesión de Nueva York —las 9:45 no manipularon y las continuaciones no eran válidas— decide: "directamente he querido evitar la sesión" [01:04–01:35]. Se añade como concepto contextual y regla de filtro de calendario con **un solo ejemplo**; no se generaliza a otras sesiones ni a los vencimientos trimestrales.

**Certeza:** EXPLÍCITO en el enunciado; alcance no confirmado.

---

## 19. Diciembre 26 — Trailing, hard trail y break-even en backtesting (`4n-gbAD_ujk`, 2026-12-26)

Sesión de backtesting (febrero de 2023, fuente secundaria) con una gestión más activa de lo habitual:

- **Trailing agresivo en data highs:** «Aquí tienes que hacer trailings agresivos porque muchas veces mechazos así de gordos y más de data high, muchas veces pueden actuar como un rejection block y te pueden mandar el precio abajo o se pueden ir a buscar mucho más tarde» [23:31]. El trade ejemplar salió a 1:2,5 [23:01].
- **Hard trail al 1:1:** «vamos a hacer un hard trail. Nos aseguramos el uno a uno» [45:08–45:41]; no estira el TP porque «ir una reversión ahí sin ser las 10 y teniendo estas velas de cinco minutos no era lo mejor, así que trailing al uno a uno» [45:41].
- **Cerrar el 1:1 tras el Judas Swing:** critica a quien «en vez de cerrar un uno a uno... se os va la flapa y empezáis a alargar el TP y a buscar un uno a diez» [34:03].
- **Break-even:** «Gap de 30 minutos y de 15 minutos es mi breakeven» [28:20]; en otro trade, tras tocar un gap de 3 minutos, mueve a break-even «porque es un gap de 15 de cinco minutos también» [44:05–44:36]; en un trade con el stop protegido no ve motivos para BE [16:15].
- **RR alto como capital propio:** «yo ahora estoy operando como si fuese una cuenta de capital propio. Estoy buscando movimientos supergrandes... este RR tan alto» [22:28]. Tensión con el 1:1 habitual (Día 26) en `11_PREGUNTAS_ABIERTAS.md` §15.
- **Dos stops y descanso:** «Dos stops, tío. Dos stops» [32:20]; «en vez de petar la cuenta el mismo día, descansas el finde, lunes no operas porque no ves nada y ahora que ves una buena operación, pum, TP» [46:43–47:15].
- **Reentry si hay stop hunt:** «Si se da stop hunting, voy a re-entro» [40:12].

**Certeza:** EXPLÍCITO en las formulaciones; OBSERVADO en los trades concretos. Fuente secundaria (no bootcamp).
