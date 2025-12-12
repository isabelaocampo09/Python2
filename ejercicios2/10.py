# Si a un número se resta 24 y la diferencia se multiplica por 12, 
# el resultado es el mismo que si al número se resta 27 y la diferencia 
# se multiplica por 24. Hallar el número.

import random

for x in range(1, 200):
    if 12*(x - 24) == 24*(x - 27):
        print(f"El número es: {x}")
        break