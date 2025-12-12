# Una persona compró dos caballos y pagó por ambos $120,000. Si el caballo de menor 
# precio hubiera costado $15,000 más, el de mayor precio habría costado el doble. 
# ¿Cuánto costó cada caballo?

import random

for x in range(0, 120001, 1000):  # posibles precios del caballo barato
    y = 120000 - x
    if y == 2 * (x + 15000):
        print(f"Caballo de menor precio: ${x}")
        print(f"Caballo de mayor precio: ${y}")
        print(f"Verificación: x + y = {x + y}, y = 2*(x+15000) = {2*(x+15000)}")
        break