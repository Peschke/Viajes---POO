from models.Conexion import Conexion
from models.Clases import Usuario
from utils.seguridad import hash_password, verify_password

class UsuarioDao:
    def __init__(self, u:Usuario = None) -> None:
        self.__conn = Conexion()
        self.__usuario = u
        
    def crear_usuario(self):
        sql = """
        INSERT INTO usuario
        (username, password_hash, email, salt, nombre_completo, rol_id)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        password_hash, salt = hash_password(self.__usuario.password)

        datos = (
            self.__usuario.username,
            password_hash,
            self.__usuario.email,
            salt,
            self.__usuario.nombre_completo,
            self.__usuario.rol_id
        )
        if self.__conn.ejecutar(sql, datos):
            print("Se creo usuario correctamente")
        else:
            print("No se pudo crear usuario")
            
    def iniciar_sesion(self):
        sql = """
        SELECT
            u.usu_id,
            u.username,
            u.password_hash,
            u.salt,
            u.email,
            u.nombre_completo,
            r.rol_nombre
        FROM usuario u
        INNER JOIN rol r ON u.rol_id = r.rol_id
        WHERE u.username = %s
        """
        datos = (self.__usuario.username, ) # ESTO ES UNA TUPLA
        usuario = self.__conn.listar_uno(sql, datos)
        
        if usuario is None:
            print("\n**** Usuario O contraseña incorrectos ****")
            return
        
        password_hash = usuario['password_hash']
        salt = usuario['salt']
        
        if verify_password(self.__usuario.password, password_hash, salt):
            return usuario
        
        return None
        
    def obtener_datos_usuario(self, usu_id):
        sql = """
        SELECT
            u.usu_id,
            u.username,
            u.email,
            u.nombre_completo,
            r.rol_nombre
        FROM usuario u
        INNER JOIN rol r ON u.rol_id = r.rol_id
        WHERE u.usu_id = %s
        """
        datos = (usu_id,)
        return self.__conn.listar_uno(sql, datos)
    
    def obtener_todos(self):
        sql = """
        SELECT
            u.usu_id,
            u.username,
            u.email,
            u.nombre_completo,
            r.rol_nombre
        FROM usuario u
        INNER JOIN rol r ON u.rol_id = r.rol_id
        """
        return self.__conn.listar(sql)

    def obtener_por_rol(self, rol_nombre):
        sql = """
        SELECT 
            u.usu_id,
            u.username,
            u.email,
            u.nombre_completo,
            r.rol_nombre
        FROM usuario u
        INNER JOIN rol r ON u.rol_id = r.rol_id
        WHERE r.rol_nombre = %s
        """
        datos = (rol_nombre,)
        return self.__conn.listar(sql, datos)