class Booking:
    def __init__(
        self,
        pnr,
        passenger,
        train,
        seat_number,
        travel_date,
        class_type,
        fare
    ):
        self.pnr = pnr
        self.passenger = passenger
        self.train = train
        self.seat_number = seat_number
        self.travel_date = travel_date
        self.class_type = class_type
        self.fare = fare
        self.status = "CONFIRMED"

    def display_booking(self):
        print("=" * 60)
        print("                 BOOKING DETAILS")
        print("=" * 60)

        print(f"PNR           : {self.pnr}")
        print(f"Passenger     : {self.passenger.name}")
        print(f"Train         : {self.train.train_name}")
        print(f"Route         : "f"{self.train.source} -> {self.train.destination}")
        print(f"Seat Number   : {self.seat_number}")
        print(f"Travel Date   : {self.travel_date}")
        print(f"Class         : {self.class_type}")
        print(f"Fare          : ₹{self.fare}")
        print(f"Status        : {self.status}")

        print("=" * 60)

