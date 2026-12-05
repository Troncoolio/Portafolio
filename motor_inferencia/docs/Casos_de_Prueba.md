---
title: "Casos de prueba · Motor de inferencia"
---

# Motor de inferencia — Casos de prueba

**Inteligencia Artificial · Unidad 3 · Actividad: Programa motor de inferencia**

Este documento describe los casos de prueba con los que se verificó el programa. Todos se pueden repetir con:

```
python pruebas.py
```

El script compara el **resultado esperado** (éxito o fracaso, y las reglas que llevan a la meta) con el **resultado obtenido**, y guarda la traza completa de cada caso en la carpeta `casos_prueba/`.

## Resumen

| Caso | Descripción | Encadenamiento | Esperado | Obtenido | Reglas que llevaron a la meta | Estado |
|---|---|---|---|---|---|---|
| CP01 | Animales: identificar un guepardo (hacia adelante) | Adelante | Éxito | Éxito | R1, R5, R9 | ✅ Pasa |
| CP02 | Animales: identificar un guepardo (hacia atrás) | Atrás | Éxito | Éxito | R1, R5, R9 | ✅ Pasa |
| CP03 | Animales: cebra; hacia atrás prueba R1 (falla) y luego R2 para 'mamifero' | Atrás | Éxito | Éxito | R2, R7, R12 | ✅ Pasa |
| CP04 | Animales: pingüino sin el hecho 'plumaje blanco con negro' (hacia adelante) | Adelante | Fracaso | Fracaso | — | ✅ Pasa |
| CP05 | Animales: pingüino sin el hecho 'plumaje blanco con negro' (hacia atrás) | Atrás | Fracaso | Fracaso | — | ✅ Pasa |
| CP06 | Auto: tanque vacío -> recomendar cargar gasolina (hacia adelante) | Adelante | Éxito | Éxito | R4, R6, R9 | ✅ Pasa |
| CP07 | Auto: 'llevar al taller' se prueba con R10 (falla) y después con R11 (hacia atrás) | Atrás | Éxito | Éxito | R3, R11 | ✅ Pasa |
| CP08 | Letras: meta K con conjunto conflicto de varias reglas (hacia adelante) | Adelante | Éxito | Éxito | R1, R2, R3, R4, R5, R8 | ✅ Pasa |
| CP09 | Letras: meta K (hacia atrás) | Atrás | Éxito | Éxito | R1, R2, R3, R4, R5, R8 | ✅ Pasa |
| CP10 | Letras: meta H; R5 falla y se usa R7 (retroceso, hacia atrás) | Atrás | Éxito | Éxito | R6, R7 | ✅ Pasa |
| CP11 | Letras: meta L sin hechos; detecta el ciclo K <-> L y fracasa (hacia atrás) | Atrás | Fracaso | Fracaso | — | ✅ Pasa |
| CP12 | Letras: meta Z inalcanzable (hacia adelante) | Adelante | Fracaso | Fracaso | — | ✅ Pasa |
| CP13 | Letras: la meta ya está en la base de hechos inicial | Adelante | Éxito | Éxito | — | ✅ Pasa |
| CP14 | Animales: preguntar al usuario los hechos desconocidos (hacia atrás) | Atrás | Éxito | Éxito | R1, R5, R10 | ✅ Pasa |
| CP15 | Archivo con errores de sintaxis (`reglas/errores.txt`) | — | Se rechaza e indica cada error | Se rechaza e indica cada error | — | ✅ Pasa |
| CP16 | Sintaxis alternativa: `IF a AND b THEN c`, `SI a & b -> c` | — | Se reconocen como `SI a Y b ENTONCES c` | Igual | — | ✅ Pasa |

**Resultado: 16 de 16 casos de prueba correctos.**

## Qué cubre cada grupo de pruebas

* **Éxito con ambos encadenamientos** sobre el mismo problema (CP01–CP02, CP08–CP09): los dos mecanismos llegan a la misma meta con la misma cadena de reglas.
* **Retroceso** en encadenamiento hacia atrás (CP03, CP07, CP10): la primera regla del conjunto conflicto falla y el motor prueba la siguiente.
* **Fracaso** por falta de un hecho (CP04–CP05), por una meta inalcanzable (CP12) y por un **ciclo** entre reglas (CP11), que el motor detecta sin entrar en un ciclo infinito.
* **Casos límite:** meta ya presente en la base de hechos (CP13) y preguntar al usuario los hechos desconocidos (CP14).
* **Validación de entradas:** archivo con errores de sintaxis (CP15) y palabras clave alternativas (CP16).

## Detalle de cada caso

### CP01 · Animales: identificar un guepardo (hacia adelante)

| Entrada | Valor |
|---|---|
| Archivo de reglas | `reglas/animales.txt` |
| Base de hechos inicial | tiene pelo, come carne, color pardo, tiene manchas oscuras |
| Objetivo meta | guepardo |
| Encadenamiento | hacia adelante |
| **Resultado esperado** | Éxito; reglas: R1, R5, R9 |
| **Resultado obtenido** | Éxito; reglas: R1, R5, R9 |
| Estado | ✅ Pasa |

**Traza del programa:**

