from datetime import datetime
import json
import os

def save_data(incidents, next_id):

    data = {
        "next_id": next_id,
        "incidents": incidents
    }

    try:
        with open("data.tmp", "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
        os.replace("data.tmp", "data.json")
    except OSError as error:
        print(f"Error al guardar los datos: {error}")
        raise

def load_data():
    
    try:
        with open("data.json", "r", encoding="utf-8") as file:
            data = json.load(file)

            incidents = data['incidents']
            next_id = data['next_id']

            return incidents, next_id

    except FileNotFoundError:
        return [], 1

    except json.JSONDecodeError:
        print("El archivo de datos está dañado.")
        raise

def get_current_datetime():
    return datetime.now().isoformat(timespec="seconds")

def format_datetime(value):
    if value is None:
        return "No disponible"

    date = datetime.fromisoformat(value)
    return date.strftime("%d/%m/%Y %H:%M:%S")

def print_menu():
    print("================================")
    print("       EMERGENCY MANAGER")
    print("================================")
    menu = ["Registrar incidencia","Consultar incidencias","Asignar prioridad","Actualizar estado","Consultar estadísticas","Eliminar incidencia","Salir"]
    for index, option in enumerate(menu, start=1):
        print(f"{index}. {option}")
    print("================================")

def register_incident(incidents,next_id):
    title = input("Título: ")
    description = input("Descripción: ")
    location = input("Ubicación: ")
    datetime_now = get_current_datetime()

    incident = {
        "id":next_id,
        "title":title,
        "description":description,
        "location":location,
        "priority":"Sin asignar",
        "status":"Pendiente",
        "created_at":datetime_now,
        "updated_at":datetime_now
        }

    incidents.append(incident)
    next_id += 1
    print(f"\nIncidencia {incident['id']} registrada correctamente.\n")

    return next_id

def show_incidents(incidents):
    if not incidents:
        print("\nNo hay incidencias.\n")
        return

    for incident in incidents:
        print(f"ID: {incident['id']}")
        print(f"Título: {incident['title']}")
        print(f"Descripción: {incident['description']}")
        print(f"Ubicación: {incident['location']}")
        print(f"Prioridad: {incident['priority']}")
        print(f"Estado: {incident['status']}")
        print(f"Fecha de creación: {format_datetime(incident.get('created_at'))}")
        print(f"Última modificación: {format_datetime(incident.get('updated_at'))}")
        print("--------------------------------")
    print(f"Total de incidencias: {len(incidents)}\n")

def find_incident(incidents, incident_id):
    for incident in incidents:
        if incident['id'] == incident_id:
            return incident
    return None

def select_incident(incidents):

    if not incidents:
        print("No hay incidencias registradas.")
        return

    show_incidents(incidents)

    try:
        incident_id = int(input("Seleccione el ID: "))
    except ValueError:
        print("Debes introducir un número.")
        return 
        
    incident = find_incident(incidents, incident_id)
        
    if incident is None:
        print("La incidencia no existe.")
        return None
    
    return incident

def select_option(options, prompt):

    for index, option in enumerate(options, start=1):
        print(f"{index}. {option}")

    try:
        option = int(input(prompt))
    except ValueError:
        print("Debes introducir un número.")
        return

    if not 1 <= option <= len(options):
            print("Opción incorrecta.")
            return None

    return options[option - 1]

def assign_priority(incidents):

    incident = select_incident(incidents)

    if incident is None:
        return
                
    print(f"Incidencia seleccionada: {incident['title']}")

    print("\n======== ASIGNAR PRIORIDAD ========")
    priorities = ["Baja", "Media", "Alta", "Crítica"]
    priority = select_option(priorities, "Selecciona una prioridad: ")

    if priority is None:
        return None

    incident['priority'] = priority
    incident['updated_at'] = get_current_datetime()

    print(f"✓ Prioridad actualizada a {incident['priority']}.")

def update_status(incidents):
    
    incident = select_incident(incidents)
    
    if incident is None:
        return

    print(f"El estado de {incident['title']} es {incident['status']}")

    print("\n======== ASIGNAR ESTADO ========")
    statuses = ["Pendiente", "En curso", "Resuelta", "Cancelada"]
    new_status = select_option(statuses, "Seleccciona un estado: ")

    if new_status is None:
        return


    incident['status'] = new_status
    incident['updated_at'] = get_current_datetime()
        
    print(f"✓ Estado actualizado a {incident['status']}.")
    
def show_statistics(incidents):

    if not incidents:
        print("No hay incidencias registradas.")
        return

    status_counts = {
        "Pendiente": 0,
        "En curso": 0,
        "Resuelta": 0,
        "Cancelada": 0
    }

    priority_counts = {
        "Sin asignar": 0,
        "Baja": 0,
        "Media": 0,
        "Alta": 0,
        "Crítica": 0
    }

    for incident in incidents:
        status_counts[incident['status']] += 1
        priority_counts[incident['priority']] += 1

    print("\n======== ESTADÍSTICAS ========\n")
    print(f"Total de incidencias: {len(incidents)}\n")
    
    print("\nIncidencias por estado:")

    for status, count in status_counts.items():
        print(f"{status}: {count}")

    print("\nIncidencias por prioridad:")

    for priority, count in priority_counts.items():
        print(f"{priority}: {count}")

    percentage = status_counts["Resuelta"] / len(incidents) * 100

    print(f"Porcentaje: {percentage:.2f}%")

def delete_incident(incidents):

    incident = select_incident(incidents)

    if incident is None:
        return

    print("======== ELIMINAR INCIDENCIA ========\n")
    print(f"Incidencia seleccionada: {incident['title']}")

    confirmation = input("¿Confirmas la eliminación? (S/N): ").lower().strip()

    if confirmation == "s":
        incidents.remove(incident)
        print("✓ Incidencia eliminada correctamente.")
    elif confirmation == "n":
        print("Eliminación cancelada.")
    else:
        print("Opción incorrecta.")

    return
    
def main():

    incidents, next_id = load_data()

    while True:
        print_menu()

        try:
            option = int(input("Selecciona una opción: "))
        except ValueError:
            print("\nDebes introducir un número.")
            continue

        if option == 1:
            next_id = register_incident(incidents,next_id)
            save_data(incidents, next_id)

        elif option == 2:
            show_incidents(incidents)

        elif option == 3:
            assign_priority(incidents)
            save_data(incidents, next_id)
            
        elif option == 4:
            update_status(incidents)
            save_data(incidents, next_id)

        elif option == 5:
            show_statistics(incidents)

        elif option == 6:
            delete_incident(incidents)
            save_data(incidents, next_id)

        elif option == 7:
            break

        else:
            print("\nSelección incorrecta")


if __name__ == "__main__":
    main()
