from dao.UsuarioDao import UsuarioDao
from dao.DestinoDao import DestinoDao
from dao.ReservaDao import ReservaDao
from dao.PaqueteDao import PaqueteDao
from dao.RolDao import RolDao
from models.Clases import Usuario, Destino, Paquete, Reserva, Rol
import os
import re

# CUENTA ADMIN   : Usuario: Admin | Contraseña: 1234 |
# CUENTA CLIENTE : Usuario: Juan  | Contraseña: 123  |   o   Registrarse

# Iniciar sesión o Crear Cuenta

def main_menu():
    while True:
        os.system('cls')
        print("="*23)
        print("=== VIAJES AVENTURA ===")
        print("="*23,"\n")

        print("1. Iniciar sesion")
        print("2. Registrarse (Cliente)")
        print("3. Salir")
        
        opcion = input("\nIngrese su opcion: ")
        os.system('cls')

        if opcion == "1":
            login_menu()
            
        elif opcion == "2":
            registrarse_cliente()
        elif opcion == "3":
            print("Saliendo...")
            ENTER()
            break

def login_menu():

    print("="*21)
    print("=== INICIO SESIÓN ===")
    print("="*21, "\n")

    username = input("Ingrese usuario: ").strip()
    password = input("\nIngrese contraseña: ").strip()

    if not username or not password:
        print("\nERROR: No puede dejar campos vacíos.")
        ENTER()
        return

    u = Usuario(username=username, password=password)
    dao = UsuarioDao(u)
    usuario = dao.iniciar_sesion()

    if usuario is None:
        print("\n**** Usuario o contraseña incorrectos ****")
        ENTER()
        return

    u.usu_id = usuario["usu_id"]
    u.username = usuario["username"]
    u.email = usuario["email"]
    u.nombre_completo = usuario["nombre_completo"]
    u.rol_nombre = usuario["rol_nombre"]

    print(f"\nSesión iniciada correctamente como {u.rol_nombre.upper()}")
    ENTER()

    if u.rol_nombre == "admin":
        menu_administrador(u)
    elif u.rol_nombre == "cliente":
        menu_cliente(u)
    else:
        print("Rol desconocido.")
        ENTER()

def crear_cuenta():

    print("="*20)
    print("=== CREAR CUENTA ===")
    print("="*20, "\n")

    username = input("Ingrese usuario: ").strip()
    password = input("\nIngrese contraseña: ").strip()
    email = input("\nIngrese correo: ").strip().lower()

    if not username or not password or not email:
        print("\nERROR: No puede dejar campos vacíos.")
        ENTER()
        return

    if not re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email):
        print("\nERROR: Formato de correo inválido. Debe ser algo como nombre@ejemplo.com")
        ENTER()
        return

    nombre_completo = input("Ingrese nombre completo: ").strip()

    if not nombre_completo:
        print("\nERROR: El nombre completo no puede estar vacío.")
        ENTER()
        return

    rol_nombre = input("\nIngrese el rol (admin / cliente): ").strip().lower()

    if rol_nombre not in ["admin", "cliente"]:
        print("\nERROR: Rol inválido. Debe ser 'admin' o 'cliente'.")
        ENTER()
        return

    rDao = RolDao()
    rol = rDao.obtener_por_nombre(rol_nombre)

    if rol is None:
        print("\nERROR: El rol no existe en la base de datos.")
        ENTER()
        return

    rol_id = rol["rol_id"]

    u = Usuario(
        username=username,
        password=password,
        email=email,
        nombre_completo=nombre_completo,
        rol_id=rol_id
    )

    uDao = UsuarioDao(u)
    uDao.crear_usuario()

    print(f"\nUsuario '{nombre_completo}' creado correctamente con rol '{rol_nombre}'.")
    ENTER()

