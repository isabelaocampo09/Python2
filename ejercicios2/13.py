# Hallar tres números enteros consecutivos, tales que el doble del menor más 
# el triple del mediano más el cuádruple del mayor equivalga a 740.

import random

for n in range(0, 200):
    a = n
    b = n + 1
    c = n + 2
    if 2*a + 3*b + 4*c == 740:
        print(f"El menor es: {a}")
        print(f"El mediano es: {b}")
        print(f"El mayor es: {c}")
        print(f"Verificación: 2*{a} + 3*{b} + 4*{c} = {2*a + 3*b + 4*c}")
        break