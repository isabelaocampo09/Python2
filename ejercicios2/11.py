#Un hacendado compró 35 caballos. Si hubiera comprado 5 caballos más por 
# el mismo precio, cada caballo le costaría $10,000 menos. ¿Cuánto pagó por cada caballo?

import random

for precio_por_caballo in range(1000, 1000000, 1000):  # probamos posibles precios
    P = precio_por_caballo * 35
    if (P / 35) - (P / 40) == 10000:
        print(f"Coeficiente calculado: {(1/35) - (1/40)}")
        print(f"Precio total pagado: {P}")
        print(f"Precio por cada caballo: {precio_por_caballo}")
        break
