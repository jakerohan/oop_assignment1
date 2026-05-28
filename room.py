class Room:
    def __init__(self, room_name, max_members):
        self.room_name = room_name
        self.max_members = max_members
        self.possible_classes = []
        self.sessions = []
        self.SSF_classes_list = ['yoga', 'pilates', 'hiit']
        self.bookings = []

    def get_possible_classes(self):
        return f'Room {self.room_name} can host: {self.possible_classes}'

    def get_bookings(self):
        return f'Current bookings are: {self.bookings}'

    def add_possible_class(self, class_type):
        if class_type.lower() in self.SSF_classes_list:
            if class_type.lower() not in self.possible_classes:
                self.possible_classes.append(class_type.lower())
                print(f'{class_type} class added to room {self.room_name}')
            else:
                print(f'{class_type} is already listed under room {self.room_name}')
        else:
            print(f'{class_type} is not a class provided by Southern Shore Fitness')

    def remove_possible_class(self, class_type):
        if class_type.lower() in self.possible_classes:
            self.possible_classes.remove(class_type.lower())
            print(f'{class_type} class removed from room {self.room_name}')

    def __str__(self):
        return f'{self.room_name}'