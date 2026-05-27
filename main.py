class Session:
    def __init__(self, class_type, max_participants, room_id, instructor):
        self.type = type
        self.max_participants = max_participants
        self.room_id = room_id
        self.instructor = instructor
        self.participants = []


class Customer:
    def __init__(self, customer_id, name, gender, age, ph_number):
        self.name = name
        self.gender = gender
        self.age = age
        self.ph_number = ph_number
        self.sessions = []



class Instructor:
    def __init__(self, Instructor_id,  name, speciality):
        self.name = name
        self.type = type


class Room:
    def __init__(self, room_id, max_participants, possible_classes):
        self.room_id = room_id
        self.max_participants = max_participants
        self.sessions = []







def main():
    jake = Customer(1111, "Jake", "Male", 36, "0430170380")





main()