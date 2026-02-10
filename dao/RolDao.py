from models.Conexion import Conexion

class RolDao:
    def __init__(self):
        self.__conn = Conexion()

    def obtener_todos(self):
        sql = "SELECT * FROM rol"
        return self.__conn.listar(sql)

    def obtener_por_nombre(self, rol_nombre):
        sql = "SELECT * FROM rol WHERE rol_nombre = %s"
        datos = (rol_nombre,)
        return self.__conn.listar_uno(sql, datos)
