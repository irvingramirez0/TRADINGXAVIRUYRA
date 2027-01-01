---
tipo: "regla"
titulo: "Hard trail al 1:1 cuando no se espera la reversión"
title: "Hard trail al 1:1 cuando no se espera la reversión"
confianza: "explícito"
estado: "vigente"
video: "4n-gbAD_ujk"
timestamp: "45:08"
id: 250
version: 1
---

> **Confianza:** explícito · **Estado:** vigente · **Versión:** 1

## Descripción

Si el precio llega al 1:1 y no hay contexto para buscar la reversión (no son las 10:00 y hay velas de 5 minutos fuertes), Xavi hace un «hard trail» para asegurarse el 1:1 en lugar de estirar el take profit.

## Contexto

Gestión del trade en backtesting (2026-12-26).

## Condiciones

El precio alcanza el 1:1; no son las 10:00 y hay velas de 5 minutos fuertes.

## Confirmaciones

'vamos a hacer un hard trail. Nos aseguramos el uno a uno' [45:08–45:41].

## Condiciones de entrada

No aplica.

## Invalidación

Si hay contexto de reversión (las 10:00 y estructura), se puede buscar más recorrido.

## Gestión de riesgo

Trailing hasta asegurar el 1:1.

## Objetivos

1:1.

## Excepciones

Ejemplo de backtesting.

## Notas

Sesión de backtesting del 2026-12-26 [45:08–45:41].

### Conceptos relacionados

- [[trailing-stop-dinamico|Trailing (stop dinámico)]]

## Evidencia

- «vamos a hacer un hard trail. Nos aseguramos el uno a uno» — `4n-gbAD_ujk` @ 45:08 (explícito)
- «ir una reversión ahí sin ser las 10 y teniendo estas velas de cinco minutos no era lo mejor, así que trailing al uno a uno» — `4n-gbAD_ujk` @ 45:41 (explícito)

