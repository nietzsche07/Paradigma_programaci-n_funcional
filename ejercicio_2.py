def calcular_area_rectangulo(anchura, altura):
    return anchura * altura


if __name__ == "__main__":
    print("=" * 50)
    print("CALCULADORA DE ÁREA DE RECTÁNGULO")
    print("=" * 50)

    try:
        anchura = float(input("\nIngresa la anchura del rectángulo: "))
        altura = float(input("Ingresa la altura del rectángulo: "))

        if anchura <= 0 or altura <= 0:
            print("\nError: La anchura y altura deben ser valores positivos")
        else:
            area = calcular_area_rectangulo(anchura, altura)

            print(f"\n{'='*50}")
            print(f"Anchura: {anchura}")
            print(f"Altura: {altura}")
            print(f"Área del rectángulo: {area}")
            print(f"{'='*50}")

    except ValueError:
        print("\nError: Debes ingresar números válidos")
