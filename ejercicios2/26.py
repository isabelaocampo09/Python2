# A y B empiezan a jugar teniendo A doble dinero que B. A pierde $400 y entonces 
# B tiene el doble de lo que tiene A. ¿con cuánto empezó a jugar cada uno?

import random

for B in range(0, 2000):
    A = 2 * B
    if B + 400 == 2 * (A - 400):
        print(f"A empezó con: ${A}")
        print(f"B empezó con: ${B}")
        print(f"Verificación: B+400 = {B+400}, 2*(A-400) = {2*(A-400)}")
        break
