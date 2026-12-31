from sqlalchemy import text

from app.db.database import engine


def check_database_connection():
    with engine.connect() as connection:
        query = text(
            """
            SELECT
                current_database(),
                current_user,
                inet_server_port()
            """
        )

        result = connection.execute(query).one()

        print("Database connected successfully!")
        print("Database:", result[0])
        print("User:", result[1])
        print("Port:", result[2])


if __name__ == "__main__":
    check_database_connection()