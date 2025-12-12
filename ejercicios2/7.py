#Tenía $85. Gasté cierta suma y lo que me queda es el cuádruple de lo que gasté ¿Cuánto gasté?

import random

for x in range(1, 86):
    if 85 - x == 4*x:
        print(f"Lo gastado fue: {x} dólares")
        print(f"Lo que quedó es: {85 - x} dólares")
        break