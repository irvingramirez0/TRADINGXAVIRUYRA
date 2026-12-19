---
tipo: "regla"
titulo: "Si las 10 no manipulan el bajo, el bajo no está protegido"
title: "Si las 10 no manipulan el bajo, el bajo no está protegido"
confianza: "explícito"
estado: "vigente"
video: "edF6Tay8FrY"
timestamp: "12:37"
id: 214
version: 1
---

> **Confianza:** explícito · **Estado:** vigente · **Versión:** 1
- **Clase del bootcamp:** [[../bootcamp/dia-35|Día 35 — Backtesting practicando la estrategia]]

## Descripción

Si la apertura de las 10 no manipula el bajo (deja bajos iguales y abre directamente hacia arriba), la distribución no es buena y el bajo no queda protegido; no se considera una manipulación válida de las 10.

## Contexto

Validación de la manipulación de las 10.

## Condiciones

Debe haber un barrido/manipulación clara del bajo y un open bajo -> cierre alto (o al revés para cortos).

## Confirmaciones

En el ejemplo, la falta de manipulación hace que el bajo no esté protegido y el movimiento no sea limpio.

## Condiciones de entrada

Solo si la vela de las 10 manipula de verdad el extremo.

## Invalidación

Bajos iguales y apertura directa en la dirección del trade = distribución mala.

## Gestión de riesgo

No aplica; se evita la entrada.

## Objetivos

No aplica.

## Excepciones

Ninguna documentada.

## Notas

Día 35 [12:37-13:07].

## Evidencia

- «no me ha gustado que el open de las 10 haya sido directamente para arriba... no hemos manipulado ese bajo, hemos dejado bajos iguales... la distribución no ha sido buena» — `edF6Tay8FrY` @ 12:37 (explícito)

