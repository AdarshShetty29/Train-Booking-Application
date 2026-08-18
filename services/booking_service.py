from database.booking_repository import BookingRepository
from database.train_repository import TrainRepository


class BookingService:

    def __init__(self):
        self.booking_repository = BookingRepository()
        self.train_repository = TrainRepository()

    # ==================================================
    # BOOK TICKET
    # ==================================================

    def book_ticket(
        self,
        name,
        age,
        gender,
        phone,
        train_id,
        travel_date,
        class_type
    ):

        # Get train
        train = self.train_repository.find_train_by_id(train_id)

        if not train:
            return "Train not found."

        # Check available seats
        available_seats = train[6]

        if available_seats <= 0:
            return "Sorry, no seats available."

        # Generate passenger ID
        passenger_id = self.booking_repository.get_next_passenger_id()

        # Generate PNR
        pnr = self.booking_repository.generate_pnr()

        # Seat number
        seat_number = self.booking_repository.get_next_seat_number(train_id)

        # Fare
        fare = train[8]

        # Save passenger
        self.booking_repository.save_passenger(
            passenger_id,
            name,
            age,
            gender,
            phone
        )

        # Save booking
        self.booking_repository.save_booking_details(
            pnr,
            passenger_id,
            train_id,
            seat_number,
            travel_date,
            class_type,
            fare,
            "CONFIRMED"
        )

        # Reduce available seat
        self.train_repository.update_seat_count(
            train_id,
            available_seats - 1
        )

        return (
            "Booking successful!\n"
            "PNR           : " + pnr + "\n"
            "Passenger Name: " + name + "\n"
            "Train ID      : " + str(train_id) + "\n"
            "Seat Number   : " + str(seat_number) + "\n"
            "Travel Date   : " + travel_date + "\n"
            "Class         : " + class_type + "\n"
            "Fare          : ₹" + str(fare)
        )

    # ==================================================
    # GET BOOKING
    # ==================================================

    def get_booking(self, pnr):

        return self.booking_repository.find_booking_by_pnr(pnr)

    # ==================================================
    # CANCEL TICKET
    # ==================================================

    def cancel_ticket(self, pnr):

        booking = self.booking_repository.find_booking_by_pnr(pnr)

        if not booking:
            return "Booking not found."

        # Check current status
        status = booking[5]

        if status == "CANCELLED":
            return "Booking is already cancelled."

        self.booking_repository.update_booking_status(
            pnr,
            "CANCELLED"
        )

        # Get train ID from booking
        train_id = self.booking_repository.get_train_id_by_pnr(pnr)

        if train_id:
            train = self.train_repository.find_train_by_id(train_id)

            if train:
                current_seats = train[6]

                self.train_repository.update_seat_count(
                    train_id,
                    current_seats + 1
                )

        return "Ticket cancelled successfully."

    # ==================================================
    # OLD METHOD - KEEP FOR COMPATIBILITY
    # ==================================================

    def create_booking(self, booking):

        available_seats = self.train_repository.check_seat_availability(
            booking.train.train_id
        )

        if available_seats <= 0:
            return False

        self.booking_repository.save_booking(booking)

        self.train_repository.update_seat_count(
            booking.train.train_id,
            available_seats - 1
        )

        return True

    # ==================================================
    # OLD METHOD - KEEP FOR COMPATIBILITY
    # ==================================================

    def search_booking(self, pnr):

        return self.booking_repository.find_booking_by_pnr(pnr)

    # ==================================================
    # OLD METHOD - KEEP FOR COMPATIBILITY
    # ==================================================

    def cancel_booking(self, pnr):

        return self.cancel_ticket(pnr)