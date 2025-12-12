# Entre A y B tienen $36. Si A perdiera $16, lo que tiene B sería el triple de 
# lo que le quedaría a A. ¿Cuánto tiene cada uno?

import random

for A in range(0, 36):
    B = 36 - A
    if B == 3 * (A - 16):
        print(f"A tiene: ${A}")
        print(f"B tiene: ${B}")
        print(f"Verificación: A + B = {A + B}, B = 3*(A-16) = {3*(A-16)}")
        break