class Session:
    def __init__(self, class_type, room, trainer, start_time, duration):

        self.class_type = class_type
        self.room = room
        self.trainer = trainer
        self.start_time = str(start_time)
        self.duration = str(duration)
        self.participants = []
        self.max_participants = room.max_participants
        self.check_bookings()

    def get_max_participants(self):
        return f'this class is in room {self.room.room_name} which has a max of {self.room.max_participants} participants'

    def add_participant(self, participant):
        if participant not in self.participants:
            self.participants.append(participant)
            print(f'Added participant {participant} to class')
        else:
            print(f'Participant {participant} already exists')

    #not needed anymore. moved to time recorded in 30min blocks.
    #def calculate_time(self):
    #    hour_min = self.start_time.split(':')
    #    time_in_minutes = int(hour_min[0]) * 60 + int(hour_min[1])
    #    return time_in_minutes

    def check_bookings(self):
        time_slots_required = []
        booking_date = self.start_time.split('-')[0]
        booking_time = self.start_time.split('-')[1]
        booking_hour = int(booking_time.split(':')[0])
        booking_minute = int(booking_time.split(':')[1])
        duration_var = int(self.duration)
        duration_count = 0

        time_slot = 0

        while duration_var > 0:
            duration_count += 1
            duration_var -= 30

        if booking_minute == '00':
            time_slot = booking_hour * 2
        else:
            time_slot = booking_hour * 2 + 1

        while duration_count > 0:
            time_slots_required.append(f'{booking_date}-{time_slot + duration_count - 1}')
            duration_count -= 1

        for i in time_slots_required:
            if i in self.room.bookings:
                print(f'room is booked for that time')
                return
            else:
                self.room.bookings.append(i)


class Customer:
    def __init__(self, customer_id, name, gender, age, ph_number):
        self.customer_id = customer_id
        self.name = name
        self.gender = gender
        self.age = age
        self.ph_number = ph_number
        self.sessions = []


class Trainer:
    def __init__(self, trainer_id,  name, speciality):
        self.trainer_id = trainer_id
        self.name = name
        self.speciality = speciality.lower()
        self.sessions = []


class Room:
    def __init__(self, room_name, max_participants):
        self.room_name = room_name
        self.max_participants = max_participants
        self.possible_classes = []
        self.sessions = []
        self.SSF_classes_list = ['yoga', 'pilates', 'hiit']

        # availability splits the day into 30 min blocks, then removes them from the list when being used.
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


def main():
    #jake = Customer(1111, "Jake", "Male", 36, "0430170380")
    room1a = Room('room1a', 15)
    room1a.add_possible_class('Yoga')
    room1a.add_possible_class('Pilates')
    room1a.add_possible_class('HIIT')
    print(room1a.get_possible_classes())
    room1a.remove_possible_class('Yoga')
    print(room1a.get_possible_classes())

    brooke = Trainer(1234, "Brooke", "yoga")
    tim = Trainer(4321, "Tim", "hiit")

    yoga_session = Session('yoga', room1a, brooke, '01/06/26-20:30', 60)

    print(room1a.availability)

    hiit_session = Session('hiit', room1a, tim, '21:00', 60)

    #print(yoga_session.get_max_participants())

main()