```
======================================================================
ENCADENAMIENTO HACIA ADELANTE
======================================================================
Meta: guepardo
Base de hechos inicial: { tiene pelo, come carne, color pardo, tiene manchas oscuras }
Resolución de conflictos: se selecciona la primera regla del conjunto conflicto (orden de las reglas).

--- Iteración 1 --------------------------------------------------
Base de hechos:      { tiene pelo, come carne, color pardo, tiene manchas oscuras }
Conjunto conflicto:  { R1 }
Regla seleccionada:  R1
Regla disparada:     R1: SI tiene pelo ENTONCES mamifero
Nuevo hecho:         mamifero
Base de hechos:      { tiene pelo, come carne, color pardo, tiene manchas oscuras, mamifero }

--- Iteración 2 --------------------------------------------------
Base de hechos:      { tiene pelo, come carne, color pardo, tiene manchas oscuras, mamifero }
Conjunto conflicto:  { R5 }
Regla seleccionada:  R5
Regla disparada:     R5: SI mamifero Y come carne ENTONCES carnivoro
Nuevo hecho:         carnivoro
Base de hechos:      { tiene pelo, come carne, color pardo, tiene manchas oscuras, mamifero, carnivoro }

--- Iteración 3 --------------------------------------------------
Base de hechos:      { tiene pelo, come carne, color pardo, tiene manchas oscuras, mamifero, carnivoro }
Conjunto conflicto:  { R9 }
Regla seleccionada:  R9
Regla disparada:     R9: SI carnivoro Y color pardo Y tiene manchas oscuras ENTONCES guepardo
Nuevo hecho:         guepardo
Base de hechos:      { tiene pelo, come carne, color pardo, tiene manchas oscuras, mamifero, carnivoro, guepardo }
La meta 'guepardo' ya está en la base de hechos.

======================================================================
RESULTADO
======================================================================
ÉXITO: la meta 'guepardo' fue validada.
Base de hechos final: { tiene pelo, come carne, color pardo, tiene manchas oscuras, mamifero, carnivoro, guepardo }
Reglas disparadas (en orden): { R1, R5, R9 }
Reglas que llevaron a la meta:
    R1: SI tiene pelo ENTONCES mamifero
    R5: SI mamifero Y come carne ENTONCES carnivoro
    R9: SI carnivoro Y color pardo Y tiene manchas oscuras ENTONCES guepardo
======================================================================
```

### CP02 · Animales: identificar un guepardo (hacia atrás)

| Entrada | Valor |
|---|---|
| Archivo de reglas | `reglas/animales.txt` |
| Base de hechos inicial | tiene pelo, come carne, color pardo, tiene manchas oscuras |
| Objetivo meta | guepardo |
| Encadenamiento | hacia atrás |
| **Resultado esperado** | Éxito; reglas: R1, R5, R9 |
| **Resultado obtenido** | Éxito; reglas: R1, R5, R9 |
| Estado | ✅ Pasa |

**Traza del programa:**

```
======================================================================
ENCADENAMIENTO HACIA ATRÁS
======================================================================
Meta: guepardo
Base de hechos inicial: { tiene pelo, come carne, color pardo, tiene manchas oscuras }
Resolución de conflictos: se prueban las reglas del conjunto conflicto en orden.

Meta: guepardo
  Conjunto conflicto (reglas que concluyen 'guepardo'): { R9 }
  Regla seleccionada: R9: SI carnivoro Y color pardo Y tiene manchas oscuras ENTONCES guepardo
  Nuevas metas: { carnivoro, color pardo, tiene manchas oscuras }
    Meta: carnivoro
      Conjunto conflicto (reglas que concluyen 'carnivoro'): { R5, R6 }
      Regla seleccionada: R5: SI mamifero Y come carne ENTONCES carnivoro
      Nuevas metas: { mamifero, come carne }
        Meta: mamifero
          Conjunto conflicto (reglas que concluyen 'mamifero'): { R1, R2 }
          Regla seleccionada: R1: SI tiene pelo ENTONCES mamifero
          Nuevas metas: { tiene pelo }
            Meta: tiene pelo
              [OK] 'tiene pelo' está en la base de hechos.
          Regla disparada: R1  ->  se agrega 'mamifero' a la base de hechos
          Base de hechos: { tiene pelo, come carne, color pardo, tiene manchas oscuras, mamifero }
        Meta: come carne
          [OK] 'come carne' está en la base de hechos.
      Regla disparada: R5  ->  se agrega 'carnivoro' a la base de hechos
      Base de hechos: { tiene pelo, come carne, color pardo, tiene manchas oscuras, mamifero, carnivoro }
    Meta: color pardo
      [OK] 'color pardo' está en la base de hechos.
    Meta: tiene manchas oscuras
      [OK] 'tiene manchas oscuras' está en la base de hechos.
  Regla disparada: R9  ->  se agrega 'guepardo' a la base de hechos
  Base de hechos: { tiene pelo, come carne, color pardo, tiene manchas oscuras, mamifero, carnivoro, guepardo }

======================================================================
RESULTADO
======================================================================
ÉXITO: la meta 'guepardo' fue validada.
Base de hechos final: { tiene pelo, come carne, color pardo, tiene manchas oscuras, mamifero, carnivoro, guepardo }
Reglas disparadas (en orden): { R1, R5, R9 }
Reglas que llevaron a la meta:
    R1: SI tiene pelo ENTONCES mamifero
    R5: SI mamifero Y come carne ENTONCES carnivoro
    R9: SI carnivoro Y color pardo Y tiene manchas oscuras ENTONCES guepardo
======================================================================
```

### CP03 · Animales: cebra; hacia atrás prueba R1 (falla) y luego R2 para 'mamifero'

| Entrada | Valor |
|---|---|
| Archivo de reglas | `reglas/animales.txt` |
| Base de hechos inicial | da leche, tiene pezunas, tiene rayas negras |
| Objetivo meta | cebra |
| Encadenamiento | hacia atrás |
| **Resultado esperado** | Éxito; reglas: R2, R7, R12 |
| **Resultado obtenido** | Éxito; reglas: R2, R7, R12 |
| Estado | ✅ Pasa |

**Traza del programa:**

