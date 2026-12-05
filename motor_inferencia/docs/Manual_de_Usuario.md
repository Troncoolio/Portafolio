---
title: "Manual de usuario · Motor de inferencia"
---

# Motor de inferencia — Manual de usuario

**Inteligencia Artificial · Unidad 3 · Actividad: Programa motor de inferencia**

## 1. ¿Qué hace el programa?

El programa evalúa un **sistema de producción** (un conjunto de reglas del tipo *SI … ENTONCES …*) para saber si un
**objetivo meta** se puede deducir a partir de una **base de hechos inicial**. Para ello ofrece los dos mecanismos de
inferencia vistos en clase:

* **Encadenamiento hacia adelante** (dirigido por los datos): parte de los hechos conocidos y dispara reglas hasta
  obtener la meta o hasta que no se pueda deducir nada nuevo.
* **Encadenamiento hacia atrás** (dirigido por la meta): parte de la meta y busca reglas que la concluyan,
  convirtiendo sus antecedentes en nuevas metas, hasta llegar a hechos conocidos.

Durante el proceso se muestra paso a paso el **conjunto conflicto**, la **regla seleccionada**, la **regla disparada**,
la **meta**, las **nuevas metas** y la **base de hechos**. Al final se indica si hubo **éxito o fracaso** y qué **reglas
fueron disparadas** para obtener la meta.

## 2. Requisitos

* **Python 3.8 o superior** (Windows, macOS o Linux). Se descarga gratis en <https://www.python.org>.
* No requiere instalar ninguna biblioteca adicional: solo usa la biblioteca estándar de Python.

Para comprobar que Python está instalado, abra una terminal (en Windows: *Símbolo del sistema* o *PowerShell*) y escriba:

```
python --version
```

## 3. Archivos que se entregan

| Archivo | Descripción |
|---|---|
| `motor_inferencia.py` | El programa (motor de inferencia con menú). |
| `pruebas.py` | Ejecuta automáticamente los casos de prueba. |
| `reglas/animales.txt` | Sistema de reglas: identificación de animales (15 reglas). |
| `reglas/diagnostico_auto.txt` | Sistema de reglas: diagnóstico de un auto que no arranca (11 reglas). |
| `reglas/letras.txt` | Sistema abstracto de clase (11 reglas, incluye un ciclo y una meta inalcanzable). |
| `reglas/errores.txt` | Archivo con errores intencionales para probar la validación de sintaxis. |
| `casos_prueba/CP01.txt` … `CP15.txt` | Traza completa de cada caso de prueba. |
| `docs/Manual_de_Usuario.pdf` | Este manual. |
| `docs/Casos_de_Prueba.pdf` | Documento con los casos de prueba y sus resultados. |

## 4. Cómo ejecutar el programa

1. Abra una terminal en la carpeta `motor_inferencia`.
2. Escriba:

```
python motor_inferencia.py
```

También puede cargar un archivo de reglas desde el inicio:

```
python motor_inferencia.py reglas/animales.txt
```

> En macOS y Linux puede ser necesario escribir `python3` en lugar de `python`.

## 5. Sintaxis del archivo de reglas

El sistema de producción se captura en un **archivo de texto** (`.txt`, codificación UTF-8). Cada regla va en
**una sola línea**:

```
R1: SI antecedente1 Y antecedente2 Y ... ENTONCES consecuente
```

Reglas de escritura:

* El identificador `R1:` es **opcional**. Si no se escribe, el programa numera las reglas automáticamente
  (R1, R2, R3, …).
* Una regla puede tener **de 1 a n antecedentes**, unidos **únicamente con Y** (conjunción).
* Cada regla tiene **un solo consecuente**.
* **No se permite la disyunción (O).** Para expresar *A O B ENTONCES C* se escriben dos reglas:
  `SI A ENTONCES C` y `SI B ENTONCES C`.
