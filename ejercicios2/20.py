# Hallar dos números cuya diferencia es 18 y cuya suma es el triple de su diferencia.

import random

for x in range(0, 100):
    for y in range(0, 100):
        if x - y == 18 and x + y == 3 * 18:
            print(f"Número mayor: {x}")
            print(f"Número menor: {y}")
            print(f"Verificación: x - y = {x - y}, x + y = {x + y}")
            break
    else:
        continue
    break