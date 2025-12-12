# La diferencia de los cuadrados de dos números enteros consecutivos es 31. Hallar los números.

import random

for n in range(-500, 500):
    if (n + 1)**2 - n**2 == 31:
        print(f"El número menor es: {n}")
        print(f"El número mayor es: {n + 1}")
        break