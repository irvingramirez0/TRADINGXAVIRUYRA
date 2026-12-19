---
tipo: "regla"
titulo: "Mech/MC Model: operar de liquidez externa a liquidez interna"
title: "Mech/MC Model: operar de liquidez externa a liquidez interna"
confianza: "explícito"
estado: "vigente"
video: "4UNnRvOSE30"
timestamp: "04:44"
id: 205
version: 1
---

> **Confianza:** explícito · **Estado:** vigente · **Versión:** 1
- **Clase del bootcamp:** [[../bootcamp/dia-33|Día 33 — Estrategia Pt3: Mech/MC Model]]

## Descripción

El trade se busca desde la liquidez externa (key levels y puntos de liquidez fuera del rango) hacia la liquidez interna (FVGs dentro del rango).

## Contexto

Selección del objetivo y del origen del movimiento.

## Condiciones

Key level en la parte externa del rango y FVG sin tocar en la interna.

## Confirmaciones

El precio toca el key level y reacciona con una inversión.

## Condiciones de entrada

Entrar tras la inversión, con el FVG interno como objetivo.

## Invalidación

Sin key level no hay modelo válido [18:21].

## Gestión de riesgo

No aplica directamente.

## Objetivos

FVG interno sin tocar.

## Excepciones

Ninguna documentada.

## Notas

Día 33 [04:44-05:46].

### Conceptos relacionados

- [[key-levels|Key Levels]]
- [[internal-external-liquidity|Internal / External Liquidity]]
- [[mech-mc-model|Mech/MC Model]]
- [[fair-value-gap-fvg|Fair Value Gap (FVG)]]

## Evidencia

- «ese alto es liquidez externa. Este bajo es liquidez externa y todo lo que está aquí dentro es liquidez interna» — `4UNnRvOSE30` @ 05:04 (explícito)