def registrarse_cliente():
    os.system('cls')
    print("="*25)
    print("=== REGISTRO CLIENTE ===")
    print("="*25, "\n")

    try:
        username = input("Ingrese usuario: ").strip()
        password = input("Ingrese contraseña: ").strip()
        email = input("Ingrese correo: ").strip().lower()
        nombre_completo = input("Ingrese nombre completo: ").strip()

        if not username or not password or not email or not nombre_completo:
            print("No puede dejar campos vacíos.")
            ENTER()
            return

        if not re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email):
            print("Formato de correo inválido.")
            ENTER()
            return

        rDao = RolDao()
        rol = rDao.obtener_por_nombre("cliente")

        if rol is None:
            print("Error: rol cliente no existe en la base de datos.")
            ENTER()
            return

        rol_id = rol['rol_id']

        u = Usuario(
            username=username,
            password=password,
            email=email,
            nombre_completo=nombre_completo,
            rol_id=rol_id
        )

        uDao = UsuarioDao(u)
        uDao.crear_usuario()

        print("\nCliente registrado correctamente.")
        ENTER()

    except Exception as e:
        print(f"Error al registrar cliente: {e}")
        ENTER()

# MENÚ DE USUARIO

def menu_administrador(usuario: Usuario):
    while True:
        os.system('cls')

        print("="*29)
        print(f'=== MENÚ DE ADMINISTRADOR ===')
        print("="*29,"\n")

        print(f"== Bienvenido {usuario.nombre_completo} ==\n")

        print("1. Crear usuario")
        print("2. Gestionar Destino")
        print("3. Gestionar Paquete Turistico")
        print("4. Ver todas las reservas\n")
        print("5. Ver mis datos")
        print("6. Ver usuarios clientes")
        print("7. Ver usuarios administradores")

        print("8. Cerrar sesión\n")

        opcion = input('Seleccione una opción: ')
        os.system('cls')

        if opcion == '1':
            crear_cuenta()
            pass
        elif opcion == '2':
            gestionar_destino()
            pass
        elif opcion == '3':
            gestionar_paquete()
        elif opcion == '4':
            ver_todas_las_reservas()
        elif opcion == '5':
            ver_misdatos(usuario)
        elif opcion == '6':
            ver_usuarios_clientes()
        elif opcion == '7':
            ver_usuarios_admin()
        elif opcion == '8':
            print('Sesión cerrada.')
            ENTER()
            break
        else:
            print("Opción inválida.")
            ENTER()

def menu_cliente(usuario: Usuario):
    while True:
        os.system('cls')

        print('='*23)
        print('=== MENÚ DE CLIENTE ===')
        print('='*23,"\n")

        print(f"== Bienvenido {usuario.nombre_completo} ==\n")

        print("1. Ver paquetes")
        print("2. realizar  reserva")
        print("3. Consultar reserva")
        print("4. Cancelar  reserva\n")
        print("5. Ver mis datos\n")
        print("6. Cerrar sesión")

        opcion = input('\nSeleccione una opción: ')
        os.system('cls')

        if opcion == '1':
            listar_paquete()
            ENTER()
        elif opcion == '2':
            realizar_reserva(usuario)
        elif opcion == '3':
            consultar_reserva(usuario)
            ENTER()
        elif opcion == '4':
            cancelar_reserva(usuario)
        elif opcion == '5':
            ver_misdatos(usuario)
        elif opcion == '6':
            print('Sesión cerrada.')
            ENTER()
            break
        else:
            print("Opción inválida.")
            ENTER()

# MENÚ DE ADMIN

def gestionar_destino():
    while True:
        os.system('cls')

        print('='*23)
        print('=== GESTIÓN DESTINO ===')
        print('='*23,"\n")

        print("1. Agregar Destino")
        print("2. Modificar Destino")
        print("3. Listar Destinos")
        print("4. Eliminar Destinos")
        print("5. Salir")

        opcion = input('\nSeleccione una opción: ')
        os.system('cls')

        if opcion == '1':
            pass
            agregar_destino()
        elif opcion == '2':
            pass
            modificar_destino()
        elif opcion == '3':
            pass
            listar_destino()
            ENTER()
        elif opcion == '4':
            pass
            eliminar_destino()
            ENTER()
        elif opcion == '5':
            break
        else:
            print("Opción inválida.")
            ENTER()

def gestionar_paquete():
    while True:
        os.system('cls')

        print('='*33)
        print('=== GESTIÓN PAQUETE TURíSTICO ===')
        print('='*33,"\n")

        print("1. Agregar Paquete")
        print("2. Modificar Paquete")
        print("3. Listar Paquetes")
        print("4. Eliminar Paquete")
        print("5. Salir")

        opcion = input('\nSeleccione una opción: ')
        os.system('cls')

        if opcion == '1':
            pass
            agregar_paquete()
        elif opcion == '2':
            pass
            modificar_paquete()
        elif opcion == '3':
            pass
            listar_paquete()
            ENTER()
        elif opcion == '4':
            pass
            eliminar_paquete()
        elif opcion == '5':
            break
        else:
            print("Opción inválida.")
            ENTER()

