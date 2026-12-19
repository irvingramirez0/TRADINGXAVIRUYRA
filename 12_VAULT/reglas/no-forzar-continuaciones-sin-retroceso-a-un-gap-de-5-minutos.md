---
tipo: "regla"
titulo: "No forzar continuaciones sin retroceso a un gap de 5 minutos"
title: "No forzar continuaciones sin retroceso a un gap de 5 minutos"
confianza: "explícito"
estado: "vigente"
video: "nn0byvt-TEU"
timestamp: "05:44"
id: 201
version: 1
---

> **Confianza:** explícito · **Estado:** vigente · **Versión:** 1
- **Clase del bootcamp:** [[../bootcamp/dia-32|Día 32 — Estrategia pt2: Continuaciones]]

## Descripción

Para hacer backtesting de continuaciones se sienta en 5m, se reduce el ruido y se espera; si no hay retroceso a un gap de 5m, se retira.

## Contexto

Procedimiento de backtesting y selección de continuaciones.

## Condiciones

Tendencia clara con DOL definido.

## Confirmaciones

Retroceso a un FVG de 5m y respuesta por inversión o respeto.

## Condiciones de entrada

Entrar solo cuando se da el retroceso y la inversión.

## Invalidación

Caída/subida sin retroceso: no operar.

## Gestión de riesgo

'Nos interesa estar en un trade el mínimo tiempo posible' [01:05].

## Objetivos

RR cortos; proteger al tocar una condición.

## Excepciones

No deroga la regla de sesión del alumno: el modelo sirve para Londres, pero la regla sigue siendo solo NY AM.

## Notas

Bootcamp Día 32 [05:44-10:52, 12:05].

### Conceptos relacionados

- [[fair-value-gap-fvg|Fair Value Gap (FVG)]]
- [[draw-on-liquidity-dol|Draw on Liquidity (DOL)]]
- [[sesion-de-londres|Sesión de Londres]]
- [[sesiones-de-mercado-asia-londres-nueva-york|Sesiones de mercado (Asia / Londres / Nueva York)]]
- [[continuacion-modelo-de-entrada|Continuación (modelo de entrada)]]

## Evidencia

- «Normalmente las continuaciones para backtesting lo que vamos a hacer es sentarnos en el gráfico de 5 minutos y no ver demasiada cosa» — `nn0byvt-TEU` @ 05:44 (explícito)

