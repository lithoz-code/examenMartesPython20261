import random

# ===============================
# LISTA PARA USUARIOS DE LOGIN
# ===============================

usuarios_login = []

# ===============================
# LISTA DE USUARIOS DEL SERVICIO
# ===============================

usuarios_servicio = []


# ===============================
# REGISTRAR USUARIO
# ===============================

def registrar_usuario():

    correo = input("Ingrese su correo: ")
    password = input("Ingrese su contraseña: ")

    usuario = {
        "correo": correo,
        "password": password
    }

    usuarios_login.append(usuario)

    print("Usuario registrado correctamente")


# ===============================
# LOGIN CON 3 INTENTOS
# ===============================

def login():

    intentos = 3

    while intentos > 0:

        correo = input("Correo: ")
        password = input("Contraseña: ")

        for usuario in usuarios_login:

            if usuario["correo"] == correo and usuario["password"] == password:
                print("Login exitoso")
                return True

        intentos -= 1
        print("Credenciales incorrectas. Intentos restantes:", intentos)

    print("Cuenta bloqueada temporalmente")
    return False


# ===============================
# CREAR USUARIOS DEL SERVICIO
# ===============================

def crear_usuarios_servicio():

    for i in range(1, 11):

        consumos = []

        for j in range(30):

            consumo = random.randint(100, 400)
            consumos.append(consumo)

        usuario = {
            "id": i,
            "nombre": "Usuario" + str(i),
            "documento": 1000 + i,
            "estrato": random.randint(1, 6),
            "consumoEnergetico": consumos,
            "estado": "ACTIVO"
        }

        usuarios_servicio.append(usuario)


# ===============================
# MOSTRAR USUARIOS
# ===============================

def mostrar_usuarios():

    for usuario in usuarios_servicio:

        total = sum(usuario["consumoEnergetico"])

        print("\nID:", usuario["id"])
        print("Nombre:", usuario["nombre"])
        print("Documento:", usuario["documento"])
        print("Estrato:", usuario["estrato"])
        print("Consumo total:", total)
        print("Estado:", usuario["estado"])


# ===============================
# ORGANIZAR CONSUMO
# ===============================

def organizar_consumo():

    for usuario in usuarios_servicio:

        total = sum(usuario["consumoEnergetico"])
        usuario["consumo_total"] = total

    usuarios_servicio.sort(key=lambda x: x["consumo_total"])

    print("Usuarios ordenados por consumo de menor a mayor")


# ===============================
# GESTIONAR LISTA
# ===============================

def gestionar_lista():

    print("\nGESTION DE USUARIOS")

    print("1 Insertar usuario")
    print("2 Eliminar ultimo usuario")
    print("3 Eliminar por nombre")

    opcion = input("Seleccione opcion: ")

    if opcion == "1":

        nuevo = {
            "id": 99,
            "nombre": "NuevoUsuario",
            "documento": 9999,
            "estrato": 3,
            "consumoEnergetico": [],
            "estado": "ACTIVO"
        }

        usuarios_servicio.insert(0, nuevo)

        print("Usuario insertado")

    elif opcion == "2":

        if len(usuarios_servicio) > 0:

            eliminado = usuarios_servicio.pop()

            print("Usuario eliminado:", eliminado["nombre"])

    elif opcion == "3":

        nombre = input("Nombre del usuario a eliminar: ")

        for usuario in usuarios_servicio:

            if usuario["nombre"] == nombre:

                usuarios_servicio.remove(usuario)

                print("Usuario eliminado")
                break





# ===============================
# MENU PRINCIPAL
# ===============================

def menu():

    while True:

        print("\nMENU PRINCIPAL")
        print("1 Mostrar usuarios")
        print("2 Organizar consumo")
        print("3 Gestionar lista")
       
        print("4 Salir")

        opcion = input("Seleccione: ")

        if opcion == "1":

            mostrar_usuarios()

        elif opcion == "2":

            organizar_consumo()

        elif opcion == "3":

            gestionar_lista()

        elif opcion == "4":

            print("Saliendo del sistema")
            break

            
        else:

            print("Opción inválida")


# ===============================
# PROGRAMA PRINCIPAL
# ===============================

registrar_usuario()

if login():

    crear_usuarios_servicio()

    menu()

# ===============================
# PROMPT
#Necesito que me ayudes a generar el codigo en python para los siguientes modulos utilizando funciones ,
#flujo de control y funciones def, además de esto necesito que utilicemos los metodos 
#insert, append, insert, remove, pop y sort solo si son necesarios.
#necesito que el programa tenga un menu principal con las siguientes opciones:
#1. Mostrar usuarios 
#2. Organizar consumo
#3. Gestionar lista






# ===============================
