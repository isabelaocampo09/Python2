# La suma de dos números es 108 y el doble del mayor excede al triple 
# del menor en 156. Hallar los números.

import random

for x in range(1, 109):
    for y in range(1, 109):
        if x + y == 108 and 2*x == 3*y + 156:
            print(f"Mayor: {x}")
            print(f"Menor: {y}")