```
======================================================================
ENCADENAMIENTO HACIA ATRÁS
======================================================================
Meta: cebra
Base de hechos inicial: { da leche, tiene pezunas, tiene rayas negras }
Resolución de conflictos: se prueban las reglas del conjunto conflicto en orden.

Meta: cebra
  Conjunto conflicto (reglas que concluyen 'cebra'): { R12 }
  Regla seleccionada: R12: SI ungulado Y tiene rayas negras ENTONCES cebra
  Nuevas metas: { ungulado, tiene rayas negras }
    Meta: ungulado
      Conjunto conflicto (reglas que concluyen 'ungulado'): { R7, R8 }
      Regla seleccionada: R7: SI mamifero Y tiene pezunas ENTONCES ungulado
      Nuevas metas: { mamifero, tiene pezunas }
        Meta: mamifero
          Conjunto conflicto (reglas que concluyen 'mamifero'): { R1, R2 }
          Regla seleccionada: R1: SI tiene pelo ENTONCES mamifero
          Nuevas metas: { tiene pelo }
            Meta: tiene pelo
              Conjunto conflicto (reglas que concluyen 'tiene pelo'): { } (vacío)
              [X] 'tiene pelo' no está en la base de hechos y ninguna regla lo concluye.
          [X] R1 no se puede disparar. Conjunto conflicto restante: { R2 }
          Regla seleccionada: R2: SI da leche ENTONCES mamifero
          Nuevas metas: { da leche }
            Meta: da leche
              [OK] 'da leche' está en la base de hechos.
          Regla disparada: R2  ->  se agrega 'mamifero' a la base de hechos
          Base de hechos: { da leche, tiene pezunas, tiene rayas negras, mamifero }
        Meta: tiene pezunas
          [OK] 'tiene pezunas' está en la base de hechos.
      Regla disparada: R7  ->  se agrega 'ungulado' a la base de hechos
      Base de hechos: { da leche, tiene pezunas, tiene rayas negras, mamifero, ungulado }
    Meta: tiene rayas negras
      [OK] 'tiene rayas negras' está en la base de hechos.
  Regla disparada: R12  ->  se agrega 'cebra' a la base de hechos
  Base de hechos: { da leche, tiene pezunas, tiene rayas negras, mamifero, ungulado, cebra }

======================================================================
RESULTADO
======================================================================
ÉXITO: la meta 'cebra' fue validada.
Base de hechos final: { da leche, tiene pezunas, tiene rayas negras, mamifero, ungulado, cebra }
Reglas disparadas (en orden): { R2, R7, R12 }
Reglas que llevaron a la meta:
    R2: SI da leche ENTONCES mamifero
    R7: SI mamifero Y tiene pezunas ENTONCES ungulado
    R12: SI ungulado Y tiene rayas negras ENTONCES cebra
======================================================================
```

### CP04 · Animales: pingüino sin el hecho 'plumaje blanco con negro' (hacia adelante)

| Entrada | Valor |
|---|---|
| Archivo de reglas | `reglas/animales.txt` |
| Base de hechos inicial | tiene plumas, no vuela, nada |
| Objetivo meta | pinguino |
| Encadenamiento | hacia adelante |
| **Resultado esperado** | Fracaso; reglas: — |
| **Resultado obtenido** | Fracaso; reglas: — |
| Estado | ✅ Pasa |

**Traza del programa:**

```
======================================================================
ENCADENAMIENTO HACIA ADELANTE
======================================================================
Meta: pinguino
Base de hechos inicial: { tiene plumas, no vuela, nada }
Resolución de conflictos: se selecciona la primera regla del conjunto conflicto (orden de las reglas).

--- Iteración 1 --------------------------------------------------
Base de hechos:      { tiene plumas, no vuela, nada }
Conjunto conflicto:  { R3 }
Regla seleccionada:  R3
Regla disparada:     R3: SI tiene plumas ENTONCES ave
Nuevo hecho:         ave
Base de hechos:      { tiene plumas, no vuela, nada, ave }

--- Iteración 2 --------------------------------------------------
Base de hechos:      { tiene plumas, no vuela, nada, ave }
Conjunto conflicto:  { } (vacío)
El conjunto conflicto está vacío: no se pueden deducir más hechos.

======================================================================
RESULTADO
======================================================================
FRACASO: la meta 'pinguino' NO se pudo validar con las reglas y hechos dados.
Base de hechos final: { tiene plumas, no vuela, nada, ave }
Reglas disparadas (en orden): { R3 }
======================================================================
```

### CP05 · Animales: pingüino sin el hecho 'plumaje blanco con negro' (hacia atrás)

| Entrada | Valor |
|---|---|
| Archivo de reglas | `reglas/animales.txt` |
| Base de hechos inicial | tiene plumas, no vuela, nada |
| Objetivo meta | pinguino |
| Encadenamiento | hacia atrás |
| **Resultado esperado** | Fracaso; reglas: — |
| **Resultado obtenido** | Fracaso; reglas: — |
| Estado | ✅ Pasa |

**Traza del programa:**

```
======================================================================
ENCADENAMIENTO HACIA ATRÁS
======================================================================
Meta: pinguino
Base de hechos inicial: { tiene plumas, no vuela, nada }
Resolución de conflictos: se prueban las reglas del conjunto conflicto en orden.

Meta: pinguino
  Conjunto conflicto (reglas que concluyen 'pinguino'): { R14 }
  Regla seleccionada: R14: SI ave Y no vuela Y nada Y plumaje blanco con negro ENTONCES pinguino
  Nuevas metas: { ave, no vuela, nada, plumaje blanco con negro }
    Meta: ave
      Conjunto conflicto (reglas que concluyen 'ave'): { R3, R4 }
      Regla seleccionada: R3: SI tiene plumas ENTONCES ave
      Nuevas metas: { tiene plumas }
        Meta: tiene plumas
          [OK] 'tiene plumas' está en la base de hechos.
      Regla disparada: R3  ->  se agrega 'ave' a la base de hechos
      Base de hechos: { tiene plumas, no vuela, nada, ave }
    Meta: no vuela
      [OK] 'no vuela' está en la base de hechos.
    Meta: nada
      [OK] 'nada' está en la base de hechos.
    Meta: plumaje blanco con negro
      Conjunto conflicto (reglas que concluyen 'plumaje blanco con negro'): { } (vacío)
      [X] 'plumaje blanco con negro' no está en la base de hechos y ninguna regla lo concluye.
  [X] R14 no se puede disparar. Conjunto conflicto restante: { } (vacío)
  [X] Ninguna regla permitió demostrar 'pinguino'.

======================================================================
RESULTADO
======================================================================
FRACASO: la meta 'pinguino' NO se pudo validar con las reglas y hechos dados.
Base de hechos final: { tiene plumas, no vuela, nada, ave }
Reglas disparadas (en orden): { R3 }
======================================================================
```

### CP06 · Auto: tanque vacío -> recomendar cargar gasolina (hacia adelante)

| Entrada | Valor |
|---|---|
| Archivo de reglas | `reglas/diagnostico_auto.txt` |
| Base de hechos inicial | gira el motor, no arranca, no huele a gasolina, indicador marca vacio |
| Objetivo meta | recomendar cargar gasolina |
| Encadenamiento | hacia adelante |
| **Resultado esperado** | Éxito; reglas: R4, R6, R9 |
| **Resultado obtenido** | Éxito; reglas: R4, R6, R9 |
| Estado | ✅ Pasa |

