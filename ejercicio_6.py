def suma_recursiva(n):
    if n < 0:
        raise ValueError("El número debe ser mayor o igual a 0")

    if n == 0:
        return 0

    return n + suma_recursiva(n - 1)


if __name__ == "__main__":
    print("=" * 50)
    print("SUMA RECURSIVA DE 1 A N")
    print("=" * 50)

    print("\n--- Ejemplos ---")

    ejemplos = [5, 10, 1, 0, 100]

    for num in ejemplos:
        resultado = suma_recursiva(num)
        print(f"Suma de 1 a {num} = {resultado}")

    print("\n--- Explicación del proceso (n=5) ---")
    print("suma_recursiva(5) = 5 + suma_recursiva(4)")
    print("                  = 5 + (4 + suma_recursiva(3))")
    print("                  = 5 + (4 + (3 + suma_recursiva(2)))")
    print("                  = 5 + (4 + (3 + (2 + suma_recursiva(1))))")
    print("                  = 5 + (4 + (3 + (2 + (1 + suma_recursiva(0)))))")
    print("                  = 5 + (4 + (3 + (2 + (1 + 0))))")
    print("                  = 5 + 4 + 3 + 2 + 1")
    print("                  = 15")

    print("\n--- Prueba de validación (número negativo) ---")
    try:
        resultado = suma_recursiva(-5)
        print(f"Resultado: {resultado}")
    except ValueError as e:
        print(f"Error capturado: {e}")

    print("\n" + "=" * 50)
    print("CALCULA TU PROPIA SUMA")
    print("=" * 50)

    try:
        n = int(input("\nIngresa un número n para calcular la suma de 1 a n: "))

        resultado = suma_recursiva(n)

        print(f"\n{'='*50}")
        print(f"La suma de 1 a {n} es: {resultado}")
        print(f"{'='*50}")

        print(
            f"\nVerificación con la fórmula: n(n+1)/2 = {n}({n}+1)/2 = {n * (n + 1) // 2}"
        )

    except ValueError as e:
        if "must be" in str(e) or "invalid literal" in str(e):
            print("\nError: Debes ingresar un número entero válido")
        else:
            print(f"\nError: {e}")
    except RecursionError:
        print("\nError: El número es demasiado grande para calcular recursivamente")
