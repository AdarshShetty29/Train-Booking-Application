from services.train_service import TrainService
from services.booking_service import BookingService


def show_menu():

    print("\n" + "=" * 55)
    print("                 TRAIN BOOKING SYSTEM")
    print("=" * 55)

    print("1. Search Trains")
    print("2. Check Seat Availability")
    print("3. Book Ticket")
    print("4. View Booking")
    print("5. Cancel Ticket")
    print("6. Exit")

    print("=" * 55)


def main():

    train_service = TrainService()
    booking_service = BookingService()

    while True:

        show_menu()

        choice = input("Enter your choice: ").strip()

        # ==================================================
        # 1. SEARCH TRAINS
        # ==================================================

        if choice == "1":

            print("\n" + "=" * 55)
            print("                    SEARCH TRAINS")
            print("=" * 55)

            source = input("Enter source station: ").strip()
            destination = input("Enter destination station: ").strip()

            results = train_service.search_trains(
                source,
                destination
            )

            if results:

                print("\nAvailable Trains:")
                print("=" * 55)

                for train in results:
                    train.display_train()

            else:

                print("\nNo trains found for this route.")

        # ==================================================
        # 2. CHECK SEAT AVAILABILITY
        # ==================================================

        elif choice == "2":

            print("\n" + "=" * 55)
            print("              CHECK SEAT AVAILABILITY")
            print("=" * 55)

            try:

                train_id = int(
                    input("Enter Train ID: ").strip()
                )

                seats = train_service.check_seat_availability(
                    train_id
                )

                if seats is not None:

                    print("\n" + "-" * 55)

                    print(f"Train ID        : {train_id}")
                    print(f"Available Seats : {seats}")

                    if seats > 0:
                        print("Status          : Seats Available")
                    else:
                        print("Status          : Train Full")

                    print("-" * 55)

                else:

                    print("\nTrain not found.")

            except ValueError:

                print(
                    "\nInvalid Train ID. "
                    "Please enter a number."
                )

        # ==================================================
        # 3. BOOK TICKET
        # ==================================================

        elif choice == "3":

            print("\n" + "=" * 55)
            print("                    BOOK TICKET")
            print("=" * 55)

            try:

                train_id = int(
                    input("Enter Train ID: ").strip()
                )

                train = train_service.find_train_by_id(
                    train_id
                )

                if train is None:

                    print("\nTrain not found.")
                    continue

                print("\nTrain Details")
                print("-" * 55)

                train.display_train()

                if train.available_seats <= 0:

                    print(
                        "\nSorry, this train is currently full."
                    )
                    continue

                # ------------------------------------------
                # PASSENGER DETAILS
                # ------------------------------------------

                print("\nPassenger Details")
                print("-" * 55)

                name = input(
                    "Enter passenger name: "
                ).strip()

                if not name:

                    print(
                        "\nPassenger name cannot be empty."
                    )
                    continue

                age = int(
                    input("Enter passenger age: ").strip()
                )

                if age <= 0:

                    print(
                        "\nAge must be greater than 0."
                    )
                    continue

                gender = input(
                    "Enter gender: "
                ).strip()

                phone = input(
                    "Enter phone number: "
                ).strip()

                if not phone:

                    print(
                        "\nPhone number cannot be empty."
                    )
                    continue

                # ------------------------------------------
                # TRAVEL DETAILS
                # ------------------------------------------

                print("\nTravel Details")
                print("-" * 55)

                travel_date = input(
                    "Enter travel date (DD-MM-YYYY): "
                ).strip()

                if not travel_date:

                    print(
                        "\nTravel date cannot be empty."
                    )
                    continue

                class_type = input(
                    "Enter class (Sleeper/AC): "
                ).strip()

                if not class_type:

                    print(
                        "\nClass cannot be empty."
                    )
                    continue

                # ------------------------------------------
                # CREATE BOOKING
                # ------------------------------------------

                result = booking_service.book_ticket(
                    name,
                    age,
                    gender,
                    phone,
                    train_id,
                    travel_date,
                    class_type
                )

                print("\n" + "=" * 55)
                print("                 BOOKING RESULT")
                print("=" * 55)

                print(result)

                print("=" * 55)

            except ValueError:

                print(
                    "\nInvalid input. "
                    "Please enter valid values."
                )

        # ==================================================
        # 4. VIEW BOOKING
        # ==================================================

        elif choice == "4":

            print("\n" + "=" * 55)
            print("                    VIEW BOOKING")
            print("=" * 55)

            pnr = input(
                "Enter PNR number: "
            ).strip()

            if not pnr:

                print("\nPNR cannot be empty.")
                continue

            booking = booking_service.get_booking(
                pnr
            )

            if booking:

                print("\nBooking Details")
                print("-" * 55)

                print(
                    f"PNR            : {booking[0]}"
                )

                print(
                    f"Passenger ID   : {booking[1]}"
                )

                print(
                    f"Train ID       : {booking[2]}"
                )

                print(
                    f"Seat Number    : {booking[3]}"
                )

                print(
                    f"Travel Date    : {booking[4]}"
                )

                print(
                    f"Class          : {booking[5]}"
                )

                print(
                    f"Fare           : ₹{booking[6]}"
                )

                print(
                    f"Status         : {booking[7]}"
                )

                print(
                    f"Passenger Name : {booking[8]}"
                )

                print(
                    f"Train Name     : {booking[9]}"
                )

                print(
                    f"Route          : "
                    f"{booking[10]} -> {booking[11]}"
                )

                print("-" * 55)

            else:

                print("\nBooking not found.")

        # ==================================================
        # 5. CANCEL TICKET
        # ==================================================

        elif choice == "5":

            print("\n" + "=" * 55)
            print("                   CANCEL TICKET")
            print("=" * 55)

            pnr = input(
                "Enter PNR number: "
            ).strip()

            if not pnr:

                print("\nPNR cannot be empty.")
                continue

            result = booking_service.cancel_ticket(
                pnr
            )

            print("\n" + "=" * 55)
            print("                CANCELLATION RESULT")
            print("=" * 55)

            print(result)

            print("=" * 55)

        # ==================================================
        # 6. EXIT
        # ==================================================

        elif choice == "6":

            print("\n" + "=" * 55)
            print(
                "       Thank you for using Train Booking System!"
            )
            print("=" * 55)

            break

        # ==================================================
        # INVALID OPTION
        # ==================================================

        else:

            print(
                "\nInvalid choice. "
                "Please enter a number from 1 to 6."
            )


if __name__ == "__main__":
    main()