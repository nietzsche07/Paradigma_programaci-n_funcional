def factorial(n):
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos")

    if n == 0 or n == 1:
        return 1

    resultado = 1
    for i in range(2, n + 1):
        resultado *= i

    return resultado


if __name__ == "__main__":
    print("=" * 50)
    print("CALCULADORA DE FACTORIAL")
    print("=" * 50)

    try:
        numero = int(input("\nIngresa un número para calcular su factorial: "))

        resultado = factorial(numero)

        print(f"\n{numero}! = {resultado}")

    except ValueError as e:
        print(f"\nError: {e}")
    except Exception as e:
        print(f"\nError: Debes ingresar un número entero válido")
