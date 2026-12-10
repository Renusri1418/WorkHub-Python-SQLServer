
from util.db_connection import DBConnection


class DatabaseContext:

    @staticmethod
    def get_connection():
        return DBConnection.getConnection()

    @staticmethod
    def execute_query(query, parameters=()):
        connection = DatabaseContext.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(query, parameters)
            connection.commit()

            if cursor.description:
                return cursor.fetchall()

            return cursor.rowcount

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()

    @staticmethod
    def fetch_one(query, parameters=()):
        connection = DatabaseContext.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(query, parameters)
            result = cursor.fetchone()
            connection.commit()
            return result
        except Exception:
            connection.rollback()
            raise
        finally:
            cursor.close()

    @staticmethod
    def fetch_all(query, parameters=()):
        connection = DatabaseContext.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(query, parameters)
            return cursor.fetchall()
        finally:
            cursor.close()
