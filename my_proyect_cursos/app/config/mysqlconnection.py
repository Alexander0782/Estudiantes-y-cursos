#config/mysql es la configuración de la conexión a la base de datos MySQL
import pymysql.cursors # Importa el módulo pymysql para conectarse a MySQL

class MySQLConnection:
    def __init__(self, db):
        try:
            conection = pymysql.connect(
                host='localhost',
                port=3306,                                      # Puerto por defecto de MySQL
                user='root',
                password='contraseña',                          # aca va la contraseña q esta en el __init__.py
                db=db,
                charset='utf8mb4',
                cursorclass=pymysql.cursors.DictCursor,
                autocommit=True
                )
            self.connection = conection
        except pymysql.Error as e:
            print(f"Error al conectar a la base de datos: {e}")
            self.connection = None # Si hay un error, se imprime el mensaje de error y la conexión se establece como None
    def query(self, query, data=None):
        if not self.connection:
            print("No hay conexión a la base de datos.")
            return False # Si no hay conexión, se imprime un mensaje y se retorna False
        with self.connection.cursor() as cursor:
            try:
                if data:
                    print("running query:", cursor.mogrify(query, data))
                cursor.execute(query, data)
                if query.lower().find("insert") >= 0:
                    self.connection.commit()
                    return cursor.lastrowid
                elif query.lower().find("select") >= 0:
                    result = cursor.fetchall()
                    return result
                else:
                    self.connection.commit()
                    return True
            except Exception as e:
                print(f"Hubo un error con la consulta: {e}")
                return False
            finally:
                pass # Cierra la conexión al final de la consulta
    def connectToMySQL(db):
        return MySQLConnection(db)