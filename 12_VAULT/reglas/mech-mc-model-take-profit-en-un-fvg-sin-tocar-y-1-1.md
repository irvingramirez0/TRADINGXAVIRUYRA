---
tipo: "regla"
titulo: "Mech/MC Model: take profit en un FVG sin tocar y 1:1"
title: "Mech/MC Model: take profit en un FVG sin tocar y 1:1"
confianza: "explícito"
estado: "vigente"
video: "4UNnRvOSE30"
timestamp: "02:38"
id: 204
version: 1
---

> **Confianza:** explícito · **Estado:** vigente · **Versión:** 1
- **Clase del bootcamp:** [[../bootcamp/dia-33|Día 33 — Estrategia Pt3: Mech/MC Model]]

## Descripción

En el Mech/MC Model el objetivo es el fair value gap que no se ha tocado; se busca el 1:1 y se acepta break-even si el precio no da el TP, sin intentar capturar el movimiento completo.

## Contexto

Sistemas de entrada; gestión del objetivo.

## Condiciones

Key level tocado y FVG sin filear como condición; entrada tras inversión de la manipulation leg.

## Confirmaciones

La inversión del FVG confirma que el precio quiere ir a buscar el gap objetivo [10:25].

## Condiciones de entrada

Solo con key level y alineación con tiempo y precio.

## Invalidación

Si el FVG ya se ha tocado deja de ser objetivo; si la estructura es mala, no es un modelo válido.

## Gestión de riesgo

Al tocar el objetivo mueve stop a break-even; si no da el TP, acepta el BE [11:27-11:58].

## Objetivos

El FVG sin tocar; 1:1 como ejemplo [11:27].

## Excepciones

No sabe con certeza si habrá reversión o solo retroceso [01:07]; por eso no estira el TP.

## Notas

Día 33 [02:38, 10:25-11:58].

### Conceptos relacionados

- [[fair-value-gap-fvg|Fair Value Gap (FVG)]]
- [[mech-mc-model|Mech/MC Model]]
- [[manipulation-leg|Manipulation leg]]
- [[key-levels|Key Levels]]

## Evidencia

- «A mí no me interesa un movimiento de 1000 puntos porque quiero tener un porcentaje de acierto alto» — `4UNnRvOSE30` @ 02:38 (explícito)
- «vamos a ponerlo en la mecha del rango y estiramos un poquito el take profit cuando se toque el gap de 30 minutos» — `4UNnRvOSE30` @ 11:27 (explícito)
- «si no nos vamos break even... por dos titics... no pasa nada» — `4UNnRvOSE30` @ 11:47 (explícito)