# GESTIÓN DE DESTINO

def agregar_destino():

    print('='*23)
    print("=== AGREGAR DESTINO ===")
    print('='*23,"\n")

    nombre = input("Nombre del destino: ")
    descripcion = input("Descripción: ")
    actividades = input("actividad: ")
    costo = input("Costo: ")
    
    d = Destino(nombre=nombre, descripcion=descripcion, actividades=actividades, costo=costo)
    dDao = DestinoDao(d)
    dDao.crear_destino()
    ENTER()

def modificar_destino():
    listar_destino()

    print('='*25)
    print('=== MODIFICAR DESTINO ===')
    print('='*25,"\n")
    try:
        des_id = int(input('\nIngrese el ID del destino a editar: '))
        nuevo_nombre = input('Ingrese el nuevo nombre del destino: ').strip().title()
        nuevo_descripcion = input('Ingrese nuevo descripcion del destino: ').strip().title()
        nuevo_actividad = input('Ingrese el nueva actividad: ').strip().title()
        nuevo_costo = input('Ingrese el nuevo costo: ').strip().title()

        d = Destino(des_id=des_id, nombre=nuevo_nombre, descripcion=nuevo_descripcion, actividades=nuevo_actividad, costo=nuevo_costo)
        dDao = DestinoDao(d)
        dDao.editar_destino(des_id, nuevo_nombre, nuevo_descripcion, nuevo_actividad, nuevo_costo)
    except ValueError:
        print("Error: el ID del destino debe ser un número entero.")
    except Exception as e:
        print(f"Error al editar el destino: {e}")
    ENTER()

def listar_destino():

    print('='*16)
    print('=== DESTINOS ===')
    print('='*16,"\n")

    dDao = DestinoDao(None)
    datos_destino = dDao.obtener_todos()
    print('-'*120)
    if datos_destino:
        for d in datos_destino:

            print(f"ID Destino  : {d['des_id']}")
            print(f"Nombre      : {d['nombre']}")
            print(f"Descripción : {d['descripcion']}")
            print(f"Actividades : {d['actividades']}")
            print(f"Costo       : {d['costo']}")

            print('-'*120)
    else:
        print('No hay destino registrados.')

def eliminar_destino():
    listar_destino()

    print("")
    print("="*24)
    print("=== ELIMINAR DESTINO ===")
    print("="*24)
    try:
        des_id = int(input('\nIngrese el ID del destino para eliminar: '))
        dDao = DestinoDao(None)
        dDao.eliminar_destino(des_id)
    except ValueError:
        print("Error: el ID del destino debe ser un número entero.")
    except Exception as e:
        print(f'Error al eliminar el departamento: {e}')
    ENTER()

# GESTIÓN DE PAQUETE

def agregar_paquete():
    print("=== AGREGAR PAQUETE ===")
    nombre_paquete = input("Nombre del paquete: ")

    try:
        listar_destino()
        des_id = int(input("\nIngrese ID del destino: "))
    except ValueError:
        print("ID inválido.")
        ENTER()
        return

    fecha_inicio = input("fecha_inicio (YYYY-MM-DD): ")

    fecha_fin = input("fecha_fin (YYYY-MM-DD): ")
    precio_del_paquete = int(input("precio: "))

    dDao = DestinoDao(None)
    destino = dDao.obtener_por_id(des_id)

    if destino is None:
        print("destino no encontrado.")
        ENTER()
        return

    precio_unitario = destino['costo']
    precio_total = precio_unitario + precio_del_paquete   
    
    p = Paquete(nombre_paquete=nombre_paquete, des_id=des_id, fecha_inicio=fecha_inicio, fecha_fin=fecha_fin, precio_total=precio_total)
    pDao = PaqueteDao(p)
    pDao.crear_paquete()
    ENTER()

