def dividir_numeros():
    try:
        numero1 = int(input("Introduce el primer número: "))
        numero2 = int(input("Introduce el segundo número: "))
        resultado = numero1 / numero2
        print(f"El resultado es: {resultado}")
        return resultado
    except ValueError:
        print("Error: Debes introducir un número válido")
    except ZeroDivisionError:
        print("Error: No es posible dividir entre cero")
    finally:
        print("Operación finalizada")

# Llamada a la función
dividir_numeros()