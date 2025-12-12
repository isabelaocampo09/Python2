# Tenía cierta suma de dinero. Ahorré una suma igual a lo que tenía y gasté 50 nuevos soles; 
# luego ahorré una suma igual al doble de lo que me quedaba y gasté 390 nuevos soles. 
# Si ahora no tengo nada ¿Cuánto tenía al principio?

import random

for L in range(0, 500):  # posibles ganancias del lunes
    martes = L + 60
    miercoles = L + 120
    jueves = L + 180
    if jueves == 4 * L:
        print(f"Lunes: ${L}")
        print(f"Martes: ${martes}")
        print(f"Miércoles: ${miercoles}")
        print(f"Jueves: ${jueves}")
        print(f"Verificación: Jueves = 4*L = {4*L}")
        break