def modificar_paquete():
    print('=== MODIFICAR PAQUETE ===')
    listar_paquete()
    try:
        paq_id = int(input('\nIngrese el ID del paquete a editar: '))
        nuevo_nombre = input('Ingrese el nuevo nombre del paquete: ').strip().title()
        try:
            listar_destino()
            nuevo_destino = int(input("\nIngrese ID del destino: "))
        except ValueError:
            print("ID inválido.")
            ENTER()
            return
        nueva_fecha_inicio = input('Ingrese nueva fecha de inicio del paquete (YYYY-MM-DD): ').strip().title()
        nueva_fecha_fin = input('Ingrese el nueva fecha de fin del paquete (YYYY-MM-DD): ').strip().title()
        nuevo_precio = int(input('Ingrese el nuevo precio: '))

        dDao = DestinoDao(None)
        destino = dDao.obtener_por_id(nuevo_destino)

        if destino is None:
            print("destino no encontrado.")
            ENTER()
            return

        precio_unitario = destino['costo']
        nuevo_precio_total = precio_unitario + nuevo_precio 


        p = Paquete(paq_id=paq_id, nombre_paquete=nuevo_nombre, des_id=nuevo_destino, fecha_inicio=nueva_fecha_inicio, fecha_fin=nueva_fecha_fin, precio_total=nuevo_precio_total)
        pDao = PaqueteDao(p)
        pDao.editar_paquete(paq_id, nuevo_nombre, nuevo_destino, nueva_fecha_inicio, nueva_fecha_fin, nuevo_precio_total)
    except ValueError:
        print("Error: el ID del destino debe ser un número entero.")
    except Exception as e:
        print(f"Error al editar el destino: {e}")
    ENTER()

def listar_paquete():
    print("="*33)
    print('====== PAQUETES TURÍSTICOS ======')
    print("="*33,"\n")
    pDao = PaqueteDao(None)
    datos = pDao.obtener_todos()
    print('-'*120)
    if datos:
        for p in datos:        

            print(f"ID Paquete   : {p['paq_id']}")
            print(f"Nombre       : {p['nombre_paquete']}")
            print(f"Destino      : {p['destino']}")
            print(f"Fecha inicio : {p['fecha_inicio']}")
            print(f"Fecha fin    : {p['fecha_inicio']}")
            print(f"precio       : {p['precio_total']}")

            print('-'*120)

    else:
        print('No hay paquetes registrados.')

def eliminar_paquete():
    listar_paquete()

    print("")
    print("="*24)
    print("=== ELIMINAR PAQUETE ===")
    print("="*24)
    try:
        paq_id = int(input('\nIngrese el ID del paquete para eliminar: '))
        pDao = PaqueteDao(None)
        pDao.eliminar_paquete(paq_id)
    except ValueError:
        print("Error: el ID del destino debe ser un número entero.")
    except Exception as e:
        print(f'Error al eliminar el departamento: {e}')
    ENTER()

# GESTIÓN DE RESERVA

def realizar_reserva(usuario):
    listar_paquete()

    print("")
    print("="*16)
    print("=== RESERVAR ===")
    print("="*16,"\n")
    try:
        paq_id = int(input('Ingrese el ID del paquete para reservar: '))
        cantidad_pax = int(input("Ingrese la cantidad de pasajeros: "))
    except ValueError:
        print("Error: el ID del destino debe ser un número entero.")
        ENTER()

    pDao = PaqueteDao(None)
    paquete = pDao.obtener_por_id(paq_id)

    if paquete is None:
        print("Paquete no encontrado.")
        ENTER()
        return

    # Cálculo

    precio_unitario = paquete['precio_total']

    cargo_gestion = 10000

    subtotal = (precio_unitario * cantidad_pax) + cargo_gestion
    ganancia = subtotal * 0.15
    total_reserva = subtotal + ganancia

    r = Reserva(usu_id=usuario.usu_id,paq_id=paq_id, cantidad_pax=cantidad_pax, total_reserva=total_reserva)

    rdao = ReservaDao(r)
    rdao.crear_reserva()

    print(f"\nReserva creada correctamente.")
    print(f"Total a pagar: ${total_reserva}")


    ENTER()

def cancelar_reserva(usuario):
    consultar_reserva(usuario)

    print("")
    print("="*24)
    print("=== CANCELAR RESERVA ===")
    print("="*24,"\n")

    try:
        res_id = int(input('Ingrese el ID de la reserva que usted desea eliminar: '))
        rdao = ReservaDao(None)
        rdao.eliminar_reserva(res_id)
    except ValueError:
        print("Error: el ID de la reserva debe ser un número entero.")
    ENTER()