**Traza del programa:**

```
======================================================================
ENCADENAMIENTO HACIA ADELANTE
======================================================================
Meta: recomendar cargar gasolina
Base de hechos inicial: { gira el motor, no arranca, no huele a gasolina, indicador marca vacio }
Resolución de conflictos: se selecciona la primera regla del conjunto conflicto (orden de las reglas).

--- Iteración 1 --------------------------------------------------
Base de hechos:      { gira el motor, no arranca, no huele a gasolina, indicador marca vacio }
Conjunto conflicto:  { R4 }
Regla seleccionada:  R4
Regla disparada:     R4: SI gira el motor Y no arranca Y no huele a gasolina ENTONCES sin combustible
Nuevo hecho:         sin combustible
Base de hechos:      { gira el motor, no arranca, no huele a gasolina, indicador marca vacio, sin combustible }

--- Iteración 2 --------------------------------------------------
Base de hechos:      { gira el motor, no arranca, no huele a gasolina, indicador marca vacio, sin combustible }
Conjunto conflicto:  { R6 }
Regla seleccionada:  R6
Regla disparada:     R6: SI sin combustible Y indicador marca vacio ENTONCES tanque vacio
Nuevo hecho:         tanque vacio
Base de hechos:      { gira el motor, no arranca, no huele a gasolina, indicador marca vacio, sin combustible, tanque vacio }

--- Iteración 3 --------------------------------------------------
Base de hechos:      { gira el motor, no arranca, no huele a gasolina, indicador marca vacio, sin combustible, tanque vacio }
Conjunto conflicto:  { R9 }
Regla seleccionada:  R9
Regla disparada:     R9: SI tanque vacio ENTONCES recomendar cargar gasolina
Nuevo hecho:         recomendar cargar gasolina
Base de hechos:      { gira el motor, no arranca, no huele a gasolina, indicador marca vacio, sin combustible, tanque vacio, recomendar cargar gasolina }
La meta 'recomendar cargar gasolina' ya está en la base de hechos.

======================================================================
RESULTADO
======================================================================
ÉXITO: la meta 'recomendar cargar gasolina' fue validada.
Base de hechos final: { gira el motor, no arranca, no huele a gasolina, indicador marca vacio, sin combustible, tanque vacio, recomendar cargar gasolina }
Reglas disparadas (en orden): { R4, R6, R9 }
Reglas que llevaron a la meta:
    R4: SI gira el motor Y no arranca Y no huele a gasolina ENTONCES sin combustible
    R6: SI sin combustible Y indicador marca vacio ENTONCES tanque vacio
    R9: SI tanque vacio ENTONCES recomendar cargar gasolina
======================================================================
```

### CP07 · Auto: 'llevar al taller' se prueba con R10 (falla) y después con R11 (hacia atrás)

| Entrada | Valor |
|---|---|
| Archivo de reglas | `reglas/diagnostico_auto.txt` |
| Base de hechos inicial | no gira el motor, luces encienden |
| Objetivo meta | recomendar llevar al taller |
| Encadenamiento | hacia atrás |
| **Resultado esperado** | Éxito; reglas: R3, R11 |
| **Resultado obtenido** | Éxito; reglas: R3, R11 |
| Estado | ✅ Pasa |

**Traza del programa:**

```
======================================================================
ENCADENAMIENTO HACIA ATRÁS
======================================================================
Meta: recomendar llevar al taller
Base de hechos inicial: { no gira el motor, luces encienden }
Resolución de conflictos: se prueban las reglas del conjunto conflicto en orden.

Meta: recomendar llevar al taller
  Conjunto conflicto (reglas que concluyen 'recomendar llevar al taller'): { R10, R11 }
  Regla seleccionada: R10: SI falla en bomba de gasolina ENTONCES recomendar llevar al taller
  Nuevas metas: { falla en bomba de gasolina }
    Meta: falla en bomba de gasolina
      Conjunto conflicto (reglas que concluyen 'falla en bomba de gasolina'): { R5 }
      Regla seleccionada: R5: SI sin combustible Y indicador marca lleno ENTONCES falla en bomba de gasolina
      Nuevas metas: { sin combustible, indicador marca lleno }
        Meta: sin combustible
          Conjunto conflicto (reglas que concluyen 'sin combustible'): { R4 }
          Regla seleccionada: R4: SI gira el motor Y no arranca Y no huele a gasolina ENTONCES sin combustible
          Nuevas metas: { gira el motor, no arranca, no huele a gasolina }
            Meta: gira el motor
              Conjunto conflicto (reglas que concluyen 'gira el motor'): { } (vacío)
              [X] 'gira el motor' no está en la base de hechos y ninguna regla lo concluye.
          [X] R4 no se puede disparar. Conjunto conflicto restante: { } (vacío)
          [X] Ninguna regla permitió demostrar 'sin combustible'.
      [X] R5 no se puede disparar. Conjunto conflicto restante: { } (vacío)
      [X] Ninguna regla permitió demostrar 'falla en bomba de gasolina'.
  [X] R10 no se puede disparar. Conjunto conflicto restante: { R11 }
  Regla seleccionada: R11: SI falla en motor de arranque ENTONCES recomendar llevar al taller
  Nuevas metas: { falla en motor de arranque }
    Meta: falla en motor de arranque
      Conjunto conflicto (reglas que concluyen 'falla en motor de arranque'): { R3 }
      Regla seleccionada: R3: SI no gira el motor Y luces encienden ENTONCES falla en motor de arranque
      Nuevas metas: { no gira el motor, luces encienden }
        Meta: no gira el motor
          [OK] 'no gira el motor' está en la base de hechos.
        Meta: luces encienden
          [OK] 'luces encienden' está en la base de hechos.
      Regla disparada: R3  ->  se agrega 'falla en motor de arranque' a la base de hechos
      Base de hechos: { no gira el motor, luces encienden, falla en motor de arranque }
  Regla disparada: R11  ->  se agrega 'recomendar llevar al taller' a la base de hechos
  Base de hechos: { no gira el motor, luces encienden, falla en motor de arranque, recomendar llevar al taller }

======================================================================
RESULTADO
======================================================================
ÉXITO: la meta 'recomendar llevar al taller' fue validada.
Base de hechos final: { no gira el motor, luces encienden, falla en motor de arranque, recomendar llevar al taller }
Reglas disparadas (en orden): { R3, R11 }
Reglas que llevaron a la meta:
    R3: SI no gira el motor Y luces encienden ENTONCES falla en motor de arranque
    R11: SI falla en motor de arranque ENTONCES recomendar llevar al taller
======================================================================
```

