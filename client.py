import Pyro4

def main():
    ns = Pyro4.locateNS()
    uri = ns.lookup("ServicioGemini")
    remoto = Pyro4.Proxy(uri)

    print("Cliente conectado al servicio remoto Gemini\n")

    while True:
        print("===== MENÚ PRINCIPAL =====")
        print("1. Preguntar algo a Gemini (texto)")
        print("2. Generar imagen con Gemini")
        print("3. Salir")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            pregunta = input("Escribe tu pregunta para Gemini: ").strip()
            respuesta = remoto.preguntar_gemini(pregunta)
            print("\nRespuesta de Gemini:\n", respuesta, "\n")

        elif opcion == "2":
            descripcion = input("Describe la imagen que deseas generar: ").strip()
            resultado = remoto.generar_imagen(descripcion)
            print("\nResultado:\n", resultado, "\n")

        elif opcion == "3":
            print("saliendo del cliente remoto")
            break

        else:
            print("Opción inválida.. intente otra vez\n")


if __name__ == "__main__":
    main()
