#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Motor de inferencia para sistemas de producción.

Evalúa un objetivo meta a partir de un conjunto de reglas y una base de hechos
usando encadenamiento hacia adelante o encadenamiento hacia atrás, mostrando
paso a paso el conjunto conflicto, la regla seleccionada, la regla disparada,
las metas y la base de hechos.

Uso interactivo (menú):
    python motor_inferencia.py
    python motor_inferencia.py reglas/animales.txt

Uso directo (sin menú):
    python motor_inferencia.py reglas/animales.txt --hechos "tiene pelo, come carne" --meta guepardo --modo atras

Solo usa la biblioteca estándar de Python 3.8 o superior.
"""

import argparse
import os
import re
import sys

# Evita errores de acentos en consolas de Windows
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass


# ============================================================================
#  Sintaxis del archivo de reglas
# ============================================================================

SINTAXIS = """
SINTAXIS DEL ARCHIVO DE REGLAS (archivo de texto .txt)
======================================================

Cada regla se escribe en una sola línea:

    R1: SI antecedente1 Y antecedente2 Y ... ENTONCES consecuente

  * El identificador "R1:" es opcional. Si no se escribe, se numera
    automáticamente (R1, R2, R3, ...).
  * Puede tener de 1 a n antecedentes, unidos solo con Y (conjunción).
  * Solo se permite UN consecuente por regla.
  * No se permite la disyunción (O). Si necesita "A O B ENTONCES C",
    escriba dos reglas:  SI A ENTONCES C   y   SI B ENTONCES C
  * Los hechos pueden tener espacios ("tiene pelo"). Mayúsculas y
    minúsculas se consideran iguales.
  * Palabras equivalentes aceptadas:
        SI        = IF
        Y         = AND   = &   = ^
        ENTONCES  = THEN  = ->  = =>

Líneas opcionales (para guardar también los datos de entrada):

    HECHOS: hecho1, hecho2, hecho3
    META: objetivo

Las líneas vacías y las que empiezan con # son comentarios.

Ejemplo:

    # Sistema de producción de ejemplo
    R1: SI tiene pelo ENTONCES mamifero
    R2: SI mamifero Y come carne ENTONCES carnivoro
    R3: SI carnivoro Y tiene manchas oscuras ENTONCES guepardo
    HECHOS: tiene pelo, come carne, tiene manchas oscuras
    META: guepardo
