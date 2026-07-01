

import pyodbc



class ConnectDB:
    """Класс для подключения к базе данных SQL Server"""
    @classmethod
    def connect_to_db(cls, connection_string, param=True):
        """ Метод для подключения к SQL Server и возвращает объект соединения."""
        try:
            conn = pyodbc.connect(connection_string)
            conn.autocommit = param
        except pyodbc.Error as ex:
            print(ex)
            return None
        else:
            return conn


class MSSQLOperator:
    """Класс для управления базами данных и таблицами в SQL Server.
    Выполняет создание/удаление БД и таблиц."""
    def __init__(self, conn_obj, database_name):
        self.conn = conn_obj
        self.cursor = self.conn.cursor()
        self.database_name = database_name

    def execute_query_conn(self, query):
        """Метод выполняет SQL-запрос через подключение (self.conn).
        Используется для CREATE/DROP DATABASE."""
        try:
            self.conn.execute(query)
        except pyodbc.Error as ex:
            print(ex)
            return False
        else:
            print(f'Запрос успешно выполнен')
            return True

    def execute_query_cursor(self, query):
        """Метод выполняет SQL-запрос через курсор (self.cursor).
        Используется для CREATE/DROP TABLE."""
        try:
            self.cursor.execute(query)
        except pyodbc.Error as ex:
            print(ex)
            return False
        else:
            print(f'Запрос успешно выполнен')
            return True

    def create_database(self, database_name):
        """Метод создаёт новую базу данных."""
        query = fr"CREATE DATABASE {database_name};"
        return self.execute_query_conn(query)

    def drop_database(self, database_name):
        """Метод удаляет базу данных с обработкой ошибок."""
        query = fr"DROP DATABASE {database_name};"
        try:
            self.conn.execute(query)  # ← ошибка может быть здесь!
            print(f'База данных {database_name} успешно удалена')
            return True
        except pyodbc.Error as ex:
            print(f'Не удалось удалить базу данных {database_name}: {ex}')
            return False

    def create_table(self, table_name, **columns):
        """Метод создаёт таблицу с указанными колонками """
        columns_with_types = ', '.join([f'{col} {dtype}' for col, dtype in columns.items()])
        query = f'CREATE TABLE {table_name} ({columns_with_types})'
        return self.execute_query_cursor(query)

    def drop_table(self, table_name):
        """Метод удаляет таблицу с обработкой ошибок"""
        query = fr"DROP TABLE {table_name};"
        try:
            self.cursor.execute(query)
            print(f'Таблица {table_name} успешно удалена')
            return True
        except pyodbc.Error as ex:
            print(f'Не удалось удалить таблицу {table_name}: {ex}')
            return False