import requests
URL = "https://api-colombia.com/api/v1/TypicalDish"


def dish_fetch(num):
    respuesta = requests.get(URL + "/" + str(num))

    if respuesta.status_code != 200:
        return None
    
    plato = respuesta.json()
    return plato


def mostrar_plato(plato):
    print("")
    print("Número:", plato["id"])
    print("Nombre:", plato["name"])
    print("Descripción:", plato.get("description"))
    print("Ingredientes:", plato.get("ingredients"))

    departamento = plato.get("department")
    if departamento:
        print("Departamento:", departamento.get("name"))
    print("")


def ver_lista():
    respuesta = requests.get(URL)
    platos = respuesta.json()

    print("")
    print("Lista de platos típicos:")
    for plato in platos:
        print(plato["id"], "-", plato["name"])
    print("")


def main():
    print("Bienvenido al menú de platos típicos de Colombia!")

    while True:
        print("1. Ver la lista de platos")
        print("2. Buscar plato por número")
        print("3. Salir")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            ver_lista()
        elif opcion == "2":
            numero = input("Escribe el número del plato: ")
            if numero.isdigit():
                plato = dish_fetch(int(numero))
                if plato is None:
                    print("No encontré ese plato.")
                else:
                    mostrar_plato(plato)
            else:
                print("Por favor escriba solo números.")
        elif opcion == "3":
            print("Hasta pronto.")
            break
        else:
            print("Esa opción no existe, intente otra vez.")


if __name__ == "__main__":
    main()
