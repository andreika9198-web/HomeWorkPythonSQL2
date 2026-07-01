import os
from dotenv import load_dotenv
from ORM import ConnectDB,MSSQLOperator

if __name__ == '__main__':
    load_dotenv()

    DRIVER = os.getenv('MS_SQL_DRIVER')
    SERVER = os.getenv('MS_SQL_SERVER')
    PAD_DATABASE = os.getenv('MS_SQL_PAD_DATABASE')
    DATABASE = os.getenv('MS_SQL_DATABASE')
    USER = os.getenv('MS_SQL_USER')
    PASSWORD = os.getenv('MS_SQL_KEY')

    connection = f"""DRIVER={DRIVER};
                            SERVER={SERVER};
                            DATABASE={PAD_DATABASE};
                            UID={USER};
                            PWD={PASSWORD};
                            Trusted_Connection=yes"""

    created_db = "UniversityDB"
    table_name = 'Students'

    columns_dict = {
        'id': 'INT PRIMARY KEY',
        'first_name': 'NVARCHAR(50) NOT NULL',
        'last_name': 'NVARCHAR(50) NOT NULL',
        'birth_date': 'DATE'
    }
    #Создаю объект для подключения к базе данных
    conn = ConnectDB()
    conn_obj = conn.connect_to_db(connection)

    #Создаю объект для работы с бд
    manager_operation = MSSQLOperator(conn_obj,created_db)

    #Создаю бд
    manager_operation.create_database(created_db)

    #Переключаемся на созданную БД
    manager_operation.execute_query_conn(f"USE {created_db};")

    #Создаю таблицу
    manager_operation.create_table(table_name, **columns_dict)

    #Удаляю таблицу
    manager_operation.drop_table(table_name)

    #Удаляю бд
    manager_operation.drop_database(created_db)