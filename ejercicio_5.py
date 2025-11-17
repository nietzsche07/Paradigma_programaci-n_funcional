def imprimir_resultado(funcion):
    def wrapper(*args, **kwargs):
        resultado = funcion(*args, **kwargs)

        print(f"El resultado de {funcion.__name__} es: {resultado}")

        return resultado

    return wrapper


@imprimir_resultado
def suma(a, b):
    """Suma dos números"""
    return a + b


@imprimir_resultado
def resta(a, b):
    """Resta dos números"""
    return a - b


@imprimir_resultado
def multiplicacion(a, b):
    """Multiplica dos números"""
    return a * b


@imprimir_resultado
def division(a, b):
    """Divide dos números"""
    if b == 0:
        return "Error: División por cero"
    return a / b


@imprimir_resultado
def potencia(base, exponente):
    """Calcula la potencia de un número"""
    return base**exponente


if __name__ == "__main__":
    print("=" * 50)
    print("DECORADOR PARA IMPRIMIR RESULTADOS")
    print("=" * 50)

    print("\n--- Ejemplos de uso ---")

    print("\nEjemplo 1: Suma")
    resultado1 = suma(10, 5)

    print("\nEjemplo 2: Resta")
    resultado2 = resta(20, 8)

    print("\nEjemplo 3: Multiplicación")
    resultado3 = multiplicacion(7, 6)

    print("\nEjemplo 4: División")
    resultado4 = division(50, 2)

    print("\nEjemplo 5: Potencia")
    resultado5 = potencia(2, 10)

    print("\n" + "=" * 50)
    print("PRUEBA TUS PROPIAS OPERACIONES")
    print("=" * 50)

    try:
        print("\n¿Qué operación deseas realizar?")
        print("1. Suma")
        print("2. Resta")
        print("3. Multiplicación")
        print("4. División")
        print("5. Potencia")

        opcion = input("\nElige una opción (1-5): ")

        if opcion in ["1", "2", "3", "4", "5"]:
            a = float(input("Ingresa el primer número: "))
            b = float(input("Ingresa el segundo número: "))

            if opcion == "1":
                suma(a, b)
            elif opcion == "2":
                resta(a, b)
            elif opcion == "3":
                multiplicacion(a, b)
            elif opcion == "4":
                division(a, b)
            elif opcion == "5":
                potencia(a, b)
        else:
            print("Opción no válida")

    except ValueError:
        print("\nError: Debes ingresar números válidos")
    except Exception as e:
        print(f"\nError: {e}")
