# Un hombre deja una herencia de 16,500,000 colones para repartir entre 3 hijos y 2 hijas, 
# y manda que cada hija reciba 2,000,000 más que cada hijo. Hallar la parte de cada hijo e hija.

import random

for x in range(0, 10000000, 100000):
    hijo = x
    hija = x + 2000000
    total = 3*hijo + 2*hija
    if total == 16500000:
        print(f"Herencia por cada hijo: {hijo}")
        print(f"Herencia por cada hija: {hija}")
        print(f"Verificación del total: {total}")
        break