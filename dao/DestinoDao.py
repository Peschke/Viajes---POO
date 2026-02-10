from models.Conexion import Conexion
from models.Clases import Destino

class DestinoDao:
    def __init__(self, d:Destino = None) -> None:
        self.__conn = Conexion()
        self.__destino = d
        

    def crear_destino(self):
        sql = "INSERT INTO destino(nombre, descripcion, actividades, costo) VALUES (%s, %s, %s, %s)"
        datos = (
            self.__destino.nombre,
            self.__destino.descripcion,
            self.__destino.actividades,
            self.__destino.costo
        )
        if self.__conn.ejecutar(sql, datos):
            print("Se creo destino correctamente.")
        else:
            print("No se pudo crear destino.")
            
    def editar_destino(self, des_id, nuevo_nombre, nuevo_descripcion, nuevo_actividades, nuevo_costo):
        sql = """
        UPDATE destino
        SET nombre = %s,
            descripcion = %s,
            actividades = %s,
            costo = %s
        WHERE des_id = %s
        """
        datos = (
            nuevo_nombre,
            nuevo_descripcion,
            nuevo_actividades,
            nuevo_costo,
            des_id
        )

        if self.__conn.ejecutar(sql, datos):
            print('Destino actualizado correctamente.')
        else:
            print('No se pudo actualizar el destino.')

    def eliminar_destino(self, des_id):
        sql = f"DELETE FROM destino WHERE des_id = {des_id}"
        if self.__conn.ejecutar(sql):
            print('Destino eliminado correctamente.')
        else:
            print('No se pudo eliminar el destino.')

    def obtener_todos(self):
        sql = "SELECT * FROM destino"
        return self.__conn.listar(sql)

    def obtener_por_id(self, des_id):
        sql = "SELECT * FROM destino WHERE des_id = %s"
        datos = (des_id,)
        return self.__conn.listar_uno(sql, datos)


