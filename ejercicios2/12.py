#  El exceso del triple de un número sobre 55 equivale al exceso de 233 sobre el número. Hallar el número.

import random

for x in range(-500, 500):
    if 3*x - 55 == 233 - x:
        print(f"El número es: {x}")
        break
