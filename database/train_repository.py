from database.database import get_connection


class TrainRepository:

    # ==================================================
    # SAVE TRAIN
    # ==================================================

    def save_train(self, train):

        connection = get_connection()

        query = """
        INSERT INTO trains (
            train_id,
            train_name,
            source,
            destination,
            departure_time,
            arrival_time,
            total_seats,
            available_seats,
            fare
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """

        connection.execute(
            query,
            (
                train.train_id,
                train.train_name,
                train.source,
                train.destination,
                train.departure_time,
                train.arrival_time,
                train.total_seats,
                train.available_seats,
                train.fare
            )
        )

        connection.commit()
        connection.close()


    # ==================================================
    # GET ALL TRAINS
    # ==================================================

    def get_all_trains(self):

        connection = get_connection()

        query = """
        SELECT *
        FROM trains
        """

        rows = connection.execute(query).fetchall()

        connection.close()

        return rows


    # ==================================================
    # FIND TRAIN BY ID
    # ==================================================

    def find_train_by_id(self, train_id):

        connection = get_connection()

        query = """
        SELECT *
        FROM trains
        WHERE train_id = ?
        """

        row = connection.execute(
            query,
            (train_id,)
        ).fetchone()

        connection.close()

        return row


    # ==================================================
    # CHECK SEAT AVAILABILITY
    # ==================================================

    def check_seat_availability(self, train_id):

        connection = get_connection()

        query = """
        SELECT available_seats
        FROM trains
        WHERE train_id = ?
        """

        row = connection.execute(
            query,
            (train_id,)
        ).fetchone()

        connection.close()

        if row:
            return row[0]

        return None


    # ==================================================
    # UPDATE AVAILABLE SEATS
    # ==================================================

    def update_available_seats(
        self,
        train_id,
        available_seats
    ):

        connection = get_connection()

        query = """
        UPDATE trains
        SET available_seats = ?
        WHERE train_id = ?
        """

        connection.execute(
            query,
            (
                available_seats,
                train_id
            )
        )

        connection.commit()
        connection.close()


    # ==================================================
    # UPDATE SEAT COUNT
    # ==================================================

    def update_seat_count(
        self,
        train_id,
        available_seats
    ):

        self.update_available_seats(
            train_id,
            available_seats
        )


    # ==================================================
    # RESET SEATS TO TOTAL SEATS
    # ==================================================

    def reset_available_seats(self, train_id):

        connection = get_connection()

        query = """
        UPDATE trains
        SET available_seats = total_seats
        WHERE train_id = ?
        """

        connection.execute(
            query,
            (train_id,)
        )

        connection.commit()
        connection.close()