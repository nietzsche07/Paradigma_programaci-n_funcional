def validar_dni(dni):
    return dni.isdigit() and (len(dni) == 7 or len(dni) == 8)


def generar_identificador(nombre_completo, dni):

    partes = nombre_completo.split()

    primer_nombre = partes[0]

    apellido = partes[-1]

    cantidad_letras_apellido = len(apellido)

    primeros_3_dni = dni[:3]

    identificador = f"{primer_nombre}{cantidad_letras_apellido}{primeros_3_dni}"

    return identificador


if __name__ == "__main__":
    print("=" * 60)
    print("SISTEMA DE GENERACIÓN DE IDENTIFICADORES DE SOCIOS")
    print("=" * 60)
    print("\nInstrucciones:")
    print("- Ingresa el nombre completo (formato: nombre(s) apellido)")
    print("- Ingresa el DNI (debe tener 7 u 8 dígitos)")
    print("- Para finalizar, deja el nombre en blanco y presiona Enter")
    print("=" * 60)

    contador_socios = 0

    while True:
        print(f"\n--- Socio {contador_socios + 1} ---")
        nombre_completo = input("Nombre completo: ").strip()

        if nombre_completo == "":
            print("\n" + "=" * 60)
            print(f"Proceso finalizado. Total de socios registrados: {contador_socios}")
            print("=" * 60)
            break

        if len(nombre_completo.split()) < 2:
            print("Error: Debes ingresar al menos un nombre y un apellido")
            continue

        while True:
            dni = input("DNI (7 u 8 dígitos): ").strip()

            if validar_dni(dni):
                break
            else:
                print(
                    "Error: El DNI debe tener 7 u 8 dígitos numéricos. Inténtalo de nuevo."
                )

        identificador = generar_identificador(nombre_completo, dni)

        print(f"\n✓ Identificador generado: {identificador}")

        contador_socios += 1

    print("\n¡Gracias por usar el sistema!")
