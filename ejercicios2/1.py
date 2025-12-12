# Dividir 196 en tres partes tales que la segunda sea el doble de la primera y la suma de las primeras exceda 
# a la tercera en 20.

import random

for x in range(1, 197):
    y = 2 * x
    z = x + y - 20
    if x + y + z == 196:
        print(f"Primera parte: {x}")
        print(f"Segunda parte: {y}")
        print(f"Tercera parte: {z}")
        break