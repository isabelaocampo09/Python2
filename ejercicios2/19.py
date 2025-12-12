#  El martes gané el doble de lo que gané el lunes; el miércoles el doble de lo que gané el martes; 
# el jueves el doble de lo que gané el miércoles; el viernes $30 menos que el jueves y el sábado 
# $10 más que el viernes. Si en los 6 días he ganado $911, ¿Cuánto gané cada día?

import random

for L in range(0, 500):  # probamos posibles ganancias del lunes
    martes = 2 * L
    miercoles = 4 * L
    jueves = 8 * L
    viernes = jueves - 30
    sabado = viernes + 10

    total = L + martes + miercoles + jueves + viernes + sabado

    if total == 911:
        print(f"Lunes: ${L}")
        print(f"Martes: ${martes}")
        print(f"Miércoles: ${miercoles}")
        print(f"Jueves: ${jueves}")
        print(f"Viernes: ${viernes}")
        print(f"Sábado: ${sabado}")
        print(f"Verificación - Total en 6 días: ${total}")
        break