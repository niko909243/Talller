# Definimos la función suma que recibe dos parámetros y devuelve su suma
def suma(a, b):
    return a + b
# Definimos la función resta que recibe dos parámetros y devuelve la diferencia
def resta(a, b):
     return a - b
# Definimos la función multiplicación que recibe dos parámetros y devuelve el producto
def multiplicacion(a, b):
     return a * b

# Definimos la función división que recibe dos parámetros
def division(a, b):
     if b != 0:  # Validamos que el divisor no sea cero
          return a / b
     else:
         # Si el divisor es cero, mostramos un mensaje de error y devolvemos None
         print("Error: División por cero") 
         return None
     
# Función principal de la calculadora
def calculadora():
     # Bucle infinito para que el menú se repita hasta que el usuario decida salir
     while True: 
        # Mostramos el menú de opciones
        print("\n--- Calculadora Imperativa ---") 
        print("1. Suma") 
        print("2. Resta") 
        print("3. Multiplicación") 
        print("4. División") 
        print("5. Salir")

        # Pedimos al usuario que seleccione una opción
        opcion = input("Selecciona una opción: ")

        # Si elige "5", salimos del bucle y terminamos el programa
        if opcion == "5": 
            print("Saliendo de la calculadora...") 
            break

        # Pedimos los números al usuario y los convertimos a tipo float
        a = float(input("Ingresa el primer número: ")) 
        b = float(input("Ingresa el segundo número: "))


        # Evaluamos la opción seleccionada y ejecutamos la operación correspondiente
        if opcion == "1": 
            print("Resultado:", suma(a, b)) # Llamamos a la función suma
        elif opcion == "2": 
            print("Resultado:", resta(a, b)) # Llamamos a la función resta

        elif opcion == "3": 
            print("Resultado:", multiplicacion(a, b))# Llamamos a la función multiplicación

        elif opcion == "4": 
            resultado = division(a, b)# Llamamos a la función división 

        if resultado is not None:# Validamos que no haya error de división por cero
            print("Resultado:", resultado) 

        else: # Si el usuario escribe una opción inválida, mostramos un mensaje de error
            print("Opción inválida, intenta de nuevo.")
            
# Ejecutamos la calculadora llamando a la función principal
calculadora()


