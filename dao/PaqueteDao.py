from models.Conexion import Conexion
from models.Clases import Paquete

class PaqueteDao:
    def __init__(self, p:Paquete = None) -> None:
        self.__conn = Conexion()
        self.__paquete = p
        
    def crear_paquete(self):
        sql = "INSERT INTO paqueteturistico (nombre_paquete,des_id, fecha_inicio, fecha_fin, precio_total) VALUES (%s, %s, %s, %s, %s)"
        datos = (
            self.__paquete.nombre_paquete,
            self.__paquete.des_id,
            self.__paquete.fecha_inicio,
            self.__paquete.fecha_fin,
            self.__paquete.precio_total
        )
        if self.__conn.ejecutar(sql, datos):
            print("Se creo paquete correctamente.")
        else:
            print("No se pudo crear paquete.")
            
    def editar_paquete(self, paq_id, nuevo_nombre, nuevo_destino, nueva_fecha_inicio, nueva_fecha_fin, nuevo_precio_total):
        sql = """
        UPDATE paqueteturistico
        SET nombre_paquete = %s,
            des_id = %s,
            fecha_inicio = %s,
            fecha_fin = %s,
            precio_total = %s
        WHERE paq_id = %s
        """
        datos = (
            nuevo_nombre,
            nuevo_destino,
            nueva_fecha_inicio,
            nueva_fecha_fin,
            nuevo_precio_total,
            paq_id
        )
        if self.__conn.ejecutar(sql, datos):
            print("Paquete actualizado correctamente.")
        else:
            print("No se pudo actualizar el paquete.")

    def eliminar_paquete(self, paq_id):
        sql = "DELETE FROM paqueteturistico WHERE paq_id = %s"
        if self.__conn.ejecutar(sql):
            print('Destino eliminado correctamente.')
        else:
            print('No se pudo eliminar el destino.')

    def obtener_todos(self):
        sql = """
        SELECT
            p.paq_id,
            d.nombre AS destino,
            p.nombre_paquete,
            p.fecha_inicio,
            p.fecha_fin,
            p.precio_total
        
        FROM paqueteturistico p 
        INNER JOIN destino d ON p.des_id = d.des_id
        """
        return self.__conn.listar(sql)
    
    def obtener_por_id(self, paq_id):
        sql = """
        SELECT
            p.paq_id,
            p.nombre_paquete,
            p.precio_total,
            d.nombre AS destino
        FROM paqueteturistico p
        INNER JOIN destino d ON p.des_id = d.des_id
        WHERE p.paq_id = %s
        """
        datos = (paq_id,)
        return self.__conn.listar_uno(sql, datos)
