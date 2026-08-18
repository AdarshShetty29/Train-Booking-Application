from database.database import get_connection


class PassengerRepository:

    def save_passenger(self, passenger):
        connection = get_connection()

        query = """
        INSERT INTO passengers (
            name,
            age,
            gender,
            phone
        )
        VALUES (?, ?, ?, ?)
        """

        cursor = connection.execute(
            query,
            (
                passenger.name,
                passenger.age,
                passenger.gender,
                passenger.phone
            )
        )

        connection.commit()

        passenger.passenger_id = cursor.lastrowid

        connection.close()

    def get_all_passengers(self):
        connection = get_connection()

        query = "SELECT * FROM passengers"

        rows = connection.execute(query).fetchall()

        connection.close()

        return rows

    def find_passenger_by_id(self, passenger_id):
        connection = get_connection()

        query = """
        SELECT * FROM passengers
        WHERE passenger_id = ?
        """

        row = connection.execute(
            query,
            (passenger_id,)
        ).fetchone()

        connection.close()

        return row