def ver_todas_las_reservas():
    print("="*26)
    print("=== TODAS LAS RESERVAS ===")
    print("="*26,"\n")

    rDao = ReservaDao(None)
    reservas = rDao.obtener_todas()

    if not reservas:
        print("No hay reservas registradas.")
        ENTER()
        return

    print('-'*120)
    for r in reservas:
        print(f"Reserva ID   : {r['res_id']}")
        print(f"Cliente      : {r['nombre_completo'].upper()}")
        print(f"Paquete      : {r['nombre_paquete']}")
        print(f"Destino      : {r['destino']}")
        print(f"Fecha        : {r['fecha_reserva']}")
        print(f"Pasajeros    : {r['cantidad_pax']}\n")
        print(f"Total pagado : ${r['total_reserva']}")
        print('-'*120)

    ENTER()

# MENÚ DEL CLIENTE

def consultar_reserva(usuario):

    print("="*20)
    print("=== MIS RESERVAS ===")
    print("="*20,"\n")

    rDao = ReservaDao(None)
    reservas = rDao.obtener_por_usuario(usuario.usu_id)

    if not reservas:
        print("No tienes reservas registradas.")
        ENTER()
        return

    print("-" * 120)
    for r in reservas:
        print(f"Reserva ID      : {r['res_id']}")
        print(f"Cliente         : {r['nombre_completo'].upper()}")
        print(f"Paquete         : {r['nombre_paquete']}")
        print(f"Destino         : {r['destino']}")
        print(f"Fecha reservada : {r['fecha_reserva']}")
        print(f"Cantidad pax    : {r['cantidad_pax']}")
        print(f"Precio paquete  : ${r['precio_total']}")
        print(f"\nPrecio total    : ${r['total_reserva']}")
        print("-" * 120)

def ver_misdatos(usuario):
    os.system('cls')
    print("="*17)
    print("=== MIS DATOS ===")
    print("="*17, "\n")

    uDao = UsuarioDao(None)
    datos = uDao.obtener_datos_usuario(usuario.usu_id)

    if datos is None:
        print("No se pudieron obtener los datos del usuario.")
        ENTER()
        return

    print('-'*100)
    print(f"ID Usuario : {datos['usu_id']}")
    print(f"Nombre     : {datos['nombre_completo'].upper()}")
    print(f"Username   : {datos['username']}")
    print(f"Email      : {datos['email']}")
    print(f"Rol        : {datos['rol_nombre'].upper()}")
    print('-'*100)

    ENTER()

# VER USUARIO 

def ver_usuarios_admin():
    os.system('cls')
    print("="*32)
    print("=== USUARIOS ADMINISTRADORES ===")
    print("="*32, "\n")

    uDao = UsuarioDao(None)
    usuarios = uDao.obtener_por_rol("admin")

    if not usuarios:
        print("No hay usuarios administradores registrados.")
        ENTER()
        return

    print("-"*120)
    for u in usuarios:
        print(f"ID Usuario : {u['usu_id']}")
        print(f"Nombre     : {u['nombre_completo'].upper()}")
        print(f"Username   : {u['username']}")
        print(f"Email      : {u['email']}")
        print(f"Rol        : {u['rol_nombre'].upper()}")
        print("-"*120)

    ENTER()

def ver_usuarios_clientes():
    os.system('cls')
    print("="*25)
    print("=== USUARIOS CLIENTES ===")
    print("="*25, "\n")

    uDao = UsuarioDao(None)
    usuarios = uDao.obtener_por_rol("cliente")

    if not usuarios:
        print("No hay usuarios clientes registrados.")
        ENTER()
        return

    print("-"*120)
    for u in usuarios:
        print(f"ID Usuario : {u['usu_id']}")
        print(f"Nombre     : {u['nombre_completo'].upper()}")
        print(f"Username   : {u['username']}")
        print(f"Email      : {u['email']}")
        print(f"Rol        : {u['rol_nombre'].upper()}")
        print("-"*120)

    ENTER()

def ENTER():
    input("\nPresione ENTER para continuar...")
    
main_menu()