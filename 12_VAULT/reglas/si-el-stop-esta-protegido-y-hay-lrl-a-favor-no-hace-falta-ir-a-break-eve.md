---
tipo: "regla"
titulo: "Si el stop está protegido y hay LRL a favor, no hace falta ir a break-even"
title: "Si el stop está protegido y hay LRL a favor, no hace falta ir a break-even"
confianza: "explícito"
estado: "vigente"
video: "dqls2omtc40"
timestamp: "35:05"
id: 247
version: 1
---

> **Confianza:** explícito · **Estado:** vigente · **Versión:** 1

## Descripción

En la sesión de backtesting del 2026-12-11, cuando el stop queda protegido detrás de un bajo que acaba de tocar gaps de 1h, 15m y 30m y en las 9:45, decide no mover a break-even aunque el precio retroceda: si el stop está protegido y hay low resistance liquidity a favor, sostiene que nada frena el trade.

## Contexto

Gestión del trade en backtesting (2026-12-11).

## Condiciones

El stop está protegido y hay low resistance liquidity a favor.

## Confirmaciones

Lo repite al salir del trade: 'sin necesidad de ir break even, repito, si tu stop está protegido...' [35:04].

## Condiciones de entrada

No aplica.

## Invalidación

Mover el stop a break-even cuando eso deja el trade sin espacio y el stop ya estaba protegido.

## Gestión de riesgo

Dejar el stop protegido y no tocarlo hasta el TP.

## Objetivos

1:1 o más según el caso.

## Excepciones

No prohíbe el break-even: mantiene las reglas de break-even estructural. En el mismo vídeo reconoce días en que aplicar break-even habría venido bien.

## Notas

Sesión de backtesting del 2026-12-11 [30:38, 35:04]. Precisión de la gestión de break-even.

### Conceptos relacionados

- [[low-resistance-liquidity-lrl|Low Resistance Liquidity (LRL)]]
- [[break-even-estructural|Break-even estructural]]
- [[liquidez-bsl-ssl|Liquidez (BSL/SSL)]]

## Evidencia

- «si os soy sincero, no hay motivos para ir break even» — `4n-gbAD_ujk` @ 16:15 (explícito)
- «yo no voy break even porque para mí el bajo está protegido» — `dqls2omtc40` @ 30:39 (explícito)
- «si tu stop está protegido y tienes el el los resistance liquidity, no hay nada que frene tu trade» — `dqls2omtc40` @ 35:05 (explícito)

