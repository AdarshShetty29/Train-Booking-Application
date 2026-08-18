from models.train import Train
from database.train_repository import TrainRepository


train_repository = TrainRepository()


trains = [

    Train(
        101,
        "Chennai Express",
        "Bangalore",
        "Chennai",
        "06:00 AM",
        "11:30 AM",
        50,
        50,
        550
    ),

    Train(
        102,
        "Shatabdi Express",
        "Bangalore",
        "Chennai",
        "07:00 AM",
        "11:00 AM",
        80,
        80,
        850
    ),

    Train(
        103,
        "Intercity Express",
        "Bangalore",
        "Chennai",
        "02:00 PM",
        "07:30 PM",
        120,
        120,
        600
    ),

    Train(
        104,
        "Mysore Express",
        "Bangalore",
        "Mysore",
        "08:00 AM",
        "10:30 AM",
        100,
        100,
        350
    ),

    Train(
        105,
        "Coimbatore Express",
        "Bangalore",
        "Coimbatore",
        "09:00 PM",
        "05:00 AM",
        100,
        100,
        700
    )
]


for train in trains:

    existing_train = train_repository.find_train_by_id(train.train_id)

    if existing_train is None:
        train_repository.save_train(train)
        print(f"Train {train.train_id} inserted successfully.")

    else:
        print(f"Train {train.train_id} already exists.")


print("\nTrain data insertion completed.")