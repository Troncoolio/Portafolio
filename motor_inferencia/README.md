# Motor de inferencia

Programa que evalúa un sistema de producción con **encadenamiento hacia adelante** y **hacia atrás**.

```
python motor_inferencia.py                      # menú interactivo
python motor_inferencia.py reglas/animales.txt  # menú con un archivo ya cargado
python pruebas.py                               # casos de prueba automáticos
```

* Requiere Python 3.8+ (sin bibliotecas adicionales).
* Sintaxis de las reglas: `R1: SI antecedente1 Y antecedente2 ENTONCES consecuente` (ver `python motor_inferencia.py --sintaxis`).
* Manual: `docs/Manual_de_Usuario.pdf` · Casos de prueba: `docs/Casos_de_Prueba.pdf` · Trazas: `casos_prueba/`.
