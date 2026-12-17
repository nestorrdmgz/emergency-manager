def print_menu():
    print("================================")
    print("       EMERGENCY MANAGER")
    print("================================")
    menu = ["Registrar incidencia","Consultar incidencias","Asignar prioridad","Actualizar estado","Consultar estadísticas","Eliminar incidencia","Salir"]
    for index, option in enumerate(menu, start=1):
        print(f"{index}. {option}")
    print("================================")

def register_incident(incidents):
    title = input("Título: ")
    description = input("Descripción: ")
    location = input("Ubicación: ")

    incident = {
        "id":len(incidents) + 1,
        "title":title,
        "description":description,
        "location":location,
        "priority":"Sin asignar",
        "status":"Pendiente"
        }

    incidents.append(incident)
    print(f"\nIncidencia {incident['id']} registrada correctamente.\n")

def show_incidents(incidents):
    if not incidents:
        print("\nNo hay incidencias")
        return

    for incident in incidents:
        print(f"ID: {incident['id']}")
        print(f"Título: {incident['title']}")
        print(f"Descripción: {incident['description']}")
        print(f"Ubicación: {incident['location']}")
        print(f"Prioridad: {incident['priority']}")
        print(f"ID: {incident['status']}")
        print("--------------------------------")
        print(f"Total de incidencias: {len(incidents)}")

def main():

    incidents = []

    while True:
        print_menu()

        try:
            option = int(input("Selecciona una opción: "))
        except ValueError:
            print("\nDebes introducir un número.")
            continue

        if option == 1:
            register_incident(incidents)
        elif option == 2:
            show_incidents(incidents)
        elif option == 3:
            pass
        elif option == 4:
            pass
        elif option == 5:
            pass
        elif option == 6:
            pass
        elif option == 7:
            break
        else:
            print("\nSelección incorrecta")



if __name__ == "__main__":
    main()

