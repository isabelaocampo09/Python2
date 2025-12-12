#El largo de un buque que es 461 pies, excede en 11 pies a 9 veces el ancho. 
# Hallar el ancho.

import random

for x in range(1, 500):
    if 9*x + 11 == 461:
        print(f"El ancho del buque es: {x} pies")
        break