# A tiene el triple de lo que tiene B, y B el doble de lo de C. Si A pierde $1 y B pierde $3, 
# la diferencia de lo que les queda a A y a B es el doble de lo que tendría C si ganara $20. 
# ¿Cuánto tiene cada uno?

import random

for C in range(0, 200):
    B = 2 * C
    A = 3 * B
    if (A - 1) - (B - 3) == 2 * (C + 20):
        print(f"A tiene: ${A}")
        print(f"B tiene: ${B}")
        print(f"C tiene: ${C}")
        print(f"Verificación: (A-1)-(B-3) = {(A-1)-(B-3)}, 2*(C+20) = {2*(C+20)}")
        break