* Los hechos pueden tener espacios, por ejemplo `tiene pelo` o `come carne`.
* **Mayúsculas y minúsculas se consideran iguales** (`Mamifero` = `mamifero`), pero los acentos sí cuentan
  (`mamífero` ≠ `mamifero`). Se recomienda escribir los hechos siempre igual.
* Las líneas vacías y las que empiezan con `#` son **comentarios**.

Palabras equivalentes que también se aceptan:

| Significado | Se puede escribir |
|---|---|
| SI | `SI`, `IF` |
| Y (conjunción) | `Y`, `AND`, `&`, `^` |
| ENTONCES | `ENTONCES`, `THEN`, `->`, `=>` |

**Líneas opcionales** para guardar también la base de hechos y la meta en el mismo archivo:

```
HECHOS: hecho1, hecho2, hecho3
META: objetivo
```

Si el archivo las incluye, el programa las carga automáticamente. Siempre se pueden cambiar desde el menú.

**Ejemplo completo** (`reglas/animales.txt`, fragmento):

```
# Sistema de producción: identificación de animales
R1: SI tiene pelo ENTONCES mamifero
R2: SI da leche ENTONCES mamifero
R5: SI mamifero Y come carne ENTONCES carnivoro
R9: SI carnivoro Y color pardo Y tiene manchas oscuras ENTONCES guepardo

HECHOS: tiene pelo, come carne, color pardo, tiene manchas oscuras
META: guepardo
```

### Validación de la sintaxis

Al cargar un archivo, el programa revisa **todas** las líneas. Si encuentra errores, **no carga el archivo** y muestra
cada error con su número de línea. Por ejemplo, con `reglas/errores.txt`:

```
[X] El archivo tiene errores de sintaxis:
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

La sintaxis también se puede consultar en cualquier momento con la **opción 13** del menú.

## 6. Menú principal

Al iniciar, el programa muestra el estado actual de las entradas y el menú:

```
======================================================================
                MOTOR DE INFERENCIA - SISTEMAS DE PRODUCCIÓN
======================================================================
 Archivo de reglas : reglas/letras.txt
 Reglas cargadas   : 11
 Base de hechos    : { a, b, d }
 Objetivo meta     : k
 Encadenamiento    : hacia ADELANTE
 Preguntar hechos  : no (solo encadenamiento hacia atrás)
----------------------------------------------------------------------
  1. Cargar sistema de reglas desde archivo
  2. Ver reglas
  3. Agregar regla
  4. Modificar regla
  5. Eliminar regla
  6. Guardar reglas en archivo
  7. Definir base de hechos inicial
  8. Definir objetivo meta
  9. Seleccionar encadenamiento (adelante / atrás)
 10. EJECUTAR INFERENCIA
 11. Guardar la última traza en archivo
 12. Activar/desactivar preguntar hechos desconocidos
 13. Ver sintaxis del archivo de reglas
  0. Salir