### CP08 · Letras: meta K con conjunto conflicto de varias reglas (hacia adelante)

| Entrada | Valor |
|---|---|
| Archivo de reglas | `reglas/letras.txt` |
| Base de hechos inicial | A, B, D |
| Objetivo meta | K |
| Encadenamiento | hacia adelante |
| **Resultado esperado** | Éxito; reglas: R1, R2, R3, R4, R5, R8 |
| **Resultado obtenido** | Éxito; reglas: R1, R2, R3, R4, R5, R8 |
| Estado | ✅ Pasa |

**Traza del programa:**

```
======================================================================
ENCADENAMIENTO HACIA ADELANTE
======================================================================
Meta: k
Base de hechos inicial: { a, b, d }
Resolución de conflictos: se selecciona la primera regla del conjunto conflicto (orden de las reglas).

--- Iteración 1 --------------------------------------------------
Base de hechos:      { a, b, d }
Conjunto conflicto:  { R1, R3, R6 }
Regla seleccionada:  R1
Regla disparada:     R1: SI a Y b ENTONCES c
Nuevo hecho:         c
Base de hechos:      { a, b, d, c }

--- Iteración 2 --------------------------------------------------
Base de hechos:      { a, b, d, c }
Conjunto conflicto:  { R2, R3, R6 }
Regla seleccionada:  R2
Regla disparada:     R2: SI c Y d ENTONCES e
Nuevo hecho:         e
Base de hechos:      { a, b, d, c, e }

--- Iteración 3 --------------------------------------------------
Base de hechos:      { a, b, d, c, e }
Conjunto conflicto:  { R3, R6 }
Regla seleccionada:  R3
Regla disparada:     R3: SI b Y d ENTONCES f
Nuevo hecho:         f
Base de hechos:      { a, b, d, c, e, f }

--- Iteración 4 --------------------------------------------------
Base de hechos:      { a, b, d, c, e, f }
Conjunto conflicto:  { R4, R6 }
Regla seleccionada:  R4
Regla disparada:     R4: SI f ENTONCES g
Nuevo hecho:         g
Base de hechos:      { a, b, d, c, e, f, g }

--- Iteración 5 --------------------------------------------------
Base de hechos:      { a, b, d, c, e, f, g }
Conjunto conflicto:  { R5, R6 }
Regla seleccionada:  R5
Regla disparada:     R5: SI e Y g ENTONCES h
Nuevo hecho:         h
Base de hechos:      { a, b, d, c, e, f, g, h }

--- Iteración 6 --------------------------------------------------
Base de hechos:      { a, b, d, c, e, f, g, h }
Conjunto conflicto:  { R6, R8 }
Regla seleccionada:  R6
Regla disparada:     R6: SI a ENTONCES i
Nuevo hecho:         i
Base de hechos:      { a, b, d, c, e, f, g, h, i }

--- Iteración 7 --------------------------------------------------
Base de hechos:      { a, b, d, c, e, f, g, h, i }
Conjunto conflicto:  { R8 }
Regla seleccionada:  R8
Regla disparada:     R8: SI h ENTONCES k
Nuevo hecho:         k
Base de hechos:      { a, b, d, c, e, f, g, h, i, k }
La meta 'k' ya está en la base de hechos.

======================================================================
RESULTADO
======================================================================
ÉXITO: la meta 'k' fue validada.
Base de hechos final: { a, b, d, c, e, f, g, h, i, k }
Reglas disparadas (en orden): { R1, R2, R3, R4, R5, R6, R8 }
Reglas que llevaron a la meta:
    R1: SI a Y b ENTONCES c
    R2: SI c Y d ENTONCES e
    R3: SI b Y d ENTONCES f
    R4: SI f ENTONCES g
    R5: SI e Y g ENTONCES h
    R8: SI h ENTONCES k
======================================================================
```

### CP09 · Letras: meta K (hacia atrás)

| Entrada | Valor |
|---|---|
| Archivo de reglas | `reglas/letras.txt` |
| Base de hechos inicial | A, B, D |
| Objetivo meta | K |
| Encadenamiento | hacia atrás |
| **Resultado esperado** | Éxito; reglas: R1, R2, R3, R4, R5, R8 |
| **Resultado obtenido** | Éxito; reglas: R1, R2, R3, R4, R5, R8 |
| Estado | ✅ Pasa |

**Traza del programa:**

