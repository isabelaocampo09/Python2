#Puedes crear una cadena usando comillas simples o dobles:

cadena1 = "Hola mundo"
cadena2 = 'Python es genial'

#También puedes usar comillas triples para cadenas multilínea:

cadena3 = """Esta es una
cadena de varias líneas"""

#Operaciones comunes con cadenas

#1. Concatenación
nombre = "Ana"
saludo = "Hola " + nombre

#2. Repetición
eco = "Hey! " * 3

#3. Índices = Acceder a caracteres:

texto = "Python"
print(texto[0])  
print(texto[-1]) 

#4. Slicing = Obtener partes de la cadena:

texto = "Python"
print(texto[0:3])  
print(texto[2:])   

#Funciones útiles de cadenas:

texto = "hola mundo"

texto.upper()      # "HOLA MUNDO"
texto.lower()      # "hola mundo"
texto.capitalize() # "Hola mundo"
texto.title()      # "Hola Mundo"
texto.strip()      # Quita espacios
texto.replace("o", "0")  # "h0la mund0"
texto.lstrip() #Quita espacio al inicio 

#Strings como listas (inmutables)

#Aunque puedes recorrerlas como listas

for letra in "Python":
    print(letra)

#no puedes modificar un carácter directamente:

texto = "Hola"

# texto[0] = "h"  #ERROR

#F-strings (formato moderno)

#La forma más cómoda de crear texto dinámico:

nombre = "Luis"
edad = 25

mensaje = f"Me llamo {nombre} y tengo {edad} años."

#Concatenar texto sin saltos de línea:

cadena1 = "HOLA"
cadena2 = "ADSO"
cadena3 = "2025"

cadenaSinSaltos = ([])