```

| Opción | Qué hace |
|---|---|
| **1. Cargar sistema de reglas** | Pide la ruta del archivo `.txt` (por ejemplo `reglas/animales.txt`) y lo valida. Si el archivo trae `HECHOS:` y `META:`, también los carga. |
| **2. Ver reglas** | Muestra todas las reglas cargadas. |
| **3. Agregar regla** | Permite escribir una regla nueva con la misma sintaxis, por ejemplo `SI tigre Y vive en asia ENTONCES tigre de bengala`. Se le asigna el siguiente número disponible. |
| **4. Modificar regla** | Pide el identificador (por ejemplo `R3`) y la nueva regla. Conserva el identificador. |
| **5. Eliminar regla** | Pide el identificador de la regla que se va a eliminar. |
| **6. Guardar reglas** | Guarda las reglas, la base de hechos y la meta actuales en un archivo `.txt` con la sintaxis correcta. |
| **7. Definir base de hechos** | Permite **reemplazar** toda la base de hechos, **agregar** hechos o **quitar** hechos. Los hechos se escriben separados por comas. |
| **8. Definir objetivo meta** | Pide la meta. Avisa si ninguna regla concluye esa meta. |
| **9. Seleccionar encadenamiento** | 1 = hacia adelante, 2 = hacia atrás. |
| **10. Ejecutar inferencia** | Evalúa la meta con el encadenamiento elegido y muestra todo el proceso. La base de hechos original no se modifica, así que se puede volver a ejecutar con otro encadenamiento. |
| **11. Guardar la traza** | Guarda en un archivo `.txt` todo lo que se mostró en la última ejecución. |
| **12. Preguntar hechos** | En encadenamiento hacia atrás, si una meta no está en la base de hechos y ninguna regla la concluye, el programa **le pregunta al usuario** si es cierta (s/n). Está desactivado por defecto. |
| **13. Ver sintaxis** | Muestra la explicación de la sintaxis del archivo de reglas. |
| **0. Salir** | Termina el programa. |

## 7. Ejemplo paso a paso

**Objetivo:** demostrar que el animal es un **guepardo** con encadenamiento hacia atrás.

1. Opción **1** → escribir `reglas/animales.txt`. Se cargan 15 reglas, los hechos y la meta del archivo.
2. Opción **7** → `1` (reemplazar) → `tiene pelo, come carne, color pardo, tiene manchas oscuras`.
3. Opción **8** → `guepardo`.
4. Opción **9** → `2` (hacia atrás).
5. Opción **10** → se muestra el proceso y el resultado.

## 8. Cómo leer la salida

### 8.1 Encadenamiento hacia adelante

En cada **iteración** se muestra:

* **Base de hechos:** los hechos conocidos en ese momento.
* **Conjunto conflicto:** reglas cuyos antecedentes están **todos** en la base de hechos, que aún no se han disparado y
  cuyo consecuente todavía no es un hecho.
* **Regla seleccionada:** la que se va a aplicar. Criterio de resolución de conflictos: **la primera regla del conjunto
  conflicto según su orden** (la de menor número).
* **Regla disparada** y **nuevo hecho:** el consecuente que se agrega a la base de hechos.

El proceso termina con **éxito** cuando la meta entra a la base de hechos, o con **fracaso** cuando el conjunto conflicto
queda vacío.

```
--- Iteración 1 --------------------------------------------------
Base de hechos:      { a, b, d }
Conjunto conflicto:  { R1, R3, R6 }
Regla seleccionada:  R1
Regla disparada:     R1: SI a Y b ENTONCES c
Nuevo hecho:         c
Base de hechos:      { a, b, d, c }
```

### 8.2 Encadenamiento hacia atrás

La salida usa **sangría** para mostrar la profundidad de cada submeta:

* **Meta:** el hecho que se intenta demostrar.
* `[OK]` la meta ya está en la base de hechos.
* **Conjunto conflicto:** reglas cuyo **consecuente** es la meta.
* **Regla seleccionada** y **nuevas metas:** los antecedentes de la regla, que se verifican uno por uno.
* **Regla disparada:** todos los antecedentes se cumplieron, así que la meta se agrega a la base de hechos.
* `[X]` una meta o regla no se pudo demostrar. Si quedan reglas en el conjunto conflicto, se prueba la siguiente
  (**retroceso** o *backtracking*).
* Si una meta vuelve a aparecer mientras se está verificando, el programa lo indica como **ciclo detectado** y descarta
  ese camino, para no entrar en un ciclo infinito.

```
Meta: h
  Conjunto conflicto (reglas que concluyen 'h'): { R5, R7 }
  Regla seleccionada: R5: SI e Y g ENTONCES h
  Nuevas metas: { e, g }
    Meta: e
    ...
  [X] R5 no se puede disparar. Conjunto conflicto restante: { R7 }
  Regla seleccionada: R7: SI i Y j ENTONCES h
  Nuevas metas: { i, j }
  ...
  Regla disparada: R7  ->  se agrega 'h' a la base de hechos