```
======================================================================
ENCADENAMIENTO HACIA ATRÁS
======================================================================
Meta: k
Base de hechos inicial: { a, b, d }
Resolución de conflictos: se prueban las reglas del conjunto conflicto en orden.

Meta: k
  Conjunto conflicto (reglas que concluyen 'k'): { R8, R10 }
  Regla seleccionada: R8: SI h ENTONCES k
  Nuevas metas: { h }
    Meta: h
      Conjunto conflicto (reglas que concluyen 'h'): { R5, R7 }
      Regla seleccionada: R5: SI e Y g ENTONCES h
      Nuevas metas: { e, g }
        Meta: e
          Conjunto conflicto (reglas que concluyen 'e'): { R2 }
          Regla seleccionada: R2: SI c Y d ENTONCES e
          Nuevas metas: { c, d }
            Meta: c
              Conjunto conflicto (reglas que concluyen 'c'): { R1 }
              Regla seleccionada: R1: SI a Y b ENTONCES c
              Nuevas metas: { a, b }
                Meta: a
                  [OK] 'a' está en la base de hechos.
                Meta: b
                  [OK] 'b' está en la base de hechos.
              Regla disparada: R1  ->  se agrega 'c' a la base de hechos
              Base de hechos: { a, b, d, c }
            Meta: d
              [OK] 'd' está en la base de hechos.
          Regla disparada: R2  ->  se agrega 'e' a la base de hechos
          Base de hechos: { a, b, d, c, e }
        Meta: g
          Conjunto conflicto (reglas que concluyen 'g'): { R4 }
          Regla seleccionada: R4: SI f ENTONCES g
          Nuevas metas: { f }
            Meta: f
              Conjunto conflicto (reglas que concluyen 'f'): { R3 }
              Regla seleccionada: R3: SI b Y d ENTONCES f
              Nuevas metas: { b, d }
                Meta: b
                  [OK] 'b' está en la base de hechos.
                Meta: d
                  [OK] 'd' está en la base de hechos.
              Regla disparada: R3  ->  se agrega 'f' a la base de hechos
              Base de hechos: { a, b, d, c, e, f }
          Regla disparada: R4  ->  se agrega 'g' a la base de hechos
          Base de hechos: { a, b, d, c, e, f, g }
      Regla disparada: R5  ->  se agrega 'h' a la base de hechos
      Base de hechos: { a, b, d, c, e, f, g, h }
  Regla disparada: R8  ->  se agrega 'k' a la base de hechos
  Base de hechos: { a, b, d, c, e, f, g, h, k }

======================================================================
RESULTADO
======================================================================
ÉXITO: la meta 'k' fue validada.
Base de hechos final: { a, b, d, c, e, f, g, h, k }
Reglas disparadas (en orden): { R1, R2, R3, R4, R5, R8 }
Reglas que llevaron a la meta:
    R1: SI a Y b ENTONCES c
    R2: SI c Y d ENTONCES e
    R3: SI b Y d ENTONCES f
    R4: SI f ENTONCES g
    R5: SI e Y g ENTONCES h
    R8: SI h ENTONCES k
======================================================================
```

### CP10 · Letras: meta H; R5 falla y se usa R7 (retroceso, hacia atrás)

| Entrada | Valor |
|---|---|
| Archivo de reglas | `reglas/letras.txt` |
| Base de hechos inicial | A, J |
| Objetivo meta | H |
| Encadenamiento | hacia atrás |
| **Resultado esperado** | Éxito; reglas: R6, R7 |
| **Resultado obtenido** | Éxito; reglas: R6, R7 |
| Estado | ✅ Pasa |

**Traza del programa:**

```
======================================================================
ENCADENAMIENTO HACIA ATRÁS
======================================================================
Meta: h
Base de hechos inicial: { a, j }
Resolución de conflictos: se prueban las reglas del conjunto conflicto en orden.

Meta: h
  Conjunto conflicto (reglas que concluyen 'h'): { R5, R7 }
  Regla seleccionada: R5: SI e Y g ENTONCES h
  Nuevas metas: { e, g }
    Meta: e
      Conjunto conflicto (reglas que concluyen 'e'): { R2 }
      Regla seleccionada: R2: SI c Y d ENTONCES e
      Nuevas metas: { c, d }
        Meta: c
          Conjunto conflicto (reglas que concluyen 'c'): { R1 }
          Regla seleccionada: R1: SI a Y b ENTONCES c
          Nuevas metas: { a, b }
            Meta: a
              [OK] 'a' está en la base de hechos.
            Meta: b
              Conjunto conflicto (reglas que concluyen 'b'): { } (vacío)
              [X] 'b' no está en la base de hechos y ninguna regla lo concluye.
          [X] R1 no se puede disparar. Conjunto conflicto restante: { } (vacío)
          [X] Ninguna regla permitió demostrar 'c'.
      [X] R2 no se puede disparar. Conjunto conflicto restante: { } (vacío)
      [X] Ninguna regla permitió demostrar 'e'.
  [X] R5 no se puede disparar. Conjunto conflicto restante: { R7 }
  Regla seleccionada: R7: SI i Y j ENTONCES h
  Nuevas metas: { i, j }
    Meta: i
      Conjunto conflicto (reglas que concluyen 'i'): { R6 }
      Regla seleccionada: R6: SI a ENTONCES i
      Nuevas metas: { a }
        Meta: a
          [OK] 'a' está en la base de hechos.
      Regla disparada: R6  ->  se agrega 'i' a la base de hechos
      Base de hechos: { a, j, i }
    Meta: j
      [OK] 'j' está en la base de hechos.
  Regla disparada: R7  ->  se agrega 'h' a la base de hechos
  Base de hechos: { a, j, i, h }

======================================================================
RESULTADO
======================================================================
ÉXITO: la meta 'h' fue validada.
Base de hechos final: { a, j, i, h }
Reglas disparadas (en orden): { R6, R7 }
Reglas que llevaron a la meta:
    R6: SI a ENTONCES i
    R7: SI i Y j ENTONCES h
======================================================================
```

### CP11 · Letras: meta L sin hechos; detecta el ciclo K <-> L y fracasa (hacia atrás)

| Entrada | Valor |
|---|---|
| Archivo de reglas | `reglas/letras.txt` |
| Base de hechos inicial | (vacía) |
| Objetivo meta | L |
| Encadenamiento | hacia atrás |
| **Resultado esperado** | Fracaso; reglas: — |
| **Resultado obtenido** | Fracaso; reglas: — |
| Estado | ✅ Pasa |

**Traza del programa:**

