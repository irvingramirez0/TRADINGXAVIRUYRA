---
tipo: "regla"
titulo: "EOD trailing: el piso sube con el balance y se detiene en 50k"
title: "EOD trailing: el piso sube con el balance y se detiene en 50k"
confianza: "explícito"
estado: "vigente"
video: "FGQl_qAAn_8"
timestamp: "10:16"
id: 226
version: 1
---

> **Confianza:** explícito · **Estado:** vigente · **Versión:** 1
- **Clase del bootcamp:** [[../bootcamp/dia-38|Día 38 — Cuentas de Fondeo]]

## Descripción

El límite de pérdida total no es fijo: sube con el balance (51.000 → 49.000; 52.000 → 50.000) y se detiene en 50.000, de modo que por encima de 52.000 el piso ya no sigue subiendo.

## Contexto

Reglas de la cuenta de fondeo (Día 38).

## Condiciones

Cuenta con trailing EOD.

## Confirmaciones

La tabla de la firma y el balance de la cuenta.

## Condiciones de entrada

No aplica.

## Invalidación

Asumir que el piso es fijo en 48.000 puede llevar a mantener pérdidas que queman la cuenta.

## Gestión de riesgo

El trailing condiciona el tamaño y la gestión en la fase fondeada.

## Objetivos

No aplica.

## Excepciones

En la evaluación importa menos porque el objetivo es llegar al profit target; en la fondeada es clave.

## Notas

Día 38 [09:46-12:30].

### Conceptos relacionados

- [[reglas-de-la-cuenta-de-fondeo-mll-dll-consistencia-eod-trailing|Reglas de la cuenta de fondeo (MLL, DLL, consistencia, EOD trailing)]]

## Evidencia

- «si la cuenta pasa a 51.000... tu máxima pérdida total sube a 49 para que siempre la diferencia sea de 2000» — `FGQl_qAAn_8` @ 10:16 (explícito)
- «la máxima pérdida total siempre va a ser de 2000 menos cuando tu balance esté por encima de 52.000... en 50 se para» — `FGQl_qAAn_8` @ 11:27 (explícito)

