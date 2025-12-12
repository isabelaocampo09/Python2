# Dentro de 5 años la edad de A será el triple de la de B, y 15 años después 
# la edad de A será el doble de la de B. hallar las edades actuales.

import random

for B in range(0, 120):
    A = 3*B + 10
    if A == 2*B + 20:
        print(f"Edad actual de B: {B}")
        print(f"Edad actual de A: {A}")
        break