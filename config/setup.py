import os, sqlite3


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME = "memenglish.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_tables():
    connection = get_connection()

    script_path = os.path.join(BASE_DIR, 'script.sql')

    with open(script_path, 'r') as file:
        connection.executescript(file.read())

    connection.commit()
    connection.close()


def seed_tables():
    connection = get_connection()

    seed_path = os.path.join(BASE_DIR, 'seed.sql')

    with open(seed_path, 'r', encoding="utf-8") as file:
        connection.executescript(file.read())

    connection.commit()
    connection.close()


if __name__ == "__main__":
    print("Creating tables")
    create_tables()
    print("Running seed scripts")
    seed_tables()
    print("OK!")
