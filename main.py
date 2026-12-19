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

def find_incident(incidents, incident_id):
    for incident in incidents:
        if incident['id'] == incident_id:
            return incident
    return None

def assign_priority(incidents):

    if not incidents:
        print("No hay incidencias registradas.")
        return

    print("======== ASIGNAR PRIORIDAD ========")
    show_incidents(incidents)
    
    try:
        incident_id = int(input("Seleccione el ID: "))
    except ValueError:
        print("Debes introducir un número.")
        return
    
    incident = find_incident(incidents, incident_id)
    
    if incident is None:
        print("La incidencia no existe")
        return
                
    print(f"Incidencia seleccionada {incident['title']}")

    priorities = ["Baja", "Media", "Alta", "Crítica"]
    for index, prioritie in enumerate(priorities, start=1):
        print(f"{index}. {prioritie}")

    try:
        priority = int(input("Selecciona una prioridad: "))
    except ValueError:
        print("Debes introducir un número.")
        return

    if not 1 <= priority <= len(priorities):
        print("Prioridad incorrecta.")
        return

    incident['priority'] = priorities[priority - 1]
    
    print(f"✓ Prioridad actualizada a {incident['priority']}.")

    


    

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
            assign_priority(incidents)
            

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

