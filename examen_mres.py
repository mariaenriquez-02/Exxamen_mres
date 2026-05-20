# Examen MRES SISTEMA DE U


import mysql.connector
# Conexión
conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456789",
    database="restaurante"
)
cursor = conexion.cursor()
print(" Bienvenido al  Restaurante :) \n")

 #Menu
while True:
    print(" Seleccione una opción: ☻")
    print("1.  Agregar un platillo ☻")
    print("2.  Eliminar un platillo ☻")
    print("3.  Mostrar catálogo de platillos  ☻ ")
    print("4.  Salir :( ")

    opcion = input("Ingrese el número de la opción: ")

    # Opcion 1: Agregar
    if opcion == "1":
        platilloo = input("Ingrese el nombre del platillo nuevo: ").strip()
        if platilloo:
            sql = "INSERT INTO platillo (nombre) VALUES (%s)"
            valores = (platilloo,)
            cursor.execute(sql, valores)
            conexion.commit()

            print(f"platillo '{platilloo}' esta en el menu.\n")
        else:
            print("No puede agregar un platillo vacío.\n")

          # Opcion 2: Eliminar
    elif opcion == "2":
            medicinaa = input("Ingrese el nombre del platillo a eliminar: ").strip()

            sql = "DELETE FROM platilloWHERE nombre = %s"
            valores = (platilloo,)

            cursor.execute(sql, valores)
            conexion.commit()

            if cursor.rowcount > 0:
                print(f" platillo '{platilloo}' eliminado del menu.\n")
            else:
              print(f" El platillo '{platilloo}' no esta en el menu.\n")
    elif opcion == "3":

        cursor.execute("SELECT id, nombre FROM platillo")

        platillo = cursor.fetchall()

        if len(platillo) == 0:
            print(" El menu esta vacio.\n")
        else:
            print("\n Menu de restaurante:")

            for platilloo in platillo:

                print(f"{platilloo[0]}. {platilloo[1]}")
            print()

    elif opcion == "4":
        print(" Haz visitado el Menu del restaurante ☻")
        break

    else:
        print(" Opcion no disponible ingrese del 1 al 4  ☻ \n")
cursor.close()
conexion.close()

