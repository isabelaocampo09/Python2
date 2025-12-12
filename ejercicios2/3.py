# Un comerciante adquiere 50 trajes y 35 pares de zapatos por 16,000 nuevos soles. 
# Cada traje costó el doble de lo que costó cada par de zapatos más 50 nuevos soles. 
# Hallar el precio de un traje y de un par de zapatos.

import random

for x in range(1, 20000):  # precio zapatos
    y = 2*x + 50           # precio traje
    if 50*y + 35*x == 16000:
        print(f"Precio de un par de zapatos: {x} soles")
        print(f"Precio de un traje: {y} soles")
        break