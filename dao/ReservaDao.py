from models.Conexion import Conexion
from models.Clases import Reserva

class ReservaDao:
    def __init__(self, r:Reserva = None) -> None:
        self.__conn = Conexion()
        self.__reserva = r
        
    def crear_reserva(self):
        sql = "INSERT INTO reserva (usu_id, paq_id, cantidad_pax, total_reserva) VALUES (%s, %s, %s, %s)"
        datos = (

            self.__reserva.usu_id,
            self.__reserva.paq_id,
            self.__reserva.cantidad_pax,
            self.__reserva.total_reserva
        )
        if self.__conn.ejecutar(sql, datos):
            print("Se creo paquete correctamente.")
        else:
            print("No se pudo crear paquete.")

    def obtener_por_usuario(self, usu_id):
        sql = """
        SELECT
            r.res_id,
            u.nombre_completo,
            p.nombre_paquete,
            d.nombre AS destino,
            r.fecha_reserva,
            r.cantidad_pax,
            p.precio_total,
            r.total_reserva
        FROM reserva r
        INNER JOIN usuario u ON r.usu_id = u.usu_id
        INNER JOIN paqueteturistico p ON r.paq_id = p.paq_id
        INNER JOIN destino d ON p.des_id = d.des_id
        WHERE r.usu_id = %s
        """
        datos = (usu_id,)
        return self.__conn.listar(sql, datos)
    
    def eliminar_reserva(self, res_id):
        sql = f"DELETE FROM reserva WHERE res_id = {res_id}"
        if self.__conn.ejecutar(sql):
            print('Reserva se ha cancelado correctamente.')
        else:
            print('No se pudo eliminar la reserva.')

    def obtener_todas(self):
        sql = """
        SELECT
            r.res_id,
            u.nombre_completo,
            p.nombre_paquete,
            d.nombre AS destino,
            r.fecha_reserva,
            r.cantidad_pax,
            r.total_reserva
        FROM reserva r
        INNER JOIN usuario u ON r.usu_id = u.usu_id
        INNER JOIN paqueteturistico p ON r.paq_id = p.paq_id
        INNER JOIN destino d ON p.des_id = d.des_id
        ORDER BY r.fecha_reserva DESC
        """
        return self.__conn.listar(sql)