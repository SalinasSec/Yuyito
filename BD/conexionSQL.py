from mysql.connector import connect, Error
from dotenv import load_dotenv
from os import getenv

load_dotenv()

# ------------------ MYSQL ------------------


class DAO:
    @staticmethod
    def yconectar():
        try:
            return connect(
                host=getenv("DB_HOST"),
                user=getenv("DB_USER"),
                password=getenv("DB_PASWORD"),
                database=getenv("DB_DATABASE"),
            )
        except Error as ex:
            print("Error conectar base de datos", ex)
