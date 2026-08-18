from models.train import Train
from database.train_repository import TrainRepository


class TrainService:

    def __init__(self):
        self.train_repository = TrainRepository()

    def add_train(self, train):
        self.train_repository.save_train(train)

    def get_all_trains(self):
        rows = self.train_repository.get_all_trains()

        trains = []

        for row in rows:
            train = Train(
                row[0],
                row[1],
                row[2],
                row[3],
                row[4],
                row[5],
                row[6],
                row[7],
                row[8]
            )

            trains.append(train)

        return trains

    def search_trains(self, source, destination):
        trains = self.get_all_trains()
        results = []

        for train in trains:
            if (
                train.source.lower() == source.lower()
                and train.destination.lower() == destination.lower()
            ):
                results.append(train)

        return results

    def find_train_by_id(self, train_id):
        row = self.train_repository.find_train_by_id(train_id)

        if row:
            return Train(
                row[0],
                row[1],
                row[2],
                row[3],
                row[4],
                row[5],
                row[6],
                row[7],
                row[8]
            )

        return None

    def check_seat_availability(self, train_id):
        train = self.find_train_by_id(train_id)

        if train:
            return train.available_seats

        return None