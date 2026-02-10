from datetime import date

class Usuario:
    def __init__(self, usu_id:int =None, username:str = None, password:str = None, email:str = None, salt:str = None, nombre_completo:str = None, rol_id:str = None) -> None:
        self.__usu_id = usu_id
        self.__username = username
        self.__password = password
        self.__email = email
        self.__salt = salt
        self.__nombre_completo = nombre_completo
        self.__rol_id = rol_id

    @property
    def usu_id(self):
        return self.__usu_id

    @property
    def username(self):
        return self.__username
    
    @property
    def password(self):
        return self.__password
    
    @property
    def email(self):
        return self.__email
    
    @property
    def salt(self):
        return self.__salt
    
    @property
    def nombre_completo(self):
        return self.__nombre_completo
    
    @property
    def rol_id(self):
        return self.__rol_id
    
    @usu_id.setter
    def usu_id(self, valor):
        self.__usu_id = valor

    @username.setter
    def username(self, valor):
        self.__username = valor

    @email.setter
    def email(self, valor):
        self.__email = valor

    @rol_id.setter
    def tipo_usuario(self, valor):
        self.__rol_id = valor

    @nombre_completo.setter
    def nombre_completo(self, valor):
        self.__nombre_completo = valor

class Destino:
    def __init__(self, des_id:int = None, nombre:str = None, descripcion:str = None, actividades:str = None, costo:float = None) -> None:
        self.__des_id = des_id
        self.__nombre = nombre
        self.__descripcion = descripcion
        self.__actividades = actividades
        self.__costo = costo

    @property
    def des_id(self):
        return self.__des_id

    @property
    def nombre(self):
        return self.__nombre
    
    @property
    def descripcion(self):
        return self.__descripcion
    
    @property
    def actividades(self):
        return self.__actividades
    
    @property
    def costo(self):
        return self.__costo
    
class Paquete:
    def __init__(self, paq_id:int = None, nombre_paquete:str = None, des_id:int = None, fecha_inicio:date = None, fecha_fin:date = None, precio_total:float = None) -> None:
        self.__paq_id = paq_id
        self.__nombre_paquete = nombre_paquete
        self.__des_id = des_id
        self.__fecha_inicio = fecha_inicio
        self.__fecha_fin = fecha_fin
        self.__precio_total = precio_total

    @property
    def paq_id(self):
        return self.__paq_id
    
    @property
    def des_id(self):
        return self.__des_id

    @property
    def nombre_paquete(self):
        return self.__nombre_paquete
    
    @property
    def fecha_inicio(self):
        return self.__fecha_inicio
    
    @property
    def fecha_fin(self):
        return self.__fecha_fin
    
    @property
    def precio_total(self):
        return self.__precio_total
    
class Reserva:
    def __init__(self, res_id:int = None, paq_id:int = None, usu_id:int = None, cantidad_pax:int = None, total_reserva:float = None) -> None:
        self.__res_id = res_id
        self.__paq_id = paq_id
        self.__usu_id = usu_id
        self.__cantidad_pax = cantidad_pax
        self.__total_reserva = total_reserva


    @property 
    def res_id(self):
        return self.__res_id
    
    @property 
    def paq_id(self):
        return self.__paq_id
    
    @property 
    def usu_id(self):
        return self.__usu_id

    @property 
    def cantidad_pax(self):
        return self.__cantidad_pax
    
    @property
    def total_reserva(self):
        return self.__total_reserva
    
class Rol:
    def __init__(self, rol_id:int = None, rol_nombre:str = None, descripcion:str = None):
        self.__rol_id = rol_id
        self.__rol_nombre = rol_nombre
        self.__descripcion = descripcion
    
    @property
    def rol_id(self):
        return self.__rol_id
    
    @property
    def rol_nombre(self):
        return self.__rol_nombre
    
    @property
    def descripcion(self):
        return self.__descripcion