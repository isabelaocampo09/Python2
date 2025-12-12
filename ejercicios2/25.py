#A y B empiezan a jugar con 80 quetzales cada uno. ¿Cuánto ha perdido A si B tiene ahora el triple de lo que tiene A?

import random

for x in range(0, 81):
    if 80 + x == 3 * (80 - x):
        print(f"A ha perdido: ${x}")
        print(f"A tiene ahora: ${80 - x}")
        print(f"B tiene ahora: ${80 + x}")
        print(f"Verificación: B = 3*(A) = {3*(80-x)}")
        break