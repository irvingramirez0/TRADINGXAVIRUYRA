---
tipo: "regla"
titulo: "Trailing agresivo tras mechas grandes en un data high (rejection block)"
title: "Trailing agresivo tras mechas grandes en un data high (rejection block)"
confianza: "explícito"
estado: "vigente"
video: "4n-gbAD_ujk"
timestamp: "23:31"
id: 249
version: 1
---

> **Confianza:** explícito · **Estado:** vigente · **Versión:** 1

## Descripción

Cuando el trade llega a un data high y el precio deja mechas grandes, Xavi sube el stop de forma agresiva: esas mechas pueden actuar como rejection block y mandar el precio abajo o retrasar el objetivo.

## Contexto

Gestión del trade en backtesting (2026-12-26).

## Condiciones

El precio alcanza un data high y deja mechas grandes.

## Confirmaciones

'muchas veces mechazos así de gordos y más de data high, muchas veces pueden actuar como un rejection block' [23:31].

## Condiciones de entrada

No aplica.

## Invalidación

Si el precio sigue extendiendo sin rechazo, se deja correr.

## Gestión de riesgo

Trailing agresivo para proteger beneficios.

## Objetivos

El data high o más allá.

## Excepciones

Ejemplo de backtesting; no se formula como norma general.

## Notas

Sesión de backtesting del 2026-12-26 [23:01–23:31].

### Conceptos relacionados

- [[rejection-block|Rejection Block]]
- [[trailing-stop-dinamico|Trailing (stop dinámico)]]

## Evidencia

- «he hecho trailing agresivo» — `4n-gbAD_ujk` @ 23:01 (explícito)
- «muchas veces mechazos así de gordos y más de data high, muchas veces pueden actuar como un rejection block y te pueden mandar el precio abajo» — `4n-gbAD_ujk` @ 23:31 (explícito)

