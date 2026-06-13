from database import Database
from models import Solicitud

def mostrar_menu():
    print("\n" + "═"*60)
    print("   SISTEMA DE SOLICITUDES DE CRÉDITOS")
    print("═"*60)
    print("1. Nueva solicitud")
    print("2. Ver todas las solicitudes")
    print("3. Generar reporte de aprobados")
    print("4. Salir")
    print("═"*60)

def main():
    db = Database("sistema_creditos.db")
    solicitud = Solicitud(db)

    while True:
        mostrar_menu()
        opcion = input("\nSelecciona una opción (1-4): ").strip()

        if opcion == "1":
            print("\n--- Nueva Solicitud de Crédito ---")
            try:
                nombre = input("Nombre completo del solicitante: ").strip()
                if not nombre:
                    print("❌ El nombre es obligatorio.")
                    continue
                    
                ingreso = float(input("Ingreso mensual (GTQ): "))
                deuda = float(input("Deuda mensual (GTQ): "))
                monto = float(input("Monto solicitado (GTQ): ") or 0)
                comentarios = input("Comentarios (opcional): ").strip()
                
                solicitud.nueva_solicitud(nombre, ingreso, deuda, monto, comentarios)
                
            except ValueError:
                print("❌ Error: Ingresa números válidos en los campos numéricos.")

        elif opcion == "2":
            registros = solicitud.ver_todas()
            if not registros:
                print("Aún no hay solicitudes registradas.")
            else:
                print(f"\nTotal de solicitudes: {len(registros)}\n")
                for r in registros:
                    print(dict(r))

        elif opcion == "3":
            solicitud.generar_reporte_aprobados()

        elif opcion == "4":
            db.close()
            print("¡Gracias por usar el Sistema de Créditos! 👋")
            break

        else:
            print("Opción no válida. Intenta de nuevo.")

if __name__ == "__main__":
    main()