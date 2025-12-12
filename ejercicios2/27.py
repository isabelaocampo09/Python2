#  Cada día lunes a jueves, gano $60 más que lo que gané el día anterior. 
# Si el jueves gano el cuádruple de lo del lunes, ¿Cuánto gano cada día?

import random

for L in range(0, 500):  # posibles ganancias del lunes
    martes = L + 60
    miercoles = L + 120
    jueves = L + 180
    if jueves == 4 * L:
        print(f"Lunes: ${L}")
        print(f"Martes: ${martes}")
        print(f"Miércoles: ${miercoles}")
        print(f"Jueves: ${jueves}")
        print(f"Verificación: Jueves = 4*L = {4*L}")
        break