---
tipo: "regla"
titulo: "True manipulation: el S&P 500 debe quitar el bajo y estar dentro de un gap"
title: "True manipulation: el S&P 500 debe quitar el bajo y estar dentro de un gap"
confianza: "explícito"
estado: "vigente"
video: "edF6Tay8FrY"
timestamp: "24:10"
id: 213
version: 1
---

> **Confianza:** explícito · **Estado:** vigente · **Versión:** 1
- **Clase del bootcamp:** [[../bootcamp/dia-35|Día 35 — Backtesting practicando la estrategia]]

## Descripción

En el Día 35, Xavi descarta un trade con casi todo a favor porque el S&P 500 no había quitado el bajo y no estaba dentro de un gap de 5m/15m para distribuir: eso es lo que llama no tener true manipulation.

## Contexto

Chequeo operativo de true manipulation entre NQ y ES.

## Condiciones

El índice correlacionado (S&P 500) debe haber barrido el low relevante y estar dentro de un gap (5m/15m) para distribuir.

## Confirmaciones

Cuando el S&P 500 quita el bajo, el trade de continuación sí funciona.

## Condiciones de entrada

No entrar si el S&P 500 no confirma la manipulación verdadera.

## Invalidación

Si el S&P 500 no ha quitado el bajo o no está dentro de un gap, el setup se considera incompleto.

## Gestión de riesgo

No aplica; se evita la entrada.

## Objetivos

No aplica.

## Excepciones

No aclara si el chequeo se invierte para compras ni si vale cualquier gap.

## Notas

Día 35 [24:10-26:36]. Precisión del concepto True Manipulation.

### Conceptos relacionados

- [[true-manipulation|True Manipulation]]

## Evidencia

- «no tenemos true manipulation... el S&P 500 no ha quitado ese bajo y no está dentro de nada para distribuir» — `edF6Tay8FrY` @ 24:10 (explícito)