"""


class ErrorSintaxis(Exception):
    """Error en la sintaxis de una regla o del archivo de reglas."""


def normalizar(texto):
    """Normaliza un hecho: minúsculas y espacios simples."""
    return re.sub(r"\s+", " ", texto.strip().lower())


class Regla:
    def __init__(self, ident, antecedentes, consecuente):
        self.id = ident
        self.antecedentes = antecedentes      # lista de hechos (conjunción)
        self.consecuente = consecuente        # un solo hecho

    def __str__(self):
        return f"{self.id}: SI {' Y '.join(self.antecedentes)} ENTONCES {self.consecuente}"


_RE_SI = re.compile(r"^\s*(SI|IF)\b", re.IGNORECASE)
_RE_ENTONCES = re.compile(r"\s+(?:ENTONCES|THEN)\s+|\s*(?:->|=>)\s*", re.IGNORECASE)
_RE_Y = re.compile(r"\s+(?:Y|AND)\s+|\s*[&^]\s*", re.IGNORECASE)
_RE_O = re.compile(r"\s(?:O|OR)\s|\|", re.IGNORECASE)
_RE_ID = re.compile(r"^\s*([A-Za-z]*\d+[A-Za-z0-9_]*)\s*:\s*(.*)$")


def parsear_regla(linea, ident_auto=None):
    """Convierte una línea de texto en una Regla. Lanza ErrorSintaxis si no es válida."""
    texto = linea.strip()
    ident = None
    m = _RE_ID.match(texto)
    if m:
        ident, texto = m.group(1).upper(), m.group(2)
    if ident is None:
        ident = ident_auto

    if not _RE_SI.match(texto):
        raise ErrorSintaxis("la regla debe comenzar con SI (o IF)")
    texto = _RE_SI.sub("", texto, count=1)

    partes = _RE_ENTONCES.split(" " + texto + " ")
    if len(partes) != 2:
        raise ErrorSintaxis("la regla debe tener exactamente un ENTONCES (o THEN / ->)")
    izquierda, derecha = partes

    if _RE_O.search(" " + izquierda + " ") or _RE_O.search(" " + derecha + " "):
        raise ErrorSintaxis("solo se permite la conjunción Y; para una disyunción (O) escriba reglas separadas")

    antecedentes = [normalizar(a) for a in _RE_Y.split(" " + izquierda.strip() + " ")]
    antecedentes = [a for a in antecedentes if a]
    if not antecedentes:
        raise ErrorSintaxis("la regla no tiene antecedentes")

    consecuentes = [normalizar(c) for c in _RE_Y.split(" " + derecha.strip() + " ")]
    consecuentes = [c for c in consecuentes if c]
    if len(consecuentes) == 0:
        raise ErrorSintaxis("la regla no tiene consecuente")
    if len(consecuentes) > 1:
        raise ErrorSintaxis("solo se permite un consecuente por regla")

    # Quitar antecedentes repetidos conservando el orden
    vistos = []
    for a in antecedentes:
        if a not in vistos:
            vistos.append(a)
    return Regla(ident, vistos, consecuentes[0])


def leer_lista_hechos(texto):
    return [normalizar(h) for h in re.split(r"[,;]", texto) if normalizar(h)]


def cargar_archivo(ruta):
    """Lee un archivo de reglas. Regresa (reglas, hechos, meta). Lanza ErrorSintaxis con el número de línea."""
    reglas, hechos, meta = [], None, None
    errores = []
    with open(ruta, encoding="utf-8-sig") as f:
        lineas = f.readlines()

    for num, linea in enumerate(lineas, start=1):
        limpia = linea.strip()
        if not limpia or limpia.startswith("#"):
            continue
        mayus = limpia.upper()
        if mayus.startswith("HECHOS:") or mayus.startswith("FACTS:"):
            hechos = leer_lista_hechos(limpia.split(":", 1)[1])
            continue
        if mayus.startswith("META:") or mayus.startswith("GOAL:") or mayus.startswith("OBJETIVO:"):
            meta = normalizar(limpia.split(":", 1)[1])
            continue
        try:
            reglas.append(parsear_regla(limpia, ident_auto=f"R{len(reglas) + 1}"))
        except ErrorSintaxis as e:
            errores.append(f"  Línea {num}: {e}\n      -> {limpia}")

    ids = [r.id for r in reglas]
    repetidos = sorted({i for i in ids if ids.count(i) > 1})
    if repetidos:
        errores.append("  Identificadores de regla repetidos: " + ", ".join(repetidos))
    if errores:
        raise ErrorSintaxis("El archivo tiene errores de sintaxis:\n" + "\n".join(errores))
    if not reglas:
        raise ErrorSintaxis("El archivo no contiene ninguna regla")
    return reglas, hechos, meta


def guardar_archivo(ruta, reglas, hechos=None, meta=None):
    with open(ruta, "w", encoding="utf-8") as f:
        f.write("# Sistema de producción guardado por motor_inferencia.py\n")
        f.write("# Sintaxis: Rn: SI antecedente1 Y antecedente2 ... ENTONCES consecuente\n\n")
        for r in reglas:
            f.write(str(r) + "\n")
        if hechos:
            f.write("\nHECHOS: " + ", ".join(hechos) + "\n")
        if meta:
            f.write("META: " + meta + "\n")


# ============================================================================
#  Motor de inferencia
# ============================================================================

def fmt_conjunto(elementos):
    elementos = list(elementos)
    return "{ " + ", ".join(elementos) + " }" if elementos else "{ } (vacío)"


class Resultado:
    def __init__(self, exito, meta, modo, disparadas, justificacion, base_final, traza):
        self.exito = exito
        self.meta = meta
        self.modo = modo
        self.disparadas = disparadas            # todas las reglas disparadas, en orden
        self.justificacion = justificacion      # hecho -> regla que lo dedujo
        self.base_final = base_final
        self.traza = traza                      # lista de líneas

    def reglas_de_la_meta(self):
        """Reglas que efectivamente intervienen en la deducción de la meta (árbol de prueba)."""
        if not self.exito:
            return []
        usadas, pendientes, vistos = [], [self.meta], set()
        while pendientes:
            hecho = pendientes.pop()
            if hecho in vistos:
                continue
            vistos.add(hecho)
            regla = self.justificacion.get(hecho)
            if regla is not None:
                usadas.append(regla)
                pendientes.extend(regla.antecedentes)
        orden = {r.id: i for i, r in enumerate(self.disparadas)}
        return sorted(usadas, key=lambda r: orden.get(r.id, 0))


class MotorInferencia:
    def __init__(self, reglas, preguntar=False, entrada=input, salida=print):
        self.reglas = reglas
        self.preguntar = preguntar
        self.entrada = entrada
        self.salida = salida

    # ------------------------------------------------------------------
    def _log(self, traza, texto=""):
        traza.append(texto)
        if self.salida:
            self.salida(texto)

    # ------------------------------------------------------------------
    def encadenamiento_adelante(self, hechos, meta):
        """
        Encadenamiento hacia adelante (dirigido por los datos).

        BH <- hechos iniciales
        mientras la meta no esté en BH:
            CC <- reglas no disparadas cuyos antecedentes están todos en BH
                  y cuyo consecuente aún no está en BH
            si CC está vacío: FRACASO
            R  <- primera regla de CC (resolución de conflictos por orden)
            disparar R: agregar su consecuente a BH
        ÉXITO
        """
        traza, bh = [], list(dict.fromkeys(hechos))
        disparadas, justificacion = [], {}
        log = lambda t="": self._log(traza, t)

        log("=" * 70)
        log("ENCADENAMIENTO HACIA ADELANTE")
        log("=" * 70)
        log(f"Meta: {meta}")
        log(f"Base de hechos inicial: {fmt_conjunto(bh)}")
        log("Resolución de conflictos: se selecciona la primera regla del conjunto conflicto (orden de las reglas).")

        iteracion = 0
        while meta not in bh:
            iteracion += 1
            log("")
            log(f"--- Iteración {iteracion} " + "-" * 50)
            log(f"Base de hechos:      {fmt_conjunto(bh)}")
            conjunto_conflicto = [
                r for r in self.reglas
                if r not in disparadas
                and r.consecuente not in bh
                and all(a in bh for a in r.antecedentes)
            ]
            log(f"Conjunto conflicto:  {fmt_conjunto(r.id for r in conjunto_conflicto)}")
            if not conjunto_conflicto:
                log("El conjunto conflicto está vacío: no se pueden deducir más hechos.")
                break
            regla = conjunto_conflicto[0]
            log(f"Regla seleccionada:  {regla.id}")
            log(f"Regla disparada:     {regla}")
            bh.append(regla.consecuente)
            disparadas.append(regla)
            justificacion[regla.consecuente] = regla
            log(f"Nuevo hecho:         {regla.consecuente}")
            log(f"Base de hechos:      {fmt_conjunto(bh)}")
            if regla.consecuente == meta:
                log(f"La meta '{meta}' ya está en la base de hechos.")

        exito = meta in bh
        return Resultado(exito, meta, "adelante", disparadas, justificacion, bh, traza)

    # ------------------------------------------------------------------
    def encadenamiento_atras(self, hechos, meta):
        """
        Encadenamiento hacia atrás (dirigido por la meta).

        VERIFICAR(meta):
            si meta está en BH: ÉXITO
            CC <- reglas cuyo consecuente es la meta
            mientras CC no esté vacío:
                R <- primera regla de CC; quitar R de CC
                nuevas metas <- antecedentes de R
                si VERIFICAR(cada nueva meta) es verdadero para todas:
                    disparar R: agregar la meta a BH; ÉXITO
            (opcional) preguntar al usuario si la meta es cierta
            FRACASO
        """
        traza, bh = [], list(dict.fromkeys(hechos))
        disparadas, justificacion = [], {}
        log = lambda t="": self._log(traza, t)

        log("=" * 70)
        log("ENCADENAMIENTO HACIA ATRÁS")
        log("=" * 70)
        log(f"Meta: {meta}")
        log(f"Base de hechos inicial: {fmt_conjunto(bh)}")
        log("Resolución de conflictos: se prueban las reglas del conjunto conflicto en orden.")
        log("")

        negados = set()    # hechos que el usuario ya respondió que no son ciertos

        def verificar(objetivo, nivel, en_proceso):
            sangria = "    " * nivel
            log(f"{sangria}Meta: {objetivo}")
            if objetivo in bh:
                log(f"{sangria}  [OK] '{objetivo}' está en la base de hechos.")
                return True
            if objetivo in en_proceso:
                log(f"{sangria}  [X] Ciclo detectado: '{objetivo}' ya se está verificando. Se descarta este camino.")
                return False
            if objetivo in negados:
                log(f"{sangria}  [X] El usuario ya indicó que '{objetivo}' no es cierto.")
                return False

            conjunto_conflicto = [r for r in self.reglas if r.consecuente == objetivo]
            log(f"{sangria}  Conjunto conflicto (reglas que concluyen '{objetivo}'): "
                f"{fmt_conjunto(r.id for r in conjunto_conflicto)}")

            pendientes = list(conjunto_conflicto)
            while pendientes:
                regla = pendientes.pop(0)
                log(f"{sangria}  Regla seleccionada: {regla}")
                log(f"{sangria}  Nuevas metas: {fmt_conjunto(regla.antecedentes)}")
                cumple = True
                for antecedente in regla.antecedentes:
                    if not verificar(antecedente, nivel + 1, en_proceso | {objetivo}):
                        cumple = False
                        break
                if cumple:
                    bh.append(objetivo)
                    disparadas.append(regla)
                    justificacion[objetivo] = regla
                    log(f"{sangria}  Regla disparada: {regla.id}  ->  se agrega '{objetivo}' a la base de hechos")
                    log(f"{sangria}  Base de hechos: {fmt_conjunto(bh)}")
                    return True
                log(f"{sangria}  [X] {regla.id} no se puede disparar. "
                    f"Conjunto conflicto restante: {fmt_conjunto(r.id for r in pendientes)}")

            if self.preguntar and not conjunto_conflicto:
                respuesta = ""
                while respuesta not in ("s", "n"):
                    respuesta = self.entrada(f"{sangria}  ¿Es cierto que '{objetivo}'? (s/n): ").strip().lower()[:1]
                if respuesta == "s":
                    bh.append(objetivo)
                    log(f"{sangria}  [OK] El usuario confirma '{objetivo}'. Se agrega a la base de hechos.")
                    log(f"{sangria}  Base de hechos: {fmt_conjunto(bh)}")
                    return True
                negados.add(objetivo)
                log(f"{sangria}  [X] El usuario indica que '{objetivo}' no es cierto.")

            if not conjunto_conflicto:
                log(f"{sangria}  [X] '{objetivo}' no está en la base de hechos y ninguna regla lo concluye.")
            else:
                log(f"{sangria}  [X] Ninguna regla permitió demostrar '{objetivo}'.")
            return False

        exito = verificar(meta, 0, frozenset())
        return Resultado(exito, meta, "atras", disparadas, justificacion, bh, traza)

    # ------------------------------------------------------------------
    def evaluar(self, hechos, meta, modo):
        if modo == "adelante":
            res = self.encadenamiento_adelante(hechos, meta)
        else:
            res = self.encadenamiento_atras(hechos, meta)
        self._resumen(res)
        return res

    def _resumen(self, res):
        log = lambda t="": self._log(res.traza, t)
        log("")
        log("=" * 70)
        log("RESULTADO")
        log("=" * 70)
        if res.exito:
            log(f"ÉXITO: la meta '{res.meta}' fue validada.")
        else:
            log(f"FRACASO: la meta '{res.meta}' NO se pudo validar con las reglas y hechos dados.")
        log(f"Base de hechos final: {fmt_conjunto(res.base_final)}")
        log(f"Reglas disparadas (en orden): {fmt_conjunto(r.id for r in res.disparadas)}")
        if res.exito:
            cadena = res.reglas_de_la_meta()
            if cadena:
                log("Reglas que llevaron a la meta:")
                for r in cadena:
                    log(f"    {r}")
            else:
                log("La meta ya estaba en la base de hechos inicial: no fue necesario disparar reglas.")
        log("=" * 70)


# ============================================================================
#  Interfaz de consola (menú)
# ============================================================================

class Aplicacion:
    def __init__(self):
        self.reglas = []
        self.archivo = None
        self.hechos = []
        self.meta = None
        self.modo = "adelante"
        self.preguntar = False
        self.ultima_traza = None

    # ---------------- utilidades ----------------
    @staticmethod
    def pausa():
        input("\nPresione ENTER para continuar...")

    def siguiente_id(self):
        numeros = [int(m.group(1)) for r in self.reglas for m in [re.match(r"R(\d+)$", r.id)] if m]
        return f"R{max(numeros, default=0) + 1}"

    def buscar_regla(self, ident):
        ident = ident.strip().upper()
        if ident and not ident.startswith("R") and ident.isdigit():
            ident = "R" + ident
        return next((r for r in self.reglas if r.id == ident), None)

    def estado(self):
        print()
        print("=" * 70)
        print("                MOTOR DE INFERENCIA - SISTEMAS DE PRODUCCIÓN")
        print("=" * 70)
        print(f" Archivo de reglas : {self.archivo or '(ninguno)'}")
        print(f" Reglas cargadas   : {len(self.reglas)}")
        print(f" Base de hechos    : {fmt_conjunto(self.hechos)}")
        print(f" Objetivo meta     : {self.meta or '(sin definir)'}")
        print(f" Encadenamiento    : {'hacia ADELANTE' if self.modo == 'adelante' else 'hacia ATRÁS'}")
        print(f" Preguntar hechos  : {'sí' if self.preguntar else 'no'} (solo encadenamiento hacia atrás)")
        print("-" * 70)

    # ---------------- opciones ----------------
    def cargar(self, ruta=None):
        ruta = ruta or input("Ruta del archivo de reglas (.txt): ").strip().strip('"')
        if not ruta:
            return
        try:
            reglas, hechos, meta = cargar_archivo(ruta)
        except FileNotFoundError:
            print(f"[X] No se encontró el archivo '{ruta}'.")
            return
        except ErrorSintaxis as e:
            print(f"[X] {e}")
            print("    Use la opción 'Ver sintaxis' para revisar el formato.")
            return
        self.reglas, self.archivo = reglas, ruta
        print(f"[OK] Se cargaron {len(reglas)} reglas desde '{ruta}'.")
        if hechos is not None:
            self.hechos = hechos
            print(f"     Base de hechos tomada del archivo: {fmt_conjunto(hechos)}")
        if meta:
            self.meta = meta
            print(f"     Meta tomada del archivo: {meta}")

    def ver_reglas(self):
        if not self.reglas:
            print("No hay reglas cargadas.")
            return
        print("\nSISTEMA DE PRODUCCIÓN")
        for r in self.reglas:
            print("  " + str(r))

    def agregar_regla(self):
        print("Escriba la regla. Ejemplo:  SI tiene plumas Y vuela ENTONCES ave")
        texto = input("Regla: ").strip()
        if not texto:
            return
        try:
            regla = parsear_regla(texto, ident_auto=self.siguiente_id())
        except ErrorSintaxis as e:
            print(f"[X] Error de sintaxis: {e}")
            return
        if self.buscar_regla(regla.id):
            print(f"[X] Ya existe una regla con el identificador {regla.id}.")
            return
        self.reglas.append(regla)
        print(f"[OK] Regla agregada: {regla}")

    def modificar_regla(self):
        self.ver_reglas()
        if not self.reglas:
            return
        regla = self.buscar_regla(input("Identificador de la regla a modificar (ej. R3): "))
        if not regla:
            print("[X] No existe esa regla.")
            return
        print(f"Regla actual: {regla}")
        texto = input("Nueva regla (sin identificador): ").strip()
        if not texto:
            return
        try:
            nueva = parsear_regla(texto, ident_auto=regla.id)
        except ErrorSintaxis as e:
            print(f"[X] Error de sintaxis: {e}")
            return
        nueva.id = regla.id
        self.reglas[self.reglas.index(regla)] = nueva
        print(f"[OK] Regla modificada: {nueva}")

    def eliminar_regla(self):
        self.ver_reglas()
        if not self.reglas:
            return
        regla = self.buscar_regla(input("Identificador de la regla a eliminar (ej. R3): "))
        if not regla:
            print("[X] No existe esa regla.")
            return
        self.reglas.remove(regla)
        print(f"[OK] Regla eliminada: {regla}")

    def guardar(self):
        if not self.reglas:
            print("No hay reglas para guardar.")
            return
        ruta = input("Nombre del archivo donde guardar (.txt): ").strip().strip('"')
        if not ruta:
            return
        guardar_archivo(ruta, self.reglas, self.hechos, self.meta)
        self.archivo = ruta
        print(f"[OK] Sistema de producción guardado en '{ruta}'.")

    def definir_hechos(self):
        print(f"Base de hechos actual: {fmt_conjunto(self.hechos)}")
        print("  1. Reemplazar toda la base de hechos")
        print("  2. Agregar hechos")
        print("  3. Quitar hechos")
        op = input("Opción: ").strip()
        if op == "1":
            self.hechos = leer_lista_hechos(input("Hechos separados por coma: "))
        elif op == "2":
            for h in leer_lista_hechos(input("Hechos a agregar (separados por coma): ")):
                if h not in self.hechos:
                    self.hechos.append(h)
        elif op == "3":
            quitar = leer_lista_hechos(input("Hechos a quitar (separados por coma): "))
            self.hechos = [h for h in self.hechos if h not in quitar]
        else:
            return
        print(f"[OK] Base de hechos: {fmt_conjunto(self.hechos)}")

    def definir_meta(self):
        meta = normalizar(input("Objetivo meta: "))
        if meta:
            self.meta = meta
            consecuentes = {r.consecuente for r in self.reglas}
            if self.reglas and meta not in consecuentes and meta not in self.hechos:
                print("[!] Aviso: ninguna regla concluye esa meta y no está en la base de hechos.")
            print(f"[OK] Meta: {self.meta}")

    def seleccionar_modo(self):
        print("  1. Encadenamiento hacia ADELANTE (dirigido por los datos)")
        print("  2. Encadenamiento hacia ATRÁS (dirigido por la meta)")
        op = input("Opción: ").strip()
        if op in ("1", "2"):
            self.modo = "adelante" if op == "1" else "atras"
            print(f"[OK] Encadenamiento hacia {'adelante' if self.modo == 'adelante' else 'atrás'}.")

    def opcion_preguntar(self):
        self.preguntar = not self.preguntar
        print(f"[OK] Preguntar hechos desconocidos: {'activado' if self.preguntar else 'desactivado'}.")
        print("     (En encadenamiento hacia atrás, si una meta no está en la base de hechos y ninguna")
        print("      regla la concluye, el programa le preguntará si es cierta.)")

    def ejecutar(self):
        faltan = []
        if not self.reglas:
            faltan.append("el sistema de reglas")
        if not self.meta:
            faltan.append("el objetivo meta")
        if faltan:
            print("[X] Falta definir: " + ", ".join(faltan) + ".")
            return
        motor = MotorInferencia(self.reglas, preguntar=self.preguntar)
        res = motor.evaluar(self.hechos, self.meta, self.modo)
        self.ultima_traza = res.traza

    def guardar_traza(self):
        if not self.ultima_traza:
            print("Aún no se ha ejecutado ninguna inferencia.")
            return
        ruta = input("Nombre del archivo para la traza (.txt): ").strip().strip('"')
        if not ruta:
            return
        with open(ruta, "w", encoding="utf-8") as f:
            f.write("\n".join(self.ultima_traza) + "\n")
        print(f"[OK] Traza guardada en '{ruta}'.")

    # ---------------- ciclo principal ----------------
    def menu(self):
        opciones = {
            "1": ("Cargar sistema de reglas desde archivo", self.cargar),
            "2": ("Ver reglas", self.ver_reglas),
            "3": ("Agregar regla", self.agregar_regla),
            "4": ("Modificar regla", self.modificar_regla),
            "5": ("Eliminar regla", self.eliminar_regla),
            "6": ("Guardar reglas en archivo", self.guardar),
            "7": ("Definir base de hechos inicial", self.definir_hechos),
            "8": ("Definir objetivo meta", self.definir_meta),
            "9": ("Seleccionar encadenamiento (adelante / atrás)", self.seleccionar_modo),
            "10": ("EJECUTAR INFERENCIA", self.ejecutar),
            "11": ("Guardar la última traza en archivo", self.guardar_traza),
            "12": ("Activar/desactivar preguntar hechos desconocidos", self.opcion_preguntar),
            "13": ("Ver sintaxis del archivo de reglas", lambda: print(SINTAXIS)),
        }
        while True:
            self.estado()
            for clave, (texto, _) in opciones.items():
                print(f" {clave:>2}. {texto}")
            print("  0. Salir")
            op = input("\nSeleccione una opción: ").strip()
            if op == "0":
                print("Hasta luego.")
                return
            if op in opciones:
                print()
                opciones[op][1]()
                self.pausa()
            else:
                print("[X] Opción no válida.")


# ============================================================================
#  Programa principal
# ============================================================================

def main(argv=None):
    p = argparse.ArgumentParser(
        description="Motor de inferencia: encadenamiento hacia adelante y hacia atrás.",
        epilog="Sin --meta se abre el menú interactivo.")
    p.add_argument("archivo", nargs="?", help="archivo de texto con el sistema de reglas")
    p.add_argument("--hechos", help="base de hechos inicial, separada por comas (reemplaza la del archivo)")
    p.add_argument("--meta", help="objetivo meta (reemplaza la del archivo)")
    p.add_argument("--modo", choices=["adelante", "atras"], help="tipo de encadenamiento")
    p.add_argument("--preguntar", action="store_true",
                   help="en encadenamiento hacia atrás, preguntar por hechos que no se pueden deducir")
    p.add_argument("--traza", help="guardar la traza completa en este archivo")
    p.add_argument("--sintaxis", action="store_true", help="mostrar la sintaxis del archivo de reglas")
    args = p.parse_args(argv)

    if args.sintaxis:
        print(SINTAXIS)
        return 0

    # Modo directo: se ejecuta una sola evaluación sin menú
    if args.archivo and args.modo:
        try:
            reglas, hechos, meta = cargar_archivo(args.archivo)
        except (FileNotFoundError, ErrorSintaxis) as e:
            print(f"[X] {e}")
            return 2
        if args.hechos is not None:
            hechos = leer_lista_hechos(args.hechos)
        if args.meta:
            meta = normalizar(args.meta)
        if not meta:
            print("[X] Falta el objetivo meta (use --meta o la línea META: en el archivo).")
            return 2
        motor = MotorInferencia(reglas, preguntar=args.preguntar)
        res = motor.evaluar(hechos or [], meta, args.modo)
        if args.traza:
            with open(args.traza, "w", encoding="utf-8") as f:
                f.write("\n".join(res.traza) + "\n")
        return 0 if res.exito else 1

    app = Aplicacion()
    if args.archivo:
        app.cargar(args.archivo)
    if args.hechos is not None:
        app.hechos = leer_lista_hechos(args.hechos)
    if args.meta:
        app.meta = normalizar(args.meta)
    if args.preguntar:
        app.preguntar = True
    try:
        app.menu()
    except (KeyboardInterrupt, EOFError):
        print("\nPrograma terminado.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