```
======================================================================
ENCADENAMIENTO HACIA ATRÁS
======================================================================
Meta: l
Base de hechos inicial: { } (vacío)
Resolución de conflictos: se prueban las reglas del conjunto conflicto en orden.

Meta: l
  Conjunto conflicto (reglas que concluyen 'l'): { R9 }
  Regla seleccionada: R9: SI k ENTONCES l
  Nuevas metas: { k }
    Meta: k
      Conjunto conflicto (reglas que concluyen 'k'): { R8, R10 }
      Regla seleccionada: R8: SI h ENTONCES k
      Nuevas metas: { h }
        Meta: h
          Conjunto conflicto (reglas que concluyen 'h'): { R5, R7 }
          Regla seleccionada: R5: SI e Y g ENTONCES h
          Nuevas metas: { e, g }
            Meta: e
              Conjunto conflicto (reglas que concluyen 'e'): { R2 }
              Regla seleccionada: R2: SI c Y d ENTONCES e
              Nuevas metas: { c, d }
                Meta: c
                  Conjunto conflicto (reglas que concluyen 'c'): { R1 }
                  Regla seleccionada: R1: SI a Y b ENTONCES c
                  Nuevas metas: { a, b }
                    Meta: a
                      Conjunto conflicto (reglas que concluyen 'a'): { } (vacío)
                      [X] 'a' no está en la base de hechos y ninguna regla lo concluye.
                  [X] R1 no se puede disparar. Conjunto conflicto restante: { } (vacío)
                  [X] Ninguna regla permitió demostrar 'c'.
              [X] R2 no se puede disparar. Conjunto conflicto restante: { } (vacío)
              [X] Ninguna regla permitió demostrar 'e'.
          [X] R5 no se puede disparar. Conjunto conflicto restante: { R7 }
          Regla seleccionada: R7: SI i Y j ENTONCES h
          Nuevas metas: { i, j }
            Meta: i
              Conjunto conflicto (reglas que concluyen 'i'): { R6 }
              Regla seleccionada: R6: SI a ENTONCES i
              Nuevas metas: { a }
                Meta: a
                  Conjunto conflicto (reglas que concluyen 'a'): { } (vacío)
                  [X] 'a' no está en la base de hechos y ninguna regla lo concluye.
              [X] R6 no se puede disparar. Conjunto conflicto restante: { } (vacío)
              [X] Ninguna regla permitió demostrar 'i'.
          [X] R7 no se puede disparar. Conjunto conflicto restante: { } (vacío)
          [X] Ninguna regla permitió demostrar 'h'.
      [X] R8 no se puede disparar. Conjunto conflicto restante: { R10 }
      Regla seleccionada: R10: SI l ENTONCES k
      Nuevas metas: { l }
        Meta: l
          [X] Ciclo detectado: 'l' ya se está verificando. Se descarta este camino.
      [X] R10 no se puede disparar. Conjunto conflicto restante: { } (vacío)
      [X] Ninguna regla permitió demostrar 'k'.
  [X] R9 no se puede disparar. Conjunto conflicto restante: { } (vacío)
  [X] Ninguna regla permitió demostrar 'l'.

======================================================================
RESULTADO
======================================================================
FRACASO: la meta 'l' NO se pudo validar con las reglas y hechos dados.
Base de hechos final: { } (vacío)
Reglas disparadas (en orden): { } (vacío)
======================================================================
```

### CP12 · Letras: meta Z inalcanzable (hacia adelante)

| Entrada | Valor |
|---|---|
| Archivo de reglas | `reglas/letras.txt` |
| Base de hechos inicial | A, B, D |
| Objetivo meta | Z |
| Encadenamiento | hacia adelante |
| **Resultado esperado** | Fracaso; reglas: — |
| **Resultado obtenido** | Fracaso; reglas: — |
| Estado | ✅ Pasa |

**Traza del programa:**

```
======================================================================
ENCADENAMIENTO HACIA ADELANTE
======================================================================
Meta: z
Base de hechos inicial: { a, b, d }
Resolución de conflictos: se selecciona la primera regla del conjunto conflicto (orden de las reglas).

--- Iteración 1 --------------------------------------------------
Base de hechos:      { a, b, d }
Conjunto conflicto:  { R1, R3, R6 }
Regla seleccionada:  R1
Regla disparada:     R1: SI a Y b ENTONCES c
Nuevo hecho:         c
Base de hechos:      { a, b, d, c }

--- Iteración 2 --------------------------------------------------
Base de hechos:      { a, b, d, c }
Conjunto conflicto:  { R2, R3, R6 }
Regla seleccionada:  R2
Regla disparada:     R2: SI c Y d ENTONCES e
Nuevo hecho:         e
Base de hechos:      { a, b, d, c, e }

--- Iteración 3 --------------------------------------------------
Base de hechos:      { a, b, d, c, e }
Conjunto conflicto:  { R3, R6 }
Regla seleccionada:  R3
Regla disparada:     R3: SI b Y d ENTONCES f
Nuevo hecho:         f
Base de hechos:      { a, b, d, c, e, f }

--- Iteración 4 --------------------------------------------------
Base de hechos:      { a, b, d, c, e, f }
Conjunto conflicto:  { R4, R6 }
Regla seleccionada:  R4
Regla disparada:     R4: SI f ENTONCES g
Nuevo hecho:         g
Base de hechos:      { a, b, d, c, e, f, g }

--- Iteración 5 --------------------------------------------------
Base de hechos:      { a, b, d, c, e, f, g }
Conjunto conflicto:  { R5, R6 }
Regla seleccionada:  R5
Regla disparada:     R5: SI e Y g ENTONCES h
Nuevo hecho:         h
Base de hechos:      { a, b, d, c, e, f, g, h }

--- Iteración 6 --------------------------------------------------
Base de hechos:      { a, b, d, c, e, f, g, h }
Conjunto conflicto:  { R6, R8 }
Regla seleccionada:  R6
Regla disparada:     R6: SI a ENTONCES i
Nuevo hecho:         i
Base de hechos:      { a, b, d, c, e, f, g, h, i }

--- Iteración 7 --------------------------------------------------
Base de hechos:      { a, b, d, c, e, f, g, h, i }
Conjunto conflicto:  { R8 }
Regla seleccionada:  R8
Regla disparada:     R8: SI h ENTONCES k
Nuevo hecho:         k
Base de hechos:      { a, b, d, c, e, f, g, h, i, k }

--- Iteración 8 --------------------------------------------------
Base de hechos:      { a, b, d, c, e, f, g, h, i, k }
Conjunto conflicto:  { R9 }
Regla seleccionada:  R9
Regla disparada:     R9: SI k ENTONCES l
Nuevo hecho:         l
Base de hechos:      { a, b, d, c, e, f, g, h, i, k, l }

--- Iteración 9 --------------------------------------------------
Base de hechos:      { a, b, d, c, e, f, g, h, i, k, l }
Conjunto conflicto:  { } (vacío)
El conjunto conflicto está vacío: no se pueden deducir más hechos.

======================================================================
RESULTADO
======================================================================
FRACASO: la meta 'z' NO se pudo validar con las reglas y hechos dados.
Base de hechos final: { a, b, d, c, e, f, g, h, i, k, l }
Reglas disparadas (en orden): { R1, R2, R3, R4, R5, R6, R8, R9 }
======================================================================
```

### CP13 · Letras: la meta ya está en la base de hechos inicial

