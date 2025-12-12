#Seis personas iban a comprar una casa contribuyendo por partes iguales, 
# pero dos de ellas desistieron del negocio y entonces cada una de las restantes 
# tuvo que poner 20,000,000 bolívares más. ¿Cuál es el valor de la casa?

import random

for x in range(1, 300000000):  
    if 6*x == 4*(x + 20000000):
        print(f"Aporte inicial por persona: {x} bolívares")
        print(f"Valor total de la casa: {6*x} bolívares")
        break