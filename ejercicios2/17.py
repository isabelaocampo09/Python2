# La edad de A es el triple de la de B, y la de B es 5 veces la de C. 
# B tiene 12 años más que C. ¿Qué edad tiene cada uno?

import random

for C in range(0, 100):
    B = 5 * C
    A = 3 * B

    if B == C + 12:
        print(f"Edad de C: {C}")
        print(f"Edad de B: {B}")
        print(f"Edad de A: {A}")
        break