| Entrada | Valor |
|---|---|
| Archivo de reglas | `reglas/letras.txt` |
| Base de hechos inicial | A, B, D |
| Objetivo meta | A |
| Encadenamiento | hacia adelante |
| **Resultado esperado** | Éxito; reglas: — |
| **Resultado obtenido** | Éxito; reglas: — |
| Estado | ✅ Pasa |

**Traza del programa:**

```
======================================================================
ENCADENAMIENTO HACIA ADELANTE
======================================================================
Meta: a
Base de hechos inicial: { a, b, d }
Resolución de conflictos: se selecciona la primera regla del conjunto conflicto (orden de las reglas).

======================================================================
RESULTADO
======================================================================
ÉXITO: la meta 'a' fue validada.
Base de hechos final: { a, b, d }
Reglas disparadas (en orden): { } (vacío)
La meta ya estaba en la base de hechos inicial: no fue necesario disparar reglas.
======================================================================
```

### CP14 · Animales: preguntar al usuario los hechos desconocidos (hacia atrás)

| Entrada | Valor |
|---|---|
| Archivo de reglas | `reglas/animales.txt` |
| Base de hechos inicial | (vacía) |
| Objetivo meta | tigre |
| Encadenamiento | hacia atrás |
| Respuestas del usuario | tiene pelo: sí; come carne: sí; color pardo: sí; tiene rayas negras: sí |
| **Resultado esperado** | Éxito; reglas: R1, R5, R10 |
| **Resultado obtenido** | Éxito; reglas: R1, R5, R10 |
| Estado | ✅ Pasa |

**Traza del programa:**

```
======================================================================
ENCADENAMIENTO HACIA ATRÁS
======================================================================
Meta: tigre
Base de hechos inicial: { } (vacío)
Resolución de conflictos: se prueban las reglas del conjunto conflicto en orden.

Meta: tigre
  Conjunto conflicto (reglas que concluyen 'tigre'): { R10 }
  Regla seleccionada: R10: SI carnivoro Y color pardo Y tiene rayas negras ENTONCES tigre
  Nuevas metas: { carnivoro, color pardo, tiene rayas negras }
    Meta: carnivoro
      Conjunto conflicto (reglas que concluyen 'carnivoro'): { R5, R6 }
      Regla seleccionada: R5: SI mamifero Y come carne ENTONCES carnivoro
      Nuevas metas: { mamifero, come carne }
        Meta: mamifero
          Conjunto conflicto (reglas que concluyen 'mamifero'): { R1, R2 }
          Regla seleccionada: R1: SI tiene pelo ENTONCES mamifero
          Nuevas metas: { tiene pelo }
            Meta: tiene pelo
              Conjunto conflicto (reglas que concluyen 'tiene pelo'): { } (vacío)
              [OK] El usuario confirma 'tiene pelo'. Se agrega a la base de hechos.
              Base de hechos: { tiene pelo }
          Regla disparada: R1  ->  se agrega 'mamifero' a la base de hechos
          Base de hechos: { tiene pelo, mamifero }
        Meta: come carne
          Conjunto conflicto (reglas que concluyen 'come carne'): { } (vacío)
          [OK] El usuario confirma 'come carne'. Se agrega a la base de hechos.
          Base de hechos: { tiene pelo, mamifero, come carne }
      Regla disparada: R5  ->  se agrega 'carnivoro' a la base de hechos
      Base de hechos: { tiene pelo, mamifero, come carne, carnivoro }
    Meta: color pardo
      Conjunto conflicto (reglas que concluyen 'color pardo'): { } (vacío)
      [OK] El usuario confirma 'color pardo'. Se agrega a la base de hechos.
      Base de hechos: { tiene pelo, mamifero, come carne, carnivoro, color pardo }
    Meta: tiene rayas negras
      Conjunto conflicto (reglas que concluyen 'tiene rayas negras'): { } (vacío)
      [OK] El usuario confirma 'tiene rayas negras'. Se agrega a la base de hechos.
      Base de hechos: { tiene pelo, mamifero, come carne, carnivoro, color pardo, tiene rayas negras }
  Regla disparada: R10  ->  se agrega 'tigre' a la base de hechos
  Base de hechos: { tiene pelo, mamifero, come carne, carnivoro, color pardo, tiene rayas negras, tigre }

======================================================================
RESULTADO
======================================================================
ÉXITO: la meta 'tigre' fue validada.
Base de hechos final: { tiene pelo, mamifero, come carne, carnivoro, color pardo, tiene rayas negras, tigre }
Reglas disparadas (en orden): { R1, R5, R10 }
Reglas que llevaron a la meta:
    R1: SI tiene pelo ENTONCES mamifero
    R5: SI mamifero Y come carne ENTONCES carnivoro
    R10: SI carnivoro Y color pardo Y tiene rayas negras ENTONCES tigre
======================================================================
```

### CP15 · Archivo con errores de sintaxis

**Entrada:** `reglas/errores.txt`, que contiene a propósito una regla sin ENTONCES, una con dos consecuentes, una con disyunción (O), una sin SI, una sin antecedentes y un identificador repetido.

**Resultado esperado:** el archivo se rechaza y se indican las líneas 7, 8, 9, 10 y 12 y el identificador repetido R1.

**Salida del programa:**

```
El archivo tiene errores de sintaxis:
  Línea 7: la regla debe tener exactamente un ENTONCES (o THEN / ->)
      -> R2: SI C D
  Línea 8: solo se permite un consecuente por regla
      -> R3: SI A ENTONCES B Y C
  Línea 9: solo se permite la conjunción Y; para una disyunción (O) escriba reglas separadas
      -> R4: SI A O B ENTONCES D
  Línea 10: la regla debe comenzar con SI (o IF)
      -> R5: A Y B ENTONCES E
  Línea 12: la regla no tiene antecedentes
      -> R7: SI ENTONCES G
  Identificadores de regla repetidos: R1
```

**Estado:** ✅ Pasa

### CP16 · Sintaxis alternativa

Las reglas `IF a AND b THEN c` y `R9: SI a & b -> c` se interpretan igual que `SI a Y b ENTONCES c` (antecedentes `a`, `b`; consecuente `c`), y en la segunda se respeta el identificador `R9`.

**Estado:** ✅ Pasa
