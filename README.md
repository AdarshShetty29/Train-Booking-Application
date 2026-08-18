# 🚆 Train Booking Application

A Python-based Train Booking Application designed to manage trains, passengers, and train bookings using a structured service and repository architecture.

The application uses SQLite for database management and provides core booking operations such as creating bookings, retrieving booking details, updating booking status, and searching bookings using PNR.

---

##  Project Overview

The Train Booking Application is a backend-focused Python project that demonstrates how a real-world railway reservation system can be structured using:

- Python
- SQLite Database
- SQL
- Object-Oriented Programming
- Repository Pattern
- Service Layer Architecture
- CRUD Operations
- Relational Database Design

The system manages three major entities:

- 🚆 Trains
- 👤 Passengers
- 🎫 Bookings

The application maintains relationships between these entities and provides booking management functionality.

---

##  Project Objectives

- Manage train information
- Manage passenger information
- Create and manage train bookings
- Generate and use PNR numbers for bookings
- Search booking details using PNR
- Update booking status
- Store data in a relational SQLite database
- Separate database, business logic, and application layers
- Demonstrate clean and modular Python project architecture

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| SQLite | Database management |
| SQL | Database queries and operations |
| Git | Version control |
| GitHub | Project hosting and version control |

---

##  Project Architecture

The project follows a layered architecture:

```text
Train-Booking-Application/
│
├── data/
│   └── seed_data.py
│
├── database/
│   ├── booking_repository.py
│   ├── database.py
│   ├── passenger_repository.py
│   ├── schema.sql
│   └── train_repository.py
│
├── models/
│   ├── booking.py
│   ├── passenger.py
│   └── train.py
│
├── services/
│   ├── booking_service.py
│   └── train_service.py
│
├── tests/
│
├── utils/
│
├── .gitignore
├── app.py
└── README.md
