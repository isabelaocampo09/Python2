# Cinco personas compraron una tienda contribuyendo por partes iguales. Si tuvieran 
# 2 socios más, cada uno pagaría 800,000 bolívares menos. ¿Cuánto costó la tienda?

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
