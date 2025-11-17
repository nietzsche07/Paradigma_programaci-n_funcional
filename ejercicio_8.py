def es_email_valido(email):

    return "@" in email


if __name__ == "__main__":
    print("=" * 50)
    print("VALIDADOR DE DIRECCIÓN EMAIL")
    print("=" * 50)

    email = input("\nIngresa tu dirección de email: ").strip()

    if es_email_valido(email):
        print(f"\n✓ La dirección '{email}' es VÁLIDA")
    else:
        print(f"\n✗ La dirección '{email}' es INVÁLIDA")
        print("  (Debe contener el símbolo '@')")

    print("\n" + "=" * 50)
    print("(Presiona Enter sin texto para salir)")

    while True:
        email = input("\nIngresa un email para validar: ").strip()

        if email == "":
            print("\n¡Hasta luego!")
            break

        if es_email_valido(email):
            print(f"'{email}' es VÁLIDO")
        else:
            print(f"'{email}' es INVÁLIDO (falta el símbolo '@')")
