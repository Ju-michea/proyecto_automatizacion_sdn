def mostrar_menu():
    print("\n--- Panel de Automatización de Red ---")
    print("1. Escanear red")
    print("2. Ver interfaces virtuales")
    print("3. Salir")

def ejecutar():
    while True:
        mostrar_menu()
        opcion = input("\nSelecciona una opción: ")

        if opcion == "1":
            print("\n[+] Iniciando escaneo de red... Buscando dispositivos activos...")
            print("Dispositivo buscado solamente el que esta usando ahora mismo")
        elif opcion == "2":
            print("\n[+] Listando interfaces virtuales: eth0, lo, wlan0...")
            print("Las unicas disponibles son: eth0, global y lo ")
        elif opcion == "3":
            print("Saliendo del script. ¡Adiós!")
            break
        else:
            print("Opción no válida, intenta de nuevo.")

if __name__ == "__main__":
    ejecutar()
