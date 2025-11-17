def pares(n, m):

    if not (n > 0 and m > 0 and n < m):
        raise Exception("No es posible continuar con la operación")

    inicio = n if n % 2 == 0 else n + 1

    for numero in range(inicio, m + 1, 2):
        yield numero


if __name__ == "__main__":
    print("=" * 50)
    print("GENERADOR DE NÚMEROS PARES")
    print("=" * 50)
    print("\n" + "=" * 50)

    print("PRUEBAS DE VALIDACIÓN (casos incorrectos)")
    print("=" * 50)
    print("\n--- Caso 1: n mayor que m ---")
    try:
        resultado = list(pares(10, 5))
        print(f"Resultado: {resultado}")
    except Exception as e:
        print(f"Error capturado: {e}")

    print("\n--- Caso 2: n igual a 0 ---")
    try:
        resultado = list(pares(0, 10))
        print(f"Resultado: {resultado}")
    except Exception as e:
        print(f"Error capturado: {e}")

    print("\n--- Caso 3: m negativo ---")
    try:
        resultado = list(pares(5, -10))
        print(f"Resultado: {resultado}")
    except Exception as e:
        print(f"Error capturado: {e}")

    try:
        n = int(input("\nIngresa el valor de n (límite inferior): "))
        m = int(input("Ingresa el valor de m (límite superior): "))

        print(f"\nNúmeros pares entre {n} y {m}:")
        pares_lista = list(pares(n, m))
        print(pares_lista)
        print(f"\nTotal de números pares encontrados: {len(pares_lista)}")

    except Exception as e:
        print(f"\nError: {e}")
    except ValueError:
        print("\nError: Debes ingresar números enteros válidos")
