# Una sala tiene doble largo que ancho. Si el largo se disminuye en 6 m y el ancho 
# se aumenta en 4 m, la superficie de la sala no varía. Hallar las dimensiones de la sala.

import random

for A in range(1, 100):
    L = 2 * A
    if (L - 6) * (A + 4) == L * A:
        print(f"Ancho: {A} m")
        print(f"Largo: {L} m")
        print(f"Verificación: (L-6)*(A+4) = {(L-6)*(A+4)}, L*A = {L*A}")
        break