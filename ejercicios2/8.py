#Hace 12 años la edad de A era el doble de la de B y dentro de 12 años, 
# la edad de A será 68 años menos que el triple de la de B. hallar las edades actuales.

import random

for A in range(1, 120):
    for B in range(1, 120):
        if A - 12 == 2*(B - 12) and A + 12 == 3*(B + 12) - 68:
            print(f"A = {A} años")
            print(f"B = {B} años")
            break
    else:
        continue
    break