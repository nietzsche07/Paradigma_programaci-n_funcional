es_positivo = lambda x: x > 0

if __name__ == "__main__":

    try:
        entrada = input(
            "\nIngresa números separados por espacios (o Enter para omitir): "
        )

        if entrada.strip():
            lista_usuario = [float(num) for num in entrada.split()]

            print(f"\nTu lista:")
            print(lista_usuario)

            positivos_usuario = list(filter(es_positivo, lista_usuario))

            print(f"\nNúmeros positivos de tu lista:")
            print(positivos_usuario)
            print(f"\nCantidad de números positivos: {len(positivos_usuario)}")
        else:
            print("\nNo se ingresaron números.")

    except ValueError:
        print("\nError: Asegúrate de ingresar solo números separados por espacios")
