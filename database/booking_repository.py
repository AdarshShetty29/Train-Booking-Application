from database.database import get_connection
import uuid


class BookingRepository:

    # ==================================================
    # SAVE BOOKING OBJECT
    # ==================================================

    def save_booking(self, booking):

        connection = get_connection()

        query = """
        INSERT INTO bookings (
            pnr,
            passenger_id,
            train_id,
            seat_number,
            travel_date,
            class_type,
            fare,
            status
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """

        connection.execute(
            query,
            (
                booking.pnr,
                booking.passenger.passenger_id,
                booking.train.train_id,
                booking.seat_number,
                booking.travel_date,
                booking.class_type,
                booking.fare,
                booking.status
            )
        )

        connection.commit()
        connection.close()

    # ==================================================
    # SAVE PASSENGER
    # ==================================================

    def save_passenger(
        self,
        passenger_id,
        name,
        age,
        gender,
        phone
    ):

        connection = get_connection()

        query = """
        INSERT INTO passengers (
            passenger_id,
            name,
            age,
            gender,
            phone
        )
        VALUES (?, ?, ?, ?, ?)
        """

        connection.execute(
            query,
            (
                passenger_id,
                name,
                age,
                gender,
                phone
            )
        )

        connection.commit()
        connection.close()

    # ==================================================
    # GENERATE PASSENGER ID
    # ==================================================

    def get_next_passenger_id(self):

        connection = get_connection()

        query = """
        SELECT COALESCE(MAX(passenger_id), 0) + 1
        FROM passengers
        """

        row = connection.execute(query).fetchone()

        connection.close()

        return row[0]

    # ==================================================
    # GENERATE PNR
    # ==================================================

    def generate_pnr(self):

        return "PNR" + uuid.uuid4().hex[:8].upper()

    # ==================================================
    # GENERATE SEAT NUMBER
    # ==================================================

    def get_next_seat_number(self, train_id):

        connection = get_connection()

        query = """
        SELECT MAX(seat_number)
        FROM bookings
        WHERE train_id = ?
        AND status = 'CONFIRMED'
        """

        row = connection.execute(
            query,
            (train_id,)
        ).fetchone()

        connection.close()

        if row[0] is None:
            return 1

        return row[0] + 1

    # ==================================================
    # SAVE BOOKING DETAILS
    # ==================================================

    def save_booking_details(
        self,
        pnr,
        passenger_id,
        train_id,
        seat_number,
        travel_date,
        class_type,
        fare,
        status
    ):

        connection = get_connection()

        query = """
        INSERT INTO bookings (
            pnr,
            passenger_id,
            train_id,
            seat_number,
            travel_date,
            class_type,
            fare,
            status
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """

        connection.execute(
            query,
            (
                pnr,
                passenger_id,
                train_id,
                seat_number,
                travel_date,
                class_type,
                fare,
                status
            )
        )

        connection.commit()
        connection.close()

    # ==================================================
    # GET ALL BOOKINGS
    # ==================================================

    def get_all_bookings(self):

        connection = get_connection()

        query = """
        SELECT
            b.pnr,
            b.passenger_id,
            b.train_id,
            b.seat_number,
            b.travel_date,
            b.class_type,
            b.fare,
            b.status,
            p.name AS passenger_name,
            t.train_name,
            t.source,
            t.destination
        FROM bookings b
        JOIN passengers p
            ON b.passenger_id = p.passenger_id
        JOIN trains t
            ON b.train_id = t.train_id
        """

        rows = connection.execute(query).fetchall()

        connection.close()

        return rows

    # ==================================================
    # FIND BOOKING BY PNR
    # ==================================================

    def find_booking_by_pnr(self, pnr):

        connection = get_connection()

        query = """
        SELECT
            b.pnr,
            b.passenger_id,
            b.train_id,
            b.seat_number,
            b.travel_date,
            b.class_type,
            b.fare,
            b.status,
            p.name AS passenger_name,
            t.train_name,
            t.source,
            t.destination
        FROM bookings b
        JOIN passengers p
            ON b.passenger_id = p.passenger_id
        JOIN trains t
            ON b.train_id = t.train_id
        WHERE b.pnr = ?
        """

        row = connection.execute(
            query,
            (pnr,)
        ).fetchone()

        connection.close()

        return row

    # ==================================================
    # GET TRAIN ID FROM PNR
    # ==================================================

    def get_train_id_by_pnr(self, pnr):

        connection = get_connection()

        query = """
        SELECT train_id
        FROM bookings
        WHERE pnr = ?
        """

        row = connection.execute(
            query,
            (pnr,)
        ).fetchone()

        connection.close()

        if row:
            return row[0]

        return None

    # ==================================================
    # UPDATE BOOKING STATUS
    # ==================================================

    def update_booking_status(self, pnr, status):

        connection = get_connection()

        query = """
        UPDATE bookings
        SET status = ?
        WHERE pnr = ?
        """

        connection.execute(
            query,
            (
                status,
                pnr
            )
        )

        connection.commit()
        connection.close()