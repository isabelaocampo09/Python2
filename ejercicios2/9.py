#Tengo $1.85 en monedas de 10 y 5 centavos. Si en total tengo 22 monedas, 
# ¿Cuántas son de 10 centavos y cuántas de 5 centavos?

import random

for x in range(23):
    for y in range(23):
        if x + y == 22 and 10*x + 5*y == 185:
            print(f"Monedas de 10 centavos: {x}")
            print(f"Monedas de 5 centavos: {y}")
            break
    else:
        continue
    break