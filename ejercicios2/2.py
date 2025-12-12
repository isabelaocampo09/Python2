#La edad de A es triple que la de B y hace 5 años era el cuádruple de la de B. 
# hallar las edades actuales.

import random

for B in range(1, 100):
    A = 3 * B
    if A - 5 == 4 * (B - 5):
        print(f"Edad de A: {A} años")
        print(f"Edad de B: {B} años")
        break