```

### 8.3 Resultado final

```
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
```

* **Reglas disparadas (en orden):** todas las reglas que se aplicaron durante el proceso.
* **Reglas que llevaron a la meta:** solo las reglas que forman la cadena de deducción de la meta. En el ejemplo, R6 se
  disparó (hacia adelante) pero no era necesaria para obtener `k`, por eso no aparece en esta lista.

## 9. Algoritmos implementados

**Encadenamiento hacia adelante**

```
BH ← base de hechos inicial
mientras meta ∉ BH:
    CC ← { reglas no disparadas con todos sus antecedentes en BH
           y cuyo consecuente ∉ BH }
    si CC = ∅: terminar con FRACASO
    R ← primera regla de CC              (resolución de conflictos)
    disparar R: BH ← BH ∪ { consecuente(R) }
terminar con ÉXITO
```

**Encadenamiento hacia atrás**

```
VERIFICAR(meta):
    si meta ∈ BH: regresar VERDADERO
    si meta ya se está verificando (ciclo): regresar FALSO
    CC ← { reglas cuyo consecuente es meta }
    mientras CC ≠ ∅:
        R ← primera regla de CC;  CC ← CC − { R }
        nuevas metas ← antecedentes(R)
        si VERIFICAR(m) es VERDADERO para toda m en nuevas metas:
            disparar R: BH ← BH ∪ { meta };  regresar VERDADERO
    si CC estaba vacío y la opción "preguntar" está activa:
        preguntar al usuario si meta es cierta
    regresar FALSO
```

## 10. Uso directo desde la línea de comandos (opcional)

Para ejecutar una sola evaluación sin el menú se indica el archivo y el modo:

```
python motor_inferencia.py reglas/animales.txt --modo atras
python motor_inferencia.py reglas/letras.txt --modo adelante --hechos "A, B, D" --meta K
python motor_inferencia.py reglas/letras.txt --modo atras --meta H --hechos "A, J" --traza salida.txt
python motor_inferencia.py --sintaxis
```

| Parámetro | Descripción |
|---|---|
| `archivo` | Archivo de reglas. |
| `--modo adelante` / `--modo atras` | Encadenamiento que se va a usar. |
| `--hechos "h1, h2"` | Base de hechos (reemplaza la línea `HECHOS:` del archivo). |
| `--meta X` | Objetivo meta (reemplaza la línea `META:` del archivo). |
| `--preguntar` | Pregunta por los hechos desconocidos (hacia atrás). |
| `--traza archivo.txt` | Guarda la traza completa. |
| `--sintaxis` | Muestra la sintaxis del archivo de reglas. |

## 11. Casos de prueba

Para ejecutar todos los casos de prueba:

```
python pruebas.py
```

Se ejecutan 16 casos (éxito, fracaso, retroceso, ciclos, meta inalcanzable, meta ya conocida, preguntar al usuario,
errores de sintaxis y sintaxis alternativa). Cada uno muestra `PASA` o `FALLA`, y la traza completa se guarda en la carpeta
`casos_prueba/`. El detalle está en el documento **Casos_de_Prueba.pdf**.

## 12. Problemas frecuentes

| Mensaje o situación | Solución |
|---|---|
| `No se encontró el archivo` | Revise la ruta. Si el archivo está en la carpeta `reglas`, escriba `reglas/nombre.txt`. |
| `la regla debe comenzar con SI` | Cada regla debe empezar con `SI` o `IF` (después del identificador opcional `R1:`). |
| `solo se permite un consecuente por regla` | Divida la regla en dos reglas con el mismo antecedente. |
| `solo se permite la conjunción Y` | Reemplace la disyunción por varias reglas. |
| La meta fracasa aunque "debería" cumplirse | Revise que los hechos estén escritos **exactamente igual** que en las reglas (acentos y espacios). |
| `python` no se reconoce como comando | Instale Python y marque la opción *Add Python to PATH*, o use `py` en Windows. |
