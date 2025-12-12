# Un hombre ha recorrido 150 kilómetros. En auto recorrió una distancia triple que, 
# a caballo y a pie, 20 kilómetros menos que a caballo. ¿Cuántos kilómetros recorrió cada modo?

import random

for C in range(0, 200):  # probamos posibles kilómetros a caballo
    P = C - 20
    A = 3 * C
    total = A + C + P
    if total == 150:
        print(f"Kilómetros a caballo: {C}")
        print(f"Kilómetros a pie: {P}")
        print(f"Kilómetros en auto: {A}")
        print(f"Verificación: {total} km en total")
        break