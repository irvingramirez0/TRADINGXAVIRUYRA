---
tipo: "regla"
titulo: "Gestión: asegurar parciales cuando se busca un RR alto"
title: "Gestión: asegurar parciales cuando se busca un RR alto"
confianza: "explícito"
estado: "vigente"
video: "edF6Tay8FrY"
timestamp: "14:40"
id: 215
version: 1
---

> **Confianza:** explícito · **Estado:** vigente · **Versión:** 1
- **Clase del bootcamp:** [[../bootcamp/dia-35|Día 35 — Backtesting practicando la estrategia]]

## Descripción

Cuando el take profit es muy ambicioso y no hay certeza de que el precio llegue, Xavi asegura parciales de forma progresiva (stop a +500 $, luego +1.000 $) en lugar de arriesgar todo el trade; en el ejemplo sale con ~1:1,5.

## Contexto

Gestión de trades con RR alto.

## Condiciones

RR objetivo muy superior al 1:1 y duda razonable sobre el recorrido completo.

## Confirmaciones

El precio se mueve a favor y permite subir el stop a niveles positivos.

## Condiciones de entrada

No aplica; gestión posterior a la entrada.

## Invalidación

Si el precio no avanza, se mantiene el stop original.

## Gestión de riesgo

Parciales progresivos: +500 $, +1.000 $; proteger el 1:1 cerca y dejar correr el resto.

## Objetivos

TP ambicioso o data highs.

## Excepciones

La secuencia concreta es del ejemplo; no es una regla fija.

## Notas

Día 35 [14:40-15:43, 21:32-22:35].

### Conceptos relacionados

- [[data-highs-lows|Data Highs / Lows]]

## Evidencia

- «estoy arriesgando 700 y mi take profit es de 2340... lo que hago es mi stop loss ponerlo en más 500» — `edF6Tay8FrY` @ 14:40 (explícito)
- «cuando vas a por un RR tan alto, lo mejor es irte asegurando dinero» — `edF6Tay8FrY` @ 15:43 (explícito)

