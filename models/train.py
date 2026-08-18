class Train:

    def __init__(
        self,
        train_id,
        train_name,
        source,
        destination,
        departure_time,
        arrival_time,
        total_seats,
        available_seats,
        fare
    ):
        self.train_id = train_id
        self.train_name = train_name
        self.source = source
        self.destination = destination
        self.departure_time = departure_time
        self.arrival_time = arrival_time
        self.total_seats = total_seats
        self.available_seats = available_seats
        self.fare = fare

    def display_train(self):
        print("-" * 50)
        print(f"Train ID        : {self.train_id}")
        print(f"Train Name      : {self.train_name}")
        print(f"Route           : {self.source} -> {self.destination}")
        print(f"Departure       : {self.departure_time}")
        print(f"Arrival         : {self.arrival_time}")
        print(f"Available Seats : {self.available_seats}")
        print(f"Fare            : ₹{self.fare}")
        print("-" * 50)
