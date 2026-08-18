CREATE TABLE IF NOT EXISTS trains (
    train_id INTEGER PRIMARY KEY,
    train_name TEXT NOT NULL,
    source TEXT NOT NULL,
    destination TEXT NOT NULL,
    departure_time TEXT NOT NULL,
    arrival_time TEXT NOT NULL,
    total_seats INTEGER NOT NULL,
    available_seats INTEGER NOT NULL,
    fare REAL NOT NULL
);


CREATE TABLE IF NOT EXISTS passengers (
    passenger_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    gender TEXT NOT NULL,
    phone TEXT NOT NULL
);


CREATE TABLE IF NOT EXISTS bookings (
    pnr TEXT PRIMARY KEY,
    passenger_id INTEGER NOT NULL,
    train_id INTEGER NOT NULL,
    seat_number INTEGER NOT NULL,
    travel_date TEXT NOT NULL,
    class_type TEXT NOT NULL,
    fare REAL NOT NULL,
    status TEXT NOT NULL,

    FOREIGN KEY (passenger_id)
        REFERENCES passengers(passenger_id),

    FOREIGN KEY (train_id)
        REFERENCES trains(train_id)
);