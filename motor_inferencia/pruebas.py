#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Casos de prueba automáticos del motor de inferencia.

Ejecutar:
    python pruebas.py

Cada caso verifica el resultado esperado (éxito o fracaso) y las reglas que
llevaron a la meta. La traza completa de cada caso se guarda en la carpeta
casos_prueba/ como evidencia.
"""

import os
import sys

from motor_inferencia import ErrorSintaxis, MotorInferencia, cargar_archivo, leer_lista_hechos, parsear_regla

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

BASE = os.path.dirname(os.path.abspath(__file__))
REGLAS = os.path.join(BASE, "reglas")
SALIDA = os.path.join(BASE, "casos_prueba")

# (id, descripción, archivo, hechos, meta, modo, éxito esperado, reglas esperadas que llevan a la meta, respuestas)
CASOS = [
    ("CP01", "Animales: identificar un guepardo (hacia adelante)",
     "animales.txt", "tiene pelo, come carne, color pardo, tiene manchas oscuras", "guepardo", "adelante",
     True, ["R1", "R5", "R9"], None),
    ("CP02", "Animales: identificar un guepardo (hacia atrás)",
     "animales.txt", "tiene pelo, come carne, color pardo, tiene manchas oscuras", "guepardo", "atras",
     True, ["R1", "R5", "R9"], None),
    ("CP03", "Animales: cebra; hacia atrás prueba R1 (falla) y luego R2 para 'mamifero'",
     "animales.txt", "da leche, tiene pezunas, tiene rayas negras", "cebra", "atras",
     True, ["R2", "R7", "R12"], None),
    ("CP04", "Animales: pingüino sin el hecho 'plumaje blanco con negro' (hacia adelante)",
     "animales.txt", "tiene plumas, no vuela, nada", "pinguino", "adelante",
     False, [], None),
    ("CP05", "Animales: pingüino sin el hecho 'plumaje blanco con negro' (hacia atrás)",
     "animales.txt", "tiene plumas, no vuela, nada", "pinguino", "atras",
     False, [], None),
    ("CP06", "Auto: tanque vacío -> recomendar cargar gasolina (hacia adelante)",
     "diagnostico_auto.txt", "gira el motor, no arranca, no huele a gasolina, indicador marca vacio",
     "recomendar cargar gasolina", "adelante",
     True, ["R4", "R6", "R9"], None),
    ("CP07", "Auto: 'llevar al taller' se prueba con R10 (falla) y después con R11 (hacia atrás)",
     "diagnostico_auto.txt", "no gira el motor, luces encienden", "recomendar llevar al taller", "atras",
     True, ["R3", "R11"], None),
    ("CP08", "Letras: meta K con conjunto conflicto de varias reglas (hacia adelante)",
     "letras.txt", "A, B, D", "K", "adelante",
     True, ["R1", "R2", "R3", "R4", "R5", "R8"], None),
    ("CP09", "Letras: meta K (hacia atrás)",
     "letras.txt", "A, B, D", "K", "atras",
     True, ["R1", "R2", "R3", "R4", "R5", "R8"], None),
    ("CP10", "Letras: meta H; R5 falla y se usa R7 (retroceso, hacia atrás)",
     "letras.txt", "A, J", "H", "atras",
     True, ["R6", "R7"], None),
    ("CP11", "Letras: meta L sin hechos; detecta el ciclo K <-> L y fracasa (hacia atrás)",
     "letras.txt", "", "L", "atras",
     False, [], None),
    ("CP12", "Letras: meta Z inalcanzable (hacia adelante)",
     "letras.txt", "A, B, D", "Z", "adelante",
     False, [], None),
    ("CP13", "Letras: la meta ya está en la base de hechos inicial",
     "letras.txt", "A, B, D", "A", "adelante",
     True, [], None),
    ("CP14", "Animales: preguntar al usuario los hechos desconocidos (hacia atrás)",
     "animales.txt", "", "tigre", "atras",
     True, ["R1", "R5", "R10"], {"tiene pelo": "s", "come carne": "s", "color pardo": "s", "tiene rayas negras": "s"}),
]


def respuestas_simuladas(respuestas, registro):
    """Simula al usuario contestando las preguntas del modo 'preguntar'."""
    def entrada(pregunta):
        for hecho, resp in respuestas.items():
            if f"'{hecho}'" in pregunta:
                registro.append(f"{pregunta.strip()} {resp}")
                return resp
        registro.append(f"{pregunta.strip()} n")
        return "n"
    return entrada


def correr_casos():
    os.makedirs(SALIDA, exist_ok=True)
    resumen, fallos = [], 0

    for (cid, desc, archivo, hechos, meta, modo, exito_esp, reglas_esp, resp) in CASOS:
        reglas, _, _ = cargar_archivo(os.path.join(REGLAS, archivo))
        registro = []
        motor = MotorInferencia(
            reglas, preguntar=resp is not None, salida=None,
            entrada=respuestas_simuladas(resp, registro) if resp else input)
        res = motor.evaluar(leer_lista_hechos(hechos), meta.lower(), modo)
        obtenidas = [r.id for r in res.reglas_de_la_meta()]

        ok = res.exito == exito_esp and obtenidas == reglas_esp
        fallos += not ok
        resumen.append((cid, desc, ok, res, obtenidas))

        with open(os.path.join(SALIDA, f"{cid}.txt"), "w", encoding="utf-8") as f:
            f.write(f"Caso de prueba {cid}: {desc}\n")
            f.write(f"Archivo de reglas: reglas/{archivo}\n")
            f.write(f"Hechos iniciales: {hechos or '(ninguno)'}\n")
            f.write(f"Meta: {meta}\nEncadenamiento: hacia {'adelante' if modo == 'adelante' else 'atrás'}\n")
            if registro:
                f.write("Respuestas del usuario:\n  " + "\n  ".join(registro) + "\n")
            f.write(f"Resultado esperado: {'ÉXITO' if exito_esp else 'FRACASO'}"
                    f" | Reglas esperadas: {', '.join(reglas_esp) or '-'}\n\n")
            f.write("\n".join(res.traza) + "\n")

        print(f"[{'PASA' if ok else 'FALLA'}] {cid} - {desc}")
        print(f"        Esperado: {'éxito' if exito_esp else 'fracaso'} {reglas_esp} | "
              f"Obtenido: {'éxito' if res.exito else 'fracaso'} {obtenidas}")

    # Caso de errores de sintaxis
    try:
        cargar_archivo(os.path.join(REGLAS, "errores.txt"))
        ok, mensaje = False, "No se detectaron errores"
    except ErrorSintaxis as e:
        mensaje = str(e)
        ok = all(f"Línea {n}" in mensaje for n in (7, 8, 9, 10, 12)) and "R1" in mensaje
    fallos += not ok
    with open(os.path.join(SALIDA, "CP15.txt"), "w", encoding="utf-8") as f:
        f.write("Caso de prueba CP15: archivo con errores de sintaxis (reglas/errores.txt)\n")
        f.write("Resultado esperado: el archivo se rechaza y se indican las líneas 7, 8, 9, 10, 12 y el id repetido R1\n\n")
        f.write(mensaje + "\n")
    print(f"[{'PASA' if ok else 'FALLA'}] CP15 - Validación de un archivo con errores de sintaxis")

    # Sintaxis alternativa (IF / AND / THEN / ->)
    r1 = parsear_regla("IF a AND b THEN c", "R1")
    r2 = parsear_regla("R9: SI a & b -> c")
    ok = (r1.antecedentes, r1.consecuente) == (["a", "b"], "c") == (r2.antecedentes, r2.consecuente) and r2.id == "R9"
    fallos += not ok
    print(f"[{'PASA' if ok else 'FALLA'}] CP16 - Sintaxis alternativa (IF/AND/THEN, &, ->)")

    total = len(CASOS) + 2
    print(f"\n{total - fallos} de {total} casos de prueba correctos.")
    print(f"Trazas guardadas en: {SALIDA}")
    return fallos


if __name__ == "__main__":
    sys.exit(1 if correr_casos() else 0)
