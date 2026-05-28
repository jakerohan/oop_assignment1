class Trainer:
    def __init__(self, trainer_id,  name, speciality):
        self.trainer_id = trainer_id
        self.name = name
        self.speciality = speciality.lower()
        self.sessions = []

    def __str__(self):
        return f'name: {self.name} - ID: {self.trainer_id}\n'